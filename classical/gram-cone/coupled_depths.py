"""Heron and perpendicular Fermat couplings. Heights and Schur tests are numerical."""
from collections import Counter
from csv import reader
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import acosh, gcd, log, prod
from pathlib import Path


@cache
def factors(n):
    n = abs(n)
    result = set()
    d = 2
    while d*d <= n:
        if n % d == 0:
            result.add(d)
            while n % d == 0:
                n //= d
        d = 3 if d == 2 else d+2
    if n > 1:
        result.add(n)
    return result


def v(a, p):
    if isinstance(a, F):
        return v(a.numerator, p)-v(a.denominator, p)
    assert a
    n = 0
    while a % p == 0:
        a //= p
        n += 1
    return n


def beta6(x, y, dy2):
    """Six times the local preferred excess for v(t1),v(t2),v((Y1-Y2)^2)."""
    h, k = max(-x, 0), max(-y, 0)
    return 0 if h != k else max(0, 3*dy2-6*min(x, y)-3*h)


def sixth_depth(t, p):
    return max(0, -v(t, p))


@cache
def height(t):
    if t == 0:
        return 0.
    h = log(max(abs(t.numerator), t.denominator))/6
    h += max(0, 2-max(0, v(t, 2)))*log(2)/6
    if v(t, 3) == 0:
        order = 1.5 if t == -1 else min(v(t+1, 3), 1.5)
        h -= order*log(3)/6
    a, b = float(t), 1.
    for iteration in range(18):
        scale = max(abs(a), abs(b))
        a, b = a/scale, b/scale
        a, b = a*(a-8*b)**3, 64*b*(a+b)**3
        h += log(max(abs(a), abs(b))/64)/(6*4**(iteration+1))
    return h


def label_distance(t):
    # f and its reciprocal solve A X² + B X + A = 0 after primitive reduction.
    a, b = t.numerator, -2*t.numerator-4*t.denominator
    content = gcd(a, b)
    a, b = abs(a)//content, abs(b)//content
    return (log(a)+(acosh(b/(2*a)) if b > 2*a else 0.))/6


SCALE = 10000
LN2_LOW, LN2_HIGH = F(69314718,10**8), F(69314719,10**8)


