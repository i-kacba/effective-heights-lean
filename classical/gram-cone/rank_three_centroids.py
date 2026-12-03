"""Replay PART5. Exact synthetic witnesses and numerical canonical-height checks."""
from collections import Counter, defaultdict
from csv import reader
from fractions import Fraction as F
from itertools import combinations, product
from math import hypot, log, prod, sqrt
from pathlib import Path

from coupled_depths import det, height, label_distance


ROWS = [list(range(3*i, 3*i+3)) for i in range(3)]
COLS = [list(range(j, 9, 3)) for j in range(3)]
TOL = 1e-7
CANCEL = 0.677 + 2*log(2)/3 + log(6)/2
ERROR = 2*CANCEL + 0.599


def total(weights, gram, other):
    return sum(a*b*gram[i][j] for i,a in enumerate(weights) for j,b in enumerate(other))


def centroid_weights(lines, coefficients):
    weights = [0]*9
    for line, c in zip(lines, coefficients):
        for i in line:
            weights[i] = c*F(1,3)
    return weights


def contrast_gram(gram, orthonormal=False):
    coeff = [(1,-1,0), (1,1,-2)]
    if orthonormal:
        coeff = [[v/sqrt(sum(x*x for x in c)) for v in c] for c in coeff]
    weights = [centroid_weights(lines,c) for lines in (ROWS,COLS) for c in coeff]
    return [[total(u,gram,v) for v in weights] for u in weights]


def rectangles():
    for i,j in product(range(3),repeat=2):
        a,b = [k for k in range(3) if k != i]
        c,d = [k for k in range(3) if k != j]
        yield i,j,[(3*a+c,3*a+d),(3*b+c,3*b+d),(3*a+c,3*b+c),(3*a+d,3*b+d)]


def metrics(gram):
    H = [gram[i][i] for i in range(9)]
    delta = [[H[i]+H[j]-2*gram[i][j] for j in range(9)] for i in range(9)]
    R,C = [max(delta[i][j] for line in axis for i,j in combinations(line,2))
           for axis in (ROWS,COLS)]
    return H,delta,R,C


def detour(dist,i,j):
    r,a = divmod(i,3)
    s,b = divmod(j,3)
    side = dist[r][s] if a == b else dist[3+a][3+b]
    assert (a == b) != (r == s)
    return dist[r][3+a]+dist[s][3+b]-side


