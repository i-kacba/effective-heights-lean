"""Referee check (part 5): direct all-lifts test for one nonunit integer pivot.

Own code, independent of nonunit_certificate.py and reference_sieve.py.

Packet rows a = (-2,-1), b = (-1,1), c = a - b = (-1,-2): integer rows of entry
norm <= 7 with det(a, b) = -3, a three-unit (mixed) local word, and every
pairwise determinant non-unit.  On the parameter surface E x E (point z) the
packet marks are

    U = a.z + s_u,   V = b.z + s_v,   W = c.z + s_w,   s_w = tau + s_u - s_v,

with shifts in G = F + E[2], so that W = U - V + tau.  The map z -> (U, V) has
kernel of order 9 (inside E[3]^2), rational at p = 1 mod 3.

Definition-level test.  A component Z of the pullback of the reference curve
{r(U) r(V) r(W) = 1} surjects onto the reference curve.  If a label triple
gives an identity on Z, then over EVERY smooth F_p-point w of the reference
curve (Hensel lifts w to characteristic zero; Z has a point above the lift,
whose reduction is one of the 9 F_p-points z above w) the homogeneous packet
equation holds at some z above w.  The script keeps exactly the triples with
that property for all smooth w at one prime.

Labels: (row, shift) with row an integer vector in [-2, 2]^2 whose determinant
with each of a, b, c is not a unit (the no-unit sector), shift in G.  Expected
(PART4 section 5): only the literal triple and its inverse survive.
"""

import sys
from collections import defaultdict
from itertools import product

import numpy as np
from sympy import isprime

A, B = (-2, -1), (-1, 1)
C = (A[0] - B[0], A[1] - B[1])


