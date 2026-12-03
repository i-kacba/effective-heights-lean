#!/usr/bin/env python3
"""Independent recomputation of every scalar claim of squares/THEOREM.md.

Written from the text of the theorem, not from squares/effective/theorem_constants.py.
No floating point enters any verdict line marked EXACT: logarithm comparisons are turned
into comparisons of integer powers, polynomial values are Fractions.  Floating point is
used only in the lines marked FLOAT (grids, illustration).

Run:  python3 constants_check.py
"""
from fractions import Fraction as Q
from math import gcd, isqrt, log, sqrt
import random

OK = True


def check(label, cond, extra=""):
    global OK
    OK = OK and bool(cond)
    print(("PASS " if cond else "FAIL ") + label + (("  " + str(extra)) if extra != "" else ""))


# ----------------------------------------------------------------------------------------
# A. Centre floor: representations e^2 = X^2 + Y^2, X > Y > 0.
# ----------------------------------------------------------------------------------------
def reps(e):
    out = []
    Y = 1
    while 2 * Y * Y < e * e:
        X2 = e * e - Y * Y
        X = isqrt(X2)
        if X * X == X2 and X > Y:
            out.append((X, Y))
        Y += 1
    return out


def formula(e):
    prod, n, p = 1, e, 2
    while p * p <= n:
        if n % p == 0:
            v = 0
            while n % p == 0:
                n //= p
                v += 1
            if p % 4 == 1:
                prod *= 2 * v + 1
        p += 1
    if n > 1 and n % 4 == 1:
        prod *= 3
    return (prod - 1) // 2


LIM = 3000
bad = [e for e in range(1, LIM + 1) if len(reps(e)) != formula(e)]
check("A1 EXACT count of X>Y>0 with X^2+Y^2=e^2 equals (prod(2v_p+1)-1)/2 for e<=%d" % LIM, not bad, bad[:5])
first4 = min(e for e in range(1, LIM + 1) if len(reps(e)) >= 4)
check("A2 EXACT least e with at least four representations is 65", first4 == 65, first4)
r65 = reps(65)
check("A3 EXACT e=65 has exactly four representations", len(r65) == 4, r65)
off65 = sorted(2 * X * Y for X, Y in r65)
print("     offsets at e=65:", off65)


def boards_at(e):
    """All (D,S), D>S>0, with D,S,D+S,D-S offsets at centre e, the nine cells distinct."""
    offs = set(2 * X * Y for X, Y in reps(e))
    out = []
    for D in offs:
        for S in offs:
            if S < D and D != 2 * S and (D + S) in offs and (D - S) in offs and D + S < e * e:
                out.append((D, S))
    return out


check("A4 EXACT no step pair at e=65 (floor is necessary, not sufficient)", boards_at(65) == [])
# direct brute force, independent of the Gaussian count: nine distinct squares m+iS+jD
def brute(e):
    m = e * e
    sq = set(k * k for k in range(1, 2 * e))
    offs = sorted(g for g in range(1, m) if (m - g) in sq and (m + g) in sq)
    return [(D, S) for D in offs for S in offs
            if S < D and D != 2 * S and D + S < m and (m - D - S) in sq and (m + D + S) in sq
            and (m - D + S) in sq and (m + D - S) in sq]


bb = [e for e in range(1, 400) if brute(e)]
check("A5 EXACT direct search: no magic square of nine distinct squares with centre root < 400", bb == [], bb[:3])
bb2 = [e for e in range(1, 400) if (brute(e) != []) != (boards_at(e) != [])]
check("A6 EXACT the two enumerators agree for e<400", bb2 == [])
few = [e for e in range(1, 400) if len(set(g for g in range(1, e * e) if isqrt(e*e-g)**2 == e*e-g and isqrt(e*e+g)**2 == e*e+g)) != len(reps(e))]
check("A7 EXACT number of positive offsets equals number of representations (each offset from one pair), e<400", few == [], few[:3])

# ----------------------------------------------------------------------------------------
# B. Step bound T(e) = 2(e-1)sqrt(2e-1) >= e^{3/2}; attained?
# ----------------------------------------------------------------------------------------
check("B1 EXACT 4(2e-1)(e-1)^2 > e^3 for 2<=e<=10^5",
      all(4 * (2 * e - 1) * (e - 1) ** 2 > e ** 3 for e in range(2, 100001)))
