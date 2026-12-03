#!/usr/bin/env python3
"""Replay of the single-axis sieve of squares/effective/PART3.md, section 4, with the referee's own code.

The local predicates are those of second_sieve.py (written from the mathematics, no code of the report).
For every primitive magnitude profile (|l_-|, |l_0|, |l_+|), |l_-| <= |l_+|, of sup-norm <= BOUND:
  * preliminary obstructions, in the report's order: no signed sum divisible by 4; none divisible by 3;
    profile (0,1,1); profile (1,1,2);
  * then the primes 2, 3, 5, ..., PRIME_MAX in increasing order: the profile passes p if SOME residue
    configuration of a primitive board modulo p is compatible with it on the axis of step D
    (single-axis projection: nothing is asked of the other axis).  The first prime it fails is recorded.
The complete table is then compared, row by row, with squares/effective/single-axis-74.csv.gz.

Nothing is assumed about the primes p = 1 mod 4 and p = 7 mod 8: the configurations (0,1,0) and (1,1,0)
are evaluated like any other, and the script reports whether they accept every remaining profile.

Run from the repository root:
  nice -n 19 python3 -B reviews/squares-22/part3_single_axis.py [BOUND [PRIME_MAX]]
"""

import csv
import gzip
import sys
from collections import Counter
from math import gcd, isqrt
from pathlib import Path
from time import perf_counter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import second_sieve as S  # noqa: E402  (the referee's own implementation)

LEMMAS = set(S.LEMMAS)
REPORT_REASON = {
    "no signed sum divisible by four": "four",
    "no signed sum divisible by three": "three",
    "distinct abscissae cannot be equal in Q_2": "equal",
    "signed group-progression obstruction over Q_3": "progression",
}


def preliminary(q):
    a, b, c = q
    sums = [b + e1 * a + e2 * c for e1, e2 in S.SIGNS]
    if all(t % 4 for t in sums):
        return "four"
    if all(t % 3 for t in sums):
        return "three"
    if sorted(q) == [0, 1, 1]:
        return "equal"
    if sorted(q) == [1, 1, 2]:
        return "progression"
    return None


def filter_out(remaining, mask):
    return [q for i, q in enumerate(remaining) if not mask >> i & 1]


def main():
    bound = int(sys.argv[1]) if len(sys.argv) > 1 else 74
    prime_max = int(sys.argv[2]) if len(sys.argv) > 2 else 947
    start = perf_counter()
    everything = [(a, b, c) for a in range(bound + 1) for b in range(bound + 1) for c in range(a, bound + 1)
                  if (a or b or c) and gcd(gcd(a, b), c) == 1]
    record = {}
    for q in everything:
        reason = preliminary(q)
        if reason:
            record[q] = reason
    live = [q for q in everything if q not in record]
    print("bound", bound, "; primitive profiles", len(everything), "; after the preliminary tests", len(live), flush=True)
    assert all(sum(q) % 2 == 0 for q in live)

    shortcut_ok = True
    removing = []
    for p in [2, 3] + [p for p in range(5, prime_max + 1, 2) if all(p % r for r in range(3, isqrt(p) + 1, 2))]:
        remaining = live
        if p in (2, 3):
            modulus, root, stride = (64, 128, 8) if p == 2 else (9, 9, 3)
            configs = [(d, s) for s in range(0, root, stride) for d in range(0, root, stride)]
            for d, s in configs:
                if not remaining:
                    break
                mask = S.allowed_additive(p, modulus, root, d, s, remaining, (1 << len(remaining)) - 1, LEMMAS)
                remaining = filter_out(remaining, mask)
        else:
            configs, sq, orders = S.chart(p)
            special = (0, 1, 0) if p % 4 == 1 else (1, 1, 0) if p % 8 == 7 else None
            if special is not None:
                assert special in configs
                mask = S.allowed_odd(p, *special, sq, orders, remaining, (1 << len(remaining)) - 1, bound, LEMMAS)
                remaining = filter_out(remaining, mask)
                shortcut_ok &= not remaining
            for m, d, s in sorted(configs, key=lambda cfg: (cfg[2] != 0, cfg[1] != 0)):
                if not remaining:
                    break
                mask = S.allowed_odd(p, m, d, s, sq, orders, remaining, (1 << len(remaining)) - 1, bound, LEMMAS)
                remaining = filter_out(remaining, mask)
        if remaining:
            removing.append((p, len(remaining), len(configs)))
            dead = set(remaining)
            for q in remaining:
                record[q] = p
            live = [q for q in live if q not in dead]
            print(f"p = {p:>3}: configurations {len(configs):>5}, removed {len(remaining):>6}, left {len(live):>6}"
                  f"  [{perf_counter() - start:6.1f}s]", flush=True)
    print("survivors:", len(live))
    print("primes that remove a profile:", [p for p, _, _ in removing])
    print("every prime = 1 mod 4 accepts all remaining profiles at (0,1,0), every prime = 7 mod 8 at (1,1,0):", shortcut_ok)
    print("smallest survivors:", sorted(live, key=lambda q: (max(q), q))[:8])
    for b in (8, 10, 12, 16, 23, 40, 56, bound):
        if b <= bound:
            print(f"  norm <= {b:>2}: primitive {sum(max(q) <= b for q in everything):>6}, "
                  f"survivors {sum(max(q) <= b for q in live):>5}")

    # ---- comparison with the report's table
    path = Path(__file__).resolve().parents[2] / "squares" / "effective" / "single-axis-74.csv.gz"
    if bound == 74 and prime_max == 947 and path.exists():
        with gzip.open(path, "rt") as handle:
            rows = list(csv.reader(handle))[1:]
        theirs = {}
        for left, middle, right, first, reason, families in rows:
            q = (int(left), int(middle), int(right))
            theirs[q] = "" if first == "" else (REPORT_REASON[reason] if families == "0" else int(first))
        mine = {q: record.get(q, "") for q in everything}
        differing = [q for q in everything if theirs.get(q, "missing") != mine[q]]
        print("rows in the report's table:", len(theirs), "; rows here:", len(mine),
              "; rows that differ (preliminary reason, first prime or survival):", len(differing), differing[:5])
        families = {int(r[3]): int(r[5]) for r in rows if r[3] and r[5] != "0"}
        print("configuration counts at the removing primes agree:",
              all(families.get(p) == n for p, _, n in removing if p > 3), dict(Counter(type(v).__name__ for v in mine.values())))
    print(f"elapsed {perf_counter() - start:.1f}s")


if __name__ == "__main__":
    main()
