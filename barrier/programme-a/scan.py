"""Enumerate positive additive grids with nine distinct values and at least eight cubes."""

import argparse
import csv
import itertools
import sys
from collections import defaultdict


def canonical(board):
    # Monotonicity orders the rows and columns uniquely in the additive layout.
    rows = sorted(tuple(sorted(row)) for row in board)
    direct = tuple(itertools.chain.from_iterable(rows))
    transposed = tuple(itertools.chain.from_iterable(zip(*rows)))
    return min(direct, transposed)


def scan(bound):
    roots = {i**3: i for i in range(1, bound + 1)}
    pairs = defaultdict(list)
    for a, b in itertools.combinations(roots, 2):
        pairs[b - a].append(a)

    grids = set()
    for gap, starts in pairs.items():
        for first in itertools.combinations(starts, 3):
            second = tuple(a + gap for a in first)
            if len(set(first + second)) != 6:
                continue
            shifts = {candidate - a for a, b in itertools.combinations(first, 2)
                      for candidate in pairs[b - a]}
            for shift in shifts - {0, gap}:
                third = tuple(a + shift for a in first)
                board = first + second + third
                if min(third) <= 0 or max(third) > bound**3 or len(set(board)) != 9:
                    continue
                grids.add(canonical((first, second, third)))
    return [tuple(roots.get(value, -value) for value in board) for board in sorted(grids)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bound", type=int, help="upper bound on all nine cube values to the power 1/3")
    args = parser.parse_args()
    writer = csv.writer(sys.stdout, lineterminator="\n")
    for index, row in enumerate(scan(args.bound), 1):
        writer.writerow((index, *row))
