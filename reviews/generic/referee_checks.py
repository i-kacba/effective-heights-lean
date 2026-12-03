"""Referee re-checks for exotic/generic, sections 1-4 (stock Python 3, exact).

Each block recomputes a claim of the report by a route different from the
author's scripts:
  1. flat census of the K_{3,3} arrangement from vertex partitions (not edge masks),
     with the Section 3 discrepancy table and the c = 1/18 estimate;
  2. Section 2 numerics: canonical square, c_2 and the Segre number of the plane
     covers, cross-checked against Hirzebruch's formula and complete intersections;
     the c-estimates used for planes and hyperplanes;
  3. Section 1 example plane: physical point, pencil, smoothness of the genus-ten
     direction curve, and a small search for its rational points;
  4. Section 4: the F_25 grids rebuilt by polynomial multiplication, point-level
     injectivity of the parametrisation, and the Gaussian chart as a polynomial
     identity over Z[i] (not by evaluation).
"""
from fractions import Fraction as Fr
from itertools import combinations, product
from collections import Counter
from math import comb, gcd

P_, Q_ = ["p0", "p1", "p2"], ["q0", "q1", "q2"]
VERTS = P_ + Q_
EDGES = [(p, q) for p in P_ for q in Q_]          # cell (i,j) <-> edge p_i q_j


# ---------------------------------------------------------------- 1. flats
def set_partitions(items):
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for part in set_partitions(rest):
        for k in range(len(part)):
            yield part[:k] + [[first] + part[k]] + part[k + 1:]
        yield [[first]] + part


def connected(block):
    block = set(block)
    if len(block) == 1:
        return True
    seen, todo = set(), [next(iter(block))]
    while todo:
        v = todo.pop()
        if v in seen:
            continue
        seen.add(v)
        todo += [w for e in EDGES for w in e if v in e and w != v and w in block
                 and (e[0] in block and e[1] in block)]
    return seen == block


def flats():
    """Flats of the graphic arrangement = partitions into connected blocks."""
    out = []
    for part in set_partitions(VERTS):
        if len(part) < 2 or not all(connected(b) for b in part):
            continue
        blk = {v: i for i, b in enumerate(part) for v in b}
        inside = [e for e in EDGES if blk[e[0]] == blk[e[1]]]
        simple = {tuple(sorted((blk[a], blk[b]))) for a, b in EDGES if blk[a] != blk[b]}
        out.append((len(part), inside, simple, part))
    return out


def section3():
    fl = flats()
    census = Counter((b - 2, len(inside), len(simple)) for b, inside, simple, _ in fl)
    print("flat census (dim in P^4, vanished cells, distinct remaining forms):")
    for k in sorted(census, reverse=True):
        print("  ", k, census[k])
    # discrepancy coefficients r - (2m+1)/3 over proper flats (codim r = 6 - b)
    coeff = Counter()
    for b, inside, _, _ in fl:
        r, m = 6 - b, len(inside)
        if 1 <= r <= 4:
            coeff[(r, m, Fr(3 * r - 2 * m - 1, 3))] += 1
    print("(r, m, r-(2m+1)/3): count")
    for k in sorted(coeff):
        print("  ", k[0], k[1], k[2], coeff[k])
    neg = [k for k in coeff if k[2] < 0]
    assert neg == [(4, 6, Fr(-1, 3))] and coeff[neg[0]] == 6
    c = Fr(1, 18)
    assert all(c * m + k3 >= 0 for (r, m, k3) in coeff if r >= 2)
    print("  c=1/18 admissible; residual 2*9/3-5 -9c =", Fr(2 * 9, 3) - 5 - 9 * c)
    lead = Fr(1, 24) - 6 * Fr(1, 3) ** 4 / 24
    print("  leading coefficient of C(l+4,4)-6C(l/3+3,4):", lead, ">0")


# ---------------------------------------------------------------- 2. surfaces
def chern_plane(n, t3):
    """Kummer cube cover of P^2, n lines, t3 ordinary triple points, rest double.
    Returns (c1^2/N, c2/N) computed from the divisor B and an Euler count."""
    t2 = comb(n, 2) - 3 * t3
    assert t2 >= 0
    a, e = Fr(2 * n, 3) - 3, Fr(-1, 3)                 # B = aH + e*sum E_p
    c1sq = a * a + t3 * e * e * (-1)                   # E_p^2 = -1
    nodes = t2 + 3 * t3
    eD = 2 * (n + t3) - nodes
    c2 = (3 + t3 - eD) + Fr(1, 3) * (eD - nodes) + Fr(1, 9) * nodes
    return c1sq, c2


def hirzebruch_c2(n_exp, k, t):
    """Hirzebruch 1983: c_2 of the exponent-n Kummer cover of k lines (all points
    of multiplicity >= 3 blown up), t = {r: t_r}."""
    f0 = sum(t.values())
    f1 = sum(r * v for r, v in t.items())
    return n_exp ** (k - 3) * (n_exp ** 2 * (3 - 2 * k + f1 - f0)
                               + 2 * n_exp * (k - f1 + f0) + f1 - t.get(2, 0))


