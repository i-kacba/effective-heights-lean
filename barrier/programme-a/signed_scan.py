"""Exhaustive primitive signed distinct-cell scan on the three-conic chart."""

import argparse
from collections import defaultdict
from itertools import combinations, permutations
from math import gcd


def canonical(board):
    transpose = tuple(zip(*board))
    return min(board,transpose)


def grids(bound):
    roots = {n**3:n for n in range(-bound,bound+1) if n}
    pairs = defaultdict(list)
    for a,b in combinations(roots,2):
        pairs[b-a].append(a)
    seen = set()
    for gap, starts in pairs.items():
        for a,b,c in combinations(starts,3):
            for third_start in pairs[b-a]:
                shift = third_start-a
                if shift <= gap or c+shift not in roots:
                    continue
                board = tuple(tuple(roots[v+d] for v in (a,b,c)) for d in (0,gap,shift))
                entries = tuple(v for row in board for v in row)
                if len(set(entries))==9 and gcd(*entries)==1:
                    key = canonical(board)
                    if key not in seen:
                        seen.add(key)
                        yield key


def has_three_conics(board):
    products = [[board[(r+1)%3][j]*board[(r+2)%3][j] for j in range(3)] for r in range(3)]
    for r in range(3):
        a,b,c = (products[r][j] for j in ((r+1)%3,(r+2)%3,r))
        if c*(a+b)!=a*a+a*b+b*b or (a**3-b**3-c**3)**2==4*b**3*c**3:
            return False
    return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bound", type=int)
    args = parser.parse_args()
    sequence = tuple(permutations(range(3)))
    count = 0
    matches = set()
    for additive in grids(args.bound):
        count += 1
        for raw in (additive,tuple(zip(*additive))):
            for rows in sequence:
                for cols in sequence:
                    board = tuple(tuple(raw[rows[(r+c)%3]][cols[(r-c)%3]] for c in range(3)) for r in range(3))
                    if has_three_conics(board):
                        opposite = tuple(tuple(-v for v in row) for row in board)
                        matches.add(min(board,opposite))
    print("bound",args.bound,"distinct primitive grids up to transpose and permutations",count)
    print("three-conic witnesses up to common sign",len(matches))
    for board in sorted(matches):
        print(board)
