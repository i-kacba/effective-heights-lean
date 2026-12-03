"""Look for exactly eight distinct squares using two complete rows in a box."""

import argparse
from fractions import Fraction
from itertools import combinations
from pathlib import Path

from search import add, exact_x, is_prime, rank_two, square


def abscissae(row, radius):
    n = row["n"]
    axes = []
    for xy in row["basis"]:
        g = tuple(map(Fraction, xy))
        step = add(n, g, g)
        points = {0: None}
        for i in range(1, radius+1):
            p = add(n, points[i-1], step)
            points[i] = p
            points[-i] = p[0], -p[1]
        axes.append(points)
    return {(a, b): add(n, axes[0][a], axes[1][b])[0]
            for a in range(radius+1) for b in range(-radius, radius+1)
            if (a, b) > (0, 0)}


def grid(n, x, y, target):
    entries = [v + j*n for v in (x, y, target) for j in (-1, 0, 1)]
    if len(set(entries)) == 9:
        return entries
    return None


def prefilter(n, values):
    reductions = []
    for p in (p for p in range(7, 120) if is_prime(p) and n % p):
        squares = {i*i % p for i in range(p)}
        masks = [sum(1 << i for i, j in enumerate((-1, 0, 1)) if (k+j*n) % p in squares)
                 for k in range(p)]
        coords = [x.numerator * pow(x.denominator, -1, p) % p if x.denominator % p else None
                  for x in values]
        reductions.append((p, (p+1)//2, masks, coords))
    return reductions


def passes(reductions, a, b, mode):
    mask = 7
    for p, inv2, masks, coords in reductions:
        x, y = coords[a], coords[b]
        if x is None or y is None:
            continue
        if mode == 0:
            z = (x+y)*inv2 % p
        elif mode == 1:
            z = (2*x-y) % p
        else:
            z = (2*y-x) % p
        mask &= masks[z]
        if mask.bit_count() < 2:
            return False
    return True


def search(row, radius):
    n = row["n"]
    points = abscissae(row, radius)
    labels, values = list(points), list(points.values())
    assert len(set(values)) == len(values)
    reductions = prefilter(n, values)
    kept = exact_rows = near = 0
    hits = set()
    for i, j in combinations(range(len(values)), 2):
        x, y = values[i], values[j]
        for mode in range(3):
            if not passes(reductions, i, j, mode):
                continue
            kept += 1
            targets = ((x+y)/2, 2*x-y, 2*y-x)
            entries = grid(n, x, y, targets[mode])
            if entries is None:
                continue
            result = sum(square(v) for v in entries[-3:])
            if result >= 2:
                hits.add((labels[i], labels[j], mode, result))
                print("near-hit", n, labels[i], labels[j], mode, result, flush=True)
                near += result == 2
                exact_rows += result == 3
    return len(values), kept, near, exact_rows, hits


def direct(row, radius):
    # Literal unscreened check, using separately computed rational coordinates.
    n = row["n"]
    labels = [(a, b) for a in range(radius+1) for b in range(-radius, radius+1) if (a, b) > (0, 0)]
    result = set()
    for a, b in combinations(labels, 2):
        x, y = exact_x(row, *a), exact_x(row, *b)
        for i, z in enumerate(((x+y)/2, 2*x-y, 2*y-x)):
            values = [v + j*n for v in (x, y, z) for j in (-1, 0, 1)]
            if len(set(values)) != 9:
                continue
            count = sum(square(v) for v in values)
            if count >= 8:
                result.add((a, b, i, count-6))
    return result


def seven_control(row):
    # Bremner's seven-square configuration on the step class 154.
    x, y = exact_x(row, 0, 1), exact_x(row, 1, 0)
    assert (x, y) == (Fraction(373**2, 30**2), Fraction(425**2, 30**2))
    entries = grid(154, x, y, 2*y-x)
    assert sum(square(v) for v in entries) == 7
    assert not passes(prefilter(154, [x, y]), 0, 1, 2)
    print("seven-square control", 154, (0, 1), (1, 0), "scaled entries",
          *(int(30**2*v) for v in entries), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("radius", type=int)
    parser.add_argument("--table", type=Path, default="squares/classes/table.jsonl")
    parser.add_argument("--direct", action="store_true")
    args = parser.parse_args()
    assert not args.direct or args.radius <= 3
    stats = [0, 0, 0, 0]
    for row in rank_two(args.table):
        if args.direct and row["n"] == 154:
            seven_control(row)
        size, kept, near, exact, hits = search(row, args.radius)
        if args.direct:
            assert hits == direct(row, args.radius), row["n"]
        trials = 3*size*(size-1)//2
        stats = [x+y for x, y in zip(stats, (trials, kept, near, exact))]
        print("class", row["n"], "trials", trials, "modular", kept, "eight", near, "nine", exact, flush=True)
    print("radius", args.radius, "totals", *stats, "direct", int(args.direct), flush=True)


if __name__ == "__main__":
    main()
