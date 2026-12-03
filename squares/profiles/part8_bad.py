#!/usr/bin/env python3
"""Compute the finite exceptional-prime set for the triangle projections."""

import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "profile-curves"))
from part3_sextic import disc, pari, sextic


def exceptional_integer(b):
    branch = disc(b)
    F = sextic(b)
    dc = F.poldisc().content()
    lc = F.polcoef(6, "x").content()
    # Degree and separability of D_b, disjointness from 0,1,infinity,
    # and generic separability of the degree-six model over the special base.
    return abs(30 * dc * lc * branch.poldisc() * branch.polcoef(54)
               * branch.subst("t", 0) * branch.subst("t", 1))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trial", type=int, default=0,
                        help="report unfactored cofactors after this trial-division limit")
    args = parser.parse_args()
    for b in (-2, 1):
        D = exceptional_integer(b)
        print(b, "digits", len(str(D)), flush=True)
        factors = pari.factor(D, args.trial) if args.trial else pari.factor(D)
        assert pari.factorback(factors) == D
        for p, e in zip(*factors):
            certified = bool(p.isprime())
            if not args.trial:
                assert certified
            status = "prime" if certified else "composite"
            print(b, p, e, status, flush=True)


if __name__ == "__main__":
    main()

