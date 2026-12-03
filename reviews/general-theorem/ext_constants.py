"""Independent recomputation for the referee report on the extensions (commit 2a193d5).

Written from the statements in INSTANCES.md, not from instances.py.  Exact rational
arithmetic decides every integer constant; floating point is used only to display
slack and for the Faltings-height values, which are compared against wide margins.
Run:  nice -n 19 python3 -B ext_constants.py
"""
from fractions import Fraction as F
from math import log, sqrt, pi, exp
import cmath

ok = True


def check(cond, msg):
    global ok
    if not cond:
        ok = False
        print("FAIL:", msg)


def least_h(scale_sq_times_degree_over_2b):
    """Least integer h >= 0 with (2^h - 1)^2 >= the given rational number."""
    h = 0
    while F((2**h - 1) ** 2) < scale_sq_times_degree_over_2b:
        h += 1
    return h


def max_log2(K, c, b):
    """Numerical max over L >= 0 of log2[(1 + c sqrt L)^K e^{-bL}] (golden-section on sqrt L)."""
    g = lambda u: (K * log(1 + c * u) - b * u * u) / log(2)
    lo, hi = 0.0, 10 * sqrt(K / b) + 10
    for _ in range(300):
        m1, m2 = lo + (hi - lo) * 0.382, lo + (hi - lo) * 0.618
        if g(m1) < g(m2):
            lo = m1
        else:
            hi = m2
    return g((lo + hi) / 2)


print("== 1. Cube prefactors (C2) ==")
for eta in (F(1, 10), F(1, 100)):
    j = 0
    while F(129 + 12 * j, 2**j) > F(9, 10) * eta:
        j += 1
    delta = F(1, 2**j)
    e_j = F(129 + 12 * j, 2**j)
    # exponent of Z in (C2) is delta[1 + 32 log(1 + 49/sqrt(delta))] <= e_j
    expo = float(delta) * (1 + 32 * log(1 + 49 / sqrt(float(delta))))
    check(expo <= float(e_j), "cube exponent bound")
    b = eta - e_j
    check(b > 0, "cube slack")
    # max of (1 + 49 sqrt L)^64 e^{-bL} <= (1 + 49 sqrt(64/(2b)))^64 <= 2^(64h)
    h = least_h(F(49**2 * 64) / (2 * b))
    check(2 * 6**4 <= 2**12, "2*6^4 <= 2^12")
    total = 12 + 64 * h
    true_max = log(2 * 6**4, 2) + max_log2(64, 49, float(b))
    print(f"eta={eta}: j={j}, delta=1/{2**j}, exponent {expo:.6f} <= e_j={float(e_j):.6f}, "
          f"b={float(b):.6f}, h={h}, constant 2^{total}  (true max of the prefactor ~2^{true_max:.1f})")
    check(total == {F(1, 10): 716, F(1, 100): 780}[eta], "cube constant differs from INSTANCES")

