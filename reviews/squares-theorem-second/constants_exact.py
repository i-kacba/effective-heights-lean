#!/usr/bin/env python3
"""Exact verification of every scalar constant used in PROOF-REWRITTEN.md.

Written from the rewritten proof, not from the repository's scripts.
Only the Python standard library is used.  Every comparison between
logarithms is reduced to a comparison of two positive integers
(a**x < b**y  <=>  x log a < y log b), and every polynomial value is
computed with `fractions.Fraction`.  No floating point decides anything
in the sections marked EXACT.  The section marked NUMERICAL uses
`decimal` with 60 digits and is a test, not a proof.

Run:  python3 constants_exact.py
"""
from fractions import Fraction as Fr
from decimal import Decimal as Dec, getcontext
from math import isqrt, comb
import sys

OK = True


def check(name, cond, detail=""):
    global OK
    print(("PASS  " if cond else "FAIL  ") + name + (("   " + detail) if detail else ""))
    if not cond:
        OK = False


# ---------------------------------------------------------------------------
# EXACT 1.  Step bound  T(e)^2 = 4(2e-1)(e-1)^2 > e^3  for e >= 2.
# Proof in the text: 4(2e-1)(e-1)^2 - e^3 = 7e^3 - 20e^2 + 16e - 4.
# ---------------------------------------------------------------------------
def poly_identity_T():
    for e in range(-50, 51):
        if 4 * (2 * e - 1) * (e - 1) ** 2 - e ** 3 != 7 * e ** 3 - 20 * e ** 2 + 16 * e - 4:
            return False
    return True  # two cubics agreeing at 101 points are identical


check("T(e)^2 - e^3 = 7e^3-20e^2+16e-4 (identity)", poly_identity_T())
check("7e^3-20e^2+16e-4 > 0 at e=2", 7 * 8 - 20 * 4 + 32 - 4 > 0, "value 4")
check("T(e)^2 > e^3 for 2 <= e <= 10^6 (integers)",
      all(4 * (2 * e - 1) * (e - 1) ** 2 > e ** 3 for e in range(2, 10 ** 6 + 1)))

# ---------------------------------------------------------------------------
# EXACT 2.  Caps at e = 24 (they hold for all e >= 24 by monotonicity,
# proved analytically in the text).
#   H(e)    = 1 + log2/(2 log e)
#   beta(e) = ( (1/4) log(6 e^2 / T(e)) - (1/6) log 2 ) / log e ,
#   T(e)    = 2(e-1) sqrt(2e-1).
# ---------------------------------------------------------------------------
H0 = Fr(11091, 10000)
b0 = Fr(19, 125)

# H(24) < H0  <=>  log2/(2 log24) < 1091/10000  <=>  2^5000 < 24^1091
check("H(24) < 11091/10000   [2^5000 < 24^1091]", 2 ** 5000 < 24 ** 1091)
# sharpness side: H(23) > 2221/2000 <=> log2/(2 log 23) > 221/2000 <=> 2^1000 > 23^221
check("H(23) > 2221/2000     [2^1000 > 23^221]", 2 ** 1000 > 23 ** 221)
# is H0 really not valid at 23?  H(23) > H0 <=> 2^5000 > 23^1091
check("H(23) > 11091/10000   [2^5000 > 23^1091]  (so 24 is the first e for H0)", 2 ** 5000 > 23 ** 1091)


def beta_less_than(e, q):
    """Exact test of beta(e) < q for a rational q = a/b > 0.

    beta(e) < a/b
    <=> (1/4)log(6e^2) - (1/4)log(2(e-1)) - (1/8)log(2e-1) - (1/6)log 2 < (a/b) log e
    Multiply by 24b:
    6b log(6e^2) < 6b log(2(e-1)) + 3b log(2e-1) + 4b log 2 + 24a log e .
    """
    a, b = q.numerator, q.denominator
    lhs = (6 * e * e) ** (6 * b)
    rhs = (2 * (e - 1)) ** (6 * b) * (2 * e - 1) ** (3 * b) * 2 ** (4 * b) * e ** (24 * a)
    return lhs < rhs


def beta_greater_than(e, q):
    a, b = q.numerator, q.denominator
    lhs = (6 * e * e) ** (6 * b)
    rhs = (2 * (e - 1)) ** (6 * b) * (2 * e - 1) ** (3 * b) * 2 ** (4 * b) * e ** (24 * a)
    return lhs > rhs


