"""Referee check (part 5): full E[6] label menu on the ramified reference curve.

Own code, independent of reference_sieve.py / pivot_sieve.cpp / pivot_boxes.py.

Reference curve (PART4 section 4, "ramified+"): on E x E with pivot
coordinates (U, V),

    marks U, V, W = [1 - w] U - V + tau,      r(U) r(V) r(W) = 1,

all three marks on the chart (not O, T, -T).  For a prime p = 1 mod 3 with 2 a
cube, all of E[6] is F_p-rational.  The script enumerates every F_p-point of
the reference curve, keeps the smooth ones (the gradient of log r(U)r(V)r(W),
computed from dlog r = -24 w_inv / x, is nonzero), and finds every unordered
triple of labels (a, b, s) -- the point a U + b V + s with Eisenstein a, b of
norm <= 7 and s in E[6] -- whose homogeneous packet equation

    prod (y_i + 4) = prod (y_i - 4)        (O read as (1 : 1))

holds at every smooth point.  Labels are taken modulo the cubic rotation
(a, b, s) -> (w a, w b, [w] s), which preserves the reading.

A smooth F_p-point lifts by Hensel to a point of the characteristic-zero
reference curve (irreducible for this connected reference), so a triple that
fails at one smooth point is not an identity on that curve.  Survivors are only
candidates.  Expected if PART4's E[6]^7 claim holds for this reference: only
the literal reference triple and its inverse survive, for every reference
shift tau, including tau in G = F + E[2].

Search: for each pair of labels (i, j) pick three smooth points where both are
finite and nonzero; the third label must then take the value 1/(v_i v_j) at
those points, found by a sorted-key lookup.  Every pair is covered by some
point triple (asserted), so the search is exhaustive.  Candidates are then
verified at all smooth points.
"""

import sys
from collections import defaultdict

import numpy as np
from sympy import isprime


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
    w = next(x for x in range(2, p) if (x*x + x + 1) % p == 0)
    rot = np.array([0] + [index[(P[0]*w % p, P[1])] for P in pts[1:]], dtype=np.int32)
    neg = np.array([0] + [index[(P[0], -P[1] % p)] for P in pts[1:]], dtype=np.int32)
    xs = np.array([0] + [P[0] for P in pts[1:]], dtype=np.int64)
    num = np.array([1] + [(P[1] + 4) % p for P in pts[1:]], dtype=np.int64)
    den = np.array([1] + [(P[1] - 4) % p for P in pts[1:]], dtype=np.int64)
    S = dict(p=p, n=n, pts=pts, index=index, add=add, rot=rot, neg=neg, xs=xs, num=num, den=den, w=w)
    # E[6] = E[2] + E[3] as explicit points
    e3 = [0, index[(0, 4)], index[(0, p - 4)]]
    e3 += [index[P] for P in pts[1:] if (P[0]**3 + 64) % p == 0]
    e2 = [0] + [index[P] for P in pts[1:] if P[1] == 0]
    assert len(e3) == 9 and len(e2) == 4, (len(e3), len(e2))
    S['e6'] = sorted({int(add[a, b]) for a in e3 for b in e2})
    assert len(S['e6']) == 36
    S['e3'], S['e2'] = e3, e2
    return S


def int_mult(S, k):
    res = np.zeros(S['n'], dtype=np.int32)
    base = np.arange(S['n'], dtype=np.int32) if k >= 0 else S['neg'].copy()
    for _ in range(abs(k)):
        res = S['add'][res, base]
    return res


def eis_mult(S, z):
    a, b = z
    return S['add'][int_mult(S, a), int_mult(S, b)[S['rot']]]


def eis_norm(z):
    a, b = z
    return a*a - a*b + b*b


def rot_eis(z):
    a, b = z
    return (-b, a - b)


def reference_points(S, tau):
    """Smooth chart points (U, V) of the ramified+ reference curve."""
    p, add, n = S['p'], S['add'], S['n']
    alpha = (1, -1)                                   # 1 - w
    alpha_val = (1 - S['w']) % p                      # its eigenvalue on the invariant differential
    pi = eis_mult(S, alpha)
    U = np.repeat(np.arange(n, dtype=np.int32), n)
    V = np.tile(np.arange(n, dtype=np.int32), n)
    W = add[add[pi[U], S['neg'][V]], tau]
    off = {0, S['index'][(0, 4)], S['index'][(0, p - 4)]}
    ok = ~np.isin(U, list(off)) & ~np.isin(V, list(off)) & ~np.isin(W, list(off))
    ok &= (S['num'][U] * S['num'][V] % p * S['num'][W] % p) == (S['den'][U] * S['den'][V] % p * S['den'][W] % p)
    U, V, W = U[ok], V[ok], W[ok]
    xu, xv, xw = S['xs'][U], S['xs'][V], S['xs'][W]
    # d log f = -24 (du/x_U + dv/x_V + (alpha du - dv)/x_W): singular iff both partials vanish
    singular = ((xw + alpha_val * xu) % p == 0) & ((xw - xv) % p == 0)
    return U[~singular], V[~singular], int(singular.sum())


