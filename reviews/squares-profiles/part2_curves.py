#!/usr/bin/env python3
"""Referee: claim (i) and (iii) of squares/profiles/PART2.md, recomputed independently.

1. Genus certificates for the first ten curves: with my own division polynomials over F_P
   (P = 1000003), the numerators of Z, Z-d, Z+d have degrees J, J+1, J+1 (J = n1^2+n2^2-2),
   are squarefree, pairwise coprime, coprime to the denominator (B_c B_o)^2 (or its endpoint
   analogue), and N_{Z-d}(1) = N_{Z+d}(-1) = 0; then g = 24 J - 7 by Riemann-Hurwitz.
2. Bounded search: every t = u/v, gcd(u,v) = 1, v > 0, max(|u|,v) <= 64, on the first ten
   curves, by exact rational chord-and-tangent arithmetic (no modular masks): is any of
   Z, Z-d, Z+d a non-square? Counts the finite nonsingular parameters.
3. Boundary values Z(0) and Z(infinity) from the polynomials, the square tests and the
   relation with the descent survivors; the size floors 4 e^4 > A^(N^2) for all 103.
"""

import csv
import gzip
import time
from fractions import Fraction
from math import gcd, isqrt

from part2_descent import division_family, pmul, psub, padd, pscale, trim, placement, load_profiles

P = 1000003


def pdivmod(a, b, p):
    a = a[:]
    inv = pow(b[-1], p - 2, p)
    q = [0] * max(0, len(a) - len(b) + 1)
    while len(a) >= len(b) and a:
        c = a[-1] * inv % p
        k = len(a) - len(b)
        q[k] = c
        for i, x in enumerate(b):
            a[k + i] = (a[k + i] - c * x) % p
        trim(a)
    return trim(q), a


def pgcd(a, b, p):
    a, b = trim(a[:]), trim(b[:])
    while b:
        a, b = b, pdivmod(a, b, p)[1]
    return a


def deriv(a, p):
    return trim([k * a[k] % p for k in range(1, len(a))])


def ev(a, x, p):
    v = 0
    for c in reversed(a):
        v = (v * x + c) % p
    return v


def numerators(q, f, p):
    kind, n1, n2 = placement(q)
    def FB(n):
        B = f[n]
        F = psub(pmul(B, B, p), pscale(pmul(pmul([1, 0, p - 1], f[n - 1], p), f[n + 1], p), 4, p), p)
        return F, B
    Fa, Ba = FB(n1)
    Fb, Bb = FB(n2)
    den = pmul(pmul(Ba, Ba, p), pmul(Bb, Bb, p), p)        # (B_1 B_2)^2
    if kind == "adjacent":                                   # Z = 2 x_c - x_o, c = n1, o = n2
        N0 = psub(pscale(pmul(Fa, pmul(Bb, Bb, p), p), 2, p), pmul(Fb, pmul(Ba, Ba, p), p), p)
        scale = 1
    else:                                                    # Z = (x_1 + x_2)/2
        N0 = padd(pmul(Fa, pmul(Bb, Bb, p), p), pmul(Fb, pmul(Ba, Ba, p), p), p)
        scale = 2                                            # Z = N0/(2 den): den times 2 is not a square;
    dden = pmul([0, 1], den, p)                              # handled by multiplying Z+-d by 2: N0 +- 2 d den
    Nm = psub(N0, pscale(dden, scale, p), p)
    Np = padd(N0, pscale(dden, scale, p), p)
    return N0, Nm, Np, den, n1, n2


def genus_certificate(q, f):
    N0, Nm, Np, den, n1, n2 = numerators(q, f, P)
    J = n1 * n1 + n2 * n2 - 2
    degs = (len(N0) - 1, len(Nm) - 1, len(Np) - 1, len(den) - 1)
    ok = degs == (J, J + 1, J + 1, J)
    for N in (N0, Nm, Np):
        ok = ok and len(pgcd(N, deriv(N, P), P)) == 1
        ok = ok and len(pgcd(N, den, P)) == 1
    ok = ok and len(pgcd(N0, Nm, P)) == 1 and len(pgcd(N0, Np, P)) == 1 and len(pgcd(Nm, Np, P)) == 1
    ok = ok and ev(Nm, 1, P) == 0 and ev(Np, P - 1, P) == 0
    # den is a constant times a square: it is (B_1 B_2)^2 by construction
    return ok, J, 24 * J - 7, degs


def is_square_frac(z):
    if z < 0:
        return False
    a, b = z.numerator, z.denominator
    return isqrt(a) ** 2 == a and isqrt(b) ** 2 == b


