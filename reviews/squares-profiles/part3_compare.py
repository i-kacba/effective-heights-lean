#!/usr/bin/env python3
"""Referee: combine the full replay of part3_sieve.py --full 500 and compare with PART3 §2.
usage: part3_compare.py REPO shard1.json [shard2.json ...]"""

import csv
import json
import sys
from collections import Counter
from math import isqrt


def square(n):
    return n >= 0 and isqrt(n) ** 2 == n


def main():
    repo, files = sys.argv[1], sys.argv[2:]
    res = {}
    for f in files:
        with open(f) as fh:
            for q, v in json.load(fh):
                res[tuple(q)] = v
    print(f"placed pairs replayed: {len(res)}")
    hist = Counter(v[0] for v in res.values())
    print("first obstructing place through 307 (0 = passes):", sorted(hist.items()))
    surv = {q for q, v in res.items() if v[0] == 0}

    def tags(q):
        pl, a, b = q
        if pl == "adjacent":
            return square(2 * b * b - a * a), square(2 * a * a - b * b)
        s = square((a * a + b * b) // 2)
        return s, s
    pass5000 = {q for q in surv if tags(q)[0] or res[q][1] == 0}
    with open(f"{repo}/squares/profiles/two-support-500.csv") as fh:
        rows = list(csv.DictReader(fh))
    theirs = {(r["placement"], int(r["a"]), int(r["b"])): r for r in rows}
    print(f"survivors through 307: {len(surv)}; equal to two-support-500.csv: {surv == set(theirs)}")
    ext_diff = [(q, res[q][1], theirs[q]["extension_first_obstruction"]) for q in surv
                if not tags(q)[0] and str(res[q][1] or "") != theirs[q]["extension_first_obstruction"]]
    print(f"extension (311..5000) first obstructions compared on {sum(not tags(q)[0] for q in surv)} survivors without a direct square: {len(ext_diff)} differences {ext_diff[:5]}")
    cats = Counter()
    for q in surv:
        d, r = tags(q)
        cats[(q[0], "direct" if d else ("reversed-only" if r else "neither"))] += 1
    print("categories through 307:", sorted(cats.items()))
    cats2 = Counter()
    for q in pass5000:
        d, r = tags(q)
        cats2["direct" if d else ("reversed-only" if r else "neither")] += 1
    print("categories through 5000:", sorted(cats2.items()))
    print("neither, through 5000:", sorted((q[1], q[2]) for q in pass5000 if not any(tags(q))))
    print("max norm | placed | pass 307 | pass 5000 | unordered with a passing placement through 5000")
    for N in (25, 50, 74, 100, 200, 300, 400, 500):
        placed = sum(max(q[1:]) <= N for q in res)
        p307 = sum(max(q[1:]) <= N for q in surv)
        p5000 = sum(max(q[1:]) <= N for q in pass5000)
        unord = len({tuple(sorted(q[1:])) for q in pass5000 if max(q[1:]) <= N})
        print(f"  {N} | {placed} | {p307} | {p5000} | {unord}")


if __name__ == "__main__":
    main()