viol = [(e, X, Y) for e in range(2, 1500) for (X, Y) in reps(e) if (2 * X * Y) ** 2 < 4 * (2 * e - 1) * (e - 1) ** 2]
check("B2 EXACT every offset 2XY has (2XY)^2 >= 4(2e-1)(e-1)^2, e<1500", viol == [], viol[:3])

# ----------------------------------------------------------------------------------------
# C. The caps at e = 24 and e = 23, by integer power comparison.
#    H(e)    = 1 + log2 / (2 log e)
#    beta(e) = 1/2 + ( log6/4 - 5 log2/12 - log(e-1)/4 - log(2e-1)/8 ) / log e
# ----------------------------------------------------------------------------------------
def H_less(e, c):          # H(e) < c   <=>  log 2 < 2(c-1) log e
    c = Q(c) - 1
    return 2 ** c.denominator < e ** (2 * c.numerator)


def beta_cmp(e, c):
    """sign of beta(e) - c, exactly.  beta-c = [ 6 log6 - 10 log2 - 6 log(e-1) - 3 log(2e-1)
    + 24(1/2 - c) log e ] / (24 log e)."""
    k = (Q(1, 2) - Q(c)) * 24
    N = k.denominator
    a = k.numerator            # may be negative
    # N*(6 log 6 - 10 log 2 - 6 log(e-1) - 3 log(2e-1)) + a log e   compared with 0
    lhs = 6 ** (6 * N)
    rhs = 2 ** (10 * N) * (e - 1) ** (6 * N) * (2 * e - 1) ** (3 * N)
    if a >= 0:
        lhs *= e ** a
    else:
        rhs *= e ** (-a)
    return (lhs > rhs) - (lhs < rhs)


Hc, Bc = Q(11091, 10000), Q(19, 125)
check("C1 EXACT H(24) < 11091/10000", H_less(24, Hc))
check("C2 EXACT beta(24) < 19/125", beta_cmp(24, Bc) < 0)
Hm, Bm, xm = Q(2221, 2000), Q(15253, 100000), Q(2137, 5000)
check("C3 EXACT H(23) > 2221/2000", (not H_less(23, Hm)) and 2 ** 2000 != 23 ** 442)
check("C4 EXACT beta(23) > 15253/100000", beta_cmp(23, Bm) > 0)


def Hf(e):
    return 1 + log(2) / (2 * log(e))


def bf(e):
    T = 2 * (e - 1) * sqrt(2 * e - 1)
    return (0.25 * log(6 * e * e / T) - log(2) / 6) / log(e)


print("     FLOAT H(24)=%.9f beta(24)=%.9f H(23)=%.9f beta(23)=%.9f" % (Hf(24), bf(24), Hf(23), bf(23)))
# monotonicity of the two caps: exact statement proved in the text; here a float scan and
# the exact sign condition 6^6 > 2^13 used for the limit of c(e).
check("C5 EXACT 6^6 > 2^13", 6 ** 6 > 2 ** 13)
mono = all(Hf(e + 1) < Hf(e) and bf(e + 1) < bf(e) for e in range(2, 200000))
check("C6 FLOAT H(e), beta(e) strictly decreasing for 2<=e<200000", mono)
check("C7 EXACT beta(e) < 19/125 and H(e) < 11091/10000 for every 24<=e<=3000 (direct, not by monotonicity)",
      all(beta_cmp(e, Bc) < 0 and H_less(e, Hc) for e in range(24, 3001)))

# ----------------------------------------------------------------------------------------
# D. The two rational tests of section 1(a).
# ----------------------------------------------------------------------------------------
H, B = Hc, Bc
x0, x1 = Q(9, 50), Q(4269, 10000)
u = (Q(3, 2) - 2 * x0) / 6
b = B + x0 / 2
start = u * H * (2 - u - H) - 2 * b * b * (1 + b)
check("D1 EXACT vertex order u < 2-u-H < H at K_S/L <= 9/50", u < 2 - u - H < H, (u, 2 - u - H, H))
check("D2 EXACT start value equals 22269801/10^10 and is positive", start == Q(22269801, 10 ** 10) and start > 0, start)


def F(x, H=H, B=B):
    return x * H * (2 - H) - (B + x / 2) ** 2 * (2 + 2 * x + 2 * B)


