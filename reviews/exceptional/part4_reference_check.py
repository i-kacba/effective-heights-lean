"""Referee check (part 4): independent replay of a few reference cases of the PART3 sieve.

Own code, independent of reference_sieve.py / pivot_sieve.cpp.  For a reference
packet model on E x E (pivot coordinates U, V) the script enumerates ALL
F_p-points of the reference curve on the marked chart, then finds every
triple of labels (a, b, s) -- rows a U + b V with Eisenstein coefficients of norm
<= 7 in pivot coordinates and a primary shift s -- whose cross-multiplied
packet equation  prod (y_i + 4) = prod (y_i - 4)  (homogeneous, so boundary
values are handled) holds at EVERY point.  Labels are reduced modulo the
cubic rotation (a, b, s) -> (w a, w b, [w] s), which preserves the reading.

Expected (PART3, section 2): for the three-direction references only the
literal reference triple and its inverse survive; for the repeated reference
every survivor uses only the two pivot slopes.

This is a necessary-condition test at one prime with all points of the curve
(about p of them), not a proof; agreement with the author's exact sieve on a
different label set is the evidence.
"""

import sys
from collections import defaultdict
from itertools import product

import numpy as np
from sympy import isprime


def choose_prime(lo):
    p = lo
    while True:
        p += 1
        if isprime(p) and p % 3 == 1 and pow(2, (p - 1)//3, p) == 1:
            return p


def setup(p):
    pts = [None]
    sq = defaultdict(list)
    for y in range(p):
        sq[y*y % p].append(y)
    for x in range(p):
        for y in sq.get((x**3 + 16) % p, []):
            pts.append((x, y))
    n = len(pts)
    index = {P: k for k, P in enumerate(pts)}

    def addp(P, Q):
        if P is None:
            return Q
        if Q is None:
            return P
        (x1, y1), (x2, y2) = P, Q
        if x1 == x2 and (y1 + y2) % p == 0:
            return None
        lam = (3*x1*x1*pow(2*y1, p-2, p) if x1 == x2 else (y2-y1)*pow(x2-x1, p-2, p)) % p
        x3 = (lam*lam - x1 - x2) % p
        return (x3, (lam*(x1 - x3) - y1) % p)
    add = np.zeros((n, n), dtype=np.int32)
    for i in range(n):
        for j in range(i, n):
            add[i, j] = add[j, i] = index[addp(pts[i], pts[j])]
    w = next(x for x in range(2, p) if (x*x + x + 1) % p == 0)
    rot = np.array([0] + [index[((P[0]*w) % p, P[1])] for P in pts[1:]], dtype=np.int32)
    neg = np.array([0] + [index[(P[0], (-P[1]) % p)] for P in pts[1:]], dtype=np.int32)
    num = np.ones(n, dtype=np.int64)
    den = np.ones(n, dtype=np.int64)                      # O -> (1 : 1)
    for k, P in enumerate(pts[1:], 1):
        num[k], den[k] = (P[1] + 4) % p, (P[1] - 4) % p
    T, mT = index[(0, 4)], index[(0, p - 4)]
    xis = [x for x in range(p) if (x**3 + 16) % p == 0]
    T2 = [index[(x, 0)] for x in xis]
    return dict(p=p, n=n, add=add, rot=rot, neg=neg, num=num, den=den, T=T, mT=mT, T2=T2, w=w)


def int_mult(S, k):
    """Array P -> k P."""
    n = S['n']
    res = np.zeros(n, dtype=np.int32)                    # O
    base = np.arange(n, dtype=np.int32) if k >= 0 else S['neg'].copy()
    for _ in range(abs(k)):
        res = S['add'][res, base]
    return res


def eis_mult(S, alpha):
    a, b = alpha
    return S['add'][int_mult(S, a), int_mult(S, b)[S['rot']]]


def eis_norm(z):
    a, b = z
    return a*a - a*b + b*b


def rot_eis(z):
    a, b = z
    return (-b, a - b)


def references(S, kind, tau):
    p, add, n = S['p'], S['add'], S['n']
    chart = np.ones(n, dtype=bool)
    chart[[0, S['T'], S['mT']]] = False
    U = np.repeat(np.arange(n), n)
    V = np.tile(np.arange(n), n)
    if kind == 'rainbow':
        third = add[add[U, V], tau]
        marks = (U, V, third)
    elif kind == 'ramified+':
        pi = eis_mult(S, (1, -1))
        third = add[add[pi[U], S['neg'][V]], tau]
        marks = (U, V, third)
    elif kind == 'repeat+':
        marks = (U, add[U, tau], V)
    ok = chart[marks[0]] & chart[marks[1]] & chart[marks[2]]
    lhs = S['num'][marks[0]] * S['num'][marks[1]] % p * S['num'][marks[2]] % p
    rhs = S['den'][marks[0]] * S['den'][marks[1]] % p * S['den'][marks[2]] % p
    ok &= lhs == rhs
    idx = np.nonzero(ok)[0]
    return U[idx], V[idx]


def run(S, kind, tau, shifts):
    p = S['p']
    U, V = references(S, kind, tau)
    scalars = [(a, b) for a in range(-3, 4) for b in range(-3, 4) if eis_norm((a, b)) <= 7]
    mult = {s: eis_mult(S, s) for s in scalars}
    labels = [(a, b, s) for a in scalars for b in scalars for s in shifts if (a, b) != ((0, 0), (0, 0))]
    N = len(labels)
    num = np.zeros((N, len(U)), dtype=np.int64)
    den = np.zeros((N, len(U)), dtype=np.int64)
    for k, (a, b, s) in enumerate(labels):
        m = S['add'][S['add'][mult[a][U], mult[b][V]], s]
        num[k], den[k] = S['num'][m], S['den'][m]
    # P^1 value at the first point: p for infinity
    v0 = np.where(den[:, 0] == 0, p, num[:, 0] * np.array([pow(int(d), p - 2, p) if d else 0 for d in den[:, 0]]) % p)
    by_val = defaultdict(list)
    for k in range(N):
        by_val[int(v0[k])].append(k)
    inv = [0] + [pow(i, p - 2, p) for i in range(1, p)]
    num0 = num[:, :6].tolist()
    den0 = den[:, :6].tolist()
    survivors = set()
    allk = list(range(N))
    for i in range(N):
        for j in range(i, N):
            vi, vj = int(v0[i]), int(v0[j])
            vals = {vi, vj}
            if 0 in vals and p in vals and not (vi == vj):
                cand = allk
            elif 0 in vals:
                cand = by_val[p]
            elif p in vals:
                cand = by_val[0]
            else:
                cand = by_val[inv[vi * vj % p]]
            for k in cand:
                if k < j:
                    continue
                # cheap homogeneous prefilter at a few points before the full check
                if any((num0[i][q] * num0[j][q] * num0[k][q] - den0[i][q] * den0[j][q] * den0[k][q]) % p
                       for q in range(1, 6)):
                    continue
                lhs = num[i] * num[j] % p * num[k] % p
                rhs = den[i] * den[j] % p * den[k] % p
                if np.array_equal(lhs, rhs):
                    survivors.add((i, j, k))

    def canon(label):
        a, b, s = label
        out = []
        for _ in range(3):
            out.append((a, b, s))
            a, b = rot_eis(a), rot_eis(b)
            s = int(S['rot'][s])
        return min(out)
    canon_triples = {tuple(sorted(canon(labels[t]) for t in tri)) for tri in survivors}
    return len(U), N, canon_triples


if __name__ == '__main__':
    p = choose_prime(int(sys.argv[1]) if len(sys.argv) > 1 else 700)
    S = setup(p)
    O, T, mT = 0, S['T'], S['mT']
    flex = [O, T, mT]
    two = [O] + S['T2']
    name = {O: 'O', T: 'T', mT: '-T', S['T2'][0]: 'T2a', S['T2'][1]: 'T2b', S['T2'][2]: 'T2c'}
    pretty = lambda tri: [(a, b, name[s]) for a, b, s in tri]
    print(f'p = {p}, #E(F_p) = {S["n"]}')
    cases = [('rainbow', O, flex), ('rainbow', T, flex), ('rainbow', S['T2'][0], two),
             ('ramified+', O, flex), ('repeat+', T, flex)]
    for kind, tau, shifts in cases:
        npts, nlab, tris = run(S, kind, tau, shifts)
        print(f'{kind:9s} tau={name[tau]:3s}: {npts} reference points, {nlab} labels, '
              f'{len(tris)} surviving triples (mod independent cubic rotations)')
        for t in sorted(tris):
            print('     ', pretty(t))
