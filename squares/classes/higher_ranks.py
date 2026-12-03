"""Audit the larger descent census and certify the high-rank bases."""

import argparse
from collections import Counter
import csv
import json
from fractions import Fraction as Q
from itertools import product
from math import isqrt
from pathlib import Path
import sys

from check_table import counts, height_upper, literal_count, rows, signed_slice_count


def direct_nullity(n):
    # Evaluate each Selmer equation on each binary word. The symbols use
    # explicit quadratic residue sets, independent of PARI's matrix kernel.
    divisors = [p for p in range(3, n+1, 2) if n % p == 0
                and all(p % q for q in range(3, isqrt(p)+1, 2))]
    t = len(divisors)
    symbols = []
    for r, p in enumerate(divisors):
        squares = {j*j % p for j in range(1, p)}
        row = tuple(int(j % p not in squares) if i != r else 0
                    for i, j in enumerate(divisors))
        symbols.append((row, sum(row)%2, *(int(k % p not in squares) for k in (2,-2,-1))))
    kernel = 0
    for word in product((0, 1), repeat=2*t):
        a, b = word[:t], word[t:]
        ok = True
        for r, (row, diag, two, minus_two, minus_one) in enumerate(symbols):
            a_left = diag*a[r] + sum(e*v for e, v in zip(row, a))
            a_right = diag*b[r] + sum(e*v for e, v in zip(row, b))
            first = two*a[r] + a_right + two*b[r]
            if n % 2:
                second = a_left + minus_two*a[r] + two*b[r]
            else:
                transpose = diag*a[r] + sum(symbols[i][0][r]*a[i] for i in range(t))
                second = transpose + two*a[r] + minus_one*b[r]
            if first % 2 or second % 2:
                ok = False
                break
        kernel += ok
    dimension = kernel.bit_length()-1
    assert 1 << dimension == kernel
    return dimension


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pari", type=Path)
    parser.add_argument("--derivative", type=Path, default=Path(__file__).parent/"rank-one-derivatives.jsonl")
    parser.add_argument("--steps", action="store_true")
    args = parser.parse_args()
    checks = [json.loads(line) for line in args.derivative.read_text().splitlines()]
    analytic = {case["n"]: case for case in checks}
    assert len(analytic) == len(checks)
    assert all(case["root_number"] == -1 and case["derivative_lower_times_1e9"] > 0
               and case["direct_coefficient_count"] == 256 for case in checks)
    used = set()
    prior = {r["n"]:r for r in map(json.loads, (Path(__file__).parent/"table.jsonl").read_text().splitlines())}
    data = rows(args.pari)
    expected = [n for n in range(1, 5001) if all(n % (i*i) for i in range(2, isqrt(n)+1))]
    assert expected == [row[0] for row in data]
    stats, high, holes = Counter(), [], []
    writer = csv.writer(sys.stdout, lineterminator="\n")
    if args.steps:
        writer.writerow(["n","rank","least_step_divisible_by_24"])
    for n, nu, sign, lo, hi, correction, basis in data:
        assert direct_nullity(n) == nu and hi == nu-correction
        old_lo, old_hi = lo, hi
        tunnel = None
        if lo == 0 < hi:
            tunnel = counts(n, signed_slice_count)
            if n <= 1254:
                assert tunnel == counts(n, literal_count)
            if tunnel[0] != 2*tunnel[1]:
                hi = 0
        if n == 3805 or (n < 1254 and nu >= 3):
            assert n in analytic and sign == -1
            used.add(n)
            if n == 3805:
                assert (lo, hi) == (1, 3)
                hi = 1  # Analytic rank one and Gross–Zagier–Kolyvagin.
            else:
                assert (lo, hi) == (1, 1)
        if n in prior:
            assert prior[n]["rank"] == lo == hi
        index = None
        if lo == hi and lo >= 3:
            assert lo == 3 and len(basis) == lo
            upper_product = Q(1)
            for x, y in (map(Q,p) for p in basis):
                assert y*y == x*x*x - n*n*x and y != 0
                upper_product *= height_upper(n, x)
            mu = Q(2,3)*(Q(n.bit_length()-1,8)+Q(5,16))
            index = 2*upper_product/mu**3  # gamma_3^3 = 2
            assert index < 31**2
            high.append(n)
        else:
            assert not basis
        if lo != hi:
            holes.append((n, lo, hi))
        stats[lo,hi] += 1
        if args.steps:
            k = (4 if n % 2 else 2)*(3 if n % 3 else 1)
            assert k == next(j for j in range(1,13) if n*j*j % 24 == 0)
            if lo >= 2:
                writer.writerow([n,lo,n*k*k])
        else:
            print(json.dumps(dict(n=n, rank=lo if lo==hi else None, lower=lo, upper=hi,
                                  pari_lower=old_lo, pari_upper=old_hi, monsky=nu, cassels=correction,
                                  root_number=sign, tunnell=tunnel, basis=basis,
                                  index_sq_upper=str(index) if index is not None else None), separators=(",",":")))
    assert not holes and used == set(analytic)
    print("counts", dict(sorted(stats.items())), "rank at least three", high, "unresolved", holes, file=sys.stderr)


if __name__ == "__main__":
    main()
