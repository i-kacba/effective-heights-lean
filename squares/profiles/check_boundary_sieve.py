#!/usr/bin/env python3
"""Independent polynomial and conic checks for the bounded pair sieve."""

import csv
from math import gcd
from pathlib import Path
from unittest.mock import patch

from flint import nmod_poly

from boundary_sieve import boundary, profiles, residue_sieve, square
from two_support import xmap
import two_support_descent
from two_support_descent import disc_passes, twist

HERE = Path(__file__).resolve().parent


def words(limit):
    for a in range(1, limit+1, 2):
        for b in range(1, limit+1, 2):
            if a == b or gcd(a,b) != 1:
                continue
            yield ("adjacent", a, b), (0,b,a)
            if a < b:
                yield ("endpoints", a, b), (a,0,b)


def small_formula(row, p, unit):
    style, a, b = row
    if p == 3:
        return bool(a % 3 and b % 3)
    squares = {j*j % p for j in range(p)}
    if p == 5 and style == "adjacent":
        return (2*b*b-a*a) % 5 in squares or (2*a*a-b*b) % 5 in squares
    if p == 7 and style == "endpoints":
        return 2*(a*a+b*b) % 7 in squares
    if p == 5:
        return all((a+r*b)*(1+r)*r**unit % p in squares for r in (-2,2))
    assert p == 7 and style == "adjacent"

    def fits(a,b):
        sign = (-1)**((b-1)//2)
        return (2*b*b-a*a) % 7 in squares and all(
            (a+r*b)*sign*(1+r) % 7 in squares for r in (-3,3))

    return fits(a,b) or fits(b,a)


def polynomial_map(index, p):
    try:
        return xmap(index, p)
    except TypeError:
        # PARI may use finite-field extension objects at inseparable indices.
        return tuple(nmod_poly([int(c) for c in f.coeffs()], p) for f in xmap(index, 0))


def main():
    sample = dict(words(25))
    assert set(sample) == set(profiles(25))
    failed = residue_sieve(sample, 307)
    primes = [p for p in range(3,308,2) if all(p % k for k in range(2,p) if k*k <= p)]
    for row, q in sample.items():
        style,a,b = row
        endpoint = style == "endpoints"
        unit = twist(a,b,endpoint)
        first = 2 if unit is None else 0
        if unit is not None:
            for p in (3,5,7):
                assert small_formula(row, p, unit) == disc_passes(q, p, unit, True), (row,p)
            for p in primes:
                if not disc_passes(q, p, unit, True):
                    first = p
                    break
        assert first == failed.get(row,0), (row,first)
    print("Independent polynomial checker agrees on the first place of all", len(sample), "sample rows")

    # The first nonconic survivors of the cutoff 307 fail at larger primes.
    for a,b,p in ((1,79,449),(79,1,1303)):
        q = (0,b,a)
        unit = twist(a,b,False)
        assert not disc_passes(q,p,unit,True)
        print("Independent nonconic first-obstruction witness", (a,b), p)

    # Rebuild the boundary set from primitive Pythagorean triangles.
    conics = set()
    for r in range(2,23):
        for s in range(1,r):
            if (r-s) % 2 == 0 or gcd(r,s) != 1:
                continue
            low = abs(r*r-s*s-2*r*s)
            middle = r*r+s*s
            high = r*r-s*s+2*r*s
            if middle <= 500:
                conics.add((("adjacent",low,middle),0))
                conics.add((("adjacent",middle,low),1))
            if high <= 500:
                conics.add((("adjacent",high,middle),0))
                conics.add((("adjacent",middle,high),1))
                conics.add((("endpoints",low,high),0))
                conics.add((("endpoints",low,high),1))
    direct_check = {(row,j) for row,_ in words(500) for j,value in enumerate(boundary(*row))
                    if square(value)}
    assert conics == direct_check
    print("Triangle enumeration reproduces each boundary tag through 500")
    with (HERE/"two-support-500.csv").open(newline="", encoding="ascii") as file:
        records = list(csv.DictReader(file))
    assert len(records) == 260
    reduced = [r for r in records if not r["extension_first_obstruction"]]
    exceptions = [(int(r["a"]),int(r["b"])) for r in reduced
                  if not any(square(int(r[k])) for k in ("direct","reverse"))]
    assert len(reduced) == 233 and len(exceptions) == 8
    print("Published table has", len(reduced), "survivors through 5000 and",
          len(exceptions), "with no square boundary expression:", exceptions)


if __name__ == "__main__":
    with patch.object(two_support_descent, "xmap", polynomial_map):
        main()

