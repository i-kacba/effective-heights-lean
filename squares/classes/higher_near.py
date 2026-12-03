"""Find configurations completed from two full rows in the rank-three census."""

import argparse
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import isqrt, lcm
from pathlib import Path

from near import grid, passes, prefilter
from search import add, exact_x, multiply, rank_rows, square


def values(row, radius):
    n = row["n"]
    digits = range(-radius, radius+1)
    axes = [{i: multiply(n, 2*i, tuple(map(Q, basis))) for i in digits}
            for basis in row["basis"]]
    result = {}
    for a, b, c in product(digits, repeat=3):
        if (a,b,c) > (0,0,0):
            result[a,b,c] = add(n, add(n, axes[0][a], axes[1][b]), axes[2][c])[0]
    assert len(set(result.values())) == len(result) == ((2*radius+1)**3-1)//2
    return result


def census(row, radius, minimum):
    n = row["n"]
    points = values(row, radius)
    labels, centres = list(points), list(points.values())
    reductions = prefilter(n, centres) if minimum == 8 else None
    tested = 0
    hits = {}
    for i, j in combinations(range(len(labels)), 2):
        x, y = centres[i], centres[j]
        for mode in range(3):
            if reductions and not passes(reductions, i, j, mode):
                continue
            tested += 1
            targets = ((x+y)/2, 2*x-y, 2*y-x)
            entries = grid(n, x, y, targets[mode])
            if entries is None or (minimum == 6 and min(entries) <= 0):
                continue
            k = 6 + sum(square(z) for z in entries[-3:])
            if k >= minimum:
                hits[labels[i], labels[j], mode] = k
    return len(labels), tested, hits


def direct(row, radius, minimum):
    # Independent literal layout and all nine square tests. Compute points
    # one by one and try each pair of indices on the additive array.
    n = row["n"]
    keys = [w for w in product(range(-radius,radius+1), repeat=3) if w > (0,0,0)]
    coords = {w:exact_x(row,*w) for w in keys}
    hits = {}
    for u,v in combinations(keys,2):
        x,y = coords[u],coords[v]
        for mode,(i,j) in enumerate(((-1,1),(0,1),(-1,0))):
            S = (y-x)/(j-i)
            m = x-i*S
            cells = [m+a*S+b*n for a,b in product((-1,0,1),repeat=2)]
            if len(set(cells)) != 9 or (minimum == 6 and min(cells) <= 0):
                continue
            count = sum(z >= 0 and isqrt(z.numerator)**2 == z.numerator
                        and isqrt(z.denominator)**2 == z.denominator for z in cells)
            if count >= minimum:
                hits[u,v,mode] = count
    return hits


def example(row, hit):
    u,v,mode = hit
    x,y = exact_x(row,*u), exact_x(row,*v)
    cells = grid(row["n"], x, y, ((x+y)/2, 2*x-y, 2*y-x)[mode])
    k = (2 if mode == 0 else 1)*lcm(isqrt(x.denominator), isqrt(y.denominator))
    entries = [v*k*k for v in cells]
    assert all(v.denominator == 1 for v in entries)
    return k, [int(v) for v in entries]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("radius", type=int)
    parser.add_argument("--minimum", type=int, choices=(6,8), default=8)
    parser.add_argument("--direct", action="store_true")
    args = parser.parse_args()
    assert not args.direct or args.radius <= 2
    rows = rank_rows(Path(__file__).parent/"ranks-5000.jsonl", 3)
    total = Counter()
    seen = screened = 0
    for row in rows:
        size, tested, hits = census(row,args.radius,args.minimum)
        if args.direct:
            assert hits == direct(row,args.radius,args.minimum)
        trial = 3*size*(size-1)//2
        seen += trial
        screened += tested
        counts = Counter(hits.values())
        total.update(counts)
        print("class", row["n"], "trials", trial, "exact-tests", tested,
              "counts", *(counts[i] for i in (6,7,8,9)), flush=True)
        for k in sorted(counts):
            best = min((example(row,hit),hit) for hit,d in hits.items() if d == k)
            (scale, cells),(a,b,mode) = best
            print("example", row["n"], k, a, b, mode, "scale", scale, *cells, flush=True)
    print("radius",args.radius,"minimum",args.minimum,"total", seen,screened,
          *(total[i] for i in (6,7,8,9)),"direct",int(args.direct),flush=True)


if __name__ == "__main__":
    main()
