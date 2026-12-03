"""Certified height coverage, then modular packets and the refereed grid search."""

import argparse
from fractions import Fraction as Q
from math import gcd, isqrt, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "wildcard"))
from grid_search import add, grids


LOG2_LOW = Q(693147180559, 10**12)
LOG2_HIGH = Q(693147180560, 10**12)
P = 1152921504606847009  # GP isprime(P) = 1
DATA = {
    68: (((-8, 24), (16, 72)), Q(22, 100), 513069688043272976),
    181: (((12, 68), (Q(220, 9), Q(3572, 27))), Q(93, 100), 548864877302037079),
    199: (((Q(249, 4), Q(3955, 8)), (Q(2041, 225), Q(211589, 3375))), Q(28, 10), 549350943894582055),
}


def cube_root_floor(n):
    lo, hi = 0, 1 << ((n.bit_length() + 2) // 3)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid**3 <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo


def height_interval(k, x, depth=4):
    t = x**3 / k
    a, b = t.numerator, t.denominator
    for _ in range(depth):
        a, b = a * (a - 8*b)**3, 64*b * (a + b)**3
        divisor = gcd(a, b)
        a, b = a // divisor, b // divisor
    bits = max(abs(a), abs(b)).bit_length()
    # |hhat - h(t)/6| < 1 on every positive sextic twist.
    dilate = 4**depth
    return ((bits-1)*LOG2_LOW/(6*dilate) - Q(1, dilate),
            bits*LOG2_HIGH/(6*dilate) + Q(1, dilate))


def height_floor(k, floor):
    # h(t)/6 - hhat <= log(72)/6 < 0.72.
    m = (6 * (floor + Q(72, 100))) // LOG2_LOW + 1
    limit = 2**m
    count = 0
    for b in range(1, cube_root_floor(isqrt(limit)) + 1):
        cap = cube_root_floor(k * limit)
        for a in range(-cap, cap + 1):
            if gcd(a, b) != 1:
                continue
            t = Q(a**3, k * b**6)
            if max(abs(t.numerator), t.denominator) > limit:
                continue
            y2 = a**3 + k * b**6
            if y2 >= 0 and isqrt(y2)**2 == y2:
                count += 1
                assert height_interval(k, Q(a, b*b))[0] > floor
    return count


def scale(point, n, plus=add):
    if n < 0:
        point = point[0], -point[1]
        n = -n
    result = None
    while n:
        if n & 1:
            result = plus(result, point)
        n >>= 1
        if n:
            point = plus(point, point)
    return result


def finite_add(left, right):
    if left is None:
        return right
    if right is None:
        return left
    x, y = left
    z, w = right
    if x == z and (y+w) % P == 0:
        return None
    if x == z:
        slope = (3*x*x) * pow(2*y % P, -1, P) % P
    else:
        slope = (w-y) * pow((z-x) % P, -1, P) % P
    result = (slope*slope - x - z) % P
    return result, (slope*(x-result)-y) % P


def modulo(x):
    return x.numerator * pow(x.denominator % P, -1, P) % P


def tables(point, bound):
    points = [None]
    for _ in range(bound):
        points.append(finite_add(point, points[-1]))
    return {i: p for i, p in enumerate(points)} | {
        -i: (p[0], -p[1] % P) for i, p in enumerate(points) if i
    }


def ball(d, cap, raw):
    k = 16*d
    a, b = tuple(tuple(map(Q, point)) for point in raw)
    u = height_interval(k, a[0])
    v = height_interval(k, b[0])
    plus = height_interval(k, add(a, b)[0])
    minus = height_interval(k, add(a, (b[0], -b[1]))[0])
    cross = (plus[0]-minus[1])/4, (plus[1]-minus[0])/4
    radius = (cross[1]-cross[0])/2
    diag1, diag2 = u[0]-radius, v[0]-radius
    off = (cross[0]+cross[1])/2

    den = lcm(diag1.denominator, diag2.denominator, off.denominator)
    aa, bb, cc = (int(x*den) for x in (diag1, off, diag2))
    det = aa*cc-bb*bb
    assert aa > 0 and det > 0
    xbound = isqrt(cap*den*cc//det)
    ybound = isqrt(cap*den*aa//det)
    indices = [
        (i,j) for i in range(-xbound,xbound+1) for j in range(-ybound,ybound+1)
        if (i or j) and aa*i*i+2*bb*i*j+cc*j*j <= cap*den
    ]
    return a, b, indices, (xbound, ybound), u[1]+v[1]


def packet_candidates(a, b, indices, limits, root):
    first = tables(tuple(map(modulo, a)), limits[0])
    second = tables(tuple(map(modulo, b)), limits[1])
    values = {}
    for i, j in indices:
        mark = finite_add(first[i], second[j])
        assert mark is not None, "change the good prime to avoid O"
        y = mark[1]
        assert (y-root) % P and (y+root) % P, "change the good prime to avoid the pole"
        value = (y+root)*pow((y-root) % P, -1, P) % P
        assert value not in values, "change the good prime to avoid collisions"
        values[value] = (i, j)
    inverses = [(pow(u,-1,P), ij) for u, ij in values.items()]
    active = set()
    count = 0
    # Loop over all unordered pairs, with repetitions; retain false positives.
    products = map(lambda z: z[0], inverses)
    for offset, inverse in enumerate(products):
        for j in range(offset, len(inverses)):
            other, v = inverses[j]
            third = values.get(inverse*other % P)
            if third is not None:
                active.update((third, v, inverses[offset][1]))
                count += 1
    return active, count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("height", type=int)
    parser.add_argument("--full", action="store_true", help="skip the modular packet prefilter")
    parser.add_argument("--class", dest="d", type=int, choices=DATA)
    args = parser.parse_args()
    for d, (raw, floor, root) in DATA.items():
        if args.d is not None and d != args.d:
            continue
        k = 16*d
        assert (root**2-k) % P == 0
        assert all(y*y == x**3+k for x,y in raw)
        count = height_floor(k, floor)
        a, b, indices, limits, sum_height_upper = ball(d, args.height, raw)
        assert sum_height_upper < 4*floor
        print(f"d={d} h0={args.height} floor_checks={count} bounds={limits} ball_superset={len(indices)}", flush=True)
        active, pairs = (indices, "all") if args.full else packet_candidates(a,b,indices,limits,root)
        points = [add(scale(a,i),scale(b,j)) for i,j in active]
        hits = set(grids(d, points))
        print(f"d={d} modular_pairs={pairs} points_to_grid_search={len(points)} distinct_grids={len(hits)}", flush=True)
        for grid in sorted(hits):
            print(grid)


if __name__ == "__main__":
    main()
