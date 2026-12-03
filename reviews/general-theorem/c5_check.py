"""Independent checks for the referee report on Theorem 5c and the reworked squares instance
(commit 5640572).  Written from the text of THEOREM.md 3.3 and INSTANCES.md 3, not from instances.py.
Run:  nice -n 19 python3 -B c5_check.py   (small memory: a sieve to 2*10^6)
"""
from fractions import Fraction as F
from math import log, sqrt, pi, ceil, isqrt, floor

ok = True


def check(cond, msg):
    global ok
    if not cond:
        ok = False
        print("FAIL:", msg)


GAMMA_POW = (1, F(4, 3), 2, 4, 8, F(64, 3), 64, 256)          # gamma_r^r, r = 1..8


def strict_box(r, delta):
    """Largest integer b with b < (2 gamma_r / delta)^{r/2}, i.e. b^2 < gamma_r^r (2/delta)^r."""
    q = GAMMA_POW[r - 1] * (F(2) / delta) ** r
    b = isqrt(q.numerator // q.denominator)
    while F(b * b) >= q:
        b -= 1
    while F((b + 1) ** 2) < q:
        b += 1
    return b


print("== 1. (S2a) constants ==")
for eta in (F(1, 10), F(1, 100)):
    delta = 3 * eta / 4
    s = eta / delta
    check(s == F(4, 3), "s = 4/3")
    a = 1
    while F((a - 1) ** 2) * delta < 10:                       # least a with a >= 1 + sqrt(10/delta)
        a += 1
    exp2 = 3 + 4 * ceil(log(a, 2) - 1e-12) + ceil(F(13 * a**3, 4))
    # exact ceil(log2 a) by integers
    k = 0
    while 2**k < a:
        k += 1
    exp2 = 3 + 4 * k + -(-13 * a**3 // 4)
    print(f"eta={eta}: delta={delta}, a={a}, prefactor exponent {exp2}")
    check(exp2 == {F(1, 10): 7160, F(1, 100): 178361}[eta], "square prefactor differs from INSTANCES")
    # the three elementary comparisons
    check(3 * (1 + 2 ** (-4 / 3)) <= 8, "3(1+2^-s) <= 2^3")
    check(pi / (sqrt(2) * log(2)) < 13 / 4, "pi/(sqrt2 log2) < 13/4")
    xs = [i / 100 for i in range(0, 5001)]
    worst = max(8 * (x + 2 + 0.35 * float(delta)) / (float(delta) * (x + 1.7)) for x in xs)
    check(worst <= 10 / float(delta), "8(x+2+0.35d)/(d(x+1.7)) <= 10/d")
    # (S2)'s squared term at L <= L0 with the exact constants (not the rounded 0.35, 1.7)
    worst_exact = max(4 * ((x + 2) / float(delta) + 0.5 * log(2)) / ((x + 2.5 * log(2)) / 2) for x in xs)
    check(worst_exact <= 10 / float(delta), "exact squared term <= 10/delta")
    check(1 + sqrt(10 / float(delta)) <= a, "base <= a")

# 2(1+w) <= (4/3)(x+2) for squarefree odd parts: worst case n = 3*5*7*... (primorial-type)
odd_primes = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
for w in range(0, len(odd_primes) + 1):
    n = 1
    for p in odd_primes[:w]:
        n *= p
    check(2 * (1 + w) <= F(4, 3) * (log(n) + 2), f"omega inequality w={w}")
print("2(1+w) <= (4/3)(log n + 2) holds at the smallest n with w odd prime factors, w = 0..14")

print("\n== 2. Pointwise inequality E^-eta P_n(L) <= n^-s a^(4(1+w)) on a grid ==")


def omega_odd(n):
    w, p = 0, 3
    m = n
    while m % 2 == 0:
        m //= 2
    while p * p <= m:
        if m % p == 0:
            w += 1
            while m % p == 0:
                m //= p
        p += 2
    return w + (1 if m > 1 else 0)


for eta in (F(1, 10), F(1, 100)):
    delta = float(3 * eta / 4)
    e = float(eta)
    a = {F(1, 10): 13, F(1, 100): 38}[eta]
    worst = -1e9
    for n in list(range(1, 400)) + [3 * 5 * 7 * 11 * 13, 2 * 3 * 5 * 7 * 11 * 13 * 17, 9699690]:
        # squarefree only
        if any(n % (p * p) == 0 for p in range(2, isqrt(n) + 1)):
            continue
        x = log(n)
        w = omega_odd(n)
        Lmin = max(log(2), x / delta)
        for t in range(0, 400):
            L = Lmin * (1.05 ** t)
            base = 1 + 2 * sqrt((L + 0.5 * log(2)) / ((x + 2.5 * log(2)) / 2))
            lhs = -e * L + 4 * (1 + w) * log(base)
            rhs = -(4 / 3) * x + 4 * (1 + w) * log(a)
            worst = max(worst, lhs - rhs)
    print(f"eta={eta}: max over grid of log[E^-eta P_n] - log[n^-s a^(4(1+w))] = {worst:.4f} (<= 0 required)")
    check(worst <= 1e-12, "pointwise inequality")

print("\n== 3. Actual size of the Euler product versus the stated bound ==")
N = 2_000_000
sieve = bytearray([1]) * (N + 1)
sieve[0:2] = b"\x00\x00"
for i in range(2, isqrt(N) + 1):
    if sieve[i]:
        sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
for a in (13, 38):
    s = 4 / 3
    tot = sum(log(1 + a**4 * p ** (-s)) for p in range(3, N + 1) if sieve[p])
    tail = a**4 * 3 * N ** (-1 / 3) / log(N)    # crude tail: sum_{p>N} a^4 p^-s <~ a^4 * 3 N^{-1/3}/log N
    actual = (log(3) + 4 * log(a) + log(1 + 2 ** (-s)) + tot + tail) / log(2)
    print(f"a={a}: actual log2 prefactor ~ {actual:,.0f}  (stated {3 + 4*ceil(log(a,2)) + ceil(13*a**3/4):,})")

print("\n== 4. Strict coefficient boxes (S3) ==")
table = {
    F(3, 40): [5, 30, 194, 1422, 10386, 87586],
    F(1, 10): [4, 23, 126, 799, 5059, 36950],
    F(3, 400): [16, 307, 6158, 142222, 3284481, 87586174],
    F(1, 100): [14, 230, 3999, 79999, 1599999, 36950417],
}
for delta, claimed in table.items():
    got = [strict_box(r, delta) for r in range(1, 7)]
    print(f"delta={delta}: {got}  {'matches' if got == claimed else 'DIFFERS from ' + str(claimed)}")
    check(got == claimed, f"box table at delta={delta}")
print("earlier cutoff eta/2: rank-two boxes", strict_box(2, F(1, 20)), strict_box(2, F(1, 200)))

print("\n== 5. Sieve threshold ==")
dstar = 4 / (75 * sqrt(3))
print(f"delta_* = 4/(75 sqrt 3) = {dstar:.7f}")
# box(delta) <= 74  <=>  (2 gamma_2/delta) <= 75  <=>  delta >= 4/(75 sqrt3)
for dq in (F(30792, 10**6), F(30793, 10**6)):
    print(f"  delta={float(dq):.6f}: rank-two strict box {strict_box(2, dq)}")
check(strict_box(2, F(30793, 10**6)) == 74 and strict_box(2, F(30792, 10**6)) == 75, "threshold")
print(f"  continuous bound at delta_*: 2 gamma_2/delta_* = {2 * (2 / sqrt(3)) / dstar:.6f}")

print("\n== 6. Size of the o(1) in the explicit E^(delta+o(1)) form (squares, three pairs) ==")
# exponent excess e(L) = [log 3 + 4(1+P) log(1+4 sqrt L)]/L + 4 delta log(1+4/sqrt delta)/log P, P = max(2, floor sqrt L)
for delta in (0.1, 0.075, 0.01):
    row = []
    for L in (1e3, 1e6, 1e9, 1e12, 1e20, 1e30):
        P = max(2, floor(sqrt(L)))
        exc = (log(3) + 4 * (1 + P) * log(1 + 4 * sqrt(L))) / L + 4 * delta * log(1 + 4 / sqrt(delta)) / log(P)
        row.append(f"logE=1e{int(round(log(L,10)))}: {exc:.3f}")
    print(f"delta={delta}: " + ";  ".join(row))
print("For comparison the (S2a) form has no o(1): E^eta with a fixed prefactor.")

print("\n== 7. Theorem 5c constants for the families (k = Q) ==")
# congruent-number / quadratic twists with full rational 2-torsion, K = Q, ell = 2, S_0 = {2}
A = 2 * (1 + 0 + 1 + 0)
B = 2 * 1
print(f"y^2=x^3-n^2x: K=Q, ell=2, S_0={{2}}: A={A}, B={B}, so R <= {A} + {B} omega(n)  (sharp descent: 2 omega(2n))")
# cubic gap family y^2 = x^3 + 16 m^2 over Q: K = Q(mu_3) (sqrt(16)=4 rational), ell = 3, S_0 = primes over 6 (two primes)
A = 2 * (0 + 1 + 2 + 0)
B = 2 * 2
print(f"y^2=x^3+16m^2: K=Q(omega), ell=3, S_0={{(2),(sqrt-3)}}: A={A}, B={B}, so R <= {A} + {B} omega(m)  (Programme B: 6+4 omega(m))")

print("\nPASS" if ok else "\nFAIL")
