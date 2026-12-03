"""Referee checks (part 4): boundary signed supports, the degree-12 cross, and the 27 budget.

(1) Signed boundary supports, independently of boundary_certificate.py: the
    feasible sign patterns are computed as the sign vectors of integer
    circulations of K_{3,3} (edge (u, v), u even, v odd, oriented u -> v), i.e.
    of integer combinations of a cycle basis with coefficients in [-4, 4].
    Then, for each pattern, the zero edges that become loops after
    contracting the support, and the pairs of zero edges that are both loops or
    are parallel non-loops.
(2) The degree-12 non-physical cross: Delta and the cell traces l_ij at
    P = (20, 20, 25), Q = (0, 0, 9), recomputed with this folder's code.
(3) The degree budget behind deg_L >= 27 (PART3 section 3), as finite
    statements over degree boards with total excess <= 8 (sum of degrees <= 26):
    * form (2,0,2), even degrees: some packet is (2,2,4) or a full degree-two packet;
    * form (2,-1,2), degrees in {2,3,5,6,...} (no 4): some packet is (2,2,3) or (2,3,3),
      or some row and some column are full degree-two packets;
    * form (2,b,3): with all degree-two slots in different rows, a row (2,3,3) or
      the excess is at least 9;
    * form (2,b,c >= 4): at least five degree-two slots, so two share a row.
"""

from collections import Counter
from itertools import combinations, product

EDGES = [(u, v) for u in range(3) for v in range(3, 6)]


def cycle_basis():
    rows = [[(1 if u == w else 0) - (1 if v == w else 0) for (u, v) in EDGES] for w in range(6)]
    basis = []
    from fractions import Fraction
    from sympy import Matrix
    ns = Matrix(rows).nullspace()
    for vec in ns:
        den = 1
        for x in vec:
            den = den * Fraction(x).denominator // __import__('math').gcd(den, Fraction(x).denominator)
        basis.append([int(x * den) for x in vec])
    return basis


def signed_supports():
    basis = cycle_basis()
    signs = set()
    for k in product(range(-4, 5), repeat=4):
        z = [sum(k[t] * basis[t][e] for t in range(4)) for e in range(9)]
        signs.add(tuple((x > 0) - (x < 0) for x in z))
    return signs


def components(edge_ids):
    parent = list(range(6))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for e in edge_ids:
        u, v = EDGES[e]
        parent[find(u)] = find(v)
    return [find(x) for x in range(6)]


def moving_counts(signs):
    by_size = Counter()
    counts = Counter()
    for s in signs:
        support = [e for e in range(9) if s[e]]
        zero = [e for e in range(9) if not s[e]]
        by_size[len(support)] += 1
        comp = components(support)
        ends = {e: (comp[EDGES[e][0]], comp[EDGES[e][1]]) for e in zero}
        loops = [e for e in zero if ends[e][0] == ends[e][1]]
        counts['one loop'] += len(loops)
        for e, f in combinations(zero, 2):
            if e in loops and f in loops:
                counts['two loops'] += 1
            elif e not in loops and f not in loops and set(ends[e]) == set(ends[f]):
                counts['two parallel nonloops'] += 1
    return dict(sorted(by_size.items())), dict(counts)


def degree12_cross():
    from math import prod
    P, Q = (20, 20, 25), (0, 0, 9)
    M = [[p - q for q in Q] for p in P]
    J = sum(P) - sum(Q)
    e2 = sum(P[i]*P[j] - Q[i]*Q[j] for i, j in combinations(range(3), 2))
    e3 = prod(P) - prod(Q)
    D = e2*e2 - 4*J*e3
    ell = [[prod(M[i][k] for k in range(3) if k != j) + prod(M[k][j] for k in range(3) if k != i)
            - J*M[i][j] for j in range(3)] for i in range(3)]
    return D, ell


ROWS = [[3*i + j for j in range(3)] for i in range(3)]
COLS = [[3*i + j for i in range(3)] for j in range(3)]
PACKETS = ROWS + COLS


def boards(excess_values, total):
    out = []

    def rec(prefix, left):
        if len(prefix) == 9:
            out.append(tuple(prefix))
            return
        for x in excess_values:
            if x <= left:
                rec(prefix + [x], left - x)
    rec([], total)
    return out


def budget():
    res = {}
    # (2,0,2): even degrees, excess per slot 0,2,4,6,8
    n = 0
    for bd in boards((0, 2, 4, 6, 8), 8):
        n += 1
        types = [sorted(bd[i] for i in pk) for pk in PACKETS]
        full = any(t == [0, 0, 0] for t in types)
        t224 = any(t == [0, 0, 2] for t in types)
        assert full or t224, bd
    res['(2,0,2)'] = n
    # (2,-1,2): no degree 4 (excess 2)
    n = 0
    for bd in boards((0, 1, 3, 4, 5, 6, 7, 8), 8):
        n += 1
        types = [sorted(bd[i] for i in pk) for pk in PACKETS]
        bad = any(t in ([0, 0, 1], [0, 1, 1]) for t in types)
        perp = any(sorted(bd[i] for i in r) == [0, 0, 0] for r in ROWS) and \
            any(sorted(bd[i] for i in c) == [0, 0, 0] for c in COLS)
        assert bad or perp, bd
    res['(2,-1,2)'] = n
    # (2,b,3): degree-two slots in distinct rows and columns (parallel, so no two in a packet);
    # (2,3,3) rows excluded; then excess >= 9
    n = 0
    for bd in boards((0, 1, 2, 3, 4, 5, 6, 7, 8), 8):
        twos = [i for i in range(9) if bd[i] == 0]
        if any(sum(bd[i] == 0 for i in pk) > 1 for pk in PACKETS):
            continue
        if any(sorted(bd[i] for i in pk) == [0, 1, 1] for pk in PACKETS):
            continue
        n += 1
        raise AssertionError(('form (2,b,3) board survives', bd))
    res['(2,b,3)'] = n
    # (2,b,c>=4): no degree 3 (excess 1); five degree-two slots force two in one row
    for bd in boards((0, 2, 3, 4, 5, 6, 7, 8), 8):
        assert any(sum(bd[i] == 0 for i in r) > 1 for r in ROWS), bd
    res['(2,b,>=4)'] = 'ok'
    return res


if __name__ == '__main__':
    signs = signed_supports()
    sizes, counts = moving_counts(signs)
    print('feasible signed supports by number of boundary edges:', sizes, ' total', len(signs))
    print('moving sets:', counts)
    assert sizes == {0: 1, 4: 18, 6: 48, 7: 108, 8: 216, 9: 102}
    assert counts == {'one loop': 468, 'two loops': 144, 'two parallel nonloops': 144}
    D, ell = degree12_cross()
    print('degree-12 cross: Delta =', D, ' traces', ell)
    assert D == -280000
    print('degree-27 budget, boards checked per form:', budget())
    print('all assertions passed')
