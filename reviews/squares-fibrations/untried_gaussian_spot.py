"""Referee's spot checks for squares/fibrations/UNTRIED.md and GAUSSIAN.md (bounded pass).
Independent small computations of the concrete claims; the proofs were read by hand.
Needs sympy.  Run: python3 -I untried_gaussian_spot.py
"""
import math
import random
from itertools import product
import sympy as sp


def legendre(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)


def ec_add(P, Q, A, p):  # y^2 = x^3 + A x over F_p
    if P is None:
        return Q
    if Q is None:
        return P
    if P[0] == Q[0] and (P[1] + Q[1]) % p == 0:
        return None
    if P == Q:
        lam = (3 * P[0] ** 2 + A) * pow(2 * P[1], -1, p) % p
    else:
        lam = (Q[1] - P[1]) * pow(Q[0] - P[0], -1, p) % p
    x3 = (lam * lam - P[0] - Q[0]) % p
    return x3, (lam * (P[0] - x3) - P[1]) % p


def order(P, A, p):
    Q, n = P, 1
    while Q is not None:
        Q, n = ec_add(Q, P, A, p), n + 1
    return n


ok = True


def check(cond, msg):
    global ok
    if not cond:
        ok = False
        print("FAIL:", msg)


# ---------------- UNTRIED §1 ----------------
# Gaussian linkage example A = 2+i, B = 3+2i
A4, B4 = (2 + 1j) ** 4, (3 + 2j) ** 4
P_, Q_ = A4.real * B4.imag, A4.imag * B4.real
steps = sorted((abs(round(P_)), abs(round(Q_))))
e, m = 65, 65 ** 2
check(steps == [840, 2856], "Gaussian example steps")
diag = (steps[0] + steps[1], abs(steps[1] - steps[0]))
ends = [m - diag[0], m + diag[0], m - diag[1], m + diag[1]]
check([math.isqrt(x) for x in ends] == [23, 89, 47, 79] and all(math.isqrt(x) ** 2 == x for x in ends), "diagonal endpoints")
sqf = [sp.factorint(n) for n in (840, 2856, diag[0], diag[1])]
classes = [math.prod(p for p, k in f.items() if k % 2) for f in sqf]
check(classes == [210, 714, 231, 14], f"squarefree classes {classes}")
# general identity {D, S} = {|Re A^4 Im B^4|, |Im A^4 Re B^4|} from the two diagonal representations
for _ in range(200):
    a, b, c, f = (random.randint(-9, 9) for _ in range(4))
    A, B = complex(a, b), complex(c, f)
    d1, d2 = abs(((A * B) ** 4).imag), abs(((A * B.conjugate()) ** 4).imag)
    P, Q = abs((A ** 4).real * (B ** 4).imag), abs((A ** 4).imag * (B ** 4).real)
    check({round(d1), round(d2)} == {round(P + Q), round(abs(P - Q))}, "diagonal steps = |P +- Q|")

# removed chart at 17: (m, D, S) = (1, 3, 0), P = (1, 14) on y^2 = x^3 - 9x has order 5
p = 17
check(all(legendre(1 + j * 3, p) == 1 for j in (-1, 0, 1)), "17-adic cells squares")
check((14 * 14 - (1 - 9)) % p == 0 and order((1, 14), -9, p) == 5, "P = (1,14) of order 5 on E_3 mod 17")
# diagonal unit test (a + sqrt2 e)/(1 + sqrt2) for a = +-2, e = +-1, both embeddings of sqrt2
for s2 in (6, 11):
    for a in (2, -2):
        for ee in (1, -1):
            v = (a + s2 * ee) * pow((1 + s2) % p, -1, p) % p
            check(legendre(v, p) == -1, f"17-adic diagonal test passes at a={a}, e={ee}, sqrt2={s2}")
