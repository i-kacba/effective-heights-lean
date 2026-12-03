#!/usr/bin/env python3
"""Referee: combine the sharded direct_sieve.py outputs and compare with the
author's residual list and per-norm counts (exact set equality)."""

import csv
import gzip
import json
import sys
from collections import Counter


def main():
    repo, files = sys.argv[1], sys.argv[2:]
    mine = set()
    removed = {}
    for f in files:
        with open(f) as fh:
            data = json.load(fh)
        mine |= {tuple(q) for q in data["survivors"]}
        removed.update(data["removed"])
    with gzip.open(f"{repo}/squares/profiles/residual-74.csv.gz", "rt") as fh:
        ref = {(int(r["left"]), int(r["middle"]), int(r["right"])) for r in csv.DictReader(fh)}
    print(f"referee survivors {len(mine)}, author residual {len(ref)}, profiles examined "
          f"{len(mine) + len(removed)}")
    print("EXACT AGREEMENT (norm <= 74):", mine == ref)
    if mine != ref:
        print("only referee:", sorted(mine - ref)[:40])
        print("only author:", sorted(ref - mine)[:40])
    for bound in (12, 20, 40, 56, 74):
        a = sum(max(q) <= bound for q in mine)
        b = sum(max(q) <= bound for q in ref)
        print(f"  norm <= {bound}: referee {a}, author {b}")
    print("norm-five survivors:", sorted(q for q in mine if max(q) == 5))
    print("removal places (referee pipeline, all primitive profiles of norm 5..74):",
          dict(Counter(removed.values()).most_common()))


if __name__ == "__main__":
    main()
