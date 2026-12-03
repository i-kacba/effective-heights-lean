"""Referee's independent re-implementation of the PART4 bounded searches (ranks 2-4) on a sample.

Independent of the author's driver except for the final call to the refereed finite-list grid
search (exotic/wildcard/grid_search.py). Per class d:
  1. PARI (fresh call): ellrank, ellsaturation to 200, rational torsion points.
  2. Height intervals for the basis and all pairwise sums/differences from 6 exact duplications of
     t = x^3/(16d) with the refereed constants [-log(72)/6, log(9)/6] (float logs, 1e-9 margin);
     lower and upper Gram forms by moving the off-diagonal radii to the diagonals.
  3. Index bound I^2 <= gamma_r^r det(upper) / 0.074^r (uniform floor, replayed in this attack);
     I = 1 if the bound is below 200 (saturation to 200 done in step 1).
  4. All integer vectors with lower form <= h0 (the author's h0 from the table), all torsion
     translates; packet screen u(y) = (y+s)/(y-s) modulo two primes below 2^31 (numpy, multimap);
     exact rational packet test; grid search on exact packet points.
Usage: python part4_search.py GP d1 d2 ...   (reads h0 from exotic/parity/cube-class-table-3000.csv)
Changes from part3_search.py: any odd prime with Tonelli-Shanks square roots; saturation in PARI to
max(200, PARI-height index bound with the 0.074 floor); vectors enumerated by a Cholesky recursion.
"""

import csv
import itertools
import json
import math
import subprocess
import sys
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "exotic" / "wildcard"))
from grid_search import add, grids  # noqa: E402

L_E, U_E, MARGIN = math.log(72) / 6, math.log(9) / 6, 1e-9
GAMMA = {1: 1, 2: 4 / 3, 3: 2, 4: 4}  # gamma_r^r


def logint(n):
    n = abs(n)
    b = n.bit_length()
    return math.log(n) if b <= 1000 else math.log(n >> (b - 900)) + (b - 900) * math.log(2)


def hinterval(k, x, dup=6):
    t = Q(x) ** 3 / k
    a, b = t.numerator, t.denominator
    for _ in range(dup):
        a, b = a * (a - 8 * b) ** 3, 64 * b * (a + b) ** 3
        g = math.gcd(a, b)
        a, b = a // g, b // g
    h = max(logint(a), logint(b))
    s = 4 ** dup
    return h / (6 * s) - L_E / s - MARGIN, h / (6 * s) + U_E / s + MARGIN


def neg(P):
    return None if P is None else (P[0], -P[1])


def mul(P, n):
    if n < 0:
        P, n = neg(P), -n
    R = None
    while n:
        if n & 1:
            R = add(R, P)
        P = add(P, P)
        n >>= 1
    return R


def gp_data(gp, ds):
    code = "default(nbthreads,1);default(parisizemax,400000000);setrand(7);\n"
    for d in ds:
        code += (f"E=ellinit([0,0,0,0,{16 * d}]);R=ellrank(E,2);"
                 f"if(#R[4]<R[1],R=ellrank(E,4,R[4]));r=#R[4];gam=[1,4/3,2,4,8][r];"
                 f"SB=max(200,ceil(sqrt(1.01*gam*matdet(ellheightmatrix(E,R[4])/2)/0.074^r))+2);"
                 f"B=ellsaturation(E,R[4],SB);T=elltors(E);"
                 f"TP=if(T[1]==1,[],vector(T[1]-1,i,ellmul(E,T[3][1],i)));"
                 f"print([{d},R[1],R[2],apply(v->apply(x->Str(x),v),B),apply(v->apply(x->Str(x),v),TP)]);\n")
    out = subprocess.run([gp, "-fq"], input=code + "quit;\n", capture_output=True, text=True, check=True).stdout
    return [json.loads(line) for line in out.splitlines() if line.startswith("[")]


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def sqrt_mod(a, p):
    a %= p
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    m, c, t, r = s, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) // 2, p)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1:
            t2 = t2 * t2 % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c, t, r = i, b * b % p, t * b * b % p, r * b % p
    assert r * r % p == a
    return r


