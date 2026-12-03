#!/usr/bin/env python3
"""Referee's own implementation of the quadratic-unit descent of squares/profiles/PART2.md §3.

Standard library only; shares no code with squares/profiles/two_support*.py or with
squares/sector23/part3_discs.py. Derivation used here (from the definitions):

* E_d : y^2 = x^3 - d^2 x, R = (1, sqrt(1-d^2)). The division polynomials f_m(d) of E_d at
  x = 1 (psi_m for odd m, psi_m/(2y) for even m) come from the textbook recurrence,
  computed in F_p[d] with Kronecker-substitution multiplication.
* For odd n: B_n = f_n, F_n = f_n^2 - 4(1-d^2) f_(n-1) f_(n+1), so x([n]R) = F_n/B_n^2.
* A_{n,j} := the power-series square root, normalised by A(0) = 1, of
  (F_n + j d B_n^2)/(1 + j d); it is checked to be an exact polynomial square root of
  degree <= s = (n^2-1)/2. (The report's translation formula is NOT used.)
* Column j, adjacent placement (central index c, outer index o):
    A = A_{o,j} B_c, B = A_{c,j} B_o,   need 2B^2 - A^2 = C^2;
  endpoint placement (indices n1, n2): A = A_{n1,j} B_n2, B = A_{n2,j} B_n1, need A^2+B^2 = 2C^2.
* Dyadic place: the unit class is the one for which the element
  (A + sqrt2 B)/(delta (1+sqrt2))   resp.   (A + iB)/((1+i) i^eps)
  is a square modulo 8 in Z[sqrt2] resp. Z[i] (brute force over residues mod 8), with
  A = A(0), B = B(0) (d in 8 Z_2 and the homogeneous clearing factor is an odd 4th power).
* Odd p in 5..307: for every t in P^1(F_p), d = 4t(1-t^2)/(1+t^2)^2 in P^1(F_p); in every
  column the rational condition (2B^2 - A^2, resp. (A^2+B^2)/2, a square or 0); at split p
  for the selected columns, both embeddings of the unit quotient a square or 0.
"""

import argparse
import csv
import gzip
import sys
import time
from math import gcd, isqrt

# ------------------------------------------------------------------ F_p[d] arithmetic

def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def padd(a, b, p):
    n = max(len(a), len(b))
    return trim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)])


def psub(a, b, p):
    n = max(len(a), len(b))
    return trim([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p for i in range(n)])


def pscale(a, c, p):
    return trim([x * c % p for x in a])


def pmul(a, b, p, cut=None):
    """Product in F_p[d] by Kronecker substitution (optionally truncated below d^cut)."""
    if not a or not b:
        return []
    if cut is not None:
        a, b = a[:cut], b[:cut]
    n = min(len(a), len(b))
    bound = n * (p - 1) ** 2
    W = (bound.bit_length() + 8) // 8 + 1
    A = int.from_bytes(b"".join(x.to_bytes(W, "little") for x in a), "little")
    B = int.from_bytes(b"".join(x.to_bytes(W, "little") for x in b), "little")
    L = len(a) + len(b) - 1
    if cut is not None:
        L = min(L, cut)
    raw = (A * B).to_bytes(W * (len(a) + len(b)), "little")
    return trim([int.from_bytes(raw[i * W:(i + 1) * W], "little") % p for i in range(L)])


def psqrt1(q, s, p):
    """Power-series square root of q with constant term 1, to degree s (Newton on q^(-1/2))."""
    assert q and q[0] % p == 1
    inv2 = pow(2, p - 2, p)
    inv = [1]
    prec = 1
    while prec < s + 1:
        prec = min(2 * prec, s + 1)
        t = pmul(pmul(inv, inv, p, prec), q, p, prec)          # q inv^2
        t = psub([3], t, p)
        inv = pscale(pmul(inv, t, p, prec), inv2, p)
    return pmul(q, inv, p, s + 1)


def pdiv_linear(a, j, p):
    """Exact division of a(d) by 1 + j d (j = +-1)."""
    if j == 0:
        return a[:]
    # a = (1 + j d) q  =>  q_k = a_k - j q_(k-1)
    q = []
    prev = 0
    for k in range(len(a) - 1):
        qk = (a[k] - j * prev) % p
        q.append(qk)
        prev = qk
    assert (a[-1] - j * prev) % p == 0, "not divisible by 1 + j d"
    return trim(q)


