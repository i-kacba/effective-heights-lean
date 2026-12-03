#!/usr/bin/env python3
"""Second implementation of the two-axis sieve, written by the referee from the mathematics alone.

Shares no code with squares/effective/sieve.py.  Every local condition was re-derived (REVIEW.md, section 3)
and the conditions beyond first order can be switched off one by one, to see which the result depends on.

Always used ("level one"):
  * odd p not dividing D: the relation holds for the reductions in E_D(F_p);
  * odd p dividing D, no middle divisible by p: the relation holds in the additive group of the cusp
    y^2 = x^3 with coordinate x/y;
  * p = 2: sum of lambda_i x_i/y_i = 0 modulo 64 (8 | D, so the model is y^2 = x^3 modulo 64);
  * p = 3: the same modulo 9 (3 | D).

Switchable lemmas (third argument: comma-separated list, or "all" / "none"):
  secant  odd p | S, p not dividing D, common reduction P_0 with unit ordinate, signs aligned with P_0:
          if C = l_- + l_0 + l_+ = 0 then p | Delta = l_+ - l_-          (first digit of P_+- - P_0)
  cusp    odd p | D and p | S, signs aligned: if C = 0 then p | Delta       (same, on the cusp)
  depth   p = 2, signs aligned modulo 4, s = min(v_2(S), 7):  2^(s-1) | C, and C = 0 implies 2^(s-2) | Delta;
          p = 3, signs aligned modulo 3, s = min(v_3(S), 2):  3^s | C,     and C = 0 implies 3^s | Delta
  order   odd p | D and p | M_i: l_i = 0 mod p, or gcd(l_i, #E_u(F_p)/4) > 1 for u = 1 or a non-square

Excluded beforehand: (0,1,1) (two marks would coincide) and (1,1,2) (3-adic argument, REVIEW.md 3.1).
The profile (1,2,3) is NOT excluded beforehand.

A profile is (|l_-|, |l_0|, |l_+|) with |l_-| <= |l_+|; every sign pattern is tried at every place.

Run:  nice -n 19 python3 -B reviews/squares-22/second_sieve.py BOUND PRIME_MAX LEMMAS [report-primes]

With the fourth argument "report-primes" only the 62 primes of the report's certificate are used, so that
the survivor counts can be compared stage by stage with squares/effective/certificate-40.json.gz.
With the fourth argument "keep-112" the profile (1,1,2) is not excluded beforehand (to see that the
separate 3-adic argument for it is really needed).
"""

import sys
from math import gcd, isqrt
from time import perf_counter

SIGNS = ((1, 1), (1, -1), (-1, 1), (-1, -1))
LEMMAS = ("secant", "cusp", "depth", "order")
REPORT_PRIMES = (
    5, 7, 11, 13, 19, 23, 29, 31, 37, 43, 47, 53, 59, 61, 67, 71, 79, 83,
    101, 103, 107, 109, 127, 131, 139, 149, 151, 157, 163, 173, 179, 181, 191,
    197, 199, 211, 227, 229, 251, 269, 277, 283, 293, 307, 317, 331, 347, 367,
    373, 379, 389, 397, 419, 443, 467, 491, 499, 523, 547, 563, 571, 587,
)


def profiles(bound, keep_112=False):
    out = []
    for a in range(bound + 1):
        for b in range(bound + 1):
            for c in range(a, bound + 1):
                if gcd(gcd(a, b), c) != 1:
                    continue
                sums = [b + e1 * a + e2 * c for e1, e2 in SIGNS]
                if all(t % 4 for t in sums) or all(t % 3 for t in sums):
                    continue
                if sorted((a, b, c)) == [0, 1, 1] or (sorted((a, b, c)) == [1, 1, 2] and not keep_112):
                    continue
                out.append((a, b, c))
    return out


def sqrt_table(p):
    table = {}
    for y in range(p):
        table.setdefault(y * y % p, y)
    return table