def section2():
    for n in range(4, 10):
        for t3 in range(0, comb(n, 2) // 3 + 1):
            c1sq, c2 = chern_plane(n, t3)
            assert c1sq - c2 == Fr(2, 9) * (n * n - 11 * n + 27 + t3)
            assert c2 == 3 + t3 - Fr(4, 3) * (n + t3) + Fr(4, 9) * comb(n, 2)
            t2 = comb(n, 2) - 3 * t3
            assert c2 * 3 ** (n - 1) == hirzebruch_c2(3, n, {2: t2, 3: t3})
    # complete intersections of n-3 cubics in P^{n-1} (general position)
    for n in (4, 5, 6):
        c1sq, c2 = chern_plane(n, 0)
        assert c1sq * 3 ** (n - 1) == (2 * n - 9) ** 2 * 3 ** (n - 3)
    print("Section 2 Chern formulas: agree with Hirzebruch's c_2 and with CI cases")
    print("  least t3 with (c1^2-c2)/N > 0 (combinatorial bound only):",
          {n: max(0, -(n * n - 11 * n + 27) + 1) for n in range(6, 10)})
    # c-estimates
    assert all(Fr(1, 9) * 3 + 2 - Fr(7, 3) >= 0 for _ in [0])
    assert [n for n in range(4, 12) if Fr(5 * n - 27, 9) > 0][0] == 6
    c = Fr(2, 15)
    assert c * 3 + 2 - Fr(7, 3) >= 0                       # lines with m=3
    assert all(c * m + 3 - Fr(2 * m + 1, 3) >= 0 for m in range(3, 6))
    assert c * 6 + 3 - Fr(13, 3) < 0                       # fails at m=6: why the projection case exists
    assert [n for n in range(4, 12) if Fr(8 * n - 60, 15) > 0][0] == 8
    # K4 minus an edge: B = (1/3)(H - E1 - E2), strict line has C^2 = 1 - 2 = -1
    a = Fr(2 * 5, 3) - 3
    assert a == Fr(1, 3) and 2 - Fr(7, 3) == Fr(-1, 3)
    print("  c-estimates and the K4-e kappa=0 divisor confirmed")


# ---------------------------------------------------------------- 3. example plane
def icbrt(n):
    s = -1 if n < 0 else 1
    n = abs(n)
    x = round(n ** (1 / 3))
    for y in (x - 1, x, x + 1):
        if y >= 0 and y ** 3 == n:
            return s * y
    return None


def section1(bound=1500):
    def values(A, B, C):
        P, Q = (A, 2 * A, C), (-B, -3 * B, -2 * C - B)
        return [[P[i] - Q[j] for j in range(3)] for i in range(3)]
    v = values(5, 2, 31)
    flat = [x for row in v for x in row]
    assert v == [[7, 11, 69], [12, 16, 74], [33, 37, 95]]
    assert min(flat) > 0 and len(set(flat)) == 9
    nw = [(1, 1), (1, 3), (2, 1), (2, 3)]              # A+B, A+3B, 2A+B, 2A+3B
    assert values(0, 0, 1)[0][:2] == [0, 0] and values(0, 0, 1)[1][:2] == [0, 0]
    # four distinct branch points: all 2x2 minors of the coefficient matrix nonzero
    assert all(a * d - b * c != 0 for (a, b), (c, d) in combinations(nw, 2))
    # the curve z_k^3 = a_k s + b_k t in P^3: smooth CI of two cubics, genus 1 + 9 = 10
    print("Section 1 example: physical point and pencil confirmed; direction curve smooth, genus",
          1 + 9 * (3 + 3 - 4) // 2)
    # rational points: directions (A:B) with all four NW values cubes up to one scalar
    hits = []
    for A in range(-bound, bound + 1):
        for B in range(0, bound + 1):
            if gcd(A, B) != 1 or (B == 0 and A != 1):
                continue
            w = [a * A + b * B for a, b in nw]
            if 0 in w:
                continue
            if all(icbrt(w[0] ** 2 * x) is not None for x in w[1:]):
                hits.append((A, B, w))
    print("  directions with |A|,B <=", bound, "carrying four cube values:", hits)


# ---------------------------------------------------------------- 4. finite field and Q(i)
def f25():
    # F_25 = F_5[th]/(th^2 - 2); elements (a, b) = a + b th
    def mul(x, y):
        return ((x[0] * y[0] + 2 * x[1] * y[1]) % 5, (x[0] * y[1] + x[1] * y[0]) % 5)

    def add(x, y):
        return ((x[0] + y[0]) % 5, (x[1] + y[1]) % 5)

    def pmul(f, g):                                    # ascending coefficients
        h = [(0, 0)] * (len(f) + len(g) - 1)
        for i, a in enumerate(f):
            for j, b in enumerate(g):
                h[i + j] = add(h[i + j], mul(a, b))
        return h

    def ppow(f, n):
        r = [(1, 0)]
        for _ in range(n):
            r = pmul(r, f)
        return r

    th = (0, 1)
    assert mul(th, mul(th, mul(th, mul(th, th)))) == (0, 4)   # th^5 = -th
    for q in (5, 125):
        d = (q + 1) // 3
        roots = {}
        for i, j in product(range(3), repeat=2):
            s = (i, j)                                 # u_i + th v_j
            roots[i, j] = ppow([s, (1, 0)], d)         # (T + s)^d
        cubes = {k: ppow(r, 3) for k, r in roots.items()}
        for (i, j) in product((1, 2), repeat=2):
            for k in range(q + 2):
                tot = (0, 0)
                for (a, b), sg in (((0, 0), 1), ((i, j), 1), ((i, 0), -1), ((0, j), -1)):
                    c = cubes[a, b][k]
                    tot = add(tot, c if sg == 1 else ((-c[0]) % 5, (-c[1]) % 5))
                assert tot == (0, 0)
        assert len({tuple(r) for r in roots.values()}) == 9
        # closed form c^3 = T^{q+1} + u(T^q+T) + u^2 + th v (T^q - T) - th^2 v^2
        for (i, j), c in cubes.items():
            u, v = (i, 0), (j, 0)
            want = [(0, 0)] * (q + 2)
            want[q + 1] = (1, 0)
            want[q] = add(u, mul(th, v))
            want[1] = add(u, ((-mul(th, v)[0]) % 5, (-mul(th, v)[1]) % 5))
            want[0] = add(mul(u, u), ((-mul(mul(th, th), mul(v, v))[0]) % 5, 0))
            assert c == want, (q, i, j)
    # point-level injectivity of T -> [(T+s)^2] on P^1(F_25), q = 5
    def ev(f, t):
        acc, pw = (0, 0), (1, 0)
        for a in f:
            acc, pw = add(acc, mul(a, pw)), mul(pw, t)
        return acc
    F = [(a, b) for a in range(5) for b in range(5)]
    def inv(x):
        return next(y for y in F if mul(x, y) == (1, 0))
    def proj(vec):
        k = next(x for x in vec if x != (0, 0))
        ik = inv(k)
        return tuple(mul(ik, x) for x in vec)
    shifts = [(i, j) for i in range(3) for j in range(3)]
    pts = [proj([mul(add(t, s), add(t, s)) for s in shifts]) for t in F]
    pts.append(tuple([(1, 0)] * 9))                    # T = infinity
    assert len(set(pts)) == 26
    print("Section 4: F_25 grids for q=5,125 rebuilt (closed form and rectangles);",
          "q=5 parametrisation injective on P^1(F_25)")


def gaussian_chart():
    # polynomials in T with coefficients a + b i stored as complex ints (a, b)
    def add(f, g):
        n = max(len(f), len(g))
        f, g = f + [(0, 0)] * (n - len(f)), g + [(0, 0)] * (n - len(g))
        return [(a[0] + b[0], a[1] + b[1]) for a, b in zip(f, g)]

    def neg(f):
        return [(-a, -b) for a, b in f]

    def mul(f, g):
        h = [(0, 0)] * (len(f) + len(g) - 1)
        for i, (a, b) in enumerate(f):
            for j, (c, d) in enumerate(g):
                x, y = h[i + j]
                h[i + j] = (x + a * c - b * d, y + a * d + b * c)
        return h

    def trim(f):
        while f and f[-1] == (0, 0):
            f = f[:-1]
        return f

    I = [(0, 1)]
    S = [(1, 0), (1, 0), (1, 0)]
    U = mul(I, add(S, neg([(3, 0), (3, 0)])))
    V = mul(I, add(S, neg([(0, 0), (3, 0), (3, 0)])))
    Ys = [U, V, neg(add(U, V))]
    # conic U^2 + UV + V^2 = -3 S^2
    assert trim(add(add(add(mul(U, U), mul(U, V)), mul(V, V)), mul([(3, 0)], mul(S, S)))) == []
    rows = [[add(mul(y, y), mul([(2, 0)], mul(S, S))) for y in Ys],
            [mul(S, add(S, y)) for y in Ys],
            [mul(S, add(S, neg(y))) for y in Ys]]
    cube = [[mul(r, mul(r, r)) for r in row] for row in rows]
    for i, j in product((1, 2), repeat=2):
        rect = add(add(cube[0][0], cube[i][j]), neg(add(cube[i][0], cube[0][j])))
        assert trim(rect) == []
    # nonconstant: some root ratio r_ab / r_00 differs at T = 2 and T = 5
    r00 = rows[0][0]

    def ev(f, t):
        x = (0, 0)
        p = (1, 0)
        for a, b in f:
            x = (x[0] + a * p[0] - b * p[1], x[1] + a * p[1] + b * p[0])
            p = (p[0] * t, p[1] * t)
        return x

    def cm(a, b):
        return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
    moving = any(cm(ev(rows[a][b], 2), ev(r00, 5)) != cm(ev(rows[a][b], 5), ev(r00, 2))
                 for a in range(3) for b in range(3))
    assert moving
    print("Gaussian chart: conic and all four rectangle identities hold as polynomial",
          "identities over Z[i]; the root map is nonconstant")


if __name__ == "__main__":
    section3()
    section2()
    section1()
    f25()
    gaussian_chart()
