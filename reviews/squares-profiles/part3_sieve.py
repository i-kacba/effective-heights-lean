#!/usr/bin/env python3
"""Referee: the first descent on all placed coprime odd pairs (PART3 §2), own implementation.

Placements (the report's notation): adjacent (a,b) is the profile (0,b,a) (a outside, b centre);
endpoints (a,b), a < b, is the profile (a,0,b). Tested at 2 (dyadic unit) and at every prime
3 <= p <= P. Two evaluators of the saturated column values:

* "poly": the referee's polynomial method of part2_descent.py (division polynomials of E_d at
  x = 1, A_{n,j} as the normalised power-series square root; no translation formula);
* "point": pointwise homogeneous division polynomials Psi_n(X,Z) of y^2 = x^3 - x by a
  memoised recurrence, with A_{n,j} from the translation formula of PART2 §3 (verified
  symbolically in part2_identities.gp and here against "poly" on every index <= 61).

Modes:
  --sample N    all placed pairs of norm <= N through 307 with "poly", compared with the
                author's per-pair first failures (their residue_sieve, imported read-only)
  --eight       the eight 'neither' survivors (and their reversals) through 5000 with "point"
  --validate    "point" against "poly" for all odd indices <= 61 at several primes
"""

import argparse
import csv
import sys
import time
from functools import lru_cache
from math import gcd, isqrt

from part2_descent import Indices, dvalues, pevals, dyadic_unit, primes

# ------------------------------------------------------------------ placements

def placed_pairs(N):
    for b in range(3, N + 1, 2):
        for a in range(1, b, 2):
            if gcd(a, b) == 1:
                yield ("adjacent", a, b)
                yield ("adjacent", b, a)
                yield ("endpoints", a, b)


def kind_indices(pl, a, b):
    """-> (kind, idx1, idx2, A0, B0) in the convention of part2_descent:
    adjacent: central index a (outside coefficient), outer index b; A = A_{b,j} B_a, B = A_{a,j} B_b.
    endpoints: n1 = b, n2 = a;  A = A_{b,j} B_a, B = A_{a,j} B_b."""
    if pl == "adjacent":
        return "adjacent", a, b, a, b
    return "endpoint", b, a, a, b


# ------------------------------------------------------------------ pointwise evaluator

class Pointwise:
    """Homogeneous division polynomial values Psi_n(X, Z) on y^2 = x^3 - x over F_p (odd n)."""

    def __init__(self, p):
        self.p = p

    def f_at(self, x0):
        p = self.p
        Y2x16 = 16 * pow((x0 ** 3 - x0) % p, 2, p) % p
        base = {0: 0, 1: 1, 2: 1, 3: (3 * x0 ** 4 - 6 * x0 ** 2 - 1) % p,
                4: 2 * (x0 ** 6 - 5 * x0 ** 4 - 5 * x0 ** 2 + 1) % p}
        memo = dict(base)

        def f(k):
            if k in memo:
                return memo[k]
            m = k // 2
            if k % 2:
                t1 = f(m + 2) * pow(f(m), 3, p)
                t2 = f(m - 1) * pow(f(m + 1), 3, p)
                if m % 2 == 0:
                    t1 *= Y2x16
                else:
                    t2 *= Y2x16
                v = (t1 - t2) % p
            else:
                v = f(m) * (f(m + 2) * f(m - 1) ** 2 - f(m - 2) * f(m + 1) ** 2) % p
            memo[k] = v
            return v
        return f

    def Psi(self, n, X, Z):
        """Z^s psi_n(X/Z), s = (n^2-1)/2; at Z = 0 the leading term n X^s."""
        p = self.p
        s = (n * n - 1) // 2
        X, Z = X % p, Z % p
        if Z == 0:
            return n * pow(X, s, p) % p
        x0 = X * pow(Z, p - 2, p) % p
        return self.f_at(x0)(n) * pow(Z, s, p) % p

    def values(self, n, j, uv):
        """(A_{n,j}, B_n) homogenised at (u : v)."""
        p = self.p
        u, v = uv
        e = -j
        B = self.Psi(n, v, u)
        num = self.Psi(n, e * v + (2 * e * e - 1) * u, v - e * u)
        den = self.Psi(n, e, 1)                       # psi_n(e_j)
        return num * pow(den, p - 2, p) % p, B


def column_AB_point(PW, kind, i1, i2, j, uv):
    p = PW.p
    if kind == "adjacent":                         # central i1 = c, outer i2 = o
        Ao, Bo = PW.values(i2, j, uv)
        Ac, Bc = PW.values(i1, j, uv)
        return Ao * Bc % p, Ac * Bo % p
    A1, B1 = PW.values(i1, j, uv)                  # endpoints: A = A_{n1} B_{n2}, B = A_{n2} B_{n1}
    A2, B2 = PW.values(i2, j, uv)
    return A1 * B2 % p, A2 * B1 % p


