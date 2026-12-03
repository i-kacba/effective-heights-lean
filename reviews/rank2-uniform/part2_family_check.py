"""Referee's independent exact check of PART2.md section 3 (the second rational family).

Only the witness data are taken from the report (the nine vectors, the fifteen balanced records and
the 6 x 8 gap phase weights, as printed in PART2.md / part2_model_check.py). Every constraint is
re-implemented from its definition in SPEC.md, patterns.md, PART4.md, PART5.md, REPORT.md (Part 1)
and PART2.md section 3, in homogeneous form (additive errors zero). Exact Fractions throughout,
except the two centroid tests (Decimal, 60 digits, margin 1e-40).

Cells (i, j) have index 3i + j; labels 0..2 rows, 3..5 columns. The height form is
Q(x, y) = x^2 - x y + y^2 on the coordinate plane of the rank-two lattice.

Run from the repository root:  nice -n 19 python3 -B reviews/rank2-uniform/part2_family_check.py
"""

from decimal import Decimal, getcontext
from fractions import Fraction as Fr
from itertools import combinations, permutations
from math import gcd

getcontext().prec = 60
CELLS = [(i, j) for i in range(3) for j in range(3)]
BOARD = [(100, 0), (68, 69), (-55, 29), (34, -29), (84, 58), (7, 95), (83, 54), (43, 104), (23, -62)]
RECORDS = [(3659, (0, 0, 1, 0, 0, 1)), (2826, (1, 1, 0, 0, 1, 1)), (244, (2, 2, 0, 2, 1, 1)),
           (160, (2, 2, 0, 1, 2, 1)), (223, (2, 2, 0, 1, 1, 2)), (15, (0, 1, 0, 0, 0, 1)),
           (1641, (1, 0, 1, 1, 0, 1)), (4078, (1, 0, 1, 0, 1, 1)), (33, (1, 0, 1, 0, 0, 2)),
           (865, (1, 0, 2, 1, 1, 1)), (236, (0, 1, 1, 0, 1, 1)), (2229, (0, 1, 1, 1, 0, 1)),
           (2663, (1, 0, 0, 0, 0, 1)), (904, (0, 1, 2, 1, 1, 1)), (3442, (0, 2, 2, 2, 1, 1))]
RECORD_SCALE = 20000
# gap order: row-label pairs (0,1), (0,2), (1,2), then column-label pairs (3,4), (3,5), (4,5);
# eight weights per gap indexed by the subset (bitmask over the three parallel pairs) in ordinary phase
GAP_WEIGHTS = [(29165, 65, 77, 3, 3, 3, 3, 3), (12212, 3, 3, 3, 20367, 3, 1042, 3),
               (2922, 3, 3, 3, 16295, 4978, 3, 3), (17052, 610, 4498, 112, 3, 3, 3, 3),
               (3, 9382, 3, 9090, 3, 3, 3543, 4151), (3, 3, 3, 3, 8992, 5468, 3, 1509)]
GAP_SCALE = 30000
GAPS = [(0, 1), (0, 2), (1, 2), (3, 4), (3, 5), (4, 5)]


def form(x, y):
    return x[0] * y[0] + x[1] * y[1] - (x[0] * y[1] + x[1] * y[0]) / 2


def add(*terms):
    return (sum(c * v[0] for c, v in terms), sum(c * v[1] for c, v in terms))


def vectors(t):
    v = {c: (Fr(BOARD[3 * c[0] + c[1]][0], 100), Fr(BOARD[3 * c[0] + c[1]][1], 100)) for c in CELLS}
    if t:
        v[(0, 0)] = ((1 - 2 * t - 3 * t * t) / (1 + 3 * t * t), -4 * t / (1 + 3 * t * t))
    return v


def J(g):
    return max(2 * g, -g)


def through(c):
    """The two transversals through c: list of (opposite pair)."""
    out = []
    for s in permutations(range(3)):
        T = [(i, s[i]) for i in range(3)]
        if c in T:
            out.append(tuple(x for x in T if x != c))
    return out


def parallel_pairs(gap):
    a, b = gap
    if b < 3:            # row labels a, b: the three parallel pairs are cells (a, j), (b, j)
        return [((a, j), (b, j)) for j in range(3)]
    return [((i, a - 3), (i, b - 3)) for i in range(3)]


