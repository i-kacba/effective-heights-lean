"""Referee's independent orbit count for PART2 section 2 (word bound two), Delta = 4, 5.

Reuses the referee's Part I enumeration (independent_sieve.py: GL2(Z) frames in
actual lattice coordinates, row-pair completion, word table rewritten from the
packet-plane classification, complete determinant-matrix orbit invariant, and a
direct sign/axis screen trying all orderings of additive rows and columns).
Boards are screened on the fly and only orbit keys are stored, so memory stays
small. Frames run in parallel (up to 3 worker processes).

Output: per Delta, the number of orbits before and after the sign/axis screen,
and out/part2_independent_D{d}.keys (one invariant per line) for comparison with
the report's bounded.cpp output (see part2_compare_counts.py).

Usage: python3 -B part2_independent.py DELTA [WORKERS]
"""
import sys
from itertools import product
from multiprocessing import Pool
import independent_sieve as ind

SYMS = ind.SYMS


def fast_key(board):
    D = [[ind.det(board[i], board[j]) for j in range(9)] for i in range(9)]
    best = None
    pairs = [(i, j) for i in range(9) for j in range(i + 1, 9)]
    for perm in SYMS:
        inv = [0] * 9
        for old, new in enumerate(perm):
            inv[new] = old
        key = tuple(D[inv[i]][inv[j]] for i, j in pairs)
        if best is None or key < best:
            best = key
        nk = tuple(-x for x in key)
        if nk < best:
            best = nk
    return best


def boards(v1, v2, delta):
    labels = ind.frame_vectors(v1, v2, delta)
    signed = labels + [ind.neg(v) for v in labels]
    compat = {(u, v): abs(ind.det(u, v)) <= delta for u in signed for v in signed}
    triples = [t for t in product(signed, repeat=3)
               if compat[t[0], t[1]] and compat[t[1], t[2]] and compat[t[0], t[2]] and ind.word_type(*t)]
    completions = {}
    for a, b, c in triples:
        completions.setdefault((a, b), []).append(c)
    u1, u2 = ind.unoriented(v1), ind.unoriented(v2)
    for r0 in triples:
        if not (r0[0] <= r0[1] <= r0[2]):
            continue
        for r1 in triples:
            if not all(compat[x, y] for x in r0 for y in r1):
                continue
            cells = list(r0) + list(r1)
            eq = [(i, j) for i in range(6) for j in range(i + 1, 6) if cells[i] == cells[j]]
            if len(eq) > 1 or any(i // 3 != j // 3 and i % 3 != j % 3 for i, j in eq):
                continue
            if sum(cells[i] == ind.neg(cells[j]) for i in range(6) for j in range(i + 1, 6)) > 2:
                continue
            opts = []
            for j in range(3):
                opts.append([z for z in completions.get((r0[j], r1[j]), [])
                             if all(compat[z, x] for x in cells)
                             and all(z != cells[k] or k % 3 == j for k in range(6))])
            if not all(opts):
                continue
            for r2 in product(*opts):
                if not ind.word_type(*r2):
                    continue
                board = cells + list(r2)
                if not all(compat[board[i], board[j]] for i in range(6, 9) for j in range(i + 1, 9)):
                    continue
                us = {ind.unoriented(v) for v in board}
                if u1 not in us or u2 not in us:
                    continue
                if not ind.global_ok(board, delta):
                    continue
                yield board


def run_frame(args):
    v1, v2, delta = args
    seen = {}
    n = 0
    for b in boards(v1, v2, delta):
        n += 1
        k = fast_key(b)
        if k not in seen:
            seen[k] = ind.sign_screen(b)
    return (v1, v2, n, seen)


def main():
    delta = int(sys.argv[1])
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    frames = [(v1, v2, delta) for v1, v2 in ind.frames(delta)]
    allkeys = {}
    with Pool(workers) as pool:
        for v1, v2, n, seen in pool.imap_unordered(run_frame, frames):
            print(f"frame {v1} {v2}: boards {n}, orbit keys {len(seen)}", flush=True)
            for k, ok in seen.items():
                allkeys[k] = ok
    passing = sorted(k for k, ok in allkeys.items() if ok)
    print(f"Delta={delta}: orbits before sign screen {len(allkeys)}, after {len(passing)}", flush=True)
    with open(f"out/part2_independent_D{delta}.keys", "w") as fh:
        for k in passing:
            fh.write(" ".join(map(str, k)) + "\n")


if __name__ == "__main__":
    main()