# 13-adic hub: m = 1, D = 2, S = 0, roots (5, 1, -4); Gaussian quotient (l + i r)/(1 + i) is 4 or 10
p = 13
vals = sorted(((5 + i * (-4)) * pow(1 + i, -1, p)) % p for i in (5, 8))
check(vals == [4, 10] and all(legendre(v, p) == 1 for v in vals), "13-adic Gaussian quotients")
check(order((1, 6), -4, 13) == 5, "(1,6) has order five on E_2 mod 13")

# ---------------- UNTRIED §2-§3 ----------------
T = sp.symbols("T")
lhs = (9 * (1 - T ** 2) - 4 * (1 + T) - 25 * (1 - T)) ** 2 - 400 * (1 - T ** 2)
check(sp.expand(lhs - T * (81 * T ** 3 - 378 * T ** 2 + 1201 * T - 840)) == 0, "cusp cubic")
# integer plane 2x + 3y + 5z = 0: vectors of sup norm <= 2 and <= 3
vecs = lambda k: {v for v in product(range(-k, k + 1), repeat=3) if 2 * v[0] + 3 * v[1] + 5 * v[2] == 0 and any(v)}
u, vv, w = (1, 1, -1), (-3, 2, 0), (-2, 3, -1)
check(vecs(2) == {u, (-1, -1, 1), (2, 2, -2), (-2, -2, 2)}, "bound two: multiples of u")
up_to_sign = {max(v, tuple(-x for x in v)) for v in vecs(3)}
expect = {max(v, tuple(-x for x in v)) for v in (u, (2, 2, -2), (3, 3, -3), vv, w)}
check(up_to_sign == expect, f"bound three vectors {sorted(up_to_sign)}")
cross = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
check(all(abs(sum(x * y for x, y in zip(cross(a, b), (2, 3, 5)))) == 38 for a, b in ((u, vv), (u, w), (vv, w))), "cross products are the word")
# expansion x(G + [n]H) = X + 2nYz + n^2(3X^2 - D^2) z^2: progression coefficients
for shifts, lin, quad in (((-3, 2, 0), -14, 1), ((3, 0, -2), 2, 13)):
    # (2,3,5): x(G-3H) - 2 x(G+2H) + x(G);  (2,5,3): x(G+3H) - 2 x(G) + x(G-2H)
    wts = (1, -2, 1)
    check(sum(wt * 2 * n for wt, n in zip(wts, shifts)) == lin and sum(wt * n * n for wt, n in zip(wts, shifts)) == quad,
          f"expansion coefficients for shifts {shifts}")
# height identity: 2h(G-3H) + 3h(G+2H) - 5h(G) = 30 h(H) for any quadratic form
g, gh, hh = sp.symbols("g gh hh")
q = lambda a, b: a * a * g + 2 * a * b * gh + b * b * hh   # h(aG + bH)
check(sp.expand(2 * q(1, -3) + 3 * q(1, 2) - 5 * q(1, 0) - 30 * hh) == 0, "height identity")

# ---------------- GAUSSIAN §1 ----------------
U, V, W, Z, eta = sp.symbols("U V W Z eta")
m_ = (U ** 2 + V ** 2) * (W ** 2 + Z ** 2)
D_, S_ = (U ** 2 - V ** 2) * 2 * W * Z, 2 * U * V * (W ** 2 - Z ** 2)
for et in (1, -1):
    check(sp.expand(m_ + et * D_ - (U * (W + et * Z)) ** 2 - (V * (W - et * Z)) ** 2) == 0, "F_D identity")
    check(sp.expand(m_ + et * S_ - (W * (U + et * V)) ** 2 - (Z * (U - et * V)) ** 2) == 0, "F_S identity")
