#!/usr/bin/env python3
"""A search for counterexamples to the character lemma of squares/sector23/PART3.md, section 1.

Lemma: in a frame C_ij = m + i S + j D (i, j = -1, 0, 1) with m = e^2, gcd(m, D, S) = 1, all cells
positive, odd and prime to 3, and all six line contents gcd(m + i S, D), gcd(m + j D, S) squares,
if the three row products have the same rational square class then all nine cells are squares.

The search runs over every frame with e <= EMAX, e prime to 6, D and S positive multiples of 6
(wider than the 24 | D, S of a board: the proof of the lemma only uses odd cells prime to 3).
Outcome recorded in the review: no frame in this range has three row products in one square class,
with or without the hypothesis on the contents. So the search finds no counterexample and has no
power to confirm the lemma, which rests on its written proof.

Run from the repository root:  python3 -B reviews/squares-sector23/part3_character.py
"""
from math import gcd, isqrt

EMAX = 85


def sq(n):
    return n >= 0 and isqrt(n) ** 2 == n


def main():
    frames = with_contents = same_all = same_contents = bad = 0
    for e in range(1, EMAX + 1):
        if gcd(e, 6) != 1:
            continue
        m = e * e
        for D in range(6, m, 6):
            for S in range(6, m - D, 6):
                if gcd(m, gcd(D, S)) != 1:
                    continue
                frames += 1
                rows = [(m + i * S - D) * (m + i * S) * (m + i * S + D) for i in (-1, 0, 1)]
                same = sq(rows[0] * rows[1]) and sq(rows[0] * rows[2])
                contents = all(sq(gcd(m + i * S, D)) and sq(gcd(m + i * D, S)) for i in (-1, 0, 1))
                with_contents += contents
                if same:
                    same_all += 1
                    if contents:
                        same_contents += 1
                        if not all(sq(m + i * S + j * D) for i in (-1, 0, 1) for j in (-1, 0, 1)):
                            bad += 1
                            print("COUNTEREXAMPLE (e, D, S):", e, D, S)
    print("frames with e <=", EMAX, ":", frames, "| with six square contents:", with_contents)
    print("three row products in one square class:", same_all, "| of these with square contents:", same_contents)
    print("counterexamples to the lemma:", bad)
    print("NO COUNTEREXAMPLE" if bad == 0 else "FAILURES")


if __name__ == "__main__":
    main()