def pevals(a, pts, p):
    """Values at the finite points of F_p (reduce modulo d^p - d first)."""
    work = a[:] + [0] * max(0, p - len(a))
    for k in range(len(work) - 1, p - 1, -1):          # d^k = d^(k-(p-1)) on F_p, folded downwards
        if work[k]:
            work[k - (p - 1)] = (work[k - (p - 1)] + work[k]) % p
    red = work[:p]
    out = {}
    for x in pts:
        v = 0
        for c in reversed(red):
            v = (v * x + c) % p
        out[x] = v
    return out


# ------------------------------------------------------------------ division polynomials of E_d at x = 1

def division_family(M, p):
    """f_m(d) in F_p[d], m = 0..M: psi_m (odd m) or psi_m/(2y) (even m) for y^2 = x^3 - d^2 x at x = 1."""
    Y2 = [1, 0, p - 1]                                  # 1 - d^2
    Y4x16 = pscale(pmul(Y2, Y2, p), 16, p)              # 16 (1 - d^2)^2
    f = [[] for _ in range(M + 1)]
    f[1] = [1]
    f[2] = [1]
    f[3] = trim([3 % p, 0, (-6) % p, 0, (-1) % p])        # 3 - 6 d^2 - d^4
    if M >= 4:
        f[4] = trim([2 % p, 0, (-10) % p, 0, (-10) % p, 0, 2 % p])   # 2 (1 - 5d^2 - 5d^4 + d^6)

    def cube(a):
        return pmul(pmul(a, a, p), a, p)
    for k in range(5, M + 1):
        m = k // 2
        if k % 2:                                        # k = 2m + 1, m >= 2
            t1 = pmul(f[m + 2], cube(f[m]), p)
            t2 = pmul(f[m - 1], cube(f[m + 1]), p)
            if m % 2 == 0:
                t1 = pmul(t1, Y4x16, p)
            else:
                t2 = pmul(t2, Y4x16, p)
            f[k] = psub(t1, t2, p)
        else:                                            # k = 2m, m >= 3
            t1 = pmul(f[m + 2], pmul(f[m - 1], f[m - 1], p), p)
            t2 = pmul(f[m - 2], pmul(f[m + 1], f[m + 1], p), p)
            f[k] = pmul(f[m], psub(t1, t2, p), p)
    return f


class Indices:
    """B_n and A_{n,j} in F_p[d] for the odd indices needed."""

    def __init__(self, p, indices):
        self.p = p
        M = max(indices) + 2
        f = division_family(M, p)
        self.B, self.A, self.s = {}, {}, {}
        for n in indices:
            s = (n * n - 1) // 2
            B = f[n]
            F = psub(pmul(B, B, p), pscale(pmul(pmul([1, 0, p - 1], f[n - 1], p), f[n + 1], p), 4, p), p)
            assert F and F[0] % p == 1 and B and B[0] % p == n % p
            self.B[n], self.s[n] = B, s
            for j in (-1, 0, 1):
                num = padd(F, pmul([0, j % p], pmul(B, B, p), p), p)
                Q = pdiv_linear(num, j, p)
                A = psqrt1(Q, s, p)
                assert pmul(A, A, p) == Q, ("not an exact square", n, j, p)
                assert len(A) <= s + 1
                self.A[n, j] = A

    def coef(self, poly, k):
        return poly[k] if k < len(poly) else 0


# ------------------------------------------------------------------ profiles and the tests

def placement(q):
    """Canonical two-support profile -> (kind, index_1, index_2).
    adjacent: (0,b,c): P_0 = [c]R, P_+ = [b]R  -> central index c, outer index b.
    endpoint: (a,0,c): P_- = [c]R, P_+ = [a]R."""
    a, b, c = q
    if a == 0:
        return "adjacent", c, b
    assert b == 0
    return "endpoint", c, a


def column_values(kind, n1, n2, IX, j, dbar, ev):
    """(A, B) in F_p at d = dbar ('inf' or residue); n1 = central (adjacent) or first index."""
    if kind == "adjacent":
        c, o = n1, n2
        if dbar == "inf":
            A = IX.coef(IX.A[o, j], IX.s[o]) * IX.coef(IX.B[c], IX.s[c])
            B = IX.coef(IX.A[c, j], IX.s[c]) * IX.coef(IX.B[o], IX.s[o])
        else:
            A = ev[("A", o, j)][dbar] * ev[("B", c)][dbar]
            B = ev[("A", c, j)][dbar] * ev[("B", o)][dbar]
    else:
        if dbar == "inf":
            A = IX.coef(IX.A[n1, j], IX.s[n1]) * IX.coef(IX.B[n2], IX.s[n2])
            B = IX.coef(IX.A[n2, j], IX.s[n2]) * IX.coef(IX.B[n1], IX.s[n1])
        else:
            A = ev[("A", n1, j)][dbar] * ev[("B", n2)][dbar]
            B = ev[("A", n2, j)][dbar] * ev[("B", n1)][dbar]
    return A % IX.p, B % IX.p


