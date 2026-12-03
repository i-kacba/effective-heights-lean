#!/usr/bin/env python3
"""Referee check of the good-prime family certificates (REPORT §5, claim (ii)).

1. For EVERY residual row: recompute, with the referee's own F_p arithmetic
   (direct_sieve.Fp), that p is a prime >= 5, that 1-d, 1, 1+d are nonzero
   squares, that y^2 = 1 - d^2 with y != 0, that the order of (1,y) on
   y^2 = x^3 - d^2 x is the recorded order, that it divides C = a'+b'+c' of the
   recorded orientation, that p does not divide C, that Delta = c'-a' != 0 and
   that 3 - d^2 != 0 mod p.
2. Write a sample (all three norm-five profiles and 60 random others, every norm
   band represented) as a GP file for family.gp, which constructs the p-adic
   families numerically and checks the exact relation, the nine squares and
   D'(0) = D(0) Delta / C.
"""

import argparse
import csv
import gzip
import os
import random

from direct_sieve import Fp, is_prime, words


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="../..")
    ap.add_argument("--sample-out", default=None)
    ap.add_argument("--seed", type=int, default=20261203)
    args = ap.parse_args()
    with gzip.open(f"{args.repo}/squares/profiles/residual-74.csv.gz", "rt") as fh:
        rows = list(csv.DictReader(fh))
    fields = {}
    seen = {}
    for r in rows:
        q = (int(r["left"]), int(r["middle"]), int(r["right"]))
        j = int(r["unit_hub_orientation"])
        p, d, y, order = (int(r["unit_hub_" + k]) for k in ("prime", "step", "y", "order"))
        u = words(q)[j]                           # orientations: ++, -+, +-, --
        C, Dl = sum(u), u[2] - u[0]
        assert Dl != 0 and C != 0 and C % order == 0 and C % p != 0, q
        key = (p, d, y, order)
        if key not in seen:
            assert is_prime(p) and p >= 5, key
            F = fields.setdefault(p, Fp(p))
            assert all(v % p and v % p in F.sq for v in (1 - d, 1, 1 + d)), key
            assert y % p and (y * y - (1 - d * d)) % p == 0, key
            assert F.order((1, y % p), d * d % p) == order, key
            assert (3 - d * d) % p, key
            seen[key] = 0
        seen[key] += 1
        # orientation rule stated in REPORT §5
        assert j == (2 if q[0] == q[2] else 0), q
    print(f"all {len(rows)} residual certificates verified; {len(seen)} distinct hubs; "
          f"primes from {min(k[0] for k in seen)} to {max(k[0] for k in seen)}")
    print("orientation rule (all positive unless equal endpoints, then third negated): verified")
    if args.sample_out:
        rng = random.Random(args.seed)
        by_band = {}
        for r in rows:
            q = (int(r["left"]), int(r["middle"]), int(r["right"]))
            by_band.setdefault((max(q) - 1) // 10, []).append(r)
        chosen = [r for r in rows if max(int(r["left"]), int(r["middle"]), int(r["right"])) == 5]
        for band in sorted(by_band):
            chosen += rng.sample(by_band[band], min(8, len(by_band[band])))
        # and one row for every hub prime above 500 (the largest certificates)
        large = {}
        for r in rows:
            if int(r["unit_hub_prime"]) > 500:
                large.setdefault(int(r["unit_hub_prime"]), r)
        chosen += [large[p] for p in sorted(large)]
        lines = []
        for r in chosen:
            q = (int(r["left"]), int(r["middle"]), int(r["right"]))
            u = words(q)[int(r["unit_hub_orientation"])]
            lines.append("[%s,%s,%s,%d,%d,%d]" % (r["unit_hub_prime"], r["unit_hub_step"], r["unit_hub_y"], *u))
        with open(args.sample_out, "w") as fh:
            fh.write("SAMPLE = [" + ",\\\n".join(lines) + "];\n")
        print(f"wrote {len(lines)} sample families to {os.path.basename(args.sample_out)}")


if __name__ == "__main__":
    main()