def search(q, H=64):
    kind, n1, n2 = placement(q)
    found, nonsing = [], 0
    params = [(u, v) for v in range(1, H + 1) for u in range(-H, H + 1) if gcd(u, v) == 1]
    for (u, v) in params:
        t = Fraction(u, v)
        d = 4 * t * (1 - t * t) / (1 + t * t) ** 2
        if d in (0, 1, -1):
            continue
        l = (1 - t * t - 2 * t) / (1 + t * t)
        r = (1 - t * t + 2 * t) / (1 + t * t)
        a = -d * d
        R = (Fraction(1), l * r)
        assert R[1] ** 2 == 1 - d * d
        xs = {}
        bad = False
        for n in (n1, n2):
            # double-and-add over Q
            S = None
            for bit in bin(n)[2:]:
                if S is not None:
                    if S[1] == 0:
                        S = None
                    else:
                        lam = (3 * S[0] ** 2 + a) / (2 * S[1])
                        x3 = lam * lam - 2 * S[0]
                        S = (x3, lam * (S[0] - x3) - S[1])
                if bit == "1":
                    if S is None:
                        S = R
                    elif S[0] == R[0]:
                        bad = True
                        break
                    else:
                        lam = (R[1] - S[1]) / (R[0] - S[0])
                        x3 = lam * lam - S[0] - R[0]
                        S = (x3, lam * (S[0] - x3) - S[1])
            if bad or S is None:
                bad = True
                break
            xs[n] = S[0]
        if bad:
            continue
        nonsing += 1
        Z = 2 * xs[n1] - xs[n2] if kind == "adjacent" else (xs[n1] + xs[n2]) / 2
        if all(is_square_frac(Z + j * d) for j in (-1, 0, 1)):
            found.append(t)
    return nonsing, found


def main():
    t0 = time.time()
    profs = load_profiles("../..")
    first10 = profs[:10]
    print("first ten profiles:", first10)
    f = division_family(25, P)
    for q in first10:
        ok, J, g, degs = genus_certificate(q, f)
        print(f"{q}: J={J} degrees {degs} certificate {'OK' if ok else 'FAILS'} genus {g}")
    with open("../../squares/profiles/two-support-74.csv") as fh:
        rows = {(int(r["left"]), int(r["middle"]), int(r["right"])): r for r in csv.DictReader(fh)}
    gen_ok = all(int(rows[q]["genus"]) == 24 * (sum(x * x for x in q if x)) - 55 for q in profs)
    print("genus column = 24(n1^2+n2^2) - 55 for all 103 rows:", gen_ok)
    for q in first10:
        tt = time.time()
        nonsing, found = search(q)
        print(f"search {q}: {nonsing} finite nonsingular parameters with H(t) <= 64; points with Z, Z+-d squares: {found} ({time.time()-tt:.0f}s)", flush=True)
    # boundaries
    surv3 = {q for q in profs if not rows[q]["first_three_column_obstruction_prime"]}
    at0, atinf = set(), set()
    for q in profs:
        kind, n1, n2 = placement(q)
        if kind == "adjacent":
            z0 = Fraction(2, n1 * n1) - Fraction(1, n2 * n2)     # x_n(0) = 1/n^2
            zinf = 2 * n1 * n1 - n2 * n2                         # x_n(d) -> n^2 as d -> infinity
        else:
            z0 = (Fraction(1, n1 * n1) + Fraction(1, n2 * n2)) / 2
            zinf = Fraction(n1 * n1 + n2 * n2, 2)
        if is_square_frac(Fraction(z0)):
            at0.add(q)
        if is_square_frac(Fraction(zinf)):
            atinf.add(q)
    print(f"Z(0) a rational square: {len(at0)}; all of them survive the three columns: {at0 <= surv3}")
    print(f"only Z(infinity) square: {sorted(atinf - at0)}; of these surviving: {sorted((atinf - at0) & surv3)}; "
          f"failing (first prime): {[(q, rows[q]['first_three_column_obstruction_prime']) for q in sorted((atinf - at0) - surv3)]}")
    print(f"every survivor has a square boundary expression: {surv3 <= (at0 | atinf)}")
    # size floors
    with gzip.open("../../squares/profiles/residual-74.csv.gz", "rt") as fh:
        A = {(int(r["left"]), int(r["middle"]), int(r["right"])): int(r["height_A"]) for r in csv.DictReader(fh)}
    bad = 0
    for q in profs:
        N = max(q)
        target = A[q] ** (N * N)
        e = isqrt(isqrt(target // 4))
        while 4 * e ** 4 <= target:
            e += 1
        while e > 1 and 4 * (e - 1) ** 4 > target:
            e -= 1
        k = len(str(e)) - 1
        if int(rows[q]["new_floor_power_10"]) != k or int(rows[q]["height_A"]) != A[q]:
            bad += 1
    print(f"size floors 4 e^4 > A^(N^2): recomputed for all {len(profs)}, mismatches with new_floor_power_10: {bad}")
    print(f"total {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
