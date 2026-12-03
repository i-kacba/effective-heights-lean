#!/usr/bin/env python3
"""Independent check of the pure-block even-quartic case of PART4 section 4 (passagemath), modulo p.

    nice -n 19 python3 part4_even_pure_modp.py > part4_even_pure_modp.out

Same equations as part4_even_pure_direct.py, solved over GF(32003) (evidence, not proof).

No contact conditions: take the even quartic
    F = r^4 + B r^2 t^2 + C r^2 + D t^4 + E t^2 + G      (z = 1, chart with r^4 coefficient 1)
with symbolic coefficients, and require that the three row forms and the three column forms are
each C-dependent on the curve: both 3x3 Wronskians (derivatives 0..2 along D = F_t d_r - F_r d_t,
same recurrence as PART3) vanish modulo F.  Solve for (B,C,D,E,G) and list the components.
Expected (PART4): J0/3, J1/5, and quartics that are not geometrically integral.
"""
import time
from sage.all__sagemath_singular import *  # noqa: F401,F403

t0 = time.time()
R = PolynomialRing(QQ, ["r", "t", "B", "C", "D", "E", "G"],
                   order=TermOrder("lex", 2) + TermOrder("degrevlex", 5))
r, t, B, C, D, E, G = R.gens()
F = r**4 + B * r**2 * t**2 + C * r**2 + D * t**4 + E * t**2 + G
Fr_, Ft_ = F.derivative(r), F.derivative(t)
red = lambda p: p.reduce([F])
Dd = lambda p: red(Ft_ * p.derivative(r) - Fr_ * p.derivative(t))
idx = (-1, 0, 1)
rows = [(prod(r + i * t + j for j in idx), (R(1), R(i))) for i in idx]
cols = [(t * prod(r + i * t + j for i in idx), (t, -(r + j))) for j in idx]


def column(g, dd):
    a, b = dd
    N = red(Ft_ * a - Fr_ * b)
    vals = [N]
    dg = Dd(g)
    for k in range(2):
        N = red(2 * g * Dd(N) - (2 * k + 1) * dg * N)
        vals.append(N)
    return [red(v * g ** (2 - k)) for k, v in enumerate(vals)]


S = PolynomialRing(GF(32003), ["B", "C", "D", "E", "G"])
eqs = []
for name, block in (("rows", rows), ("cols", cols)):
    M = matrix(R, [column(g, dd) for g, dd in block])
    W = red(M.determinant())
    coeffs = {}
    for (er, et, *ec), v in W.dict().items():
        coeffs.setdefault((er, et), {})[tuple(ec)] = v
    eqs += [S(c) for c in coeffs.values()]
    print(name, "Wronskian reduced; equations:", len(coeffs), "time %.1fs" % (time.time() - t0), flush=True)
I = S.ideal(eqs)
J0 = {"B": -2, "C": -2, "D": QQ(-1) / 3, "E": QQ(2) / 3, "G": QQ(-1) / 3}
J1 = {"B": QQ(-2) / 5, "C": QQ(-2) / 5, "D": QQ(1) / 5, "E": QQ(-2) / 5, "G": QQ(1) / 5}
for name, pt in (("J0/3", J0), ("J1/5", J1)):
    vals = [S.base_ring()(pt[str(g)]) for g in S.gens()]
    print(name, "satisfies all equations:", all(e(*vals) == 0 for e in eqs), flush=True)
print("dimension of the solution set:", I.dimension(), flush=True)
for P in I.minimal_associated_primes():
    gens = P.gens()
    dimP = P.dimension()
    desc = {"dimension": dimP, "generators": [str(g) for g in gens][:8]}
    # test a generic point of the component for geometric integrality of F
    if dimP == 0:
        for pt in P.variety():
            vals = [pt[g] for g in S.gens()]
            T = PolynomialRing(S.base_ring(), ("r", "t"))
            rr, tt = T.gens()
            FF = rr**4 + vals[0] * rr**2 * tt**2 + vals[1] * rr**2 + vals[2] * tt**4 + vals[3] * tt**2 + vals[4]
            fac = FF.factor()
            print("  point:", [str(v) for v in vals], " factors over its field:", [(f.degree(), e) for f, e in fac], flush=True)
    else:
        # quadratic form in (r^2, t^2, 1): singular on the component?  then F is reducible
        q = matrix(S.fraction_field(), [[2, S.gens()[0], S.gens()[1]],
                                        [S.gens()[0], 2 * S.gens()[2], S.gens()[3]],
                                        [S.gens()[1], S.gens()[3], 2 * S.gens()[4]]]).determinant()
        num = q.numerator()
        print("  positive-dimensional component", desc, " det(quadratic form) in it:", num in P, flush=True)
print("total time %.1fs" % (time.time() - t0))