def ceiling(q):
    return -((-q.numerator)//q.denominator)


@cache
def height_interval(t):
    """Canonical height in integer ticks, by three exact duplications."""
    if t == 0:
        return 0,0
    a,b = t.as_integer_ratio()
    for _ in range(3):
        a,b = a*(a-8*b)**3,64*b*(a+b)**3
        content = gcd(a,b)
        a,b = a//content,b//content
    bits = max(abs(a),abs(b)).bit_length()
    lo = ((bits-1)*LN2_LOW/6-F(677,1000))*SCALE/64
    hi = (bits*LN2_HIGH/6+F(367,1000))*SCALE/64
    return lo.numerator//lo.denominator, ceiling(hi)


@cache
def log_upper(p):
    return (p**128).bit_length()*LN2_HIGH/128


def det(a):
    if len(a) == 1:
        return a[0][0]
    return sum((-1)**j*t*det([row[:j]+row[j+1:] for row in a[1:]])
               for j, t in enumerate(a[0]))


def positive_box(indices, heights, edges, tolerance=1e-6):
    pairs = list(combinations(range(len(indices)), 2))
    for values in product(*(set(edges[tuple(sorted((indices[i], indices[j])))])
                            for i, j in pairs)):
        matrix = [[0.]*len(indices) for _ in indices]
        for i, index in enumerate(indices):
            matrix[i][i] = heights[index]
        for (i, j), entry in zip(pairs, values):
            matrix[i][j] = matrix[j][i] = entry
        if any(det([row[:k] for row in matrix[:k]]) <= tolerance
               for k in range(1, len(indices)+1)):
            return False
    return True


def explore(m, roots, primes, counts):
    P, Q = m[::3], [m[0]-x for x in m[:3]]
    s = sum(P)-sum(Q)
    s2 = sum(a*b for a,b in combinations(P,2))-sum(a*b for a,b in combinations(Q,2))
    D = s2**2-4*s*(prod(P)-prod(Q))
    assert D and all(m[3*i+j] == P[i]-Q[j] for i,j in product(range(3),repeat=2))
    for a,b in combinations(P+Q,2):
        ha,hb = (s*x*x-s2*x+prod(P)-prod(Q) for x in (a,b))
        lab = ha+hb-s*(a-b)**2
        assert lab**2-4*ha*hb == D*(a-b)**2
        assert (2*s*a-s2)*(2*s*b-s2)-D == 2*s*lab
    arms, ordinates, points, heights = {}, {}, {}, {}
    distances, edge_sizes, uncertainty, shifts = {}, {}, {}, {}
    certified_diagonals = {}
    for k in range(9):
        i,j = divmod(k,3)
        row = [3*i+b for b in range(3) if j != b]
        col = [3*a+j for a in range(3) if i != a]
        arms[k] = prod(m[u] for u in row+col)
        ordinates[k] = prod(m[u] for u in row)+prod(m[u] for u in col)-s*m[k]
        assert ordinates[k]**2 == D+4*arms[k]
        if roots is not None:
            t = F(4*arms[k], D)
            heights[k] = height(t)
            certified_diagonals[k] = height_interval(t)
            distances[i,j+3] = label_distance(t)
            if all(roots[u] > 0 for u in row+col):
                points[k] = (4*prod(roots[u] for u in row+col), 4*ordinates[k])
    for transpose in (False, True):
        lines = [[3*j+i if transpose else 3*i+j for j in range(3)] for i in range(3)]
        for a,b in combinations(range(3),2):
            left, right = lines[a], lines[b]
            g = m[right[0]]-m[left[0]]
            assert g and all(m[y]-m[x] == g for x,y in zip(left,right))
            mixed = F(4*prod(m[u] for u in left+right), D*g*g)
            gap_translates = [F(4*m[k]*m[l],g*g) for k,l in zip(left,right)]
            assert mixed == F(g**4,16*D)*prod(gap_translates)
            if roots is not None:
                off = 3 if transpose else 0
                distances[a+off,b+off] = label_distance(mixed)
            for k,l in zip(left,right):
                pair = tuple(sorted((k,l)))
                tk, tl = F(4*arms[k],D), F(4*arms[l],D)
                dy2 = F((ordinates[k]-ordinates[l])**2,D)
                assert mixed == tk*tl/dy2
                minus = plus = 0.
                lower_ticks = upper_ticks = 0
                for p in primes:
                    bm = beta6(v(tk,p), v(tl,p), v(dy2,p))
                    assert bm == 3*(sixth_depth(mixed,p)-min(sixth_depth(tk,p),sixth_depth(tl,p)))
                    counts['cell valuations'] += 1
                    if bm:
                        counts['positive cell bonuses'] += 1
                    if bm and p % 3 == 1 and k in points and l in points:
                        x, y = points[k][0], points[l][0]
                        assert v(x,p) == v(y,p)
                        equal = ((x-y) // p**v(x,p)) % p == 0
                        change = bm*log(p)/12
                        ticks = ceiling(bm*log_upper(p)*SCALE/12)
                        if equal:
                            plus += change
                            upper_ticks += ticks
                        else:
                            minus += change
                            lower_ticks += ticks
                if roots is not None:
                    edge_sizes[pair] = distances[a+off,b+off]+3.38
                    uncertainty[pair] = minus, plus
                    shifts[pair] = lower_ticks, upper_ticks
            for i,j in combinations(range(3),2):
                A,B,C,E = (m[k] for k in (left[i],right[i],left[j],right[j]))
                delta = C-A
                tx, ty = F(-4*A*g,B*B), F(-4*C*g,E*E)
                dy = F(2*A,B)-F(2*C,E)
                opposite = F(4*A*C,delta**2), F(4*B*E,delta**2)
                assert tx*ty/dy**2 == opposite[0]
                for p in primes:
                    bonus = beta6(v(tx,p), v(ty,p), 2*v(dy,p))
                    depth = min(sixth_depth(t,p) for t in opposite)
                    assert bonus == 3*depth == 6*max(0,v(delta,p)-max(v(t,p) for t in (A,B,C,E)))
                    counts['gap valuations'] += 1
                    if bonus:
                        counts['positive gap bonuses'] += 1
    if roots is None:
        return
    def dist(i,j):
        return distances[tuple(sorted((i,j)))]
    for positive in combinations(range(6),3):
        for negative in combinations([k for k in range(6) if k not in positive],2):
            lhs = sum(dist(i,j) for i,j in combinations(positive,2))+dist(*negative)
            assert lhs <= sum(dist(i,j) for i in positive for j in negative)+1e-8
            counts['pentagons'] += 1
    phase_free, metric, certified = {}, {}, {}
    for i,j in combinations(sorted(points),2):
        x,y = points[i]
        u,w = points[j]
        if x != u:
            slope = F(y+w,x-u)
        elif y == -w:
            slope = F(3*x*x,2*y)
        else:
            assert y == w
            slope = None
        diff_t = F(0) if slope is None else (slope**2-x-u)**3/(16*D)
        diff = height(diff_t)
        pairing = (heights[i]+heights[j]-diff)/2
        edge = i,j
        li,ui = certified_diagonals[i]
        lj,uj = certified_diagonals[j]
        ld,ud = height_interval(diff_t)
        down,up = shifts.get(edge,(0,0))
        certified[edge] = (li+lj-ud)//2-down, (ui+uj-ld+1)//2+up
        if edge in edge_sizes:
            cap = edge_sizes[edge]
            assert -cap-1e-8 <= pairing <= cap/2+1e-8
            minus,plus = uncertainty[edge]
            phase_free[edge] = (pairing-minus,pairing+plus)
            metric[edge] = (-cap,cap/2)
            counts['rational axial pairings'] += 1
        else:
            phase_free[edge] = metric[edge] = (pairing,pairing)
    for n in (3,4):
        lower = {k: interval[0] for k,interval in certified_diagonals.items()}
        counts[f'certified mixed PD {n} with axial edge'] += any(
            any(pair in edge_sizes for pair in combinations(ids,2)) and
            positive_box(ids,lower,certified,tolerance=0) for ids in combinations(sorted(points),n))
        for name,box in [('metric',metric),('mixed depths',phase_free)]:
            counts[f'{name}, PD {n}'] += any(positive_box(ids,heights,box)
                                               for ids in combinations(sorted(points),n))
            counts[f'{name}, PD {n} with axial edge'] += any(
                any(pair in edge_sizes for pair in combinations(ids,2)) and
                positive_box(ids,heights,box) for ids in combinations(sorted(points),n))


def main():
    # log 2 = 2 atanh(1/3). The geometric tail bounds all omitted terms.
    partial = sum(2*F(1,3)**(2*k+1)/(2*k+1) for k in range(10))
    assert LN2_LOW < partial < partial+2*F(1,3)**21/(21*(1-F(1,9))) < LN2_HIGH
    for cut in product(range(2),repeat=5):
        d = lambda i,j: abs(cut[i]-cut[j])
        assert sum(d(i,j) for i,j in ((0,1),(1,2),(0,2),(3,4))) <= sum(
            d(i,j) for i in range(3) for j in (3,4))
    counts = Counter()
    path = Path(__file__).resolve().parents[2]/'barrier/programme-a/archive.csv'
    with path.open() as f:
        for _,*raw in reader(f):
            roots = list(map(int,raw))
            m = [x**3 if x > 0 else -x for x in roots]
            primes = set()
            for x in m+list(a-b for side in [m[:3],m[::3]] for a,b in combinations(side,2)):
                primes.update(factors(x))
            explore(m,roots,sorted(primes-{2,3}),counts)
            counts['boards'] += 1
    assert counts['boards'] == 227
    for n in (3,4):
        assert counts[f'certified mixed PD {n} with axial edge'] == 227
        assert counts[f'mixed depths, PD {n} with axial edge'] == 227
        assert counts[f'mixed depths, PD {n}'] == 227
        assert counts[f'metric, PD {n} with axial edge'] == 0
        assert counts[f'metric, PD {n}'] == (227 if n == 3 else 0)
    print('Archived boards:',dict(sorted(counts.items())))
    counts = Counter()
    for p in (5,11,17,23,29,41):
        for n in (1,2,4,8):
            t = p**(3*n)
            for c in (2,3,6):
                m = [a+b for a in [1,2,t] for b in [0,t,c*t]]
                assert all(v(x,p)%3==0 for x in m)  # all units are cubes
                explore(m,None,[p],counts)
                opp = [sixth_depth(F(4*a*(a+t),t*t),p) for a in (1,2,t)]
                assert opp == [6*n,6*n,0]
                counts['boards'] += 1
    print('Synthetic local boards:',dict(sorted(counts.items())))


if __name__ == '__main__':
    main()
