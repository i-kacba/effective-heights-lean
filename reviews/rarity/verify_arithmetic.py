"""Independent replay of the arithmetic in exotic/rarity/REPORT.md.

Written by the referee from the statements in the report, not from check.py.
Exact rationals where an inequality is claimed; Decimal (60 digits) only to
print reference values. Run: nice -n 19 python3 -B verify_arithmetic.py
"""

from decimal import Decimal, getcontext
from fractions import Fraction as Q
from itertools import combinations
import random

getcontext().prec = 60


def ln(x):
    return Decimal(x).ln()


def sqrt(x):
    return Decimal(x).sqrt()


# ---------------------------------------------------------------- section 1
def section1():
    # |D| <= 3 M^2 for A,B,C in [0,M]: D = A^2+B^2+C^2-2AB-2AC-2BC.
    # Exhaustive on a grid of rationals in [0,1] (scale invariance), plus the
    # two closed-form extremes (M,0,0) -> M^2 and (M,M,M) -> -3M^2.
    pts = [Q(i, 12) for i in range(13)]
    best_pos, best_neg = Q(0), Q(0)
    for a in pts:
        for b in pts:
            for c in pts:
                d = a * a + b * b + c * c - 2 * (a * b + a * c + b * c)
                best_pos, best_neg = max(best_pos, d), min(best_neg, d)
    assert best_pos == 1 and best_neg == -3
    # So h(t) <= log(4 Z^12) for t = 4u^3/D, u <= Z^4, |D| <= 3 Z^12.
    # hhat <= h(t)/6 + 0.36621 <= 2 log Z + log(4)/6 + 0.36621.
    c = ln(4) / 6 + Decimal("0.36621")
    assert c < Decimal("0.6")
    # 2 log Z + 0.6 <= 3 log(2Z) for Z >= 1 since 3 log 2 > 0.6.
    assert 3 * ln(2) > Decimal("0.6")
    # gamma_r h / mu <= r * 3L / 0.074 < 41 r L.
    assert Q(3) / Q(74, 1000) < 41
    print(f"[1] |D|<=3M^2 on the box; mark height constant {c:.5f} < 0.6; 3/0.074 = {3/0.074:.3f} < 41")

    # Segre degree of the graph closure: 12 * 3^4 * (1 + 9*6)^4.
    A0 = 12 * 3**4 * (1 + 9 * 6) ** 4
    assert A0 == 8_894_407_500

    # Numerical class of F_q^*[O] on E^9 for integer q is the matrix q q^T
    # (identifying NS(E^9) with symmetric matrices for the Z-part).
    # Lagrange identity: (sum q^2) I - q q^T = sum_{i<j} v_ij v_ij^T,
    # v_ij = q_j e_i - q_i e_j; every right-hand term is PSD (nef).
    rng = random.Random(1)
    for _ in range(200):
        q = [rng.randint(-50, 50) for _ in range(9)]
        s = sum(x * x for x in q)
        lhs = [[(s if i == j else 0) - q[i] * q[j] for j in range(9)] for i in range(9)]
        rhs = [[0] * 9 for _ in range(9)]
        for i, j in combinations(range(9), 2):
            v = [0] * 9
            v[i], v[j] = q[j], -q[i]
            for a in range(9):
                for b in range(9):
                    rhs[a][b] += v[a] * v[b]
        assert lhs == rhs
    # The plane-cubic hyperplane is 3[O], so sum_i pi_i^*[O] <= A/3: the cut
    # factor 9 M^2 in the report is valid (3 M^2 would also do).
    print("[1] Lagrange identity for F_q^*[O] verified on 200 random words; A0 =", A0)

    # Logarithmic powers: systems ~ M^(1+r(9-r)), squared total degree ~ M^(4(9-r)),
    # M_r ~ L^(r/2), BCK kappa = 12.
    powers = {}
    for r in range(0, 9):
        words = 1 + r * (9 - r)
        powers[r] = Q(r, 2) * (words + 4 * (9 - r)) + 12
    print("[1] L-power per rank (r: power):", {r: str(p) for r, p in powers.items()})
    assert powers[2] == 55 and powers[3] == Q(153, 2) and powers[4] == 94
    assert max(powers[r] for r in range(5)) == 94
    # Large-class regime: log|d|/36 - 0.27 >= log|d|/72 iff log|d| >= 19.44.
    assert Q(1944, 100) / 36 - Q(27, 100) == Q(1944, 100) / 72
    print("[1] rank<=4 primitive power 94, +1 for multiples = 95; large-class cutoff 19.44 exact")


