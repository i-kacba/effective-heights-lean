#!/usr/bin/env python3
"""Exact recomputation of the constants of "The Marked Ranks of Magic Squares of Squares".

Every check is a comparison of integers or of rational numbers (fractions.Fraction).  Logarithms and the
square root of 3 enter only through rational enclosures computed below.  The script needs Python 3 and its
standard library, runs in under a second, and stops with an AssertionError if a value differs from the one
stated in the paper.  It checks the stated values; it does not compare them with the typeset text.

Run:  python3 papers/marked-ranks/constants.py
"""
from fractions import Fraction as Fr
from math import comb, gcd, isqrt

CHECKS = 0


def check(name, condition):
    global CHECKS
    assert condition, name
    CHECKS += 1
    print("ok  ", name)


# ---------------------------------------------------------------------------------------------------------
# Rational enclosures.  For v > 0 and w = (v - 1)/(v + 1):
#   log v = 2 * sum_{j >= 0} w^(2j+1)/(2j+1),   and the tail after N terms is at most
#   2 * |w|^(2N+1) / ((2N+1) * (1 - w^2)).
def log_enclosure(v, terms=40):
    v = Fr(v)
    assert v >= 1
    w = (v - 1) / (v + 1)
    partial = 2 * sum(w ** (2 * j + 1) / (2 * j + 1) for j in range(terms))
    tail = 2 * w ** (2 * terms + 1) / ((2 * terms + 1) * (1 - w * w))
    return partial, partial + tail


LOG2_LO, LOG2_HI = log_enclosure(2)
# log 1201 = 10 log 2 + log(1201/1024)
_lo, _hi = log_enclosure(Fr(1201, 1024))
LOG1201_LO, LOG1201_HI = 10 * LOG2_LO + _lo, 10 * LOG2_HI + _hi
# sqrt 3 between two rationals with 30 decimal digits
_s = isqrt(3 * 10 ** 60)
SQRT3_LO, SQRT3_HI = Fr(_s, 10 ** 30), Fr(_s + 1, 10 ** 30)
assert SQRT3_LO ** 2 < 3 < SQRT3_HI ** 2
assert LOG2_HI - LOG2_LO < Fr(1, 10 ** 30) and LOG1201_HI - LOG1201_LO < Fr(1, 10 ** 28)

# ---------------------------------------------------------------------------------------------------------
print("Section 2: the board")
check("Lemma 2.9: T(e)^2 - e^3 = 7e^3 - 20e^2 + 16e - 4",
      all(4 * (2 * e - 1) * (e - 1) ** 2 - e ** 3 == 7 * e ** 3 - 20 * e ** 2 + 16 * e - 4 for e in range(1, 500)))
check("Lemma 2.9: T(e)^2 > e^3 for 2 <= e < 10000", all(7 * e ** 3 - 20 * e ** 2 + 16 * e - 4 > 0 for e in range(2, 10000)))


def representations(e):
    return [(x, isqrt(e * e - x * x)) for x in range(1, e) if isqrt(e * e - x * x) ** 2 == e * e - x * x
            and x > isqrt(e * e - x * x) > 0]


check("Lemma 2.8: no e < 65 has four representations, and 65 has exactly the four stated ones",
      all(len(representations(e)) < 4 for e in range(1, 65))
      and representations(65) == [(52, 39), (56, 33), (60, 25), (63, 16)])


def phi(e):
    return 4 * (2 - Fr(1, e)) * (1 - Fr(1, e)) ** 2


check("phi(65) = 2113536/274625 > 7, and phi(e) < 8", phi(65) == Fr(2113536, 274625) and phi(65) > 7
      and all(phi(e) < 8 for e in range(2, 5000)))

