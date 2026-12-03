"""Referee check of the data-table claims in section 5 of the report.

Each CSV row: id, nine additive-layout roots, the hole given as minus the
missing (non-cube) value.  Two rows are identified if their nine cube values in
semi-magic order agree up to a positive rational cube scale and one of the 72
row/column permutations with transpose.  Also checks that every grid is
semi-magic, positive, has nine distinct values and exactly one non-cube.
"""

import csv
import itertools
import sys
from math import gcd

SRC = "../../barrier/programme-a/"


def icbrt(n):
    r = round(n ** (1 / 3))
    for c in (r - 1, r, r + 1):
        if c**3 == n:
            return c
    return None


def values(roots):
    h = [roots[0:3], roots[3:6], roots[6:9]]
    g = [[h[(i + j) % 3][(i - j) % 3] for j in range(3)] for i in range(3)]
    return [[-x if x < 0 else x**3 for x in row] for row in g]


def canonical(V):
    flat = [x for row in V for x in row]
    d = 0
    for x in flat:
        d = gcd(d, x)
    V = [[x // d for x in row] for row in V]
    best = None
    for pr in itertools.permutations(range(3)):
        for pc in itertools.permutations(range(3)):
            for tr in (False, True):
                W = [[V[pr[i]][pc[j]] for j in range(3)] for i in range(3)]
                if tr:
                    W = [list(x) for x in zip(*W)]
                key = tuple(x for row in W for x in row)
                best = key if best is None or key < best else best
    return best


def load(name):
    out = []
    with open(SRC + name, newline="") as stream:
        for row in csv.reader(stream):
            roots = list(map(int, row[1:]))
            V = values(roots)
            s = sum(V[0])
            assert all(sum(r) == s for r in V) and all(sum(c) == s for c in zip(*V)), row
            flat = [x for r in V for x in r]
            assert min(flat) > 0 and len(set(flat)) == 9, row
            noncubes = sum(icbrt(x) is None for x in flat)
            assert sum(x < 0 for x in roots) == 1 and noncubes == 1, (row, noncubes)
            out.append(canonical(V))
    return out


a227 = load("archive.csv")
a400 = load("archive400.csv")
small = load("small.csv")
print("archive.csv rows:", len(a227), "distinct classes:", len(set(a227)))
print("archive400.csv rows:", len(a400), "distinct classes:", len(set(a400)),
      "all in archive:", set(a400) <= set(a227))
print("small.csv rows:", len(small), "distinct classes:", len(set(small)),
      "all in archive:", set(small) <= set(a227))
print("total records:", len(a227) + len(a400) + len(small))