check("D3 EXACT F(9/50) = 109214991/5000000000 > 0", F(x0) == Q(109214991, 5000000000) and F(x0) > 0, F(x0))
check("D4 EXACT F(4269/10000) = 165617313/2000000000000 > 0", F(x1) == Q(165617313, 2000000000000) and F(x1) > 0, F(x1))
check("D5 EXACT vertex order x < 2-H < H on [x0,x1]", x1 < 2 - H < H)
check("D6 EXACT 4H^2 < 27 x1^2 (coefficient bound 2H/(sqrt3 x1) < 3)", 4 * H * H < 27 * x1 * x1, float(2 * H / x1) / sqrt(3))
check("D7 EXACT rank-one bound H/x1 < 4", H / x1 < 4, float(H / x1))
# concavity: F'' = -( 6*(x/2)*... ) ; expand the subtracted cubic exactly
# (B + x/2)^2 (2+2B+2x) = c0 + c1 x + c2 x^2 + c3 x^3 with all ci >= 0
c0 = B * B * (2 + 2 * B)
c1 = B * (2 + 2 * B) + 2 * B * B
c2 = Q(1, 4) * (2 + 2 * B) + 2 * B
c3 = Q(1, 2)
ok = all(F(Q(k, 97)) == Q(k, 97) * H * (2 - H) - (c0 + c1 * Q(k, 97) + c2 * Q(k, 97) ** 2 + c3 * Q(k, 97) ** 3) for k in range(0, 60))
check("D8 EXACT subtracted cubic has nonnegative coefficients (so F is concave on x>=0)", ok and min(c0, c1, c2, c3) >= 0, (c0, c1, c2, c3))
grid = min(F(x0 + (x1 - x0) * Q(k, 5000)) for k in range(5001))
check("D9 EXACT F > 0 on a 5001-point grid of [x0,x1] (redundant with concavity)", grid > 0, float(grid))
# does the first test really cover all of K_S/L <= x0, and the second all x in (x0,x1]?  yes by
# monotonicity in the depth; check monotonicity of the first test in K_S/L exactly on a grid.
def startval(x):
    u_ = (Q(3, 2) - 2 * x) / 6
    b_ = B + x / 2
    return u_ * H * (2 - u_ - H) - 2 * b_ * b_ * (1 + b_), (u_ < 2 - u_ - H < H)


vals = [startval(x0 * Q(k, 400)) for k in range(401)]
check("D10 EXACT first test positive and vertex valid for every K_S/L in a grid of [0,9/50]",
      all(v > 0 and o for v, o in vals), float(min(v for v, _ in vals)))

# ----------------------------------------------------------------------------------------
# E. The Gram criterion and the vertex rule, by brute force (FLOAT, random).
# ----------------------------------------------------------------------------------------
random.seed(20261203)


def mineig3(G):
    # smallest eigenvalue of a symmetric 3x3 matrix by the trigonometric formula
    from math import acos, cos, pi
    a, b_, c = G[0][0], G[1][1], G[2][2]
    d, e_, f = G[0][1], G[0][2], G[1][2]
    q = (a + b_ + c) / 3
    p2 = (a - q) ** 2 + (b_ - q) ** 2 + (c - q) ** 2 + 2 * (d * d + e_ * e_ + f * f)
    p = sqrt(p2 / 6)
    if p < 1e-14:
        return q
    Bm_ = [[(G[i][j] - (q if i == j else 0)) / p for j in range(3)] for i in range(3)]
    det = (Bm_[0][0] * (Bm_[1][1] * Bm_[2][2] - Bm_[1][2] * Bm_[2][1])
           - Bm_[0][1] * (Bm_[1][0] * Bm_[2][2] - Bm_[1][2] * Bm_[2][0])
           + Bm_[0][2] * (Bm_[1][0] * Bm_[2][1] - Bm_[1][1] * Bm_[2][0]))
    r = max(-1.0, min(1.0, det / 2))
    phi = acos(r) / 3
    return q + 2 * p * cos(phi + 2 * pi / 3)


