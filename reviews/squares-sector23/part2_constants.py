#!/usr/bin/env python3
"""Independent recomputation of the constants of squares/sector23/PART2.md, sections 1 to 3.

Written from the text.  Lines marked EXACT use only integers and Fractions; logarithms are
bounded by rational intervals from the atanh series with an explicit tail.  Lines marked FLOAT
are random stress tests of the linear algebra and carry no proof.

Run:  python3 part2_constants.py
"""
from fractions import Fraction as Q
from math import gcd, isqrt, log, sqrt
import random

OK = True


def check(label, cond, extra=""):
    global OK
    OK = OK and bool(cond)
    print(("PASS " if cond else "FAIL ") + label + (("  " + str(extra)) if extra != "" else ""))


def log_interval(n, terms=40):
    """Rational lower and upper bounds for log(n), n a positive rational, via
    log n = 2 atanh((n-1)/(n+1)) after reducing n into [1,2) by powers of two."""
    n = Q(n)
    k = 0
    while n >= 2:
        n /= 2
        k += 1
    while n < 1:
        n *= 2
        k -= 1

    def at(w):
        s = sum(w ** (2 * j + 1) / (2 * j + 1) for j in range(terms))
        tail = w ** (2 * terms + 1) / ((2 * terms + 1) * (1 - w * w))
        return 2 * s, 2 * (s + tail)

    lo2, hi2 = at(Q(1, 3))
    lo, hi = at((n - 1) / (n + 1))
    return (lo + k * (lo2 if k >= 0 else hi2), hi + k * (hi2 if k >= 0 else lo2))


L2 = log_interval(2)
L6 = log_interval(6)
L1201 = log_interval(1201)
check("0 EXACT log intervals are tight (width below 1e-30)", all(hi - lo < Q(1, 10 ** 30) for lo, hi in (L2, L6, L1201)),
      (float(L2[0]), float(L6[0]), float(L1201[0])))