def lattice_mu(v):
    den = 1
    for x in v.values():
        for c in x:
            den = den * c.denominator // gcd(den, c.denominator)
    work = [[int(x[0] * den), int(x[1] * den)] for x in v.values()]
    while sum(1 for c in work if c[0]) > 1:
        work.sort(key=lambda c: (c[0] == 0, abs(c[0])))
        p = work[0]
        for c in work[1:]:
            if c[0]:
                q = c[0] // p[0]
                c[0] -= q * p[0]
                c[1] -= q * p[1]
    first = next(c for c in work if c[0])
    g2 = 0
    for c in work:
        if c is not first:
            g2 = gcd(g2, abs(c[1]))
    u, w = (Fr(first[0], den), Fr(first[1], den)), (Fr(0), Fr(g2, den))
    while True:
        if form(u, u) > form(w, w):
            u, w = w, u
        m = form(u, w) / form(u, u)
        k = (2 * m.numerator + m.denominator) // (2 * m.denominator)
        if k == 0:
            return form(u, u)
        w = (w[0] - k * u[0], w[1] - k * u[1])


def check(t, log):
    v = vectors(t)
    G = {(a, b): form(v[a], v[b]) for a in CELLS for b in CELLS}
    H = {c: G[c, c] for c in CELLS}
    h = max(H.values())
    slack = []
    # rank two, distinct, no opposites
    assert v[(0, 1)][0] * v[(0, 2)][1] != v[(0, 1)][1] * v[(0, 2)][0]
    assert len(set(v.values())) == 9
    assert not any(v[a] == (-v[b][0], -v[b][1]) for a in CELLS for b in CELLS)
    # metric
    for m, z in RECORDS:
        assert m > 0 and sum(z[:3]) == sum(z[3:])
    d = [[sum(Fr(m, RECORD_SCALE) * abs(z[a] - z[b]) for m, z in RECORDS) for b in range(6)] for a in range(6)]
    assert all(d[i][3 + j] == H[(i, j)] for i, j in CELLS)
    for five in combinations(range(6), 5):
        for plus in combinations(five, 3):
            mi = [x for x in five if x not in plus]
            slack.append(sum(d[a][b] for a in plus for b in mi)
                         - sum(d[a][b] for a, b in combinations(plus, 2)) - d[mi[0]][mi[1]])
    # singleton allocation: phase-1 mass m = (h_c + 2 C_ab)/3 on each opposite pair
    pm = {}
    for c in CELLS:
        for a, b in through(c):
            m = (H[c] + 2 * G[a, b]) / 3
            pm[c, frozenset((a, b))] = m
            slack += [m, H[c] - m]                                         # cone (singleton phases)
            slack.append(form(*[add((1, v[a]), (1, v[b]), (-2, v[c]))] * 2) - m)   # H(Za+Zb-2Zc) >= m
            slack.append(form(*[add((1, v[a]), (1, v[b]))] * 2) - 3 * m)            # H(Za+Zb) >= 3m
            slack.append(H[a] + H[b] - G[a, b] - Fr(3, 2) * (H[c] - m))   # H(Za+wZb) >= 3(h_c-m)/2
    # gap records: phase-1 marginal (d - 2g)/3 per parallel pair; joint weights from the witness
    joint = {}
    for gi, gap in enumerate(GAPS):
        dd = d[gap[0]][gap[1]]
        w = [Fr(x, GAP_SCALE) for x in GAP_WEIGHTS[gi]]
        pairs = parallel_pairs(gap)
        for k, (a, b) in enumerate(pairs):
            target = (dd - 2 * G[a, b]) / 3
            cur = sum(x for mask, x in enumerate(w) if mask & (1 << k))
            if t == 0:
                assert cur == target
            w[1 << k] += target - cur           # move mass between pattern {k} and the empty pattern
            w[0] -= target - cur
        assert all(x > 0 for x in w) and sum(w) == dd
        for k, (a, b) in enumerate(pairs):
            one = sum(x for mask, x in enumerate(w) if mask & (1 << k))
            assert -one + (dd - one) / 2 == G[a, b]                      # reconstructs the axial entry
            slack += [one, dd - one]
            slack.append(form(*[add((1, v[a]), (-1, v[b]))] * 2) - 3 * one)            # H(Za-Zb) >= 3 m1
            slack.append(H[a] + H[b] + G[a, b] - Fr(3, 2) * (dd - one))                 # H(Za-wZb)
        for k, l in combinations(range(3), 2):
            joint[gap, k, l] = sum(x for mask, x in enumerate(w) if mask & (1 << k) and mask & (1 << l))
    # PART4 (4), PART5 (3), diameters
    R = C = Fr(0)
    for a, b in combinations(CELLS, 2):
        if a[0] == b[0]:
            lab, x, y = a[0], 3 + a[1], 3 + b[1]
        elif a[1] == b[1]:
            lab, x, y = 3 + a[1], a[0], b[0]
        else:
            continue
        D = form(*[add((1, v[a]), (-1, v[b]))] * 2)
        if a[0] == b[0]:
            R = max(R, D)
        else:
            C = max(C, D)
        g = G[a, b]
        slack += [d[x][y] - J(g), H[a] + H[b] - d[x][y]]
        T = d[lab][x] + d[lab][y] - d[x][y]
        slack += [T, D - T]
    # PART5 (4), (5); rectangle words: (12a) and the PART2 rectangle floors
    for i, k in combinations(range(3), 2):
        for j, l in combinations(range(3), 2):
            m_ = 3 - i - k
            n_ = 3 - j - l
            c = (m_, n_)
            edges = [((i, j), (i, l)), ((k, j), (k, l)), ((i, j), (k, j)), ((i, l), (k, l))]
            Tsum = sum((d[e[0][0]][3 + e[0][1]] + d[e[0][0]][3 + e[1][1]] - d[3 + e[0][1]][3 + e[1][1]])
                       if e[0][0] == e[1][0] else
                       (d[3 + e[0][1]][e[0][0]] + d[3 + e[0][1]][e[1][0]] - d[e[0][0]][e[1][0]]) for e in edges)
            slack.append(Tsum - 2 * d[c[0]][3 + c[1]])
            slack.append(sum(form(*[add((1, v[e[0]]), (-1, v[e[1]]))] * 2) for e in edges) / 2 - H[c])
            Vw = add((1, v[(i, j)]), (-1, v[(i, l)]), (-1, v[(k, j)]), (1, v[(k, l)]))
            assert Vw != (0, 0), "(12a) fails"
            # the two opposite pairs of the centre c are the two diagonals of this rectangle
            diag1 = frozenset(((i, j), (k, l)))
            diag2 = frozenset(((i, l), (k, j)))
            o = max(Fr(0), pm[c, diag1] + pm[c, diag2] - H[c])
            jr = joint[(i, k), j, l]                       # row-label gap (i, k), parallel pairs j, l
            jc = joint[(3 + j, 3 + l), i, k]               # column-label gap, parallel pairs i, k
            slack.append(form(Vw, Vw) - 3 * (o + jr + jc))
            Sw = add((1, v[(i, j)]), (1, v[(i, l)]), (1, v[(k, j)]), (1, v[(k, l)]))
            slack.append(form(Sw, Sw) - 3 * o)
    slack += [R - Fr(1, 2), C - Fr(1, 2), 100 * R - h, 100 * C - h, R + C - h]
    # PART4 (6) both orientations
    for axis in (0, 1):
        def cell(line, k):
            return (line, k) if axis == 0 else (k, line)
        A = {r: sum(H[cell(r, k)] for k in range(3)) for r in range(3)}
        for r, s in combinations(range(3), 2):
            lhs = max(J(G[cell(r, k), cell(s, k)]) for k in range(3))
            lhs += sum(max(J(G[cell(l, a), cell(l, b)]) for l in range(3)) for a, b in combinations(range(3), 2))
            slack.append(A[r] + A[s] - lhs)
    # centroid (PART4) and PART5 (2), Decimal
    hD = Decimal(h.numerator) / Decimal(h.denominator)
    def dec(q):
        return Decimal(q.numerator) / Decimal(q.denominator)
    for q in (R, C):
        lhs = max(Decimal(0), hD.sqrt() - Decimal(2) / 3 * dec(q).sqrt()) ** 2
        assert lhs <= 7 * dec(q) - Decimal("1e-40")
    def bh(q):
        x = max(Decimal(0), hD.sqrt() - Decimal(2) / 3 * dec(q).sqrt()) ** 2 - Decimal(35) / 9 * dec(q)
        return max(Decimal(0), x)
    assert bh(R) * bh(C) <= (Decimal(8) / 27) ** 2 * (dec(R).sqrt() + dec(C).sqrt()) ** 4
    smin = min(slack)
    assert smin >= 0, smin
    mu = lattice_mu(v)
    log.append((t, h, R, C, smin, mu, slack))
    return v


