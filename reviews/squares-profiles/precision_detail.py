#!/usr/bin/env python3
"""Referee: for the residual profiles removed at higher cusp precision, say whether a
single place does it (no passing word at all at 2, or at 3) or the cross-place sign
rule does (words pass at each place, but no rigid-compatible pair).

Also recompute the 2-adic and 3-adic logarithms of every chart used here with a
second, independent method (the binomial series of the invariant differential
dx/(2y) in the parameter t = x/y, summed by this script) and compare."""

import argparse
import sys
from fractions import Fraction
from math import comb

from direct_sieve import (cached_patterns, cusp_pass, rigid_ok, words, zp_sqrt, vp,
                          cusp_log)

REMOVED_2 = [(11, 26, 27), (13, 2, 27), (35, 18, 37), (23, 38, 33), (23, 2, 39), (27, 46, 35),
             (1, 18, 47), (7, 6, 49), (11, 50, 45), (33, 50, 47), (35, 34, 53), (17, 54, 23),
             (49, 54, 55), (9, 58, 31), (49, 58, 57), (43, 38, 59), (53, 58, 59), (3, 62, 53),
             (47, 46, 63), (19, 22, 67), (29, 14, 69)]
REMOVED_3 = [(23, 1, 32), (19, 47, 26), (52, 5, 61), (1, 43, 64), (2, 13, 65), (53, 65, 64),
             (22, 19, 67), (26, 61, 73)]


def series_log(x, d, p, K):
    """Lambda_d(t) = sum_k (-1)^k C(2k,k) d^(2k) t^(4k+1)/(4k+1), t = x/y aligned."""
    W = K + 30
    y = zp_sqrt((x * (x * x - d * d)) % p ** W, p, W)
    align = 4 if p == 2 else 3
    if (x - y) % align:
        y = (-y) % p ** W
    M = p ** (K + 10)
    t = x * pow(y, -1, p ** W) % p ** W
    total = Fraction(0)
    for k in range(0, 4 * K + 8):
        total += Fraction((-1) ** k * comb(2 * k, k) * d ** (2 * k) * t ** (4 * k + 1), 4 * k + 1)
    num, den = total.numerator, total.denominator
    v = vp(den, p)
    assert v == 0 or vp(num, p) >= v
    return (num // p ** v * pow(den // p ** v, -1, p ** K)) % p ** K if v == 0 else \
        (num // p ** v * pow(den // p ** v, -1, p ** K)) % p ** K


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    args = ap.parse_args()
    base = {2: cached_patterns(2, 2 ** 10, 9, args.cache)[0], 3: cached_patterns(3, 3 ** 5, 5, args.cache)[0]}
    high = {2: cached_patterns(2, 2 ** 12, 11, args.cache)[0], 3: cached_patterns(3, 3 ** 6, 6, args.cache)[0]}
    okb = {p: cusp_pass(p, K, base[p], "new") for p, K in ((2, 9), (3, 5))}
    okh = {p: cusp_pass(p, K, high[p], "new") for p, K in ((2, 11), (3, 6))}
    for label, lst, p in (("2-adic 2^11", REMOVED_2, 2), ("3-adic 3^6", REMOVED_3, 3)):
        print(f"--- removed by {label}")
        single = 0
        for q in lst:
            hb = [u for u in words(q) if okb[p](u)]
            hh = [u for u in words(q) if okh[p](u)]
            other = 3 if p == 2 else 2
            wo = [u for u in words(q) if okb[other](u)]
            kind = "no word passes at %d" % p if not hh else "cross-place sign rule"
            single += not hh
            print(f"{q}: words passing at {p} base {hb} -> high {hh}; at {other}: {wo}; {kind}")
        print(f"single-place exclusions: {single} of {len(lst)}")
    # second log method on every chart representative used by the patterns at high precision
    for p, K in ((2, 11), (3, 6)):
        bad = 0
        reps = list(high[p].values())
        for (d, s) in reps:
            for i in (-1, 0, 1):
                a = cusp_log(1 + i * s, d, p, K)
                b = series_log(1 + i * s, d, p, K)
                # the two logarithms use the parameters t and t; equal, not just up to a unit
                bad += (a != b)
        print(f"p={p}: {len(reps)} chart representatives x 3 marks: group-law log vs series log mismatches: {bad}")
    # the logarithm modulo p^K depends only on the chart residues (d, s) modulo R
    import random
    rng = random.Random(7)
    for p, K, R, st in ((2, 11, 2 ** 12, 8), (3, 6, 3 ** 6, 3)):
        bad = 0
        for _ in range(300):
            d, s, i = rng.randrange(0, R, st), rng.randrange(0, R, st), rng.choice((-1, 0, 1))
            a = cusp_log(1 + i * s, d, p, K)
            b = cusp_log(1 + i * (s + R * rng.randrange(1, 99)), d + R * rng.randrange(1, 99), p, K)
            bad += (a != b)
        print(f"p={p}: log mod p^{K} independent of the lift of (d, s) mod {R}: failures {bad} of 300")


if __name__ == "__main__":
    main()
