"""Referee checks for PART2 sections 1-2 (coordinate cosets, translates, low degree).

1. Independent re-enumeration of the colour-partition certificate for joint coordinate curves
   (own set-partition generator, own filters), with the intermediate counts and the maximum
   number of fixed slots left by the rectangle condition alone.
2. K_{3,3} cycle-space bound on fixed Heron slots (curve 5, surface 3, threefold 1).
3. Symbolic identities behind the single-label argument: discriminant D(T) of the moving-label
   quadratic, D(Q_j) = (xy - AB)^2 after translation, the sum of the two column-pair ordinates.
4. Group structure of the nine flexes of U^3 + V^3 = W^3 with origin [1:0:1]: V = 0 is F[1-omega]
   and U = 0, W = 0 are its two other cosets; the three-cycle identity u * 1/(1-u) * (u-1)/u = -1.

Run from this folder:  nice -n 19 sage -python -B part2_coordinate.py
"""

from collections import Counter
from itertools import combinations

CELLS = [(i, j) for i in range(3) for j in range(3)]
LINES = [[(i, j) for j in range(3)] for i in range(3)] + [[(i, j) for i in range(3)] for j in range(3)]
ARMS = {c: [d for d in CELLS if d != c and (d[0] == c[0] or d[1] == c[1])] for c in CELLS}
RECTS = [((i, j), (i, k), (l, j), (l, k))
         for i, l in combinations(range(3), 2) for j, k in combinations(range(3), 2)]


def set_partitions(items):
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for part in set_partitions(rest):
        yield [[first]] + part
        for k in range(len(part)):
            yield part[:k] + [[first] + part[k]] + part[k + 1:]


def rectangle_ok(col):
    for a, b, c, d in RECTS:          # a=(i,j) b=(i,k) c=(l,j) d=(l,k); diagonals a-d and b-c
        if len({col[a], col[b], col[c], col[d]}) == 2:
            if not (col[a] == col[d] and col[b] == col[c]):
                return False
    return True


def partition_certificate():
    n = 0
    stats = Counter()
    worst_after_rect = 0
    for part in set_partitions(CELLS):
        n += 1
        col = {c: k for k, block in enumerate(part) for c in block}
        same = [sum(col[x] == col[y] for x, y in combinations(L, 2)) for L in LINES]
        if any(s == 3 for s in same):          # a fixed row or column
            continue
        gaps = sum(same)
        if gaps < 5:
            continue
        stats['5-6 fixed gaps, no fixed line'] += 1
        sig = Counter(tuple(sorted(col[d] for d in ARMS[c])) for c in CELLS)
        heron = max(sig.values())
        if gaps + heron >= 10:
            stats['enough equal arm signatures'] += 1
        if rectangle_ok(col):
            stats['rectangle condition alone'] += 1
            worst_after_rect = max(worst_after_rect, gaps + heron)
            if gaps + heron >= 10:
                stats['final survivors'] += 1
    print('set partitions of the nine cells:', n)
    print(dict(stats))
    print('max fixed slots (gaps + equal-signature Heron) after the rectangle condition:',
          worst_after_rect)
    assert n == 21147 and stats['final survivors'] == 0
    assert stats['5-6 fixed gaps, no fixed line'] == 1752
    assert stats['enough equal arm signatures'] == 204


def heron_slot_bounds():
    # cycle space of K_{3,3}: edges = cells (i,j) joining row-vertex i and column-vertex j
    def cycle_rank(edges):
        parent = {}

        def find(v):
            while parent.setdefault(v, v) != v:
                v = parent[v]
            return v
        comps = set()
        r = 0
        for i, j in edges:
            a, b = find(('r', i)), find(('c', j))
            if a == b:
                r += 1
            else:
                parent[a] = b
        return r
    best = {}
    for k in range(10):
        for S in combinations(CELLS, k):
            rest = [c for c in CELLS if c not in S]
            rank = 4 - cycle_rank(rest)
            best[rank] = max(best.get(rank, 0), k)
    # a subvariety of dimension e can fix S only if rank(S) <= 4 - e
    fix = {e: max(v for r, v in best.items() if r <= 4 - e) for e in (1, 2, 3)}
    print('max fixed Heron slots for dimension 1, 2, 3:', fix)
    assert fix == {1: 5, 2: 3, 3: 1}