# ---------------------------------------------------------------- section 3
def section3():
    # Rank of E_d(Q) <= rank E_d(K) <= 2 dim K(S,2) - 2,
    # dim K(S,2) <= n + |S| + log_2 h_K, n <= 6, |S| <= 6(2 + omega),
    # h_K <= |Delta_K|^{n/2} <= |Delta_K|^3, log|Delta_K| <= 9 log 3 + 16 log 2 + 4U.
    c0 = 9 * ln(3) + 16 * ln(2)
    assert c0 < 22
    # rank <= 2(6 + 12 + 6 omega + 3 (22 + 4U)/log 2) - 2 with omega <= U/log 2.
    # Coefficients, using 1/log 2 < 3/2 (log 2 > 2/3):
    const = 2 * (6 + 12) - 2 + 2 * 3 * 22 * Q(3, 2)
    coefU = 2 * 3 * 4 * Q(3, 2) + 2 * 6 * Q(3, 2)
    assert const == 232 and coefU == 54
    assert ln(2) > Decimal(2) / 3
    print(f"[3] 9log3+16log2 = {c0:.4f} < 22; rank bound 232 + 54U <= 240 + 54U (needs omega(d) <= U/log 2)")

    # Floor mu >= m/200, m = 1 + U.
    cut = Q(138, 10)
    assert (1 + cut) / 200 == Q(74, 1000)
    assert cut / 36 - Q(27, 100) >= (1 + cut) / 200 and Q(1, 36) > Q(1, 200)
    # 4 (240 + 54U) = 744 + 216 m.
    assert 4 * 240 + 4 * 54 * (-1) == 744 and 4 * 54 == 216

    # beta(delta) = delta [1 + 216 log(1 + 2 sqrt(600/delta))] at delta = 1/4000.
    delta = Decimal(1) / 4000
    t = 2 * sqrt(Decimal(600) / delta)
    beta = delta * (1 + 216 * (1 + t).ln())
    assert beta < Decimal(9) / 20
    print(f"[3] beta(1/4000) = {beta:.6f} < 0.45")

    # f(x) = x log(1 + 2 sqrt(600/x)) increasing and concave: spot check on a grid.
    def f(x):
        return x * (1 + 2 * sqrt(Decimal(600) / x)).ln()

    xs = [Decimal(k) / 10000 for k in range(1, 4000)]
    vals = [f(x) for x in xs]
    for a, b, c in zip(vals, vals[1:], vals[2:]):
        assert b > a and (a + c) - 2 * b < 0

    # g(x) = -x + 216 log(1 + 2 sqrt(600 x)); claim sup g < 1243.
    # g'(x) = 0 iff s(1+2s) = 129600 with s = sqrt(600 x).
    s = (-1 + sqrt(1 + 8 * 129600)) / 4
    x0 = s * s / 600
    gmax = -x0 + 216 * (1 + 2 * s).ln()
    assert gmax < 1243
    # Exact version of the report's tangent bound: t0 = 2 sqrt(64800) in (500, 510)
    assert 500**2 < 4 * 64800 < 510**2
    print(f"[3] sup g = {gmax:.4f} at x = {x0:.3f} (< 1243); exponent 1 + 1244/4000 = {1 + Q(1244, 4000)}")
    assert 1 + Q(1244, 4000) == Q(1311, 1000) < Q(33, 25) < Q(4, 3)
    # 1 + 1244 delta < 4/3 exactly for delta < 1/3732 (equality at 1/3732).
    assert Q(1, 3732) * 1244 == Q(1, 3)


# ---------------------------------------------------------------- section 2 geometry
def k33_supports():
    # Edges of K_{3,3} = cells (i,j). A set of varying edges with no vertex of
    # valence one: check (a) the edges are connected through shared vertices
    # (line graph connected), so all varying covectors are proportional.
    cells = [(i, j) for i in range(3) for j in range(3)]
    count = 0
    for k in range(1, 10):
        for es in combinations(cells, k):
            deg = {}
            for i, j in es:
                deg[("r", i)] = deg.get(("r", i), 0) + 1
                deg[("c", j)] = deg.get(("c", j), 0) + 1
            if any(v == 1 for v in deg.values()):
                continue
            # line-graph connectivity
            seen, stack = {es[0]}, [es[0]]
            while stack:
                a = stack.pop()
                for b in es:
                    if b not in seen and (a[0] == b[0] or a[1] == b[1]):
                        seen.add(b)
                        stack.append(b)
            assert len(seen) == len(es)
            count += 1
    print(f"[2] {count} nonempty edge sets of K33 with no valence-one vertex; all line-graph connected")
    assert count == 49


def cayley_identity():
    # On y^2 = x^3 + 1 with f = (y+1)/(y-1): x^3 = 4f/(f-1)^2.
    rng = random.Random(2)
    for _ in range(100):
        f = Q(rng.randint(-99, 99), rng.randint(1, 99))
        if f == 1:
            continue
        y = (f + 1) / (f - 1)
        assert y * y - 1 == 4 * f / (f - 1) ** 2
    print("[2] Cayley identity x^3 = 4f/(f-1)^2 checked")


def optional_multiples():
    # Referee's optional remark (not part of the report): split the multiples sum
    # at primitive height Z^theta. Below, use the any-rank O(B^{4/3+eps}) count;
    # above, g(x) = -x + 216 log(1 + 2 sqrt(600 x)) is decreasing for x > 107.8,
    # so per unit m the exponent is g(theta/delta). Balancing theta/3 with
    # delta (1 + g(theta/delta)) gives y = theta/delta solving
    # (4/3) y = 1 + 216 log(1 + 2 sqrt(600 y)); exponent 1 + y delta / 3.
    def F(y):
        return Decimal(4) / 3 * y - 1 - 216 * (1 + 2 * sqrt(600 * y)).ln()

    lo, hi = Decimal(200), Decimal(5000)
    assert F(lo) < 0 < F(hi)
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if F(mid) < 0 else (lo, mid)
    print(f"[opt] balancing y = {lo:.3f}; multiples exponent 1 + {lo / 3:.2f} delta "
          f"(= {1 + lo / 3 / 4000:.4f} at delta = 1/4000, versus 1.311)")


if __name__ == "__main__":
    section1()
    k33_supports()
    cayley_identity()
    section3()
    optional_multiples()
    print("PASS")
