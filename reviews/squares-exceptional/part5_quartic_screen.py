#!/usr/bin/env python3
"""Independent re-implementation of the pure-block sign screen of PART5 §5 (no shared code).

    nice -n 19 python3 part5_quartic_screen.py [START STOP] > part5_quartic_screen.out   (python-flint)

Definition.  A pure-block quartic restricts to every cell line L_k (r = -i t - j z) as a square q_k^2,
q_k = a_k t^2 + b_k t z + c_k z^2 in the coordinates (t, z) of the line.  At a crossing P the values
q_k(P) of the lines through P agree up to sign.  For the lines k0 < k1 (< k2) through P write
q_km(P) = s_{P,m} q_k0(P): 28 incidence signs.  Changing the sign of one q_k acts on these signs; the
gauge space G has dimension 8.  We fix a complement by Gaussian elimination of G with pivots at the
HIGHEST incidence positions (the author fixes a spanning tree) and enumerate the 2^20 classes.
Per class: modular rank (prime 998244353, not the author's) of the 28 x 27 system; if not full, the
exact kernel; a crossing where every kernel vector has q(P) = 0 is a forced singular point (two cell
lines with even positive contact), and more than three of them exclude the class.
Burnside: the plane symmetries t -> +-t, z -> +-z and t <-> z act linearly on the incidence signs
modulo G; we count orbits from the dimensions of the fixed spaces.
"""
import json
import sys
from collections import Counter
from fractions import Fraction
from itertools import combinations, product

from flint import fmpz_mat, nmod_mat

PRIME = 998244353
CELLS = [(i, j) for i, j in product((-1, 0, 1), repeat=2)]


def crossings():
    pts = {}
    for a, b in combinations(range(9), 2):
        (i1, j1), (i2, j2) = CELLS[a], CELLS[b]
        # r + i t + j z = 0 for both lines: (t, z) solves a 2x2 system up to scale
        t, z = j1 - j2, i2 - i1            # (i1-i2) t + (j1-j2) z = 0
        r = -(i1*t + j1*z)
        g = next(c for c in (r, t, z) if c)
        P = tuple(Fraction(c, g) for c in (r, t, z))
        pts.setdefault(P, set()).update((a, b))
    return {P: sorted(s) for P, s in pts.items()}


def incidences(pts):
    """List of (P, k0, km) for every crossing and every non-minimal line through it."""
    inc = []
    for P in sorted(pts, key=lambda P: tuple(-c for c in P)):    # a different order from the author
        k0, *rest = pts[P]
        for km in rest:
            inc.append((P, k0, km))
    return inc


def gauge(pts, inc):
    vecs = []
    for k in range(9):
        v = 0
        for n, (P, k0, km) in enumerate(inc):
            if k == k0 or k == km:
                v ^= 1 << n
        vecs.append(v)
    return vecs


def echelon_high(vecs):
    basis = {}
    for v in vecs:
        while v:
            h = v.bit_length() - 1
            if h in basis:
                v ^= basis[h]
            else:
                basis[h] = v
                break
    return basis


def rows(inc):
    out = []
    for P, k0, km in inc:
        _, t, z = P
        vals = (t*t, t*z, z*z)
        den = 1
        for v in vals:
            den = den * v.denominator // __import__("math").gcd(den, v.denominator)
        vals = [int(v*den) for v in vals]
        plus = [0]*27
        minus = [0]*27
        for n, v in enumerate(vals):
            plus[3*km + n] = v          # q_km(P) - q_k0(P) = 0  (sign +1)
            plus[3*k0 + n] = -v
            minus[3*km + n] = v         # q_km(P) + q_k0(P) = 0  (sign -1)
            minus[3*k0 + n] = v
        out.append((plus, minus))
    return out


