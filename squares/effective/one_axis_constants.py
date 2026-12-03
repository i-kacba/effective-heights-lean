#!/usr/bin/env python3
"""Exact scalar checks for the one-axis depth and spectral bounds."""

from fractions import Fraction as Q
from math import comb


def multiply(*factors):
    coefficients = [Q(1)]
    for intercept, slope in factors:
        result = [Q(0)] * (len(coefficients) + 1)
        for i, coefficient in enumerate(coefficients):
            result[i] += coefficient * intercept
            result[i + 1] += coefficient * slope
        coefficients = result
    return coefficients


def main():
    limit = Q(1, 18)
    inverse_center = Q(1, 2**18)
    assert 4 * (2 - inverse_center) * (1 - inverse_center)**2 > Q(79, 10)
    assert 2**149 < Q(79, 10)**50
    assert 6**200 < 2**517

    u = (Q(13, 75), Q(149, 600))
    h = (Q(1), Q(1, 2))
    b = (Q(6, 25), Q(257, 2400))
    v = (2 - u[0] - h[0], -u[1] - h[1])
    for t in (0, limit):
        x, y, z = [a + m * t for a, m in (u, v, h)]
        assert x < y < z

    positive = multiply(u, v, h)
    negative = multiply(b, b, (1 + b[0], b[1]))
    power = [(a - 2 * c) * limit**j for j, (a, c) in enumerate(zip(positive, negative))]
    bernstein = [sum(power[j] * Q(comb(i, j), comb(3, j)) for j in range(i + 1))
                 for i in range(4)]
    assert min(bernstein) > 0
    print("depth Bernstein coefficients:", *(str(q) for q in bernstein))

    u0, h0, b0, shift = Q(7, 30), Q(37, 36), Q(4, 25), Q(1, 10)
    assert Q(1, 8) + Q(1, 40) + Q(257, 2400)*limit < b0
    v0 = 2 - u0 - h0
    assert shift < u0 < v0 < h0
    row_test = sum(b0 / (x - shift + b0) for x in (u0, v0, h0))
    assert row_test < 1
    print("shifted spectral inequality:", row_test, "< 1")

    floors = [Q(23, 100), Q(3, 10), Q(7, 20), Q(2, 5)]
    assert Q(1, 8) + Q(257, 2400) * limit < Q(131, 1000)
    for lower, target in zip(floors, floors[1:]):
        pair_cap = Q(131, 1000) + target / 2
        v = 2 - h0
        assert lower < v < h0 and 2 - lower > h0 and 2 + lower - 2*h0 < lower
        test = sum(pair_cap / (x + pair_cap) for x in (lower, v, h0))
        assert test < 1
        print("two-axis bootstrap:", lower, target, test, "< 1")
    assert 4 * (h0 / floors[-1])**2 < 27


if __name__ == "__main__":
    main()
