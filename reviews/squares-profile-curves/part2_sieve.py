"""Referee's recount of selected rows of PART2 section 5 (local residue sieve for 235, 253).

Necessary conditions on a primitive board at p = 3 mod 4 (so p does not divide m; normalise m = 1):
mod p:   F_c(d,s) = 0 and every cell 1+is+jd a square or zero mod p;
mod p^2: F_c(d,s) = 0 mod p^2 and every cell a nonzero square mod p or zero mod p^2.
Uses the referee's own plane equations (plane.py).  Usage: python3 -B part2_sieve.py
"""

from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from plane import multiples, plane

TABLE = {7: (5, 11, 4, 4), 11: (3, 33, 2, 22), 43: (1, 43, 2, 86)}


def ev(terms, d, s, q):
    return sum(c*pow(d, i, q)*pow(s, j, q) for (i, j), c in terms) % q


def main():
    mult = multiples(5)
    polys = {}
    for prof in ((2, 3, 5), (2, 5, 3)):
        _, fac = plane(prof, mult).factor()
        f, = [g for g, e in fac if g.total_degree() > 1]
        polys[prof] = [((int(i), int(j)), int(c)) for (i, j), c in f.terms()]
    for p, want in TABLE.items():
        sq = {x*x % p for x in range(1, p)}
        got = []
        for prof in ((2, 3, 5), (2, 5, 3)):
            terms = polys[prof]
            first = [(d, s) for d, s in product(range(p), repeat=2)
                     if ev(terms, d, s, p) == 0 and
                     all((1 + i*s + j*d) % p in sq or (1 + i*s + j*d) % p == 0
                         for i in (-1, 0, 1) for j in (-1, 0, 1))]
            q = p*p
            second = 0
            for d0, s0 in first:
                for a, b in product(range(p), repeat=2):
                    d, s = d0 + p*a, s0 + p*b
                    if ev(terms, d, s, q):
                        continue
                    if all(((1 + i*s + j*d) % p in sq) or ((1 + i*s + j*d) % q == 0)
                           for i in (-1, 0, 1) for j in (-1, 0, 1)):
                        second += 1
            got += [len(first), second]
        print(f"p={p}: (2,3,5) mod p {got[0]}, mod p^2 {got[1]}; (2,5,3) mod p {got[2]}, mod p^2 {got[3]};"
              f" report: {want}; equal: {tuple(got) == want}", flush=True)
        assert tuple(got) == want


if __name__ == "__main__":
    main()
