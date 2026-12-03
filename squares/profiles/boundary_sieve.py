#!/usr/bin/env python3
"""Replay the three saturated column tests on all primitive odd pairs."""

import argparse
from collections import Counter
import csv
from functools import cache
from math import gcd, isqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"sector23"))
from part3_discs import entries


def profiles(limit):
    for high in range(3, limit+1, 2):
        for low in range(1, high, 2):
            if gcd(low, high) == 1:
                yield "adjacent", low, high
                yield "adjacent", high, low
                yield "endpoints", low, high


def boundary(placement, a, b):
    # Adjacent: a is the outer coefficient and b is the centre coefficient.
    if placement == "adjacent":
        return 2*b*b-a*a, 2*a*a-b*b
    return (a*a+b*b)//2, (a*a+b*b)//2


def square(n):
    return n >= 0 and isqrt(n)**2 == n


def twist(placement, a, b):
    if placement == "adjacent":
        return (-1)**((b-1)//2) if a % 8 in (1, 7) else None
    if a % 8 not in (1, 7) or b % 8 not in (1, 7):
        return None
    return int(a % 8 != b % 8)


def primes(limit):
    composite = bytearray(limit+1)
    for p in range(2, limit+1):
        if not composite[p]:
            yield p
            if p*p <= limit:
                composite[p*p:limit+1:p] = bytes([1])*((limit-p*p)//p+1)


def residue_sieve(rows, prime_limit, min_prime=2):
    active = [(row, twist(*row)) for row in rows]
    failed = {row: 2 for row, unit in active if unit is None}
    active = [(row, unit) for row, unit in active if unit is not None]
    for p in primes(prime_limit):
        if p == 2 or p < min_prime:
            continue
        squares = bytearray(p)
        for k in range(p):
            squares[k*k % p] = 1
        discs = [0]
        if squares[2]:
            discs.extend((1, p-1))
        if squares[-1]:
            discs.append(None)
        discs.extend(d for d in range(2, p-1) if squares[(1+d) % p] and squares[(1-d) % p])
        roots_two = [(r, 1+r) for r in range(p) if (r*r-2) % p == 0]
        roots_minus_one = [(r, 1+r) for r in range(p) if (r*r+1) % p == 0]
        local = cache(lambda n, d: entries(n, d, p))
        after = []
        for row, unit in active:
            placement, a, b = row
            adjacent = placement == "adjacent"
            roots = roots_two if adjacent else roots_minus_one
            factors = [(r, t*(unit if adjacent else r**unit)) for r, t in roots]
            for d in discs:
                aa, da = local(a, d)
                ab, db = local(b, d)
                for x, y in zip(ab, aa):
                    A, B = x*da % p, y*db % p
                    assert A or B
                    C = 2*B*B-A*A if adjacent else 2*(A*A+B*B)
                    if not squares[C % p]:
                        break
                    if any(not squares[(A+r*B)*t % p] for r, t in factors):
                        break
                else:
                    after.append((row, unit))
                    break
            else:
                failed[row] = p
        active = after
        local.cache_clear()
    return failed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--norm", type=int, default=500)
    parser.add_argument("--primes", type=int, default=307)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--extend", type=int, default=5000)
    args = parser.parse_args()
    rows = list(profiles(args.norm))
    failed = residue_sieve(rows, args.primes)
    surviving = [row for row in rows if row not in failed]
    print("first obstructing place (0 means passes)", sorted(Counter(failed.get(r, 0) for r in rows).items()))
    category = Counter()
    for row in surviving:
        direct, reverse = map(square, boundary(*row))
        category[row[0], direct, reverse] += 1
    print("bounded results by placement, direct square, reversed square", sorted(category.items()))
    print("smallest survivors with neither boundary square",
          [row for row in surviving if not any(map(square, boundary(*row)))][:20])
    extended = {}
    if args.extend > args.primes:
        non_direct = [r for r in surviving if not square(boundary(*r)[0])]
        extended = residue_sieve(non_direct, args.extend, min_prime=args.primes+1)
        for r in non_direct:
            print("extended", *r, extended.get(r, 0), flush=True)
    for bound in (25, 50, 74, 100, 200, 300, 400, args.norm):
        if bound > args.norm:
            continue
        bounded = [r for r in rows if max(r[1:]) <= bound]
        initial = [r for r in bounded if r not in failed]
        final = [r for r in initial if r not in extended]
        print("counts", bound, len(bounded), len(initial), len(final),
              len({tuple(sorted(r[1:])) for r in final}))
    if args.write:
        with (HERE/"two-support-500.csv").open("w", newline="", encoding="ascii") as file:
            output = csv.writer(file, lineterminator="\n")
            output.writerow(("placement","a","b","norm","direct","reverse","genus",
                             "extension_first_obstruction"))
            for placement, a, b in surviving:
                direct, reverse = boundary(placement, a, b)
                output.writerow((placement, a, b, max(a,b), direct, reverse, 24*(a*a+b*b)-55,
                                 extended.get((placement, a, b), "")))


if __name__ == "__main__":
    main()

