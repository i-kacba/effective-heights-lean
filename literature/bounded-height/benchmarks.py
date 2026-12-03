"""Reproduce the scale estimates for (1) on y² = x³ + 1 and check example matrices."""

from fractions import Fraction
from math import factorial, log, log10, pi


def log_bound(n, m, s, dimension, degree):
    """Return log10 of (1) with illustrative Chow height equal to degree."""
    curve_constant = 4 + log(432) / 4
    c3 = 3**n * factorial(n) * (2 * 12**(n - 1))**s
    c1 = n * (n - s + 1) * c3
    c2 = m**3 * factorial(2 * m)**4 / 2**(4 * m - 5)
    ball_volume_product = pi**n / (factorial(n - s) * factorial(s))
    c4 = (
        c1 * c2 * n**2 * s * 2**(n + 2)
        * (2 * (2 * n)**(2 * n))**(2 / m)
        / ball_volume_product
    )
    degree_factor = c3 * 3**s
    height_factor = c1 * curve_constant * 3**s
    absorption_factor = c4 * 3**(n / 2 + s + 2)
    bezout = (
        sum(1 / (2 * (i + j + 1)) for i in range(dimension + 1)
            for j in range(n - s + 1))
        + (3**n - 1 - (dimension + n - s) / 2) * log(2)
    )
    log_t = max(0, log10(2 * absorption_factor * degree) / (n / (m * s) - 1))
    main = 2 * degree * (height_factor + degree_factor * (1 + bezout))
    correction = 2 * n * curve_constant * 10**(-log_t)
    return log_t + log10(main + correction)


def packet_ratio(a):
    c = Fraction(a * a + a + 1, a + 1)
    discriminant = (a**3 - 1 - c**3)**2 - 4 * c**3
    return a**3 / discriminant


def main():
    situations = [
        (3, 1, 2, 2, 162),
        (9, 1, 6, 4, 10**4),
        (9, 1, 6, 4, 10**6),
        (9, 1, 6, 4, 10**9),
        (9, 1, 6, 4, 3**4 * 472392),
        (9, 1, 8, 4, 10**6),
        (9, 2, 4, 4, 10**6),
    ]
    for n, m, s, dimension, degree in situations:
        logarithm = log_bound(n, m, s, dimension, degree)
        print(f"N={n}, m={m}, s={s}, degree={degree}: log10(bound) = {logarithm:.2f}")

    matrices = {
        4: ((-4, -4, 8), (-4, 2, 2), (8, 2, -10)),
        5: ((-4, -4, 8), (-4, -3, 7), (8, 7, -15)),
        6: ((-4, -4, 8), (-3, -3, 6), (7, 7, -14)),
    }
    for rank, matrix in matrices.items():
        assert all(sum(row) == 0 for row in matrix)
        assert all(sum(column) == 0 for column in zip(*matrix))
        assert len({abs(exponent) for row in matrix for exponent in row}) == rank
    assert packet_ratio(1) != packet_ratio(2)
    print("Exponent-matrix checks and packet nonconstancy check passed.")


if __name__ == "__main__":
    main()
