"""Referee range-sensitivity check for PART4 §6.

small_differences.py enumerates t = a/b with |a|, b <= 511, which needs the Prior rational lower
correction -0.5216 (hhat - h_W(t)/6 >= -0.5216). With only the constant 0.677 refereed in this
repository, the range must be |a|, b <= floor(exp(6*(1/2 + 0.677))) = 1166. This script reruns the
author's certified enumeration and triple test (their own functions, so it is not independent) on
the larger range and reports whether any new curve or triple appears.

Run from the repository root:  nice -n 19 python3 -B reviews/gram-cone/p23_part4_range.py
"""
import sys
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import exp, gcd, isqrt, prod
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "classical/gram-cone"))
from coupled_depths import SCALE  # noqa: E402
from small_differences import exponents, minus, model, small_height  # noqa: E402

N = int(exp(6 * (0.5 + 0.677)))
assert N == 1166


def survivors(bound):
    models = defaultdict(dict)
    for b in range(1, bound + 1):
        for a in range(-bound, bound + 1):
            if a in (0, -b) or gcd(a, b) != 1:
                continue
            interval = small_height(a, b)
            if interval is None or interval[0] >= SCALE // 2:
                continue
            B, (x, y) = model(a, b)
            assert y * y == x**3 + B
            if a in (8 * b, -4 * b):
                interval = (0, 0)
            for sign in (-1, 1):
                models[B][x, sign * y] = interval
    found = {}
    for B, pts in models.items():
        if B > 0 and isqrt(B) ** 2 == B:
            for sign in (-1, 1):
                pts[F(0), F(sign * isqrt(B))] = (0, 0)
        if all(e % 3 == 0 for e in exponents(B).values()):
            root = prod(p ** (e // 3) for p, e in exponents(B).items())
            pts[F(root if B < 0 else -root), F(0)] = (0, 0)
        best = None
        for P, Q in combinations(pts, 2):
            R = minus(P, Q)
            if R in pts:
                lo = max(pts[X][0] for X in (P, Q, R))
                hi = max(pts[X][1] for X in (P, Q, R))
                if hi > 0:
                    best = lo if best is None else min(best, lo)
        if best is not None:
            found[B] = best
    return len(models), sum(map(len, models.values())), found


if __name__ == "__main__":
    for bound in (511, N):
        n, npts, found = survivors(bound)
        print(f"|a|, b <= {bound}: {n} models, {npts} retained points; curves with a triple: {sorted(found)}")
