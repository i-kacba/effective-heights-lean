"""Rational upper bounds for the packet application of Viada's Proposition 5.1."""

from fractions import Fraction

DEGREE = 162
CURVE_CONSTANT = 6  # 4 + log(432)/4 < 6
AMBIENT_BEZOUT = 64  # C_0(3, 25, 26) < 52 + 12
PACKET_BEZOUT = 28  # C_0(2, 1, 26) < 3 + 24.5
CHOW_HEIGHT = DEGREE * (12 * CURVE_CONSTANT + 13 * 4 + AMBIENT_BEZOUT)

c3 = 3**3 * 6 * (2 * 12**2)**2
c1 = 3 * 2 * c3
translate_degree = c3 * 3**2
translate_constant = c1 * CURVE_CONSTANT * 3**2
# pi > 3 and sqrt(3) < 2 replace pi^3/2 and 3^(11/2) respectively.
translate_height = c1 * 16 * 3**2 * 2**8 * (2 * 6**6) * 486 / Fraction(27, 2)
t = max(1, (2 * translate_height * DEGREE)**2)
height_bound = 2 * t * (
    DEGREE * translate_constant + translate_degree * (CHOW_HEIGHT + PACKET_BEZOUT * DEGREE)
) + 2 * 3 * CURVE_CONSTANT

assert isinstance(height_bound, Fraction)
assert height_bound < 2 * 10**56
print('Chow height upper bound:', CHOW_HEIGHT)
print('Packet rank-one height upper bound:', height_bound)
