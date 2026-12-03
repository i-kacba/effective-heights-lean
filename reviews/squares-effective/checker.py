#!/usr/bin/env python3
"""Independent referee checker for the local sieve of squares/effective/REPORT.md.

Written from the mathematics, not from squares/effective/sieve.py.  Pure Python 3.

A primitive board m + iS + jD (m = e^2, all nine cells squares, gcd(m, D, S) = 1) has
D-axis marks (m + iS, y_i) on y^2 = x^3 - D^2 x and S-axis marks (m + jD, z_j) on
y^2 = x^3 - S^2 x.  A relation profile (a, b, c) = (|l_-|, |l_0|, |l_+|) with a <= c.

Necessary local conditions (each proved in reviews/squares-effective/REVIEW.md):
  * p >= 5, p not dividing D: the reduced relation holds in E(F_p) for some ordinate signs;
    if moreover p | S and the common reduced ordinate is nonzero, then C = 0 forces p | Delta,
    where C, Delta are the sum and endpoint difference of the signed coefficients relative to
    aligned ordinates.
  * p >= 5, p | D, all abscissae units: tau = -x/y is additive mod p on the cusp; if p | S
    also, C = 0 forces p | Delta.
  * p >= 5, p | D and p | M_i (singular branch): p | l_i, or gcd(l_i, #E'(F_p)/4) > 1 for
    one of the two curves y^2 = x^3 - d^2 x with d a square / nonsquare.
  * p = 2 (8 | D, S, m = 1 after scaling): tau additive mod 64 (proved mod 2^(2 v(D) + 1)),
    C != 0 => 2^(s-1) | C, C = 0 => 2^(s-2) | Delta, s = v_2(S).
  * p = 3 (3 | D, S, m = 1): tau additive mod 9, C != 0 => 3^s | C, C = 0 => 3^s | Delta.

Usage: python3 -B checker.py BOUND [--primes all|cert] [--compare]
"""

import sys
from math import gcd
from itertools import product

CERT = (5, 7, 11, 13, 19, 23, 29, 31, 37, 43, 47, 53, 59, 61, 67, 71, 79, 83,
        101, 103, 107, 109, 127, 131, 139, 149, 151, 157, 163, 173, 179, 181, 191,
        197, 199, 211, 227, 229, 251, 269, 277, 283, 293, 307, 317, 331, 347, 367,
        373, 379, 389, 397, 419, 443, 467, 491, 499, 523, 547, 563, 571, 587)
IDX = (-1, 0, 1)
SIGNS = [(e1, e2, e3) for e1 in (1, -1) for e2 in (1, -1) for e3 in (1, -1)]


def is_prime(n):
    if n < 2:
        return False
    k = 2
    while k * k <= n:
        if n % k == 0:
            return False
        k += 1
    return True


def all_profiles(bound):
    out = []
    for a in range(bound + 1):
        for b in range(bound + 1):
            for c in range(a, bound + 1):
                if (a, b, c) != (0, 0, 0) and gcd(gcd(a, b), c) == 1:
                    out.append((a, b, c))
    return out


# ---------------- elliptic curve y^2 = x^3 + A x over F_p, affine, None = O ----------------
def add(P, Q, A, p):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2:
        if (y1 + y2) % p == 0:
            return None
        lam = (3 * x1 * x1 + A) * pow(2 * y1, p - 2, p) % p
    else:
        lam = (y2 - y1) * pow((x2 - x1) % p, p - 2, p) % p
    x3 = (lam * lam - x1 - x2) % p
    return (x3, (lam * (x1 - x3) - y1) % p)


def neg(P, p):
    return None if P is None else (P[0], (-P[1]) % p)


def multiples(P, n, A, p):
    out = [None]
    for _ in range(n):
        out.append(add(out[-1], P, A, p))
    return out


def sqrt_table(p):
    t = {}
    for y in range(p):
        t.setdefault(y * y % p, y)
    return t


def count_points(A, p, sq):
    n = 1
    for x in range(p):
        v = (x * x * x + A * x) % p
        if v == 0:
            n += 1
        elif v in sq:
            n += 2
    return n