print("\n== 2. Square prefactors (S2) ==")
for eta in (F(1, 10), F(1, 100)):
    delta = eta / 2
    s = 1
    while F((s - 1) ** 2) * delta < 16:      # least s with s - 1 >= 4/sqrt(delta)
        s += 1
    check(log(1 + 4 / sqrt(float(delta))) <= log(s), "log(1+4/sqrt delta) <= log s")
    P = s**5
    K = 8 + 4 * ((P + 1) // 2)
    b = eta - F(9, 5) * delta                 # = eta/10
    check(b == eta / 10, "square slack")
    h = least_h(F(16 * K) / (2 * b))
    total = 5 + K * h
    check(28 <= 2**5, "28 <= 2^5")
    true_max = log(28, 2) + max_log2(K, 4, float(b))
    print(f"eta={eta}: delta={delta}, s={s}, P={P:,}, K={K:,}, h={h}, constant 2^{total:,}  "
          f"(true max of the prefactor ~2^{true_max:,.0f})")
    check(total == {F(1, 10): 79235333, F(1, 100): 28879697973}[eta], "square constant differs from INSTANCES")

print("\n== 3. Maximum lemma: (1+c sqrt L)^K e^{-bL} <= (1 + c sqrt(K/(2b)))^K ==")
for (K, c, b) in [(64, 49, 0.03335), (64, 49, 0.0051), (4952208, 4, 0.01), (10, 3, 0.5), (1, 1, 2.0)]:
    lhs = max_log2(K, c, b)
    rhs = K * log(1 + c * sqrt(K / (2 * b)), 2)
    check(lhs <= rhs + 1e-9, f"max lemma K={K}")
    print(f"K={K}, c={c}, b={b}: numerical max 2^{lhs:,.2f} <= bound 2^{rhs:,.2f}")

print("\n== 4. Faltings and theta heights of the two CM curves (Deligne/Pazuki normalisation) ==")
for name, tau_re, tau_im in [("Y^2=X^3+1 (j=0)", -0.5, sqrt(3) / 2), ("Y^2=X^3-X (j=1728)", 0.0, 1.0)]:
    q_abs = exp(-2 * pi * tau_im)
    q = cmath.rect(exp(-2 * pi * tau_im), 2 * pi * tau_re)
    prod = 1
    for m in range(1, 200):
        prod *= (1 - q**m) ** 24
    delta_abs = abs(q * prod)
    norm = (4 * pi * tau_im) ** 6 * delta_abs
    hF = -log(norm) / 12
    hF_mod = hF + 0.5 * log(tau_im)
    theta_bound = 0.5 * hF_mod + 6 * 16 * log(16)
    print(f"{name}: |q|={q_abs:.6f} in (1/600,1/200): {1/600 < q_abs < 1/200}, |Delta|={delta_abs:.6e}, "
          f"h_F={hF:.4f}, h'_F={hF_mod:.4f}, h_theta <= {theta_bound:.2f}")
    check(1 / 600 < q_abs < 1 / 200 and hF < 0 and theta_bound < 268, "theta estimate")
base = 34 + log(1024, 2) + log(4608, 2)
print(f"log2(2^34 * 1024 * 4608) = {base:.4f} < 57: {base < 57};  3*268 = {3*268} < 1024")
check(base < 57 and 3 * 268 < 1024, "2^57")

print("\n== 5. Degrees and exponents of (M1), (M2) ==")
# On E^3 with M the product principal polarization: c1(M)^3 = 3! ; a divisor in |M^3| has
# M-degree c1(M)^2 . 3 c1(M) = 18 and M^16-degree 16^2 * 18.
c1M3 = 6
check(3 * c1M3 == 18 and 16**2 * 18 == 4608 and 27 * c1M3 == 162, "degrees")
print(f"c1(M)^3 = {c1M3}, (3c1(M))^3 = {27*c1M3}, M-degree of a divisor in |M^3| = {3*c1M3}, "
      f"M^16-degree = {256*3*c1M3}")
expo = 3 ** (5 * (2 + 1) ** 2)
check(expo == 3**45, "3^45")
print("g^(5(dim V+1)^2) with g=3, dim V=2: 3^45 =", expo)
print("two packets: 2*57 = 114;  1 + 3(16 + 8 log Y) = 49 + 24 log Y")

print("\n== 6. BTVA surface = our root surface (up to a permutation of coordinates) ==")
# Lucas parametrisation of 3x3 magic squares: its nine entries are exactly m + iS + jD.
import random
for _ in range(50):
    m, a, b2 = (random.randint(-99, 99) for _ in range(3))
    sq = [m + a, m - a - b2, m + b2,
          m - a + b2, m, m + a - b2,
          m - b2, m + a + b2, m - a]
    x = sq  # stand-ins for the squared coordinates x_1^2..x_9^2
    sums = [x[0] + x[1] + x[2], x[3] + x[4] + x[5], x[6] + x[7] + x[8],
            x[0] + x[3] + x[6], x[1] + x[4] + x[7], x[0] + x[4] + x[8], x[2] + x[4] + x[6]]
    check(len(set(sums)) == 1, "Lucas square satisfies the BTVA relations")
    additive = sorted(m + i * a + j * b2 for i in (-1, 0, 1) for j in (-1, 0, 1))
    check(sorted(sq) == additive, "entries are m + iS + jD")
print("50 random Lucas squares satisfy BTVA's seven equal sums; entries = {m+iS+jD}: both 3-dimensional,"
      " so the two linear spaces of values agree up to a fixed permutation")

print("\nPASS" if ok else "\nFAIL")
