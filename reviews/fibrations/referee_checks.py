"""Referee checks for exotic/fibrations, Sections 1, 3 and 5 (stock Python, exact arithmetic).

Written independently of check_families.py: orbits by canonical forms instead of closure counts,
membership in the nonlinear threefolds by the implicit equation of the direction surface (a norm,
equal to Res_t(t^6-U,(t+1)^3-V), see referee_checks.gp) instead of extracting a cube root.

Run from this directory:  nice -n 19 python3 -B referee_checks.py [path/to/grids.json]
The optional argument is the earlier attack's archive of 227 grids (not public); with it the data
file is compared with that archive up to symmetry and scaling.
"""
import csv
import json
import random
import sys
from fractions import Fraction as Fr
from itertools import combinations, permutations, product
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "exotic" / "fibrations" / "near_grids.csv"
random.seed(20261203)


def icbrt(n):
    """Exact integer cube root of an integer, or None."""
    s = -1 if n < 0 else 1
    n = abs(n)
    r = round(n ** (1 / 3)) if n < 2**1000 else int(n ** (1 / 3))
    for c in (r - 2, r - 1, r, r + 1, r + 2):
        if c >= 0 and c**3 == n:
            return s * c
    lo, hi = 0, 1 << (n.bit_length() // 3 + 2)
    while lo < hi:
        mid = (lo + hi) // 2
        if mid**3 < n:
            lo = mid + 1
        else:
            hi = mid
    return s * lo if lo**3 == n else None


def qcbrt(q):
    q = Fr(q)
    a, b = icbrt(q.numerator), icbrt(q.denominator)
    return None if a is None or b is None else Fr(a, b)


# ---------------------------------------------------------------- linear algebra over Q
def rref(rows):
    m = [[Fr(x) for x in r] for r in rows]
    piv, k = [], 0
    for j in range(len(m[0]) if m else 0):
        i = next((i for i in range(k, len(m)) if m[i][j] != 0), None)
        if i is None:
            continue
        m[k], m[i] = m[i], m[k]
        m[k] = [x / m[k][j] for x in m[k]]
        for i2 in range(len(m)):
            if i2 != k and m[i2][j] != 0:
                f = m[i2][j]
                m[i2] = [x - f * y for x, y in zip(m[i2], m[k])]
        piv.append(j)
        k += 1
    return m[:k], piv


def rank(rows):
    return len(rref(rows)[1])


def nullspace(rows, n):
    m, piv = rref(rows)
    free = [j for j in range(n) if j not in piv]
    basis = []
    for f in free:
        v = [Fr(0)] * n
        v[f] = Fr(1)
        for r, p in zip(m, piv):
            v[p] = -r[f]
        basis.append(v)
    return basis


def solve(rows, rhs):
    """One rational solution of rows * x = rhs."""
    aug = [list(r) + [b] for r, b in zip(rows, rhs)]
    m, piv = rref(aug)
    n = len(rows[0])
    assert n not in piv, "inconsistent"
    x = [Fr(0)] * n
    for r, p in zip(m, piv):
        x[p] = r[n]
    return x


dot = lambda u, v: sum(a * b for a, b in zip(u, v))


# ---------------------------------------------------------------- grid conventions
# V = Q^6 with coordinates (P0,P1,P2,Q0,Q1,Q2) modulo the all-ones vector; cell e = 3i+j is
# A_ij = P_i - Q_j.
def cell(e):
    i, j = divmod(e, 3)
    v = [0] * 6
    v[i], v[3 + j] = 1, -1
    return v


ONES = [1] * 6


def symmetries():
    """The 72 symmetries as maps on cell labels: row and column permutations, transposition."""
    out = []
    for s, t, tr in product(permutations(range(3)), permutations(range(3)), (False, True)):
        def g(e, s=s, t=t, tr=tr):
            i, j = divmod(e, 3)
            i, j = s[i], t[j]
            return 3 * j + i if tr else 3 * i + j
        out.append(g)
    return out


SYM = symmetries()


def section1():
    print("== Section 1: incidence types of four cells ==")
    orbits = {}
    for S in combinations(range(9), 4):
        canon = min(tuple(sorted(g(e) for e in S)) for g in SYM)
        orbits.setdefault(canon, []).append(S)
    for canon, members in sorted(orbits.items()):
        rows = [cell(e) for e in canon]
        r = rank(rows)
        N = nullspace(rows, 6)                      # contains the all-ones vector
        zeros = sum(all(dot(cell(e), n) == 0 for n in N) for e in range(9))
        kind = "rectangle" if r == 3 else "forest"
        # family dimension by Schubert calculus: W contains the point kernel (Gr(2,4)) for a forest,
        # W meets the kernel line (P^1 x Gr(2,4)) for a rectangle
        famdim = 4 if r == 4 else 5
        print(f"  {canon} orbit {len(members):2d} rank {r} {kind:9s} zeros at centre {zeros} "
              f"kernel dim {len(N) - 1} family dim {famdim} through a point {famdim - 2}")
    assert sorted(len(m) for m in orbits.values()) == [9, 9, 36, 36, 36]
    assert sum(len(m) for c, m in orbits.items() if rank([cell(e) for e in c]) == 3) == 9
    return orbits


def admissible_plane(x, S):
    """A rational plane through the value point x on which the four cells of S give four distinct
    concurrent lines. Returns three spanning vectors and the restricted forms."""
    F = [cell(e) for e in S]
    N = [n for n in nullspace(F, 6) if n != [Fr(1)] * 6]
    p = [dot(f, x) for f in F]
    assert all(p), "selected cell vanishes at x"
    for _ in range(100):
        y = [Fr(random.randint(-50, 50)) for _ in range(6)]
        q = [dot(f, y) for f in F]
        ratios = [qi / pi for qi, pi in zip(q, p)]
        if len(set(ratios)) == 4:
            break
    else:
        raise AssertionError("no admissible line found")
    for _ in range(100):                               # k in the kernel, nonzero modulo ones
        coeff = [Fr(random.randint(1, 9)) for _ in N]
        k = [sum(w * n[c] for w, n in zip(coeff, N)) for c in range(6)]
        basis = [x, y, k]
        if rank(basis + [ONES]) == 4:                  # a projective plane in P(V/1)
            break
    else:
        raise AssertionError("degenerate kernel choice")
    forms = [[dot(f, b) for b in basis] for f in F]   # restrictions to the plane
    assert rank(forms) == 2                            # four lines through one point
    assert all(rank([u, v]) == 2 for u, v in combinations(forms, 2))   # pairwise distinct
    return basis, forms


# ---------------------------------------------------------------- Section 3
def norm_resultant(U, V):
    """N(U,V) = Res_t(t^6 - U, (t+1)^3 - V): norm of (s-1)^6 - U from Q[s]/(s^3 - V)."""
    al, be, ga = V * V - 20 * V + 1 - U, 15 * V - 6, -6 * V + 15
    return al**3 + V * be**3 + V * V * ga**3 - 3 * V * al * be * ga


def on_Y(a, d, b, c, companion=False):
    """Membership of the value point with selected cells (a,d,b,c) in the threefold (1) of
    Section 3 (or its empty companion), on the chart a, d > 0, by the implicit equation."""
    A, D = Fr(a), Fr(d, 64)
    U = Fr(b) / (A + D) * (1 if companion else 2)
    V = Fr(c) / (A + 7 * D) * (1 if companion else 8)
    return norm_resultant(U, V) == 0


def grid_from_five(a00, a01, a02, a10, a20):
    r0 = [a00, a01, a02]
    return [[ri + cj - a00 for cj in r0] for ri in (a00, a10, a20)]


def section3():
    print("== Section 3: equations, examples, nonlinearity ==")
    for t in (Fr(-3, 7), Fr(2), Fr(5, 3)):
        assert norm_resultant(t**6, (t + 1) ** 3) == 0
    for companion in (False, True):
        A = D = Fr(1)
        t = Fr(3, 2)
        a, d = A, 64 * D
        b = t**6 * (A + D) * (1 if companion else Fr(1, 2))
        c = (t + 1) ** 3 * (A + 7 * D) * (1 if companion else Fr(1, 8))
        g = grid_from_five(a, b, Fr(28), c, Fr(37))
        vals = [v for row in g for v in row]
        assert g[2][2] == d and min(vals) > 0 and len(set(vals)) == 9
        assert on_Y(a, d, b, c, companion)
        print(f"  {'companion' if companion else 'threefold (1)'} example grid",
              [[str(v) for v in row] for row in g], "positive, distinct, on the threefold")
        # Sigma spans P^3, so the cone Y is not contained in a hyperplane
        pts = []
        for A, D, t in [(1, 1, 2), (1, 2, 3), (2, 1, 5), (3, 1, Fr(1, 2)), (1, 5, 7)]:
            A, D, t = Fr(A), Fr(D), Fr(t)
            pts.append([A, 64 * D, t**6 * (A + D) * (1 if companion else Fr(1, 2)),
                        (t + 1) ** 3 * (A + 7 * D) * (1 if companion else Fr(1, 8))])
        assert rank(pts) == 4
    print("  both direction surfaces span P^3 (rank-4 sample), hence both threefolds are nonlinear")

    # rational points of the residual curve found by referee_checks.gp: t = 1, 1/3, -1/3
    for t in (Fr(1), Fr(1, 3)):
        a, d, b, c = Fr(1), Fr(64), t**6, (t + 1) ** 3
        h3 = b + c - a
        k = max(x.denominator for x in (a, d, b, c, h3))
        roots = [qcbrt(x * k) for x in (a, b, c, h3, d)]
        print(f"  t = {t}: cells A00,A01,A10,A11,A22 = {[x * k for x in (a, b, c, h3, d)]}"
              f" = cubes of {roots}; distinct: {len(set((a, b, c, h3, d))) == 5}")


# ---------------------------------------------------------------- Section 5
def load():
    grids = []
    with DATA.open() as fh:
        for rec in csv.DictReader(fh):
            a00, a01, a02, a10, a20, mult, arch = (int(v) for v in rec.values())
            grids.append((grid_from_five(a00, a01, a02, a10, a20), mult, arch))
    return grids


def lines_of(g):
    """The six additive lines (rows, columns) as lists of (cell, value)."""
    rows = [[(3 * i + j, g[i][j]) for j in range(3)] for i in range(3)]
    cols = [[(3 * i + j, g[i][j]) for i in range(3)] for j in range(3)]
    return rows + cols


def section5(archive=None):
    print("== Section 5: archived eight-cube grids ==")
    grids = load()
    assert len(grids) == 227 and sum(m for _, m, _ in grids) == 400
    assert sum(1 for _, m, _ in grids if m) == 73 and all(a == 1 for _, _, a in grids)
    hits_row, hits_Y, hits_C = [], 0, 0
    for idx, (g, mult, _) in enumerate(grids):
        vals = [v for row in g for v in row]
        cubes = [icbrt(v) is not None for v in vals]
        assert min(vals) > 0 and len(set(vals)) == 9 and sum(cubes) == 8
        # semi-magic reindexing B_ij = A_{i+j, i-j}
        B = [[g[(i + j) % 3][(i - j) % 3] for j in range(3)] for i in range(3)]
        sums = {sum(r) for r in B} | {sum(B[i][j] for i in range(3)) for j in range(3)}
        assert len(sums) == 1
        # linear threefold a/24^3 + b/55^3 = 2c/206^3 on any additive line in any order
        for line in lines_of(g):
            for (e1, x), (e2, y), (e3, z) in permutations(line):
                if Fr(x, 24**3) + Fr(y, 55**3) == Fr(2 * z, 206**3):
                    roots = [icbrt(v) for v in (x, y, z)]
                    hits_row.append((idx + 1, mult, roots))
        # nonlinear threefold and companion in all 72 orientations
        for gsym in SYM:
            h = [None] * 9
            for e in range(9):
                h[gsym(e)] = vals[e]
            a, b, c, d = h[0], h[1], h[3], h[8]
            hits_Y += on_Y(a, d, b, c)
            hits_C += on_Y(a, d, b, c, companion=True)
    reps = sorted({i for i, _, _ in hits_row})
    print(f"  linear threefold (24,55,206): grids {reps}, sample multiplicity "
          f"{sum(grids[i - 1][1] for i in reps)}; roots on the hit lines: "
          f"{sorted({tuple(r) for _, _, r in hits_row})}")
    print(f"  nonlinear threefold (1): {hits_Y} hits in 227 x 72 orientations; companion: {hits_C}")
    if archive:
        arch = json.loads(Path(archive).read_text())
        def canon(vals):
            out = []
            for gsym in SYM:
                h = [None] * 9
                for e in range(9):
                    h[gsym(e)] = Fr(vals[e])
                out.append(tuple(v / h[0] for v in h))
            return min(out)
        ours = {canon([v for row in g for v in row]) for g, _, _ in grids}
        theirs = {canon([v for row in rec["M"] for v in row]) for rec in arch}
        print(f"  archive comparison: {len(ours)} classes here, {len(theirs)} in archive, "
              f"equal: {ours == theirs}")


if __name__ == "__main__":
    orbits = section1()
    grids = load()
    count = 0
    for g, _, _ in grids:
        x = [Fr(0), Fr(g[1][0] - g[0][0]), Fr(g[2][0] - g[0][0])] + [Fr(-v) for v in g[0]]
        for S in combinations(range(9), 4):
            admissible_plane(x, S)
            count += 1
    print(f"  admissible rational plane through each archived grid for each of the 126 quadruples: "
          f"{count} constructions, all with four distinct concurrent cell lines")
    section3()
    section5(sys.argv[1] if len(sys.argv) > 1 else None)
