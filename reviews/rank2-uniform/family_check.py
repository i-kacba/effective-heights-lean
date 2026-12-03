"""Referee's independent exact check of claim (i) of classical/rank2-uniform/REPORT.md.

Written from the definitions in classical/gram-spec/SPEC.md, classical/gram-cone/patterns.md,
PART4.md and PART5.md (homogeneous form: every additive error set to zero). It shares no code with
the author's witness.py / check_witness.py. Only the family itself (the nine half-angle parameters
and the moving cell) is taken from REPORT.md section 2.

Cells are (i, j), index 3i + j, i = row label P_i, j = column label Q_j. Labels 0..2 are rows,
3..5 columns. Python standard library only; all arithmetic is exact (Fractions) except the two
square-root comparisons in the centroid tests, which use Decimal with 60 digits and a stated margin.

Run from the repository root:  nice -n 19 python3 -B reviews/rank2-uniform/family_check.py
"""

from decimal import Decimal, getcontext
from fractions import Fraction as Fr
from itertools import combinations, permutations, product
from math import gcd

getcontext().prec = 60
CELLS = [(i, j) for i in range(3) for j in range(3)]
IDX = {c: 3 * c[0] + c[1] for c in CELLS}
TRANSVERSALS = [tuple((i, s[i]) for i in range(3)) for s in permutations(range(3))]


def U(t):
    return ((1 - t * t) / (1 + t * t), 2 * t / (1 + t * t))


def family(n):
    """Report section 2: row i, column j uses parameter T[i][(i + j) % 3]; cell (0,0) moves."""
    T = [[Fr(0), Fr(11, 20), Fr(7, 5)], [Fr(1, 21), Fr(4, 7), Fr(3, 2)], [Fr(1, 10), Fr(3, 5), Fr(8, 5)]]
    v = {}
    for i, j in CELLS:
        t = T[i][(i + j) % 3]
        if (i, j) == (0, 0) and n:
            t = Fr(1, 100 * n)
        v[(i, j)] = U(t)
    return v


def dot(x, y):
    return x[0] * y[0] + x[1] * y[1]


def sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def J(g):
    return max(2 * g, -g)


def same_axis(a, b):
    return a != b and (a[0] == b[0] or a[1] == b[1])


def opposite_pairs(c):
    """The two opposite pairs of cell c: the other two cells of each transversal through c."""
    out = []
    for T in TRANSVERSALS:
        if c in T:
            out.append(tuple(x for x in T if x != c))
    assert len(out) == 2
    return out


def check_gram_and_cone(v, log):
    G = {(a, b): dot(v[a], v[b]) for a in CELLS for b in CELLS}
    # rank exactly two, distinct, no opposites
    assert all(G[a, a] == 1 for a in CELLS)
    assert len(set(v.values())) == 9
    assert not any(v[a] == (-v[b][0], -v[b][1]) for a in CELLS for b in CELLS)
    assert any(v[a][0] * v[b][1] - v[a][1] * v[b][0] != 0 for a in CELLS for b in CELLS)
    # every off-axis pair is the opposite pair of exactly one centre (the third cell of its transversal)
    owner = {}
    for c in CELLS:
        for a, b in opposite_pairs(c):
            owner[frozenset((a, b))] = c
    assert len(owner) == 18
    # build the matrix from 229-cone generators: singleton E_cc + al1 F_e1 + al2 F_e2 with
    # al in {1, -1/2} (patterns.md), weights from a COMONOTONE coupling of the two phase marginals
    # (the author uses the product coupling), plus signed same-axis units F_ab.
    M = {(a, b): Fr(0) for a in CELLS for b in CELLS}
    min_mass = Fr(1)
    for c in CELLS:
        (e1, e2) = opposite_pairs(c)
        p = [(1 + 2 * G[e]) / 3 for e in (e1, e2)]
        assert all(0 <= x <= 1 for x in p), "opposite entry outside the singleton phase interval"
        m11 = min(p)
        w = {(1, 1): m11, (1, 0): p[0] - m11, (0, 1): p[1] - m11, (0, 0): 1 - p[0] - p[1] + m11}
        for (s1, s2), mass in w.items():
            assert mass >= 0
            if mass == 0:
                continue
            min_mass = min(min_mass, mass)
            M[c, c] += mass
            for e, s in ((e1, s1), (e2, s2)):
                al = Fr(1) if s else Fr(-1, 2)
                M[e] += mass * al
                M[e[::-1]] += mass * al
    for a, b in combinations(CELLS, 2):
        if same_axis(a, b):
            M[a, b] += G[a, b]          # coefficient of +F or of -F, whichever sign it has
            M[b, a] += G[a, b]
    assert all(M[k] == G[k] for k in M), "cone decomposition does not reproduce the Gram"
    log.append("cone: Gram = sum of singleton generators (comonotone coupling) + signed axis units; exact")
    return G