# contents: C = gcd(U, W - eta Z) gcd(V, W + eta Z), C^2 = gcd(m + eta D, S), on synthetic coprime pairs
count = 0
for a, b, c, f in product(range(-6, 7), repeat=4):
    A, B = complex(a, b), complex(c, f)
    u_, v_ = a * a + b * b, c * c + f * f
    if math.gcd(a, b) != 1 or math.gcd(c, f) != 1 or u_ % 2 == 0 or v_ % 2 == 0 or u_ < 2 or v_ < 2 or math.gcd(u_, v_) != 1:
        continue
    Uv, Vv = a * a - b * b, 2 * a * b
    Wv, Zv = c * c - f * f, 2 * c * f
    mv = (u_ * v_) ** 2
    Dv, Sv = (Uv * Uv - Vv * Vv) * 2 * Wv * Zv, 2 * Uv * Vv * (Wv * Wv - Zv * Zv)
    for et in (1, -1):
        X, Y = Uv * (Wv + et * Zv), Vv * (Wv - et * Zv)
        C = math.gcd(X, Y)
        check(C == math.gcd(Uv, Wv - et * Zv) * math.gcd(Vv, Wv + et * Zv), "content formula")
        check(C * C == math.gcd(mv + et * Dv, Sv), "C^2 = gcd(m + eta D, S)")
    count += 1
check(count > 100, "synthetic pairs")

# ---------------- GAUSSIAN §3 ----------------
x = sp.symbols("x")
def mulx(n):  # x([n]P) on y^2 = x^3 - x by chords (independent of the author's division polynomials)
    f = x ** 3 - x
    X, Y = x, sp.Integer(1)          # ordinate as a multiple of the original y
    for k in range(2, n + 1):
        slope = (3 * x * x - 1) / (2 * f) if k == 2 else sp.cancel((Y - 1) / (X - x))
        Xn = sp.cancel(f * slope * slope - X - x)
        Y = sp.cancel(slope * (x - Xn) - 1)
        X = Xn
    return X
v2, v3, v5 = (sp.nsimplify(mulx(n).subs(x, 2)) for n in (2, 3, 5))
check(v2 + 1 == sp.Rational(49, 24), "x(2Q) + 1")
check(v3 - 1 == sp.Rational(47 ** 2, 23 ** 2), "x(3Q) - 1")
check(v5 - 1 == sp.Rational((97 * 239) ** 2, 52487 ** 2), "x(5Q) - 1")
cands = sorted(set(sp.factorint(sp.numer(v2 + 1))) | set(sp.factorint(sp.numer(v3 - 1))) | set(sp.factorint(sp.numer(v5 - 1))))
check([q for q in cands if q % 12 == 1] == [97], f"crossing candidates {cands}")
# at 97: corners of the chart m = 1, D = S = 1 and the torus product rho*sigma
p = 97
check(all(legendre(cell, p) == 1 for cell in (-1, 2, 3)), "97: nonzero cells are squares")
i97, s3 = 22, 10
check((i97 * i97 + 1) % p == 0 and (s3 * s3 - 3) % p == 0, "97 roots")
for ii in (i97, p - i97):
    for l, r in ((ii, s3), (ii, -s3), (-ii, s3), (-ii, -s3)):
        rho = ((1 - ii) * l + (1 + ii) * r) * pow(2, -1, p) % p
        for l2, r2 in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            sig = ((1 - ii) * l2 + (1 + ii) * r2) * pow(2, -1, p) % p
            check(legendre(rho * sig, p) == -1, f"97: rho*sigma square for corners {(l, r, l2, r2)}, i = {ii}")

# ---------------- GAUSSIAN §4 ----------------
for c, vv3, diff, det in (((2, 3, -5), (-41, 29, 1), -840, -14), ((2, -5, 3), (-7, -13, -17), 120, -34)):
    check(sum(a * b for a, b in zip(c, vv3)) == 0, "logarithmic relation")
    check(vv3[0] ** 2 - 2 * vv3[1] ** 2 + vv3[2] ** 2 == 0, "progression")
    check(vv3[1] ** 2 - vv3[0] ** 2 == diff, "v0^2 - v-^2")
    check(2 * vv3[0] * c[1] + 4 * vv3[1] * c[0] == det, "Jacobian determinant")

print("ALL PASS" if ok else "FAILED")