def passes_point(PW, kind, i1, i2, unit, dset):
    p = PW.p
    sq0 = {x * x % p for x in range(p)}
    roots = [r for r in range(p) if (r * r - (2 if kind == "adjacent" else -1)) % p == 0]
    for dbar in dset:
        uv = (1, 0) if dbar == "inf" else (dbar, 1)
        good = True
        for j in (-1, 0, 1):
            A, B = column_AB_point(PW, kind, i1, i2, j, uv)
            if kind == "adjacent":
                if (2 * B * B - A * A) % p not in sq0:
                    good = False
                    break
                for r in roots:
                    if (A + r * B) * pow(unit * (1 + r) % p, p - 2, p) % p not in sq0:
                        good = False
                        break
            else:
                if (A * A + B * B) * pow(2, p - 2, p) % p not in sq0:
                    good = False
                    break
                for r in roots:
                    if (A + r * B) * pow((1 + r) * pow(r, unit, p) % p, p - 2, p) % p not in sq0:
                        good = False
                        break
            if not good:
                break
        if good:
            return True
    return False


# ------------------------------------------------------------------ polynomial evaluator (from part2)

def passes_poly(IX, ev, kind, i1, i2, unit, dset):
    p = IX.p
    sq0 = {x * x % p for x in range(p)}
    roots = [r for r in range(p) if (r * r - (2 if kind == "adjacent" else -1)) % p == 0]

    def val(poly, key, dbar, s):
        if dbar == "inf":
            return poly[s] if s < len(poly) else 0
        return ev[key][dbar]
    for dbar in dset:
        good = True
        for j in (-1, 0, 1):
            if kind == "adjacent":
                c, o = i1, i2
                A = val(IX.A[o, j], ("A", o, j), dbar, IX.s[o]) * val(IX.B[c], ("B", c), dbar, IX.s[c]) % p
                B = val(IX.A[c, j], ("A", c, j), dbar, IX.s[c]) * val(IX.B[o], ("B", o), dbar, IX.s[o]) % p
                if (2 * B * B - A * A) % p not in sq0:
                    good = False
                    break
                for r in roots:
                    if (A + r * B) * pow(unit * (1 + r) % p, p - 2, p) % p not in sq0:
                        good = False
                        break
            else:
                A = val(IX.A[i1, j], ("A", i1, j), dbar, IX.s[i1]) * val(IX.B[i2], ("B", i2), dbar, IX.s[i2]) % p
                B = val(IX.A[i2, j], ("A", i2, j), dbar, IX.s[i2]) * val(IX.B[i1], ("B", i1), dbar, IX.s[i1]) % p
                if (A * A + B * B) * pow(2, p - 2, p) % p not in sq0:
                    good = False
                    break
                for r in roots:
                    if (A + r * B) * pow((1 + r) * pow(r, unit, p) % p, p - 2, p) % p not in sq0:
                        good = False
                        break
            if not good:
                break
        if good:
            return True
    return False


def dvalues_any(p):
    """Image of t -> d(t) in P^1(F_p) (also for p = 3)."""
    out = set()
    for t in range(p):
        num = 4 * t * (1 - t * t) % p
        den = (1 + t * t) ** 2 % p
        out.add("inf" if den == 0 else num * pow(den, p - 2, p) % p)
    out.add(0)
    return out


def first_failures_poly(pairs, plist):
    first = {}
    live = []
    units = {}
    for q in pairs:
        kind, i1, i2, A0, B0 = kind_indices(*q)
        u = dyadic_unit(kind, A0, B0)
        if u is None:
            first[q] = 2
        else:
            units[q] = u
            live.append(q)
    indices = sorted({x for q in pairs for x in q[1:]})
    for p in plist:
        IX = Indices(p, indices)
        dset = dvalues_any(p)
        finite = sorted(x for x in dset if x != "inf")
        ev = {}
        for n in indices:
            ev[("B", n)] = pevals(IX.B[n], finite, p)
            for j in (-1, 0, 1):
                ev[("A", n, j)] = pevals(IX.A[n, j], finite, p)
        keep = []
        for q in live:
            kind, i1, i2, _, _ = kind_indices(*q)
            if passes_poly(IX, ev, kind, i1, i2, units[q], dset):
                keep.append(q)
            else:
                first[q] = p
        live = keep
    for q in live:
        first[q] = 0
    return first, units


