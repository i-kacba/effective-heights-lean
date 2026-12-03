"""Referee's check of the tangent data in PART2 section 5 (local branches at split primes).

At the rational point (d,s) = (1,0) of F_c = 0, w(0) = F_d/F_s, and 1 - w(0), 1 + w(0) must be
nonzero rational squares (with w(0) != 0, +-1).  Uses the referee's plane equations (plane.py).
Usage: python3 -B part2_tangent.py
"""

from fractions import Fraction
from math import isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from plane import multiples, plane


def is_square(q):
    return q > 0 and isqrt(q.numerator)**2 == q.numerator and isqrt(q.denominator)**2 == q.denominator


def main():
    mult = multiples(5)
    for prof, want in (((2, 3, 5), Fraction(-840, 841)), ((2, 5, 3), Fraction(120, 169))):
        _, fac = plane(prof, mult).factor()
        f, = [g for g, e in fac if g.total_degree() > 1]
        t = {(int(i), int(j)): int(c) for (i, j), c in f.terms()}
        F = sum(c for (i, j), c in t.items() if j == 0)
        Fd = sum(c*i for (i, j), c in t.items() if j == 0)
        Fs = sum(c for (i, j), c in t.items() if j == 1)
        w = Fraction(Fd, Fs)
        print(prof, "F(1,0) =", F, " w(0) =", w, " 1-w =", 1 - w, " 1+w =", 1 + w)
        assert F == 0 and Fs != 0 and w == want and w not in (0, 1, -1)
        assert is_square(1 - w) and is_square(1 + w)


if __name__ == "__main__":
    main()
