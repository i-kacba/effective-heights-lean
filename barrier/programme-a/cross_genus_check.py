"""Reproduce the finite and polynomial checks for the A/B shape curves."""

from sympy import Poly, expand, symbols


r, q, v, T = symbols("r q v T")
numerator = r**2 - r + 1
denominator = r**3 * (r**2 - r + 4)
cross_q_numerator = q * (q + 2)**3
cross_q_denominator = (q - 1)**3 * (q + 3)

assert expand(
    4 * cross_q_numerator - cross_q_denominator - 3 * (q**2 + 4*q + 1)**2
) == 0
assert expand(
    v**2 * (v + 3) - T**2 * (T + 3) - (v - T) * (v**2 + v*T + T**2 + 3*v + 3*T)
) == 0
quartic = 135 * cross_q_numerator - 64 * cross_q_denominator
assert expand(quartic - (71*q**4 + 810*q**3 + 2004*q**2 + 568*q + 192)) == 0
bb_quartic = 81 * cross_q_numerator - 8 * cross_q_denominator

for name, polynomial, variable, prime in (
    ("f = 8/81", 81 * numerator - 8 * denominator, r, 5),
    ("f = 1", denominator - numerator, r, 2),
    ("p = 1/4, c shared with c", quartic, q, 7),
    ("g_c = 8/81, B/B", bb_quartic, q, 5),
):
    over_q = Poly(polynomial, variable)
    reduction = Poly(polynomial, variable, modulus=prime)
    assert reduction.degree() == over_q.degree()
    assert reduction.gcd(reduction.diff()).as_expr() == 1
    print(f"{name}: degree {reduction.degree()}, derivative gcd 1 modulo {prime}")