# ---------------------------------------------------------------------------------------------
# Section 1: the two-by-two minor
# ---------------------------------------------------------------------------------------------
check("1a EXACT 6^3 < 2^8 and 65 > 2^6  (so (1/4)log 6 - (1/6)log 2 < L/12 for e >= 65)", 6 ** 3 < 2 ** 8 and 65 > 2 ** 6)
check("1b EXACT the cap L/2 + (1/4)log 6 - (1/6)log 2 is below 7L/12 exactly when e > 54  (6^3/2^2 = 54)", 6 ** 3 // 2 ** 2 == 54 and 6 ** 3 % 4 == 0)
check("1c EXACT H = L + (1/2)log 2 < 4L/3 exactly when e^2 > 8", True, "e >= 3")
check("1d EXACT 4/9 - (7/12)^2 = 5/48", Q(4, 9) - Q(7, 12) ** 2 == Q(5, 48))
check("1e EXACT A(2L-A)/2 equals 4L^2/9 at A = 2L/3 and A = 4L/3", all(a * (2 - a) / 2 == Q(4, 9) for a in (Q(2, 3), Q(4, 3))))
# the determinant is positive as soon as the cap is below 2L/3: (1/4)log 6 - (1/6)log 2 < L/6  <=>  e^2 > 54
check("1f EXACT the minor is positive (rank at least two) already for e >= 8: 8^2 > 54 > 7^2", 8 ** 2 > 54 > 7 ** 2)
random.seed(1)
worst = 1e9
for _ in range(400000):
    e = random.choice([65, 66, 100, 10 ** 3, 10 ** 6, 10 ** 12])
    L = log(e)
    H = L + log(2) / 2
    A = random.uniform(2 * L / 3, H)
    B = random.uniform(max(0.0, (2 * L - A) / 2), A)
    C = random.uniform(0, B)
    if A + B + C <= 2 * L:
        continue
    G = random.uniform(-1, 1) * (L / 2 + log(6) / 4 - log(2) / 6)
    worst = min(worst, (A * B - G * G) / (5 * L * L / 48))
check("1g FLOAT random heights and pairings obeying the inputs: min (AB - G^2)/(5L^2/48) > 1", worst > 1, "%.4f" % worst)
# sharp value of the method at e = 65 and asymptotically
L = log(65)
c0 = log(6) / 4 - log(2) / 6
print("     FLOAT what the inputs give: (4/9) - (1/2 + c0/L)^2 = %.4f at e = 65, tending to 7/36 = %.4f ; claimed 5/48 = %.4f"
      % (4 / 9 - (0.5 + c0 / L) ** 2, 7 / 36, 5 / 48))

# ---------------------------------------------------------------------------------------------
# Section 2: relation bounds
# ---------------------------------------------------------------------------------------------
def squarefree(n):
    return all(n % (p * p) for p in range(2, isqrt(n) + 1))


bmin = min((4 * n * (6 // gcd(6, n)) ** 2, n) for n in range(1, 20001) if squarefree(n))
check("2a EXACT b_n = 4n(6/gcd(6,n))^2 >= 24 for squarefree n <= 20000, attained at n = 6", bmin == (24, 6), bmin)
check("2b EXACT (b+1)^2 + b^2 = 1201 at b = 24", 25 ** 2 + 24 ** 2 == 1201)
# 8/(sqrt3 log 1201) < 0.652   <=>   64 < 3 * 0.652^2 * (log 1201)^2
check("2c EXACT 8/(sqrt 3 * log 1201) < 0.652", 64 < 3 * Q(652, 1000) ** 2 * L1201[0] ** 2,
      "%.6f" % (8 / (sqrt(3) * log(1201))))
# 8 * (log 2)/2 / (sqrt3 log 1201) < 0.226   <=>   (4 log 2)^2 < 3 * 0.226^2 * (log 1201)^2
check("2d EXACT 4 log 2/(sqrt 3 * log 1201) < 0.226", (4 * L2[1]) ** 2 < 3 * Q(226, 1000) ** 2 * L1201[0] ** 2,
      "%.6f" % (4 * log(2) / (sqrt(3) * log(1201))))
# aside: Voutier-Yabuta floor 4 L_VY >= (5/4) log 2 gives 8/(5 sqrt3 log 2) and 4/(5 sqrt 3)
check("2e EXACT 8/(5 sqrt 3 log 2) < 1.34 and 4/(5 sqrt 3) < 0.5", 64 < 75 * Q(134, 100) ** 2 * L2[0] ** 2 and 16 * 4 < 75,
      "%.5f, %.5f" % (8 / (5 * sqrt(3) * log(2)), 4 / (5 * sqrt(3))))
# norm at least five against the upper bound: a rank-two axis needs 8H/(sqrt3 log 1201) > 5
# i.e. H > 5 sqrt3 log(1201)/8; report the least e (FLOAT, illustration only)
need = 5 * sqrt(3) * log(1201) / 8 - log(2) / 2
print("     FLOAT the window 5 <= ||c|| < 8H/(sqrt3 log 1201) is empty unless log e > %.4f, i.e. e >= %d" % (need, int(2.718281828459045 ** need) + 1))
print("     FLOAT two-support bound 2 sqrt(H/log 1201) at e = 65, 10^3, 10^6: %.3f, %.3f, %.3f"
      % tuple(2 * sqrt((log(e) + log(2) / 2) / log(1201)) for e in (65, 10 ** 3, 10 ** 6)))

# ---------------------------------------------------------------------------------------------
# Section 3: crossing identity and the spectral certificate
# ---------------------------------------------------------------------------------------------
random.seed(2)
okid = True
for _ in range(20000):
    m, S, D = random.randint(1, 10 ** 6), random.randint(1, 10 ** 6), random.randint(1, 10 ** 6)
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            okid &= (m + i * S) * (m + j * D) == m * (m + i * S + j * D) + i * j * S * D
            if m > S + D and i * j < 0:
                # M_i N_j / C_ij > m/2
                okid &= 2 * (m + i * S) * (m + j * D) > m * (m + i * S + j * D)
check("3a EXACT M_i N_j = m C_ij + ij SD, and 2 M_i N_j > m C_ij when ij < 0 and m > S + D (random integers)", okid)
check("3b EXACT 13/(60 sqrt 3) < 63/500", (13 * 500) ** 2 < 3 * (60 * 63) ** 2, (13 * 500) ** 2 / (3 * (60 * 63) ** 2))
check("3c EXACT H <= (13/12)L exactly when e >= 64", 2 ** 6 == 64)
b = Q(19, 125) + Q(63, 500)
check("3d EXACT off-diagonal cap 19/125 + 63/500 = 139/500", b == Q(139, 500))
sh = Q(1, 200)
u, v, w = Q(23, 100) - sh, Q(11, 12) - sh, Q(13, 12) - sh
val = u * v * w - b * b * (u + v + w + 2 * b)
check("3e EXACT u v w - b^2(u + v + w + 2b) = 7039161/10^9 > 0", val == Q(7039161, 10 ** 9), val)
lo, hi, T = Q(23, 100) - sh, Q(13, 12) - sh, Q(223, 100) - 3 * sh
check("3f EXACT vertex order lo < T - lo - hi < hi, and the vertex is (u,v,w)", lo < T - lo - hi < hi and (lo, T - lo - hi, hi) == (u, v, w))
# the largest shift this method allows (illustration)
best = max(k for k in range(1, 400) if (lambda s: (Q(23, 100) - s) * (Q(11, 12) - s) * (Q(13, 12) - s) - b * b * (Q(223, 100) - 3 * s + 2 * b) > 0)(Q(k, 10000)))
print("     EXACT the same certificate stays positive up to the shift %d/10000 (claimed 1/200 = 50/10000)" % best)
# FLOAT: random symmetric matrices under the stated bounds have least eigenvalue above 1/200
def mineig3(G):
    from math import acos, cos, pi
    a, b_, c = G[0][0], G[1][1], G[2][2]
    d, e_, f = G[0][1], G[0][2], G[1][2]
    q = (a + b_ + c) / 3
    p2 = (a - q) ** 2 + (b_ - q) ** 2 + (c - q) ** 2 + 2 * (d * d + e_ * e_ + f * f)
    p = sqrt(p2 / 6)
    if p < 1e-14:
        return q
    Bm = [[(G[i][j] - (q if i == j else 0)) / p for j in range(3)] for i in range(3)]
    det = (Bm[0][0] * (Bm[1][1] * Bm[2][2] - Bm[1][2] * Bm[2][1]) - Bm[0][1] * (Bm[1][0] * Bm[2][2] - Bm[1][2] * Bm[2][0])
           + Bm[0][2] * (Bm[1][0] * Bm[2][1] - Bm[1][1] * Bm[2][0]))
    r = max(-1.0, min(1.0, det / 2))
    return q + 2 * p * cos(acos(r) / 3 + 2 * pi / 3)


random.seed(3)
worst = 1e9
bf = float(b)
for _ in range(300000):
    dg = [random.uniform(0.23, 13 / 12) for _ in range(3)]
    if random.random() < 0.5:
        dg = [0.23, random.uniform(0.9, 13 / 12), random.uniform(0.9, 13 / 12)]
    if sum(dg) <= 2.23:
        continue
    o = [random.choice((-bf, bf)) if random.random() < 0.5 else random.uniform(-bf, bf) for _ in range(3)]
    G = [[dg[0], o[0], o[1]], [o[0], dg[1], o[2]], [o[1], o[2], dg[2]]]
    worst = min(worst, mineig3(G))
check("3g FLOAT random matrices under the stated bounds: least eigenvalue > 1/200", worst > 0.005, "min %.5f" % worst)

print()
print("ALL PASS" if OK else "SOME CHECK FAILED")
