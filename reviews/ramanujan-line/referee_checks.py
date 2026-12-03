#!/usr/bin/env python3
"""Referee checks for exotic/fibrations/PART5.md (the Ramanujan line).

Independent of the author's GP certificates: pure Python + sympy.
Sections
  A. residue tests (definition-level), including the modified line (sanity test)
  B. symbolic identities: quotient C, map C -> E over K, images of the marked points
  C. the pulled-back invariant differential on the disc of I_+ (series in tau)
  D. 61-adic logarithms: the matrix M, its determinant, the tangent congruence
     tested numerically at depth n = 1, 2, 3, and a lattice-membership test for
     further K-points of E
Run:  python3 referee_checks.py        (needs sympy)
"""
from fractions import Fraction
from itertools import product
import sys

import sympy as sp

A0, B0 = 111, 9812992
Q37, LAM = 37, Fraction(7168, 37)
ROOTS = [-999, 0, 46657, 47385]
OK = True


def check(name, cond, extra=""):
    global OK
    OK = OK and bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (" : " + str(extra) if extra != "" else ""))


# ----------------------------------------------------------------------------
# A. residue tests
# ----------------------------------------------------------------------------
def survivors(roots, p):
    cubes = {pow(t, 3, p) for t in range(p)}          # zero included
    return [s for s in range(p) if all((s - a) % p in cubes for a in roots)]


def section_A():
    print("== A. residue tests ==")
    check("A1 no residue mod 61 makes all four s-a cubes (0 allowed)", survivors(ROOTS, 61) == [])
    check("A2 same at 211", survivors(ROOTS, 211) == [])
    # brute force without the 'set of cubes' shortcut: s - a = t^3 solvable for each a
    brute = [s for s in range(61)
             if all(any((t ** 3 - (s - a)) % 61 == 0 for t in range(61)) for a in ROOTS)]
    check("A3 brute-force restatement at 61", brute == [])
    empt = [p for p in sp.primerange(5, 1000) if survivors(ROOTS, p) == []]
    print("     primes < 1000 with empty residue set:", empt)
    # every three-condition subset has a rational solution, so it must survive
    known = {(-999, 0, 47385): 729, (-999, 0, 46657): 1, (0, 46657, 47385): 46656,
             (-999, 46657, 47385): 45657}
    for sub, s in known.items():
        cube = lambda n: round(abs(n) ** (1 / 3)) ** 3 == abs(n)
        assert all(cube(s - a) for a in sub)
        check(f"A4 three conditions {sub}: s={s} survives mod 61 and mod 211",
              s % 61 in survivors(sub, 61) and s % 211 in survivors(sub, 211))
    # sanity test: a modified line WITH a rational point (s = 729): 46657 -> 728
    mod = [-999, 0, 728, 47385]
    assert all(round(abs(729 - a) ** (1 / 3)) ** 3 == abs(729 - a) for a in mod)
    sv = survivors(mod, 61)
    check("A5 modified line {-999,0,728,47385}: residue set at 61 is non-empty and contains 729 mod 61",
          729 % 61 in sv, sv)
    bad = [p for p in sp.primerange(5, 3000) if survivors(mod, p) == []]
    check("A6 modified line: no prime < 3000 has an empty residue set", bad == [], bad)