def eisenstein_dets(v):
    """det(v_a + z v_b, v_c + z' v_d) in Q(w) as (re-part on 1, part on w), z, z' in {1, w, w^2}."""
    def mul(x, y):          # (x0 + x1 w)(y0 + y1 w), w^2 = -1 - w
        return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])
    units = [(1, 0), (0, 1), (-1, -1)]
    def det(p, q):
        return p[0] * q[1] - p[1] * q[0]
    out = []
    (a, b), (c, d) = through((0, 0))
    for z in units:
        for z2 in units:
            # entries in Q(w)^2: S = v_a + z v_b, S' = v_c + z2 v_d
            S = [((v[a][k], 0)) for k in range(2)]
            S = [(S[k][0] + z[0] * v[b][k], z[1] * v[b][k]) for k in range(2)]
            Sp = [(v[c][k] + z2[0] * v[d][k], z2[1] * v[d][k]) for k in range(2)]
            x = mul(S[0], Sp[1])
            y = mul(S[1], Sp[0])
            out.append((x[0] - y[0], x[1] - y[1]))
    return (a, b), (c, d), out


def main():
    log = []
    ts = [Fr(0), Fr(1, 10 ** 8), Fr(3, 10 ** 9), Fr(1, 10 ** 10), Fr(1, 10 ** 15), Fr(1, 10 ** 30)]
    for t in ts:
        check(t, log)
    base = log[0]
    print(f"base (t = 0): h = {base[1]}, R = {float(base[2]):.4f}, C = {float(base[3]):.4f}, "
          f"min slack = {base[4]} ({float(base[4]):.6f}), mu = {base[5]}")
    for t, h, R, C, smin, mu, sl in log[1:]:
        drift = max(abs(x - y) for x, y in zip(sl, base[6])) / t
        print(f"t = {float(t):.0e}: min slack {float(smin):.6f}; max |slack change|/t = {float(drift):.2f}; "
              f"mu = {float(mu):.3e}; R/mu = {float(R / mu):.3e}; C/mu = {float(C / mu):.3e}")
    (a, b), (c, d), dets = eisenstein_dets(vectors(0))
    print(f"centre (0,0): opposite pairs {a},{b} and {c},{d}; nine Eisenstein determinants nonzero: "
          f"{all(x != (0, 0) for x in dets)}; smallest |norm| = "
          f"{float(min(x[0] ** 2 - x[0] * x[1] + x[1] ** 2 for x in dets)):.4f}")
    assert all(x != (0, 0) for x in dets)


