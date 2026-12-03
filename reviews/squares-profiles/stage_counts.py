#!/usr/bin/env python3
"""Referee: the author's stage counts (§3): of the 20,349 refereed one-axis survivors,
the norm floor removes 3 and the new 2/3-adic tests leave 18,941; cumulative
final counts at norms 5, 8, 12, 23, 40, 56, 74 (from the referee's own survivors)."""

import csv
import gzip
import json
import sys

from direct_sieve import cached_patterns, cusp_pass, rigid_ok, words


def main():
    repo, cache = sys.argv[1], sys.argv[2]
    shard_files = sys.argv[3:]
    with gzip.open(f"{repo}/squares/effective/single-axis-74.csv.gz", "rt") as fh:
        base = [(int(r["left"]), int(r["middle"]), int(r["right"])) for r in csv.DictReader(fh)
                if not r["first_prime"]]
    ok2 = cusp_pass(2, 9, cached_patterns(2, 2 ** 10, 9, cache)[0], "new")
    ok3 = cusp_pass(3, 5, cached_patterns(3, 3 ** 5, 5, cache)[0], "new")
    floor = [q for q in base if max(q) >= 5]
    after = [q for q in floor if any(rigid_ok(q, u, v) for u in words(q) if ok2(u) for v in words(q) if ok3(v))]
    print(f"original {len(base)}; after norm floor {len(floor)}; after new 2/3 tests {len(after)}")
    mine = set()
    for f in shard_files:
        with open(f) as fh:
            mine |= {tuple(q) for q in json.load(fh)["survivors"]}
    print("cumulative final counts:", {n: sum(max(q) <= n for q in mine) for n in (5, 8, 12, 23, 40, 56, 74)})
    print("cumulative after-2/3 counts on the original table:",
          {n: sum(max(q) <= n for q in after) for n in (5, 8, 12, 23, 40, 56, 74)})


if __name__ == "__main__":
    main()