def choose_prime(lo):
    p = lo
    while True:
        p += 1
        if isprime(p) and p % 3 == 1 and pow(2, (p - 1)//3, p) == 1:
            return p


def setup(p):
    sq = defaultdict(list)
    for y in range(p):
        sq[y*y % p].append(y)
    pts = [None] + [(x, y) for x in range(p) for y in sq.get((x**3 + 16) % p, [])]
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
    neg = np.array([0] + [index[(P[0], -P[1] % p)] for P in pts[1:]], dtype=np.int32)
    xs = np.array([0] + [P[0] for P in pts[1:]], dtype=np.int64)
    num = np.array([1] + [(P[1] + 4) % p for P in pts[1:]], dtype=np.int64)
    den = np.array([1] + [(P[1] - 4) % p for P in pts[1:]], dtype=np.int64)
    mult = {0: np.zeros(n, dtype=np.int32), 1: np.arange(n, dtype=np.int32)}
    for k in range(2, 3):
        mult[k] = add[mult[k-1], np.arange(n)]
    for k in (1, 2):
        mult[-k] = neg[mult[k]]
    T, mT = index[(0, 4)], index[(0, p - 4)]
    e2 = [0] + [index[P] for P in pts[1:] if P[1] == 0]
    G = sorted({int(add[f, t]) for f in (0, T, mT) for t in e2})
    assert len(G) == 12
    return dict(p=p, n=n, add=add, neg=neg, xs=xs, num=num, den=den, mult=mult, T=T, mT=mT, e2=e2, G=G)


def act(S, row, Z1, Z2):
    return S['add'][S['mult'][row[0]][Z1], S['mult'][row[1]][Z2]]


def det(u, v):
    return u[0]*v[1] - u[1]*v[0]


def run(S, su, sv, tau):
    p, add, n = S['p'], S['add'], S['n']
    sw = int(add[add[tau, su], S['neg'][sv]])
    Z1 = np.repeat(np.arange(n, dtype=np.int32), n)
    Z2 = np.tile(np.arange(n, dtype=np.int32), n)
    U = add[act(S, A, Z1, Z2), su]
    V = add[act(S, B, Z1, Z2), sv]
    W = add[act(S, C, Z1, Z2), sw]
    assert np.array_equal(W, add[add[U, S['neg'][V]], tau])
    off = [0, S['T'], S['mT']]
    ok = ~np.isin(U, off) & ~np.isin(V, off) & ~np.isin(W, off)
    ok &= (S['num'][U]*S['num'][V] % p*S['num'][W] % p) == (S['den'][U]*S['den'][V] % p*S['den'][W] % p)
    xu, xv, xw = S['xs'][U], S['xs'][V], S['xs'][W]
    ok &= ~(((xw + xu) % p == 0) & ((xw - xv) % p == 0))       # smooth on the reference curve
    Z1, Z2, U, V = Z1[ok], Z2[ok], U[ok], V[ok]
    fibres = defaultdict(list)
    for k, key in enumerate((U.astype(np.int64)*n + V).tolist()):
        fibres[key].append(k)
    sizes = {len(f) for f in fibres.values()}
    assert sizes == {9}, sizes                                   # full split kernel of order d^2 = 9
    rows = [r for r in product(range(-2, 3), repeat=2) if r != (0, 0)
            and all(abs(det(r, q)) != 1 for q in (A, B, C))]
    labels = [(r, s) for r in rows for s in S['G']]
    L = len(labels)
    num = np.empty((L, len(Z1)), dtype=np.int64)
    den = np.empty((L, len(Z1)), dtype=np.int64)
    for k, (r, s) in enumerate(labels):
        m = add[act(S, r, Z1, Z2), s]
        num[k], den[k] = S['num'][m], S['den'][m]
    order = list(fibres.values())
    inv = np.array([0] + [pow(i, p - 2, p) for i in range(1, p)], dtype=np.int64)

    def holding_triples(point):
        """All sorted label triples whose homogeneous packet equation holds at one point."""
        nu, de = num[:, point], den[:, point]
        reg = (nu != 0) & (de != 0)
        val = np.where(reg, nu*inv[de] % p, -1)
        by = defaultdict(list)
        for k in np.nonzero(reg)[0]:
            by[int(val[k])].append(int(k))
        out = set()
        regs = np.nonzero(reg)[0]
        for i in regs:
            for j in regs[regs >= i]:
                for k in by.get(int(inv[val[i]*val[j] % p]), ()):
                    if k >= j:
                        out.add((int(i), int(j), int(k)))
        zeros, poles = np.nonzero(nu == 0)[0], np.nonzero(de == 0)[0]
        for i in zeros:
            for j in poles:
                for k in range(L):
                    out.add(tuple(sorted((int(i), int(j), k))))
        return out
    survivors = set()
    for point in order[0]:
        survivors |= holding_triples(point)
    cand = np.array(sorted(survivors), dtype=np.int64).reshape(-1, 3)
    for fib in order[1:]:
        if len(cand) == 0:
            break
        keep = np.zeros(len(cand), dtype=bool)
        for point in fib:
            i, j, k = cand[:, 0], cand[:, 1], cand[:, 2]
            keep |= (num[i, point]*num[j, point] % p*num[k, point] % p) == \
                    (den[i, point]*den[j, point] % p*den[k, point] % p)
        cand = cand[keep]
    triples = {tuple(sorted(labels[t] for t in tri)) for tri in cand.tolist()}
    neg = S['neg']
    literal = {tuple(sorted([(A, su), (B, sv), (C, sw)])),
               tuple(sorted([((-A[0], -A[1]), int(neg[su])), ((-B[0], -B[1]), int(neg[sv])),
                             ((-C[0], -C[1]), int(neg[sw]))]))}
    return dict(witnesses=len(order), rows=len(rows), labels=L, triples=triples, literal=literal)


if __name__ == '__main__':
    p = choose_prime(int(sys.argv[1]) if len(sys.argv) > 1 else 700)
    S = setup(p)
    T, T2 = S['T'], S['e2'][1]
    TT2 = int(S['add'][T, T2])
    print(f'p = {p}, #E(F_p) = {S["n"]}; pivot a = {A}, b = {B}, c = a - b = {C}, det = {det(A, B)}')
    names = {0: 'O', T: 'T', S['mT']: '-T', T2: 'T2', TT2: 'T+T2'}
    for su, sv in ((0, 0), (0, T)):                 # the image of F^2 is {(x, -x)}: two cokernel classes
        for tau in (0, T, T2, TT2):
            res = run(S, su, sv, tau)
            ok = res['triples'] == res['literal']
            print(f'pivot shifts ({names[su]}, {names[sv]}), tau = {names[tau]:4s}: {res["witnesses"]} smooth '
                  f'witnesses with 9 lifts each, {res["rows"]} rows, {res["labels"]} labels, '
                  f'{len(res["triples"])} surviving triples; only literal triple and inverse: {ok}', flush=True)
            if not ok:
                for t in sorted(res['triples']):
                    print('     ', t)
    import resource
    print('peak memory (MB):', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024)
