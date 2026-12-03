"""Independent replay of the Albanese upper bound of stage0/gap-index/REPORT.md, Section 3.

Same eigensheaf formula as the report (Naie, Theorem 3.9; refereed in reviews/multiplicity),
different implementation and data: a random plane, the prime 10007, the quartic restricted
and factored on every line, contact points computed explicitly in GF(p^2), evaluation of
monomials at the actual points, and singularity / transversality checks by Groebner bases.

For a character with quartic weight m/6, n2 lines of weight 2/3 and n1 of weight 1/3 the
contribution is h^1(P^2, I_Z(k)), k = (2m + 2 n2 + n1)/3 - 3, where Z is the set of triple
points with three heavy lines and, for m = 5 only, the two contacts of each heavy cell line.
Ranks over a finite field bound the characteristic-zero ranks from below, so the totals
below are upper bounds for the irregularity of the joint cover.

Run: sage -python check_albanese.py
"""

from collections import Counter
from itertools import combinations
from math import comb
import random

from sage.all__sagemath_singular import GF, PolynomialRing, matrix, vector

random.seed(7)
p = 10007
F = GF(p)
F2 = GF(p**2, 'g')
R = PolynomialRing(F, 'x,y,z')
x, y, z = R.gens()

LABELS = range(6)
EDGES = list(combinations(LABELS, 2))
CELLS = [e for e in EDGES if e[0] < 3 <= e[1]]
GAPS = [e for e in EDGES if e not in CELLS]
BIT = {e: 1 << i for i, e in enumerate(EDGES)}

while True:
    forms = [sum(F(random.randint(-50, 50)) * v for v in (x, y, z)) for _ in LABELS]
    lines = {e: forms[e[0]] - forms[e[1]] for e in EDGES}
    coeff = {e: vector(F, [lines[e].monomial_coefficient(v) for v in (x, y, z)]) for e in EDGES}
    if all(c != 0 for c in coeff.values()) and len({tuple(c / c[c.nonzero_positions()[0]]) for c in coeff.values()}) == 15:
        break
P0, P1, P2, Q0, Q1, Q2 = forms
S = P0 + P1 + P2 - Q0 - Q1 - Q2
E2 = (P0 * P1 + P0 * P2 + P1 * P2) - (Q0 * Q1 + Q0 * Q2 + Q1 * Q2)
E3 = P0 * P1 * P2 - Q0 * Q1 * Q2
D = E2**2 - 4 * S * E3

# the plane quartic is smooth
sing = R.ideal([D, D.derivative(x), D.derivative(y), D.derivative(z)])
assert sing.dimension() == 0  # only the irrelevant ideal: projectively empty
print('plane quartic smooth:', True)


def meet(e, f):
    a, b = coeff[e], coeff[f]
    return vector(F, [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]])


def on(e, pt):
    return coeff[e].dot_product(pt) == 0


# arrangement: triple points exactly for triangles, ordinary double points otherwise, off the quartic
triple = {}
for e, f in combinations(EDGES, 2):
    pt = meet(e, f)
    assert pt != 0 and D(*pt) != 0
    through = {g for g in EDGES if on(g, pt)}
    if set(e) & set(f):
        tri = tuple(sorted(set(e) | set(f)))
        assert through == set(combinations(tri, 2))
        triple[tri] = pt
    else:
        assert through == {e, f}
assert len(triple) == 20


def param(e):
    """two points spanning the line e."""
    c = coeff[e]
    i = c.nonzero_positions()[0]
    basis = []
    for j in range(3):
        if j == i:
            continue
        v = [F(0)] * 3
        v[j] = F(1)
        v[i] = -c[j] / c[i]
        basis.append(vector(F, v))
    return basis