def square_mod8_sqrt2(U, V):
    return any((x * x + 2 * y * y - U) % 8 == 0 and (2 * x * y - V) % 8 == 0 for x in range(8) for y in range(8))


def square_mod8_gauss(U, V):
    return any((x * x - y * y - U) % 8 == 0 and (2 * x * y - V) % 8 == 0 for x in range(8) for y in range(8))


def dyadic_unit(kind, A0, B0):
    """The unit class forced at 2, or None. Asserts that at most one class passes."""
    if kind == "adjacent":
        ok = [dl for dl in (1, -1) if square_mod8_sqrt2(dl * (2 * B0 - A0), dl * (A0 - B0))]
    else:
        ok = []
        for eps in (0, 1):
            U, V = (A0 + B0) // 2, (B0 - A0) // 2       # (A + iB)/(1+i)
            if eps:
                U, V = V, -U                            # divide by i
            if square_mod8_gauss(U, V):
                ok.append(eps)
    assert len(ok) <= 1
    return ok[0] if ok else None


def primes(lo, hi):
    return [n for n in range(lo, hi + 1) if n >= 2 and all(n % k for k in range(2, isqrt(n) + 1))]


def dvalues(p):
    out = set()
    for t in range(p):
        num = 4 * t * (1 - t * t) % p
        den = (1 + t * t) ** 2 % p
        out.add("inf" if den == 0 else num * pow(den, p - 2, p) % p)
    out.add(0)                                           # t = infinity
    return out


def test_prime(q, unit, IX, ev, dset, sq0, roots, mode):
    kind, n1, n2 = placement(q)
    p = IX.p
    split = bool(roots)
    for dbar in dset:
        good = True
        for j in (-1, 0, 1):
            A, B = column_values(kind, n1, n2, IX, j, dbar, ev)
            if kind == "adjacent":
                if (2 * B * B - A * A) % p not in sq0:
                    good = False
                    break
                if split and (mode == "three" or j == 0):
                    for r in roots:
                        if (A + r * B) * pow(unit * (1 + r) % p, p - 2, p) % p not in sq0:
                            good = False
                            break
            else:
                if (A * A + B * B) * pow(2, p - 2, p) % p not in sq0:
                    good = False
                    break
                if split and (mode == "three" or j == 0):
                    for r in roots:
                        den = (1 + r) * pow(r, unit, p) % p
                        if (A + r * B) * pow(den, p - 2, p) % p not in sq0:
                            good = False
                            break
            if not good:
                break
        if good:
            return True
    return False


def validate_family(p=101, nmax=25):
    """x([n]R) from the polynomials against repeated chord-and-tangent addition over F_p."""
    from direct_sieve import Fp
    F = Fp(p)
    f = division_family(nmax + 2, p)
    checked = 0
    for d in range(2, p - 1):
        r = (1 - d * d) % p
        if r == 0 or r not in F.sq:
            continue
        R = (1, F.root[r])
        P = R
        for n in range(1, nmax + 1):
            if n > 1:
                P = F.add(P, R, d * d % p)
            if n % 2 == 0 or P is None:
                continue
            B = pevals(f[n], [d], p)[d]
            Fn = psub(pmul(f[n], f[n], p), pscale(pmul(pmul([1, 0, p - 1], f[n - 1], p), f[n + 1], p), 4, p), p)
            num = pevals(Fn, [d], p)[d]
            if B:
                assert num * pow(B * B, p - 2, p) % p == P[0], (p, d, n)
                checked += 1
    return checked