worst = 1e9
for _ in range(200000):
    h = [random.uniform(0.05, 2) for _ in range(3)]
    bb_ = random.uniform(0, 1.5)
    if bb_ * sum(1 / (x + bb_) for x in h) < 1:
        G = [[h[0], random.uniform(-bb_, bb_), random.uniform(-bb_, bb_)], [0, h[1], random.uniform(-bb_, bb_)], [0, 0, h[2]]]
        if random.random() < 0.3:      # extremal sign patterns
            G[0][1], G[0][2], G[1][2] = random.choice([(-bb_, -bb_, -bb_), (bb_, bb_, -bb_), (bb_, -bb_, bb_), (-bb_, bb_, bb_)])
        G[1][0], G[2][0], G[2][1] = G[0][1], G[0][2], G[1][2]
        worst = min(worst, mineig3(G))
check("E1 FLOAT criterion b*sum 1/(h_i+b) < 1 implies positive definite (200000 random Grams)", worst > 0, "min eigenvalue %.3e" % worst)
bad = 0
for _ in range(100000):
    u_ = random.uniform(0.01, 0.6)
    H_ = random.uniform(0.9, 1.5)
    T_ = random.uniform(2 * u_ + H_, u_ + 2 * H_)
    bb_ = random.uniform(0.01, 0.6)
    if not (u_ < T_ - u_ - H_ < H_):
        continue
    vert = sum(bb_ / (x + bb_) for x in (u_, T_ - u_ - H_, H_))
    for _ in range(20):
        h = [random.uniform(u_, H_) for _ in range(3)]
        if sum(h) >= T_ and sum(bb_ / (x + bb_) for x in h) > vert + 1e-12:
            bad += 1
check("E2 FLOAT vertex rule: reciprocal sum on the box {u<=h<=H, sum>=T} is maximal at (u,T-u-H,H)", bad == 0, bad)
# equivalence xyz > b^2(x+y+z) + 2b^3  <=>  b*sum 1/(x_i+b) < 1 (exact, random rationals)
eqv = True
for _ in range(20000):
    x, y, z, bb_ = (Q(random.randint(1, 400), random.randint(1, 400)) for _ in range(4))
    eqv &= ((x * y * z > bb_ ** 2 * (x + y + z) + 2 * bb_ ** 3) == (bb_ * (1 / (x + bb_) + 1 / (y + bb_) + 1 / (z + bb_)) < 1))
check("E3 EXACT equivalence of the product form and the reciprocal-sum form (20000 random rationals)", eqv)

# ----------------------------------------------------------------------------------------
# F. Whole range e >= 65 with the exact caps (FLOAT), and the smallest e at which the test closes.
# ----------------------------------------------------------------------------------------
def closes(e, verbose=False):
    """Run the two-step scalar argument with the exact caps H(e), beta(e) (floats) and the
    target depth 2H/(3 sqrt 3).  Returns the minimum of the test function on a fine grid."""
    He, be = Hf(e), bf(e)
    target = 2 * He / (3 * sqrt(3))
    # step 1: largest x0 for which the one-axis test holds on [0,x0]
    lo = 0.0
    best = None
    for k in range(0, 4001):
        x = target * k / 4000
        u_ = (1.5 - 2 * x) / 6
        b_ = be + x / 2
        t1 = None
        if u_ > 0 and u_ < 2 - u_ - He < He:
            t1 = u_ * He * (2 - u_ - He) - 2 * b_ * b_ * (1 + b_)
        t2 = None
        if x < 2 - He < He:
            t2 = x * He * (2 - He) - (be + x / 2) ** 2 * (2 + 2 * x + 2 * be)
        # a depth x is excluded if either test is positive there
        m_ = max(v for v in (t1, t2, -1e9) if v is not None)
        best = m_ if best is None else min(best, m_)
    return best


firstclose = min(e for e in range(3, 200) if closes(e) > 0)
check("F1 FLOAT with exact caps the two tests exclude every depth in [0, 2H/(3 sqrt3)] first at e=24",
      firstclose == 24, firstclose)
check("F2 FLOAT same at every 24<=e<=4000 and at 10^4..10^12",
      all(closes(e) > 0 for e in list(range(24, 4001)) + [10 ** k for k in range(4, 13)]))
print("     FLOAT min margin at e=24: %.3e ; e=65: %.3e ; e=10^6: %.3e" % (closes(24), closes(65), closes(10 ** 6)))
# sharpness sentence for 3<=e<=23: with the vertex (x*, 2-H, H) the test function is negative at x*
neg = []
for e in range(3, 24):
    He, be = Hf(e), bf(e)
    xs = 2 * He / (3 * sqrt(3))
    neg.append(xs * He * (2 - He) - (be + xs / 2) ** 2 * (2 + 2 * xs + 2 * be))