T = PolynomialRing(F, 's,t')
s_, t_ = T.gens()
contacts = {}
for e in EDGES:
    u, v = param(e)
    restr = D(*[u[k] * s_ + v[k] * t_ for k in range(3)])
    assert restr != 0
    fac = restr.factor()
    if e in GAPS:
        assert all(mult == 1 for _, mult in fac), e   # gap lines meet the quartic transversally
        continue
    # cell line: restriction is the square of a squarefree quadratic with two distinct roots
    assert all(mult % 2 == 0 for _, mult in fac), e
    quad = 1
    for f_, mult in fac:
        quad *= f_**(mult // 2)
    assert quad.total_degree() == 2 and all(mult == 1 for _, mult in quad.factor())
    U = PolynomialRing(F2, 'w')
    w = U.gen()
    roots = U(quad(w, 1)).roots(multiplicities=False)
    pts = []
    if quad(1, 0) == 0:   # root at t = 0
        pts.append(vector(F2, list(u)))
    pts += [vector(F2, [F2(u[k]) * r + F2(v[k]) for k in range(3)]) for r in roots]
    assert len(pts) == 2 and pts[0] != pts[1]
    for q in pts:
        assert sum(F2(coeff[e][k]) * q[k] for k in range(3)) == 0 and D.change_ring(F2)(*q) == 0
    contacts[e] = pts
print('arrangement checks: 20 triple points, double points elsewhere, 9 cell lines bitangent, gaps transverse')


def monomials(k):
    return [(a, b, k - a - b) for a in range(k + 1) for b in range(k + 1 - a)]


cache = {}


def defect(points, k):
    if k < 0:
        return len(points)
    key = (tuple(sorted(points)), k)
    if key not in cache:
        rows = []
        for name in points:
            q = POINTS[name]
            rows.append([q[0]**a * q[1]**b * q[2]**c for a, b, c in monomials(k)])
        cache[key] = len(points) - matrix(F2, rows).rank()
    return cache[key]


POINTS = {('t', tri): vector(F2, list(pt)) for tri, pt in triple.items()}
for e, pts in contacts.items():
    POINTS[('c', e, 0)], POINTS[('c', e, 1)] = pts

total = Counter()
supports = Counter()
by_cover = Counter()
covers = {
    'one gap': {(0, 1)},
    'two gaps': {(0, 1), (1, 2)},
    'one axis': {(0, 1), (1, 2), (0, 2)},
    'six gaps': set(GAPS),
}
for heavy_mask in range(1, 1 << 15):
    heavy = [e for e in EDGES if heavy_mask & BIT[e]]
    hs = set(heavy)
    tri_pts = [('t', tri) for tri in triple if set(combinations(tri, 2)) <= hs]
    n2 = len(heavy)
    for m in range(6):
        pts = list(tri_pts)
        if m == 5:
            pts += [('c', e, i) for e in heavy if e in CELLS for i in (0, 1)]
        if not pts:
            continue
        for n1 in range(0, 16 - n2):
            if (2 * m + 2 * n2 + n1) % 3:
                continue
            k = (2 * m + 2 * n2 + n1) // 3 - 3
            d = defect(pts, k)
            if d == 0:
                break   # evaluation stays surjective in higher degree
            total[(m, n2, n1, len(pts), k, d)] += comb(15 - n2, n1)
            if m == 5:
                supports[frozenset(heavy)] += 1
            if m == 0:
                for name, allowed in covers.items():
                    if hs <= set(CELLS) | allowed:
                        free = len(set(CELLS) | allowed) - n2
                        if free >= n1:
                            by_cover[name] += d * comb(free, n1)

for key in sorted(total):
    print('(m, n2, n1, |Z|, k, defect) =', key, ' characters:', total[key])
print('per cover (m = 0):', dict(by_cover))
mixed = {frozenset({g} | {e for e in CELLS if set(e) & set(g)}) for g in GAPS}
arms = {frozenset(e for e in CELLS if (c[0] in e) != (c[1] in e)) for c in CELLS}
assert set(supports) == mixed | arms
print('m = 5 supports: the 9 cell-arm tetrads and the 6 sets (gap + its six incident cells)')
print('joint total:', sum(k[-1] * v for k, v in total.items()))
assert dict(by_cover) == {'one gap': 3, 'two gaps': 6, 'one axis': 13, 'six gaps': 35}
assert sum(k[-1] * v for k, v in total.items()) == 50
