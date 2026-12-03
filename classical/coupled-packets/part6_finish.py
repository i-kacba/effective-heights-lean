"""Replay the remaining first failures and write each algebraic certificate."""
from argparse import ArgumentParser
from ast import literal_eval
from collections import Counter
from itertools import product
from time import process_time

from part5_filter import (
    cayley, final_algebra, get_basis, identify, multiples, order,
    pair_conflict, split_local, torsion_at_split,
    PACKETS,
)


def small_twist_ranks():
    from cypari2 import Pari

    pari = Pari()
    for B, upper, torsion in ((16, 0, 3), (-27, 0, 2), (8, 1, 2)):
        curve = pari.ellinit([0, B])
        bounds = tuple(map(int, pari.ellrank(curve)[:2]))
        subgroup = int(pari.elltors(curve)[0])
        assert bounds[1] == upper and subgroup == torsion, (B, bounds, subgroup)
        print(B, bounds, subgroup)


def early(board, m):
    if pair_conflict(board, m):
        return "pair-Cayley"
    if m == 1:
        _, reason, _ = cayley(board)
        if reason != "undecided":
            return reason
        if multiples(board) is not None or identify(get_basis(board)) is not None:
            return "multiple-map"
        if not order(board):
            return "real-Cayley"
    return None


def flex_descent(board):
    return any(all(sum(a*board[i][0]+b*board[i][1]+board[i][2] for i in line)%3==0
                   for line in PACKETS) for a,b in product(range(3),repeat=2))


def split(board, m):
    for p in (7, 13, 19, 31, 37, 43):
        if not (split_local(board, p) if m == 1 else torsion_at_split(board, m, p)):
            return f"split:{p}"
    return None


def main():
    import sys

    parser = ArgumentParser()
    parser.add_argument("m", type=int, choices=(1, 2, 3))
    parser.add_argument("stage", choices=("ranks", "earlier", "split", "algebra", "repeats", "descent"))
    args = parser.parse_args()
    m = args.m
    if args.stage == "ranks":
        small_twist_ranks()
        return
    counts = Counter()
    started = process_time()
    for line in sys.stdin:
        if not line.startswith("("):
            continue
        board = literal_eval(line)
        if args.stage == "repeats":
            reason = "torsion-repeat" if m > 1 and len(set(board)) < 9 else None
        elif args.stage == "descent":
            reason = "flex-descent" if m == 3 and not flex_descent(board) else None
        elif args.stage == "earlier":
            reason = early(board, m)
        elif args.stage == "split":
            reason = split(board, m)
        else:
            reason, witness = final_algebra(board, m)
            print(board, reason, witness, flush=True)
        counts[reason or "pass"] += 1
        if reason is None:
            print(board)
    print(args.stage, dict(counts), "CPU seconds", round(process_time() - started, 3), file=sys.stderr)


if __name__ == "__main__":
    main()