def chart(p):
    """Residues (m, d, s) of primitive boards modulo an odd prime p, one per class under scaling by squares.
    m = e^2 is a square, so m = 1 or m = 0; for m = 0 the steps are scaled to d in {1, g}, or d = 0 and s in {1, g}."""
    sq = sqrt_table(p)
    nonsq = next(g for g in range(2, p) if g not in sq)
    out = []
    for d in range(p):
        for s in range(p):
            if all((1 + i * s + j * d) % p in sq for i in (-1, 0, 1) for j in (-1, 0, 1)):
                out.append((1, d, s))
    for d in (1, nonsq):
        for s in range(p):
            if all((i * s + j * d) % p in sq for i in (-1, 0, 1) for j in (-1, 0, 1)):
                out.append((0, d, s))
    for s in (1, nonsq):
        if all((i * s) % p in sq for i in (-1, 0, 1)):
            out.append((0, 0, s))
    orders = []
    for u in (1, nonsq):
        count = 1
        for x in range(p):
            f = x * (x * x - u * u) % p
            count += 1 if f == 0 else (2 if f in sq else 0)
        assert count % 4 == 0
        orders.append(count // 4)
    return out, sq, orders


def ec_add(P, Q, d2, p):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2:
        if (y1 + y2) % p == 0:
            return None
        lam = (3 * x1 * x1 - d2) * pow(2 * y1, -1, p) % p
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, p) % p
    x3 = (lam * lam - x1 - x2) % p
    return x3, (lam * (x1 - x3) - y1) % p


def allowed_odd(p, m, d, s, sq, orders, profs, alive, bound, lemmas):
    """Bit mask of the alive profiles compatible with the residue (m, d, s) on the axis of step d."""
    xs = [(m + i * s) % p for i in (-1, 0, 1)]
    d2 = d * d % p
    mask = 0
    if d % p == 0:
        zero = [i for i, x in enumerate(xs) if x == 0]
        if zero:
            if "order" not in lemmas:
                return alive
            i0 = zero[0]
            for i, q in enumerate(profs):
                if alive >> i & 1 and (q[i0] % p == 0 or any(gcd(q[i0], n) > 1 for n in orders)):
                    mask |= 1 << i
            return mask
        ts = [x * pow(sq[x * x * x % p], -1, p) % p for x in xs]
        if s % p == 0:
            # the three weights are equal: the signs are aligned
            for i, (a, b, c) in enumerate(profs):
                if alive >> i & 1:
                    for e1, e2 in SIGNS:
                        total = b + e1 * a + e2 * c
                        if total % p == 0 and ("cusp" not in lemmas or total != 0 or (e2 * c - e1 * a) % p == 0):
                            mask |= 1 << i
                            break
            return mask
        for i, (a, b, c) in enumerate(profs):
            if alive >> i & 1:
                u, v, w = a * ts[0] % p, b * ts[1] % p, c * ts[2] % p
                if (v + u + w) % p == 0 or (v + u - w) % p == 0 or (v - u + w) % p == 0 or (v - u - w) % p == 0:
                    mask |= 1 << i
        return mask
    pts = [(x, sq[x * (x * x - d2) % p]) for x in xs]
    if s % p == 0 and pts[1][1] != 0:
        # common reduction P_0 (same abscissa, same chosen ordinate): the signs are aligned
        killed = {0}
        R = None
        for n in range(1, 3 * bound + 1):
            R = ec_add(R, pts[1], d2, p)
            if R is None:
                killed.add(n)
        for i, (a, b, c) in enumerate(profs):
            if alive >> i & 1:
                for e1, e2 in SIGNS:
                    total = b + e1 * a + e2 * c
                    if abs(total) in killed and ("secant" not in lemmas or total != 0 or (e2 * c - e1 * a) % p == 0):
                        mask |= 1 << i
                        break
        return mask
    mult = []
    for P in pts:
        row = [None]
        for _ in range(bound):
            row.append(ec_add(row[-1], P, d2, p))
        mult.append(row)
    cache = {}
    for i, (a, b, c) in enumerate(profs):
        if not alive >> i & 1:
            continue
        key = (a, b)
        if key not in cache:
            A = mult[0][a]
            negA = None if A is None else (A[0], -A[1] % p)
            U1 = ec_add(mult[1][b], A, d2, p)
            U2 = ec_add(mult[1][b], negA, d2, p)
            cache[key] = (-1 if U1 is None else U1[0], -1 if U2 is None else U2[0])
        C = mult[2][c]
        if (-1 if C is None else C[0]) in cache[key]:      # b P_0 +- a P_- = -+ c P_+ for some signs
            mask |= 1 << i
    return mask


