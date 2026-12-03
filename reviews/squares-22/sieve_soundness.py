#!/usr/bin/env python3
"""Soundness test for the local predicates of squares/effective/sieve.py, part 2.

Reads the p-adic boards and p-adic relations produced by padic_relations.gp and feeds every relation
to the sieve's own predicate at that prime.  The predicates are claimed to be NECESSARY conditions for
a relation, so each listed vector must be accepted; a rejection is a false exclusion (or a relation
that holds only to too low a p-adic level, which the report then has to justify).

Two controls show that "everything accepted" is informative: per board type, the share of random
vectors that the predicate accepts, and the number of listed relations that the predicate of the
TRANSPOSED residues (the other axis, where the relation has no reason to hold) rejects.

Run from the repository root:
  nice -n 19 python3 -B reviews/squares-22/sieve_soundness.py reviews/squares-22/padic_relations.txt
"""

import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "squares" / "effective"))
import sieve  # noqa: E402  (the code under review; imported read-only, run with -B)

BOUND = 40


def predicate(p, d, s):
    if p == 2:
        return lambda q: sieve.allowed_additive(q, d % 128, s % 128, 64, 128)
    if p == 3:
        return lambda q: sieve.allowed_additive(q, d % 9, s % 9, 9, 9)
    return sieve.modular_profile_test(p, d % p, s % p, 3 * BOUND, 1)


def main(path):
    rng = random.Random(20261203)
    boards = 0
    accepted = defaultdict(int)
    rejected = defaultdict(list)
    selectivity = defaultdict(lambda: [0, 0])
    transposed = defaultdict(int)
    current = None
    test = None
    wrong = None
    ended = False
    for line in open(path):
        parts = line.split()
        if not parts:
            continue
        if parts[0] == "B":
            p, level, d, s = map(int, parts[1:5])
            kind = parts[5].split("-")[0] if p in (2, 3) else parts[5]
            current = (p, level, d, s, kind)
            test = predicate(p, d, s)
            wrong = predicate(p, s, d)
            boards += 1
            for _ in range(400):
                q = tuple(rng.randint(0, BOUND) for _ in range(3))
                if any(q):
                    selectivity[kind][1] += 1
                    selectivity[kind][0] += bool(test(q))
        elif parts[0] == "R":
            a, b, c = map(int, parts[1:4])
            q = (abs(a), abs(b), abs(c))
            kind = current[4]
            if not wrong(q):
                transposed[kind] += 1
            if test(q):
                accepted[kind] += 1
            else:
                rejected[kind].append((current, (a, b, c)))
        elif parts[0] == "END":
            ended = True
    assert ended, "data file incomplete"
    print("p-adic boards:", boards)
    print(f"{'board type':<14}{'relations':>10}{'accepted':>10}{'rejected':>10}{'random vectors accepted':>28}"
          f"{'rejected by transposed predicate':>36}")
    kinds = sorted(set(accepted) | set(rejected) | set(selectivity))
    total_rejected = 0
    for kind in kinds:
        acc, rej = accepted[kind], len(rejected[kind])
        hit, seen = selectivity[kind]
        total_rejected += rej
        print(f"{kind:<14}{acc + rej:>10}{acc:>10}{rej:>10}{hit:>18} / {seen:<7}{transposed[kind]:>36}")
    for kind in kinds:
        for board, vec in rejected[kind][:10]:
            print("REJECTED", kind, "board (p, level, d, s, type) =", board, "relation", vec)
    print("total relations:", sum(accepted.values()) + total_rejected, "; rejected:", total_rejected)
    if total_rejected:
        raise SystemExit(1)


if __name__ == "__main__":
    main(sys.argv[1])