def check_geometry(gram, dist, loss, tol=0):
    H,delta,R,C = metrics(gram)
    err_h,err_d = (0.599,1.024) if loss else (0,0)
    for i,j,edges in rectangles():
        k = 3*i+j
        assert -err_h-tol <= dist[i][3+j]-H[k] <= err_d+tol
        tours = [detour(dist,a,b) for a,b in edges]
        assert 2*dist[i][3+j] <= sum(tours)+tol
        assert all(t <= delta[a][b]+loss+tol for t,(a,b) in zip(tours,edges))
        assert 2*H[k] <= sum(delta[a][b] for a,b in edges)+4*loss+2*err_h+tol
    for trans,lines in enumerate((ROWS,COLS)):
        for line in lines:
            for a,b in combinations(line,2):
                i,j = (a//3,b//3) if trans else (3+a%3,3+b%3)
                g = gram[a][b]
                assert max(2*g,-g) <= dist[i][j]+(3.38 if loss else 0)+tol
        for a,b in combinations(range(3),2):
            J = lambda x: max(2*x,-x)
            cross = max(J(gram[p][q]) for p,q in zip(lines[a],lines[b]))
            within = sum(max(J(gram[line[j]][line[k]]) for line in lines)
                         for j,k in combinations(range(3),2))
            assert cross+within <= sum(H[p] for p in lines[a]+lines[b])+(20 if loss else 0)+tol
    assert max(H) <= R+C+2*loss+err_h+tol


def min_eigen(a,b,c):
    return (a+c-hypot(a-c,2*b))/2


def centroid_checks(gram, loss):
    H,_,R,C = metrics(gram)
    matrix = contrast_gram(gram,True)
    la = min_eigen(matrix[0][0],matrix[1][0],matrix[1][1])
    lb = min_eigen(matrix[2][2],matrix[3][2],matrix[3][3])
    u,v = matrix[0][2:]
    w,z = matrix[1][2:]
    aa,bb,cc = u*u+w*w,u*v+w*z,v*v+z*z
    norm2 = (aa+cc+hypot(aa-cc,2*bb))/2
    scalar = []
    for lines,eigen,q in ((ROWS,la,R),(COLS,lb,C)):
        a = max(sum(H[k] for k in line)/3 for line in lines)
        assert eigen+TOL >= a-35*q/9-loss
        b = max(0,sqrt(max(H))-2*sqrt(q)/3)**2
        assert b <= a+TOL
        scalar.append(max(0,b-35*q/9-loss))
    centroids = [centroid_weights(lines,[int(i == j) for i in range(3)])
                 for lines in (ROWS,COLS) for j in range(3)]
    depths = []
    for a,b in product(centroids[:3],centroids[3:]):
        d = [x-y for x,y in zip(a,b)]
        depths.append(float(total(d,gram,d)))
    assert max(depths) <= 4*(sqrt(R)+sqrt(C))**2/9+TOL
    assert sqrt(norm2) <= 2*(max(depths)-min(depths))/3+TOL
    bound = 8*(sqrt(R)+sqrt(C))**2/27
    return det(matrix), la*lb-norm2, prod(scalar)-bound**2


def uniform_metric(h):
    # Nine balanced cuts, one row and one column in each cut.
    cuts = [{i,3+j} for i,j in product(range(3),repeat=2)]
    return [[sum((i in c) != (j in c) for c in cuts)*h*F(1,4) for j in range(6)]
            for i in range(6)]


def latin(block):
    index = [(i+j)%3 for i,j in product(range(3),repeat=2)]
    return [[block[i][j] for j in index] for i in index]


def exact_models():
    def log_upper(n):
        x = F(n-1,n+1)
        return (sum(2*x**(2*k+1)/(2*k+1) for k in range(24))
                +2*x**49/(49*(1-x*x)))
    assert 2*F(677,1000)+F(599,1000)+4*log_upper(2)/3+log_upper(6)<F(4669,1000)
    # Translation fixes the sixth log to zero; solve the balance for the fifth.
    checks = 0
    for a,b,c,d in product(range(-3,4),repeat=4):
        labels = (a,b,c,d,a+b+c-d,0)
        dist = [[abs(x-y) for y in labels] for x in labels]
        for i,j,edges in rectangles():
            assert 2*dist[i][3+j] <= sum(detour(dist,k,l) for k,l in edges)
            checks += 1
    # Archimedean root bound in the reciprocal chord polynomial at 6*t.
    assert F(7,8)*36 > (4+F(1,16))*6+4
    for n in (2,3,7,30,100):
        h = 4*n*n+1
        three = [[h if i==j else 1-2*n*n for j in range(3)] for i in range(3)]
        assert det(three)>0 and sum(map(sum,three))==9
        h2 = 4*n*n
        two = [[h2,2*n*(1-n),2*n*(1-n)],
               [2*n*(1-n),h2,2*(1-n)**2-h2],
               [2*n*(1-n),2*(1-n)**2-h2,h2]]
        assert det(two)==0 and h2**2-two[0][1]**2>0 and sum(map(sum,two))==4
        for block in (two,three):
            gram = latin(block)
            check_geometry(gram,uniform_metric(block[0][0]),0)
            assert det(contrast_gram(gram))==0
            assert centroid_checks(gram,0)[2] <= TOL
    sharp = latin([[1 if i==j else F(3,4) for j in range(3)] for i in range(3)])
    check_geometry(sharp,uniform_metric(1),0)
    H,_,R,C = metrics(sharp)
    assert max(H) == R+C == 1
    # Orthogonal equilateral planes versus three Latin directions of identical h,R,C.
    pairs = list(product(range(3),repeat=2))
    equi = lambda i,j: 1 if i==j else F(-1,2)
    four = [[equi(i,k)+equi(j,l) for k,l in pairs] for i,j in pairs]
    three = latin([[2 if i==j else F(1,2) for j in range(3)] for i in range(3)])
    for g in (three,four):
        check_geometry(g,uniform_metric(2),0)
        H,_,R,C = metrics(g)
        assert (max(H),R,C)==(2,3,3)
    assert det(contrast_gram(four))>0 and det(contrast_gram(three))==0
    assert centroid_checks(four,0)[1] > 2 and abs(centroid_checks(three,0)[1]) < TOL
    # Rotate about (1,1,0). Both centroid triangles are noncollinear.
    labels = [(0,0,0)]*3 + [(1,-1,0),(0,1,-1),(-1,0,1)]
    dist = [[sum(abs(x-y) for x,y in zip(a,b))*F(1,2) for b in labels] for a in labels]
    for n in (5,20,100):
        t = F(1,n)
        K = [[0,0,1],[0,0,-1],[-1,1,0]]
        axis = (1,1,0)
        rot = [[int(i==j)+(2*t*K[i][j]+2*t*t*(axis[i]*axis[j]-2*int(i==j)))/(1+2*t*t)
                for j in range(3)] for i in range(3)]
        vectors = []
        for i in range(3):
            v = [int(i==j) for j in range(3)]
            for j in range(3):
                vectors.append(v)
                v = [sum(x*y for x,y in zip(row,v)) for row in rot]
        gram = [[sum(x*y for x,y in zip(a,b)) for b in vectors] for a in vectors]
        check_geometry(gram,dist,0)
        H,_,R,C = metrics(gram)
        assert len({tuple(v) for v in vectors}) == 9
        assert min(H)==max(H)==1 and C==2 and 0<R<32*t*t
        mat = contrast_gram(gram)
        minor = lambda ids: det([[mat[i][j] for j in ids] for i in ids])
        assert minor([0,1])>0 and minor([2,3])>0 and det(mat)==0
        assert any(minor(ids)>0 for ids in combinations(range(4),3))
        assert centroid_checks(gram,0)[2]<=TOL
    print(f'Exact real models passed, including {checks} balanced-log rectangle checks.')


def completed_gram(roots):
    missing, = [-x for x in roots if x<0]
    m = [x**3 if x>0 else -x for x in roots]
    p = m[::3]
    q = [m[0]-x for x in m[:3]]
    s = sum(p)-sum(q)
    s2 = sum(a*b for a,b in combinations(p,2))-sum(a*b for a,b in combinations(q,2))
    D = s2*s2-4*s*(prod(p)-prod(q))
    dist = [[0.]*6 for _ in range(6)]
    points,hs = [],[]
    for i,j in product(range(3),repeat=2):
        k = 3*i+j
        row,col = [[l for l in line if l!=k] for line in (ROWS[i],COLS[j])]
        y = 4*(prod(m[l] for l in row)+prod(m[l] for l in col)-s*m[k])
        radical = any(roots[l]<0 for l in row+col)
        x = 4*prod(roots[l] for l in row+col if roots[l]>0)
        if radical:
            x,y = x*missing,y*missing
        curve = 16*D*(missing**2 if radical else 1)
        assert y*y==x**3+curve
        points.append((x,y,curve))
        t = F(x**3,curve)
        hs.append(height(t))
        dist[i][3+j]=dist[3+j][i]=label_distance(t)
    for off,lines in ((0,ROWS),(3,COLS)):
        for i,j in combinations(range(3),2):
            a,b = lines[i],lines[j]
            gap = m[a[0]]-m[b[0]]
            d = label_distance(F(4*prod(m[k] for k in a+b),D*gap**2))
            dist[off+i][off+j]=dist[off+j][off+i]=d
    gram = [[0.]*9 for _ in range(9)]
    for i,h in enumerate(hs):
        gram[i][i] = h
    for i,j in combinations(range(9),2):
        x,y,b = points[i]
        u,w,c = points[j]
        if b!=c:  # Mixed characters, orthogonal by the order-three trace.
            continue
        if x==u and y==w:
            diff = 0.
        else:
            slope = F(y+w,x-u) if x!=u else F(3*x*x,2*y)
            diff = height((slope**2-x-u)**3/b)
        gram[i][j]=gram[j][i]=(hs[i]+hs[j]-diff)/2
    return gram,dist


def main():
    exact_models()
    values,counts = defaultdict(list),Counter()
    path = Path(__file__).resolve().parents[2]/'barrier/programme-a/archive.csv'
    with path.open() as f:
        for _,*raw in reader(f):
            gram,dist = completed_gram(list(map(int,raw)))
            check_geometry(gram,dist,CANCEL,TOL)
            H,delta,R,C = metrics(gram)
            for i,j,edges in rectangles():
                values['cell minus half opposite perimeter'].append(
                    H[3*i+j]-sum(delta[a][b] for a,b in edges)/2)
                values['log rectangle slack'].append(
                    sum(detour(dist,a,b) for a,b in edges)/2-dist[i][3+j])
                values['detour minus difference'].extend(detour(dist,a,b)-delta[a][b] for a,b in edges)
            determinant,margin,scalar = centroid_checks(gram,20)
            assert determinant>TOL  # These completed controls have marked rank nine.
            counts['positive contrast determinant'] += 1
            counts['strict block dominance'] += margin>TOL
            counts['scalar rank exclusion'] += scalar>TOL
            values['orthonormal contrast determinant'].append(determinant)
            values['h / max(R,C)'].append(max(H)/max(R,C))
    assert counts == {'positive contrast determinant':227, 'strict block dominance':227,
                      'scalar rank exclusion':0}
    print('Numerical controls:',dict(counts))
    for label,vs in values.items():
        print(f'  {label}: [{min(vs):.6f}, {max(vs):.6f}]')
    cap = F(4669,1000)
    assert ERROR < cap and 2+cap/F(2608,10000) < F(19903,1000) and 2+2*cap == F(11338,1000)
    print(f'Cancellation constant {CANCEL:.9f}; rectangle error {ERROR:.9f}.')


if __name__ == '__main__':
    main()
