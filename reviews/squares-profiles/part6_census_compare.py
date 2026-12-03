#!/usr/bin/env python3
"""Referee: compare PART6's higher-precision census lists with the referee's own direct implementation.
Author's lists: squares/profiles/residual-74*.csv.gz. Referee's removals: precision_probe.py output at
(2^11, 3^6) (section 'probe-11-6' of precision_probe.out, review 1) and at (2^12, 3^6) (part6_precision_12_6.out).
The referee's run at (2^12, 3^7) did not finish its 3-adic patterns within 20 minutes (part6_precision_12_7.out).
python3 -B part6_census_compare.py  (from this folder)"""
import ast
import csv
import gzip

R = "../../squares/profiles/"
FAILED = 0


def check(name, ok):
    global FAILED
    print(("OK   " if ok else "FAIL ") + name)
    FAILED += not ok


def load(name):
    with gzip.open(R + name, "rt") as fh:
        return {(int(r["left"]), int(r["middle"]), int(r["right"])) for r in csv.DictReader(fh)}


def removed_list(path, section=None):
    lines = open(path).read().splitlines()
    if section:
        lines = lines[lines.index(f"== {section}"):]
    line = next(l for l in lines if l.startswith("first fifty:"))
    return set(map(tuple, ast.literal_eval(line.split(":", 1)[1].strip())))


base, l11, l12 = load("residual-74.csv.gz"), load("residual-74-2e11-3e6.csv.gz"), load("residual-74-2e12-3e7.csv.gz")
two = lambda s: sum(1 for q in s if 0 in q)
print(f"author's lists: baseline {len(base)}, (2^11,3^6) {len(l11)}, (2^12,3^7) {len(l12)}; "
      f"two-support entries {two(base)}, {two(l11)}, {two(l12)}")
check("nested lists 14,663 > 14,634 > 14,630, two-support entries 103 in all three",
      l12 <= l11 <= base and (len(base), len(l11), len(l12)) == (14663, 14634, 14630) and two(base) == two(l11) == two(l12) == 103)
mine11 = removed_list("precision_probe.out", "probe-11-6")
mine12 = removed_list("part6_precision_12_6.out")
check(f"(2^11,3^6): author's removed set equals the referee's ({len(mine11)})", base - l11 == mine11)
check(f"(2^12,3^6), referee: {len(mine12)} removed = the 29 above plus (35,22,51), all inside the author's (2^12,3^7) removals",
      mine12 == mine11 | {(35, 22, 51)} and mine12 <= base - l12)
print("author's (2^12,3^7) removals not replayed by the referee:", sorted((base - l12) - mine12))
extra = sorted(l11 - l12)
print("removed between the two precisions:", extra)
check("these are (32,19,41), (16,23,47), (35,22,51), (55,47,62), all of full support",
      set(extra) == {(32, 19, 41), (16, 23, 47), (35, 22, 51), (55, 47, 62)} and all(0 not in q for q in extra))
print("part6_census_compare.py: all checks passed" if not FAILED else f"part6_census_compare.py: {FAILED} FAILURES")
