#!/usr/bin/env python3
"""Count the rounding menu of squares/exceptional/REPORT.md, section 5.2.

A row is eligible if it is the nearest-integer rounding of some real vector of
Euclidean length 4 in R^3, i.e. the closed cube w + [-1/2, 1/2]^3 meets the
sphere of radius 4.  Exact rational arithmetic (squared distances).
"""
from fractions import Fraction as Fr
from itertools import product

def cube_min_max_sq(w):
    lo = hi = Fr(0)
    for c in w:
        a, b = Fr(c) - Fr(1, 2), Fr(c) + Fr(1, 2)
        lo += 0 if a <= 0 <= b else min(a * a, b * b)
        hi += max(a * a, b * b)
    return lo, hi

rows = [w for w in product(range(-5, 6), repeat=3)
        if cube_min_max_sq(w)[0] <= 16 <= cube_min_max_sq(w)[1]]
norms = sorted({sum(c * c for c in w) for w in rows})
print("eligible rows:", len(rows), "up to sign:", len(rows) // 2)
print("squared norms occurring:", norms)
print("entries within [-4,4]:", all(max(map(abs, w)) <= 4 for w in rows))
# menu of unordered pairs of rows up to sign (one row per axis)
print("menu size (pairs up to sign):", (len(rows) // 2) ** 2)
# rows with a zero entry (possible only for relations supported on <= 2 coordinates
# after rounding; kept in the menu)
print("rows with a zero entry:", sum(1 for w in rows if 0 in w))
# D = L - M positivity over the whole menu, N = 6: L^2 = 32uv, L.M = 80(u+v), M^2 = 480
worst = min(32*u*v - 160*(u+v) + 480 for u in norms for v in norms)
worst2 = min(32*u*v - 80*(u+v) for u in norms for v in norms)
print("min D^2 =", worst, " min D.L =", worst2)