def metric():
    """Nine two-label cuts {P_i, Q_j} of weight 1/4 as balanced 0/1 log coordinates."""
    cuts = [(Fr(1, 4), {i, 3 + j}) for i in range(3) for j in range(3)]
    for w, S in cuts:
        x = [1 if a in S else 0 for a in range(6)]
        assert sum(x[:3]) == sum(x[3:]), "unbalanced coordinate"
    d = [[sum(w for w, S in cuts if (a in S) != (b in S)) for b in range(6)] for a in range(6)]
    return d


def check_metric_constraints(v, G, d, log):
    H = {c: G[c, c] for c in CELLS}
    h = max(H.values())
    # zero-residual cross distances
    assert all(d[i][3 + j] == H[(i, j)] for i, j in CELLS)
    # pentagonal: any 5 labels, any 3/2 split (the cut metric satisfies them; checked anyway)
    for five in combinations(range(6), 5):
        for plus in combinations(five, 3):
            minus = [x for x in five if x not in plus]
            lhs = sum(d[a][b] for a, b in combinations(plus, 2)) + d[minus[0]][minus[1]]
            rhs = sum(d[a][b] for a in plus for b in minus)
            assert lhs <= rhs
    Delta = {}
    R = C = Fr(0)
    for a, b in combinations(CELLS, 2):
        if not same_axis(a, b):
            continue
        D = dot(sub(v[a], v[b]), sub(v[a], v[b]))
        Delta[frozenset((a, b))] = D
        if a[0] == b[0]:
            R = max(R, D)
            lab, x, y = a[0], 3 + a[1], 3 + b[1]          # common row label, column labels
        else:
            C = max(C, D)
            lab, x, y = 3 + a[1], a[0], b[0]              # common column label, row labels
        g = G[a, b]
        # PART4 (4): J(g) <= d_xy <= H_a + H_b
        assert J(g) <= d[x][y] <= H[a] + H[b]
        # PART4 section 1, aggregate parallel mixed depth with zero baselines: phase-1 mass
        m1 = Fr(2, 3) * (d[x][y] / 2 - g)
        assert 0 <= m1 <= d[x][y] and -m1 + (d[x][y] - m1) / 2 == g
        # PART5 (3): 0 <= T <= Delta
        T = d[lab][x] + d[lab][y] - d[x][y]
        assert 0 <= T <= D
    # PART5 (4) and (5): rectangle opposite each cell
    for i, j in CELLS:
        rows = [r for r in range(3) if r != i]
        cols = [s for s in range(3) if s != j]
        edges = [((r, cols[0]), (r, cols[1])) for r in rows] + [((rows[0], s), (rows[1], s)) for s in cols]
        Tsum = Fr(0)
        for a, b in edges:
            if a[0] == b[0]:
                Tsum += d[a[0]][3 + a[1]] + d[a[0]][3 + b[1]] - d[3 + a[1]][3 + b[1]]
            else:
                Tsum += d[3 + a[1]][a[0]] + d[3 + a[1]][b[0]] - d[a[0]][b[0]]
        assert 2 * d[i][3 + j] <= Tsum
        assert H[(i, j)] <= sum(Delta[frozenset(e)] for e in edges) / 2
    # PART5 (1) homogeneous
    assert h <= R + C
    # PART4 (6) and transpose
    for axis in (0, 1):
        def cell(line, k):
            return (line, k) if axis == 0 else (k, line)
        A = {r: sum(H[cell(r, k)] for k in range(3)) for r in range(3)}
        for r, s in combinations(range(3), 2):
            lhs = max(J(G[cell(r, k), cell(s, k)]) for k in range(3))
            lhs += sum(max(J(G[cell(l, a), cell(l, b)]) for l in range(3)) for a, b in combinations(range(3), 2))
            assert lhs <= A[r] + A[s]
    # PART4 centroid bound and PART5 (2), homogeneous; Decimal with margin 1e-40
    hD = Decimal(h.numerator) / Decimal(h.denominator)
    def sq(q):
        return (Decimal(q.numerator) / Decimal(q.denominator)).sqrt()
    for q in (R, C):
        lhs = max(Decimal(0), hD.sqrt() - Decimal(2) / 3 * sq(q)) ** 2
        assert lhs <= 7 * Decimal(q.numerator) / Decimal(q.denominator) - Decimal("1e-40")
    def b(q):
        x = max(Decimal(0), hD.sqrt() - Decimal(2) / 3 * sq(q)) ** 2 - Decimal(35) / 9 * Decimal(q.numerator) / Decimal(q.denominator)
        return max(Decimal(0), x)
    assert b(R) * b(C) <= (Decimal(8) / 27) ** 2 * (sq(R) + sq(C)) ** 4
    # diameter floors (homogeneous ratio and absolute floor at h = 1), PART5 11.338 sector
    assert R >= Fr(1, 2) and C >= Fr(1, 2) and 100 * R > h and 100 * C > h
    assert h < Fr(11338, 1000) * max(R, C)
    # four centroid contrasts: Gram singular (automatic in rank two; computed anyway)
    Urow = [tuple(sum(v[(i, j)][k] for j in range(3)) / 3 for k in range(2)) for i in range(3)]
    Vcol = [tuple(sum(v[(i, j)][k] for i in range(3)) / 3 for k in range(2)) for j in range(3)]
    con = [sub(Urow[0], Urow[1]), sub(Urow[1], Urow[2]), sub(Vcol[0], Vcol[1]), sub(Vcol[1], Vcol[2])]
    Gc = [[dot(x, y) for y in con] for x in con]
    assert det(Gc) == 0
    log.append(f"metric/PART4/PART5 homogeneous tests pass; R = {R} ({float(R):.4f}), C = {C} ({float(C):.4f})")
    return R, C


