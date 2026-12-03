#!/usr/bin/env python3
"""Referee: spot-check five rows of squares/profiles/remaining-two-support-74.csv (PART6 §1) against values
derived here: boundary expressions and type, centre root, middle degree (a^2+b^2-2)/4 in T, the multiset of
factor degrees (Part 7 table / CM for endpoints), and the smallest genus floor((e-1)/2).
python3 -B part6_rows.py  (from this folder)"""
import csv
from math import isqrt

ROWS = {"(0, 5, 7)": None, "(0, 7, 17)": None, "(0, 49, 41)": None, "(1, 0, 41)": 29, "(17, 0, 73)": 53}
FAILED = 0


def sq(n):
    return n >= 0 and isqrt(n) ** 2 == n


with open("../../squares/profiles/remaining-two-support-74.csv") as fh:
    rows = {r["profile"]: r for r in csv.DictReader(fh)}
print(f"rows in the table: {len(rows)}")
for prof, p in ROWS.items():
    r = rows[prof]
    x, y, z = eval(prof)
    if y == 0:                                   # endpoint (a,0,b)
        a, b = x, z
        c2 = (a * a + b * b) // 2
        c = isqrt(c2)
        e = (p - 1) // 4
        degs = sorted([e, e, p * e, p * e])
        btype = "endpoint mean" if sq(c2) else "?"
        exprs = (str(c2), str(c2))
    else:                                        # adjacent (0,b,a)
        b, a = y, z
        dexp, rexp = 2 * b * b - a * a, 2 * a * a - b * b
        btype = "direct" if sq(dexp) else ("reversed" if sq(rexp) else "none")
        degs = [(a * a + b * b - 2) // 4]
        exprs = (str(dexp), str(rexp))
    total = (a * a + b * b - 2) // 4
    genus = (min(degs) - 1) // 2
    tag = " ".join(f"{d}:{degs.count(d)}" for d in sorted(set(degs)))
    got = (r["direct_expression"], r["reversed_expression"], r["square_boundary"],
           r["factor_degrees_with_multiplicities"], r["smallest_computed_descent_genus"])
    ok = (sum(degs) == total and str(genus) == r["smallest_computed_descent_genus"]
          and r["factor_degrees_with_multiplicities"].split() == tag.split()
          and r["square_boundary"].startswith(btype)
          and (r["direct_expression"], r["reversed_expression"]) == exprs)
    if not ok:
        FAILED += 1
    print(("OK   " if ok else "FAIL ") + f"{prof}: derived boundary {btype} {exprs}, degrees {tag} (sum {total}), "
          f"smallest genus {genus}{'' if y else f', c = {c}'}; table {got}")
print("part6_rows.py: all checks passed" if not FAILED else f"part6_rows.py: {FAILED} FAILURES")