if __name__ == "__main__":
    main()


# ---------------------------------------------------------------------------------------------
# Is singleton mass at the centre (0,0) forced for this Gram, or only chosen by the allocation?
# Exact LP over the local cone of patterns.md (axis units are free, so only the 9 diagonal and
# 18 transversal entries constrain): minimise the total weight of the singleton generators at (0,0).

def cone_generators():
    """Generators restricted to the 27 non-axis coordinates, with a label for each."""
    trans = [tuple((i, s[i]) for i in range(3)) for s in permutations(range(3))]
    offpairs = sorted({frozenset((a, b)) for T in trans for a, b in combinations(T, 2)}, key=sorted)
    coords = [("d", c) for c in CELLS] + [("o", e) for e in offpairs]
    index = {k: n for n, k in enumerate(coords)}
    gens = []

    def vec(diag, edges):
        x = [Fr(0)] * len(coords)
        for c in diag:
            x[index["d", c]] += 1
        for e, al in edges:
            x[index["o", frozenset(e)]] += al
        return x

    gens.append(("all", vec(CELLS, [])))
    for c in CELLS:
        ops = through(c)
        for a1 in (Fr(1), Fr(-1, 2)):
            for a2 in (Fr(1), Fr(-1, 2)):
                gens.append((("single", c), vec([c], [(ops[0], a1), (ops[1], a2)])))
    for T in trans:
        meets_once = [U for U in trans if len(set(U) & set(T)) == 1]
        edges = [tuple(x for x in U if x not in T) for U in meets_once]
        for als in product3():
            gens.append((("trans", T), vec(T, list(zip(edges, als)))))
    for c0 in CELLS:
        block = [(i, j) for i in range(3) for j in range(3) if i != c0[0] and j != c0[1]]
        O = [c0] + block
        once = [U for U in trans if len(set(U) & set(O)) == 1]
        edges = [tuple(x for x in U if x not in O) for U in once]
        assert len(edges) == 4
        for als in product4():
            if sum(1 for a in als if a != 1) == 1:
                continue                                   # a unique inequality on the 4-cycle
            gens.append((("corner", c0), vec(O, list(zip(edges, als)))))
    return coords, gens


