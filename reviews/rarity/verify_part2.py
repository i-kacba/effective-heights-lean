"""Independent checks for exotic/rarity/PART2.md (referee script).

Exact rationals for every claimed inequality; Decimal (60 digits) for reference
values. Run: nice -n 19 python3 -B verify_part2.py
"""

from decimal import Decimal, getcontext
from fractions import Fraction as Q
from itertools import combinations
import random

getcontext().prec = 60


def D(x):
    return Decimal(x.numerator) / Decimal(x.denominator) if isinstance(x, Q) else Decimal(x)


def ln(x):
    return D(x).ln()


def sqrt(x):
    return D(x).sqrt()


# ------------------------------------------------------------- rank five
def surface_exponents():
    # Salberger Thm 0.8 (as quoted verbatim by Andreaus, arXiv:2511.07060v3 (4)):
    # B^{3/sqrt d + e} + B^{3/(2 sqrt d) + 2/3 + e} + B^{1+e} off lines, d != 4 exception.
    rows = []
    for d in range(3, 13):
        a = 3 / sqrt(d)
        b = 3 / (2 * sqrt(d)) + D(Q(2, 3))
        rows.append((d, max(a, b, Decimal(1))))
    for d, s in rows:
        print(f"    degree {d:2d}: Salberger exponent {s:.5f}" + ("  < 4/3" if s < D(Q(4, 3)) else ""))
    sigma = dict(rows)[6]
    # d = 5 gives no saving over 4/3, d = 6 is the first degree that does.
    assert dict(rows)[5] > D(Q(4, 3)) and sigma < D(Q(4, 3))
    # Exact: 3/(2 sqrt 6) < 32/25 - 2/3 - 1/2000  <=>  9/24 < (32/25 - 2/3 - 1/2000)^2.
    rem = Q(32, 25) - Q(2, 3) - Q(1, 2000)
    assert rem > 0 and rem * rem > Q(9, 24)
    assert 3 / sqrt(6) < sigma
    print(f"[1] sigma = 2/3 + 3/(2 sqrt 6) = {sigma:.6f} < 32/25 = 1.28 (margin {D(Q(32,25)) - sigma:.6f})")
    # Small-class sector for rank five: exponent < 209/170 at delta = 1/170.
    assert Q(209, 170) < Q(32, 25)
    # Threefolds: sigma + 4/d^{1/3}.
    for dd in (10**6,):
        v = sigma + 4 / D(dd) ** (Decimal(1) / 3)
        assert v < D(Q(33, 25))
        print(f"[3] degree {dd}: sigma + 4/d^(1/3) = {v:.5f} < 33/25")
    need43 = (4 / (D(Q(4, 3)) - sigma)) ** 3
    need3325 = (4 / (D(Q(33, 25)) - sigma)) ** 3
    print(f"[3] threefold degree needed for < 4/3: d > {need43:.0f}; for < 33/25: d > {need3325:.0f}")
    return sigma


# ------------------------------------------------------------- 3-isogeny descent
def isogeny_check():
    # phi(x,y) = ((x^3+4b)/x^2, y(x^3-8b)/x^3) maps y^2=x^3+b to Y^2=X^3-27b.
    rng = random.Random(5)
    for _ in range(200):
        x = Q(rng.randint(-60, 60) or 1, rng.randint(1, 30))
        y = Q(rng.randint(-60, 60), rng.randint(1, 30))
        b = y * y - x ** 3
        if b == 0 or x == 0:
            continue
        X = (x ** 3 + 4 * b) / x ** 2
        Y = y * (x ** 3 - 8 * b) / x ** 3
        assert Y * Y == X ** 3 - 27 * b
    # Rank bound: R_d <= sum over K1=Q(sqrt(-3d)), K2=Q(sqrt d) of 2 + |S| + log_3 h,
    # |S| <= 2(2 + omega), h_K <= |Delta_K|, |Delta_K1| <= 12|d|, |Delta_K2| <= 4|d|,
    # omega <= U/log 2.
    const = 4 + 4 * 2 + ln(48) / ln(3)
    coefU = 4 / ln(2) + 2 / ln(3)
    assert const < 16 and coefU < 8
    print(f"[2] 3-isogeny map verified on random points; R_d <= {const:.3f} + {coefU:.3f} U < 16 + 8U")
    # Packing exponent 4(16 + 8U) = 32 + 32 m with m = 1 + U.
    assert 4 * 16 - 4 * 8 == 32 and 4 * 8 == 32


def small_class_exponents():
    def beta(delta):
        t = 2 * sqrt(600 / D(delta))
        return D(delta) * (1 + 32 * (1 + t).ln())

    b170, b160, b4000 = beta(Q(1, 170)), beta(Q(1, 160)), beta(Q(1, 4000))
    assert b170 < D(Q(209, 170)) and b160 < D(Q(131, 100)) and b4000 < D(Q(1, 15))
    print(f"[2] primitive exponents: delta=1/170 -> {b170:.5f} (<209/170={D(Q(209,170)):.5f}); "
          f"1/160 -> {b160:.5f} (<1.31); 1/4000 -> {b4000:.5f} (<1/15)")
    # Multiples: sup_x -x + 32 log(1 + 2 sqrt(600 x)); stationary at s(1+2s) = 19200.
    s = (-1 + sqrt(1 + 8 * 19200)) / 4
    x0 = s * s / 600
    g = -x0 + 32 * (1 + 2 * s).ln()
    assert g < 154
    print(f"[2] sup of -x + 32 log(1+2 sqrt(600x)) = {g:.4f} at x = {x0:.3f} (< 154); exponent 1 + 155 delta")
    assert Q(155, 465) == Q(1, 3) and 1 + Q(155, 500) < Q(33, 25) and 1 + Q(155, 4000) < Q(26, 25)
    # Referee remark: with multiples at delta = 1/500 the small class gives 1.31 < 33/25.