def load_profiles(repo):
    with gzip.open(f"{repo}/squares/profiles/residual-74.csv.gz", "rt") as fh:
        rows = [(int(r["left"]), int(r["middle"]), int(r["right"])) for r in csv.DictReader(fh)]
    return sorted((q for q in rows if q.count(0) == 1), key=lambda q: (max(q), q))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="../..")
    ap.add_argument("--pmax", type=int, default=307)
    ap.add_argument("--extra-q", action="store_true", help="also (0,q,1) for odd q <= 55 at p = 7")
    args = ap.parse_args()
    t0 = time.time()
    print(f"division polynomials validated against the group law at p = 101: {validate_family()} values")
    profs = load_profiles(args.repo)
    print(f"two-support profiles in residual-74: {len(profs)}")
    assert all(gcd(gcd(*q), max(q)) == 1 for q in profs)
    nz = [x for q in profs for x in q if x]
    print(f"nonzero coefficients odd: {all(x % 2 for x in nz)}; prime to 3: {all(x % 3 for x in nz)}")
    extra = [(0, q, 1) for q in range(1, 56, 2)] if args.extra_q else []
    allq = profs + [q for q in extra if q not in profs]
    indices = sorted({x for q in allq for x in q if x})
    # dyadic place
    first = {m: {} for m in ("middle", "three")}
    units = {}
    for q in allq:
        kind, n1, n2 = placement(q)
        A0, B0 = (n1, n2) if kind == "adjacent" else (n2, n1)    # A(0), B(0) from A_{.,j}(0)=1, B_n(0)=n
        u = dyadic_unit(kind, A0, B0)
        units[q] = u
        if u is None:
            for m in first:
                first[m][q] = 2
    live = {m: [q for q in allq if q not in first[m]] for m in first}
    for p in primes(5, args.pmax):
        IX = Indices(p, indices)
        dset = dvalues(p)
        finite = sorted(x for x in dset if x != "inf")
        ev = {}
        for n in indices:
            ev[("B", n)] = pevals(IX.B[n], finite, p)
            for j in (-1, 0, 1):
                ev[("A", n, j)] = pevals(IX.A[n, j], finite, p)
        sq0 = {x * x % p for x in range(p)}
        for m in first:
            keep = []
            for q in live[m]:
                kind = placement(q)[0]
                if kind == "adjacent":
                    roots = [r for r in range(p) if (r * r - 2) % p == 0]
                    unit = units[q]
                else:
                    roots = [r for r in range(p) if (r * r + 1) % p == 0]
                    unit = units[q]
                if test_prime(q, unit, IX, ev, dset, sq0, roots, m):
                    keep.append(q)
                else:
                    first[m][q] = p
            live[m] = keep
        if p in (7, 31, 101, 151, 211, 307):
            print(f"p={p}: survivors middle {len(live['middle'])}, three {len(live['three'])} ({time.time()-t0:.0f}s)", flush=True)
    for m in first:
        for q in live[m]:
            first[m][q] = 0
    # report
    from collections import Counter
    for m in ("middle", "three"):
        c = Counter(first[m][q] for q in profs)
        print(f"{m}-column first obstructions:", sorted(c.items()))
    print("three-column survivors:", [q for q in profs if first["three"][q] == 0])
    if args.extra_q:
        allowed = sorted({q % 28 for q in range(1, 56, 2) if first["three"][(0, q, 1)] not in (2, 5, 7)})
        print("(0,q,1), q odd <= 55: classes mod 28 passing 2, 5 and 7 (three columns):", allowed)
        at7 = sorted({q % 28 for q in range(1, 56, 2)
                      if first["three"][(0, q, 1)] != 7})
        print("(0,q,1), q odd <= 55: classes mod 28 not failing first at 7:", at7)
        print("(0,q,1) first obstructions:", {q: (first["middle"][(0, q, 1)], first["three"][(0, q, 1)])
                                              for q in range(1, 56, 2)})
    # comparison with the author's table
    with open(f"{args.repo}/squares/profiles/two-support-74.csv") as fh:
        rows = list(csv.DictReader(fh))
    theirs = {}
    for r in rows:
        q = (int(r["left"]), int(r["middle"]), int(r["right"]))
        if q in profs:
            theirs[q] = (int(r["first_middle_column_obstruction_prime"] or 0),
                         int(r["first_three_column_obstruction_prime"] or 0))
    assert set(theirs) == set(profs), (len(theirs), len(profs))
    diff = [(q, (first["middle"][q], first["three"][q]), theirs[q]) for q in profs
            if (first["middle"][q], first["three"][q]) != theirs[q]]
    print(f"comparison with two-support-74.csv on {len(profs)} profiles: differences {len(diff)}")
    for d in diff[:30]:
        print("   ", d)
    unit_col = {}
    for r in rows:
        q = (int(r["left"]), int(r["middle"]), int(r["right"]))
        if q in profs:
            unit_col[q] = r["descent_unit"]
    print("unit classes (referee):", Counter(str(units[q]) for q in profs), " author's labels:", Counter(unit_col.values()))
    print(f"total time {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
