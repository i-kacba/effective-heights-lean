#!/usr/bin/env python3
"""Referee: run the AUTHOR's own 2/3-adic tables (squares/profiles/profile_sieve.py,
imported read-only, nothing written there) with the precision constants raised,
on the residual profiles. Shows that the author's implementation, too, removes
residual profiles once the 2-adic or 3-adic depth is increased."""

import argparse
import csv
import gzip
import sys
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="../..")
    ap.add_argument("--k2", type=int, default=11)
    ap.add_argument("--k3", type=int, default=6)
    args = ap.parse_args()
    sys.path.insert(0, str(Path(args.repo) / "squares" / "profiles"))
    import profile_sieve as ps                      # read-only import (run with python -B)
    with gzip.open(Path(args.repo) / "squares/profiles/residual-74.csv.gz", "rt") as fh:
        residual = [(int(r["left"]), int(r["middle"]), int(r["right"])) for r in csv.DictReader(fh)]
    removed = {}
    for k2, k3 in ((9, 5), (args.k2, 5), (9, args.k3)):
        ps.PRECISION = {2: k2, 3: k3}
        ps.ALIGNED = {2: 4, 3: 3}
        by2, _ = ps.small_tables(2, residual)
        by3, _ = ps.small_tables(3, residual)
        gone = [q for q in residual if not list(ps.small_pairs(q, by2[q], by3[q]))]
        removed[(k2, k3)] = gone
        print(f"author's tables at 2^{k2}, 3^{k3}: {len(gone)} residual profiles removed: {gone}", flush=True)


if __name__ == "__main__":
    main()
