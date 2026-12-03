#!/usr/bin/env python3
"""Sum the per-prime survivor counts of replay_compact.py shards and compare with certificate-74.json.

replay_compact.py checks a shard only with `count <= survivors`; equality of the sum is checked here.
Run from the repository root: python3 -B reviews/squares-effective/sum_shards.py OUT1 OUT2 ...
"""

import json
import sys

cert = json.load(open("squares/effective/certificate-74.json"))
total = {}
rows = []
for name in sys.argv[1:]:
    lines = open(name).read().split("\n")
    rows.append(lines[0])
    for line in lines[1:]:
        f = line.split()
        if len(f) == 3 and all(x.isdigit() for x in f):
            p, fam, cnt = map(int, f)
            total.setdefault(p, [fam, 0])
            assert total[p][0] == fam
            total[p][1] += cnt
stages = cert["stages"]
ok = True
for st in stages:
    p = st["p"]
    if p not in total or total[p][0] != st["configurations"] or total[p][1] != st["survivors"]:
        ok = False
        print("MISMATCH", p, total.get(p), st)
print(rows)
print("primes", len(stages), "all summed counts equal to the certificate:", ok,
      "final", total[stages[-1]["p"]][1])
