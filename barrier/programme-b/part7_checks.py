"""Exact Part VII certificates. Run with Python 3 and SymPy.

The table is the last cubic-stage slice of Coupled Packets IV, in packet order.
"""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
from math import gcd


CUBIC = {
    8: [
        ((0, -6), (1, 0), (-1, 3), (1, 5), (0, 1), (0, 2), (-1, -2), (1, 0), (0, 4)),
        ((1, 0), (1, 0), (-8, -8), (6, 6), (0, 1), (-3, -4), (-4, -3), (-2, -2), (-4, -4)),
        ((-3, -2), (2, 2), (4, 4), (6, 6), (2, 3), (1, 0), (6, 5), (2, 3), (8, 8)),
        ((-2, 3), (1, 0), (1, 0), (8, -8), (-1, 2), (-3, 2), (-2, 1), (0, 1), (4, -4)),
        ((-2, 3), (-2, 3), (1, 0), (-1, 2), (8, -8), (-3, 2), (0, 1), (-2, 1), (4, -4)),
        ((4, 3), (-2, -2), (-3, -2), (-8, -8), (3, 4), (1, 0), (0, 1), (-2, -3), (4, 4)),
    ],
    9: [
        ((1, 0), (-2, 2), (-3, 2), (3, -4), (-6, 7), (6, -6), (-8, 8), (-4, 4), (0, 1)),
    ],
    10: [
        ((2, -2), (2, -2), (0, -5), (1, 0), (0, 4), (-1, -2), (0, 1), (0, 2), (-2, 6)),
        ((1, 0), (1, 0), (10, 10), (-8, -8), (0, 1), (4, 3), (-4, -4), (-2, -2), (-9, -8)),
        ((-9, -8), (-4, -4), (-2, -2), (10, 10), (-6, -5), (1, 0), (4, 3), (-8, -8), (0, 1)),
        ((1, 0), (-2, -2), (0, 1), (10, 10), (-9, -8), (4, 3), (-6, -5), (10, 9), (-8, -8)),
        ((-3, -2), (4, 4), (1, 0), (10, 10), (-5, -6), (0, 1), (-2, -3), (3, 4), (-2, -2)),
    ],
    11: [
        ((10, 10), (1, 0), (-6, -5), (-5, -6), (3, 4), (4, 4), (0, 1), (-8, -8), (4, 3)),
        ((10, 10), (1, 0), (-6, -5), (-5, -6), (3, 4), (-2, -2), (0, 1), (-8, -8), (-4, -4)),
        ((10, 10), (1, 0), (-6, -5), (-5, -6), (-2, -2), (-4, -4), (0, 1), (0, 1), (-8, -8)),
    ],
}


def plus(u, v):
    return tuple(a+b for a, b in zip(u, v))


def mul(n, u):
    return tuple(n*a for a in u)


def sub(u, v):
    return plus(u, mul(-1, v))


PACKETS = [tuple(3*i+j for j in range(3)) for i in range(3)]
PACKETS += list(zip(*PACKETS))


def additive(v):
    return {((i+j) % 3, (i-j) % 3): v[3*i+j]
            for i, j in product(range(3), repeat=2)}


def rectangle(v):
    grid = additive(v)
    return any(plus(grid[i,j], grid[k,l]) == plus(grid[i,l], grid[k,j])
               for (i,k),(j,l) in product(combinations(range(3),2), repeat=2))