# ---------------- axis predicates ----------------
def axis_odd(p, m, D, S, profs, sq, orders):
    """Bitmask of profiles allowed for the axis (curve y^2 = x^3 - D^2 x, abscissae m + iS)."""
    xs = [(m + i * S) % p for i in IDX]
    mask = 0
    if D % p:
        A = (-D * D) % p
        ys = []
        for x in xs:
            v = x * (x * x - D * D) % p
            assert v in sq, "cell residues must make the ordinate exist"
            ys.append(sq[v])
        if S % p == 0 and ys[1] != 0:
            # all reductions equal +-P0; aligned coefficients: test [C]P0 = O, C = 0 => p | Delta
            P0 = (xs[1], ys[1])
            B = max(sum(q) for q in profs)
            mult = multiples(P0, B, A, p)
            for k, q in enumerate(profs):
                for e in SIGNS:
                    C = e[0] * q[0] + e[1] * q[1] + e[2] * q[2]
                    if mult[abs(C)] is None and (C != 0 or (e[2] * q[2] - e[0] * q[0]) % p == 0):
                        mask |= 1 << k
                        break
            return mask
        pts = [(x, y) for x, y in zip(xs, ys)]
        B = max(max(q) for q in profs)
        mul = [multiples(P, B, A, p) for P in pts]
        # sums of signed multiples of the two endpoints
        table = {}
        for ka in range(-B, B + 1):
            Pa = mul[0][abs(ka)] if ka >= 0 else neg(mul[0][-ka], p)
            for kc in range(-B, B + 1):
                Pc = mul[2][abs(kc)] if kc >= 0 else neg(mul[2][-kc], p)
                table[(ka, kc)] = add(Pa, Pc, A, p)
        for k, (a, b, c) in enumerate(profs):
            target = neg(mul[1][b], p)
            if any(table[(ea * a, ec * c)] == target for ea in (1, -1) for ec in (1, -1)):
                mask |= 1 << k
        return mask
    # cusp y^2 = x^3
    zero = [i for i, x in enumerate(xs) if x == 0]
    if zero:
        assert len(zero) == 1
        i = zero[0]
        for k, q in enumerate(profs):
            l = q[i]
            if l % p == 0 or any(gcd(l, n) > 1 for n in orders):
                mask |= 1 << k
        return mask
    taus = []
    for x in xs:
        v = x * x * x % p
        assert v in sq
        y = sq[v]
        taus.append((-x) * pow(y, p - 2, p) % p)
    for k, q in enumerate(profs):
        for e in SIGNS:
            c = [e[j] * q[j] for j in range(3)]
            if S % p == 0:
                C = sum(c)
                ok = C % p == 0 and (C != 0 or (c[2] - c[0]) % p == 0)
            else:
                ok = sum(cj * t for cj, t in zip(c, taus)) % p == 0
            if ok:
                mask |= 1 << k
                break
    return mask


def v_p(n, p, cap):
    if n == 0:
        return cap
    v = 0
    while n % p == 0 and v < cap:
        n //= p
        v += 1
    return v


def axis_small(p, D, S, profs):
    """p = 2 (mod 64, ordinates from squares mod 128) or p = 3 (mod 9); m = 1."""
    mod, rmod, cap, align, cshift, dshift = ((64, 128, 7, 4, 1, 2) if p == 2 else (9, 9, 2, 3, 0, 0))
    xs = [(1 + i * S) % rmod for i in IDX]
    taus = []
    for x in xs:
        v = x * (x * x - D * D) % rmod
        ys = [y for y in range(rmod) if y % p and y * y % rmod == v]
        assert ys, "unit ordinate must exist"
        y = ys[0] % mod
        taus.append((-x) * pow(y, -1, mod) % mod)
    # align ordinates: tau_i = tau_0 modulo `align`
    taus = [t if (t - taus[1]) % align == 0 else (-t) % mod for t in taus]
    assert all((t - taus[1]) % align == 0 for t in taus)
    s = v_p(S % rmod, p, cap)
    mask = 0
    for k, q in enumerate(profs):
        for e in SIGNS:
            c = [e[j] * q[j] for j in range(3)]
            C = sum(c)
            if sum(cj * t for cj, t in zip(c, taus)) % mod:
                continue
            if C != 0 and C % p ** max(0, s - cshift):
                continue
            if C == 0 and (c[2] - c[0]) % p ** max(0, s - dshift):
                continue
            mask |= 1 << k
            break
    return mask


