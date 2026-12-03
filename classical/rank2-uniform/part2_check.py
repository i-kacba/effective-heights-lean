#!/usr/bin/env python3
"""Replay the local pairing and rectangle checks using exact arithmetic."""

from fractions import Fraction
from itertools import combinations
from math import prod


P = 31


def valuation(number):
    def integral(n):
        order = 0
        while n % P == 0:
            order += 1
            n //= P
        return order

    q = Fraction(number)
    if not q:
        return float("inf")
    return integral(q.numerator) - integral(q.denominator)


def lift_root(value, degree, root, precision):
    modulus = P
    assert (root**degree - value) % modulus == 0
    for _ in range(1, precision):
        error = (value - root**degree) // modulus
        digit = error * pow(degree * root**(degree - 1), -1, P) % P
        root += digit * modulus
        modulus *= P
    assert (root**degree - value) % modulus == 0
    return root


def depth(t):
    return Fraction(max(0, -valuation(t)), 6)


def isogeny_depth(t):
    return depth(-(t + 4)**3 / (27 * t**2))


def formal_integral(y, curve_b):
    # Integrate ((y^2 - B)/64)^(-2/3) / 48 from y = -4.
    # Expand (1 + w)^(-2/3) through w^2, then discard terms of order >= 4
    # in the joint variables y + 4 and B + 48.
    t = y + 4
    delta = curve_b + 48
    integral_w = Fraction(t**3, 3) - 4 * t**2 - delta * t
    integral_w_sq = Fraction(64 * t**3, 3) + 8 * delta * t**2 + delta**2 * t
    return (t - integral_w / 96 + 5 * integral_w_sq / (9 * 64**2)) / 48


def check(n):
    z = P**n
    rows = [1 + 3 * z * i for i in range(3)]
    cols = [-z * j for j in range(3)]
    cells = {(i, j): rows[i] - cols[j] for i in range(3) for j in range(3)}
    s1 = sum(rows) - sum(cols)
    s2 = sum(a * b for a, b in combinations(rows, 2)) - sum(
        a * b for a, b in combinations(cols, 2)
    )
    s3 = prod(rows) - prod(cols)
    curve_b = 16 * (s2**2 - 4 * s1 * s3)

    points = {}
    logs = {}
    for (i, j), value in cells.items():
        arms = [cells[i, k] for k in range(3) if k != j]
        legs = [cells[k, j] for k in range(3) if k != i]
        y = 4 * (prod(arms) + prod(legs) - s1 * value)
        cube = y**2 - curve_b
        assert cube == 64 * prod(arms + legs)
        assert cube % P != 0 and curve_b % P != 0
        assert y % P == -4 % P
        points[i, j] = lift_root(cube, 3, 4, 4 * n + 2), y
        logs[i, j] = formal_integral(y, curve_b)
        assert depth(Fraction(cube, curve_b)) == 0
        assert isogeny_depth(Fraction(cube, curve_b)) == 0

    for ((i, j), (k, l)) in combinations(points, 2):
        if i != k and j != l:
            continue
        x1, y1 = points[i, j]
        x2, y2 = points[k, l]
        assert valuation(x1 - x2) == n
        for sign, expected_depth in ((1, 0), (-1, n)):
            m = Fraction(y1 - sign * y2, x1 - x2)
            t = (m**2 - x1 - x2)**3 / curve_b
            assert depth(t) == expected_depth
            assert isogeny_depth(t) == expected_depth

    def rectangle(i, k, j, l):
        return logs[i, j] - logs[k, j] - logs[i, l] + logs[k, l]

    for i, k in combinations(range(3), 2):
        for j, l in combinations(range(3), 2):
            leading = Fraction(-3 * (i - k) * (j - l), 18) * z**2
            log = rectangle(i, k, j, l)
            assert valuation(log) == 2 * n
            assert valuation(log - leading) >= 3 * n

    log_t = rectangle(0, 1, 0, 1) - rectangle(1, 2, 0, 1)
    assert valuation(log_t + Fraction(z**3, 3)) >= 4 * n
    assert valuation(log_t) == 3 * n


def check_coherent_identity(a, b):
    # Independent check using the ordinate integral on y^2 = x^3 - 48.
    # Work to one digit above the leading mixed term in the Cayley coordinates.
    assert a + b < 4 * min(a, b)
    k = lift_root(-48, 2, 13, a + b + 1)
    f0 = Fraction(-4 + k, -4 - k)

    def local_log(cayley_factor):
        f = f0 * cayley_factor
        y = k * (f + 1) / (f - 1)
        return formal_integral(y, -48)

    u, v = P**a, P**b
    log_h = local_log(1 + u)
    log_v = local_log(1 + v)
    rectangle = local_log((1 + u) * (1 + v)) - log_h - log_v
    assert valuation(log_h) == a and valuation(log_v) == b
    assert valuation(rectangle) == a + b
    assert valuation(rectangle - Fraction(u * v, 54)) > a + b


if __name__ == "__main__":
    for exponent in (1, 2, 4, 9):
        check(exponent)
    for pair in ((1, 1), (1, 2), (2, 3)):
        check_coherent_identity(*pair)
    print("Local pairing depths and rectangle coefficients checked for n = 1, 2, 4, 9.")
    print("Coherent rectangle depth identity checked at three pairs of axial depths.")
