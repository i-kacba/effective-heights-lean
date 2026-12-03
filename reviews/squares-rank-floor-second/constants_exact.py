#!/usr/bin/env python3
"""Exact checks of every numerical comparison in PROOF-REWRITTEN.md (this folder).

Written from the rewritten proof, not from the repository's scripts.
Only the Python standard library is used.  No floating point enters any check
marked PROOF: integers and fractions.Fraction only; logarithms and square roots
are enclosed in rational intervals with explicit tail bounds.

Run:  python3 constants_exact.py      (a few seconds)
"""
from fractions import Fraction as Fr
from math import isqrt, gcd
import sys

NFAIL = 0
NCHECK = 0


def check(tag, cond, info=""):
    global NFAIL, NCHECK
    NCHECK += 1
    if not cond:
        NFAIL += 1
    print(("PASS " if cond else "FAIL ") + tag + (("   [" + info + "]") if info else ""))


# ---------------------------------------------------------------- rational intervals
def log_interval(q, terms=40):
    """Rational interval [lo, hi] containing log(q) for a positive rational q.
    log v = 2 atanh(w), w = (v-1)/(v+1), for v in [1,2); all terms positive, so a
    partial sum is a lower bound and partial sum + 2 w^(2N+1) / ((2N+1)(1-w^2)) an
    upper bound.  log 2 = 2 atanh(1/3)."""
    q = Fr(q)
    assert q > 0

    def atanh2(w):
        s = Fr(0)
        for j in range(terms):
            s += 2 * w ** (2 * j + 1) / (2 * j + 1)
        tail = 2 * w ** (2 * terms + 1) / ((2 * terms + 1) * (1 - w * w))
        return s, s + tail

    l2lo, l2hi = atanh2(Fr(1, 3))
    k = 0
    while q >= 2:
        q /= 2
        k += 1
    while q < 1:
        q *= 2
        k -= 1
    vlo, vhi = atanh2((q - 1) / (q + 1))
    if k >= 0:
        return k * l2lo + vlo, k * l2hi + vhi
    return k * l2hi + vlo, k * l2lo + vhi


def sqrt_interval(n, digits=30):
    """Rational interval containing sqrt(n) for a positive integer n."""
    s = 10 ** digits
    r = isqrt(n * s * s)
    return Fr(r, s), Fr(r + 1, s)


LOG2 = log_interval(2)
SQ3 = sqrt_interval(3)
print("log 2 in [%.30f, %.30f]" % (float(LOG2[0]), float(LOG2[1])))

print("\n== Theorem A (rank floor) ==")
# (A1) 1/4 log 6 - 1/6 log 2 < L/12  <=>  3 log 6 - 2 log 2 < L  <=>  6^3/2^2 = 54 < e
check("A1  6^3/2^2 = 54, so (1/4)log6-(1/6)log2 < L/12 exactly when e > 54; e >= 65 suffices",
      Fr(6 ** 3, 2 ** 2) == 54 and 54 < 65)
# (A2) the source's route: 6^3 < 2^8 and 2^6 < 65
check("A2  source route: 6^3 < 2^8 and 2^6 < 65 (so (1/4)log6-(1/6)log2 < (1/2)log2 < L/12)",
      6 ** 3 < 2 ** 8 and 2 ** 6 < 65)
# (A3) H < 4L/3 <=> (1/2)log 2 < L/3 <=> 2^3 < e^2
check("A3  H = L + (1/2)log2 < 4L/3 for every e >= 3 (8 < e^2)", 8 < 3 ** 2)
# (A4) concave quadratic at the two endpoints, in units of L
f = lambda a: a * (2 - a) / 2
check("A4  A(2L-A)/2 equals 4L^2/9 at A = 2L/3 and A = 4L/3; vertex at A = L inside",
      f(Fr(2, 3)) == Fr(4, 9) and f(Fr(4, 3)) == Fr(4, 9) and Fr(2, 3) < 1 < Fr(4, 3))
check("A5  4/9 - (7/12)^2 = 5/48", Fr(4, 9) - Fr(7, 12) ** 2 == Fr(5, 48))
# (A6) remark: with the exact cap (1/2)L + (1/12)log 54 the same envelope gives 4/9 - (1/2 + log54/(12L))^2
l54, l65 = log_interval(54), log_interval(65)
cap_hi = Fr(1, 2) + l54[1] / (12 * l65[0])
cap_lo = Fr(1, 2) + l54[0] / (12 * l65[1])
env_lo, env_hi = Fr(4, 9) - cap_hi ** 2, Fr(4, 9) - cap_lo ** 2
check("A6  (remark) at e = 65 the exact-cap envelope gives 4/9 - (1/2 + log54/(12 log65))^2 in (0.1084, 0.1085)",
      Fr(1084, 10000) < env_lo and env_hi < Fr(1085, 10000), "%.6f" % float(env_lo))
check("A7  (remark) a positive determinant needs only e > sqrt(54): (1/2)L + (1/12)log54 < 2L/3 iff e^2 > 54",
      7 ** 2 < 54 < 8 ** 2)