def validate(nmax=61, plist=(5, 7, 13, 17, 41, 73, 97, 101, 307)):
    idx = [n for n in range(1, nmax + 1, 2)]
    bad = total = 0
    for p in plist:
        IX = Indices(p, idx)
        PW = Pointwise(p)
        for n in idx:
            for dbar in list(range(p)) + ["inf"]:
                uv = (1, 0) if dbar == "inf" else (dbar, 1)
                for j in (-1, 0, 1):
                    A, B = PW.values(n, j, uv)
                    if dbar == "inf":
                        Ap = IX.A[n, j][IX.s[n]] if IX.s[n] < len(IX.A[n, j]) else 0
                        Bp = IX.B[n][IX.s[n]] if IX.s[n] < len(IX.B[n]) else 0
                    else:
                        Ap = pevals(IX.A[n, j], [dbar], p)[dbar]
                        Bp = pevals(IX.B[n], [dbar], p)[dbar]
                    total += 1
                    bad += (A, B) != (Ap, Bp)
    return total, bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample", type=int, default=0)
    ap.add_argument("--eight", action="store_true")
    ap.add_argument("--validate", action="store_true")
    ap.add_argument("--repo", default="../..")
    ap.add_argument("--full", type=int, default=0, help="all placed pairs of norm <= N, pointwise, through 307")
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    t0 = time.time()
    if args.full:
        import json
        i, k = map(int, args.shard.split("/"))
        pairs = list(placed_pairs(args.full))[i::k]
        PW = {p: Pointwise(p) for p in primes(3, 5000)}
        DS = {p: dvalues_any(p) for p in PW}
        res = {}
        for q in pairs:
            kind, i1, i2, A0, B0 = kind_indices(*q)
            unit = dyadic_unit(kind, A0, B0)
            if unit is None:
                res[q] = [2, None]
                continue
            fail = 0
            for p in primes(3, 307):
                if not passes_point(PW[p], kind, i1, i2, unit, DS[p]):
                    fail = p
                    break
            ext = None
            pl, a, b = q
            D0 = 2 * b * b - a * a if pl == "adjacent" else (a * a + b * b) // 2
            direct = D0 >= 0 and isqrt(D0) ** 2 == D0
            if fail == 0 and not direct:          # extension through 5000 for survivors without a direct square
                ext = 0
                for p in primes(311, 5000):
                    if not passes_point(PW[p], kind, i1, i2, unit, DS[p]):
                        ext = p
                        break
            res[q] = [fail, ext]
        with open(args.out, "w") as fh:
            json.dump([[list(q), v] for q, v in res.items()], fh)
        print(f"shard {args.shard}: {len(pairs)} pairs in {time.time()-t0:.0f}s")
        return
    t0 = time.time()
    if args.validate:
        total, bad = validate()
        print(f"pointwise (translation formula) vs polynomial (square root) values: {total} compared, {bad} differ ({time.time()-t0:.0f}s)")
    if args.sample:
        pairs = list(placed_pairs(args.sample))
        first, units = first_failures_poly(pairs, primes(3, 307))
        surv = sorted(q for q in pairs if first[q] == 0)
        print(f"norm <= {args.sample}: {len(pairs)} placed pairs, {len(surv)} pass through 307 ({time.time()-t0:.0f}s)")
        # the author's survivors from the CSV
        with open(f"{args.repo}/squares/profiles/two-support-500.csv") as fh:
            rows = [r for r in csv.DictReader(fh)]
        theirs = sorted((r["placement"], int(r["a"]), int(r["b"])) for r in rows if int(r["norm"]) <= args.sample)
        print("survivor set equal to two-support-500.csv restricted:", surv == theirs)
        if surv != theirs:
            print("  only referee:", sorted(set(surv) - set(theirs)), " only author:", sorted(set(theirs) - set(surv)))
        # the author's per-pair first failures (their residue_sieve, read-only import)
        sys.path.insert(0, f"{args.repo}/squares/profiles")
        sys.path.insert(0, f"{args.repo}/squares/sector23")
        import boundary_sieve as bs
        res = bs.residue_sieve(pairs, 307)
        theirs_first = {}
        for k, v in (res.items() if isinstance(res, dict) else res):
            theirs_first[tuple(k)] = int(v or 0)
        theirs_first = {q: theirs_first.get(q, 0) for q in pairs}
        diff = [(q, first[q], theirs_first.get(q)) for q in pairs if first[q] != theirs_first.get(q)]
        print(f"per-pair first failure (2, 3, ..., 307 or 0) compared with the author's residue_sieve: {len(diff)} differences")
        for d in diff[:20]:
            print("   ", d)
        from collections import Counter
        print("referee first-failure histogram:", sorted(Counter(first.values()).items()))
    if args.eight:
        eight = [(49, 241), (289, 319), (271, 359), (361, 241), (361, 311), (359, 439), (359, 449), (31, 479)]
        extra = [(1, 79), (79, 1)]                   # the smallest non-conic witnesses (first failures 449, 1303)
        plist = primes(3, 5000)
        for (a, b) in eight + extra:
            for pl in ("adjacent",):
                for (x, y) in ((a, b), (b, a)):
                    kind, i1, i2, A0, B0 = kind_indices(pl, x, y)
                    unit = dyadic_unit(kind, A0, B0)
                    t1 = time.time()
                    if unit is None:
                        print(f"{pl} ({x},{y}): fails at 2", flush=True)
                        continue
                    fail = 0
                    for p in plist:
                        if not passes_point(Pointwise(p), kind, i1, i2, unit, dvalues_any(p)):
                            fail = p
                            break
                    print(f"{pl} ({x},{y}): first failure {fail if fail else 'none through 5000'} "
                          f"D0={2*y*y-x*x} D1={2*x*x-y*y} ({time.time()-t1:.0f}s)", flush=True)
    print(f"total {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