def det(m):
    m = [row[:] for row in m]
    n = len(m)
    out = Fr(1)
    for k in range(n):
        piv = next((r for r in range(k, n) if m[r][k] != 0), None)
        if piv is None:
            return Fr(0)
        if piv != k:
            m[k], m[piv] = m[piv], m[k]
            out = -out
        out *= m[k][k]
        for r in range(k + 1, n):
            f = m[r][k] / m[k][k]
            for c in range(k, n):
                m[r][c] -= f * m[k][c]
    return out


def lattice(v):
    """Exact generated lattice of the nine rational vectors: basis by integer column reduction,
    then Lagrange-Gauss reduction. Returns (mu, covolume)."""
    den = 1
    for x in v.values():
        for c in x:
            den = den * c.denominator // gcd(den, c.denominator)
    cols = [[int(x[0] * den), int(x[1] * den)] for x in v.values()]
    # integer HNF of a 2 x 9 matrix by repeated gcd steps on the columns
    basis = []
    work = [c[:] for c in cols]
    # first coordinate
    while sum(1 for c in work if c[0] != 0) > 1:
        work.sort(key=lambda c: (c[0] == 0, abs(c[0])))
        p = work[0]
        for c in work[1:]:
            if c[0]:
                q = c[0] // p[0]
                c[0] -= q * p[0]
                c[1] -= q * p[1]
    first = next(c for c in work if c[0] != 0)
    g2 = 0
    for c in work:
        if c is not first:
            g2 = gcd(g2, abs(c[1]))
    b1 = (Fr(first[0], den), Fr(first[1], den))
    b2 = (Fr(0), Fr(g2, den))
    assert g2 != 0
    # check every vector is an integer combination of b1, b2
    for x in v.values():
        a = x[0] / b1[0]
        assert a.denominator == 1
        rest = x[1] - a * b1[1]
        assert (rest / b2[1]).denominator == 1
    covol = abs(b1[0] * b2[1] - b1[1] * b2[0])
    # Lagrange-Gauss
    u, w = b1, b2
    while True:
        if dot(u, u) > dot(w, w):
            u, w = w, u
        m = dot(u, w) / dot(u, u)
        k = (2 * m.numerator + m.denominator) // (2 * m.denominator)   # nearest integer
        if k == 0:
            break
        w = (w[0] - k * u[0], w[1] - k * u[1])
    return dot(u, u), covol


