#!/usr/bin/env python3
"""Referee: numerical support for the local lemmas of REPORT §§2-3 (the proofs were
re-derived by hand; these checks test their conclusions on random p-adic data).

A. Cusp places, m = 1, d in 8Z_2 / 3Z_3, S of exact valuation s:
   v_2(O) = s-1, v_2(V) = 2s-3;  v_3(O) = s, v_3(V) = 2s+1,
   where O = (L(1+S) - L(1-S))/2, V = (L(1+S) + L(1-S) - 2L(1))/2 and L is the
   formal logarithm (computed from the group law, direct_sieve.cusp_log).
B. Good primes p >= 5 with unit central ordinate: L(x) = log(P(x) - P(m));
   v_p(O) = s; v_p(V) = 2s if 3m^2 - d^2 is a unit, >= 2s+1 if it vanishes mod p.
C. Torsion degeneration (good p, S = 0 mod p, central reduction finite 2-torsion
   T = (-j0 D, 0)): the formal parameter of P_i - T equals a common unit times the
   vanishing root u_i = sqrt(m + iS + j0 D), modulo one digit beyond its depth.
D. The line/conic criterion: a v_- + b v_0 + c v_+ = 0 meets
   v_-^2 - 2 v_0^2 + v_+^2 = 0 over F_p  iff  2(a^2+c^2) - b^2 is a square (0 allowed);
   all (a,b,c) mod p, p in 5..61.
"""

import random
from fractions import Fraction

from direct_sieve import cusp_log, cone_meets, ec_add_q, ec_mul_q, vp, zp_sqrt, is_prime

rng = random.Random(1203)


def check_cusp():
    n = 0
    for p, K, step, svals in ((2, 11, 8, (3, 4, 5, 6)), (3, 9, 3, (1, 2, 3))):
        for _ in range(12):
            d = step * rng.randrange(1, 200)
            for s in svals:
                S = p ** s * rng.choice([u for u in range(1, 60) if u % p])
                L = [cusp_log(1 + i * S, d, p, K) for i in (-1, 0, 1)]
                M = p ** K
                twoO = (L[2] - L[0]) % M                  # 2 O and 2 V, to avoid halving mod 2^K
                twoV = (L[2] + L[0] - 2 * L[1]) % M
                h = 1 if p == 2 else 0
                vO, vV = vp(twoO, p, cap=K) - h, vp(twoV, p, cap=K) - h
                assert max(vO, vV) + h < K, "precision too low for this case"
                want = (s - 1, 2 * s - 3) if p == 2 else (s, 2 * s + 1)
                assert (vO, vV) == want, (p, d, S, vO, vV, want)
                assert L[1] % p, "L(m) must be a unit"
                n += 1
    print(f"A. cusp valuations v(O), v(V) as stated: {n} random cases at 2 and 3")


def padic(f, p, W):
    num, den = f.numerator, f.denominator
    v = vp(num, p) - vp(den, p)
    return v


def good_prime_log_parts(p, m, d, S, W=40):
    """z-parameters of P(m +- S) - P(m) on y^2 = x^3 - d^2 x (log = z + O(z^5))."""
    a = Fraction(-d * d)

    def pt(x):
        f = x * (x * x - d * d)
        y = zp_sqrt(f % p ** W, p, W)
        return (Fraction(x), Fraction(y))
    P0 = pt(m)
    y0 = P0[1]
    res = []
    for x in (m + S, m - S):
        P = pt(x)
        if (P[1] - y0) % p:                       # same branch as y0 modulo p
            P = (P[0], Fraction((-int(P[1])) % p ** W))
        T = ec_add_q(P, (P0[0], -P0[1]), a)
        res.append(-T[0] / T[1])
    return res