def signed_pair_failure(board):
    # Four independent characters of the product-one torus, with a possible
    # primitive identification for the pair of repeated slots.
    chars = [(1,0,0,0),(0,1,0,0),(-1,-1,0,0),
             (0,0,1,0),(0,0,0,1),(0,0,-1,-1),
             (-1,0,-1,0),(0,-1,0,-1),(1,1,1,1)]
    eqs = [sub(chars[i],chars[j]) for i,j in combinations(range(9),2)
           if board[i] == board[j]]
    assert len(eqs) <= 1
    if eqs:
        row, = eqs
        k = next(i for i,a in enumerate(row) if abs(a)==1)
        chars = [sub(x,mul(x[k]//row[k],row)) for x in chars]
    labels = [(mul(s,v),mul(s,c)) for v,c in zip(board,chars) for s in (-1,1)]
    seen = {}
    for (u,a),(v,b) in combinations_with_replacement(labels,2):
        key = plus(u,v),plus(a,b)
        if key[0] == (0,0):
            continue
        pair = tuple(sorted((u,v)))
        if seen.setdefault(key,pair) != pair:
            return True
    return False


def direct_failure(board):
    # Independently solve the six incidence equations over Q as a character
    # lattice on distinct labels. The integral pivot in the first algorithm
    # proves that these particular tori are connected.
    from sympy import Matrix
    labels = sorted(set(board))
    rows = [[sum(board[i]==v for i in t) for v in labels] for t in PACKETS]
    null = Matrix(rows).nullspace()
    seen = {}
    signed = [mul(sign,v) for v in labels for sign in (-1,1)]
    for u in signed:
        for v in signed:
            total = plus(u,v)
            if total == (0,0):
                continue
            exp = [int(u==w)+int(v==w)-int(u==mul(-1,w))-int(v==mul(-1,w))
                   for w in labels]
            signature = tuple(sum(a*b for a,b in zip(exp,vec)) for vec in null)
            pair = frozenset((u,v))
            if seen.setdefault((total, signature),pair) != pair:
                return True
    return False


def check_leaves():
    for d, boards in CUBIC.items():
        rows = []
        for v in boards:
            assert max(abs(a*y-b*x) for (a,b),(x,y) in combinations(v,2)) == d
            assert gcd(*(a*y-b*x for (a,b),(x,y) in combinations(v,2))) == 1
            r = rectangle(v)
            s = signed_pair_failure(v)
            assert s == direct_failure(v) and (not r or s)
            rows.append((r,s,any(tuple(map(sum,zip(*(v[i] for i in t))))==(0,0)
                                 for t in PACKETS)))
        print('determinant, leaves, rectangles, signed-pair, zero-sum', d,len(rows),
              *map(sum,zip(*rows)))
    # Torsion offsets on the 012/012/120 Gram endpoint. Independent
    # comparison uses differences between the three identical-row slots.
    colors = (0,1,2,0,1,2,1,2,0)
    for choices in product(permutations(range(3)),repeat=3):
        tags = [choices[c][colors[:i].count(c)] for i,c in enumerate(colors)]
        differences = [(tags[j]-tags[3+j])%3 for j in range(3)]
        assert 0 not in differences and len(set(differences))<3
        assert any((tags[i]+tags[3+j]-tags[j]-tags[3+i])%3==0
                   for i,j in combinations(range(3),2))


def cayley_certificate():
    from sympy import Poly, QQ, discriminant, symbols
    t,m,x = symbols('t m x')
    assert (discriminant(x**3-(m*x+1)**2-3,x)+4*(3*m**6+28*m**3+108)).expand()==0
    field = QQ.frac_field(t)
    y = field.gens[0]
    x2 = (y*y-9)/(4*y*y)
    y2 = (y**4+18*y*y-27)/(8*y**3)
    def chord(a,b):
        r,s = a
        u,v = b
        slope = (s-v)/(r-u)
        w = slope**2/(y*y-1)-r-u
        return w, slope*(r-w)-s
    one,two = (field.one,y),(x2,y2)
    three = chord(one,two)
    four = x2*(y2**2-9)/(4*y2**2),(y2**4+18*y2**2-27)/(8*y2**3)
    five = chord(two,three)
    assert five == chord(one,four)
    assert three[1] == y*(y*y-9)*(y**6+225*y**4-405*y*y+243)/(27*(y*y-1)*(y*y+3)**3)
    f = lambda point: (point[1]+1)/(point[1]-1)
    result = f(five)*f(four)**2*f(two)**2-1
    num = Poly(result.numer.as_expr(),t,domain=QQ).clear_denoms()[1].primitive()[1]
    if num.LC()<0:
        num = -num
    assert (num.degree(),num.LC()) == (48,269)
    assert num.is_irreducible
    p5 = num.set_modulus(5)
    assert p5.gcd(Poly(t**25-t,t,modulus=5)).degree()==0
    # Direct projective check of the nine flexes, using a distinct F7 chart.
    fermat = {(i,j,1) for i,j in product(range(7),repeat=2) if (i**3+j**3+1)%7==0}
    fermat |= {(i,1,0) for i in range(7) if (i**3+1)%7==0}
    assert len(fermat)==9 and all(0 in triple for triple in fermat)
    print('degree 48, leading coefficient 269, no factors of degree <=2 mod 5; nine F7 flexes')


def add(P,Q,p=None):
    if P is None or Q is None:
        return P if Q is None else Q
    x,y=P
    z,t=Q
    if x==z and (y+t==0 if p is None else (y+t)%p==0):
        return None
    a,b=(3*x*x,2*y) if P==Q else (t-y,z-x)
    m=F(a,b) if p is None else a*pow(b,-1,p)%p
    u=m*m-x-z
    v=m*(x-u)-y
    return (u,v) if p is None else (u%p,v%p)


def multiple(n,P,p=None):
    out=None
    while n:
        if n%2:
            out=add(out,P,p)
        P=add(P,P,p)
        n//=2
    return out


def check_named():
    p=29
    b=F(2197,137)
    e,c=-9,4
    H=c*(1+b)+e
    D=H**2-4*(c+1)*c*b
    ratio=F(13,7)
    assert (1-e)*b/(b-e) == ratio**3 and D==F(41579489,18769)
    red=lambda a: a.numerator*pow(a.denominator,-1,p)%p
    scale=25
    assert (16*red(D)-1088*scale**6)%p==0
    gen=(25,3)
    logs={multiple(i,gen,p):i for i in range(30)}
    assert len(logs)==30 and multiple(30,gen,p) is None
    A,B=(-8,24),(16,72)
    assert [logs[x%p,y%p] for x,y in (A,B)]==[5,24]
    disk=[]
    for i,j in product(range(3),repeat=2):
        if i==j==2:
            disk.append(0)
            continue
        a=(1,b,c)[i]
        t=(0,e,-1)[j]
        if i==2:
            Y=4*(2*(c+1)*t-H)
        elif j==2:
            Y=4*(H-2*(c+1)*a)
        else:
            Y=4*(2*(c+1)*a*t-H*(a+t)+2*c*b)/(a-t)
        y=red(Y)*pow(scale,-3,p)%p
        x=pow((y*y-1088)%p,19,p)
        disk.append(logs[x,y])
    assert disk==[14,26,2,4,16,28,18,12,0]
    # Independent evaluation on the moving, unperturbed b=b0 grid via exact
    # packet products. The ordinate of a slot is 4*(own-other-other),
    # where each term is its opposite complementary pair of CUBE VALUES.
    q=29**3
    P=[q,b*q,c]
    C=[0,e*q,-1]
    cells=[[a-t for t in C] for a in P]
    raw={}
    for t in permutations(range(3)):
        u=[cells[(i+1)%3][t[(i+2)%3]]*cells[(i+2)%3][t[(i+1)%3]] for i in range(3)]
        for i in range(3):
            Y=4*(2*u[i]-sum(u))
            key=(i,t[i])
            assert raw.setdefault(key,Y)==Y
    # The packet convention may change all signs. Fix it by the first mark.
    sign=next(s for s in (1,-1) if red(F(s*raw[0,0],q))*pow(scale,-3,p)%p==multiple(disk[0],gen,p)[1])
    for h,v in enumerate(disk[:-1]):
        Y=red(F(sign*raw[divmod(h,3)],q))*pow(scale,-3,p)%p
        assert Y==multiple(v,gen,p)[1]
    z=[]
    for T in (A,B):
        X,Y=multiple(30,T)
        t=-X/Y
        assert t.numerator%29==0
        z.append(red(t/29))
    assert (z[0]+z[1])%29 != 0
    for other, annihilator in [(1152921504606848023,1152921503802095559),
                               (2305843009213695023,2305843009213695024)]:
        assert gcd(annihilator,145)==1
        left,right=[(x%other,y%other) for x,y in (A,B)]
        assert all(multiple(annihilator,T,other) is None for T in (left,right))
        R=add(multiple(4,left,other),multiple(5,right,other),other)
        assert R is not None and R[0] and R[1]
    print('class 68, 29-adic disk logs',disk,'formal units of 30A,30B',z)


C2 = ((1,0,0),(0,3,0),(-1,-1,0),(-1,-3,0),(-1,0,1),
      (1,2,0),(-1,-3,1),(1,2,1),(0,-2,0))


def eisen_mul(a,b):
    x,y=a
    z,t=b
    return x*z-y*t,x*t+y*z-y*t


def eisen_norm(a):
    x,y=a
    return x*x-x*y+y*y


def projection_integer(P,W,board):
    def minor(v):
        return sub(mul(v[1],W[0]),mul(v[0],W[1]))
    d=[minor(v) for v in P]
    if (0,0) in d:
        return gcd(*(eisen_norm(minor(v)) for v in board))
    cubes=[eisen_mul(z,eisen_mul(z,z)) for z in d]
    return eisen_norm(plus(plus(*cubes[:2]),cubes[2]))


def test_c2():
    from math import lcm
    from sympy import factorint
    v=C2
    assert len(set(v))==9
    def det(u,z):
        return u[0]*z[1]-u[1]*z[0]
    def tt(u):
        a,b,c=u
        return a,b,c%2
    def tsum(u,z):
        return tt(plus(u,z))
    def tdiff(u,z):
        return tt(sub(u,z))
    assert not any(tt(mul(-1,u)) in v for u in v)
    av=additive(v)
    rects=[tdiff(tsum(av[i,j],av[k,l]),tsum(av[i,l],av[k,j]))
           for (i,k),(j,l) in product(combinations(range(3),2),repeat=2)]
    assert all(r!=(0,0,0) for r in rects)
    # Independent character enumeration in actual Z² x C2, including negatives.
    # Projection on the product-one torus by direct dot product with its kernel.
    from sympy import Matrix
    incidence=Matrix([[int(i in line) for i in range(9)] for line in PACKETS])
    kern=incidence.nullspace()
    seen={}
    for i,j in product(range(9),repeat=2):
        for s,t in product((-1,1), repeat=2):
            u,z=tt(mul(s,v[i])),tt(mul(t,v[j]))
            total=tsum(u,z)
            if total==(0,0,0):
                continue
            key=total,tuple(s*c[i]+t*c[j] for c in kern)
            pair=frozenset((u,z))
            assert seen.setdefault(key,pair)==pair
    caps={}
    unit_phases=((1,0),(0,1),(-1,-1))
    for corner in av:
        indices=additive(tuple(range(9)))
        high={i for (r,c),i in indices.items() if (r,c)==corner or
              (r!=corner[0] and c!=corner[1])}
        highlines=[line for line in PACKETS if set(line)<=high]
        lowpairs=[sorted(set(line)-high) for line in PACKETS if len(set(line)&high)==1]
        assert len(highlines)==2 and len(lowpairs)==4
        m=gcd(*(det(v[i],v[j]) for i,j in combinations(high,2)))
        assert m==1
        # Since free projections generate Z², a torsion-free high subgroup
        # must be the graph of one of the four characters Z² -> C2.
        graphs=[(a,b) for a,b in product(range(2),repeat=2) if
                all((a*v[i][0]+b*v[i][1]-v[i][2])%2==0 for i in high)]
        if not graphs:
            continue
        per_cross=[]
        for i,j in lowpairs:
            phases=[]
            for e in unit_phases:
                W=tuple(plus((x,0),mul(z,e)) for x,z in zip(v[i][:2],v[j][:2]))
                if W==((0,0),(0,0)):
                    continue
                phases.append(gcd(*(projection_integer([v[k] for k in L],W,v)
                                    for L in highlines)))
            per_cross.append(lcm(*phases) if phases else 1)
        caps[corner]=gcd(*per_cross)
    print('C2 rectangle words',rects,'single-cross prime divisors',
          {c:factorint(k) for c,k in caps.items()})
    return caps


def check_free_singletons():
    from math import lcm
    from sympy import Poly, resultant, symbols
    w = symbols('w')
    relation = Poly(w**2+w+1,w)
    board = ((1,0),(0,6),(-1,-4),(-1,-2),(-1,1),(-1,-2),
             (0,-4),(1,1),(-1,-5))
    assert not signed_pair_failure(board) and not direct_failure(board) and not rectangle(board)
    indices = additive(tuple(range(9)))
    caps = []
    for row,col in product(range(3),repeat=2):
        high = {i for (r,c),i in indices.items() if ((r==row)==(c==col))}
        full = [line for line in PACKETS if set(line)<=high]
        low = [sorted(set(line)-high) for line in PACKETS if len(set(line)&high)==1]
        assert len(full)==2 and len(low)==4
        per_pair = []
        for i,j in low:
            phases = []
            for (a,b),phase in zip(((1,0),(0,1),(-1,-1)), (1,w,-1-w)):
                vec = tuple((x+a*y,b*y) for x,y in zip(board[i],board[j]))
                left,right = [x+phase*y for x,y in zip(board[i],board[j])]
                def minor(k):
                    x,y=board[k]
                    return Poly(left*y-right*x,w).rem(relation).as_expr()
                def norm(x):
                    return abs(int(resultant(relation.as_expr(),x,w)))
                per_line=[]
                for line in full:
                    d=[minor(k) for k in line]
                    independent=(gcd(*(norm(minor(k)) for k in range(9))) if 0 in d
                                 else norm(sum(z**3 for z in d)))
                    value=projection_integer([board[k] for k in line],vec,board)
                    assert value==independent and value>0
                    per_line.append(value)
                phases.append(gcd(*per_line))
            per_pair.append(lcm(*phases))
        caps.append(gcd(*per_pair))
    assert caps==[4,4,1,1,9,4,1,1,100]
    print('free determinant-six singleton norm caps in additive order',caps)


def check_gram():
    from pathlib import Path
    from runpy import run_path
    source=Path(__file__).resolve().parents[2]/'classical/rank2-uniform/part2_model_check.py'
    points=run_path(str(source))['BOARD']
    slots=additive(tuple(range(9)))
    for t in (F(0),F(1,100000000)):
        v=list(points)
        v[0]=(100*(1-2*t-3*t*t)/(1+3*t*t),-400*t/(1+3*t*t))
        packet=[None]*9
        for (r,c),i in slots.items():
            packet[i]=v[3*r+c]
        assert not signed_pair_failure(packet) and not rectangle(packet)
        assert not direct_failure(packet)
    print('unequal Gram witness passes signed-pair and rectangle tests at both parameters')


def check_chart_and_cycle():
    from math import prod
    A,V=(-8,24),(16,72)
    u,v=F(A[0],V[0]), F(A[1],V[1])
    k=(u**3-1)/(v*v-1)
    scale=F(V[0]**2,V[1])
    assert (scale**2*k,scale**3*k*k)==V
    assert (scale**2*u*k,scale**3*v*k*k)==A
    assert scale**6*k**3*(k-1)==1088

    primes=(5,11,17)
    m=6*prod(p**4 for p in primes)
    ell=101
    indices=additive(tuple(range(9)))
    logs={i: -(ell//3)+3*r+c for (r,c),i in indices.items()}
    cycle=(1,-1,0,-1,1,0,0,0,0)
    board=[(1,0)]
    for i in range(1,8):
        residue=(logs[i]*pow(logs[0],-1,ell)-cycle[i])*pow(m,-1,ell)%ell
        e=(cycle[i]+m*residue)%(m*ell)
        d=10**i
        board.append((e+m*ell*d,m*ell*d*d))
    board.append((0,1))
    for (a,b),c in zip(board,cycle):
        assert (a-c)%m==0
    assert all((a*logs[0]+b*logs[8]-logs[i])%ell==0
               for i,(a,b) in enumerate(board))
    assert not signed_pair_failure(board) and not direct_failure(board) and not rectangle(board)
    for i,j,k0 in permutations(range(9),3):
        for sign in (-1,1):
            a,b=plus(board[i],mul(sign,board[j]))
            c,d=board[k0]
            assert a*d!=b*c
    print('rational twist chart restores 68; pinned cycle passes at 5, 11, 17')


if __name__ == '__main__':
    check_leaves()
    cayley_certificate()
    check_named()
    check_free_singletons()
    check_gram()
    check_chart_and_cycle()
    assert sorted(test_c2().values())==[1,27]
