#!/usr/bin/env python3
"""Referee's direct implementation of the one-axis profile sieve (old and strengthened).

Written from the definitions in squares/profiles/REPORT.md sections 2-3 and
squares/effective/PART2.md section 3. Python standard library only; it imports
nothing from squares/. In particular:

* the 2-adic and 3-adic logarithms are NOT taken from the series Lambda_D(t):
  they are computed as t([p^r]P)/p^r with exact rational chord-tangent
  arithmetic (r = 1 and r = 2 must agree), i.e. from the group law alone;
* the odd-prime charts are re-enumerated from the nine square conditions, and
  every predicate is evaluated with its own F_p elliptic-curve arithmetic;
* the torsion cone is tested by brute force over the projective plane
  (does the coefficient line meet v_-^2 - 2 v_0^2 + v_+^2 = 0 over F_p?),
  not through the discriminant formula of the report.

Modes
  --mode old : the refereed single-axis sieve (to validate this code against
               squares/effective/single-axis-74.csv.gz)
  --mode new : the strengthened sieve of squares/profiles/REPORT.md
Precision at the cusp places is a parameter (default: the report's 2^9, 3^5).
"""

import argparse
import csv
import gzip
import json
import random
import sys
import time
from fractions import Fraction
from math import gcd, isqrt

OFF = (-1, 0, 1)
SLOW = False          # True: evaluate the group equation by explicit point additions
SHARD = None          # (i, n): restrict to every n-th profile


# ---------------------------------------------------------------- basics

def vp(n, p, cap=10**6):
    if n == 0:
        return cap
    n = abs(n)
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def is_prime(n):
    return n >= 2 and all(n % q for q in range(2, isqrt(n) + 1))


def profiles(lo, hi):
    """Primitive magnitude profiles (a,b,c), 0<=a<=c, lo<=max<=hi."""
    out = []
    for c in range(hi + 1):
        for a in range(c + 1):
            for b in range(hi + 1):
                if max(a, b, c) < lo:
                    continue
                if gcd(gcd(a, b), c) != 1:
                    continue
                out.append((a, b, c))
    out.sort(key=lambda q: (max(q), q))
    return out


def words(q):
    """Signed words with the middle sign fixed; endpoint signs free."""
    a, b, c = q
    return [(sa * a, b, sc * c) for sa in (1, -1) for sc in (1, -1)]


# ---------------------------------------------------------------- cusp places

def zp_sqrt(a, p, W):
    """A square root of a in Z_p modulo p^W (a a unit square)."""
    if p == 2:
        assert a % 8 == 1
        y = 1
        for k in range(3, W + 2):
            if (y * y - a) % (1 << (k + 1)):
                y += 1 << (k - 1)
        return y % (1 << W)
    M = p ** W
    y = next(r for r in range(1, p) if (r * r - a) % p == 0)
    # Newton iteration doubles the precision
    prec = 1
    while prec < W:
        prec = min(2 * prec, W)
        mod = p ** prec
        y = (y - (y * y - a) * pow(2 * y, -1, mod)) % mod
    return y % M