check("F3 FLOAT second test negative at the target depth for every 3<=e<=23", max(neg) < 0, "max %.3e" % max(neg))
margin = F(xm, Hm, Bm)
check("F4 EXACT value at x_- with H_-,B_- equals -816514098097/5e14", margin == Q(-816514098097, 500000000000000), margin)
check("F5 EXACT 4H_-^2 > 27 x_-^2 and x_- > 2B_-", 4 * Hm * Hm > 27 * xm * xm and xm > 2 * Bm)
check("F6 FLOAT H(3) < 4/3 (vertex applies for 3<=e<=23)", Hf(3) < 4 / 3, Hf(3))

# ----------------------------------------------------------------------------------------
# G. Section 5: K_S > 0.23 L from one singular axis at e >= 65.
# ----------------------------------------------------------------------------------------
check("G1 EXACT 65 > 2^6, so t = log2/L < 1/6 for e>=65", 65 > 2 ** 6)
check("G2 EXACT [4(2-1/65)(1-1/65)^2]^50 > 2^147", (4 * (2 - Q(1, 65)) * (1 - Q(1, 65)) ** 2) ** 50 > 2 ** 147)
check("G3 EXACT 4 sqrt(2/65) < 3/4, i.e. 32/65 < 9/16", Q(32, 65) < Q(9, 16))
check("G4 EXACT 2T(e)/m = 4(e-1)sqrt(2e-1)/e^2 < 4 sqrt(2/e): (e-1)^2(2e-1) < 2e^3 for e<=10^5",
      all((e - 1) ** 2 * (2 * e - 1) < 2 * e ** 3 for e in range(2, 100001)))
check("G5 EXACT 19^4 < 2^17", 19 ** 4 < 2 ** 17)
check("G6 EXACT (9/4 - 147/100)/4 - 1/6 = 17/600", (Q(9, 4) - Q(147, 100)) / 4 - Q(1, 6) == Q(17, 600))
check("G7 EXACT u = (3/2 + (147/100)t - 46/100)/6 = 13/75 + (49/200)t",
      (Q(3, 2) - Q(46, 100)) / 6 == Q(13, 75) and Q(147, 100) / 6 == Q(49, 200))


def cubic(t):
    u_ = Q(13, 75) + Q(49, 200) * t
    H_ = 1 + t / 2
    b_ = Q(6, 25) + Q(17, 600) * t
    return u_ * (2 - u_ - H_) * H_ - 2 * b_ * b_ * (1 + b_), (0 < u_ < 2 - u_ - H_ < H_)


# Bernstein coefficients in s = 6t on [0,1], degree 3, from four exact values (interpolation)
vals = [cubic(Q(k, 3) / 6)[0] for k in range(4)]            # s = 0, 1/3, 2/3, 1
# solve for power-basis coefficients a0..a3 of p(s), then convert
import itertools
def solve4(pts, ys):
    # Lagrange -> power basis
    coeffs = [Q(0)] * 4
    for i, (xi, yi) in enumerate(zip(pts, ys)):
        poly = [Q(1)]
        den = Q(1)
        for j, xj in enumerate(pts):
            if j != i:
                poly = [Q(0)] + poly
                for k in range(len(poly) - 1):
                    poly[k] -= xj * poly[k + 1]
                den *= (xi - xj)
        for k in range(4):
            coeffs[k] += yi * poly[k] / den
    return coeffs


from math import comb
a = solve4([Q(0), Q(1, 3), Q(2, 3), Q(1)], vals)
bern = [sum(a[j] * Q(comb(i, j), comb(3, j)) for j in range(i + 1)) for i in range(4)]
claimed = [Q(62, 140625), Q(130487, 20250000), Q(10760929, 972000000), Q(324247609, 23328000000)]
check("G8 EXACT Bernstein coefficients equal the four printed fractions and are positive", bern == claimed and min(bern) > 0, bern)
check("G9 EXACT vertex order holds at t=0 and t=1/6 (affine in t)", cubic(Q(0))[1] and cubic(Q(1, 6))[1])
check("G10 EXACT cubic positive on a 2001-point grid of [0,1/6]", all(cubic(Q(k, 12000))[0] > 0 for k in range(2001)))

print()
print("ALL PASS" if OK else "SOME CHECK FAILED")
