#!/usr/bin/env python3
"""Referee checks for PART3 section 1 (passagemath/Sage Python, a few seconds).

    nice -n 19 python3 part3_wronskian.py > part3_wronskian.out

A. The recurrence N_{k+1} = 2 g D(N_k) - (2k+1) D(g) N_k for D^k(N/sqrt g),
   checked symbolically for k <= 5 with an arbitrary derivation (one variable).
B. Independent rank test (no Wronskian minors, no reduction modulo F): at a
   random smooth point of the plane curve, expand the curve as a power series,
   expand the six pulled-back forms dX_k/Y_k = phi_k(s) ds with an arbitrary
   choice of square roots, and compute the numerical rank of the 6 x N matrix of
   Taylor coefficients.  At a generic point this rank equals the complex
   dimension of the span of the six restricted forms (Wronskian theory), and
   sign changes of square roots only flip columns.
"""
from sage.all__sagemath_singular import *  # noqa: F401,F403

# A. recurrence ---------------------------------------------------------------
# Symbolic check with SymPy: for arbitrary functions g(x), N(x) and D = d/dx,
# D^k(N/sqrt g) == N_k / (2^k g^k sqrt g) with N_0 = N and
# N_{k+1} = 2 g D(N_k) - (2k+1) D(g) N_k.
import sympy as sp
xs = sp.symbols("x")
gf, Nf = sp.Function("g")(xs), sp.Function("N")(xs)
ok = True
Nk = Nf
for k in range(6):
    lhs = sp.diff(Nf / sp.sqrt(gf), xs, k)
    rhs = Nk / (2**k * gf**k * sp.sqrt(gf))
    ok = ok and sp.simplify(lhs - rhs) == 0
    Nk = sp.expand(2 * gf * sp.diff(Nk, xs) - (2 * k + 1) * sp.diff(gf, xs) * Nk)
print("A. D^k(N/sqrt g) = N_k/(2^k g^k sqrt g) for k = 0..5 (SymPy):", ok)

# B. power-series rank ----------------------------------------------------------
CF = ComplexField(400)
PS = PowerSeriesRing(CF, "s", default_prec=12)
s = PS.gen()
R2 = PolynomialRing(QQ, ("r", "t"))
r, t = R2.gens()
idx = (-1, 0, 1)


def series_rank(F, r0, prec=9):
    F_t = F.derivative(t)
    xx = PolynomialRing(CF, "x").gen()
    roots = F(r0, xx).roots(multiplicities=False)
    t0 = roots[0]
    T = PS(t0).add_bigoh(prec)
    for _ in range(6):                     # Newton on power series
        T = T - F(r0 + s, T) / F_t(r0 + s, T)
        T = T.add_bigoh(prec)
    phis = []
    for i in idx:                          # rows: X = r + i t, Y^2 = prod_j (X + j)
        X = r0 + s + i * T
        g = prod(X + j for j in idx)
        phis.append(X.derivative() / g.sqrt())
    for j in idx:                          # columns: X = (r + j)/t, Y = sqrt(t prod_i L)/t^2
        X = (r0 + s + j) / T
        g = T * prod(r0 + s + i * T + j for i in idx)
        phis.append(X.derivative() * T ** 2 / g.sqrt())
    cols = prec - 3
    M = matrix(CF, [[phi[n] for n in range(cols)] for phi in phis])
    sv = sorted([abs(x) for x in M.change_ring(CDF).SVD()[1].diagonal()], reverse=True) \
        if False else None
    # numerical rank by Gaussian elimination with a relative threshold
    Mn = M.change_ring(CF)
    rank = 0
    A = [list(row) for row in Mn]
    ncol = len(A[0])
    scale = max(abs(x) for row in A for x in row)
    used = [False] * len(A)
    pivots = []
    for c in range(ncol):
        best, bi = 0, None
        for i in range(len(A)):
            if not used[i] and abs(A[i][c]) > best:
                best, bi = abs(A[i][c]), i
        if bi is None or best < scale * CF(10) ** (-80):
            pivots.append(float(best) if bi is not None else 0.0)
            continue
        used[bi] = True
        rank += 1
        pivots.append(float(best))
        for i in range(len(A)):
            if i != bi:
                f = A[i][c] / A[bi][c]
                A[i] = [x - f * y for x, y in zip(A[i], A[bi])]
    return rank, pivots


curves = [
    ("J0", 3 * r**4 - 6 * r**2 * (t**2 + 1) - (t**2 - 1)**2, 4),
    ("J1", 5 * r**4 - 2 * r**2 * (t**2 + 1) + (t**2 - 1)**2, 4),
    ("cubic A", r**3 - r * t**2 + 3 * r * t - t**2 - r - t, 6),
    ("cubic B", r**3 - r * t**2 - r + 2 * t, 6),
    ("random cubic", r**3 + 2 * r**2 * t - 3 * t**3 + 5 * r * t - 7 * t + 11, 6),
]
allok = True
for name, F, expected in curves:
    ranks = []
    for r0 in (CF(0.3711, 0.2213), CF(-1.137, 0.581)):
        rk, piv = series_rank(F, r0)
        ranks.append(rk)
    print("B.", name, ": numerical ranks of the Taylor matrix at two points", ranks, " expected", expected)
    allok = allok and all(x == expected for x in ranks)
print("all as expected:", allok)
