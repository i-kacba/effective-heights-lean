#!/usr/bin/env python3
"""Check small factor certificates by whole multiplication maps and Frobenius."""

import ast
import csv
from collections import Counter
from pathlib import Path

from flint import nmod_poly

from two_support_descent import squared_coordinates

HERE = Path(__file__).resolve().parent


def check(filename, column, sample):
    with (HERE / filename).open(newline="", encoding="ascii") as file:
        rows = {ast.literal_eval(row["profile"]): row for row in csv.DictReader(file)}
    for profile in sample:
        row = rows[profile]
        middle_is_zero = profile[1] == 0
        a, b = (profile[0], profile[2]) if middle_is_zero else (profile[2], profile[1])
        degree = int(row["degree_in_d"])
        candidates = set(range(degree + 1))
        for p, r, degrees in ast.literal_eval(row["split_reduction_degree_certificates"]):
            assert (r * r - (-1 if middle_is_zero else 2)) % p == 0
            A, B = squared_coordinates(a, p, column)
            C, D = squared_coordinates(b, p, column)
            f = B * C + r * A * D
            assert f.degree() == degree and f.gcd(f.derivative()).degree() == 0
            remaining = f
            x = nmod_poly([0, 1], p)
            power = x
            counts = Counter(degrees)
            for k in range(1, max(degrees) + 1):
                power = power.pow_mod(p, f)
                block = remaining.gcd(power - x)
                assert block.degree() == counts[k] * k, (profile, p, r, k)
                remaining //= block
            assert remaining.degree() == 0
            sums = {0}
            for k in degrees:
                sums |= {s + k for s in sums}
            candidates &= sums
        assert candidates == {0, degree}
        print(profile, "column", column, "degree", degree, "verified")


if __name__ == "__main__":
    check("part7-shifted.csv", -1, [(0, 5, 1), (0, 5, 7), (0, 13, 7), (1, 0, 41)])
    check("part7-middle-adjacent.csv", 0, [(0, 5, 1), (0, 5, 7), (0, 13, 7)])