def screen(start, stop):
    pts = crossings()
    assert len(pts) == 20
    inc = incidences(pts)
    assert len(inc) == 28
    G = gauge(pts, inc)
    piv = echelon_high(G)
    assert len(piv) == 8
    free = [n for n in range(28) if n not in piv]
    R = rows(inc)
    counts, dims = Counter(), Counter()
    crossing_rows = []
    for P in pts:
        _, t, z = P
        k0 = pts[P][0]
        crossing_rows.append((k0, (t*t, t*z, z*z)))
    for mask in range(start, stop):
        signs = 0
        for n, f in enumerate(free):
            if mask >> n & 1:
                signs |= 1 << f
        M = [R[n][1] if signs >> n & 1 else R[n][0] for n in range(28)]
        if nmod_mat(M, PRIME).rank() == 27:
            counts["full rank mod p"] += 1
            continue
        K, nul = fmpz_mat(M).nullspace()
        if nul == 0:
            counts["full rank over Q"] += 1
            continue
        forced = 0
        for k0, vals in crossing_rows:
            if all(sum(int(K[3*k0 + c, col])*vals[c] for c in range(3)) == 0 for col in range(nul)):
                forced += 1
        if forced > 3:
            counts["more than three forced singular points"] += 1
            continue
        counts["survivor"] += 1
        dims[nul] += 1
    return counts, dims


def burnside():
    pts = crossings()
    inc = incidences(pts)
    G = gauge(pts, inc)
    Gbasis = echelon_high(G)

    def in_span(v, basis):
        while v:
            h = v.bit_length() - 1
            if h not in basis:
                return False
            v ^= basis[h]
        return True
    fixed = []
    for swap, st, sz in product((False, True), (1, -1), (1, -1)):
        def img_point(P):
            r, t, z = P
            t2, z2 = (z, t) if swap else (t, z)
            Q = (r, st*t2, sz*z2)
            g = next(c for c in Q if c)
            return tuple(c / g for c in Q)
        def img_line(k):
            i, j = CELLS[k]
            i2, j2 = (j, i) if swap else (i, j)
            return CELLS.index((st*i2, sz*j2))
        # image of the basis vector e_n: the relative sign between lines km, k0 at P becomes the relative
        # sign between their images at the image point, expressed through that point's minimal line
        def image(n):
            P, k0, km = inc[n]
            Q = img_point(P)
            s_ = {img_line(k): int(k == km) for k in pts[P]}   # signs relative to k0, carried to Q
            q0 = pts[Q][0]
            v = 0
            for m, (R_, c0, cm) in enumerate(inc):
                if R_ == Q and s_[c0] ^ s_[cm]:
                    v ^= 1 << m
            return v
        A = [image(n) for n in range(28)]
        # dim{v : A v - v in G} - dim G
        rows_ = []
        for n in range(28):
            rows_.append(A[n] ^ (1 << n))
        # kernel of v -> (A - I) v modulo G: build the linear map into F2^28 / G
        def reduce(v):
            while True:
                h = next((h for h in sorted(Gbasis, reverse=True) if v >> h & 1), None)
                if h is None:
                    return v
                v ^= Gbasis[h]
        images = [reduce(rows_[n]) for n in range(28)]
        # rank of the map
        basis = {}
        rank = 0
        for v in images:
            while v:
                h = v.bit_length() - 1
                if h in basis:
                    v ^= basis[h]
                else:
                    basis[h] = v
                    rank += 1
                    break
        kernel_dim = 28 - rank
        fixed.append(2**(kernel_dim - 8))
        print(json.dumps({"swap": swap, "signs": [st, sz], "fixed_classes": 2**(kernel_dim - 8)}))
    print(json.dumps({"orbits": Fraction(sum(fixed), 8).__str__()}))


if __name__ == "__main__":
    start, stop = (int(a) for a in sys.argv[1:3]) if len(sys.argv) > 2 else (0, 2**20)
    if start == 0:
        burnside()
    counts, dims = screen(start, stop)
    print(json.dumps({"range": [start, stop], "counts": counts, "kernel_dimensions": dict(sorted(dims.items()))}),
          flush=True)