def allowed_additive(prime, modulus, root_modulus, d, s, profs, alive, lemmas):
    """p = 2: weights modulo 64, residues modulo 128.  p = 3: everything modulo 9."""
    ts = []
    for i in (-1, 0, 1):
        x = (1 + i * s) % root_modulus
        f = x * (x * x - d * d) % root_modulus
        y = next(y for y in range(root_modulus) if y * y % root_modulus == f)
        ts.append(x * pow(y, -1, modulus) % modulus)
    align = 4 if prime == 2 else 3
    ts = [t if (t - ts[1]) % align == 0 else -t % modulus for t in ts]
    depth, r = 0, s % root_modulus
    if r == 0:
        depth = 7 if prime == 2 else 2
    else:
        while r % prime == 0:
            r //= prime
            depth += 1
    need_total = 2 ** (depth - 1) if prime == 2 else 3 ** depth
    need_diff = 2 ** (depth - 2) if prime == 2 else 3 ** depth
    mask = 0
    for i, (a, b, c) in enumerate(profs):
        if alive >> i & 1:
            for e1, e2 in SIGNS:
                if (e1 * a * ts[0] + b * ts[1] + e2 * c * ts[2]) % modulus:
                    continue
                total = b + e1 * a + e2 * c
                if "depth" in lemmas and (total % need_total or (total == 0 and (e2 * c - e1 * a) % need_diff)):
                    continue
                mask |= 1 << i
                break
    return mask


def run(bound, prime_max, lemmas, only=None, keep_112=False):
    profs = profiles(bound, keep_112)
    n = len(profs)
    rows = [(1 << n) - 1] * n
    print("bound", bound, "; lemmas beyond level one:", sorted(lemmas) or "none", "; profiles", n,
          "; ordered pairs", n * n, flush=True)
    start = perf_counter()

    def step(label, configs, masks_for):
        nonlocal rows
        alive = 0
        for i, r in enumerate(rows):
            if r:
                alive |= r | 1 << i
        new = [0] * n
        cache = {}
        for cfg in configs:
            left, right = masks_for(cfg, alive, cache)
            left &= alive
            while left:
                low = left & -left
                new[low.bit_length() - 1] |= right
                left ^= low
        rows = [a & b for a, b in zip(rows, new)]
        count = sum(r.bit_count() for r in rows)
        print(f"{label:>5}  configurations {len(configs):>5}  survivors {count:>10}  [{perf_counter() - start:6.1f}s]", flush=True)
        return count

    for label, prime, modulus, root_modulus, stride in (("64", 2, 64, 128, 8), ("9", 3, 9, 9, 3)):
        configs = [(d, s) for d in range(0, root_modulus, stride) for s in range(0, root_modulus, stride)]

        def masks_for(cfg, alive, cache, prime=prime, modulus=modulus, root_modulus=root_modulus):
            d, s = cfg
            for key in ((d, s), (s, d)):
                if key not in cache:
                    cache[key] = allowed_additive(prime, modulus, root_modulus, key[0], key[1], profs, alive, lemmas)
            return cache[(d, s)], cache[(s, d)]

        if step(label, configs, masks_for) == 0:
            return 0, int(label)
    for p in range(5, prime_max + 1, 2):
        if any(p % q == 0 for q in range(3, isqrt(p) + 1, 2)) or (only and p not in only):
            continue
        configs, sq, orders = chart(p)

        def masks_for(cfg, alive, cache, p=p, sq=sq, orders=orders):
            m, d, s = cfg
            for key in ((m, d, s), (m, s, d)):
                if key not in cache:
                    cache[key] = allowed_odd(p, key[0], key[1], key[2], sq, orders, profs, alive, bound, lemmas)
            return cache[(m, d, s)], cache[(m, s, d)]

        if step(str(p), configs, masks_for) == 0:
            return 0, p
    count = sum(r.bit_count() for r in rows)
    involved = sorted({profs[i] for i, r in enumerate(rows) if r})
    print("profiles occurring in surviving pairs:", len(involved), involved[:12])
    return count, prime_max


if __name__ == "__main__":
    bound = int(sys.argv[1])
    prime_max = int(sys.argv[2])
    arg = sys.argv[3] if len(sys.argv) > 3 else "all"
    lemmas = set(LEMMAS) if arg == "all" else set() if arg == "none" else set(arg.split(","))
    assert lemmas <= set(LEMMAS)
    only = REPORT_PRIMES if len(sys.argv) > 4 and sys.argv[4] == "report-primes" else None
    left, last = run(bound, prime_max, lemmas, only, len(sys.argv) > 4 and sys.argv[4] == "keep-112")
    print(f"FINAL bound {bound} lemmas {','.join(sorted(lemmas)) or 'none'}: survivors {left} after p = {last}")
