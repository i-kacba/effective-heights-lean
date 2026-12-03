"""Independent replay of exotic/wildcard sections 3.2-3.3 (referee code, exact arithmetic).

Pure Python 3.  Run: nice -n 19 python3 -B verify_records.py

Local leading terms used (per unit log p, p >= 5):
  * depth of a cell mark: max(0, v_p(D) - v_p(b^3 c^3)) / 6 from t(P_a) = 4 b^3 c^3 / D on a
    transversal line (a, b, c) (prior refereed transversal formula); computed on both
    transversals through the cell and required to agree;
  * transversal pair (a, b) opposite c: <P_a, P_b> = x_c (agreeing phases, type 1) or -x_c / 2;
  * same-axis pair: bonus b_p = (v_p(G) + V/2 - 3m - 3h)^+ for equal depths h, else 0, with
    G = T(B - A); <Z, Z'> = -b_p / 3 (agreeing phases, B_1) or +b_p / 6 (B_omega)
    (same-axis formula, refereed in this attack: reviews/sameaxis).
Phases enter only through agreement of abscissa labels in F_3; labels are averaged exactly
over all 3^9 assignments.
"""

from fractions import Fraction as F
from itertools import combinations, permutations, product

CELLS = list(product(range(3), repeat=2))
IDX = {c: k for k, c in enumerate(CELLS)}
LINES = [tuple((i, p[i]) for i in range(3)) for p in permutations(range(3))]
PAIRS = list(combinations(CELLS, 2))
AXIS = [(a, b) for a, b in PAIRS if a[0] == b[0] or a[1] == b[1]]
TRANS = [(a, b) for a, b in PAIRS if (a, b) not in AXIS]


def vp(n, p):
    n, k = abs(n), 0
    assert n
    while n % p == 0:
        n, k = n // p, k + 1
    return k


def coefficient_cube(line, k, M):
    # line coefficient of the k-th cell: product of the roots at (a, p_b), (b, p_a); return its cube
    a, b = [m for m in range(3) if m != k]
    (ra, ca), (rb, cb) = line[a], line[b]
    return M[ra][cb] * M[rb][ca]


def line_discriminant(line, M):
    A, B, C = (coefficient_cube(line, k, M) for k in range(3))
    return (A - B - C) ** 2 - 4 * B * C