def primes_for(k, count=2):
    out, p = [], 2 ** 31 - 1
    while len(out) < count:
        p -= 2
        if is_prime(p) and k % p and pow(k % p, (p - 1) // 2, p) == 1:
            out.append((p, sqrt_mod(k, p)))
    return out


def enumerate_ellipse(G, h0):
    """All integer vectors v with v^T G v <= h0 (float Cholesky recursion, small outward margin)."""
    r = len(G)
    L = np.linalg.cholesky(G)  # G = L L^T; with w = L^T v, |w|^2 = v^T G v
    U = L.T
    out = []
    v = [0] * r
    cap = h0 * (1 + 1e-9) + 1e-9

    def rec(i, rem):
        # w_i = U[i,i] v_i + sum_{j>i} U[i,j] v_j
        off = sum(U[i, j] * v[j] for j in range(i + 1, r))
        rad = math.sqrt(max(rem, 0.0)) / U[i, i]
        c = -off / U[i, i]
        for n in range(math.ceil(c - rad - 1e-9), math.floor(c + rad + 1e-9) + 1):
            v[i] = n
            w = U[i, i] * n + off
            nr = rem - w * w
            if nr >= -1e-9 * (1 + h0):
                if i == 0:
                    out.append(tuple(v))
                else:
                    rec(i - 1, nr)
        v[i] = 0

    rec(r - 1, cap)
    return out


def ec_add(P, R, p):
    if P is None:
        return R
    if R is None:
        return P
    (x1, y1), (x2, y2) = P, R
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    lam = (3 * x1 * x1 * pow(2 * y1, -1, p) if x1 == x2 else (y2 - y1) * pow((x2 - x1) % p, -1, p)) % p
    x3 = (lam * lam - x1 - x2) % p
    return x3, (lam * (x1 - x3) - y1) % p


def red(P, p):
    if P is None or P[0].denominator % p == 0:
        return None
    return tuple(c.numerator * pow(c.denominator, -1, p) % p for c in P)


def run_class(d, h0, data):
    t0 = time.time()
    _, r1, r2, basis_s, tors_s = data
    k = 16 * d
    assert r1 == r2, (d, r1, r2)
    r = r1
    basis = [tuple(map(Q, P)) for P in basis_s]
    tors = [None] + [tuple(map(Q, P)) for P in tors_s]
    assert len(basis) == r and all(P[1] ** 2 == P[0] ** 3 + k for P in basis + tors[1:])
    diag = [hinterval(k, P[0]) for P in basis]
    lo = np.zeros((r, r))
    hi = np.zeros((r, r))
    for i in range(r):
        lo[i, i], hi[i, i] = diag[i]
    for i, j in itertools.combinations(range(r), 2):
        pl = hinterval(k, add(basis[i], basis[j])[0])
        mi = hinterval(k, add(basis[i], neg(basis[j]))[0])
        a, b = (pl[0] - mi[1]) / 4, (pl[1] - mi[0]) / 4
        mid, rad = (a + b) / 2, (b - a) / 2 + 1e-12
        lo[i, j] = lo[j, i] = hi[i, j] = hi[j, i] = mid
        for t in (i, j):
            lo[t, t] -= rad
            hi[t, t] += rad
    assert np.all(np.linalg.eigvalsh(lo) > 0)
    index = math.sqrt(GAMMA[r] * np.linalg.det(hi) / 0.074 ** r)
    vecs = enumerate_ellipse(lo, h0)
    box = [max(abs(v[i]) for v in vecs) for i in range(r)]
    # modular screen over all torsion translates (vector 0 with T = O dropped)
    # A bare torsion point with x <= 0 cannot be a mark (marks have x > 0); (0, +-sqrt(k)) would
    # also make u undefined at every prime. Torsion translates of nonzero vectors are all kept.
    pts = [(ti, v) for v in vecs for ti in range(len(tors))
           if any(v) or (tors[ti] is not None and tors[ti][0] > 0)]
    cand = None
    for p, s in primes_for(k):
        mult = []
        for P, b in zip(basis, box):
            Pm, tab, cur = red(P, p), {0: None}, None
            for n in range(1, b + 1):
                cur = ec_add(cur, Pm, p)
                tab[n], tab[-n] = cur, (None if cur is None else (cur[0], -cur[1] % p))
            mult.append(tab)
        tm = [red(T, p) for T in tors]
        u = np.empty(len(pts), dtype=np.int64)
        for n, (ti, v) in enumerate(pts):
            Pm = tm[ti]
            for tab, c in zip(mult, v):
                Pm = ec_add(Pm, tab[c], p)
            if Pm is None or (Pm[1] - s) % p == 0 or (Pm[1] + s) % p == 0:
                raise SystemExit(f"degenerate reduction d={d} p={p} at {(ti, v)}")
            u[n] = (Pm[1] + s) * pow((Pm[1] - s) % p, -1, p) % p
        inv_u = np.array([pow(int(x), -1, p) for x in u], dtype=np.int64)
        order = np.argsort(u, kind="stable")
        su = u[order]
        hits = set()
        for a in range(len(u)):
            w = (inv_u[a] * inv_u[a:]) % p
            pos = np.searchsorted(su, w)
            pos[pos == len(su)] = 0
            for o in np.nonzero(su[pos] == w)[0]:
                tgt = int(w[o])
                lo_i, hi_i = np.searchsorted(su, tgt, "left"), np.searchsorted(su, tgt, "right")
                for c in order[lo_i:hi_i]:
                    hits.add(tuple(sorted((a, a + int(o), int(c)))))
        cand = hits if cand is None else cand & hits
    cache = {}

    def point(n):
        if n not in cache:
            ti, v = pts[n]
            P = tors[ti]
            for B, c in zip(basis, v):
                P = add(P, mul(B, c))
            cache[n] = P
        return cache[n]

    exact = [t for t in cand if point(t[0]) and point(t[1]) and point(t[2]) and
             point(t[0])[1] * point(t[1])[1] + point(t[1])[1] * point(t[2])[1] + point(t[2])[1] * point(t[0])[1] == -k]
    active = sorted({n for t in exact for n in t})
    found = set(grids(d, [point(n) for n in active]))
    positive = sum(1 for t in exact if all(point(n)[0] > 0 for n in t))
    return dict(d=d, rank=r, h0=h0, index_bound=round(index, 2), vectors=len(vecs), points=len(vecs) * len(tors),
                modular_triples=len(cand), exact_packets=len(exact), positive_packets=positive,
                grids=len(found), seconds=round(time.time() - t0, 2))


def main():
    gp, ds = sys.argv[1], [int(x) for x in sys.argv[2:]]
    table = {int(r["d"]): r for r in csv.DictReader(open(ROOT / "exotic/parity/cube-class-table-3000.csv"))}
    data = {row[0]: row for row in gp_data(gp, ds)}
    for d in ds:
        res = run_class(d, int(table[d]["h0"]), data[d])
        res["author_ellipse"] = int(table[d]["ellipse_size"])
        res["author_index"] = int(table[d]["index_bound"])
        print(json.dumps(res), flush=True)


if __name__ == "__main__":
    main()
