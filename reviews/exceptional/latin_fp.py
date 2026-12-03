"""Referee check F: the 2,568 torsion fibres of the Latin direction over F_p.

Own formulation, independent of latin_fibres.py.  Mark table: packets are the
rows and columns of a 3 x 3 array; cell (i, j) has colour (i + j) mod 3 and slope
U, V, U + V for colours 0, 1, 2.  A point of the translate with offset q is the
nine marks slope(U, V) + q_ij; it lies on V° iff no mark is O or +-T and each of
the six packets has Cayley product r1 r2 r3 = 1, r = (y + 4)/(y - 4).
Offsets: pivots q_00 = q_01 = O, the other seven in {O, T, -T}^7 or in
{O, T2}^7 for one of the three nonzero 2-torsion points T2 (2,187 + 3 * 127).

Over a prime p = 1 mod 3 with 2 a cube mod p, all of E_0[2] and E_0[3] cap
{O, +-T} are rational.  For every offset the script enumerates ALL F_p-points
(U, V) of the reference packet curve (row 0) and counts those satisfying all six
packets.  Since each reference curve is absolutely irreducible (latin_genus.py:
conic, sextic and nonic, with irreducible cyclic lifts), one F_p point where a
further packet fails proves that the fibre contains no curve; a fibre equal
to the whole reference curve is a curve.
"""

import sys
from itertools import product

import numpy as np
from sympy import isprime


def choose_prime(lo=1500):
    p = lo
    while True:
        p += 1
        if isprime(p) and p % 3 == 1 and pow(2, (p - 1)//3, p) == 1:
            return p


def curve_points(p):
    pts = [None]                                   # index 0 = O
    sq = {}
    for y in range(p):
        sq.setdefault(y*y % p, []).append(y)
    for x in range(p):
        for y in sq.get((x**3 + 16) % p, []):
            pts.append((x, y))
    return pts


def add_points(P, Q, p):
    if P is None:
        return Q
    if Q is None:
        return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    if x1 == x2:
        lam = 3*x1*x1 * pow(2*y1, p - 2, p) % p
    else:
        lam = (y2 - y1) * pow(x2 - x1, p - 2, p) % p
    x3 = (lam*lam - x1 - x2) % p
    return (x3, (lam*(x1 - x3) - y1) % p)


def main():
    p = choose_prime()
    pts = curve_points(p)
    n = len(pts)
    index = {P: k for k, P in enumerate(pts)}
    add = np.zeros((n, n), dtype=np.int32)
    for i in range(n):
        for j in range(i, n):
            k = index[add_points(pts[i], pts[j], p)]
            add[i, j] = add[j, i] = k
    T, mT = index[(0, 4)], index[(0, p - 4)]
    xi_list = [x for x in range(p) if (x**3 + 16) % p == 0]
    assert len(xi_list) == 3
    T2s = [index[(x, 0)] for x in xi_list]
    O = 0
    # Cayley readings; chart = not O, T, -T
    r = np.zeros(n, dtype=np.int64)
    chart = np.ones(n, dtype=bool)
    chart[[O, T, mT]] = False
    for k, P in enumerate(pts):
        if chart[k]:
            x, y = P
            r[k] = (y + 4) * pow((y - 4) % p, p - 2, p) % p
    cells = [(i, j) for i in range(3) for j in range(3)]
    packets = [[(i, j) for j in range(3)] for i in range(3)] + [[(i, j) for i in range(3)] for j in range(3)]
    U = np.repeat(np.arange(n), n)
    Vv = np.tile(np.arange(n), n)
    UV = add[U, Vv]
    slope = {0: U, 1: Vv, 2: UV}
    free = [c for c in cells if c not in ((0, 0), (0, 1))]

    offsets = []
    for tail in product((O, T, mT), repeat=7):
        offsets.append(dict(zip(free, tail)))
    for T2 in T2s:
        for tail in product((O, T2), repeat=7):
            if any(tail):
                offsets.append(dict(zip(free, tail)))
    assert len(offsets) == 2568

    # reference curve points for each possible offset of cell (0, 2)
    ref_cache = {}
    for q02 in set(o[(0, 2)] for o in offsets):
        m0, m1, m2 = U, Vv, add[UV, q02]
        ok = chart[m0] & chart[m1] & chart[m2]
        ok &= (r[m0] * r[m1] % p * r[m2] % p) == 1
        ref_cache[q02] = np.nonzero(ok)[0]
    names = {O: 'O', T: 'T', mT: '-T', T2s[0]: 'T2a', T2s[1]: 'T2b', T2s[2]: 'T2c'}
    print(f'p = {p}, #E(F_p) = {n}')
    for q02, idx in ref_cache.items():
        print(f'  reference curve with cell (0,2) offset {names[q02]}: {len(idx)} F_p-points')

    uniform, curve_offsets, max_isolated = 0, [], 0
    for off in offsets:
        q = {(0, 0): O, (0, 1): O, **off}
        idx = ref_cache[q[(0, 2)]]
        Ui, Vi, UVi = U[idx], Vv[idx], UV[idx]
        marks = {}
        for (i, j) in cells:
            col = (i + j) % 3
            base = {0: Ui, 1: Vi, 2: UVi}[col]
            marks[(i, j)] = add[base, q[(i, j)]]
        ok = np.ones(len(idx), dtype=bool)
        for c in cells:
            ok &= chart[marks[c]]
        for pk in packets:
            prod_ = np.ones(len(idx), dtype=np.int64)
            for c in pk:
                prod_ = prod_ * r[marks[c]] % p
            ok &= prod_ == 1
        survivors = int(ok.sum())
        is_uniform = all(q[c] == q[((0, (i + j) % 3))] for c in cells for (i, j) in [c])
        if survivors == len(idx):
            curve_offsets.append((names.get(q[(0, 2)]), is_uniform))
        else:
            max_isolated = max(max_isolated, survivors)
            assert not is_uniform
        uniform += is_uniform
    print('offsets whose fibre is the whole reference curve:', curve_offsets)
    print('uniform offsets:', uniform, '; max F_p-points surviving on any other fibre:', max_isolated)
    assert len(curve_offsets) == 6 and all(u for _, u in curve_offsets)
    print('all assertions passed')


if __name__ == '__main__':
    main()
