#!/usr/bin/env python3
"""Referee: PART4 §3, the 21 norm-5 exclusions through norm 500, with the referee's own code.

1. Endpoint pairs a < b <= 500, coprime odd, with (a^2+b^2)/2 = c^2 a square: these are the
   62 endpoint survivors of the first descent (REVIEW-PART3); select 5 | c.
2. For each selected pair and each prime p | c, p != 5 (all such p are 1 mod 4): list every
   disc d in P^1(F_p) that passes the first-descent residue test at p (all three columns, both
   embeddings, forced unit; pointwise evaluator of part3_sieve.py) and check that none has
   d^2 = 1 + 2r or 1 - 2r (r^2 = -1), i.e. that u^2 - pi v^2 is a unit above p on every
   admissible disc.
3. Compare with squares/profiles/gaussian-second-500.csv.
"""

import csv
from math import gcd, isqrt

from part2_descent import dyadic_unit
from part3_sieve import Pointwise, dvalues_any, kind_indices, column_AB_point


def passing_discs(PW, kind, i1, i2, unit, dset):
    p = PW.p
    sq0 = {x * x % p for x in range(p)}
    roots = [r for r in range(p) if (r * r + 1) % p == 0]
    out = []
    for dbar in dset:
        uv = (1, 0) if dbar == "inf" else (dbar, 1)
        good = True
        for j in (-1, 0, 1):
            A, B = column_AB_point(PW, kind, i1, i2, j, uv)
            if (A * A + B * B) * pow(2, p - 2, p) % p not in sq0:
                good = False
                break
            for r in roots:
                if (A + r * B) * pow((1 + r) * pow(r, unit, p) % p, p - 2, p) % p not in sq0:
                    good = False
                    break
            if not good:
                break
        if good:
            out.append(dbar)
    return out


def prime_factors(n):
    out, q = [], 2
    while q * q <= n:
        if n % q == 0:
            out.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        out.append(n)
    return out


def main():
    pairs = []
    for b in range(3, 501, 2):
        for a in range(1, b, 2):
            if gcd(a, b) != 1:
                continue
            s = (a * a + b * b) // 2
            c = isqrt(s)
            if c * c == s:
                pairs.append((a, b, c))
    print(f"endpoint pairs of norm <= 500 with a square boundary: {len(pairs)}")
    five = [q for q in pairs if q[2] % 5 == 0]
    print(f"with 5 | c: {len(five)}")
    with open("../../squares/profiles/gaussian-second-500.csv") as fh:
        rows = {(int(r["a"]), int(r["b"])): r for r in csv.DictReader(fh)}
    assert set(rows) == {(a, b) for a, b, c in pairs}, "endpoint list differs from the author's"
    excl = {k for k, r in rows.items() if r["status"].startswith("excluded")}
    print("author's excluded rows equal the 5 | c rows:", excl == {(a, b) for a, b, c in five})
    for (a, b, c) in five:
        kind, i1, i2, A0, B0 = kind_indices("endpoints", a, b)
        unit = dyadic_unit(kind, A0, B0)
        report = []
        for p in prime_factors(c):
            if p == 5:
                continue
            assert p % 4 == 1
            PW = Pointwise(p)
            disc = passing_discs(PW, kind, i1, i2, unit, dvalues_any(p))
            r = next(x for x in range(p) if (x * x + 1) % p == 0)
            bad = [x for x in disc if x != "inf" and ((x * x - 1 - 2 * r) % p == 0 or (x * x - 1 + 2 * r) % p == 0)]
            report.append((p, len(disc), bad))
            assert not bad, (a, b, p, bad)
        print(f"({a},0,{b}) c={c} = {'*'.join(map(str, prime_factors(c)))}: dyadic unit eps={unit}; "
              f"extra primes [p, admissible discs, discs with d^2 = 1+-2i]: {report}; author's pi_discs: {rows[(a, b)]['pi_discs']}")
    print("all 21: no admissible disc meets d^2 = 1 +- 2i at an extra prime" if len(five) == 21 else "count differs")


if __name__ == "__main__":
    main()