check("beta(24) < 19/125      [integer comparison]", beta_less_than(24, b0))
check("beta(23) > 19/125      (so 24 is the first e for b0)", beta_greater_than(23, b0))
check("beta(23) > 15253/100000 [integer comparison]", beta_greater_than(23, Fr(15253, 100000)))
# what the theorem actually needs is e >= 65:
check("H(65) < 11091/10000   [2^5000 < 65^1091]", 2 ** 5000 < 65 ** 1091)
check("beta(65) < 19/125", beta_less_than(65, b0))
# positivity of the limit of c(e):  (1/4)log6 - (13/24) log 2 > 0 <=> 6^6 > 2^13
check("6^6 > 2^13 (c(infinity) > 0)", 6 ** 6 > 2 ** 13, f"{6**6} > {2**13}")

# ---------------------------------------------------------------------------
# EXACT 3.  The two spectral steps.
# ---------------------------------------------------------------------------
x0 = Fr(9, 50)
x1 = Fr(4269, 10000)

# Step 1: singular D-axis and K_S/L <= x0.
u = (Fr(3, 2) - 2 * x0) / 6
b = b0 + x0 / 2
mid = 2 - u - H0
check("step 1: u = 19/100, b = 121/500", u == Fr(19, 100) and b == Fr(121, 500), f"u={u}, b={b}")
check("step 1: u < 2-u-H0 < H0", u < mid < H0, f"{u} < {mid} < {H0}")
gap1 = u * mid * H0 - 2 * b ** 2 * (1 + b)
check("step 1: u(2-u-H0)H0 - 2b^2(1+b) = 22269801/10^10 > 0", gap1 == Fr(22269801, 10 ** 10) and gap1 > 0,
      f"value {gap1} = {float(gap1):.10f}")
# equivalence of the product form with the reciprocal-sum form at the vertex
recip = b * (1 / (u + b) + 1 / (mid + b) + 1 / (H0 + b))
check("step 1: b*sum 1/(h_i+b) < 1 at the vertex (same statement)", recip < 1, f"value {float(recip):.8f}")
# feasibility conditions used for 'lower the trace to exactly 2'
check("step 1: 3u <= 2 <= 3H0", 3 * u <= 2 <= 3 * H0)


def F(x):
    return x * H0 * (2 - H0) - (b0 + x / 2) ** 2 * (2 + 2 * x + 2 * b0)


check("step 2: F(x0) = 109214991/5000000000 > 0", F(x0) == Fr(109214991, 5000000000) and F(x0) > 0,
      f"{float(F(x0)):.10f}")
check("step 2: F(x1) = 165617313/2000000000000 > 0", F(x1) == Fr(165617313, 2000000000000) and F(x1) > 0,
      f"{float(F(x1)):.3e}")
check("step 2: vertex order  x1 < 2-H0 < H0", x1 < 2 - H0 < H0, f"{x1} < {2-H0} < {H0}")
check("step 2: 3x <= 2+x <= 3H0 on [x0,x1]", 3 * x1 <= 2 + x0 and 2 + x1 <= 3 * H0)
# concavity: F(x) = (linear) - (b0 + x/2)^2 (2 + 2b0 + 2x); the subtracted cubic
# expanded in x has coefficients:
c3 = Fr(1, 4) * 2
c2 = Fr(1, 4) * (2 + 2 * b0) + b0 * 2
c1 = b0 * (2 + 2 * b0) + b0 ** 2 * 2
c0 = b0 ** 2 * (2 + 2 * b0)
check("step 2: subtracted cubic has positive coefficients (so F'' = -(6c3 x + 2c2) < 0 on x >= 0)",
      min(c0, c1, c2, c3) > 0, f"c0..c3 = {c0}, {c1}, {c2}, {c3}")
ok = True
for t in range(-20, 21):
    x = Fr(t, 7)
    if (b0 + x / 2) ** 2 * (2 + 2 * x + 2 * b0) != c0 + c1 * x + c2 * x ** 2 + c3 * x ** 3:
        ok = False
check("step 2: expansion of the subtracted cubic (identity)", ok)
# a dense exact scan of F on [x0, x1] (redundant with concavity; a test)
check("step 2: F > 0 at 10001 equally spaced rational points of [x0,x1]",
      all(F(x0 + (x1 - x0) * Fr(k, 10000)) > 0 for k in range(10001)))
