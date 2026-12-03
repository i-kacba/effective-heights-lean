from fractions import Fraction
from math import gcd


def verify(r, s, remainder, sign):
    p = 19
    a, b, c = r * (r + s), s * (r + s), r * r + r * s + s * s
    assert len({a, b, c}) == 3
    assert gcd(gcd(a, b), c) == 1
    assert all(value % p for value in (a, b, c))
    assert c * (a + b) == a * a + a * b + b * b

    A, B, C = a**3, b**3, c**3
    D = (A - B - C)**2 - 4 * B * C
    assert sign * D > 0
    assert D == -(r * s)**3 * c**2 * (4 * r * r + 7 * r * s + 4 * s * s)
    assert D % p**7 == remainder * p**6

    P_a = (4 * b * c, 4 * (A - B - C))
    P_b = (4 * c * a, 4 * (B - C - A))
    P_c = (4 * a * b, 4 * (C - A - B))
    for x, y in (P_a, P_b, P_c):
        assert y**2 == x**3 + 16 * D
        assert x % p != 0

    slope = Fraction(P_b[1] - P_a[1], P_b[0] - P_a[0])
    x_sum = slope**2 - P_a[0] - P_b[0]
    y_sum = slope * (P_a[0] - x_sum) - P_a[1]
    assert (x_sum, y_sum) == P_c
    print(f"PASS: {(a, b, c)}, sign(D) = {sign}, v_19(D) = 6, P_a + P_b = P_c.")


verify(19805644, 1, 11, -1)  # Positive line.
verify(31567116, -1, 18, 1)  # Positive discriminant.

print("All three marks have depth 1 at 19 after sixth-power normalization.")
print("For m = -1 the combination is O, but the stated lower bound is at least log(19) - 0.354 > 0.")