def symbolic():
    from sage.all__sagemath_singular import QQ, PolynomialRing, CyclotomicField
    R = PolynomialRing(QQ, 'A,B,x,y,T,X')
    A, B, x, y, T, Xv = R.gens()
    h = Xv * (Xv - x) * (Xv - y) - (Xv - T) * (Xv - A) * (Xv - B)   # Q_j translated to 0
    a2 = h.coefficient({Xv: 2}); a1 = h.coefficient({Xv: 1}); a0 = h.coefficient({Xv: 0})
    assert h.degree(Xv) == 2
    D = a1**2 - 4 * a2 * a0
    assert D.coefficient({T: 2}) == (A - B)**2 and D.degree(T) == 2
    assert D.subs(T=0) == (x * y - A * B)**2
    S = A + B + T - x - y
    L1 = (A - x) * (A - y) + B * T - S * A          # Heron ordinate of cell (A, Q_j=0)
    L2 = (B - x) * (B - y) + A * T - S * B          # Heron ordinate of cell (B, Q_j=0)
    assert L1.coefficient({T: 1}) == B - A and L2.coefficient({T: 1}) == A - B
    assert L1 + L2 == 2 * (x * y - A * B)
    # each L^2 - 4 b e equals D on the line (same Heron discriminant for every cell)
    assert L1**2 - 4 * ((A - x) * (A - y)) * (B * T) == D
    print('single-label identities: OK')

    # chord construction on the plane cubic U^3 + V^3 = W^3 with origin O = [1:0:1] (a flex):
    # P + Q = third(O, third(P, Q)); for distinct P, Q on the cubic f(sP + tQ) = st(a s + b t),
    # so the third point of the chord is bP - aQ.
    K = CyclotomicField(3, 'w'); w = K.gen()
    P2 = PolynomialRing(K, 's,t'); s, t = P2.gens()

    def f(p):
        return p[0]**3 + p[1]**3 - p[2]**3

    def norm(p):
        p = [K(c) for c in p]
        k = next(c for c in p if c != 0)
        return tuple(c / k for c in p)

    def third(p, q):
        assert norm(p) != norm(q)
        g = f([s * a + t * b for a, b in zip(p, q)])
        a, b = g.monomial_coefficient(s**2 * t), g.monomial_coefficient(s * t**2)
        return norm([b * x - a * y for x, y in zip(p, q)])

    O = norm((1, 0, 1))

    def add(p, q):
        if norm(p) == O:
            return norm(q)
        if norm(q) == O:
            return norm(p)
        r = third(p, q)
        return O if r == O else third(O, r)

    flex = {'V=0': [(1, 0, 1), (w, 0, 1), (w**2, 0, 1)],
            'U=0': [(0, 1, 1), (0, w, 1), (0, w**2, 1)],
            'W=0': [(1, -1, 0), (1, -w, 0), (1, -w**2, 0)]}
    flex = {k: [norm(p) for p in v] for k, v in flex.items()}
    assert all(f(p) == 0 for v in flex.values() for p in v)
    sub = flex['V=0']
    assert add(sub[1], sub[2]) == O    # P2 = -P1; flexes have order 3, so V=0 is a subgroup
    for k in ('U=0', 'W=0'):
        for q in flex[k]:
            assert sorted(map(str, [add(q, p) for p in sub])) == sorted(map(str, flex[k]))
    assert set(flex['U=0']).isdisjoint(flex['W=0'])
    print('flex cosets of F[1-omega]: V=0 is the subgroup, U=0 and W=0 are its cosets: OK')
    Ru = PolynomialRing(QQ, 'u').fraction_field(); u = Ru.gen()
    assert u * (1 / (1 - u)) * ((u - 1) / u) == -1
    print('three-cycle identity: product = -1')


if __name__ == '__main__':
    partition_certificate()
    heron_slot_bounds()
    symbolic()
