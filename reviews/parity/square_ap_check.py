"""Referee re-implementation of PART2 section 2: exact arithmetic-progression search among the
doubles 2(iA + jB), |i|, |j| <= BOX, on the rank-two curves y^2 = x^3 - n^2 x, n <= 300.

Bases are read from the census file (PARI output). Every pair of distinct abscissae is tested
exactly (Fraction arithmetic, set lookup of the mean); no fixed-point screening.
Usage: python square_ap_check.py census.jsonl [BOX]
"""

import json
import sys
from fractions import Fraction as Q


def add(n, P, R):
    if P is None:
        return R
    if R is None:
        return P
    (x1, y1), (x2, y2) = P, R
    if x1 == x2 and y1 == -y2:
        return None
    lam = (3 * x1 * x1 - n * n) / (2 * y1) if P == R else (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    return x3, lam * (x1 - x3) - y1


def mul(n, P, k):
    if k < 0:
        P, k = (P[0], -P[1]), -k
    R = None
    while k:
        if k & 1:
            R = add(n, R, P)
        P = add(n, P, P)
        k >>= 1
    return R


def is_sq(q):
    from math import isqrt
    return q >= 0 and isqrt(q.numerator) ** 2 == q.numerator and isqrt(q.denominator) ** 2 == q.denominator


def main():
    rows = [json.loads(line) for line in open(sys.argv[1])]
    box = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    total_ap = 0
    for n, _, _, lo, hi, _, basis in rows:
        if n > 300 or (lo, hi) != (2, 2):
            continue
        A, B = (tuple(Q(c) for c in p) for p in basis)
        assert all(y * y == x ** 3 - n * n * x for x, y in (A, B))
        A2, B2 = add(n, A, A), add(n, B, B)
        mA = {i: mul(n, A2, i) for i in range(-box, box + 1)}
        mB = {j: mul(n, B2, j) for j in range(-box, box + 1)}
        xs = set()
        for i in range(-box, box + 1):
            for j in range(-box, box + 1):
                P = add(n, mA[i], mB[j])
                if P is None:
                    continue
                x = P[0]
                assert x > n and is_sq(x) and is_sq(x - n) and is_sq(x + n)
                xs.add(x)
        xl = sorted(xs)
        aps = []
        for a in range(len(xl)):
            for c in range(a + 2, len(xl)):
                m = (xl[a] + xl[c]) / 2
                if m in xs:
                    aps.append((xl[a], m, xl[c]))
        total_ap += len(aps)
        print(f"n={n}: {len(xl)} distinct double abscissae, {len(aps)} arithmetic progressions", flush=True)
    print(f"total arithmetic progressions: {total_ap}")


if __name__ == "__main__":
    main()
