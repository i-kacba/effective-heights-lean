#!/usr/bin/env python3
"""Finite checks behind sections 2 and 3 of squares/THEOREM.md, written from the text.

R1  rows of norm <= 2: parity and primitivity leave exactly (0,1,1) and (1,1,2)   [used by the theorem]
R2  rows of norm <= 4: the three local conditions of the text leave nothing        [one-axis extra]
R3  chi_12 of the root product of a primitive progression of three squares is +1
R4  a point of order three on Y^2 = X^3 - U^2 X over F_p forces (3/p) = 1
R5  identities used for the shared-prime estimate (7)

Each enumeration is done twice: once by brute force over everything (no symmetry, no screen),
once following the case analysis of the text.  The two must agree.

Run:  python3 rows_check.py
"""
from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt, sqrt

OK = True


def check(label, cond, extra=""):
    global OK
    OK = OK and bool(cond)
    print(("PASS " if cond else "FAIL ") + label + (("  " + str(extra)) if extra != "" else ""))


def primitive(c):
    return gcd(gcd(abs(c[0]), abs(c[1])), abs(c[2])) == 1


def shape(c):
    return tuple(sorted(abs(x) for x in c))


# ---------------------------------------------------------------------------------------------
# R1
# ---------------------------------------------------------------------------------------------
rows2 = [c for c in product(range(-2, 3), repeat=3) if primitive(c) and sum(c) % 2 == 0]
shapes2 = sorted(set(shape(c) for c in rows2))
check("R1 primitive rows of norm <= 2 with even sum have shape (0,1,1) or (1,1,2)", shapes2 == [(0, 1, 1), (1, 1, 2)], (len(rows2), shapes2))
# text's route: exactly two odd entries
check("R1' every such row has exactly two odd entries", all(sum(x % 2 for x in c) == 2 for c in rows2))
# every placement and sign of (1,1,2) occurs in the list (so the exclusion must cover all placements)
plac = sorted(set(tuple(abs(x) for x in c) for c in rows2 if shape(c) == (1, 1, 2)))
check("R1'' all three placements of the entry 2 occur", plac == [(1, 1, 2), (1, 2, 1), (2, 1, 1)], plac)

# ---------------------------------------------------------------------------------------------
# R2.  Conditions of the text for a primitive relation c = (c_-, c_0, c_+) on one axis:
#   (P)  c_- + c_0 + c_+ even                                        (parity, any signs)
#   (S)  shape not (0,1,1), not (1,1,2)                              (section 2)
#   (X)  |c_i| in {1,3}  =>  chi_12(y_i) = +1                         (singular-mark argument)
#   (3)  with the 3-adic alignment e_i = chi_3(y_i y_0):  C3 = e_- c_- + c_0 + e_+ c_+ ;
#        C3 != 0 => 3 | C3 ;  C3 = 0 => 3 | (e_+ c_+ - e_- c_-)
#   (2)  with the dyadic alignment f_i = chi_4(y_i y_0) = e_i chi_12(y_i) chi_12(y_0):
#        C2 != 0 => 4 | C2 ;  C2 = 0 => 2 | (f_+ c_+ - f_- c_-)        (s = v_2(S) >= 3)
# A row survives if some choice of the unknown characters satisfies everything.
# ---------------------------------------------------------------------------------------------
def survives(c):
    cm, c0, cp = c
    if sum(c) % 2:
        return False
    if shape(c) in ((0, 1, 1), (1, 1, 2)):
        return False
    for xm, x0, xp in product((1, -1), repeat=3):          # chi_12(y_-), chi_12(y_0), chi_12(y_+)
        if (abs(cm) in (1, 3) and xm != 1) or (abs(c0) in (1, 3) and x0 != 1) or (abs(cp) in (1, 3) and xp != 1):
            continue
        for em, ep in product((1, -1), repeat=2):          # 3-adic alignment of the endpoints
            C3 = em * cm + c0 + ep * cp
            if C3 != 0 and C3 % 3:
                continue
            if C3 == 0 and (ep * cp - em * cm) % 3:
                continue
            fm, fp = em * xm * x0, ep * xp * x0
            C2 = fm * cm + c0 + fp * cp
            if C2 != 0 and C2 % 4:
                continue
            if C2 == 0 and (fp * cp - fm * cm) % 2:
                continue
            return True
    return False


def brute(B):
    return sorted(set(shape(c) for c in product(range(-B, B + 1), repeat=3) if primitive(c) and survives(c)))


check("R2 brute force: no primitive row of norm <= 4 survives the conditions of the text", brute(4) == [], brute(4))
print("     for information, surviving shapes at norm 5:", brute(5))
print("     for information, surviving shapes at norm 6:", [s for s in brute(6) if max(s) == 6])