print("\n== Theorem B (relation bounds) ==")
# (B1) b_n = 4 n (6/gcd(6,n))^2 = 144 (n/d)/d >= 24, equality only at n = 6
def b(n):
    d = gcd(6, n)
    return 4 * n * (6 // d) ** 2


def squarefree(n):
    k = 2
    while k * k <= n:
        if n % (k * k) == 0:
            return False
        k += 1
    return True


ok = True
mins = []
for n in range(1, 20001):
    if squarefree(n):
        d = gcd(6, n)
        if b(n) != 144 * (n // d) // d or b(n) < 24:
            ok = False
        if b(n) == 24:
            mins.append(n)
check("B1  b_n = 144(n/d)/d >= 24 for all squarefree n <= 20000; equality only at n = 6",
      ok and mins == [6], "minimisers: %s" % mins)
check("B2  (b+1)^2 + b^2 = 1201 at b = 24 (and it increases with b >= 0)",
      25 ** 2 + 24 ** 2 == 1201)
l1201 = log_interval(1201)
print("     log 1201 in [%.25f, %.25f]" % (float(l1201[0]), float(l1201[1])))
# (B3) 8/(sqrt3 log1201) < 0.652  <=>  8 < 0.652 sqrt3 log1201 ; use lower bounds
lhs = Fr(652, 1000) * SQ3[0] * l1201[0]
check("B3  8/(sqrt3 * log 1201) < 0.652", 8 < lhs,
      "0.652*sqrt3*log1201 >= %.12f" % float(lhs))
# (B4) 4 log2/(sqrt3 log 1201) < 0.226 : upper bound on log 2, lower bounds below
check("B4  8*(1/2 log 2)/(sqrt3 * log 1201) < 0.226", 4 * LOG2[1] < Fr(226, 1000) * SQ3[0] * l1201[0],
      "margin %.3e" % float(Fr(226, 1000) * SQ3[0] * l1201[0] - 4 * LOG2[1]))
coef_hi = 8 / (SQ3[0] * l1201[0])
print("     8/(sqrt3 log1201) <= %.10f ; 4log2/(sqrt3 log1201) <= %.10f"
      % (float(coef_hi), float(4 * LOG2[1] / (SQ3[0] * l1201[0]))))
# (B5) consequence (not claimed in the source): 5 < 8H/(sqrt3 log1201) forces L > 5 sqrt3 log1201/8 - (1/2)log2
thr_hi = 5 * SQ3[1] * l1201[1] / 8 - LOG2[0] / 2
thr_lo = 5 * SQ3[0] * l1201[0] / 8 - LOG2[1] / 2
# smallest integer e with log e > thr_hi :  check e-1 has log <= thr_lo and e has log > thr_hi
e_star = None
for e in range(1500, 1600):
    lo, hi = log_interval(e)
    if lo > thr_hi:
        e_star = e
        break
lo_prev, hi_prev = log_interval(e_star - 1)
check("B5  (remark) a rank-two axis forces e >= %d (log(e-1) < threshold < log e)" % e_star,
      hi_prev < thr_lo, "threshold in [%.6f, %.6f]" % (float(thr_lo), float(thr_hi)))
# (B7) consequence: a two-support relation has q >= 5 and q < 2 sqrt(H/log1201), so H > 25 log1201/4
thr2_lo = 25 * l1201[0] / 4 - LOG2[1] / 2
log10_hi = log_interval(10)[1]
check("B7  (remark) a two-support relation forces log e > 25 log1201/4 - (1/2)log 2 > 19 log 10 + log 1.2, i.e. e > 1.2e19",
      thr2_lo > 19 * log10_hi + log_interval(Fr(12, 10))[1], "threshold >= %.6f" % float(thr2_lo))
# (B6) two-support improvement: 2 sqrt(H/log1201) < 8H/(sqrt3 log1201) <=> H > 3 log1201/16
check("B6  (remark) two-support bound is smaller than (1) whenever H > 3 log1201/16 (< 1.33), i.e. always for e >= 65",
      3 * l1201[1] / 16 < 2 and log_interval(65)[0] > 2)

print("\n== K_S > 0.23 L from one singular axis (THEOREM s5, re-derived) ==")
check("C1  2^6 < 65, so t = log2/L < 1/6 for e >= 65", 2 ** 6 < 65)
phi65 = 4 * Fr(129, 65) * Fr(64, 65) ** 2
check("C2  phi(65) = 4(2-1/65)(1-1/65)^2 = 2113536/274625", phi65 == Fr(2113536, 274625))
check("C3  phi(65)^50 > 2^147  (log S >= (3/2)L + (147/100) log 2)",
      phi65.numerator ** 50 > 2 ** 147 * phi65.denominator ** 50)
check("C4  4 sqrt(2/65) < 3/4  <=>  16*2*16 < 9*65", 16 * 2 * 16 < 9 * 65)
check("C5  log_2(19/4) < 9/4  <=>  19^4 < 2^17", 19 ** 4 < 2 ** 17)
check("C6  9/16 - 147/400 - 1/6 = 17/600", Fr(9, 16) - Fr(147, 400) - Fr(1, 6) == Fr(17, 600))
check("C7  23/200 + 1/8 = 6/25 ; (3/2-46/100)/6 = 13/75 ; (147/100)/6 = 49/200",
      Fr(23, 200) + Fr(1, 8) == Fr(6, 25) and (Fr(3, 2) - Fr(46, 100)) / 6 == Fr(13, 75)
      and Fr(147, 100) / 6 == Fr(49, 200))


def uHb(s):  # s = 6t in [0,1]
    t = Fr(s) / 6
    return Fr(13, 75) + Fr(49, 200) * t, 1 + t / 2, Fr(6, 25) + Fr(17, 600) * t


ok = True
for s in (0, 1):
    u, H, bb = uHb(s)
    ok = ok and (u < 2 - u - H < H)
check("C8  vertex (u, 2-u-H, H): u < 2-u-H < H at s = 0 and s = 1 (affine in s)", ok)

# cubic P(s) = u(2-u-H)H - 2 b^2 (1+b), coefficients by exact interpolation
pts = [Fr(k, 3) for k in range(4)]
vals = []
for s in pts:
    u, H, bb = uHb(s)
    vals.append(u * (2 - u - H) * H - 2 * bb * bb * (1 + bb))
# monomial coefficients via Lagrange / solve Vandermonde exactly
import itertools


def solve(A, y):
    n = len(y)
    M = [row[:] + [y[i]] for i, row in enumerate(A)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                fct = M[r][c] / M[c][c]
                M[r] = [M[r][k] - fct * M[c][k] for k in range(n + 1)]
    return [M[i][n] / M[i][i] for i in range(n)]


mono = solve([[s ** k for k in range(4)] for s in pts], vals)
# Bernstein: P(s) = sum_j beta_j C(3,j) s^j (1-s)^(3-j); beta_j = sum_{k<=j} C(j,k)/C(3,k) a_k
from math import comb
bern = [sum(Fr(comb(j, k), comb(3, k)) * mono[k] for k in range(j + 1)) for j in range(4)]
claimed = [Fr(62, 140625), Fr(130487, 20250000), Fr(10760929, 972000000), Fr(324247609, 23328000000)]
check("C9  Bernstein coefficients of u(2-u-H)H - 2b^2(1+b) on s in [0,1] equal the source's",
      bern == claimed, " ".join(str(x) for x in bern))
check("C10 all four Bernstein coefficients positive (so the cubic is positive on [0,1])",
      all(x > 0 for x in bern))
# independent: direct evaluation at many rational points
ok = all(
    (lambda u, H, bb: u * (2 - u - H) * H - 2 * bb * bb * (1 + bb) > 0)(*uHb(Fr(k, 600)))
    for k in range(601))
check("C11 the cubic is positive at s = k/600, k = 0..600 (exact)", ok)

print("\n== Theorem C (eigenvalue margin on the opposite axis) ==")
check("D1  13/12 cap: (1/2)log2 < L/12 for e >= 65 (2^6 < 65)", 2 ** 6 < 65)
check("D2  13/(60 sqrt3) < 63/500  <=>  6500^2 < 3*3780^2", 6500 ** 2 < 3 * 3780 ** 2)
check("D3  85/576 < 19/125 (input beta(e) < 85/576 for e >= 65)", 85 * 125 < 19 * 576)
check("D4  19/125 + 63/500 = 139/500", Fr(19, 125) + Fr(63, 500) == Fr(139, 500))
bb = Fr(139, 500)
eps = Fr(1, 200)
u, v, w = Fr(23, 100) - eps, Fr(11, 12) - eps, Fr(13, 12) - eps
T_ = 2 + Fr(23, 100) - 3 * eps
check("D5  vertex: T' - u' - H' = 11/12 - 1/200 and u' < v' < w'", T_ - u - w == v and u < v < w)
val = u * v * w - bb * bb * (u + v + w + 2 * bb)
check("D6  u v w - b^2(u+v+w+2b) = 7039161/10^9 > 0", val == Fr(7039161, 10 ** 9) and val > 0, str(val))
psi = bb / (u + bb) + bb / (v + bb) + bb / (w + bb)
check("D7  reciprocal sum at the vertex b*sum 1/(d_i+b) < 1 (same test)", psi < 1, "%.9f" % float(psi))
check("D8  2/(5 sqrt3) * (13/12) / 2 = 13/(60 sqrt3) (K_D/(2L) cap) -- symbolic identity",
      Fr(2, 5) * Fr(13, 12) / 2 == Fr(13, 60))
# (D9) remark: the same certificate holds with the shift 109/10000 and fails at 1094/100000
def cert(eps):
    u, v, w = Fr(23, 100) - eps, Fr(11, 12) - eps, Fr(13, 12) - eps
    return u * v * w - bb * bb * (u + v + w + 2 * bb)


check("D9  (remark) the vertex certificate is positive for the shift 109/10000 and negative for 1094/100000",
      cert(Fr(109, 10000)) > 0 > cert(Fr(1094, 100000)))
print("\nchecks: %d, failures: %d" % (NCHECK, NFAIL))
print("ALL PASS" if NFAIL == 0 else "SOME CHECK FAILED")
sys.exit(1 if NFAIL else 0)
