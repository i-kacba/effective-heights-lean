#!/usr/bin/env python3
"""Convert the split-orbit height certificates into exact sieve targets."""

import csv
import sys
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement

from boundary_sections import cross, rows, witness


LOG2_LOWER = Q(6931471805599453, 10**16)
LOG2_UPPER = LOG2_LOWER + Q(1, 10**16)
FACTOR = Q(347, 1000)


def floor_below(value):
    return (value.numerator - 1) // value.denominator


def target(height_factor):
    low, high = (floor_below(FACTOR*(height_factor*w+FACTOR))
                 for w in (LOG2_LOWER, LOG2_UPPER))
    assert low == high
    return high


def certify_log2():
    # log(2) = 2 atanh(1/3); bound the positive tail geometrically.
    n = 20
    low = 2*sum(Q(1,(2*k+1)*3**(2*k+1)) for k in range(n))
    high = low+Q(9,4*(2*n+1)*3**(2*n+1))
    assert LOG2_LOWER < low < high < LOG2_UPPER


def main():
    certify_log2()
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(("row","column","height_bound_over_log2","sieve_B","status"))
    counts = Counter()
    for a,b in combinations_with_replacement(rows(), 2):
        cert = witness(a,b)
        name = tuple("".join(map(str,row)) for row in (a,b))
        if cert:
            constant3,*_ = cert
            factor = Q(2*constant3+3,3)
            if sum(v != 0 for v in a+b) == 2:
                # Direct comparisons apply to all three coordinate pairs.
                factor = Q(47,46)
                if a == b == (0,4,0):
                    factor = Q(23,40)/LOG2_LOWER
            B = target(factor)
            counts[B] += 1
            out.writerow((*name,str(factor),B,"boundary certificate"))
        else:
            out.writerow((*name,"","","boundary test fails"))
    print("counts",dict(sorted(counts.items())),file=sys.stderr)
    print("through 40",sum(n for b,n in counts.items() if b<=40),
          "through 56",sum(n for b,n in counts.items() if b<=56),
          "maximum",max(counts),file=sys.stderr)


if __name__ == "__main__":
    main()
