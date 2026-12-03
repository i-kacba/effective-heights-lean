"""Rigorous centre bounds from the rank-two search and canonical heights."""

import csv
from fractions import Fraction as Q
import json
from pathlib import Path
import sys

from search import add


def log_between_1_and_2(x):
    """Bounds by the atanh series and a geometric tail on [1,2]."""
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    power = z
    lower = Q(0)
    for k in range(24):
        lower += 2*power/(2*k+1)
        power *= z*z
    return lower, lower + 2*power/(49*(1-z*z))


LOG2 = log_between_1_and_2(Q(2))


def log_integer(x):
    exponent = x.bit_length()-1
    shift = max(0, exponent-60)
    a = x >> shift
    denominator = 1 << (exponent-shift)
    lower = log_between_1_and_2(Q(a, denominator))[0]
    upper = log_between_1_and_2(Q(a+1, denominator))[1] if shift else log_between_1_and_2(Q(a, denominator))[1]
    return exponent*LOG2[0]+lower, exponent*LOG2[1]+upper


SCALE = 10**8
LOG10_UPPER = log_integer(10)[1]


def canonical(n, x):
    # The first reduced duplication already has odd numerator and even
    # denominator. From then on the error is in [0, log(2)/3].
    a, b = (x/n).as_integer_ratio()
    from math import gcd
    depth = 7
    for _ in range(depth):
        a, b = (a*a+b*b)**2, 4*a*b*(a*a-b*b)
        d = gcd(a, b)
        a, b = a//d, b//d
    assert a % 2 == 1 and b % 2 == 0 and b != 0
    lo, hi = log_integer(max(abs(a), abs(b)))
    lo = lo/(2*4**depth)
    hi = (hi/2+LOG2[1]/3)/4**depth
    return Q(lo*SCALE//1, SCALE), Q(-(-hi*SCALE//1), SCALE)


def centre(n, basis, radius):
    p, q = (tuple(map(Q, g)) for g in basis)
    A, B, AB = (canonical(n, point[0]) for point in (p, q, add(n, p, q)))
    # Polarisation uses h(P+Q), with intervals directed outwards.
    C = ((AB[0]-A[1]-B[1])/2, (AB[1]-A[0]-B[0])/2)
    det_lower = A[0]*B[0] - max(abs(c) for c in C)**2
    assert det_lower > 0
    slope_lower = det_lower/max(A[1], B[1])
    out_height = 4*(radius+1)**2*slope_lower
    exponent = (out_height-LOG2[1]/2)//LOG10_UPPER
    return [n, radius, *A, *B, *C, slope_lower, exponent]


def main():
    root = Path(__file__).parent
    with (root/"table.jsonl").open() as stream:
        data = [json.loads(line) for line in stream]
    certificate = (root/"search-512.out").read_text().splitlines()
    radius, searched = int(certificate[0].split()[1]), {}
    for line in certificate[1:-1]:
        fields = line.split()
        assert fields[0] == "class" and fields[-2:] == ["exact", "0"]
        n = int(fields[1])
        assert n not in searched and int(fields[3]) == 2*radius*(radius+1)
        searched[n] = fields
    assert set(searched) == {row["n"] for row in data if row["rank"] == 2}
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["n","half_radius","g11_lower","g11_upper","g22_lower","g22_upper",
                     "g12_lower","g12_upper","outside_slope_lower","X"])
    for row in data:
        if row["n"] in searched:
            writer.writerow(centre(row["n"], row["basis"], radius))


if __name__ == "__main__":
    main()