def record(p, M):
    """Depths, transversal excesses opposite each pair, same-axis bonuses of a local value grid."""
    cubes = {pow(z, 3, p) for z in range(1, p)}
    for i, j in CELLS:
        v = vp(M[i][j], p)
        assert v % 3 == 0 and (M[i][j] // p**v) % p in cubes, (p, i, j)
    Ds = {line_discriminant(line, M) for line in LINES}
    assert len(Ds) == 1, "the six transversals must share one discriminant"
    D = Ds.pop()
    V = vp(D, p)
    depth = {}
    for line in LINES:
        coeff = [coefficient_cube(line, k, M) for k in range(3)]
        for k, cell in enumerate(line):
            others = coeff[(k + 1) % 3] * coeff[(k + 2) % 3]
            h = F(max(0, V - vp(others, p)), 6)
            assert depth.setdefault(cell, h) == h, "depth must not depend on the transversal"
    excess = {}
    for line in LINES:
        low = min(depth[c] for c in line)
        for c in line:
            a, b = sorted(x for x in line if x != c)
            excess[a, b] = depth[c] - low
    arm_val = {(i, j): F(sum(vp(M[i][k], p) for k in range(3) if k != j)
                         + sum(vp(M[k][j], p) for k in range(3) if k != i), 3) for i, j in CELLS}
    bonus = {}
    for a, b in AXIS:
        if depth[a] != depth[b]:
            bonus[a, b] = F(0)
            continue
        if a[0] == b[0]:
            third = (a[0], 3 - a[1] - b[1])
        else:
            third = (3 - a[0] - b[0], a[1])
        G = M[third[0]][third[1]] * (M[a[0]][a[1]] - M[b[0]][b[1]])
        bonus[a, b] = max(F(0), vp(G, p) + F(V, 2) - 3 * min(arm_val[a], arm_val[b]) - 3 * depth[a])
    return V, depth, excess, bonus


_CACHE = {}


def agreement_probabilities(coupled, offsets):
    """Exact agreement probabilities over labels psi in F_3^9: the uniform measure tilted so that
    each coupled edge (a, b) agrees with probability q (labels otherwise uniform)."""
    key = tuple(sorted(coupled.items()))
    if key in _CACHE:
        return _CACHE[key]
    edges = list(coupled)
    norm, hits = {}, {}
    for psi in product(range(3), repeat=9):
        status = tuple((psi[IDX[a]] - psi[IDX[b]] + offsets[a, b]) % 3 == 0 for a, b in edges)
        norm[status] = norm.get(status, 0) + 1
        for a, b in PAIRS:
            if (psi[IDX[a]] - psi[IDX[b]] + offsets[a, b]) % 3 == 0:
                hits[(a, b), status] = hits.get(((a, b), status), 0) + 1

    def weight(status):  # density of the tilted measure relative to uniform
        w = F(1)
        for st, q in zip(status, coupled.values()):
            w *= (q * 3) if st else ((1 - q) * F(3, 2))
        return w

    assert sum(n * weight(st) for st, n in norm.items()) == 3**9
    prob = {pq: sum(n * weight(st) for (pq2, st), n in hits.items() if pq2 == pq) / 3**9 for pq in PAIRS}
    _CACHE[key] = prob
    return prob


def expected_matrix(depth, excess, bonus, coupled, offsets):
    prob = agreement_probabilities(coupled, offsets)
    total = {}
    for pq in PAIRS:
        q = prob[pq]
        if pq in excess:
            total[pq] = excess[pq] * (q - (1 - q) / 2)
        else:
            total[pq] = bonus[pq] * (-q / 3 + (1 - q) / 6)
    for c in CELLS:
        total[c, c] = depth[c]
    return total


def shift(M, r, s):
    """Cyclic row/column shift moving cell (0, 0) to (r, s)."""
    return [[M[(i - r) % 3][(j - s) % 3] for j in range(3)] for i in range(3)]


def main():
    import random
    rng = random.Random(1203)
    offsets = {pq: rng.randrange(3) for pq in PAIRS}  # arbitrary base phases at each record

    # Record A: common pole at p = 73.
    m, r, s = 76802398816, (0, 8, 9), (0, 55, 71)
    MA = [[m + r[i] + s[j] for j in range(3)] for i in range(3)]
    V, depth, excess, bonus = record(73, MA)
    assert V == 6 and all(h == 1 for h in depth.values())
    assert all(x == 0 for x in excess.values()) and all(b == 0 for b in bonus.values())
    recA = expected_matrix(depth, excess, bonus, {}, offsets)
    print("PASS record A (p=73): v(D)=6, all depths 1, no excess, no axis bonus -> I_9, K_fg = 1")

    # Record B: single pole at p = 31, moved to every cell.
    p = 31
    sh = (0, -1, -1 + p**4)
    MB = [[2 + p**3 + sh[i] + sh[j] for j in range(3)] for i in range(3)]
    recB = {}
    for cell in CELLS:
        Mc = shift(MB, *cell)
        V, depth, excess, bonus = record(p, Mc)
        assert V == 6 and depth[cell] == 1 and all(depth[c] == 0 for c in CELLS if c != cell)
        opp = sorted(pq for pq, x in excess.items() if x)
        assert len(opp) == 2 and all(excess[pq] == 1 for pq in opp)
        assert all(cell in line and set(pq) <= set(line) for pq in opp for line in LINES if set(pq) <= set(line))
        assert not set(opp[0]) & set(opp[1])
        recB[cell] = (depth, excess, bonus, opp)
    positive_axis = sum(1 for b in recB[(0, 0)][2].values() if b > 0)
    print(f"PASS record B (p=31): v(D)=6, single depth 1 at any chosen cell, excess 1 exactly on the "
          f"two disjoint opposite pairs ({positive_axis} same-axis pairs carry a positive bonus)")

    # Record C: pure same-row bonus at p = 13.
    p = 13
    MC = [[1 + (0, 4, 7)[i] + (0, p, 2 * p)[j] for j in range(3)] for i in range(3)]
    V, depthC, excessC, bonusC = record(p, MC)
    assert V == 0 and all(h == 0 for h in depthC.values()) and all(x == 0 for x in excessC.values())
    assert all(bonusC[a, b] == (1 if a[0] == b[0] else 0) for a, b in AXIS)
    MCt = [[MC[j][i] for j in range(3)] for i in range(3)]
    _, _, _, bonusCt = record(p, MCt)
    assert all(bonusCt[a, b] == (1 if a[1] == b[1] else 0) for a, b in AXIS)
    print("PASS record C (p=13): unit D, depths 0, bonus 1 on same-row pairs only (transpose: columns)")

    def build(vectors):
        dot = lambda a, b: sum(x * y for x, y in zip(vectors[a], vectors[b]))
        G = {k: F(v) for k, v in recA.items()}
        for cell in CELLS:
            depth, excess, bonus, opp = recB[cell]
            W = dot(cell, cell) - 1
            q = {pq: (1 + F(2 * dot(*pq), W)) / 3 for pq in opp}
            assert all(0 <= x <= 1 for x in q.values())
            part = expected_matrix(depth, excess, bonus, q, offsets)
            for k in G:
                G[k] += W * part[k]
        for a, b in AXIS:
            target = dot(a, b)
            if target == 0:
                continue
            bon = bonusC if a[0] == b[0] else bonusCt
            q = {(a, b): F(0) if target > 0 else F(1)}
            mass = 6 * target if target > 0 else -3 * target
            part = expected_matrix({c: F(0) for c in CELLS}, {pq: F(0) for pq in TRANS}, bon, q, offsets)
            for k in G:
                G[k] += mass * part[k]
        assert all(G[a, b] == dot(a, b) for a, b in list(PAIRS) + [(c, c) for c in CELLS])
        return G, dot

    e = lambda *z: tuple(z)
    rank2 = {}
    for j, k in enumerate((20, 21, 22)):
        rank2[0, j] = e(k, 0)
        rank2[2, j] = e(0, k)
    for j, k in enumerate((14, 15, 16)):
        rank2[1, j] = e(k, k)
    G2, dot2 = build(rank2)
    print("PASS rank-2 witness: all 45 entries reproduced by A + sum_c (G_cc - 1) B_c + axis C-records")
    rank3 = {(i, j): tuple(k if t == i else 0 for t in range(3)) for i in range(3) for j, k in enumerate((20, 21, 22))}
    G3, dot3 = build(rank3)
    print("PASS rank-3 witness: all 45 entries reproduced")
    for vec in (rank2, rank3):
        assert len({v for v in vec.values()} | {tuple(-x for x in v) for v in vec.values()}) == 18
    print("PASS: nine distinct vectors up to sign in both witnesses; consecutive row differences give "
          "the unit vectors, so the span is Z^r and every nonzero combination has q >= 1 = K_fg")

    # Overlap cut of section 3.3, at every cell, for both witnesses.
    for name, vec, dot in (("rank-2", rank2, dot2), ("rank-3", rank3, dot3)):
        violated = []
        for cell in CELLS:
            (a, b), (a2, b2) = recB[cell][3]
            W = dot(cell, cell) - 1
            g1, g2 = dot(a, b), dot(a2, b2)
            need = 1 + max(0, 2 * g1 + 2 * g2 - W)   # K_fg + overlap depth (constant 0.354 dropped)
            comb = [x + y - z - w for x, y, z, w in zip(vec[a], vec[b], vec[a2], vec[b2])]
            q = sum(z * z for z in comb)
            if q and q < need - F(354, 1000):
                violated.append((cell, W, g1, g2, q, need))
        print(f"{name}: overlap cut violated at {len(violated)} cells", violated[:1])
    # Sibling witness (rows constant (e, e, e+f), no common pole): the same cut words vanish identically.
    sib = {(i, j): ((1, 0), (1, 0), (1, 1))[i] for i, j in CELLS}
    zero_words = 0
    for cell in CELLS:
        (a, b), (a2, b2) = recB[cell][3]
        comb = [x + y - z - w for x, y, z, w in zip(sib[a], sib[b], sib[a2], sib[b2])]
        zero_words += not any(comb)
    print(f"sibling witness: the overlap word is identically zero at {zero_words}/9 cells "
          "(identity branch, excluded from the cut by hypothesis)")


if __name__ == "__main__":
    main()
