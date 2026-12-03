#!/usr/bin/env python3
"""Verify the explicit constants and the local 22 valuation record."""

from fractions import Fraction as F
from itertools import combinations
from math import prod


def exp_lower(x):
    term = total = F(1)
    for k in range(1, 220):
        term *= F(x, k)
        total += term
    return total


def check_constants():
    gamma = F(7, 6)
    assert 4 < 3 * gamma**2
    assert exp_lower(F(63, 5)) > 8 * gamma * 31000
    assert F(74, 10000) * 31000 > 18 * F(63, 5)
    assert F(74, 10000) > F(18, 31000)

    q = 10**7
    bounds = (
        (4 * (gamma * q)**2, 35),
        (gamma * q, 17),
        (112 * q, 21),
        (9 * (2 * gamma * q)**6, 105),
        (8 * gamma * q, 19),
        (32 * gamma * q, 20),
    )
    assert all(value < exp_lower(bound) for value, bound in bounds)
    numerator = F("48.395") + sum(
        weight * bound for weight, (_, bound) in zip(
            (1080, 120, 180, 3240, 360, 20), bounds, strict=True
        )
    )
    mu_floor = F(74, 1000)
    q_limit = 5_300_000
    assert 6090 + numerator / mu_floor < q_limit
    assert F(22280, q_limit) / mu_floor < 1
    print("Both ratio cutoffs certified by rational exponential lower bounds.")


P = 29


def valuation(a):
    assert a
    n = 0
    while a % P == 0:
        n += 1
        a //= P
    return n


def check_22(n):
    t = P ** (3 * n)
    rows = (t, t * (1 + P**n), 1)
    cols = (0, -t * P ** (2 * n), -1)
    cell = [[a - b for b in cols] for a in rows]
    assert len({x for row in cell for x in row}) == 9
    assert [[valuation(x) for x in row] for row in cell] == [
        [3 * n, 3 * n, 0],
        [3 * n, 3 * n, 0],
        [0, 0, 0],
    ]
    s1 = sum(rows) - sum(cols)
    s2 = sum(a * b for a, b in combinations(rows, 2)) - sum(
        a * b for a, b in combinations(cols, 2)
    )
    s3 = prod(rows) - prod(cols)
    b = 16 * (s2**2 - 4 * s1 * s3)
    assert valuation(b) == 6 * n and b // t**2 % P == -64 % P
    ordinate = []
    for i, row in enumerate(cell):
        ordinate.append([])
        for j, value in enumerate(row):
            arms = [cell[i][k] for k in range(3) if k != j]
            legs = [cell[k][j] for k in range(3) if k != i]
            y = 4 * (prod(arms) + prod(legs) - s1 * value)
            assert y*y - b == 64 * prod(arms + legs)
            ordinate[i].append(F(y, t))
    for i in range(2):
        for j in range(2):
            assert ordinate[i][j].numerator % P == 0
    assert valuation((ordinate[0][1] - ordinate[0][0]).numerator) == 2 * n
    assert valuation((ordinate[1][0] - ordinate[0][0]).numerator) == n
    assert ordinate[0][2].denominator == 1
    assert ordinate[0][2].numerator % P == -8 % P


def add(a, b):
    if a is None:
        return b
    if b is None:
        return a
    x, y = a
    u, v = b
    if x == u:
        if (y + v) % P == 0:
            return None
        slope = 3 * x*x * pow(2 * y, -1, P) % P
    else:
        slope = (v - y) * pow(u - x, -1, P) % P
    new_x = (slope*slope - x - u) % P
    return new_x, (slope * (x - new_x) - y) % P


if __name__ == "__main__":
    check_constants()
    for exponent in (1, 2, 5):
        check_22(exponent)
    outside = (17, 21)
    assert (outside[1]**2 - outside[0]**3 + 64) % P == 0
    orbit = [None]
    for _ in range(15):
        orbit.append(add(orbit[-1], outside))
    assert orbit[-1] is None and None not in orbit[1:15]
    assert orbit[12] == (26, 24)
    print("The 22 record has axial depths n, 2n and an outside reduction of order 15.")