# ------------------------------------------------------------- packets (section 4)
def packet_numbers():
    assert 6 * 2 * Q(3) / Q(74, 1000) < 492          # rank-two Cramer word, gamma_2 <= 2
    assert 6 * (1 + 3 * 3) ** 2 == 600                # Segre degree of the packet graph
    assert 2 - Q(3, 2) * (1 - Q(2, 4)) == Q(5, 4)
    for e in range(3, 12):                            # alpha threshold 2e/(3(e-2))
        a = Q(2 * e, 3 * (e - 2))
        assert 2 - a * (1 - Q(2, e)) == Q(4, 3)
    assert Q(4, 7) * 2 < Q(6, 5)
    print("[4] packet word box 492 L, graph degree 600, e=4/alpha=3/2 -> 5/4, alpha thresholds, e1=e2=7 -> 8/7")


# ------------------------------------------------------------- dominance of fixed-shape fibres
def fixed_shape_dominance(trials=30):
    """Exact Jacobian test: on the fixed-packet-shape fibre in the additive value
    chart M_ij = 1 + r_i + s_j (r_0 = s_0 = 0), the projection to each of the nine
    frames (projective 4-tuple of values) has rank two. Parameters r1,r2,s1,s2;
    shape ratios B/A, C/A with A = M01 M10, B = M02 M20, C = M12 M21."""
    rng = random.Random(11)

    def dlog_M(i, j):
        # gradient of log M_ij wrt (r1, r2, s1, s2), divided out later by M_ij
        g = [0, 0, 0, 0]
        if i:
            g[i - 1] = 1
        if j:
            g[1 + j] = 1
        return g

    def rank(rows):
        rows = [r[:] for r in rows]
        rk, col = 0, 0
        ncol = len(rows[0])
        for col in range(ncol):
            piv = next((k for k in range(rk, len(rows)) if rows[k][col] != 0), None)
            if piv is None:
                continue
            rows[rk], rows[piv] = rows[piv], rows[rk]
            for k in range(len(rows)):
                if k != rk and rows[k][col] != 0:
                    f = rows[k][col] / rows[rk][col]
                    rows[k] = [a - f * b for a, b in zip(rows[k], rows[rk])]
            rk += 1
        return rk

    frames = [((i, k), (j, l)) for i, k in combinations(range(3), 2) for j, l in combinations(range(3), 2)]
    full = 0
    for _ in range(trials):
        r = [0, Q(rng.randint(1, 50), 7), Q(rng.randint(51, 99), 7)]
        s = [0, Q(rng.randint(1, 50), 11), Q(rng.randint(51, 99), 11)]
        M = [[1 + r[i] + s[j] for j in range(3)] for i in range(3)]

        def dlog(i, j):
            return [Q(x) / M[i][j] for x in dlog_M(i, j)]

        def add(*vs, signs):
            return [sum(sg * v[c] for sg, v in zip(signs, vs)) for c in range(4)]

        # d log(B/A), d log(C/A)
        shape = [
            add(dlog(0, 2), dlog(2, 0), dlog(0, 1), dlog(1, 0), signs=(1, 1, -1, -1)),
            add(dlog(1, 2), dlog(2, 1), dlog(0, 1), dlog(1, 0), signs=(1, 1, -1, -1)),
        ]
        assert rank(shape) == 2
        ok = 0
        for (i, k), (j, l) in frames:
            # projective frame map: ratios M_il/M_ij and M_kj/M_ij (M_kl follows linearly)
            fr = [
                add(dlog(i, l), dlog(i, j), signs=(1, -1)),
                add(dlog(k, j), dlog(i, j), signs=(1, -1)),
            ]
            if rank(shape + fr) == 4:
                ok += 1
        assert ok == 9, ok
        full += 1
    print(f"[2] fixed packet shape fibre dominates all 9 frames (exact Jacobian rank 4) at {full} random points")


# ------------------------------------------------------------- the (3,6,7) real control
def algebraic_example():
    shape, shifts = (3, 6, 7), (100, -99, -1)
    s = [sqrt(a ** 3 + d * d) for a, d in zip(shape, shifts)]
    rows = [
        [s[j] + shifts[j] for j in range(3)],
        [s[j] - shifts[j] for j in range(3)],
        [sum(s) - 2 * s[j] for j in range(3)],
    ]
    S = sum(rows[0])
    for row in rows:
        assert abs(sum(row) - S) < Decimal("1e-50")
    for j in range(3):
        assert abs(sum(rows[i][j] for i in range(3)) - S) < Decimal("1e-50")
    vals = sorted(v for row in rows for v in row)
    assert vals[0] > 0 and all(b - a > Decimal("1e-3") for a, b in zip(vals, vals[1:]))
    # The packet of rows 1,2 has cubed products a_j^3, i.e. root products (3,6,7).
    for j in range(3):
        assert abs(rows[0][j] * rows[1][j] - shape[j] ** 3) < Decimal("1e-45")
    a, b, c = shape
    assert c * (a + b) == a * a + a * b + b * b
    print(f"[2] (3,6,7) control: semi-magic, positive, distinct (min gap {min(b - a for a, b in zip(vals, vals[1:])):.3f}), packet products (3,6,7) on the conic")


if __name__ == "__main__":
    surface_exponents()
    isogeny_check()
    small_class_exponents()
    packet_numbers()
    fixed_shape_dominance()
    algebraic_example()
    print("PASS")
