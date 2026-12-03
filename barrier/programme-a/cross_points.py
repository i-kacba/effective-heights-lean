"""Search the torus of the frozen crosses through the small-height near-squares."""

import argparse
import csv
from fractions import Fraction
from math import gcd


def cube_root_integer(n):
    if n < 0:
        root = cube_root_integer(-n)
        return None if root is None else -root
    lo, hi = 0, 1 << ((n.bit_length() + 2) // 3)
    while lo < hi:
        mid = (lo + hi) // 2
        if mid**3 < n:
            lo = mid + 1
        else:
            hi = mid
    return lo if lo**3 == n else None


def cube_root(q):
    numerator = cube_root_integer(q.numerator)
    denominator = cube_root_integer(q.denominator)
    if numerator is None or denominator is None:
        return None
    return Fraction(numerator, denominator)


def cross_constants(roots):
    g = [[roots[3*((r+c)%3)+(r-c)%3] for c in range(3)] for r in range(3)]
    hole_r, hole_c = next((r, c) for r in range(3) for c in range(3) if g[r][c] < 0)
    g = [[g[(r+hole_r)%3][(c+hole_c)%3] for c in range(3)] for r in range(3)]
    m = Fraction(g[1][2], g[2][1])
    n = Fraction(g[2][2], g[1][1])
    a = Fraction(g[1][0]*g[2][0], g[1][1]*g[2][1])
    d = Fraction(g[0][1]*g[0][2], g[1][1]*g[2][1])
    assert a**3 - d**3 == (1-m**3)*(1-n**3)
    return g, m, n, a, d


def complete(j, m, n, a, d):
    denominator = a**3 - (m**3-1)*j
    if denominator == 0:
        return None
    L = j*(j+1-n**3)/denominator
    h = j+(m**3-1)*L
    z = L+n**3-j
    if not L or not j or not h or not z:
        return None
    l, v, w, u = map(cube_root, (L, j, h, z))
    if l is None or v is None or w is None or u is None:
        return None
    return (u, w, d*l/w, v, Fraction(1), m*l, a*l/v, l, n)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bound", type=int, help="bound on the height of the signed root g10/g11")
    args = parser.parse_args()
    with open("small.csv", newline="") as stream:
        for line in csv.reader(stream):
            index, *roots = map(int, line)
            seed, m, n, a, d = cross_constants(roots)
            j = Fraction(seed[1][0], seed[1][1])**3
            L = j*(j+1-n**3)/(a**3-(m**3-1)*j)
            assert L == Fraction(seed[2][1], seed[1][1])**3
            z = L+n**3-j
            assert z == Fraction(-seed[0][0], seed[1][1]**3)
            points = []
            for den in range(1, args.bound+1):
                for num in range(-args.bound, args.bound+1):
                    if not num or gcd(num, den) != 1:
                        continue
                    point = complete(Fraction(num, den)**3, m, n, a, d)
                    if point is not None:
                        points.append(tuple(map(str, point)))
            print(index, *(str(x) for x in (m, n, a, d)), len(points), points)
