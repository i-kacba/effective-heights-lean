"""Referee instance of the PART4 section 5 family (claim (iii)).

Alternating four-cycle on cells 0,1,4,3 (signs +,-,+,-), U = (1,0) pinned at cell 0,
V = (0,1) pinned at the off-cycle cell 8, every other label congruent to (eps_i, 0)
modulo M = 6 * 5^2 * 11^2, with random integral growth vectors. For P = {5, 11}:
  * the referee's own Part II inert screen passes at 5 and 11;
  * the author's full Part IV local engine (transverse, chord twist, second residue,
    torsion Hensel, cubic, flex depth) leaves surviving footprints at 5 and 11;
  * the board generates Z^2, has no opposites, parallel pairs or rectangle
    equalities, and its Delta and packet words are large (outside claim (i)).
The author's engine is imported read-only from the report folder (PYTHONPATH).
Usage: PYTHONPATH=<report folder> python3 -B part4_family.py [seed]
"""
import random
import sys
from itertools import combinations, product
from math import gcd

from part2_local_check import Field, passes
from part4_boundary import inspect

PACKETS = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8)]
EPS = [1, -1, 0, -1, 1, 0, 0, 0, 0]
M = 6 * 25 * 121


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def additive(a, b):
    return 3 * ((2 * (a + b)) % 3) + (2 * (a - b)) % 3


def build(rng):
    board = []
    for i in range(9):
        if i == 0:
            board.append((1, 0))
        elif i == 8:
            board.append((0, 1))
        else:
            board.append((EPS[i] + M * rng.randint(-50, 50), M * rng.randint(-50, 50)))
    return board


def generic(board):
    dets = [det(u, v) for u, v in combinations(board, 2)]
    if 0 in dets:
        return False
    g = 0
    for d in dets:
        g = gcd(g, d)
    if g != 1:
        return False
    Mx = {(a, b): board[additive(a, b)] for a, b in product(range(3), repeat=2)}
    for (a, b), (c, d) in product(combinations(range(3), 2), repeat=2):
        if all(Mx[a, c][t] + Mx[b, d][t] == Mx[a, d][t] + Mx[b, c][t] for t in range(2)):
            return False
    for pk in PACKETS:
        for i in pk:
            j, k = (n for n in pk if n != i)
            s = (board[j][0] + board[k][0], board[j][1] + board[k][1])
            if det(s, board[i]) == 0:
                return False
    return True


def main():
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    while True:
        board = build(rng)
        if generic(board):
            break
    for pk in PACKETS:
        assert sum(EPS[i] for i in pk) == 0
    dets = [abs(det(u, v)) for u, v in combinations(board, 2)]
    words = []
    for pk in PACKETS:
        a, b, c = (board[i] for i in pk)
        w = (det(b, c), det(c, a), det(a, b))
        g = gcd(gcd(*w[:2]), w[2])
        words.append(max(abs(x) for x in w) // g)
    print("board", board)
    print("generates Z^2, no zero minor, no rectangle equality, no transverse packet;",
          "Delta =", max(dets), "; largest packet word sup-norm =", max(words))
    for p in (5, 11, 17, 23):
        ok = passes(board, Field(p))
        surv, rej = inspect(board, p, flex=True)
        print(f"p = {p}: referee Part II screen {'passes' if ok else 'rejects'};"
              f" Part IV engine survivors {dict(surv)}")


if __name__ == "__main__":
    main()