def search(S, U, V, labels, mult):
    p = S['p']
    N, P = len(labels), len(U)
    num = np.empty((N, P), dtype=np.int64)
    den = np.empty((N, P), dtype=np.int64)
    for k, (a, b, s) in enumerate(labels):
        m = S['add'][S['add'][mult[a][U], mult[b][V]], s]
        num[k], den[k] = S['num'][m], S['den'][m]
    inv = np.array([0] + [pow(i, p - 2, p) for i in range(1, p)], dtype=np.int64)
    val = num * inv[den] % p                          # meaningful where regular
    regular = (num != 0) & (den != 0)
    # point triples used for hashing
    rng = np.random.default_rng(1)
    passes = []
    covered_any = np.zeros(N, dtype=bool)
    for _ in range(60):
        q = rng.choice(P, 3, replace=False)
        reg = regular[:, q].all(axis=1)
        keys = val[:, q[0]] * p * p + val[:, q[1]] * p + val[:, q[2]]
        keys = np.where(reg, keys, -1)
        order = np.argsort(keys, kind='stable')
        passes.append((q, reg, keys[order], order))
        covered_any |= reg
    assert covered_any.all()
    candidates = set()
    uncovered = 0
    for i in range(N):
        js = np.arange(i, N)
        todo = np.ones(len(js), dtype=bool)
        for q, reg, skeys, order in passes:
            if not reg[i]:
                continue
            sel = todo & reg[js]
            if not sel.any():
                continue
            jj = js[sel]
            t = [inv[val[i, qq] * val[jj, qq] % p] for qq in q]
            tk = t[0] * p * p + t[1] * p + t[2]
            lo = np.searchsorted(skeys, tk, side='left')
            hi = np.searchsorted(skeys, tk, side='right')
            for a, l, h in zip(jj[hi > lo], lo[hi > lo], hi[hi > lo]):
                for k in order[l:h]:
                    if k >= a:
                        candidates.add((i, int(a), int(k)))
            todo[sel] = False
            if not todo.any():
                break
        if todo.any():
            # fallback: brute force over all k for the few uncovered pairs
            for a in js[todo]:
                uncovered += 1
                lhs = num[i] * num[a] % p
                rhs = den[i] * den[a] % p
                for k in range(a, N):
                    if np.array_equal(lhs * num[k] % p, rhs * den[k] % p):
                        candidates.add((i, int(a), k))
    survivors = []
    for i, j, k in candidates:
        if np.array_equal(num[i] * num[j] % p * num[k] % p, den[i] * den[j] % p * den[k] % p):
            survivors.append((i, j, k))
    return len(candidates), uncovered, survivors


def run(S, tau, bound=7):
    U, V, nsing = reference_points(S, tau)
    cap = 3
    scalars = [(a, b) for a in range(-cap, cap + 1) for b in range(-cap, cap + 1) if eis_norm((a, b)) <= bound]
    mult = {z: eis_mult(S, z) for z in scalars}
    raw = [(a, b, s) for a in scalars for b in scalars for s in S['e6'] if (a, b) != ((0, 0), (0, 0))]

    def canon(label):
        a, b, s = label
        out = []
        for _ in range(3):
            out.append((a, b, s))
            a, b, s = rot_eis(a), rot_eis(b), int(S['rot'][s])
        return min(out)
    labels = sorted({canon(l) for l in raw})
    assert 3 * len(labels) == len(raw)
    ncand, uncovered, surv = search(S, U, V, labels, mult)
    triples = {tuple(sorted(labels[t] for t in tri)) for tri in surv}
    zero = (0, 0)
    literal = set()
    for sign, t in ((1, tau), (-1, int(S['neg'][tau]))):
        lit = [((sign, 0), zero, 0), (zero, (sign, 0), 0), ((sign, -sign), (-sign, 0), t)]
        literal.add(tuple(sorted(canon(l) for l in lit)))
    return dict(points=len(U), singular=nsing, scalars=len(scalars), labels=len(labels),
                candidates=ncand, uncovered_pairs=uncovered, triples=triples, literal=literal)


if __name__ == '__main__':
    p = choose_prime(int(sys.argv[1]) if len(sys.argv) > 1 else 700)
    S = setup(p)
    ix = S['index']
    T = ix[(0, 4)]
    T2a = S['e2'][1]
    Sx = sorted(P for P in S['pts'][1:] if (P[0]**3 + 64) % p == 0)
    w = S['w']
    S3 = ix[((-4) % p, 4*(1 + 2*w) % p)]               # PART4's S_3 for this choice of w
    assert S['rot'][S3] == S['add'][S3, T]           # [w] S_3 = S_3 + T
    names = {'O': 0, 'T': T, 'T2': T2a, 'T+T2': int(S['add'][T, T2a]),
             'S3': S3, 'S3+T2': int(S['add'][S3, T2a])}
    bound = int(sys.argv[3]) if len(sys.argv) > 3 else 7
    print(f'p = {p}, #E(F_p) = {S["n"]}, |E[6](F_p)| = 36, coefficient norm <= {bound}')
    for name in (sys.argv[2].split(',') if len(sys.argv) > 2 else names):
        tau = names[name]
        res = run(S, tau, bound)
        lit_ok = res['triples'] == res['literal']
        print(f'ramified+ tau={name:5s}: {res["points"]} smooth points ({res["singular"]} singular), '
              f'{res["labels"]} labels, {res["candidates"]} hashed candidates, '
              f'{res["uncovered_pairs"]} brute-force pairs, {len(res["triples"])} surviving triples; '
              f'only literal triple and inverse: {lit_ok}', flush=True)
        if not lit_ok:
            for t in sorted(res['triples']):
                print('     ', t)
    import resource
    print('peak memory (MB):', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024)