# the text's case analysis: after parity the two odd magnitudes are (1,1),(1,3),(3,3), even entry 0,2,4
shapes4 = sorted(set(shape(c) for c in product(range(-4, 5), repeat=3) if primitive(c) and sum(c) % 2 == 0))
listed = sorted([(0, 1, 1), (1, 1, 2), (1, 1, 4), (0, 1, 3), (1, 2, 3), (1, 3, 4), (2, 3, 3), (3, 3, 4)])
check("R2' primitive even-sum shapes of norm <= 4 are the eight of the text ((3,3,0) is not primitive)", shapes4 == listed, shapes4)


def text_excludes(sh):
    """Follow the sentences of the text for each shape; return the reason, or None."""
    if sh in ((0, 1, 1), (1, 1, 2)):
        return "section 2"
    signs = [c for c in product(range(-4, 5), repeat=3) if tuple(abs(x) for x in c) in set(permutations_of(sh))]
    # (3,3,2), (3,3,4), (1,3,0): no signed sum is a nonzero multiple of 3 and no zero sum
    sums = set(sum(c) for c in signs)
    if all(s % 3 for s in sums):
        return "divisibility by three"
    return "sign argument"


def permutations_of(sh):
    from itertools import permutations
    return set(permutations(sh))


reasons = {sh: text_excludes(sh) for sh in listed}
check("R2'' the shapes excluded by divisibility by three alone are (0,1,3), (2,3,3), (3,3,4)",
      sorted(k for k, v in reasons.items() if v == "divisibility by three") == [(0, 1, 3), (2, 3, 3), (3, 3, 4)], reasons)
# the three sign arguments, exactly as written
ok123 = all(not (sum(c) == 0) or all(abs(a - b) % 3 for a, b in ((c[0], c[1]), (c[0], c[2]), (c[1], c[2])))
            for c in product((1, -1), (2, -2), (3, -3)))
six = [c for c in product((1, -1), (2, -2), (3, -3)) if sum(c) != 0 and sum(c) % 3 == 0]
ok123 &= all(abs(sum(c)) == 6 and c[0] * c[2] > 0 for c in six)
ok123 &= all((s1 * 4 + s2 * 2) % 4 != 0 for s1 in (1, -1) for s2 in (1, -1))
check("R2a (1,2,3): zero sum has differences 1,4,5; else sum +-6 with 1,3 agreeing; then +-4+-2 not 0 mod 4", ok123)
ok114 = all(sum(c) != 0 for c in product((1, -1), (1, -1), (4, -4)))
ok114 &= all(c[0] == c[1] for c in product((1, -1), (1, -1), (4, -4)) if sum(c) % 3 == 0)
ok114 &= all(c[0] != c[1] for c in product((1, -1), (1, -1), (4, -4)) if sum(c) % 4 == 0)
check("R2b (1,1,4): the ones agree at three and disagree at two", ok114)
ok134 = all(not (sum(c) == 0) or sorted(abs(a - b) for a, b in ((c[0], c[1]), (c[0], c[2]), (c[1], c[2]))) == [2, 5, 7]
            for c in product((1, -1), (3, -3), (4, -4)))
ok134 &= all(c[0] * c[1] < 0 for c in product((1, -1), (3, -3), (4, -4)) if sum(c) != 0 and sum(c) % 3 == 0)
ok134 &= all(c[0] * c[1] > 0 for c in product((1, -1), (3, -3), (4, -4)) if sum(c) % 4 == 0)
check("R2c (1,3,4): zero sum has differences 2,5,7; 1,3 opposite at three and agreeing at two", ok134)

# ---------------------------------------------------------------------------------------------
# R3
# ---------------------------------------------------------------------------------------------
def chi12(n):
    n %= 12
    return {1: 1, 11: 1, 5: -1, 7: -1}[n]


bad = 0
cntp = 0
for r in range(1, 120):
    for s in range(1, r):
        if gcd(r, s) == 1 and (r + s) % 2 == 1:
            cntp += 1
            val = (r ** 4 - 6 * r * r * s * s + s ** 4) * (r * r + s * s)
            bad += (val % 12 != 1)
check("R3 (r^4-6r^2s^2+s^4)(r^2+s^2) = 1 mod 12 for coprime r>s of opposite parity (r<120)", bad == 0, cntp)
# independent: primitive progressions a^2 < b^2 < c^2 straight from the definition
bad = 0
cntq = 0
LIM = 1500
for a in range(1, LIM):
    for c in range(a + 2, LIM, 2):
        t = a * a + c * c
        if t % 2:
            continue
        b2 = t // 2
        b = isqrt(b2)
        if b * b == b2 and gcd(gcd(a, b), c) == 1:
            cntq += 1
            if gcd(a * b * c, 6) != 1 or chi12(a * b * c) != 1:
                bad += 1