# the final lattice constant
check("4 H0^2 < 27 x1^2   (<=> 2H0/(sqrt3 x1) < 3)", 4 * H0 ** 2 < 27 * x1 ** 2,
      f"{float(4*H0**2):.6f} < {float(27*x1**2):.6f}")
check("H0/x1 < 4          (rank one: n^2 < 4)", H0 / x1 < 4, f"{float(H0/x1):.4f}")
check("H0/x1 < 3 as well  (not needed)", H0 / x1 < 3)

# ---------------------------------------------------------------------------
# EXACT 4.  The sharpness remark of the source (not used by the theorem).
# ---------------------------------------------------------------------------
Hm = Fr(2221, 2000)
Bm = Fr(15253, 100000)
xm = Fr(2137, 5000)
num = xm * Hm * (2 - Hm) - (Bm + xm / 2) ** 2 * (2 + 2 * xm + 2 * Bm)
check("sharpness: numerator at x_- equals -816514098097/5*10^14", num == Fr(-816514098097, 500000000000000),
      f"{num}")
check("sharpness: x_- > 2 B_-", xm > 2 * Bm)
# x_* = 2H(e)/(3 sqrt 3) > x_-  for H(e) > H_-:  (2 H_-)^2 > 27 x_-^2
check("sharpness: (2 H_-)^2 > 27 x_-^2", (2 * Hm) ** 2 > 27 * xm ** 2,
      f"{float((2*Hm)**2):.6f} > {float(27*xm**2):.6f}")

# ---------------------------------------------------------------------------
# EXACT 5.  Section 5 of the source (one singular axis: K_S > 0.23 L).
# ---------------------------------------------------------------------------
# log S >= (3/2)L + (147/100) log 2  from  [4(2-1/65)(1-1/65)^2]^50 > 2^147
val = 4 * Fr(129, 65) * Fr(64, 65) ** 2
check("[4(2-1/65)(1-1/65)^2]^50 > 2^147", val ** 50 > 2 ** 147)
check("(4 sqrt(2/65))^2 = 32/65 < (3/4)^2", Fr(32, 65) < Fr(9, 16))
check("19^4 < 2^17  (log2(19/4) < 9/4)", 19 ** 4 < 2 ** 17, f"{19**4} < {2**17}")
check("2^6 < 65  (t = log2/L < 1/6 for e >= 65)", 2 ** 6 < 65)
check("b-coefficient: (1/4)(9/4) - 147/400 - 1/6 = 17/600", Fr(9, 16) - Fr(147, 400) - Fr(1, 6) == Fr(17, 600))
check("b-constant: 23/200 + 1/2 - 3/8 = 6/25", Fr(23, 200) + Fr(1, 2) - Fr(3, 8) == Fr(6, 25))
check("u: (3/2 - 46/100)/6 = 13/75, (147/100)/6 = 49/200",
      (Fr(3, 2) - Fr(46, 100)) / 6 == Fr(13, 75) and Fr(147, 100) / 6 == Fr(49, 200))


def sec5(t):
    u5 = Fr(13, 75) + Fr(49, 200) * t
    b5 = Fr(6, 25) + Fr(17, 600) * t
    H5 = 1 + t / 2
    return u5, b5, H5


def G5(t):
    u5, b5, H5 = sec5(t)
    return u5 * (2 - u5 - H5) * H5 - 2 * b5 ** 2 * (1 + b5)


for t in (Fr(0), Fr(1, 6)):
    u5, b5, H5 = sec5(t)
    check(f"sec 5: u < 2-u-H < H at t={t}", u5 < 2 - u5 - H5 < H5)
# Bernstein coefficients of the cubic G5(s/6), s in [0,1], computed from its
# power-basis coefficients (obtained by exact interpolation at 4 points).
pts = [Fr(0), Fr(1, 3), Fr(2, 3), Fr(1)]
vals = [G5(s / 6) for s in pts]


def interp_coeffs(xs, ys):
    # Newton interpolation -> power basis, exact
    n = len(xs)
    dd = list(ys)
    for j in range(1, n):
        for i in range(n - 1, j - 1, -1):
            dd[i] = (dd[i] - dd[i - 1]) / (xs[i] - xs[i - j])
    poly = [Fr(0)] * n
    poly[0] = dd[n - 1]
    deg = 0
    for i in range(n - 2, -1, -1):
        # poly = poly*(x - xs[i]) + dd[i]
        new = [Fr(0)] * n
        for k in range(deg + 1):
            new[k + 1] += poly[k]
            new[k] -= xs[i] * poly[k]
        new[0] += dd[i]
        poly = new
        deg += 1
    return poly


