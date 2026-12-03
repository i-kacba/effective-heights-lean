#!/usr/bin/env python3
"""Row-by-row comparison of the referee's first obstructing primes (part4_first.gp) with the authors'
ladder sieve (squares/sector23/part4_sieve.py, imported unchanged), for every odd q from 3 to 3401.

Run from the repository root:  python3 -B reviews/squares-sector23/part4_compare.py SIEVE
where SIEVE is the file written by part4_first.gp.
"""
import sys
from collections import Counter
from math import isqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "squares" / "sector23"))
from part4_sieve import sieve  # noqa: E402  (the authors' code)


def main():
    mine = {}
    for line in open(sys.argv[1]):
        q, p = map(int, line.split())
        mine[q] = p
    assert sorted(mine) == list(range(3, 3402, 2))
    live, first = sieve(3401, 5000)
    diff = [(q, p, first.get(q, 0)) for q, p in mine.items() if p != first.get(q, 0)]
    print("odd q from 3 to 3401:", len(mine), "| differences in the first obstructing prime:", diff)
    print("authors' survivors:", live, "| referee's survivors:", [q for q, p in mine.items() if p == 0])
    hist = Counter(mine.values())
    print("first obstructing prime: number of q:", sorted(hist.items()))
    pell = [q for q in mine if isqrt(2 * q * q - 1) ** 2 == 2 * q * q - 1]
    nonpell = [q for q, p in mine.items() if p == 0 and q not in pell]
    print("Pell indices:", pell, "| non-Pell indices with no obstruction below 5000:", nonpell)
    print("largest first obstructing prime:", max(mine.values()),
          "at q =", [q for q, p in mine.items() if p == max(mine.values())])
    ok = not diff and nonpell == [3401] and live == [5, 29, 169, 985, 3401]
    print("ALL PASS" if ok else "FAILURES")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
