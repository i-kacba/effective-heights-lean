"""Referee probe: does the Delta <= 3 mechanism survive at Delta = 4?

At Delta <= 3 at most seven unoriented labels fit, so every board has at least
two coincidences (equal or opposite marks) and the product-one Cayley torus
collapses to dimension one. This script searches Delta = 4 boards with NINE
distinct unoriented labels that pass every cut of the report (allowed words of
sup-norm <= 2, type rules for A and C, generation of Z^2, max determinant 4, sign
and axis screen) and prints the dimension of the product-one torus on their
labels (9 - rank of the 6 x 9 packet incidence matrix).

Usage: python3 -B find_delta4.py [max_examples]
"""
import sys
from itertools import product
import independent_sieve as ind


def torus_dim(board):
    labels = sorted({ind.unoriented(v) for v in board})
    rows, cols = ind.packets_of(board)
    M = [[sum((board[k] == v) - (board[k] == ind.neg(v)) for k in p) for v in labels] for p in rows + cols]
    # rank over Q by fraction-free elimination
    A = [r[:] for r in M]
    rank = 0
    ncol = len(labels)
    for c in range(ncol):
        piv = next((i for i in range(rank, len(A)) if A[i][c]), None)
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        for i in range(len(A)):
            if i != rank and A[i][c]:
                f, g = A[i][c], A[rank][c]
                A[i] = [g * x - f * y for x, y in zip(A[i], A[rank])]
        rank += 1
    return len(labels) - rank


def search(delta, want):
    found = 0
    for v1, v2 in ind.frames(delta):
        labels = ind.frame_vectors(v1, v2, delta)
        signed = labels + [ind.neg(v) for v in labels]
        compat = {(u, v): abs(ind.det(u, v)) <= delta for u in signed for v in signed}
        triples = [t for t in product(signed, repeat=3)
                   if len({ind.unoriented(x) for x in t}) == 3
                   and compat[t[0], t[1]] and compat[t[1], t[2]] and compat[t[0], t[2]]
                   and ind.word_type(*t)]
        comp = {}
        for a, b, c in triples:
            comp.setdefault((a, b), []).append(c)
        for r0 in triples:
            if not (r0[0] <= r0[1] <= r0[2]):
                continue
            for r1 in triples:
                cells = list(r0) + list(r1)
                if len({ind.unoriented(x) for x in cells}) < 6:
                    continue
                if not all(compat[x, y] for x in r0 for y in r1):
                    continue
                opts = [[z for z in comp.get((r0[j], r1[j]), [])
                         if ind.unoriented(z) not in {ind.unoriented(x) for x in cells}
                         and all(compat[z, x] for x in cells)] for j in range(3)]
                for r2 in product(*opts):
                    board = list(r0) + list(r1) + list(r2)
                    if len({ind.unoriented(x) for x in board}) < 9:
                        continue
                    if not ind.word_type(*r2):
                        continue
                    if not all(compat[board[i], board[j]] for i in range(6, 9) for j in range(i + 1, 9)):
                        continue
                    if not ind.global_ok(board, delta) or not ind.sign_screen(board):
                        continue
                    rows, cols = ind.packets_of(board)
                    types = [ind.word_type(*[board[k] for k in p]) for p in rows + cols]
                    print("Delta", delta, "board", tuple(board))
                    print("   packet words", [(t, w) for t, w in types])
                    print("   product-one torus dimension", torus_dim(board), flush=True)
                    found += 1
                    if found >= want:
                        return


if __name__ == "__main__":
    search(4, int(sys.argv[1]) if len(sys.argv) > 1 else 3)
