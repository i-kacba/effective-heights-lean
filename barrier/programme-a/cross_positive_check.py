"""Verify the rational functions and branch data for positive-discriminant crosses."""

from sympy import Rational, cancel, discriminant, expand, fraction, symbols


t, z = symbols("t z")
q = t**2 - t + 1
h = t**2 + 3*t + 5
c = 9*t**2 + 14*t + 9
shapes = {
    "C": (t + 1, t, 1),
    "D": (2*t - 1, 1 - t**2, q),
    "E": (t**3 + 1, 2*t, t**3 - 1),
}
invariants = {
    "C": (t/c, (t + 1)**3/(t**2*c), t*(t + 1)**3/c),
    "D": ((1 - t)*(t + 1)**3/((2*t - 1)**2*h),
          (2*t - 1)/((t - 1)**2*h),
          (1 - t)*(t + 1)**3*(2*t - 1)/(q**3*h)),
    "E": (2*t**3*(t**3 - 1)/(t**3 + 1)**2,
          (t**6 - 1)/4,
          2*t**3*(t**3 + 1)/(t**3 - 1)**2),
}
for name, (a, b, d) in shapes.items():
    delta = (a**3 - b**3 - d**3)**2 - 4*b**3*d**3
    for product, invariant in zip((b*d, a*d, a*b), invariants[name]):
        assert cancel(product**3/delta - invariant) == 0

c_pos, c_neg, _ = invariants["C"]
d_neg, _, d_pos = invariants["D"]
assert cancel(1 + 4*c_neg - (3*t**2 + 3*t + 2)**2/(t**2*c)) == 0
assert cancel(1 + 4*d_neg - 9*q/((2*t - 1)**2*h)) == 0
assert cancel(1 + 4*d_pos - (t**4 + t**2 - 6*t + 1)**2/(q**3*h)) == 0

for name, function, expected in (
    ("C pos", c_pos, -(4*z + 1)*(32*z - 1)),
    ("C neg", c_neg, -432*z**2*(4*z + 1)**2*(54*z + 1)),
    ("D pos", d_pos, 99179645184*z**4*(4*z + 1)**4*(297*z**2 - 54*z + 1)),
    ("D neg", d_neg, -19683*z**2*(4*z + 1)*(297*z**2 + 136*z + 16)),
):
    p, denominator = fraction(cancel(function))
    actual = discriminant(p - z*denominator, t)
    assert expand(actual - expected) == 0
    print(f"{name}: discriminant {expected}")

p, denominator = fraction(cancel(c_neg))
for value, expected in (
    (Rational(-1, 4), (3*t**2 + 3*t + 2)**2/4),
    (Rational(-1, 54), (t + 3)**2*(9*t**2 + 14*t + 6)/54),
):
    assert expand(p - value*denominator - expected) == 0

p, denominator = fraction(cancel(d_neg))
assert expand(p + denominator/4 - 9*q/4) == 0