def twelve_a(v):
    """PART6 (12a) on free vectors: v_ij + v_kl != v_il + v_kj for i != k, j != l."""
    bad = []
    for (i, k) in combinations(range(3), 2):
        for (j, l) in combinations(range(3), 2):
            lhs = (v[(i, j)][0] + v[(k, l)][0], v[(i, j)][1] + v[(k, l)][1])
            rhs = (v[(i, l)][0] + v[(k, j)][0], v[(i, l)][1] + v[(k, j)][1])
            if lhs == rhs:
                bad.append((i, k, j, l))
    return bad


def main():
    log = []
    print("Claim (i): exact checks of the family, n = 0 (base point) and moving n")
    rows = []
    for n in (0, 1, 2, 5, 10, 100, 1000, 10 ** 6):
        v = family(n)
        G = check_gram_and_cone(v, log)
        d = metric()
        R, C = check_metric_constraints(v, G, d, log)
        mu, covol = lattice(v)
        dets = [abs(v[a][0] * v[b][1] - v[a][1] * v[b][0]) / covol for a, b in combinations(CELLS, 2)]
        assert all(x.denominator == 1 for x in dets)
        bad = twelve_a(v)
        # hard word of the report: anti-diagonal through cell (0,0): cells (1,2), (2,1)
        a, b, c = (1, 2), (2, 1), (0, 0)
        assert {a, b} == set(opposite_pairs(c)[0]) | set() or {a, b} == set(opposite_pairs(c)[1])
        wv = (v[a][0] + v[b][0] - 2 * v[c][0], v[a][1] + v[b][1] - 2 * v[c][1])
        word = dot(wv, wv)
        g57 = G[a, b]
        demand = (1 + 2 * g57) / 3
        rows.append((n, mu, covol, R / mu, C / mu, max(dets), len(bad), word, demand, g57))
    print("\n".join(sorted(set(log))))
    print(f"{'n':>8} {'mu':>12} {'R/mu':>12} {'C/mu':>12} {'max Delta':>12} {'(12a) eq':>8} {'|w|^2':>9} {'demand':>8} {'g57':>8}")
    for n, mu, covol, rm, cm, md, nb, word, demand, g57 in rows:
        print(f"{n:>8} {float(mu):>12.4e} {float(rm):>12.4e} {float(cm):>12.4e} {int(md):>12} {nb:>8} "
              f"{float(word):>9.5f} {float(demand):>8.5f} {float(g57):>8.5f}")
    base = rows[0]
    print(f"base point: hard word |w|^2 = {base[7]}, type-1 demand = {base[8]}")
    # (12a) for every n: an equal-diagonal rectangle through the moving cell (0,0) forces
    # v_00 = v_0l + v_k0 - v_kl for one of four rectangles; check that no such fixed vector is U(1/(100n)).
    fixed = family(1)
    hits = []
    for k in (1, 2):
        for l in (1, 2):
            W = (fixed[(0, l)][0] + fixed[(k, 0)][0] - fixed[(k, l)][0],
                 fixed[(0, l)][1] + fixed[(k, 0)][1] - fixed[(k, l)][1])
            if dot(W, W) == 1 and W != (-1, 0):
                t = W[1] / (1 + W[0])            # inverse of U
                if t > 0 and (1 / (100 * t)).denominator == 1:
                    hits.append((k, l, t))
    print("(12a): rectangles through the moving cell that could close for some n:", hits or "none")
    print("(12a): rectangles not through the moving cell are fixed and checked unequal above")
    # neighbourhood bound of claim (ii), from inequality (1): h * (g57 - |w|^2 - 17/100) < 8.2
    worst = min(r[9] - r[7] for r in rows)
    print(f"min over sampled n of g57 - |w|^2 = {float(worst):.5f}; claimed lower bound 49/50 - 4/25 = {49/50 - 4/25}")


