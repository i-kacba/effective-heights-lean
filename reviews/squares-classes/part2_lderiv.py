"""Referee check (PART2): independent central derivatives L'(E_n, 1) for the 14 classes.

Own code; nothing is shared with rank_derivatives.py.

* Coefficients from complex multiplication, not from PARI: E_n is the quadratic twist of
  E_1 : y^2 = x^3 - x by n, so a_p(E_n) = (n/p) a_p(E_1) for p odd, p not dividing n.  For
  E_1, a_p = 0 when p = 3 mod 4, and a_p = +-2a when p = a^2 + b^2 with a odd.  The sign
  is fixed by the rule a + bi = 1 mod (2 + 2i) after choosing b even, and the rule is
  checked against direct point counts of E_n for every p < 2000 and every n used here.
  Additive reduction at 2 and at p | n gives a_p = 0; the Hecke recursion gives a_{p^k}.
* Conductor N = 32 n^2 (n odd) or 16 n^2 (n even), checked against PARI's ellglobalred.
* L'(E, 1) = 2 sum_k (a_k / k) E_1(2 pi k / sqrt N) for root number -1, summed to the same
  length M = 2 (isqrt(N) + 1) as the author, at 40 digits.  The tail after M terms is at
  most 4 exp(-alpha (M+1)) / (alpha (M+1) (1 - exp(-alpha))), using |a_k| <= d(k) sqrt(k)
  <= 2k.  The script reports the value with that tail as an error bar, and PARI's
  ellL1(E, 1) as a third, unrelated reference.
"""

import json
import subprocess
import sys
from math import isqrt

import mpmath as mp
from sympy import isprime, factorint


mp.mp.dps = 40
CLASSES = (205, 221, 438, 445, 582, 646, 791, 799, 901, 943, 959, 1158, 1205, 3805)
# Optional third argument: a file of further n (root number -1) to certify L'(E,1) > 0 the same way.


def two_squares(p):
    # p = 1 mod 4: find a, b with a^2 + b^2 = p by a short search on b (p < 50000 here)
    for b in range(0, isqrt(p) + 1):
        a2 = p - b * b
        a = isqrt(a2)
        if a * a == a2:
            return a, b
    raise ValueError(p)


def ap_E1(p):
    if p % 4 == 3:
        return 0
    a, b = two_squares(p)
    if a % 2 == 0:
        a, b = b, a
    # choose signs so that a + b i = 1 mod (2 + 2i): b even, and a + b = 1 mod 4
    for sa in (1, -1):
        for sb in (1, -1):
            if (sa * a + sb * b) % 4 == 1:
                return 2 * sa * a
    raise ValueError(p)


def direct_ap(n, p):
    sq = [0] * p
    for y in range(p):
        sq[y * y % p] += 1
    count = 1 + sum(sq[(x ** 3 - n * n * x) % p] for x in range(p))
    return p + 1 - count


SIGN = None


def ap(n, p):
    if p == 2 or n % p == 0:
        return 0
    ls = pow(n % p, (p - 1) // 2, p)
    ls = -1 if ls == p - 1 else ls
    return SIGN * ls * ap_E1(p)


def calibrate():
    global SIGN
    for s in (1, -1):
        SIGN = s
        if all(ap(n, p) == direct_ap(n, p) for n in CLASSES for p in range(3, 400) if isprime(p)):
            break
    else:
        raise AssertionError("no sign convention matches")
    assert all(ap(n, p) == direct_ap(n, p) for n in CLASSES for p in range(3, 2000) if isprime(p))


def coefficients(n, M):
    a = [0] * (M + 1)
    a[1] = 1
    spf = list(range(M + 1))
    for i in range(2, isqrt(M) + 1):
        if spf[i] == i:
            for j in range(i * i, M + 1, i):
                if spf[j] == j:
                    spf[j] = i
    for k in range(2, M + 1):
        p = spf[k]
        u, e = k, 0
        while u % p == 0:
            u //= p
            e += 1
        if p == 2 or n % p == 0:
            ape = 0
        else:
            app = ap(n, p)
            prev, cur = 1, app
            for _ in range(e - 1):
                prev, cur = cur, app * cur - p * prev
            ape = cur
        a[k] = a[u] * ape
    return a


def pari(n, gp):
    prog = f"default(nbthreads,1); E=ellinit([0,0,0,-{n}^2,0]); print([ellglobalred(E)[1], ellrootno(E), ellL1(E,1)]); quit"
    out = subprocess.run([gp, "-fq", "-s", "200000000"], input=prog, capture_output=True, text=True, timeout=3000).stdout
    return json.loads(out.replace("E", "e"))


if __name__ == "__main__":
    gp = sys.argv[1]
    calibrate()
    print(f"CM sign convention fixed (SIGN={SIGN}); a_p agrees with direct point counts for all p < 2000 and all 14 n")
    author = {json.loads(l)["n"]: json.loads(l) for l in open(sys.argv[2])}
    extra = [int(t) for t in open(sys.argv[3]).read().split()] if len(sys.argv) > 3 else []
    if extra:
        CLASSES = tuple(extra)
        calibrate()
    for n in CLASSES:
        N = (32 if n % 2 else 16) * n * n
        Np, w, L1 = pari(n, gp) if not extra else (N, -1, float("nan"))
        assert Np == N and w == -1
        M = 2 * (isqrt(N) + 1)
        a = coefficients(n, M)
        alpha = 2 * mp.pi / mp.sqrt(N)
        s = mp.mpf(0)
        for k in range(1, M + 1):
            if a[k]:
                s += mp.mpf(a[k]) / k * mp.e1(alpha * k)
        value = 2 * s
        tail = 4 * mp.e ** (-alpha * (M + 1)) / (alpha * (M + 1) * (1 - mp.e ** (-alpha)))
        if n not in author:
            print(f"n={n} N={N} terms={M}: L'(E,1) = {mp.nstr(value, 12)} +- {mp.nstr(tail, 3)}; positive with margin: {value - tail > 0}", flush=True)
            continue
        lo_a, hi_a = author[n]["derivative_lower_times_1e9"] / 1e9, author[n]["derivative_upper_times_1e9"] / 1e9
        inside = lo_a <= value <= hi_a
        print(f"n={n} N={N} terms={M}: L'(E,1) = {mp.nstr(value, 12)} +- {mp.nstr(tail, 3)} (tail bound); "
              f"PARI ellL1 = {L1:.10f}; author's interval [{lo_a:.9f}, {hi_a:.9f}] contains it: {inside}; "
              f"positive with margin: {value - tail > 0}", flush=True)
