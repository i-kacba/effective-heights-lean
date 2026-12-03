#!/usr/bin/env python3
"""Referee: recompute the stated numbers of squares/profiles/REPORT.md §§1, 3, 4.

1. §1 structural counts on the original table (20,349) and on the residual list.
2. §3: the zero-sum digit at 3 alone (on the original mod-9 cusp table with the
   refereed depth tests) removes 177 of the 20,349, including (1,4,5); the
   analogous digit at 2 on the original dyadic table removes none.
3. §4: for every residual profile recompute A (the least admissible value of
   max((b0+1)^2+b0^2, (2^d2 3^d3)^2) over the rigid-compatible chart pairs at 2
   and 3, with the referee's own charts and parities), the exponent R, and, on
   a sample, the least e >= 65 with (2e^2)^2000 > A^R; compare with the CSV.
"""

import argparse
import csv
import gzip
import random
from math import isqrt

from direct_sieve import cusp_log, cusp_test, rigid_ok, words, vp


def load(repo):
    with gzip.open(f"{repo}/squares/effective/single-axis-74.csv.gz", "rt") as fh:
        base = [(int(r["left"]), int(r["middle"]), int(r["right"])) for r in csv.DictReader(fh)
                if not r["first_prime"]]
    with gzip.open(f"{repo}/squares/profiles/residual-74.csv.gz", "rt") as fh:
        res = {(int(r["left"]), int(r["middle"]), int(r["right"])): r for r in csv.DictReader(fh)}
    return base, res


def section1(base, res):
    def stats(qs):
        zero_sum = sum(any(sum(u) == 0 for u in words(q)) for q in qs)
        zero_coef = sum(0 in q for q in qs)
        eq_end = sum(q[0] == q[2] for q in qs)
        def is_sq(n):
            return n >= 0 and isqrt(n) ** 2 == n
        sq_disc = sum(is_sq(2 * (q[0] ** 2 + q[2] ** 2) - q[1] ** 2) for q in qs)
        sq_disc_pos = sum(is_sq(2 * (q[0] ** 2 + q[2] ** 2) - q[1] ** 2) and 2 * (q[0] ** 2 + q[2] ** 2) != q[1] ** 2 for q in qs)
        return zero_sum, zero_coef, eq_end, sq_disc, sq_disc_pos
    for q in base:
        assert sum(x % 2 for x in q) == 2, q
        assert sum(sum(u) % 4 == 0 for u in words(q)) == 2, q
        nz3 = sum(x % 3 != 0 for x in q)
        z3 = sum(sum(u) % 3 == 0 for u in words(q))
        assert (nz3, z3) in ((2, 2), (3, 1)), q
    print("§1: every original survivor has two odd coefficients, two signed sums = 0 mod 4,"
          " and (nonzero mod 3, sums = 0 mod 3) in {(2,2),(3,1)}: verified on", len(base))
    print("§1 counts (zero signed sum, zero coefficient, equal endpoints, square 2(a^2+c^2)-b^2 incl. 0, excl. 0):")
    print("   original", stats(base), " residual", stats(list(res)))


def charts(p, R, K):
    """pattern -> {parity of v(D): least v(D)} over all charts m=1, d,s in step*Z/R."""
    step = 8 if p == 2 else 3
    M = p ** K
    vR = vp(R, p)
    out = {}
    for d in range(0, R, step):
        vd = vp(d, p, cap=vR)
        parities = (0, 1) if vd >= vR else (vd % 2,)
        for s in range(0, R, step):
            L = [cusp_log(1 + i * s, d, p, K) for i in (-1, 0, 1)]
            inv = pow(L[1], -1, M)
            vs = vp(s, p, cap=vR)
            key = (L[0] * inv % M, L[2] * inv % M, min(vs, vR), vs < vR)
            slot = out.setdefault(key, {})
            for par in parities:
                slot[par] = min(slot.get(par, 99), vd)
    return out


