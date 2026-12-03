#!/usr/bin/env python3
"""Exhaustive search by central square root using Pythagorean triples."""

from argparse import ArgumentParser
from math import gcd, isqrt


def central_offsets(limit):
    """Sets of positive D with e^2-D and e^2+D positive integer squares."""
    offsets = {}
    primitive_triples = 0
    inserted = 0
    for u in range(2, isqrt(limit-1)+1):
        for v in range(1+(u&1), min(u-1, isqrt(limit-u*u))+1, 2):
            if gcd(u, v) != 1:
                continue
            primitive_triples += 1
            hyp = u*u+v*v
            gap = 4*u*v*(u*u-v*v)
            for k, e in enumerate(range(hyp, limit+1, hyp), 1):
                offsets.setdefault(e, set()).add(k*k*gap)
                inserted += 1
    assert sum(map(len, offsets.values())) == inserted
    return offsets, primitive_triples, inserted


def search(limit):
    offs, triples, count = central_offsets(limit)
    pair_tests = 0
    boards = []
    for e, values in sorted(offs.items()):
        if len(values) < 4:
            continue
        ordered = sorted(values)
        for k, d in enumerate(ordered):
            for s in ordered[:k]:
                if d == 2*s:
                    continue
                pair_tests += 1
                if d+s in values and d-s in values:
                    boards.append((e, d, s))
    print("Verified through e", limit)
    print("Primitive Pythagorean triples", triples)
    print("Centres with an offset", len(offs), "and (centre, offset) pairs", count)
    print("Distinct positive step pairs tested", pair_tests)
    print("Boards up to reversal and axis exchange", boards)
    return boards


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--limit", type=int, default=2**18)
    args = parser.parse_args()
    if args.limit < 2:
        parser.error("limit must be at least two")
    if search(args.limit):
        raise SystemExit(1)