def check_good():
    n = crit = 0
    for p in (5, 7, 11, 13, 17, 19, 23, 37, 47, 59, 61, 71, 73):
        sq = {x * x % p for x in range(1, p)}
        for _ in range(40):
            m = 1
            # pick d unit with unit ordinate; sometimes force 3 m^2 = d^2 mod p
            want_crit = rng.random() < 0.5 and 3 in sq
            cands = [d for d in range(1, p) if (1 - d * d) % p and ((3 - d * d) % p == 0) == want_crit
                     and (1 - d * d) % p in sq]
            if not cands:
                continue
            d0 = rng.choice(cands) + p * rng.randrange(0, 50)
            s = rng.randrange(1, 4)
            S = p ** s * rng.choice([u for u in range(1, 40) if u % p])
            zp_, zm_ = good_prime_log_parts(p, m, d0, S)
            O = (zp_ - zm_) / 2
            V = (zp_ + zm_) / 2
            vO, vV = padic(O, p, 40), padic(V, p, 40)
            assert vO == s, (p, d0, S, vO)
            if (3 - d0 * d0) % p:
                assert vV == 2 * s, (p, d0, S, vV)
            else:
                assert vV >= 2 * s + 1, (p, d0, S, vV)
                crit += 1
            n += 1
    print(f"B. good-prime valuations v(O) = s, v(V) = 2s (>= 2s+1 at critical residues): "
          f"{n} cases, {crit} critical")


def check_torsion():
    n = 0
    for p in (5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97):
        sq = {x * x % p for x in range(1, p)}
        for _ in range(200):
            # m = 1, column j0 = 1 vanishes: 1 + D = 0 mod p; S = 0 mod p
            beta = rng.randrange(1, 3)
            w = rng.choice([u for u in range(1, 60) if u % p and u % p in sq])
            D = -1 + p ** (2 * beta) * w
            S = p ** rng.randrange(1, 2 * beta + 3) * rng.choice([u for u in range(1, 40) if u % p])
            if any((1 + i * S + j * D) % p and (1 + i * S + j * D) % p not in sq
                   for i in (-1, 0, 1) for j in (-1, 0, 1)):
                continue
            # the three vanishing cells must be squares in Z_p
            us = []
            okp = True
            for i in (-1, 0, 1):
                c = 1 + i * S + D
                v = vp(c, p)
                if v % 2 or (c // p ** v) % p not in sq:
                    okp = False
                us.append(v)
            if not okp:
                continue
            a = Fraction(-D * D)
            T = (Fraction(-D), Fraction(0))
            ratios = []
            k = min(us) // 2
            for i in (-1, 0, 1):
                x = 1 + i * S
                c = x + D                                  # vanishing cell, = u_i^2
                v = vp(c, p)
                W = 60
                ui = p ** (v // 2) * zp_sqrt((c // p ** v) % p ** W, p, W)
                other = x * (x - D)                        # the two unit cells of the row
                wi = zp_sqrt(other % p ** W, p, W)
                P = (Fraction(x), Fraction(ui * wi))       # ordinate sign absorbed in u_i
                Q = ec_add_q(P, T, a)                       # P - T = P + T
                z = -Q[0] / Q[1]
                assert padic(z, p, W) == v // 2, (p, D, S, i)
                ratios.append(z / ui)
            # common unit modulo p (one digit beyond the depth)
            r0 = ratios[1]
            assert all(padic(r - r0, p, 60) >= 1 for r in ratios), (p, D, S)
            assert padic(r0, p, 60) == 0
            n += 1
    print(f"C. torsion degeneration: z(P_i - T) = (common unit) u_i mod p^(depth+1): {n} cases")


def check_conic():
    n = 0
    for p in range(5, 62):
        if not is_prime(p):
            continue
        sq = {x * x % p for x in range(p)}
        if p <= 19:
            triples = [(a, b, c) for a in range(p) for b in range(p) for c in range(p)]
        else:
            triples = [(rng.randrange(p), rng.randrange(p), rng.randrange(p)) for _ in range(400)]
        for (a, b, c) in triples:
            if a == b == c == 0:
                continue
            lhs = cone_meets(p, (a, b, c))
            rhs = (2 * (a * a + c * c) - b * b) % p in sq
            assert lhs == rhs, (p, a, b, c)
            n += 1
    print(f"D. conic criterion 2(a^2+c^2)-b^2 square <=> line meets conic: {n} (p,a,b,c); "
          f"all triples for p <= 19, 400 random for 23 <= p <= 61")


if __name__ == "__main__":
    check_cusp()
    check_good()
    check_torsion()
    check_conic()