# ---------------------------------------------------------------------------------------------------------
print("Section 6: the Gram test")
H0, B0, X0, X1 = Fr(11091, 10000), Fr(19, 125), Fr(9, 50), Fr(4269, 10000)
check("Lemma 6.2(1): 65 > 2^6, 13/12 < H0", 65 > 2 ** 6 and Fr(13, 12) < H0)
check("Lemma 6.2(1): 6^6 < 9*7^3*2^4, 9^4 < 2^13, 1/8 + 13/576 = 85/576 < 19/125, 6^6 > 2^13",
      6 ** 6 < 9 * 7 ** 3 * 2 ** 4 and 9 ** 4 < 2 ** 13 and Fr(1, 8) + Fr(13, 576) == Fr(85, 576) < B0
      and 6 ** 6 > 2 ** 13)
u = Fr(1, 6) * (Fr(3, 2) - 2 * X0)
b = B0 + X0 / 2
check("Lemma 6.2(2): u = 19/100, b = 121/500, u < 2-u-H0 < H0", u == Fr(19, 100) and b == Fr(121, 500)
      and u < 2 - u - H0 < H0)
check("Lemma 6.2(2): u(2-u-H0)H0 - 2b^2(1+b) = 22269801/10^10",
      u * (2 - u - H0) * H0 - 2 * b * b * (1 + b) == Fr(22269801, 10 ** 10)
      and u * (2 - u - H0) * H0 == Fr(1476999561, 10 ** 10) and 2 * b * b * (1 + b) == Fr(1454729760, 10 ** 10))


def Pi(x):
    return x * H0 * (2 - H0) - (B0 + x / 2) ** 2 * (2 + 2 * x + 2 * B0)


check("Lemma 6.2(3): Pi(x0) and Pi(x1)", Pi(X0) == Fr(109214991, 5 * 10 ** 9) and Pi(X1) == Fr(165617313, 2 * 10 ** 12))
cubic = (Fr(1, 2), Fr(22, 25), Fr(6194, 15625), Fr(103968, 1953125))
check("Lemma 6.2(3): the subtracted cubic",
      all((B0 + x / 2) ** 2 * (2 + 2 * x + 2 * B0) == sum(c * x ** (3 - k) for k, c in enumerate(cubic))
          for x in (Fr(0), Fr(1), Fr(2), Fr(1, 3), Fr(7, 5))))
check("Lemma 6.2(3): x1 < 2-H0 < H0, H0(2-H0) = 98809719/10^8", X1 < 2 - H0 < H0 and H0 * (2 - H0) == Fr(98809719, 10 ** 8))
check("Lemma 6.2(4): 4*11091^2 = 492041124 < 492057747 = 27*4269^2, 11091 < 4*4269",
      4 * 11091 ** 2 == 492041124 < 492057747 == 27 * 4269 ** 2 and 11091 < 4 * 4269)
check("Remark 6.3: 2^5000 < 24^1091 and 3456^750 < 46^750 * 47^375 * 2^500 * 24^456",
      2 ** 5000 < 24 ** 1091 and 3456 ** 750 < 46 ** 750 * 47 ** 375 * 2 ** 500 * 24 ** 456)
check("Remark 6.3: margins 8.3e-5 and 1.7e-4",
      Fr(82, 10 ** 6) < Pi(X1) < Fr(84, 10 ** 6) and Fr(16, 10 ** 5) < 27 * X1 ** 2 - 4 * H0 ** 2 < Fr(17, 10 ** 5))

# ---------------------------------------------------------------------------------------------------------
print("Section 9: the rank floor")
check("Step 1: 6^3/2^2 = 54 < 65", Fr(6 ** 3, 2 ** 2) == 54 < 65)
check("Steps 2, 3: (1/2)(2/3)(4/3) = 4/9 and 4/9 - 49/144 = 5/48",
      Fr(1, 2) * Fr(2, 3) * Fr(4, 3) == Fr(4, 9) and Fr(4, 9) - Fr(49, 144) == Fr(5, 48))
