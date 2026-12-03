"""Referee check 1: rank table, sharp Habegger index, coset spans and degrees.

Independent of classical/geometry/graph_certificate.py: no graph components or
spanning-tree shortcuts are used for the table; ranks are exact ranks of the
character matrix of the torus U of Cayley values, and the degree uses exact
determinants of an integral cycle basis.

Habegger's definition (Invent. Math. 176 (2009), Introduction):
  X^{oa,[s]} = X minus all irreducible Y in a coset H with
               dim Y >= max(1, s + dim H - dim A + 1).
For a quotient with q-dimensional target the generic fibre through a very
general point has dimension k - rho, rho = generic image dimension.
"""

from itertools import combinations, product
from math import factorial, gcd
from fractions import Fraction

from common import (CELLS, EVEN, ODD, TRANSVERSALS, TORUS_ROWS, cells_of,
                    det_int, nullspace_frac, rank_frac)


def integral_cycle_basis(rows, ncol):
    """A Z-basis of ker_Z(rows), found among {-1,0,1} kernel vectors and
    certified saturated (gcd of maximal minors equal to 1)."""
    dim = ncol - rank_frac(rows)
    kernel_small = [v for v in product((-1, 0, 1), repeat=ncol)
                    if any(v) and all(sum(a * b for a, b in zip(r, v)) == 0 for r in rows)]
    basis = []
    for v in kernel_small:
        if rank_frac(basis + [list(v)]) > len(basis):
            basis.append(list(v))
        if len(basis) == dim:
            break
    minors = [det_int([[basis[k][i] for k in range(dim)] for i in I])
              for I in combinations(range(ncol), dim)]
    g = 0
    for m in minors:
        g = gcd(g, m)
    assert g == 1, 'basis not saturated'
    return basis, kernel_small


def analyse(name, rows, ncol, k):
    basis, small = integral_cycle_basis(rows, ncol)
    assert len(basis) == k, (name, len(basis))
    # C[e] = row e of the cocharacter basis matrix = character r_e on U.
    C = [[basis[t][e] for t in range(k)] for e in range(ncol)]

    # minimal generic image dimension for coordinate quotients of each size q
    table = []
    for q in range(ncol + 1):
        table.append(min(rank_frac([C[e] for e in Q]) for Q in combinations(range(ncol), q)))

    # sharp index: least s such that no quotient has generic fibre dimension
    # f = k - rho >= max(1, s - q + 1).  rho >= table[q] for EVERY quotient of
    # dimension q (common-independent-set lemma, checked in jacobian_fp.py),
    # with equality for some coordinate quotient, so the table decides.
    def open_nonempty(s):
        return all(not (k - table[q] >= max(1, s - q + 1)) for q in range(ncol + 1))

    s0 = next(s for s in range(0, ncol + 1) if open_nonempty(s))

    # minimal dimension of a coset containing a d-fold through a very general point
    spans = []
    for d in range(1, k + 1):
        qmax = max(q for q in range(ncol + 1) if k - table[q] >= d)
        spans.append(ncol - qmax)

    # primitive, pairwise non-proportional characters
    primitive = all(any(abs(v[e]) == 1 for v in small) for e in range(ncol))
    nonprop = all(rank_frac([C[e], C[f]]) == 2 for e, f in combinations(range(ncol), 2))

    # degree: L^k [V] = k! * sum_I deg(pr_I),  deg(pr_I) = 3^ncol |det C_I| / 3^k
    dets = [abs(det_int([C[e] for e in I])) for I in combinations(range(ncol), k)]
    dominant = sum(1 for d in dets if d)
    degree = factorial(k) * sum(Fraction(3 ** ncol * d, 3 ** k) for d in dets)
    assert degree.denominator == 1
    return dict(table=table, s0=s0, spans=spans, primitive=primitive, nonprop=nonprop,
                dominant=dominant, det_values=sorted(set(dets)), degree=int(degree), C=C)


def kirchhoff_k33():
    """Number of spanning trees of the transversal graph by the matrix-tree theorem."""
    verts = EVEN + ODD
    edges = []
    for c in CELLS:
        ends = [v for v in verts if c in cells_of(v)]
        assert len(ends) == 2 and (ends[0] in EVEN) != (ends[1] in EVEN)
        edges.append(tuple(verts.index(v) for v in ends))
    lap = [[0] * 6 for _ in range(6)]
    for a, b in edges:
        lap[a][a] += 1
        lap[b][b] += 1
        lap[a][b] -= 1
        lap[b][a] -= 1
    reduced = [row[1:] for row in lap[1:]]
    return det_int(reduced), edges


if __name__ == '__main__':
    # incidence facts: each cell on one even and one odd transversal, each
    # even/odd pair sharing exactly one cell (so the graph is K_{3,3})
    for c in CELLS:
        assert sum(c in cells_of(t) for t in EVEN) == 1 and sum(c in cells_of(t) for t in ODD) == 1
    for te in EVEN:
        for to in ODD:
            assert len(set(cells_of(te)) & set(cells_of(to))) == 1
    trees, _ = kirchhoff_k33()

    grid = analyse('grid', TORUS_ROWS, 9, 4)
    packet = analyse('packet', [[1, 1, 1]], 3, 2)

    print('grid: minimal image dimension by q =', grid['table'])
    print('grid: sharp index s0 =', grid['s0'])
    print('grid: minimal coset dimension through a very general point, d = 1..4:', grid['spans'])
    print('grid: characters primitive:', grid['primitive'], ' pairwise non-proportional:', grid['nonprop'])
    print('grid: dominant 4-coordinate projections:', grid['dominant'], ' |det| values:', grid['det_values'])
    print('grid: spanning trees (matrix-tree theorem):', trees)
    print('grid: L^4.[W] =', grid['degree'], ' Segre (3L)^4.[W] =', 3 ** 4 * grid['degree'])
    print('packet: minimal image dimension by q =', packet['table'])
    print('packet: sharp index s0 =', packet['s0'], ' coset spans:', packet['spans'])
    print('packet: L^2.[S] =', packet['degree'], ' Segre (3L)^2.[S] =', 9 * packet['degree'])

    assert grid['table'] == [0, 1, 2, 2, 3, 3, 4, 4, 4, 4]
    assert grid['s0'] == 6 and grid['spans'] == [4, 6, 8, 9]
    assert grid['primitive'] and grid['nonprop']
    assert grid['dominant'] == 81 == trees and grid['det_values'] == [0, 1]
    assert grid['degree'] == 472392
    assert packet['table'] == [0, 1, 2, 2] and packet['s0'] == 2 and packet['degree'] == 18
    print('all assertions passed')