# ----------------------------------------------------------------------------
# B. symbolic identities
# ----------------------------------------------------------------------------
def section_B():
    print("== B. symbolic identities ==")
    s, w, h, X, H, g, tau = sp.symbols("s w h X H g tau")
    w3 = s * (s + 999) / (27 * (s - 47385))               # w^3 as a function of s
    hh = (2 * s + 999 - 27 * w3) / 27
    check("B1 h^2 = w^6 - 7094 w^3 + 1369 on the image of the s-line",
          sp.simplify(hh ** 2 - (w3 ** 2 - 7094 * w3 + 1369)) == 0)
    check("B2 sextic is squarefree; disc of z^2-7094z+1369 = 7020*7168",
          sp.gcd(sp.Poly(w ** 6 - 7094 * w ** 3 + 1369, w), sp.Poly(6 * w ** 5 - 3 * 7094 * w ** 2, w)).degree() == 0
          and 7094 ** 2 - 4 * 1369 == 7020 * 7168)
    print("     7020*7168 =", sp.factorint(7020 * 7168), " 1369 =", sp.factorint(1369))
    check("B3 (2s+999)/(27 w^3) -> 2 at s = infinity",
          sp.limit((2 * s + 999) / (27 * w3), s, sp.oo) == 2)
    # explicit: (2s+999)(s-47385)/(s(s+999)) = 2 + (stuff)/s with 61-integral numerator
    r = sp.together((2 * s + 999) / (27 * w3) - 2)
    num, den = sp.fraction(sp.simplify(r))
    check("B3' (2s+999)/(27w^3) - 2 = (-95769 s - 999*47385)/(s(s+999))",
          sp.expand(num * (s * (s + 999)) - den * (-95769 * s - 999 * 47385)) == 0)
    # point (w,h) = (-1,92) above s = 729
    check("B4 s=729 gives w^3=-1 and h=92", w3.subs(s, 729) == -1 and hh.subs(s, 729) == 92)
    # X = -w/g, H = -h/37, g^3 = 37
    lhs = (-h / 37) ** 2 - ((-w / g) ** 6 + sp.Rational(7094, 37) * (-w / g) ** 3 + 1)
    lhs = sp.simplify(lhs.subs(h ** 2, w ** 6 - 7094 * w ** 3 + 1369))
    lhs = sp.simplify(sp.fraction(sp.together(lhs))[0])
    check("B5 H^2 = X^6 + (7094/37) X^3 + 1 modulo g^3 = 37",
          sp.rem(sp.Poly(sp.expand(lhs.subs(h ** 2, w ** 6 - 7094 * w ** 3 + 1369)), g), sp.Poly(g ** 3 - 37, g)).is_zero)
    c = sp.Rational(7094, 37)
    xi = X + 1 / X
    V1 = H * (X - 1) / X ** 2
    HH = X ** 6 + c * X ** 3 + 1
    check("B6 V1^2 = (xi-2)(xi^3-3xi+7094/37)",
          sp.simplify((V1 ** 2).subs(H ** 2, HH) - (xi - 2) * (xi ** 3 - 3 * xi + c)) == 0)
    inv = lambda e: e.subs({X: 1 / X, H: -H / X ** 3}, simultaneous=True)
    check("B7 xi and V1 are fixed by (X,H) -> (1/X, -H/X^3)",
          sp.simplify(inv(xi) - xi) == 0 and sp.simplify(inv(V1) - V1) == 0)
    q, lam = 37, sp.Rational(7168, 37)
    xE = q ** 2 * lam / (xi - 2)
    yE = q ** 3 * lam * V1 / (xi - 2) ** 2
    check("B8 y^2 = x^3 + (111 x + 9812992)^2 on the image",
          sp.simplify((yE ** 2).subs(H ** 2, HH) - (xE ** 3 + (A0 * xE + B0) ** 2)) == 0
          and 3 * q == A0 and q ** 3 * lam == B0)
    # closed forms used in section 3 of PART5
    check("B9 x = q^2 lam X/(X-1)^2,  y = q^3 lam H/(X-1)^3",
          sp.simplify(xE - q ** 2 * lam * X / (X - 1) ** 2) == 0
          and sp.simplify(yE - q ** 3 * lam * H / (X - 1) ** 3) == 0)
    # discriminant and bad primes of E
    disc = 16 * B0 ** 3 * (4 * A0 ** 3 - 27 * B0)
    xx = sp.symbols("xx")
    check("B10 disc(x^3+(Ax+B)^2) = B^3 (4A^3-27B)",
          sp.discriminant(xx ** 3 + (A0 * xx + B0) ** 2, xx) == B0 ** 3 * (4 * A0 ** 3 - 27 * B0))
    print("     B =", sp.factorint(B0), " 4A^3-27B = -", sp.factorint(-(4 * A0 ** 3 - 27 * B0)),
          " Delta(E)/16 = B^3(4A^3-27B)")
    # the marked points
    Rpt = (sp.Rational(384442663, 8649), sp.Rational(14054190574564, 804357))
    check("B11 R is on E", Rpt[1] ** 2 == Rpt[0] ** 3 + (A0 * Rpt[0] + B0) ** 2)
    Xp, Hp = 1 / g, sp.Rational(-92, 37)
    xp = sp.simplify(xE.subs({X: Xp, H: Hp}))
    yp = sp.simplify(yE.subs({X: Xp, H: Hp}))
    e = sp.fraction(sp.together(yp ** 2 - xp ** 3 - (A0 * xp + B0) ** 2))[0]
    check("B12 P = image of (w,h)=(-1,92) is on E modulo g^3=37",
          sp.rem(sp.Poly(sp.expand(e), g), sp.Poly(g ** 3 - 37, g)).is_zero)
    return xp, yp, g