def product3():
    vals = (Fr(1), Fr(-1, 2))
    return [(a, b, c) for a in vals for b in vals for c in vals]


def product4():
    vals = (Fr(1), Fr(-1, 2))
    return [(a, b, c, d) for a in vals for b in vals for c in vals for d in vals]


def simplex_min(A, b, cost):
    """Exact two-phase simplex (Bland's rule): min cost.x s.t. A x = b, x >= 0. Returns optimum."""
    m, n = len(A), len(A[0])
    A = [row[:] for row in A]
    b = b[:]
    for r in range(m):
        if b[r] < 0:
            A[r] = [-x for x in A[r]]
            b[r] = -b[r]
    # tableau with artificials
    T = [A[r] + [Fr(int(r == k)) for k in range(m)] + [b[r]] for r in range(m)]
    basis = [n + r for r in range(m)]

    def pivot(r, c):
        pv = T[r][c]
        T[r] = [x / pv for x in T[r]]
        for rr in range(m):
            if rr != r and T[rr][c] != 0:
                f = T[rr][c]
                T[rr] = [x - f * y for x, y in zip(T[rr], T[r])]
        basis[r] = c

    def run(obj, allowed):
        while True:
            # reduced costs
            red = [obj[c] - sum(obj[basis[r]] * T[r][c] for r in range(m)) for c in range(len(obj))]
            enter = next((c for c in allowed if red[c] < 0), None)
            if enter is None:
                return sum(obj[basis[r]] * T[r][-1] for r in range(m))
            rows = [(T[r][-1] / T[r][enter], basis[r], r) for r in range(m) if T[r][enter] > 0]
            if not rows:
                raise RuntimeError("unbounded")
            _, _, r = min(rows)
            pivot(r, enter)

    total = n + m
    phase1 = [Fr(0)] * n + [Fr(1)] * m
    val = run(phase1, list(range(total)))
    assert val == 0, "the Gram is not in the cone"
    # drive artificials out of the basis where possible
    for r in range(m):
        if basis[r] >= n:
            c = next((c for c in range(n) if T[r][c] != 0), None)
            if c is not None:
                pivot(r, c)
    phase2 = cost + [Fr(0)] * m
    opt = run(phase2, list(range(n)))
    # dual certificate y = c_B B^{-1} (B^{-1} sits in the artificial columns); weak duality check
    y = [sum(phase2[basis[r]] * T[r][n + k] for r in range(m)) for k in range(m)]
    assert all(sum(y[k] * A[k][c] for k in range(m)) <= cost[c] for c in range(n)), "dual infeasible"
    assert sum(y[k] * b[k] for k in range(m)) == opt, "dual value differs"
    return opt


def forced_singleton_mass():
    v = vectors(0)
    coords, gens = cone_generators()
    target = []
    for kind, key in coords:
        if kind == "d":
            target.append(form(v[key], v[key]))
        else:
            a, b = sorted(key)
            target.append(form(v[a], v[b]))
    A = [[g[1][r] for g in gens] for r in range(len(coords))]
    cost = [Fr(1) if g[0] == ("single", (0, 0)) else Fr(0) for g in gens]
    return len(gens), simplex_min(A, target, cost), form(v[(0, 0)], v[(0, 0)])


if __name__ == "__main__":
    ng, best, h00 = forced_singleton_mass()
    print(f"cone LP over {ng} non-axis generators (+36 free axis units): minimum singleton mass at (0,0) "
          f"= {best} ({float(best):.6f}) of h_00 = {h00}; certified by an exact dual vector")
