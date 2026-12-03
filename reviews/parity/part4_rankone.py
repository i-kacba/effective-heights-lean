"""Referee's independent check of the PART4 rank-one argument on a sample of classes.

For each rank-one class d (E_d: y^2 = x^3 + 16d):
  1. Generator: fresh PARI ellrank (effort 2); if no point is found, the author's point from
     cube-class-ranks-3000.jsonl is used (reported). Saturation: index <= sqrt(hhat(G)/0.074)
     (PARI height, 1% margin; uniform floor of the earlier attack, replayed in this attack), then
     ellsaturation to that bound + 2; the saturated point W is used (index^2 of the found point reported).
  2. All points n G + T, |n| <= 74, T rational torsion; packet screen u = (y+s)/(y-s) modulo two
     primes below 2^31 (numpy); exact rational test of the packet identity
     y_a y_b + y_b y_c + y_c y_a = -16d on the surviving index triples; count triples with three
     distinct positive abscissae.
  3. Compare with the author's row (status excluded_rank_one_index74, h0) and generator height.
Usage: python part4_rankone.py GP d1 d2 ...
"""

import csv
import json
import math
import subprocess
import sys
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "exotic" / "wildcard"))
from grid_search import add  # noqa: E402  (exact chord-tangent law on y^2 = x^3 + 16d)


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
    """Tonelli-Shanks square root of a quadratic residue a modulo an odd prime p."""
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


def gp_data(gp, ds, author):
    code = "default(nbthreads,1);default(parisizemax,300000000);setrand(99);\n"
    for d in ds:
        ap = author.get(d)
        fallback = f"[[{ap[0]},{ap[1]}]]" if ap else "[]"
        code += (
            f"E=ellinit([0,0,0,0,{16 * d}]);R=ellrank(E,2);src=\"own\";"
            f"if(#R[4]<1,R[4]={fallback};src=\"author\");"
            f"G=R[4][1];h=ellheight(E,G)/2;B=floor(sqrt(1.01*h/0.074))+2;"
            f"W=ellsaturation(E,[G],B)[1];ratio=round(ellheight(E,G)/ellheight(E,W));T=elltors(E);"
            f"TP=if(T[1]==1,[],vector(T[1]-1,i,ellmul(E,T[3][1],i)));"
            f"print([{d},R[1],R[2],src,apply(x->Str(x),W),ratio,Str(h),B,"
            f"apply(v->apply(x->Str(x),v),TP)]);\n")
    out = subprocess.run([gp, "-fq"], input=code + "quit;\n", capture_output=True, text=True, check=True).stdout
    return {row[0]: row for row in (json.loads(l) for l in out.splitlines() if l.startswith("["))}


def check(d, row):
    _, r1, r2, src, G, ratio, h, B, tors_s = row
    k = 16 * d
    G = tuple(map(Q, G))  # the saturated generator W
    tors = [None] + [tuple(map(Q, P)) for P in tors_s]
    assert (r1, r2) == (1, 1) and G[1] ** 2 == G[0] ** 3 + k
    sat_ok = ratio  # index^2 of the found point in the saturated one (1 if it was a generator)
    pts = [(n, t) for n in range(-74, 75) for t in range(len(tors)) if n != 0]
    cand = None
    for p, s in primes_for(k):
        Gm = red(G, p)
        mult, cur = {0: None}, None
        for n in range(1, 75):
            cur = ec_add(cur, Gm, p)
            mult[n], mult[-n] = cur, (None if cur is None else (cur[0], -cur[1] % p))
        tm = [red(T, p) for T in tors]
        u = np.empty(len(pts), dtype=np.int64)
        for i, (n, t) in enumerate(pts):
            P = ec_add(mult[n], tm[t], p)
            if P is None or (P[1] - s) % p == 0 or (P[1] + s) % p == 0:
                raise SystemExit(f"degenerate reduction d={d} p={p}")
            u[i] = (P[1] + s) * pow((P[1] - s) % p, -1, p) % p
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

    def point(i):
        if i not in cache:
            n, t = pts[i]
            cache[i] = add(mul(G, n), tors[t])
        return cache[i]

    exact = [t for t in cand if sum(point(t[a])[1] * point(t[b])[1] for a, b in ((0, 1), (1, 2), (0, 2))) == -k]
    scalene_pos = [t for t in exact if len({point(i)[0] for i in t}) == 3 and all(point(i)[0] > 0 for i in t)]
    return dict(d=d, generator_source=src, h_G=float(h), sat_bound=B, found_point_index_squared=sat_ok,
                torsion=len(tors), modular_triples=len(cand), exact_packets=len(exact),
                positive_scalene_packets=len(scalene_pos),
                exact_packet_indices=sorted({tuple(sorted(pts[i] for i in t)) for t in exact})[:6])


def main():
    gp, ds = sys.argv[1], [int(x) for x in sys.argv[2:]]
    par = ROOT / "exotic" / "parity"
    J = {j[0]: j for j in map(json.loads, open(par / "cube-class-ranks-3000.jsonl"))}
    author = {d: J[d][7][0] for d in ds if J[d][7]}
    table = {int(r["d"]): r for r in csv.DictReader(open(par / "cube-class-table-3000.csv"))}
    data = gp_data(gp, ds, author)
    for d in ds:
        res = check(d, data[d])
        res["author_status"] = table[d]["status"]
        res["author_h0"] = table[d]["h0"]
        res["author_index_bound"] = table[d]["index_bound"]
        print(json.dumps(res), flush=True)


if __name__ == "__main__":
    main()
