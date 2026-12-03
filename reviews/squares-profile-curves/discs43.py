"""Referee's recount of the residue discs at 43 for (2,3,5) and (2,5,3).

Uses the referee's own plane equations (plane.py).  A primitive board has
43 not dividing m (opposite cells v, -v would both be square residues, and -1
is a nonsquare mod 43, so all cells would vanish).  Normalise m = 1; then every
cell 1 + i s + j d is a square residue or zero mod 43, and F_c(d, s) = 0 mod 43.
Also lists the discs after allowing endpoint reversal (s -> -s) explicitly.

Usage: python3 -B discs43.py
"""

from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from plane import multiples, plane

P = 43
SQ0 = {x*x % P for x in range(P)}          # squares including 0


def evaluate(f, d, s, p=P):
    return sum(int(v)*pow(d, int(i), p)*pow(s, int(j), p) for (i, j), v in f.terms()) % p


def partial(f, var):
    return f.derivative(var)


def main():
    assert (P - 1) not in SQ0                 # -1 nonsquare mod 43
    mult = multiples(5)
    for profile in ((2, 3, 5), (2, 5, 3)):
        raw = plane(profile, mult)
        _, factors = raw.factor()
        f, = [g for g, e in factors if g.total_degree() > 1]
        fd, fs = partial(f, 0), partial(f, 1)
        discs, reversed_discs = [], []
        for d, s in product(range(P), repeat=2):
            cells = [(1 + i*s + j*d) % P for i in (-1, 0, 1) for j in (-1, 0, 1)]
            if not all(c in SQ0 for c in cells):
                continue
            if evaluate(f, d, s) == 0:
                discs.append((d, s, evaluate(fd, d, s), evaluate(fs, d, s), all(cells)))
            if evaluate(f, d, (-s) % P) == 0:
                reversed_discs.append((d, s))
        print(profile, "residues (d, s, F_d, F_s, all cells units):", discs,
              "| board residues if endpoints reversed:", reversed_discs, flush=True)
        # Raw eliminant d^2 s F: residues with d = 0 or s = 0 mod 43 are legitimate
        # 43-adic boards only through F (d, s nonzero 43-adically), already included.


if __name__ == "__main__":
    main()
