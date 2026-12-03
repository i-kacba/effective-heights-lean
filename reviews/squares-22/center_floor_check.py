#!/usr/bin/env python3
"""Independent check of the small-centre floor used for L > 12 (PART2, section 2).

For every centre root e <= LIMIT the set Off(e) of positive d with e^2 - d and e^2 + d both
positive squares is computed from the factorisation of e in the Gaussian integers
(NOT from Euclid's parametrisation of Pythagorean triples, which the report uses).
A magic square of nine distinct positive squares with centre e^2 is exactly a pair S < D in Off(e)
with D + S and D - S in Off(e) and D != 2S.

Controls: (i) the board test finds the planted configuration in a synthetic offset set;
(ii) for e = 425 (the board with seven squares) the offsets 138600 and 97104 are found and 41496 is not;
(iii) additive triples a + b = c inside Off(e) (seven squares in an "hourglass") are counted.

Run:  nice -n 19 python3 -B reviews/squares-22/center_floor_check.py [--limit N]
"""

from argparse import ArgumentParser
from math import isqrt


def smallest_prime_factors(limit):
    spf = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if spf[p] == p:
            for q in range(p * p, limit + 1, p):
                if spf[q] == q:
                    spf[q] = p
    return spf


def gaussian_prime(p):
    """(x, y) with x^2 + y^2 = p for a prime p = 1 mod 4."""
    for x in range(1, isqrt(p) + 1):
        y2 = p - x * x
        y = isqrt(y2)
        if y * y == y2:
            return x, y
    raise AssertionError(p)


def gmul(a, b):
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def offsets(e, spf, gprime):
    """All d > 0 with e^2 - d and e^2 + d squares: d = 2XY for X^2 + Y^2 = e^2, X, Y > 0."""
    split = {}
    rest = 1
    n = e
    while n > 1:
        p = spf[n]
        k = 0
        while n % p == 0:
            n //= p
            k += 1
        if p % 4 == 1:
            split[p] = k
        else:
            rest *= p ** k
    zs = [(rest, 0)]
    for p, k in split.items():
        pi = gprime[p]
        bar = (pi[0], -pi[1])
        powers_pi = [(1, 0)]
        powers_bar = [(1, 0)]
        for _ in range(2 * k):
            powers_pi.append(gmul(powers_pi[-1], pi))
            powers_bar.append(gmul(powers_bar[-1], bar))
        zs = [gmul(z, gmul(powers_pi[j], powers_bar[2 * k - j])) for z in zs for j in range(2 * k + 1)]
    out = set()
    for x, y in zs:
        assert x * x + y * y == e * e
        if x and y:
            out.add(2 * abs(x * y))
    return out


def board_pairs(off):
    """Pairs (D, S), S < D, D != 2S, with D + S and D - S also offsets; and the number of pairs tested."""
    ordered = sorted(off)
    found, tested, triples = [], 0, 0
    for i, d in enumerate(ordered):
        for s in ordered[:i]:
            if d - s in off:
                triples += 1
            if d == 2 * s:
                continue
            tested += 1
            if d + s in off and d - s in off:
                found.append((d, s))
    return found, tested, triples


def main():
    parser = ArgumentParser()
    parser.add_argument("--limit", type=int, default=2 ** 18)
    args = parser.parse_args()
    limit = args.limit
    spf = smallest_prime_factors(limit)
    gprime = {p: gaussian_prime(p) for p in range(5, limit + 1, 4) if spf[p] == p}
    centres = pairs = tested = triples = 0
    boards = []
    largest = (0, 0)
    assert board_pairs({5, 7, 12, 19})[0] == [(12, 7)]          # planted: S = 7, D = 12, D - S = 5, D + S = 19
    assert board_pairs({1, 3, 4})[0] == [] and board_pairs({1, 3, 4})[2] == 2   # 1 + 3 = 4, seen from both sides
    off425 = offsets(425, spf, gprime)
    control = 138600 in off425 and 97104 in off425 and 41496 not in off425
    for e in range(2, limit + 1):
        off = offsets(e, spf, gprime)
        if not off:
            continue
        centres += 1
        pairs += len(off)
        for d in off:               # exact re-check of the definition
            lo, hi = e * e - d, e * e + d
            assert lo > 0 and isqrt(lo) ** 2 == lo and isqrt(hi) ** 2 == hi
        if len(off) > largest[1]:
            largest = (e, len(off))
        if len(off) < 3:
            continue
        found, t, tr = board_pairs(off)
        tested += t
        triples += tr
        boards.extend((e, d, s) for d, s in found)
    print("limit on the centre root:", limit)
    print("centres with at least one offset:", centres, "; (centre, offset) pairs:", pairs)
    print("largest offset set:", largest[1], "at e =", largest[0])
    print("step pairs S < D, D != 2S tested:", tested)
    print("pairs (c, a) of offsets with c - a an offset (seven squares in an hourglass):", triples)
    print("controls passed:", control)
    print("boards:", boards)
    assert control
    if boards:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