a = interp_coeffs(pts, vals)  # G5(s/6) = a0 + a1 s + a2 s^2 + a3 s^3
check("sec 5: interpolation reproduces the cubic at 30 further points",
      all(sum(a[k] * Fr(j, 29) ** k for k in range(4)) == G5(Fr(j, 29) / 6) for j in range(30)))
# power -> Bernstein (degree 3):  beta_j = sum_{k<=j} C(j,k)/C(3,k) a_k
bern = [sum(Fr(comb(j, k), comb(3, k)) * a[k] for k in range(j + 1)) for j in range(4)]
target = [Fr(62, 140625), Fr(130487, 20250000), Fr(10760929, 972000000), Fr(324247609, 23328000000)]
check("sec 5: Bernstein coefficients equal the four published fractions", bern == target, f"{bern}")
check("sec 5: all Bernstein coefficients positive", min(bern) > 0)
check("sec 5: cubic > 0 at 6001 rational points of t in [0,1/6]",
      all(G5(Fr(k, 36000)) > 0 for k in range(6001)))

# ---------------------------------------------------------------------------
# NUMERICAL.  Whole range of e (a test of the monotonicity proved in the text).
# ---------------------------------------------------------------------------
getcontext().prec = 60
LOG2 = Dec(2).ln()
LOG6 = Dec(6).ln()


def Hd(e):
    return 1 + LOG2 / (2 * Dec(e).ln())


def betad(e):
    L = Dec(e).ln()
    logT = Dec(2 * (e - 1)).ln() + Dec(2 * e - 1).ln() / 2
    return ((LOG6 + 2 * L - logT) / 4 - LOG2 / 6) / L


def scan(lo, hi, step=1):
    prevH = prevB = None
    ok_caps = ok_mono = True
    for e in range(lo, hi + 1, step):
        h, bb = Hd(e), betad(e)
        if e >= 24 and not (h < Dec(H0.numerator) / Dec(H0.denominator) and bb < Dec(19) / Dec(125)):
            ok_caps = False
        if prevH is not None and not (h < prevH and bb < prevB):
            ok_mono = False
        prevH, prevB = h, bb
    return ok_caps, ok_mono


caps, mono = scan(2, 200000)
check("numerical: H(e), beta(e) strictly decreasing for 2 <= e <= 2*10^5", mono)
check("numerical: H(e) < H0 and beta(e) < b0 for 24 <= e <= 2*10^5", caps)
caps2, mono2 = True, True
prev = None
for k in range(18, 3000):
    e = 2 ** k + 1
    h, bb = Hd(e), betad(e)
    caps2 &= h < Dec(11091) / Dec(10000) and bb < Dec(19) / Dec(125)
    if prev is not None:
        mono2 &= h < prev[0] and bb < prev[1]
    prev = (h, bb)
check("numerical: same at e = 2^k+1, 18 <= k < 3000", caps2 and mono2)
print("   beta(2^3000) =", f"{betad(2**3000+1):.6f}", "(limit 1/8)")

# direct e-dependent test: with the true H(e), beta(e) the two spectral steps
# and the final constants hold for every e in the range (float test).


def direct(e):
    He, be = float(Hd(e)), float(betad(e))
    x0f, x1f = float(x0), float(x1)
    uu = (1.5 - 2 * x0f) / 6
    bb = be + x0f / 2
    g1 = uu * (2 - uu - He) * He - 2 * bb * bb * (1 + bb)
    worst = min((x * He * (2 - He) - (be + x / 2) ** 2 * (2 + 2 * x + 2 * be))
                for x in [x0f + (x1f - x0f) * k / 200 for k in range(201)])
    return g1 > 0 and worst > 0 and (uu < 2 - uu - He < He) and x1f < 2 - He < He and 2 * He / (3 ** 0.5 * x1f) < 3


check("numerical: both spectral steps and the final constant with the exact H(e), beta(e), 65 <= e <= 20000",
      all(direct(e) for e in range(65, 20001)))
check("numerical: same for 24 <= e <= 64", all(direct(e) for e in range(24, 65)))
print("   first e at which the direct test passes:", next(e for e in range(3, 100) if direct(e)))

print()
print("ALL PASS" if OK else "SOME CHECK FAILED")
sys.exit(0 if OK else 1)
