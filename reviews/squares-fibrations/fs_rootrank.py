"""Referee's numerical check of "16 components of the root curve" (claim (ii) of
squares/fibrations/FULL-SUPPORT.md): the eight normalised cell values 1 + i s + j d,
(i, j) != (0, 0), should span a rank-4 group of square classes on the plane curve over
the algebraic closure, i.e. exactly a 4-dimensional space of cell subsets whose product
is a constant times a square.  Test: over F_p (p ~ 10^6, so that Weil's bound makes a
non-constant quadratic character visibly non-constant), collect the quadratic-character
vectors of the eight cells at many F_p-points of the plane curve; the subsets with a
constant character must form a space of dimension exactly 4.
Numerical evidence (a constant character on all sampled points is not a proof).
Run: python3 -I fs_rootrank.py   (needs python-flint)
"""
import os
import random
import sys
from flint import nmod_poly

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fs_plane import plane

P = 1000003
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i, j) != (0, 0)]


def legendre(v):
    v %= P
    if v == 0:
        return None
    return 0 if pow(v, (P - 1) // 2, P) == 1 else 1


def rank_f2(vectors):
    basis = []
    for v in vectors:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
    return len(basis)


def constant_dimension(profile, npoints=400):
    K, _ = plane(profile)
    by_s = {}
    for (i, j), c in K.to_dict().items():
        by_s.setdefault(j, []).append((i, int(c) % P))
    degs = max(by_s)
    random.seed(1)
    vecs = []
    while len(vecs) < npoints:
        d0 = random.randrange(1, P)
        coeffs = [0] * (degs + 1)
        for j, lst in by_s.items():
            coeffs[j] = sum(c * pow(d0, i, P) for i, c in lst) % P
        f = nmod_poly(coeffs, P)
        if f.degree() < 1:
            continue
        for root, _ in f.roots():
            s0 = int(root)
            bits, ok = 0, True
            for k, (i, j) in enumerate(CELLS):
                ch = legendre(1 + i * s0 + j * d0)
                if ch is None:
                    ok = False
                    break
                bits |= ch << k
            if ok:
                vecs.append(bits)
    v0 = vecs[0]
    r = rank_f2([v ^ v0 for v in vecs])
    return 8 - r, len(vecs)


if __name__ == "__main__":
    for prof in [(2, 3, 5), (2, 5, 3), (1, 10, 7), (4, 7, 7), (6, 5, 7), (1, 3, 8)]:
        dim, n = constant_dimension(prof)
        print(f"{prof}: {n} points over F_{P}; cell subsets with constant quadratic character: "
              f"dimension {dim} (16 components <=> 4)", flush=True)
        assert dim == 4
    print("ALL PASS")
