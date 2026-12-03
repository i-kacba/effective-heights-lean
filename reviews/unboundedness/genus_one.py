"""Referee replay of the two genus-one 'no positive point' arguments (packet-rank2, section 2).

Checks every displayed substitution symbolically and maps the finitely many rational points of the
rank-zero elliptic models back to the parameter t.  Run: python genus_one.py  (needs sympy)
"""
from sympy import symbols, expand, factor, simplify, Rational, solve, sqrt, Poly, cancel, together

a, b, c, q, t, z, x, W, U, Y, r, v, p, s = symbols("a b c q t z x W U Y r v p s")

def zero(e, msg):
    e = simplify(expand(e))
    assert e == 0, (msg, e)
    print("ok:", msg)

# ---- (-2,-1,1) quintic -------------------------------------------------------------------
f = (a**5 + 2*a**4*b - 2*a**4*c + 3*a**3*b**2 - 4*a**3*b*c + a**3*c**2 + 2*a**2*b**3 - 6*a**2*b**2*c
     + 3*a**2*b*c**2 - a**2*c**3 + a*b**4 - 4*a*b**3*c + 3*a*b**2*c**2 - 2*a*b*c**3 + 2*a*c**4
     - 2*b**4*c + 2*b**3*c**2 + b*c**4 - c**5)
zero(f.subs(c, a) + a*b**4, "f(a,b,a) = -a b^4")
g = expand(f.subs({c: 1, a: 1 + q, b: t*q}))
assert all(g.coeff(q, k) == 0 for k in range(3))
quad = Poly(cancel(g/q**3), q)
assert quad.degree() == 2
A2, A1, A0 = quad.all_coeffs()
disc = factor(A1**2 - 4*A2*A0)
print("   discriminant in t:", disc)
zero(disc - (t**2 - 3*t - 3)*(t**2 + t + 1)**3, "discriminant = (t^2-3t-3)(t^2+t+1)^3")
# z^2 = (t^2-3t-3)(t^2+t+1), x = z + t^2 - t - 3, W = 2 x t - x - 6
zsq = (t**2 - 3*t - 3)*(t**2 + t + 1)
xx = z + t**2 - t - 3
WW = 2*xx*t - xx - 6
e = expand(WW**2 - (2*xx**3 + 13*xx**2 + 36*xx + 36))
e = expand(e.subs(z**3, z*zsq).subs(z**2, zsq))
# reduce remaining powers of z
e = Poly(e, z)
red = 0
for (k,), co in e.terms():
    red += co * (zsq**(k//2)) * (z if k % 2 else 1)
zero(red, "W^2 = 2x^3+13x^2+36x+36 on z^2 = (t^2-3t-3)(t^2+t+1)")
zero(((4*Y + 2*U)**2 - (2*(2*U - 2)**3 + 13*(2*U - 2)**2 + 36*(2*U - 2) + 36))
     - 16*(Y**2 + U*Y - U**3 - U), "(x,W) = (2U-2, 4Y+2U) gives 16(Y^2+UY-U^3-U)")
# the four rational points of Y^2+UY=U^3+U (rank 0, torsion Z/4 by PARI ellrank/elltors):
# O, (0,0), (1,1), (1,-2).  Map back: x = 2U-2, W = 4Y+2U, t = (W+x+6)/(2x) when x != 0.
for (u0, y0) in [(0, 0), (1, 1), (1, -2)]:
    assert y0**2 + u0*y0 - u0**3 - u0 == 0
    x0, W0 = 2*u0 - 2, 4*y0 + 2*u0
    if x0 == 0:
        print("   point", (u0, y0), "-> x = 0: W = 2xt - x - 6 = -6 forces W0 = -6:", W0 == -6)
        continue
    t0 = Rational(W0 + x0 + 6, 2*x0)
    z0 = x0 - (t0**2 - t0 - 3)
    print("   point", (u0, y0), "-> t =", t0, " z^2 check:", z0**2 == zsq.subs(t, t0))
    if t0 == -1:
        print("      t=-1: quadratic in q:", factor(quad.as_expr().subs(t, -1)))

# ---- residual (-2,1,1) quartic -----------------------------------------------------------
F = a**4 - a**3*b - a**3*c + 2*a**2*b*c - a*b**3 - a*b**2*c - a*b*c**2 - a*c**3 + b**4 + b**2*c**2 + c**4
# s = b+c, x = a/s, p = bc/s^2:  F / s^4 = 3p^2 + 2(x-1)(x+2)p + (x-1)^2(x^2+x+1)
G = 3*p**2 + 2*(x - 1)*(x + 2)*p + (x - 1)**2*(x**2 + x + 1)
# substitute b, c as roots of T^2 - s T + p s^2: use symmetric reduction
Fsym = expand(F.subs(a, x*s))
# express in e1=b+c=s, e2=bc=p s^2 by eliminating via b = s - c and c^2 = s c - p s^2
Fbc = expand(Fsym.subs(b, s - c))
Pc = Poly(Fbc, c)
red = 0
for (k,), co in Pc.terms():
    # reduce c^k modulo c^2 - s c + p s^2
    red += co * c**k
from sympy import rem
red = rem(expand(red), c**2 - s*c + p*s**2, c)
zero(expand(red - s**4*G), "F = s^4 [3p^2 + 2(x-1)(x+2)p + (x-1)^2(x^2+x+1)]")
tt = symbols("tt")
xt = (tt**2 - 1)/(tt**2 + 2)
pt = 3*(tt**2 - tt + 1)/(tt**2 + 2)**2
zero(together(G.subs({x: xt, p: pt})), "x=(t^2-1)/(t^2+2), p=3(t^2-t+1)/(t^2+2)^2 parametrises the conic in (x,p)")
# t = (3p/(x-1) + x + 2)/(1-x) recovers tt
zero(together((3*pt/(xt - 1) + xt + 2)/(1 - xt) - tt), "inverse t = (3p/(x-1)+x+2)/(1-x)")
# z = (t^2+2)(b-c)/s with (b-c)^2/s^2 = 1 - 4p
zero(together((tt**2 + 2)**2*(1 - 4*pt) - (tt**4 - 8*tt**2 + 12*tt - 8)), "z^2 = t^4 - 8t^2 + 12t - 8")
rr = 1/(tt - 2)
quart = tt**4 - 8*tt**2 + 12*tt - 8
zero(together(quart*rr**4 - (12*rr**3 + 16*rr**2 + 8*rr + 1)), "v = z r^2, r = 1/(t-2): v^2 = 12r^3+16r^2+8r+1")
Z, V = symbols("Z V")
zero(expand(((3*V - 1)/2)**2 + (3*V - 1)/2 - (Z**3 + Z**2 + Z - 1)).subs(Z, 3*r + 1)
     - Rational(9, 4)*(V**2 - (12*r**3 + 16*r**2 + 8*r + 1)), "Z=3r+1, Y=(3v-1)/2 gives Y^2+Y=Z^3+Z^2+Z-1")
# rational points of Y^2+Y=Z^3+Z^2+Z-1 (rank 0, torsion Z/3): O, (1,1), (1,-2) -> r = 0
for (z0, y0) in [(1, 1), (1, -2)]:
    assert y0**2 + y0 - (z0**3 + z0**2 + z0 - 1) == 0
    print("   point", (z0, y0), "-> r =", Rational(z0 - 1, 3))
print("all genus-one replays passed")
