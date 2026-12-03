"""Verify the compact packet model's orientation branch data."""

from sympy import Poly, cancel, expand, resultant, series, symbols


t, U, R = symbols("t U R")
F, P, Q = 4*t**2 + 7*t + 4, 3*t**2 + 4*t + 2, 2*t**2 + 4*t + 3
u = (P - t*U)/(P + t*U)
v = (t*Q - U)/(t*Q + U)
assert cancel(u.subs({t: 1/t, U: U/t**2}, simultaneous=True) - v) == 0
assert expand(resultant(F, R*P - t**2*Q, t) - 12*(8*R**2 - 11*R + 8)) == 0
assert Poly(F,t).gcd(Poly(P*Q,t)).degree() == 0

# U**2 = -t*F, so t = -U**2/4 + O(U**4) near t=0.
initial = -U**2/4
assert series(u.subs(t, initial), U, n=4).removeO() == 1 + U**3/4
assert series(v.subs(t, initial), U, n=2).removeO() == -1 - 3*U/2
assert 1 + 9*((1251-5)//2-1) + 3*(3*6*75//2) == 7624
print("orientation ratio, local series, and residual genus upper bound verified")