# Remark 9.2(iii): value at e = 65 between 0.1084 and 0.1085, using enclosures of log 54 and log 65
log54_lo, log54_hi = (LOG2_LO + 3 * log_enclosure(Fr(3, 2))[0] + 3 * LOG2_LO, LOG2_HI + 3 * log_enclosure(Fr(3, 2))[1] + 3 * LOG2_HI)
log65_lo, log65_hi = (6 * LOG2_LO + log_enclosure(Fr(65, 64))[0], 6 * LOG2_HI + log_enclosure(Fr(65, 64))[1])
lo = Fr(4, 9) - (Fr(1, 2) + log54_hi / (12 * log65_lo)) ** 2
hi = Fr(4, 9) - (Fr(1, 2) + log54_lo / (12 * log65_hi)) ** 2
check("Remark 9.2(iii): the value at e = 65 is 0.1084...", Fr(1084, 10000) < lo and hi < Fr(1085, 10000))

# ---------------------------------------------------------------------------------------------------------
print("Section 10: one axis of rank two")
check("Lemma 10.1(2): b_n >= 24 with equality only for n = 6, and 25^2 + 24^2 = 1201",
      all(4 * n * (6 // gcd(6, n)) ** 2 > 24 or n == 6 for n in range(1, 20000)) and 4 * 6 == 24
      and 25 ** 2 + 24 ** 2 == 1201)
check("Theorem C(i): 0.652*sqrt(3)*log 1201 > 8 and 0.226*sqrt(3)*log 1201 > 4 log 2",
      Fr(652, 1000) * SQRT3_LO * LOG1201_LO > 8 and Fr(226, 1000) * SQRT3_LO * LOG1201_LO > 4 * LOG2_HI)
check("Theorem C(i): 8/(sqrt3 log 1201) = 0.65136..., 4 log 2/(sqrt3 log 1201) = 0.22574...",
      Fr(65136, 10 ** 5) < 8 / (SQRT3_HI * LOG1201_HI) and 8 / (SQRT3_LO * LOG1201_LO) < Fr(65137, 10 ** 5)
      and Fr(22574, 10 ** 5) < 4 * LOG2_LO / (SQRT3_HI * LOG1201_HI)
      and 4 * LOG2_HI / (SQRT3_LO * LOG1201_LO) < Fr(22575, 10 ** 5))
check("Lemma 10.7: phi(65)^50 > 2^147, 16*2*16 < 9*65, 19^4 < 2^17", phi(65) ** 50 > 2 ** 147 and 16 * 2 * 16 < 9 * 65
      and 19 ** 4 < 2 ** 17)
check("Lemma 10.7: 9/16 - 147/400 - 1/6 = 17/600, 23/200 + 1/8 = 6/25, diagonal bound",
      Fr(9, 16) - Fr(147, 400) - Fr(1, 6) == Fr(17, 600) and Fr(23, 200) + Fr(1, 8) == Fr(6, 25)
      and Fr(1, 6) * (Fr(3, 2) - Fr(46, 100)) == Fr(13, 75) and Fr(1, 6) * Fr(147, 100) == Fr(49, 200))


def vertex(theta):
    return Fr(13, 75) + Fr(49, 200) * theta, 1 + theta / 2, Fr(6, 25) + Fr(17, 600) * theta


def Xi(theta):
    uu, ww, bb = vertex(theta)
    return uu * (2 - uu - ww) * ww - 2 * bb * bb * (1 + bb)


check("Lemma 10.7: u < 2-u-w < w at theta = 0 and at theta = 1/6",
      all(vertex(th)[0] < 2 - vertex(th)[0] - vertex(th)[1] < vertex(th)[1] for th in (Fr(0), Fr(1, 6))))
# Bernstein coefficients of Xi in sigma = 6 theta, by exact interpolation at sigma = 0, 1/3, 2/3, 1
points = [Fr(0), Fr(1, 3), Fr(2, 3), Fr(1)]
rows = [[Fr(comb(3, k)) * s ** k * (1 - s) ** (3 - k) for k in range(4)] + [Xi(s / 6)] for s in points]
for i in range(4):
    pivot = next(r for r in range(i, 4) if rows[r][i] != 0)
    rows[i], rows[pivot] = rows[pivot], rows[i]
    rows[i] = [x / rows[i][i] for x in rows[i]]
    for r in range(4):
        if r != i:
            rows[r] = [x - rows[r][i] * y for x, y in zip(rows[r], rows[i])]
bernstein = [rows[i][4] for i in range(4)]
check("Lemma 10.7: the four Bernstein coefficients",
      bernstein == [Fr(62, 140625), Fr(130487, 20250000), Fr(10760929, 972000000), Fr(324247609, 23328000000)]
      and all(c > 0 for c in bernstein))
check("Lemma 10.7: the Bernstein form represents Xi (checked at 13 further points)",
      all(Xi(Fr(k, 72)) == sum(bernstein[j] * comb(3, j) * Fr(k, 12) ** j * (1 - Fr(k, 12)) ** (3 - j) for j in range(4))
          for k in range(13)))
check("Theorem C, Step 3: 6500^2 < 3*3780^2, 19/125 + 63/500 = 139/500", 6500 ** 2 < 3 * 3780 ** 2
      and B0 + Fr(63, 500) == Fr(139, 500))
bb = Fr(139, 500)
for shift, expected in ((Fr(1, 200), Fr(7039161, 10 ** 9)), (Fr(109, 10000), None)):
    u1, w1, t1 = Fr(23, 100) - shift, Fr(13, 12) - shift, Fr(223, 100) - 3 * shift
    v1 = t1 - u1 - w1
    value = u1 * v1 * w1 - bb * bb * (u1 + v1 + w1 + 2 * bb)
    check("Theorem C, Step 3: vertex test with shift %s" % shift,
          v1 == Fr(11, 12) - shift and u1 < v1 < w1 and value > 0 and (expected is None or value == expected))
# Remark 10.8(ii): e >= 1525, and e > 1.2e19 for a relation with a zero entry.
# L > (5 sqrt3/8) log 1201 - (1/2) log 2 = 7.3295...;  e >= 1525 means log 1524 < this bound < log 1525.
bound_lo = 5 * SQRT3_LO / 8 * LOG1201_LO - LOG2_HI / 2
bound_hi = 5 * SQRT3_HI / 8 * LOG1201_HI - LOG2_LO / 2
log1524_hi = 10 * LOG2_HI + log_enclosure(Fr(1524, 1024))[1]
log1525_lo = 10 * LOG2_LO + log_enclosure(Fr(1525, 1024))[0]
check("Remark 10.8(ii): 7.3295 < bound < 7.3296 and log 1524 < bound < log 1525",
      Fr(73295, 10 ** 4) < bound_lo and bound_hi < Fr(73296, 10 ** 4) and log1524_hi < bound_lo and bound_hi < log1525_lo)
bound2_lo = Fr(25, 4) * LOG1201_LO - LOG2_HI / 2
log_12e18_hi = 63 * LOG2_HI + log_enclosure(Fr(12 * 10 ** 18, 2 ** 63))[1]
check("Remark 10.8(ii): (25/4) log 1201 - (1/2) log 2 = 43.97... > log(1.2e19)",
      Fr(4397, 100) < bound2_lo < Fr(4398, 100) and log_12e18_hi < bound2_lo)
# the exact cutoff e0 = 1201^(25/4)/sqrt(2) satisfies 4*e0^4 = 1201^25
check("Remark 10.8(ii): 1201^(25/4)/sqrt(2) = 1.249190861...e19",
      4 * (1249190861 * 10 ** 10) ** 4 < 1201 ** 25 < 4 * (1249190862 * 10 ** 10) ** 4)

print("all %d checks passed" % CHECKS)