# ----------------------------------------------------------------------------
# C. series on the disc of I_+
# ----------------------------------------------------------------------------
def section_C(nterms=40):
    print("== C. the disc of I_+ : series in tau = 1/w ==")
    tau, g = sp.symbols("tau g")
    q, lam = 37, sp.Rational(7168, 37)
    eta = sp.series(sp.sqrt(1 - 7094 * tau ** 3 + 1369 * tau ** 6), tau, 0, nterms).removeO()
    co = sp.Poly(eta, tau).all_coeffs()
    check("C1 eta = h/w^3 has 61-integral Taylor coefficients (first %d)" % nterms,
          all(sp.Rational(cf).q % 61 for cf in co))
    # x = q^2 lam (-g tau)/(1+g tau)^2 ,  y = q^3 lam eta/(1+g tau)^3
    x = q ** 2 * lam * (-g * tau) / (1 + g * tau) ** 2
    y = q ** 3 * lam * eta / (1 + g * tau) ** 3
    om = sp.series(sp.diff(x, tau) / (2 * y), tau, 0, 8).removeO()
    lead = sp.simplify(om.subs(tau, 0))
    check("C2 dx/(2y) = (-g/(2q) + O(tau)) dtau", sp.simplify(lead + g / (2 * q)) == 0, lead)
    dens = set()
    for cf in sp.Poly(sp.expand(om), tau).all_coeffs():
        for cc in sp.Poly(cf, g).all_coeffs():
            dens.add(sp.Rational(cc).q)
    check("C3 first eight coefficients of dx/(2y) are 61-integral polynomials in g",
          all(d % 61 for d in dens), sorted(dens)[-3:])
    check("C4 y(0) = B and x(0) = 0 : I_+ maps to T = (0,B)", sp.simplify(y.subs(tau, 0) - B0) == 0)
    # valuation bookkeeping: j n - v_61(j) >= n + 1 for j >= 2, n >= 1
    v61 = lambda j: 0 if j % 61 else 1 + v61(j // 61)
    check("C5 j*n - v61(j) >= n+1 for 2 <= j <= 10^5, n = 1 (hence all n)",
          all(j - v61(j) >= 2 for j in range(2, 100001)))


# ----------------------------------------------------------------------------
# D. 61-adic logarithms (own implementation; model y^2 = x^3 + a2 x^2 + a4 x + a6)
# ----------------------------------------------------------------------------
P61, NPREC = 61, 9
MOD = P61 ** NPREC
A2, A4, A6 = A0 ** 2, 2 * A0 * B0, B0 ** 2


def inv(a):
    return pow(a % MOD, -1, MOD)


def on_curve(Pt):
    X, Y, Z = Pt
    return (Y * Y * Z - (X ** 3 + A2 * X * X * Z + A4 * X * Z * Z + A6 * Z ** 3)) % MOD == 0


def dbl(Pt):
    X, Y, Z = Pt
    M = (3 * X * X + 2 * A2 * X * Z + A4 * Z * Z) % MOD
    D = (2 * Y * Z) % MOD
    Aa = (M * M * Z - A2 * D * D * Z - 2 * X * D * D) % MOD
    return (D * Aa % MOD, (M * (X * D * D - Aa) - Y * D ** 3) % MOD, D ** 3 * Z % MOD)


def add(P1, P2):
    X1, Y1, Z1 = P1
    X2, Y2, Z2 = P2
    u = (Y2 * Z1 - Y1 * Z2) % MOD
    v = (X2 * Z1 - X1 * Z2) % MOD
    w = Z1 * Z2 % MOD
    if u % P61 == 0 and v % P61 == 0:
        raise ValueError("points congruent mod p: use dbl")
    Aa = (u * u * w - A2 * v * v * w - v * v * (X1 * Z2 + X2 * Z1)) % MOD
    return (v * Aa % MOD, (u * (X1 * Z2 * v * v - Aa) - Y1 * Z2 * v ** 3) % MOD, v ** 3 * w % MOD)


def is_O_mod_p(Pt):
    return Pt[0] % P61 == 0 and Pt[2] % P61 == 0


def mul(n, Pt):
    R = None
    for bit in bin(n)[2:]:
        if R is not None:
            R = dbl(R)
        if bit == "1":
            R = Pt if R is None else add(R, Pt)
        assert any(c % P61 for c in R), "non-primitive projective point"
        assert on_curve(R)
    return R


def order_mod_p(Pt, card):
    Fp = lambda Q: tuple(c % P61 for c in Q)
    # naive order in E(F_61) with affine arithmetic over F_61
    def addp(Pa, Pb):
        if Pa is None:
            return Pb
        if Pb is None:
            return Pa
        (x1, y1), (x2, y2) = Pa, Pb
        if x1 == x2 and (y1 + y2) % P61 == 0:
            return None
        if Pa == Pb:
            lam = (3 * x1 * x1 + 2 * A2 * x1 + A4) * pow(2 * y1, -1, P61) % P61
        else:
            lam = (y2 - y1) * pow(x2 - x1, -1, P61) % P61
        x3 = (lam * lam - A2 - x1 - x2) % P61
        return (x3, (lam * (x1 - x3) - y1) % P61)
    X, Y, Z = Fp(Pt)
    zi = pow(Z, -1, P61)
    base = (X * zi % P61, Y * zi % P61)
    acc, n = base, 1
    while acc is not None:
        acc = addp(acc, base)
        n += 1
    assert card % n == 0
    return n


def formal_log_coeffs(M=14):
    """log(z) = sum c_k z^k for z = -x/y on y^2 = x^3+a2x^2+a4x+a6, w.r.t. dx/(2y)."""
    # w = z^3 + a2 z^2 w + a4 z w^2 + a6 w^3 as a truncated power series (list of Fractions)
    N = M + 4

    def mulser(a, b):
        r = [Fraction(0)] * N
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if i + j >= N:
                        break
                    r[i + j] += ai * bj
        return r
    z = [Fraction(0), Fraction(1)] + [Fraction(0)] * (N - 2)
    z2 = mulser(z, z)
    z3 = mulser(z2, z)
    w = z3[:]
    for _ in range(N):
        w2 = mulser(w, w)
        w3 = mulser(w2, w)
        nw = [z3[i] + A2 * mulser(z2, w)[i] + A4 * mulser(z, w2)[i] + A6 * w3[i] for i in range(N)]
        if nw == w:
            break
        w = nw
    # omega = (z w' - w) / (2 w) dz
    dw = [w[i + 1] * (i + 1) for i in range(N - 1)] + [Fraction(0)]
    num = [(([Fraction(0)] + dw[:-1])[i] - w[i]) for i in range(N)]      # z w' - w
    # divide num by 2w : both start at z^3
    numr, denr = num[3:], [2 * t for t in w[3:]]
    quo = []
    rem = numr[:]
    for i in range(M):
        cfi = rem[i] / denr[0]
        quo.append(cfi)
        for j in range(len(denr)):
            if i + j < len(rem):
                rem[i + j] -= cfi * denr[j]
    # integrate
    return [Fraction(0)] + [quo[k] / (k + 1) for k in range(M)]


LOGC = None


def ell_log(Pt, card=54):
    """l(Q) = log(card*Q)/61 modulo 61^(NPREC-1), from n*Q with n the order of Q mod 61."""
    global LOGC
    if LOGC is None:
        LOGC = formal_log_coeffs()
        assert LOGC[1] == 1 and all(cf.denominator % P61 for cf in LOGC)
    assert on_curve(Pt)
    n = order_mod_p(Pt, card)
    R = mul(n, Pt)
    assert is_O_mod_p(R) and R[1] % P61
    z = (-R[0] * inv(R[1])) % MOD
    lg = sum(cf.numerator * inv(cf.denominator) * pow(z, k, MOD) for k, cf in enumerate(LOGC)) % MOD
    assert lg % P61 == 0
    return (card // n) * (lg // P61) % (MOD // P61)


def roots_of_g():
    rs = []
    for r0 in (18, 51, 53):
        assert (r0 ** 3 - 37) % P61 == 0
        r = r0
        for _ in range(NPREC + 2):                       # Newton
            r = (r - (r ** 3 - 37) * inv(3 * r * r)) % MOD
        assert (r ** 3 - 37) % MOD == 0 and r % P61 == r0
        rs.append(r)
    return rs


def fr(a):                                               # Fraction -> Z/61^N
    a = Fraction(a)
    return a.numerator * inv(a.denominator) % MOD


def point_P(gv):
    Xv, Hv = inv(gv), fr(Fraction(-92, 37))
    xi = (Xv + gv) % MOD
    V = Hv * (Xv - 1) % MOD * gv * gv % MOD              # H (X-1)/X^2
    d = inv(xi - 2)
    return (fr(Q37 ** 2 * LAM) * d % MOD, fr(Q37 ** 3 * LAM) * V % MOD * d * d % MOD, 1)


def sqrt1(a):                                            # square root == 1 mod 61 of a == 1
    r = 1
    for _ in range(NPREC + 2):
        r = (r + a * inv(r)) * inv(2) % MOD
    assert (r * r - a) % MOD == 0 and r % P61 == 1
    return r


def disc_point(gv, tau):
    """Image in E of the point of C with parameter tau in the disc of I_+ (eta == +1)."""
    eta = sqrt1(1 - 7094 * tau ** 3 + 1369 * tau ** 6)
    d = inv(1 + gv * tau)
    x = fr(Q37 ** 2 * LAM) * (-gv * tau) % MOD * d * d % MOD
    y = fr(Q37 ** 3 * LAM) * eta % MOD * d ** 3 % MOD
    return (x, y, 1)


def det3(M, m):
    (a, b, c), (d, e, f), (g_, h_, i_) = M
    return (a * (e * i_ - f * h_) - b * (d * i_ - f * g_) + c * (d * h_ - e * g_)) % m


def exact_multiple(n, pt):
    """n*pt over Q with affine chord-tangent arithmetic (Fractions)."""
    def addq(Pa, Pb):
        if Pa is None:
            return Pb
        if Pb is None:
            return Pa
        (x1, y1), (x2, y2) = Pa, Pb
        if x1 == x2 and y1 + y2 == 0:
            return None
        lam = (3 * x1 * x1 + 2 * A2 * x1 + A4) / (2 * y1) if Pa == Pb else (y2 - y1) / (x2 - x1)
        x3 = lam * lam - A2 - x1 - x2
        return (x3, lam * (x1 - x3) - y1)
    R = None
    for bit in bin(n)[2:]:
        R = addq(R, R)
        if bit == "1":
            R = addq(R, pt)
    return R


def section_D():
    print("== D. 61-adic logarithms, precision 61^%d ==" % NPREC)
    # point count of E mod 61, by definition
    cnt = 1 + sum(1 for x in range(61) for y in range(61)
                  if (y * y - x ** 3 - (A0 * x + B0) ** 2) % 61 == 0)
    check("D1 #E(F_61) = 54 and 61 is a prime of good reduction",
          cnt == 54 and (B0 ** 3 * (4 * A0 ** 3 - 27 * B0)) % 61 != 0, cnt)
    gs = roots_of_g()
    check("D2 x^3-37 has the three roots 18, 51, 53 mod 61 (61 splits completely in K)",
          sorted(r for r in range(61) if (r ** 3 - 37) % 61 == 0) == [18, 51, 53])
    Rq = (Fraction(384442663, 8649), Fraction(14054190574564, 804357))
    Rp = (fr(Rq[0]), fr(Rq[1]), 1)
    lR = ell_log(Rp)
    lP = [ell_log(point_P(gv)) for gv in gs]
    Mfull = [[lR, lP[i], gs[i] % (MOD // P61)] for i in range(3)]
    M61 = [[c % 61 for c in row] for row in Mfull]
    d = det3(M61, 61)
    check("D3 M = [l(R), l(P), g] mod 61 equals the printed matrix", M61 == [[34, 27, 18], [34, 6, 51], [34, 28, 53]], M61)
    check("D4 det M = 57 mod 61 (a unit)", d == 57, d)
    minors = [(M61[i][0] * M61[j][1] - M61[i][1] * M61[j][0]) % 61 for i, j in ((0, 1), (0, 2), (1, 2))]
    check("D5 the columns l(R), l(P) have a unit 2x2 minor mod 61", any(minors), minors)
    check("D6 trace relation: sum of the three embeddings of l(P) is 0 to full precision (P has trace O)",
          sum(lP) % (MOD // P61) == 0)
    # R is rational: recompute l(R) from the exact point n*R over Q
    n = order_mod_p(Rp, 54)
    ex = exact_multiple(n, Rq)
    z = fr(-ex[0] / ex[1])
    lg = sum(cf.numerator * inv(cf.denominator) * pow(z, k, MOD) for k, cf in enumerate(LOGC)) % MOD
    check("D7 l(R) agrees with exact rational arithmetic for n*R (n = order of R mod 61 = %d)" % n,
          (54 // n) * (lg // P61) % (MOD // P61) == lR)
    # tangent congruence of section 3, tested numerically; tau = 61^n * t
    okall = True
    for nn in (1, 2, 3):
        for t in (1, 2, 5, 60, 62):
            tau = P61 ** nn * t
            for i, gv in enumerate(gs):
                Qt = disc_point(gv, tau)
                assert on_curve(Qt) and Qt[0] % P61 == 0 and (Qt[1] - B0) % P61 == 0
                val = ell_log(Qt) * P61                 # = log(54 Q(tau)) mod 61^NPREC
                assert val % P61 ** nn == 0
                lhs = (val // P61 ** nn) % 61
                rhs = (-54 * pow(2 * Q37, -1, 61) * t * gv) % 61
                okall = okall and lhs == rhs
    check("D8 log(54 Q(tau))/61^n == -(54/(2q)) (tau/61^n) g_i mod 61 for n=1,2,3, five tau each, three embeddings", okall)
    # the Chabauty functional: eta with eta.l(R) = eta.l(P) = 0; then eta.(g_i) must be a unit
    m = MOD // P61
    c0 = [(Mfull[1][0] * Mfull[2][1] - Mfull[1][1] * Mfull[2][0]) % m,
          (Mfull[2][0] * Mfull[0][1] - Mfull[2][1] * Mfull[0][0]) % m,
          (Mfull[0][0] * Mfull[1][1] - Mfull[0][1] * Mfull[1][0]) % m]
    check("D9 annihilating functional applied to (g_1,g_2,g_3) is a unit", sum(c0[i] * gs[i] for i in range(3)) % 61 != 0)
    return gs, Mfull, c0


def section_E(gs, c0):
    """The Chabauty differential on C modulo 61, and the sanity test on the modified line."""
    print("== E. the annihilating differential on C mod 61; the modified line ==")
    p = 61
    w, h, g = sp.symbols("w h g")
    X, H = -w / g, -h / 37
    x = Q37 ** 2 * sp.Rational(7168, 37) * X / (X - 1) ** 2
    y = Q37 ** 3 * sp.Rational(7168, 37) * H / (X - 1) ** 3
    # along C, h is a function of w, but h' cancels: x does not involve h
    lhs = sp.together(sp.diff(x, w) / (2 * y) - (w - g) / (2 * g ** 2 * h))
    num = sp.fraction(lhs)[0]
    check("E1 phi^*(dx/2y) = (w - g) dw / (2 g^2 h)  modulo g^3 = 37",
          sp.rem(sp.Poly(sp.expand(num), g), sp.Poly(g ** 3 - 37, g)).is_zero)
    # omega_ann = sum c_i phi_i^* omega = (alpha w - beta) dw / (2h)
    alpha = sum(c0[i] * pow(gs[i], -2, p) for i in range(3)) % p
    beta = sum(c0[i] * pow(gs[i], -1, p) for i in range(3)) % p
    check("E2 omega_ann = (alpha w - beta) dw/(2h) with alpha a unit: it does not vanish at infinity "
          "(equivalent to det M != 0)", alpha != 0, (alpha, beta))
    w0 = beta * pow(alpha, -1, p) % p
    sext = lambda t: (t ** 6 - 7094 * t ** 3 + 1369) % p
    sq = {t * t % p for t in range(p)}
    print(f"     the only zeros of omega_ann mod 61 lie above w = {w0}; sextic there is "
          f"{'a square' if sext(w0) in sq else 'a non-square'} mod 61")
    check("E3 omega_ann mod 61 does not vanish in the residue discs of the known rational points "
          "(w = infinity, 0, -1): each of those discs contains exactly one rational point of C",
          w0 not in (0, p - 1))
    nC = 2 + sum((1 if sext(t) == 0 else 2) for t in range(p) if sext(t) in sq)
    print("     #C(F_61) =", nC, "(Chabauty-Coleman: #C(Q) <= #C(F_61) + 2; only the disc of I_+ is needed)")
    # modified line: 46657 -> 728 has the rational point s = 729; survivors of the residue test
    mod = [-999, 0, 728, 47385]
    discs = []
    for s0 in survivors(mod, p):
        w3 = s0 * (s0 + 999) * pow(27 * (s0 - 47385), -1, p) % p
        for t in range(p):
            if pow(t, 3, p) == w3:
                discs.append((s0, t, (2 * s0 + 999 - 27 * w3) * pow(27, -1, p) % p))
    print("     modified line: surviving residue discs of C (s, w, h) mod 61:", discs)
    check("E4 modified line: the disc of the genuine point (w,h) = (-1,92) survives the residue test, and the "
          "Chabauty differential does not vanish on any surviving disc (so the method bounds each by one point "
          "and cannot exclude the genuine solution s = 729)",
          (729 % p, p - 1, 92 % p) in discs and all(t != w0 for _, t, _ in discs))


if __name__ == "__main__":
    section_A()
    section_B()
    section_C()
    gs, Mfull, c0 = section_D()
    section_E(gs, c0)
    print("ALL PASS" if OK else "SOME CHECK FAILED")
    sys.exit(0 if OK else 1)
