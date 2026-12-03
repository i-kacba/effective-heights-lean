"""Close the PARI intervals, check the saturation bounds and write the basis table."""

import argparse
from collections import Counter
import json
import sys
from fractions import Fraction
from itertools import product
from math import gcd, isqrt
from pathlib import Path


def signed_slice_count(target, a, c):
    count = 0
    for x in range(isqrt(target // a) + 1):
        for z in range(isqrt((target - a*x*x) // c) + 1):
            y2 = target - a*x*x - c*z*z
            if isqrt(y2)**2 == y2:
                count += (1 + bool(x)) * (1 + bool(y2)) * (1 + bool(z))
    return count


def literal_count(target, a, c):
    # Independent definition, with signs and all three variables explicit.
    bound = isqrt(target)
    return sum(a*x*x + y*y + c*z*z == target
               for x, y, z in product(range(-bound, bound + 1), repeat=3))


def counts(n, counter):
    target, a = (n, 2) if n % 2 else (n//2, 4)
    return [counter(target, a, c) for c in (8, 32)]


def height_upper(n, x):
    # Start on x/n to remove the twist. For any primitive pair of
    # height H, the homogeneous duplication forms have max <= 4 H^4.
    t = x / n
    a, b = t.numerator, t.denominator
    for _ in range(3):
        a, b = (a*a+b*b)**2, 4*a*b*(a*a-b*b)
        d = gcd(a, b)
        a, b = a//d, b//d
    assert b != 0
    # Log 2 < 7/10, and the geometric tail is (log 4)/6.
    return Fraction(7, 10 * 128) * max(abs(a), abs(b)).bit_length() + Fraction(7, 30 * 64)


def rows(path):
    with open(path) as stream:
        return [json.loads(line) for line in stream if line.startswith("[")]


def compare_lists(ranks, oeis, cremona):
    if oeis:
        with open(oeis) as stream:
            ws = [line.split() for line in stream if line.split() and not line.startswith("#")]
        assert max(int(row[1]) for row in ws) > 1000
        reference = {int(row[1]) for row in ws if int(row[1]) <= 1000}
        assert reference == {n for n, rank in ranks.items() if rank > 0}
        print(f"OEIS A006991: {len(reference)} positive-rank classes agree", file=sys.stderr)

    covered = set()
    for path in cremona:
        with open(path) as stream:
            for line in stream:
                _, _, _, coeffs, rank, _ = line.split()
                a1, a2, a3, a4, a6 = json.loads(coeffs)
                b2, b4, b6 = a1*a1+4*a2, a1*a3+2*a4, a3*a3+4*a6
                c4 = b2*b2-24*b4
                c6 = -b2**3+36*b2*b4-216*b6
                if c6 or c4 <= 0:
                    continue
                q = Fraction(c4, 48)
                u, v = isqrt(q.numerator), isqrt(q.denominator)
                if u*u != q.numerator or v*v != q.denominator:
                    continue
                # Isomorphic short equations have c4 ratio a rational fourth
                # power. The squarefree part of u/v is the class parameter.
                n = u*v
                for d in range(2, isqrt(n)+1):
                    while n % (d*d) == 0:
                        n //= d*d
                if n in ranks:
                    assert ranks[n] == int(rank)
                    covered.add(n)
    if cremona:
        assert covered
        print(f"Cremona allcurves: {len(covered)} classes agree, "
              f"rank-two {[n for n in sorted(covered) if ranks[n] == 2]}", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pari", type=Path)
    parser.add_argument("--prior", default="exotic/parity/square-census.jsonl", type=Path)
    parser.add_argument("--oeis", type=Path)
    parser.add_argument("--cremona", type=Path, nargs="*", default=[])
    args = parser.parse_args()
    prior = {row[0]: row[1:] for row in rows(args.prior)}
    data = rows(args.pari)
    expected = [n for n in range(1, 1001)
                if all(n % (i*i) for i in range(2, isqrt(n) + 1))]
    # Independent squarefree enumeration by deleting all square multiples.
    multiples = {k for i in range(2, 32) for k in range(i*i, 1001, i*i)}
    assert expected == sorted(set(range(1, 1001)) - multiples)
    assert expected == sorted(prior) == [row[0] for row in data]
    for n in expected:
        if n <= 120:
            assert counts(n, signed_slice_count) == counts(n, literal_count)

    maxima = {}
    totals = Counter()
    ranks = {}
    for n, lo, hi, radical_correction, basis in data:
        nullity, root, old_lo, old_hi, old_correction, _ = prior[n]
        assert [lo, hi, radical_correction] == [old_lo, old_hi, old_correction]
        assert hi == nullity - radical_correction
        tunnel = None
        if lo != hi:
            tunnel = counts(n, signed_slice_count)
            assert tunnel == counts(n, literal_count)
            assert lo == 0 and tunnel[0] != 2*tunnel[1]
        bounds = [height_upper(n, Fraction(x)) for x, _ in basis]
        assert len(bounds) == lo <= 2
        for x, y in (map(Fraction, point) for point in basis):
            assert y*y == x*x*x - n*n*x and y != 0

        index_sq_bound = None
        if lo:
            # Voutier–Yabuta, with log 2 > 2/3.
            mu = Fraction(2, 3) * (Fraction(n.bit_length()-1, 8) + Fraction(5, 16))
            index_sq_bound = bounds[0]/mu if lo == 1 else 4*bounds[0]*bounds[1]/(3*mu*mu)
            assert index_sq_bound < 31**2
            maxima[lo] = max(maxima.get(lo, 0), index_sq_bound)

        totals[lo] += 1
        ranks[n] = lo
        print(json.dumps(dict(n=n, rank=lo, pari_upper=hi, monsky=nullity,
                              cassels=radical_correction, root_number=root, tunnell=tunnel,
                              basis=basis, index_sq_upper=str(index_sq_bound) if lo else None),
                         separators=(",", ":")))

    assert totals == {0: 247, 1: 308, 2: 53}
    compare_lists(ranks, args.oeis, args.cremona)
    print(f"rank counts {dict(sorted(totals.items()))}; maximum index squared bounds {maxima}",
          file=sys.stderr)


if __name__ == "__main__":
    main()