# ---------------- local configurations ----------------
def configs_odd(p):
    sq = sqrt_table(p)
    out = []
    for D in range(p):
        for S in range(p):
            if all((1 + i * S + j * D) % p in sq for i in IDX for j in IDX):
                out.append((1, D, S))
    # centre divisible by p: scale a nonzero square step to 1
    for S in range(p):
        if all((i * S + j) % p in sq for i in IDX for j in IDX):
            out.append((0, 1, S))
    if all((i * 1) % p in sq for i in IDX):
        out.append((0, 0, 1))
    return out


def place_pairs(label, profs, verbose_compare=None):
    """Return list rows: rows[a] = bitmask of b such that (a, b) is locally allowed."""
    n = len(profs)
    rows = [0] * n
    per_config = []
    if label in (2, 3):
        step = 8 if label == 2 else 3
        rmod = 128 if label == 2 else 9
        cfgs = [(1, D, S) for D in range(0, rmod, step) for S in range(0, rmod, step)]
        for (m, D, S) in cfgs:
            left = axis_small(label, D, S, profs)
            right = axis_small(label, S, D, profs)
            per_config.append(((m, D, S), left, right))
    else:
        p = label
        sq = sqrt_table(p)
        non = next(u for u in range(1, p) if u not in sq)
        orders = tuple(count_points((-d * d) % p, p, sq) // 4 for d in (1, non))
        for (m, D, S) in configs_odd(p):
            left = axis_odd(p, m, D, S, profs, sq, orders)
            right = axis_odd(p, m, S, D, profs, sq, orders)
            per_config.append(((m, D, S), left, right))
    for cfg, left, right in per_config:
        k = left
        while k:
            low = k & -k
            rows[low.bit_length() - 1] |= right
            k ^= low
    return rows, per_config


def main():
    bound = int(sys.argv[1])
    primes = CERT
    if "--primes" in sys.argv and sys.argv[sys.argv.index("--primes") + 1] == "all":
        primes = tuple(p for p in range(5, 600) if is_prime(p))
    special = ([0, 1, 1], [1, 1, 2], [1, 2, 3])
    profs = [q for q in all_profiles(bound) if sorted(q) not in special]
    if "--cert-prelim" in sys.argv:
        # the one-profile obstructions of PART2 section 3: (1,2,3) stays in the matrix;
        # signed sums divisible by 4 and by 3 are necessary (proved consequences of the 2- and 3-adic tests)
        def passes(q):
            sums = [e1 * q[0] + q[1] + e3 * q[2] for e1 in (1, -1) for e3 in (1, -1)]
            return any(v % 4 == 0 for v in sums) and any(v % 3 == 0 for v in sums)
        profs = [q for q in all_profiles(bound) if sorted(q) not in ([0, 1, 1], [1, 1, 2]) and passes(q)]
    if "--max-prime" in sys.argv:
        cap = int(sys.argv[sys.argv.index("--max-prime") + 1])
        primes = tuple(p for p in CERT if p <= cap) + tuple(p for p in range(CERT[-1] + 1, cap + 1) if is_prime(p))
    n = len(profs)
    surv = [(1 << n) - 1] * n
    print("profiles", n, flush=True)
    order = (3, 2) if "--three-first" in sys.argv else (2, 3)
    for label in order + tuple(primes):
        rows, _ = place_pairs(label, profs)
        surv = [a & b for a, b in zip(surv, rows)]
        cnt = sum(bin(x).count("1") for x in surv)
        print(label, cnt, flush=True)
        if cnt == 0:
            break
        # compaction: keep only profiles that still occur in a surviving ordered pair
        used = 0
        for a, x in enumerate(surv):
            if x:
                used |= x | (1 << a)
        keep = [k for k in range(n) if used >> k & 1]
        if len(keep) < n:
            pos = {k: i for i, k in enumerate(keep)}
            new = []
            for k in keep:
                x, y = surv[k], 0
                while x:
                    low = x & -x
                    b = low.bit_length() - 1
                    if b in pos:
                        y |= 1 << pos[b]
                    x ^= low
                new.append(y)
            profs = [profs[k] for k in keep]
            surv = new
            n = len(profs)
    pairs = sorted({tuple(sorted((profs[a], profs[b]))) for a in range(n)
                    for b in range(n) if surv[a] >> b & 1})
    print("unordered survivors", len(pairs))
    for pr in pairs[:200]:
        print(pr)


if __name__ == "__main__":
    main()