def side_examples():
    """REPORT section 2, last two paragraphs."""
    # (a) the comparison family of Coupled Packets III: v_ij = (1, N(3i+j+1) + [i=j=0])
    for N in (1, 2, 5, 50):
        v = {(i, j): (Fr(1), Fr(N * (3 * i + j + 1) + (1 if (i, j) == (0, 0) else 0))) for i, j in CELLS}
        g = dot(v[(1, 1)], v[(2, 2)])
        h0 = dot(v[(0, 0)], v[(0, 0)])
        assert g == 1 + 45 * N * N and h0 == 1 + (N + 1) ** 2
        assert g > h0 + Fr(5216, 10000) + Fr(2825, 2000)          # transversal upper bound violated
        edges = [((0, 0), (0, 1)), ((1, 0), (1, 1)), ((0, 0), (1, 0)), ((0, 1), (1, 1))]
        tot = sum(dot(sub(v[a], v[b]), sub(v[a], v[b])) for a, b in edges)
        assert tot == 20 * N * N - 8 * N + 2
        assert dot(v[(2, 2)], v[(2, 2)]) > tot / 2 + Fr(4669, 1000)  # PART5 (5) violated
        assert not twelve_a(v) == []                                 # (12a) also violated
    print("comparison family (Coupled Packets III): violates the transversal upper bound, PART5 (5) and (12a) for N = 1, 2, 5, 50")
    # (b) the three-colour example: u, u + w, w with <u,w> = -1/2; rows 012, 012, 120
    def avg(tr, tc, weight):
        out = []
        for perm in permutations(range(3)):
            for swap in (False, True):
                for sg in (1, -1):
                    rows = list(tr)
                    if swap:
                        rows[0], rows[1] = rows[1], rows[0]
                    cols = [tc[perm[k]] for k in range(3)]
                    out.append((Fr(weight) / 24, [sg * x for x in rows] + [sg * x for x in cols]))
        return out
    coords = avg((1, -1, 1), (1, 1, -1), Fr(3, 4)) + avg((1, -1, 3), (1, 1, 1), Fr(1, 4))
    for w, x in coords:
        assert sum(x[:3]) == sum(x[3:])
    d = [[sum(w * abs(x[a] - x[b]) for w, x in coords) for b in range(6)] for a in range(6)]
    cross = {d[i][3 + j] for i in range(3) for j in range(3)}
    cols = {d[3 + a][3 + b] for a, b in combinations(range(3), 2)}
    rows = sorted(d[a][b] for a, b in combinations(range(3), 2))
    print(f"three-colour example metric: cross {cross}, between columns {cols}, between rows {rows}")
    assert cross == {1} and cols == {1} and rows == [Fr(3, 2), Fr(3, 2), Fr(2)]


if __name__ == "__main__":
    main()
    side_examples()
