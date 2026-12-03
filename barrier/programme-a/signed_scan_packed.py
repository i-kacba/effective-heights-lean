"""Extend the exact distinct-cell scan with one packed entry per cube gap."""

import argparse
from itertools import combinations, permutations
from math import gcd
import resource
import sys
from time import monotonic

import numpy as np

from signed_scan import canonical, has_three_conics


def grids(bound):
    entries = [n for n in range(-bound, bound + 1) if n]
    cubes = np.array([n ** 3 for n in entries], dtype=np.int64)
    roots = dict(zip(map(int, cubes), entries))
    count = len(entries)
    width = (count - 1).bit_length()
    mask = (1 << width) - 1
    if (2 * bound ** 3) << width >= 2 ** 63 - mask:
        raise ValueError("the bound exceeds the packed 64-bit range")

    gaps = np.empty(count * (count - 1) // 2, dtype=np.int64)
    position = 0
    for i, cube in enumerate(cubes[:-1]):
        following = cubes[i + 1:]
        gaps[position:position + len(following)] = ((following - cube) << width) | i
        position += len(following)
    gaps.sort()

    def starts(gap):
        begin = gaps.searchsorted(gap << width)
        end = gaps.searchsorted((gap + 1) << width)
        return [int(cubes[int(key) & mask]) for key in gaps[begin:end]]

    seen = set()
    previous_gap = None
    for begin in range(0, len(gaps) - 2, 1_000_000):
        end = min(begin + 1_000_000, len(gaps) - 2)
        left = gaps[begin:end] >> width
        right = gaps[begin + 2:end + 2] >> width
        for key in left[left == right]:
            gap = int(key)
            if gap == previous_gap:
                continue
            previous_gap = gap
            for a, b, c in combinations(starts(gap), 3):
                for other in starts(b - a):
                    shift = other - a
                    if shift <= gap or c + shift not in roots:
                        continue
                    board = tuple(tuple(roots[v+d] for v in (a, b, c)) for d in (0, gap, shift))
                    cells = tuple(v for row in board for v in row)
                    if len(set(cells)) == 9 and gcd(*cells) == 1:
                        representative = canonical(board)
                        if representative not in seen:
                            seen.add(representative)
                            yield representative


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bound", type=int)
    args = parser.parse_args()
    if args.bound < 1:
        parser.error("bound must be positive")
    start = monotonic()
    permutations3 = tuple(permutations(range(3)))
    count = 0
    matches = set()
    for additive in grids(args.bound):
        count += 1
        for raw in (additive, tuple(zip(*additive))):
            for rows in permutations3:
                for cols in permutations3:
                    board = tuple(tuple(raw[rows[(r+c) % 3]][cols[(r-c) % 3]]
                                        for c in range(3)) for r in range(3))
                    if has_three_conics(board):
                        opposite = tuple(tuple(-v for v in row) for row in board)
                        matches.add(min(board, opposite))
    print("bound", args.bound, "distinct primitive grids up to transpose and permutations", count)
    print("three-conic witnesses up to common sign", len(matches))
    for board in sorted(matches):
        print(board)
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform == "darwin":
        rss //= 1024
    print(f"elapsed {monotonic()-start:.3f}s, peak RSS {rss} KiB")