def section3(base):
    # original cusp tables: 2-adic logs mod 2^6 on charts mod 2^7, 3-adic mod 9 on charts mod 9
    old2, old3 = charts(2, 2 ** 7, 6), charts(3, 9, 2)
    def passes(q, p, K, table, zero_digit):
        for u in words(q):
            for pat in table:
                if not cusp_test(p, K, pat, u, "old"):
                    continue
                C, Dl, s = sum(u), u[2] - u[0], pat[2]
                if zero_digit and C == 0:
                    if p == 3 and vp(Dl, 3) < s + 1:
                        continue
                    if p == 2 and (vp(u[1], 2) != 1 or vp(Dl, 2) < s - 1 or (pat[3] and vp(Dl, 2) != s - 1)):
                        continue
                return True
        return False
    for q in base:
        assert passes(q, 3, 2, old3, False) and passes(q, 2, 6, old2, False), q
    gone3 = [q for q in base if not passes(q, 3, 2, old3, True)]
    gone2 = [q for q in base if not passes(q, 2, 6, old2, True)]
    print(f"§3: zero-sum digit at 3 on the original mod-9 table removes {len(gone3)} of {len(base)};"
          f" (1,4,5) among them: {(1, 4, 5) in gone3}; lowest norms: {sorted(gone3, key=lambda q: (max(q), q))[:6]}")
    print(f"§3: zero-sum digit at 2 on the original dyadic table removes {len(gone2)}")


def section4(res, sample_size, seed):
    t2, t3 = charts(2, 2 ** 10, 9), charts(3, 3 ** 5, 5)
    def best(q):
        acc2 = {}
        acc3 = {}
        for u in words(q):
            for pat, slot in t2.items():
                if cusp_test(2, 9, pat, u, "new"):
                    for par, vd in slot.items():
                        acc2.setdefault(u, {})[par] = min(acc2.get(u, {}).get(par, 99), vd)
            for pat, slot in t3.items():
                if cusp_test(3, 5, pat, u, "new"):
                    for par, vd in slot.items():
                        acc3.setdefault(u, {})[par] = min(acc3.get(u, {}).get(par, 99), vd)
        A = None
        for u, s2 in acc2.items():
            for v, s3 in acc3.items():
                if not rigid_ok(q, u, v):
                    continue
                for p2, d2 in s2.items():
                    for p3, d3 in s3.items():
                        n0 = 2 ** p2 * 3 ** p3
                        b0 = 4 * n0 * (6 // n0) ** 2
                        a = max((b0 + 1) ** 2 + b0 * b0, (2 ** d2 * 3 ** d3) ** 2)
                        A = a if A is None else min(A, a)
        return A
    mism = 0
    for q, r in res.items():
        A = best(q)
        if A != int(r["height_A"]):
            mism += 1
            if mism <= 10:
                print("   A mismatch", q, A, r["height_A"])
        N = max(q)
        W = sum(x * x for x in q)
        Rexp = max(isqrt(3 * (1000 * N) ** 2) // 2, isqrt(1000 ** 2 * W // 3))
        assert Rexp == int(r["height_exponent"]), q
    print(f"§4: A recomputed for all {len(res)} residual profiles; mismatches: {mism}; R exponents agree")
    rng = random.Random(seed)
    keys = list(res)
    n74 = [q for q in keys if max(q) == 74]
    sample = [q for q in keys if max(q) == 5] + rng.sample(keys, sample_size)
    lo74 = min(n74, key=lambda q: int(res[q]["centre_floor"]))
    hi74 = max(n74, key=lambda q: int(res[q]["centre_floor"]))
    sample += [lo74, hi74]

    def floor_e(A, Rexp):
        target = A ** Rexp
        lo, hi = 65, 66
        while (2 * hi * hi) ** 2000 <= target:
            hi *= 2
        if (2 * 65 * 65) ** 2000 > target:
            return 65
        while lo + 1 < hi:                       # invariant: (2lo^2)^2000 <= target < (2hi^2)^2000
            mid = (lo + hi) // 2
            if (2 * mid * mid) ** 2000 > target:
                hi = mid
            else:
                lo = mid
        return hi
    for q in sample:
        r = res[q]
        e = floor_e(int(r["height_A"]), int(r["height_exponent"]))
        assert e == int(r["centre_floor"]), (q, e, r["centre_floor"])
    print(f"§4: centre floors recomputed by integer bisection on {len(sample)} rows (all norm-5, the extreme norm-74 rows): agree")
    print(f"    norm 5 floors: {[res[q]['centre_floor'] for q in keys if max(q) == 5]};"
          f" norm 74 range: {len(res[lo74]['centre_floor'])}-digit {res[lo74]['centre_floor'][:4]}..."
          f" to {len(res[hi74]['centre_floor'])}-digit {res[hi74]['centre_floor'][:4]}...")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="../..")
    ap.add_argument("--sample", type=int, default=200)
    ap.add_argument("--seed", type=int, default=1203)
    args = ap.parse_args()
    base, res = load(args.repo)
    section1(base, res)
    section3(base)
    section4(res, args.sample, args.seed)


if __name__ == "__main__":
    main()
