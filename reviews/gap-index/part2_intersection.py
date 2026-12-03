"""Referee recomputation of the 18-mark intersection form and Siu margin (PART2, section 5).

Independent of the author's verify_intersections.py / verify_wedges.py:
  * homogeneous coordinates x0..x5 (no chart normalisation) and the 4x4 minor on the
    columns (0,1,3,4) instead of the chart columns (1,2,4,5); this minor is a faithful
    coordinate of the one-dimensional space of top forms on the base, because every
    differential row kills both (1,...,1) and the Euler vector (x0,...,x5);
  * Kummer characters as full vectors in (Z/3)^15 (pivot edge included), compared as vectors;
  * the ten-set enumeration uses v_I = sum_B binom(|B cap I|, 3) directly (not through
    triple weights), vectorised with numpy;
  * a consistency check that every basis maps the deck group onto (Z/3)^8 (degree 729);
  * a numerical check of the full mixed formula at random orthonormal frames.

Run from this folder:  nice -n 19 sage -python -B part2_intersection.py
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb
import random

import numpy as np
from sage.all__sagemath_singular import QQ, PolynomialRing, matrix, GF

LABELS = range(6)                     # P0 P1 P2 Q0 Q1 Q2
EDGES = list(combinations(LABELS, 2))
EIDX = {e: k for k, e in enumerate(EDGES)}
TRIS = [t for t in combinations(LABELS, 3) if t not in ((0, 1, 2), (3, 4, 5))]
assert len(TRIS) == 18

R = PolynomialRing(QQ, 'x0,x1,x2,x3,x4,x5')
X = R.gens()
COLS = (0, 1, 3, 4)


def row(t):
    a, b, c = t
    v = [R(0)] * 6
    v[a], v[b], v[c] = X[b] - X[c], X[c] - X[a], X[a] - X[b]
    return v


def char(t):
    v = [0] * 15
    for e in combinations(t, 2):
        v[EIDX[e]] += 1
    return v


ROWS = [row(t) for t in TRIS]
CHARS = [char(t) for t in TRIS]
# every row kills (1,..,1) and the Euler vector
for v in ROWS:
    assert sum(v) == 0 and sum(v[i] * X[i] for i in range(6)) == 0


def minor(J):
    return matrix(R, [[ROWS[j][c] for c in COLS] for j in J]).det()


def total_char(J):
    return tuple(sum(CHARS[j][k] for j in J) % 3 for k in range(15))


def main():
    dets, groups = {}, defaultdict(list)
    for J in combinations(range(18), 4):
        d = minor(J)
        if d != 0:
            dets[J] = d
            groups[total_char(J)].append(J)
    basis = sorted(dets)
    print('nonzero four-wedges:', len(basis))
    sizes = Counter(len(g) for g in groups.values())
    print('character multiplicities among nonzero wedges:', dict(sizes))
    pairs = [g for g in groups.values() if len(g) > 1]
    for J, K in pairs:
        assert not set(J) & set(K)
        ej = Counter(e for j in J for e in combinations(TRIS[j], 2))
        ek = Counter(e for k in K for e in combinations(TRIS[k], 2))
        assert ej == ek and set(ej.values()) == {1} and len(ej) == 12
        ratio = dets[K] / dets[J]
        print('  pair', [TRIS[j] for j in J], [TRIS[k] for k in K], 'det_K/det_J =', ratio)
        assert ratio == -1


    # degree 729: deck group (Z/3)^15/diag -> (Z/3)^8 must be onto for every basis
    F3 = GF(3)
    for J in basis:
        vecs = []
        for j in J:
            a, b, c = TRIS[j]
            ab, bc, ac = EIDX[a, b], EIDX[b, c], EIDX[a, c]
            u = [0] * 15; u[ab] += 1; u[ac] -= 1
            w = [0] * 15; w[bc] += 1; w[ac] -= 1
            vecs += [u, w]
        assert matrix(F3, vecs).rank() == 8
    print('every basis: deck map onto (Z/3)^8, so deg f_B = 3^14/9^4 =', 3**14 // 9**4)

    M4 = 24 * 729 * len(basis)
    print('M^4 =', M4, ' plane-cubic Segre degree 81*M^4 =', 81 * M4)

    # ten-set enumeration
    unique = [J for J in basis if len(groups[total_char(J)]) == 1]
    paired = [J for g in pairs for J in g]
    bmask = np.array([sum(1 << j for j in J) for J in basis], dtype=np.int64)
    umask = np.array([sum(1 << j for j in J) for J in unique], dtype=np.int64)
    pmask = np.array([sum(1 << j for j in J) for J in paired], dtype=np.int64)
    pop = np.array([bin(i).count('1') for i in range(1 << 18)], dtype=np.int64)
    c3 = np.array([comb(k, 3) for k in range(5)], dtype=np.int64)
    best, minimisers, n_sets = None, [], 0
    for I in combinations(range(18), 10):
        n_sets += 1
        m = sum(1 << i for i in I)
        v = int(c3[pop[bmask & m]].sum())
        u = int(((umask & ~m) == 0).sum())
        tot = int(((bmask & ~m) == 0).sum())
        npair = int(((pmask & ~m) == 0).sum())
        assert v > 0
        r = Fraction(u, v)
        if best is None or r < best:
            best, minimisers = r, []
        if r == best:
            minimisers.append((I, u, v, tot, npair))
    print('ten-sets:', n_sets, ' min u/v =', best, ' attained by', len(minimisers))
    print('  (u, v, total, paired inside) of minimisers:',
          Counter((u, v, t, p) for _, u, v, t, p in minimisers))
    for I, *_ in minimisers:
        print('   ', [TRIS[i] for i in sorted(set(range(18)) - set(I))], '(complement)')
    return basis, unique, pairs, dets, best


def mixed_formula_check(basis, pairs, best, trials=300, seed=1):
    """Evaluate L_U^4 / (4 L_U^3 M) with the full formula at random orthonormal frames,
    and at the coordinate minimisers; also a crude local descent from random starts."""
    rng = np.random.default_rng(seed)
    B = [list(J) for J in basis]
    P = [(list(J), list(K)) for J, K in pairs]

    def ratio(G):
        num = sum(np.linalg.det(G[np.ix_(J, J)]).real for J in B)
        num -= 2 * sum(np.linalg.det(G[np.ix_(J, K)]).real for J, K in P)
        den = 0.0
        for J in B:
            for drop in range(4):
                S = J[:drop] + J[drop + 1:]
                den += np.linalg.det(G[np.ix_(S, S)]).real
        return num / den

    def frame(A):
        Q, _ = np.linalg.qr(A.conj().T)
        U = Q.conj().T[:10]
        return U.conj().T @ U

    lo = float('inf')
    for _ in range(trials):
        A = rng.normal(size=(10, 18)) + 1j * rng.normal(size=(10, 18))
        lo = min(lo, ratio(frame(A)))
    # greedy perturbation descent from a few random starts
    for start in range(4):
        A = rng.normal(size=(10, 18)) + 1j * rng.normal(size=(10, 18))
        cur = ratio(frame(A))
        step = 0.5
        for it in range(400):
            Bm = A + step * (rng.normal(size=A.shape) + 1j * rng.normal(size=A.shape))
            r = ratio(frame(Bm))
            if r < cur:
                A, cur = Bm, r
            else:
                step *= 0.995
        lo = min(lo, cur)
    print('random/descended orthonormal frames: smallest Siu ratio found = %.6f' % lo,
          ' (35/531 = %.6f)' % float(best))
    assert lo >= float(best) - 1e-9


def rounding():
    a, b = 92, 108
    r = Fraction(35, 531) * Fraction(a**8, b**6)
    stated = Fraction(43854151757360, 205720279659)
    print('rounded ratio (35/531) 92^8/108^6 =', r, '=', float(r), ' equals stated:', r == stated)
    assert r == stated and r > Fraction(21317, 100)
    # covering radius of Z[omega] is 1/sqrt(3): squared error per entry <= 1/3
    assert Fraction(10 * 18, 3) == 60
    s = 60 ** 0.5
    print('||E||_F <= sqrt(60) = %.4f, so singular values in [%.3f, %.3f]' % (s, 100 - s, 100 + s))


if __name__ == '__main__':
    random.seed(0)
    basis, unique, pairs, dets, best = main()
    rounding()
    mixed_formula_check(basis, pairs, best)
