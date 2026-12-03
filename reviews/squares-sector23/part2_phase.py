#!/usr/bin/env python3
"""Section 4 of squares/sector23/PART2.md, formula (7): my own check, sharing no code with
squares/sector23/phase_factors.py.

Model.  Three marks, signs eps_p in {+-1}^3 at each odd prime p (up to a common sign), weights
w_p = (1/2) log p^{v_p(N)}.  The odd part of the pair term is Z_ij = - sum_p eps_{p,i} eps_{p,j} w_p.
Claim: the four numbers N_eps = exp[(W - sum_{i<j} eps_i eps_j Z_ij)/2], W = (1/2) log N, are the
products of the prime powers carrying the phase eps; and a triple (Z_12, Z_13, Z_23) comes from a
sign assignment if and only if the four N_eps are pairwise coprime positive integers (their
product is then N automatically).

P1  forward: random N, random signs; (7) returns the phase products (exact, via fourth powers)
P2  converse on a complete finite universe: for N = 3^2 * 5 * 7 every triple of edge values
    exp(-2 Z_ij) in the set of all +-products of the prime powers is classified by brute force
    over sign assignments and by the criterion; the two classifications must agree
P3  the half-prime example: splitting 3^2 as 3 * 3 gives integers that are not coprime

Run:  python3 part2_phase.py
"""
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod
import random

PH = [(1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1)]


def iroot4(x):
    """Exact fourth root of a positive rational, or None."""
    def r(n):
        lo, hi = 0, 1
        while hi ** 4 < n:
            hi *= 2
        while lo < hi:
            mid = (lo + hi) // 2
            if mid ** 4 < n:
                lo = mid + 1
            else:
                hi = mid
        return lo if lo ** 4 == n else None
    a, b = r(x.numerator), r(x.denominator)
    return None if a is None or b is None else Q(a, b)


def edges_from_signs(powers, signs):
    """exp(-2 Z_ij) for the pairs (1,2), (1,3), (2,3)."""
    E = [Q(1), Q(1), Q(1)]
    for q, e in zip(powers, signs):
        for k, (i, j) in enumerate(((0, 1), (0, 2), (1, 2))):
            E[k] *= Q(q) ** (e[i] * e[j])
    return tuple(E)


def criterion(N, E):
    """Formula (7): N_eps^4 = N * prod exp(-2 Z_ij)^(eps_i eps_j).  Returns the four factors when
    they are pairwise coprime positive integers, else None."""
    out = []
    for e in PH:
        f = Q(N)
        for k, (i, j) in enumerate(((0, 1), (0, 2), (1, 2))):
            f *= E[k] ** (e[i] * e[j])
        r = iroot4(f)
        if r is None or r.denominator != 1:
            return None
        out.append(int(r))
    if any(gcd(out[a], out[b]) != 1 for a in range(4) for b in range(a + 1, 4)):
        return None
    assert prod(out) == N          # automatic, by orthogonality of the columns
    return tuple(out)


random.seed(11)
PR = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]
ok = True
n1 = 0
for _ in range(3000):
    ps = random.sample(PR, random.randint(1, 6))
    powers = [p ** random.randint(1, 4) for p in ps]
    signs = [random.choice(PH) for _ in ps]
    N = prod(powers)
    want = tuple(prod(q for q, e in zip(powers, signs) if e == ph) for ph in PH)
    ok &= criterion(N, edges_from_signs(powers, signs)) == want
    n1 += 1
print(("PASS " if ok else "FAIL ") + "P1 forward: (7) returns the phase products on %d random sign assignments" % n1)

powers = [9, 5, 7]
N = prod(powers)
image = {edges_from_signs(powers, s): s for s in product(PH, repeat=len(powers))}
vals = sorted(set(Q(9) ** a * Q(5) ** b * Q(7) ** c for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1))
              | {Q(3), Q(1, 3), Q(15), Q(1, 15), Q(21), Q(3, 7)})
ok2, n2, hits = True, 0, 0
for E in product(vals, repeat=3):
    c = criterion(N, E)
    n2 += 1
    hits += (E in image)
    ok2 &= ((c is not None) == (E in image))
print(("PASS " if ok2 and hits == 64 else "FAIL ") +
      "P2 converse: criterion and brute force agree on all %d edge triples from %d values (%d in the image of the 64 sign assignments)" % (n2, len(vals), hits))

E = (Q(9), Q(1), Q(1))       # 'half of 3^2 in each of two phases'
f = [Q(9) * E[0] ** (e[0] * e[1]) * E[1] ** (e[0] * e[2]) * E[2] ** (e[1] * e[2]) for e in PH]
r = [iroot4(x) for x in f]
ok3 = r == [Q(3), Q(3), Q(1), Q(1)] and criterion(9, E) is None
print(("PASS " if ok3 else "FAIL ") + "P3 splitting 3^2 as 3 * 3: the four numbers are integers (3,3,1,1) but not coprime; rejected")
print()
print("ALL PASS" if ok and ok2 and hits == 64 and ok3 else "SOME CHECK FAILED")