check("R3' chi_12(abc) = 1 on every primitive progression with roots < %d (direct enumeration)" % LIM, bad == 0, cntq)

# ---------------------------------------------------------------------------------------------
# R4
# ---------------------------------------------------------------------------------------------
def legendre(a, p):
    return 1 if pow(a % p, (p - 1) // 2, p) == 1 else -1


def add(P, Qp, a, p):
    if P is None:
        return Qp
    if Qp is None:
        return P
    x1, y1 = P
    x2, y2 = Qp
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    if P == Qp:
        lam = (3 * x1 * x1 + a) * pow(2 * y1, -1, p) % p
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, p) % p
    x3 = (lam * lam - x1 - x2) % p
    return (x3, (lam * (x1 - x3) - y1) % p)


bad = 0
seen3 = 0
primes = [p for p in range(5, 200) if all(p % q for q in range(2, isqrt(p) + 1))]
for p in primes:
    for U in range(1, p):
        a = (-U * U) % p
        roots = [X for X in range(1, p) if (3 * X ** 4 - 6 * U * U * X * X - U ** 4) % p == 0]
        # group-law definition of order three, independent of the division polynomial
        order3 = []
        for X in range(p):
            rhs = (X ** 3 + a * X) % p
            for Y in range(p):
                if (Y * Y - rhs) % p == 0:
                    P = (X, Y)
                    if add(add(P, P, a, p), P, a, p) is None and Y != 0:
                        order3.append(X)
        if sorted(set(order3)) != sorted(set(X for X in roots if legendre(X ** 3 + a * X, p) == 1 or (X ** 3 + a * X) % p == 0)):
            # abscissae of F_p-points of order 3 = roots of psi_3 that lift to F_p-points
            bad += 1
        if order3:
            seen3 += 1
            if legendre(3, p) != 1:
                bad += 1
        if roots and legendre(3, p) != 1:
            bad += 1
    if legendre(3, p) != chi12(p):
        bad += 1
check("R4 order three on Y^2=X^3-U^2X over F_p forces (3/p)=1=chi_12(p); abscissae are the roots of 3X^4-6U^2X^2-U^4 (5<=p<200)",
      bad == 0, "curves with a point of order three: %d" % seen3)

# ---------------------------------------------------------------------------------------------
# R5
# ---------------------------------------------------------------------------------------------
import random
random.seed(7)
okid = True
for _ in range(20000):
    a, b, c = (random.randint(-60, 60) for _ in range(3))
    W = a * a + b * b + c * c
    prod4 = (a + b + c) * (-a + b + c) * (a + b - c) * (-a + b - c)
    okid &= (prod4 == -(W * W - 2 * (a ** 4 + b ** 4 + c ** 4))) and abs(W * W - 2 * (a ** 4 + b ** 4 + c ** 4)) <= W * W
    if a + b + c == 0:
        okid &= sorted((abs(-a + b + c) // 2, abs(a + b - c) // 2, abs(a - b + c) // 2)) == sorted((abs(a), abs(b), abs(c)))
check("R5 product of the four signed sums = -(W^2 - 2 sum c^4), of absolute value <= W^2; half-sums in the zero-sum case", okid)
mx = max(abs(i * j * (i * i - j * j)) / max(abs(i), abs(j)) ** 4 for i in range(-200, 201) for j in range(-200, 201) if (i, j) != (0, 0))
check("R5' |ij(i^2-j^2)| <= (2/(3 sqrt3)) max(|i|,|j|)^4 on |i|,|j| <= 200", mx <= 2 / (3 * sqrt(3)) + 1e-12, mx)
check("R5'' 128/(3 sqrt3) < (9/4)*(75/4), i.e. the zero-sum bound is below 9 rho^4/4 once rho^2 > 75/4",
      Q(128 * 128, 27) < (Q(9, 4) * Q(75, 4)) ** 2)
okrel = True
for i in range(-9, 10):
    for j in range(-9, 10):
        if i == 0 or j == 0 or i == j:
            continue
        # P_- = P_0 + iZ, P_+ = P_0 + jZ: the relation (j, i-j, -i) kills both the constant and Z
        okrel &= (j + (i - j) - i == 0) and (j * i + (-i) * j == 0)
check("R5''' (j, i-j, -i) is the relation of P_0+iZ, P_0, P_0+jZ", okrel)

print()
print("ALL PASS" if OK else "SOME CHECK FAILED")
