#!/usr/bin/env python3
"""Sanity test that can fail: the local tests must accept genuine rational configurations.

Reads reviews/squares-effective/genuine_configs.txt (written by genuine.gp): two rows of an additive
array (two square progressions with common step D) carrying an exact relation, plus Heard's near miss.
For every prime p < 600 and p = 2, 3 it checks, with the TRUE ordinate signs:
  * good p: the reduced relation holds; if p | S: aligned C != 0 and [C]P0 = O;
  * p | D, unit abscissae: sum l_i tau_i = 0 mod p^(2 v_p(D)) (cusp additivity, stronger than used);
    if p | S too: p^(v_p S) | C;
  * p | D and p | M_i: ord of the scaled reduced point divides l_i (singular-branch lemma);
  * p = 2 and p = 3 when the rows are odd / prime to 3: tau-sum mod 2^(2v+1) or 3^(2v), and the
    C-divisibility;
and runs the AUTHOR's predicates (sieve.modular_profile_test, sieve.allowed_additive) on the
normalised residues whenever they are defined.  Any rejection of a genuine configuration is an error.
Run from the repository root: python3 -B reviews/squares-effective/sanity.py
"""

import sys
from math import gcd, isqrt

sys.path.insert(0, "squares/effective")
sys.path.insert(0, "reviews/squares-effective")
import sieve as AUTH
import checker as R


def vp(n, p):
    if n == 0:
        return 10**9
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def order_mod(P, A, p):
    Q, k = P, 1
    while Q is not None:
        Q = R.add(Q, P, A, p)
        k += 1
        if k > 2 * p + 10:
            raise RuntimeError("order")
    return k


stats = dict(good=0, goodS=0, cusp=0, cuspS=0, singular=0, two=0, three=0, auth_odd=0, auth_small=0,
             auth_skipped=0, configs=0)
primes = [p for p in range(5, 600) if R.is_prime(p)]
for line in open("reviews/squares-effective/genuine_configs.txt"):
    f = line.split()
    if not f:
        continue
    n, D, S, m = map(int, f[:4])
    X = [int(f[4]), int(f[6]), int(f[8])]
    Y = [None if f[5] == "*" else int(f[5]), None if f[7] == "*" else int(f[7]),
         None if f[9] == "*" else int(f[9])]
    L = list(map(int, f[10:13]))
    act = [i for i in range(3) if L[i] != 0]
    assert all(Y[i] is not None for i in act)
    stats["configs"] += 1
    prof = tuple(abs(l) for l in L)
    for p in primes:
        if D % p:
            A = (-D * D) % p
            pts = [(X[i] % p, Y[i] % p) if Y[i] is not None else None for i in range(3)]
            tot = None
            for i in act:
                Pi = pts[i] if L[i] > 0 else R.neg(pts[i], p)
                for _ in range(abs(L[i])):
                    tot = R.add(tot, Pi, A, p)
            assert tot is None, ("reduction", n, p, L)
            stats["good"] += 1
            if S % p == 0 and 1 in act and Y[1] % p:
                al = [1 if (Y[i] - Y[1]) % p == 0 else -1 for i in act]
                C = sum(a * L[i] for a, i in zip(al, act))
                assert C != 0
                Q = None
                for _ in range(abs(C)):
                    Q = R.add(Q, (X[1] % p, Y[1] % p), A, p)
                assert Q is None, ("[C]P0", n, p)
                stats["goodS"] += 1
        else:
            cont = [i for i in act if X[i] % p == 0]
            if cont:
                i = cont[0]
                c2 = gcd(D, X[i])
                c = isqrt(c2)
                assert c * c == c2, "line content is a square"
                xs, ys, Ds = X[i] // c2, Y[i] // c ** 3, D // c2
                assert Y[i] % c ** 3 == 0
                if Ds % p == 0:
                    assert L[i] % p == 0, ("cusp singular branch", n, p)
                else:
                    o = order_mod((xs % p, ys % p), (-Ds * Ds) % p, p)
                    assert L[i] % o == 0 and o > 1, ("singular order", n, p, o, L)
                orders = AUTH.possible_good_double_orders(p)
                assert L[i] % p == 0 or any(gcd(L[i], N) > 1 for N in orders)
                stats["singular"] += 1
            else:
                k = 2 * vp(D, p)
                mod = p ** k
                tsum = sum(L[i] * (-X[i]) * pow(Y[i], -1, mod) for i in act) % mod
                assert tsum == 0, ("cusp additivity", n, p, k)
                stats["cusp"] += 1
                if S % p == 0 and 1 in act:
                    al = [1 if (Y[i] - Y[1]) % p == 0 else -1 for i in act]
                    C = sum(a * L[i] for a, i in zip(al, act))
                    assert C != 0 and C % p ** vp(S, p) == 0, ("p^s | C", n, p, C)
                    stats["cuspS"] += 1
        # author's predicate on the normalised residues (centre unit, third ordinate defined mod p)
        if m % p and p < 200:
            mi = pow(m, -1, p)
            d, s = D * mi % p, S * mi % p
            sq = AUTH.squares_to_roots(p)
            if all(((1 + t * s) * ((1 + t * s) ** 2 - d * d)) % p in sq for t in (-1, 0, 1)):
                assert AUTH.modular_profile_test(p, d, s, 3 * max(prof), 1)(prof), ("author rejects", n, p, L)
                stats["auth_odd"] += 1
            else:
                stats["auth_skipped"] += 1
    # p = 2 and p = 3: rows of the active marks must be odd / prime to 3 and D, S divisible
    for p, need, mod_small, rmod in ((2, 8, 64, 128), (3, 3, 9, 9)):
        if D % need or S % need or m % p == 0:
            continue
        if any((X[i] + j * D) % p == 0 for i in act for j in (-1, 0, 1)):
            continue
        k = 2 * vp(D, p) + (1 if p == 2 else 0)
        mod = p ** k
        tsum = sum(L[i] * (-X[i]) * pow(Y[i], -1, mod) for i in act) % mod
        assert tsum == 0, ("small-prime additivity", n, p, k)
        if 1 in act:
            al = [1 if (Y[i] - Y[1]) % (4 if p == 2 else 3) == 0 else -1 for i in act]
            C = sum(a * L[i] for a, i in zip(al, act))
            sv = vp(S, p)
            assert C != 0 and C % p ** (sv - (1 if p == 2 else 0)) == 0, ("C divisibility", n, p, C, sv)
        stats["two" if p == 2 else "three"] += 1
        mi = pow(m, -1, rmod)
        d, s = D * mi % rmod, S * mi % rmod
        assert AUTH.allowed_additive(prof, d, s, mod_small, rmod), ("author rejects small", n, p, L)
        stats["auth_small"] += 1
print(stats)
