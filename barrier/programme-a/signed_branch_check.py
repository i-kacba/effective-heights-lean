"""Verify the signed mixed-conic derivative identities used in Part III."""

from sympy import diff, expand, symbols


s = symbols("s")
F = 4*s**2 - 7*s + 4
p = 3*s**2 - 4*s + 2
q = 2*s**2 - 4*s + 3
Z = 4*(1-s)**3*(s**2-s+1)

assert expand(p**2-s**3*F-Z) == 0
assert expand(F-s*q**2-Z) == 0
assert expand(2*s*F*diff(p,s)-(3*F+s*diff(F,s))*p
              +12*(1-s)**2*(s**2-2*s+2)) == 0
assert expand(2*s*F*diff(q,s)+(F-s*diff(F,s))*q
              -12*(1-s)**2*(2*s**2-2*s+1)) == 0
print("signed conic derivative and ordinate branch identities verified")