def ec_add_q(P, Q, a):
    """Chord-tangent law over Q for y^2 = x^3 + a x + b (b not needed)."""
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2:
        if y1 + y2 == 0:
            return None
        lam = (3 * x1 * x1 + a) / (2 * y1)
    else:
        lam = (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    return (x3, lam * (x1 - x3) - y1)


def ec_mul_q(P, n, a):
    R = None
    for bit in bin(n)[2:]:
        R = ec_add_q(R, R, a)
        if bit == "1":
            R = ec_add_q(R, P, a)
    return R


def frac_mod(f, p, K):
    """f in Z_p (as a Fraction) modulo p^K."""
    num, den = f.numerator, f.denominator
    vn, vd = vp(num, p), vp(den, p)
    assert vn >= vd, ("not integral", f)
    num //= p ** vn
    den //= p ** vd
    M = p ** K
    return (num * p ** (vn - vd) * pow(den, -1, M)) % M if vn - vd < K else 0


def cusp_log(x, d, p, K, W=None):
    """Formal logarithm (parameter t = x/y) of the aligned point with abscissa x
    on y^2 = x^3 - d^2 x, modulo p^K, computed as t([p^r]P)/p^r.

    [p]P lies in the formal group (t-valuation >= r for [p^r]P) and the formal
    logarithm is t - (2/5) D^2 t^5 + ..., so t([p^r]P)/p^r is correct modulo
    p^(2v(D)+4r+v_p(2)); we take the least such r reaching K and require r and
    r+1 to agree mod p^K.
    The point is an integer approximation of a Z_p-point to p^W; the exact
    rational chord-tangent law then runs on a curve within p^W of E_D."""
    if W is None:
        W = K + 24
    a_coef = -d * d
    f = x * (x * x - d * d)
    y = zp_sqrt(f % p ** W, p, W)
    align = 4 if p == 2 else 3
    if (x - y) % align:          # alignment: t = x/y = 1 mod 4 (p=2), mod 3 (p=3)
        y = (-y) % p ** W
    P = (Fraction(x), Fraction(y))
    vmin = 3 if p == 2 else 1
    r0 = 1
    while 2 * vmin + 4 * r0 + (1 if p == 2 else 0) < K:
        r0 += 1
    out = []
    Q = ec_mul_q(P, p ** r0, Fraction(a_coef))
    for r in (r0, r0 + 1):
        if r > r0:
            Q = ec_mul_q(Q, p, Fraction(a_coef))
        t = Q[0] / Q[1]
        out.append(frac_mod(t / p ** r, p, K))
    assert out[0] == out[1], ("log not stable", x, d, p)
    return out[0]


def cusp_patterns(p, R, K):
    """Distinct (l_-, l_+, v(s), exact?) over all charts m=1, d,s in step*Z/R."""
    step = 8 if p == 2 else 3
    M = p ** K
    vR = vp(R, p)
    pats = {}
    nchart = 0
    for d in range(0, R, step):
        for s in range(0, R, step):
            nchart += 1
            L = [cusp_log(1 + i * s, d, p, K) for i in OFF]
            assert L[1] % p, "central log not a unit"
            inv = pow(L[1], -1, M)
            vs = vp(s, p, cap=vR)
            key = (L[0] * inv % M, L[2] * inv % M, min(vs, vR), vs < vR)
            pats.setdefault(key, (d, s))
    return pats, nchart


def cusp_pass(p, K, pats, mode):
    """Return a function word -> bool (True if some chart pattern accepts it)."""
    def ok(u):
        return any(cusp_test(p, K, pat, u, mode) for pat in pats)
    return ok


def cusp_test(p, K, pat, u, mode):
    """The tests at a cusp place for one chart pattern and one signed word."""
    M = p ** K
    um, b, up = u
    C = um + b + up
    Dl = up - um
    for (lm, lp, s, exact) in (pat,):
            if (um * lm + b + up * lp) % M:
                continue
            # refereed depth tests (THEOREM sec. 3)
            if C != 0:
                if vp(C, p) < s - (1 if p == 2 else 0):
                    continue
            else:
                if vp(Dl, p) < s - (2 if p == 2 else 0):
                    continue
            if mode == "new":
                # extra zero-sum digit (REPORT sec. 2)
                if C == 0:
                    if p == 3 and vp(Dl, 3) < s + 1:
                        continue
                    if p == 2:
                        if vp(b, 2) != 1 or vp(Dl, 2) < s - 1:
                            continue
                        if exact and vp(Dl, 2) != s - 1:
                            continue
                # minimum of the three exact term valuations attained twice
                if exact:
                    vO, vV = (s - 1, 2 * s - 3) if p == 2 else (s, 2 * s + 1)
                    terms = [vp(C, p), vp(Dl, p) + vO, vp(um + up, p) + vV]
                    lo = min(terms)
                    n = terms.count(lo)
                    if (p == 2 and n != 2) or (p == 3 and n < 2):
                        continue
            return True
    return False


RIGID = (1, 3, 9, 27)


def rigid_ok(q, u, v):
    """Relative signs of coefficients of magnitude 1,3,9,27 agree at 2 and 3."""
    idx = [i for i in range(3) if q[i] in RIGID]
    return len({(u[i] > 0) == (v[i] > 0) for i in idx}) <= 1


# ---------------------------------------------------------------- odd primes

class Fp:
    def __init__(self, p):
        self.p = p
        self.sq = {(x * x) % p for x in range(p)}
        self.root = {}
        for x in range(p):
            self.root.setdefault(x * x % p, x)
        self.nonsq = next(a for a in range(1, p) if a not in self.sq)

    def add(self, P, Q, d2):
        p = self.p
        if P is None:
            return Q
        if Q is None:
            return P
        x1, y1 = P
        x2, y2 = Q
        if x1 == x2:
            if (y1 + y2) % p == 0:
                return None
            lam = (3 * x1 * x1 - d2) * pow(2 * y1, p - 2, p) % p
        else:
            lam = (y2 - y1) * pow(x2 - x1, p - 2, p) % p
        x3 = (lam * lam - x1 - x2) % p
        return (x3, (lam * (x1 - x3) - y1) % p)

    def neg(self, P):
        return None if P is None else (P[0], (-P[1]) % self.p)

    def order(self, P, d2):
        n, Q = 1, P
        while Q is not None:
            Q = self.add(Q, P, d2)
            n += 1
        return n

    def points(self, d2):
        p = self.p
        pts = [None]
        for x in range(p):
            r = (x * x * x - d2 * x) % p
            if r in self.sq:
                y = self.root[r]
                pts.append((x, y))
                if y:
                    pts.append((x, p - y))
        return pts

    def coords(self, d2, _cache={}):
        """An isomorphism E(F_p) -> Z^2/L, L = <(o1,0),(-t,j)>, for y^2 = x^3 - d2 x.
        Built from generators found by walking: g1 of maximal order (a cyclic
        subgroup of maximal order is a direct summand), g2 generating the quotient.
        Every point is listed with its coordinates; the map is checked to be onto."""
        key = (self.p, d2)
        if key in _cache:
            return _cache[key]
        pts = self.points(d2)
        n = len(pts)
        rng = random.Random(self.p * 1000003 + d2)
        cand = rng.sample(pts[1:], min(len(pts) - 1, 12))
        def walk(g):
            table, Q, k = {}, None, 0
            while True:
                table[Q] = k
                Q = self.add(Q, g, d2)
                k += 1
                if Q is None:
                    return table, k
        tried = sorted(((walk(g), g) for g in cand), key=lambda tg: -tg[0][1])
        for (H, o1), g1 in tried:
            if o1 == n:
                coords = {P: (k, 0) for P, k in H.items()}
                result = (coords, o1, 1, 0)
                break
            found = None
            for g2 in pts[1:]:
                if g2 in H:
                    continue
                R, j = g2, 1
                while R not in H:
                    R = self.add(R, g2, d2)
                    j += 1
                if o1 * j == n:
                    found = (g2, j, H[R])
                    break
            if found:
                g2, j, t = found
                coords = {}
                base = None
                for l in range(j):
                    Q = base
                    for k in range(o1):
                        coords[Q] = (k, l)
                        Q = self.add(Q, g1, d2)
                    base = self.add(base, g2, d2)
                result = (coords, o1, j, t)
                break
        else:
            raise AssertionError("no generators found")
        assert len(result[0]) == n, "coordinate map not onto"
        _cache[key] = result
        return result

    def doubled_subgroup_size(self, d2):
        """|2E(F_p)| for y^2 = x^3 - d2 x, by doubling every point."""
        p = self.p
        pts = [None]
        for x in range(p):
            r = (x * x * x - d2 * x) % p
            if r in self.sq:
                y = self.root[r]
                pts.append((x, y))
                if y:
                    pts.append((x, p - y))
        return len({self.add(P, P, d2) for P in pts})


def charts_odd(F):
    p = F.p
    out = []

    def all_sq(m, d, s):
        return all((m + i * s + j * d) % p in F.sq for i in OFF for j in OFF)

    for d in range(p):
        for s in range(p):
            if all_sq(1, d, s):
                out.append((1, d, s))
    if (p - 1) in F.sq:                      # -1 a square: centre zero possible
        for s in range(p):
            if all_sq(0, 1, s):
                out.append((0, 1, s))
        if all_sq(0, 0, 1):
            out.append((0, 0, 1))
    return out


def cone_meets(p, q, _cache={}):
    """Does the line a v_- + b v_0 + c v_+ = 0 meet v_-^2 - 2 v_0^2 + v_+^2 = 0
    in P^2(F_p)? Brute force over the p+1 points of the line (not the
    discriminant formula of the report)."""
    key = (p, q[0] % p, q[1] % p, q[2] % p)
    if key in _cache:
        return _cache[key]
    a, b, c = key[1:]
    # a basis of the solution plane of a u + b v + c w = 0
    piv = next(i for i, x in enumerate((a, b, c)) if x)
    coef = (a, b, c)
    others = [i for i in range(3) if i != piv]
    basis = []
    for o in others:
        vec = [0, 0, 0]
        vec[o] = 1
        vec[piv] = (-coef[o] * pow(coef[piv], p - 2, p)) % p
        basis.append(vec)
    e1, e2 = basis
    pts = [[(e1[i] + lam * e2[i]) % p for i in range(3)] for lam in range(p)] + [e2]
    ok = any((u * u - 2 * v * v + w * w) % p == 0 for (u, v, w) in pts)
    _cache[key] = ok
    return ok


class OddChart:
    """One residue chart (m,d,s) at an odd prime p>=5 and its acceptance test."""

    def __init__(self, F, m, d, s, mode, N):
        self.F, self.p, self.mode = F, F.p, mode
        p = self.p
        self.m, self.d, self.s = m, d, s
        self.d2 = d * d % p
        self.xs = [(m + i * s) % p for i in OFF]
        self.kind = None
        if d % p:
            if s % p:
                self.kind = "general"
                self.pts = []
                for x in self.xs:
                    r = (x * x * x - self.d2 * x) % p
                    assert r in F.sq
                    self.pts.append((x, F.root[r]))
                self.mult = [[None] for _ in range(3)]
            else:
                x = m % p
                r = (x * x * x - self.d2 * x) % p
                if r:
                    self.kind = "unit"
                    self.P = (x, F.root[r])
                    self.critical = (3 * x * x - self.d2) % p == 0
                else:
                    self.kind = "torsion"
        else:
            if 0 in self.xs:
                self.kind = "content"
                self.idx = self.xs.index(0)
                self.sizes = [F.doubled_subgroup_size(1), F.doubled_subgroup_size(F.nonsq * F.nonsq % p)]
            elif s % p:
                self.kind = "additive"
                # smooth cusp y^2=x^3: parameter t=x/y with t^2 = 1/x
                self.ts = [F.root[pow(x, p - 2, p)] for x in self.xs]
            else:
                self.kind = "shared"

    def multiple(self, i, k):
        tab = self.mult[i]
        while len(tab) <= k:
            tab.append(self.F.add(tab[-1], self.pts[i], self.d2))
        return tab[k]

    def accepts(self, q):
        p, F = self.p, self.F
        kind = self.kind
        if kind == "general":
            if SLOW:
                for u in words(q):
                    S = None
                    for i in range(3):
                        Pi = self.multiple(i, abs(u[i]))
                        S = F.add(S, Pi if u[i] >= 0 else F.neg(Pi), self.d2)
                    if S is None:
                        return True
                return False
            if not hasattr(self, "vec"):
                coords, self.o1, self.j, self.t = F.coords(self.d2)
                self.vec = [coords[P] for P in self.pts]
            (k1, l1), (k2, l2), (k3, l3) = self.vec
            o1, j, t = self.o1, self.j, self.t
            for (u1, u2, u3) in words(q):
                L = u1 * l1 + u2 * l2 + u3 * l3
                if L % j:
                    continue
                if (u1 * k1 + u2 * k2 + u3 * k3 + (L // j) * t) % o1 == 0:
                    return True
            return False
        if kind == "unit":
            if not hasattr(self, "ordP"):
                self.ordP = F.order(self.P, self.d2)
            for u in words(q):
                C, Dl = sum(u), u[2] - u[0]
                if C:
                    if C % self.ordP == 0:
                        return True
                else:
                    need = p * p if (self.mode == "new" and self.critical) else p
                    if Dl % need == 0:
                        return True
            return False
        if kind == "torsion":
            if self.mode == "new":
                return cone_meets(p, q)
            # old: plain group equation on three copies of one 2-torsion point
            return any(sum(abs(x) for x in u) % 2 == 0 for u in words(q))
        if kind == "content":
            c = q[self.idx]
            return c % p == 0 or any(gcd(c, n) > 1 for n in self.sizes)
        if kind == "additive":
            return any(sum(ui * ti for ui, ti in zip(u, self.ts)) % p == 0 for u in words(q))
        if kind == "shared":
            for u in words(q):
                C, Dl = sum(u), u[2] - u[0]
                if C % p == 0 and (C != 0 or Dl % p == 0):
                    return True
            return False
        raise AssertionError(kind)


# ---------------------------------------------------------------- driver

def old_preliminary(q):
    ws = words(q)
    if not any(sum(u) % 4 == 0 for u in ws):
        return False
    if not any(sum(u) % 3 == 0 for u in ws):
        return False
    if sorted(q) in ([0, 1, 1], [1, 1, 2]):
        return False
    return True


def cached_patterns(p, R, K, cache):
    """The chart patterns are expensive at 3 ([9]P over Q); optionally cache them."""
    if cache:
        import os
        path = os.path.join(cache, f"patterns-{p}-{R}-{K}.json")
        if os.path.exists(path):
            with open(path) as fh:
                data = json.load(fh)
            return {tuple(k): tuple(v) for k, v in data["pats"]}, data["nchart"]
    pats, nchart = cusp_patterns(p, R, K)
    if cache:
        with open(path, "w") as fh:
            json.dump({"pats": [[list(k), list(v)] for k, v in pats.items()], "nchart": nchart}, fh)
    return pats, nchart


def run(N, mode, K2, K3, pmax, log, cache=None):
    t0 = time.time()
    if mode == "new":
        R2, R3 = 2 ** (K2 + 1), 3 ** K3
        live = profiles(5, N)                        # norm floor (refereed lemma)
        if SHARD:
            live = live[SHARD[0]::SHARD[1]]
    else:
        R2, R3 = 2 ** (K2 + 1), 3 ** K3              # old tables: K2=6 (charts mod 2^7), K3=2
        live = [q for q in profiles(1, N) if old_preliminary(q)]
    removed = {}
    pass_words = {}
    for p, K, R in ((2, K2, R2), (3, K3, R3)):
        pats, nchart = cached_patterns(p, R, K, cache)
        log(f"p={p}: {nchart} charts, {len(pats)} patterns ({time.time()-t0:.1f}s)")
        ok = cusp_pass(p, K, pats, mode)
        for q in live:
            pass_words.setdefault(q, {})[p] = [u for u in words(q) if ok(u)]
    keep = []
    for q in live:
        w2, w3 = pass_words[q][2], pass_words[q][3]
        if mode == "new":
            alive = any(rigid_ok(q, u, v) for u in w2 for v in w3)
        else:
            alive = bool(w2) and bool(w3)
        if alive:
            keep.append(q)
        else:
            removed[q] = "2/3"
    live = keep
    log(f"after 2/3: {len(live)} ({time.time()-t0:.1f}s)")
    for p in range(5, pmax + 1):
        if not is_prime(p):
            continue
        F = Fp(p)
        charts = [OddChart(F, m, d, s, mode, N) for (m, d, s) in charts_odd(F)]
        # Order only affects speed: cheap collapsed charts first.
        rank = {"torsion": 0, "unit": 1, "shared": 2, "content": 3, "additive": 4, "general": 5}
        charts.sort(key=lambda ch: (rank[ch.kind], getattr(ch, "ordP", 0)))
        keep = []
        for q in live:
            if any(ch.accepts(q) for ch in charts):
                keep.append(q)
            else:
                removed[q] = str(p)
        if len(keep) < len(live) or p > 900:
            log(f"p={p}: removed {len(live)-len(keep)}, surviving {len(keep)} ({time.time()-t0:.1f}s)")
        live = keep
    return live, removed, pass_words


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bound", type=int, default=20)
    ap.add_argument("--mode", choices=("old", "new"), default="new")
    ap.add_argument("--k2", type=int, default=None, help="log precision exponent at 2")
    ap.add_argument("--k3", type=int, default=None, help="log precision exponent at 3")
    ap.add_argument("--pmax", type=int, default=947)
    ap.add_argument("--repo", default=".", help="repository root (for comparison files)")
    ap.add_argument("--out", default=None, help="write survivors as JSON")
    ap.add_argument("--cache", default=None, help="directory for cached cusp patterns")
    ap.add_argument("--slow", action="store_true", help="explicit point additions instead of group coordinates")
    ap.add_argument("--shard", default=None, help="i/n: only profiles with index = i mod n (no comparison)")
    args = ap.parse_args()
    global SLOW, SHARD
    SLOW = args.slow
    if args.shard:
        SHARD = tuple(map(int, args.shard.split("/")))
    K2 = args.k2 if args.k2 is not None else (9 if args.mode == "new" else 6)
    K3 = args.k3 if args.k3 is not None else (5 if args.mode == "new" else 2)

    def log(msg):
        print(msg, flush=True)

    log(f"mode={args.mode} bound={args.bound} K2={K2} K3={K3} pmax={args.pmax}")
    live, removed, _ = run(args.bound, args.mode, K2, K3, args.pmax, log, args.cache)
    mine = set(live)
    log(f"survivors: {len(mine)}")
    if args.out or SHARD:
        with open(args.out, "w") as fh:
            json.dump({"survivors": sorted(mine), "removed": {",".join(map(str, q)): r for q, r in removed.items()}}, fh)
    if SHARD:
        return
    # comparison with the author's / the refereed tables
    if args.mode == "old":
        path = f"{args.repo}/squares/effective/single-axis-74.csv.gz"
        with gzip.open(path, "rt") as fh:
            ref = {(int(r["left"]), int(r["middle"]), int(r["right"])) for r in csv.DictReader(fh)
                   if not r["first_prime"] and max(int(r["left"]), int(r["middle"]), int(r["right"])) <= args.bound}
    else:
        path = f"{args.repo}/squares/profiles/residual-74.csv.gz"
        with gzip.open(path, "rt") as fh:
            ref = {(int(r["left"]), int(r["middle"]), int(r["right"])) for r in csv.DictReader(fh)
                   if max(int(r["left"]), int(r["middle"]), int(r["right"])) <= args.bound}
    if args.pmax < 947 or (args.mode == "new" and (K2, K3) != (9, 5)) or (args.mode == "old" and (K2, K3) != (6, 2)):
        log(f"(parameters differ from the reference run; reference has {len(ref)} survivors)")
        log(f"in reference but not here: {len(ref - mine)}; here but not in reference: {len(mine - ref)}")
        log(f"first few removed here but kept there: {sorted(ref - mine, key=lambda q: (max(q), q))[:20]}")
        log(f"with reasons: {[(q, removed.get(q)) for q in sorted(ref - mine, key=lambda q: (max(q), q))[:20]]}")
        return
    log(f"reference survivors with norm <= {args.bound}: {len(ref)}")
    log(f"EXACT AGREEMENT: {mine == ref}")
    if mine != ref:
        log(f"only here: {sorted(mine - ref)[:50]}")
        log(f"only reference: {sorted(ref - mine)[:50]}")
        log(f"reasons: {[(q, removed.get(q)) for q in sorted(ref - mine)[:50]]}")


if __name__ == "__main__":
    main()
