#!/usr/bin/env python3
"""Referee: the uniform small-prime table of PART3 §1 against the actual first-descent test.

For every placed coprime odd pair of norm <= N (default 300), compare
  * the dyadic test (unit forced or not) with: adjacent a = +-1 mod 8, unit delta_b;
    endpoints a, b = +-1 mod 8, eps = [a != b mod 8];
  * the test at p = 3, 5, 7 alone (pointwise evaluator of part3_sieve.py, all discs) with the
    stated criteria.
"""

import sys
from math import gcd

from part2_descent import dyadic_unit
from part3_sieve import Pointwise, dvalues_any, kind_indices, passes_point, placed_pairs


def sq(x, p):
    return any((y * y - x) % p == 0 for y in range(p))


def delta(k):
    return (-1) ** ((k - 1) // 2)


def criterion(pl, a, b, p):
    if p == 3:
        return a % 3 != 0 and b % 3 != 0
    if pl == "adjacent":
        D0, D1 = 2 * b * b - a * a, 2 * a * a - b * b
        if p == 5:
            return sq(D0, 5) or sq(D1, 5)
        if p == 7:
            for (u, v) in ((a, b), (b, a)):
                if sq(2 * v * v - u * u, 7) and all(sq((u + r * v) * delta(v) * (1 + r), 7) for r in (3, 4)):
                    return True
            return False
    else:
        eps = int(a % 8 != b % 8)
        if p == 5:
            return all(sq((a + r * b) * (1 + r) * pow(r, eps, 5), 5) for r in (2, 3))
        if p == 7:
            return sq((a * a + b * b) // 2, 7)
    raise ValueError


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    PW = {p: Pointwise(p) for p in (3, 5, 7)}
    D = {p: dvalues_any(p) for p in (3, 5, 7)}
    n = bad_dy = bad = 0
    for (pl, a, b) in placed_pairs(N):
        kind, i1, i2, A0, B0 = kind_indices(pl, a, b)
        unit = dyadic_unit(kind, A0, B0)
        if pl == "adjacent":
            want = delta(b) if a % 8 in (1, 7) else None
        else:
            want = int(a % 8 != b % 8) if a % 8 in (1, 7) and b % 8 in (1, 7) else None
        if unit != want:
            bad_dy += 1
        if unit is None:
            continue
        for p in (3, 5, 7):
            n += 1
            if passes_point(PW[p], kind, i1, i2, unit, D[p]) != criterion(pl, a, b, p):
                bad += 1
                if bad <= 10:
                    print("mismatch", pl, a, b, p)
    print(f"norm <= {N}: dyadic rule mismatches {bad_dy}; criteria at 3, 5, 7 compared on {n} (pair, prime) cases, mismatches {bad}")


if __name__ == "__main__":
    main()
