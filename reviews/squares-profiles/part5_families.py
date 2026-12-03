#!/usr/bin/env python3
"""Referee: PART5 §3 and the profile update, written independently of chabauty_survivor_table.py.

1. Local facts behind the forced twists W^2 = f(T)/f(0) for f = f13, f17:
   Eisenstein at f(0); residue roots of f(d^2) at every prime over 13, 17, 29 (both embeddings of i,
   including the conjugate of the Eisenstein prime); the dyadic class at d in 8Z_2 against the four
   candidate classes {1, i, f(0), i f(0)}.
2. Which endpoint profiles of norm <= 500 lie in the two families, from my own enumeration of the
   square-boundary endpoint pairs, compared with the rows the author marks as excluded in Part 5.
3. The counts 29 of 33 (norm <= 74) and 204 of 233 (norm <= 500), and that the new CSV changes
   nothing but those rows relative to Part 4's joined list.
python3 -B part5_families.py  (run from this folder)
"""
import csv
from collections import Counter
from math import gcd, isqrt

ROOT = "../../squares/profiles/"
FAILED = 0


def check(name, ok):
    global FAILED
    print(("OK   " if ok else "FAIL ") + name)
    if not ok:
        FAILED += 1


# Gaussian integers as pairs (x, y) = x + y i
def gmul(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def gdivides(p, u):
    """p | u in Z[i]."""
    n = p[0] ** 2 + p[1] ** 2
    q = gmul(u, (p[0], -p[1]))
    return q[0] % n == 0 and q[1] % n == 0


F13 = [(3, -2), (7, 4), (-11, -10), (1, 0)]            # constant term first
F17 = [(1, 4), (-20, -12), (-10, 28), (12, -20), (1, 0)]


def prime_factors(n):
    out, p = [], 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def roots_mod(coeffs, ell):
    """Residues d mod ell with f(d^2) = 0 at the prime (ell, i - r), for each square root r of -1."""
    out = {}
    for r in [x for x in range(ell) if (x * x + 1) % ell == 0]:
        cs = [(c[0] + r * c[1]) % ell for c in coeffs]
        out[r] = [d for d in range(ell) if sum(c * pow(d * d, j, ell) for j, c in enumerate(cs)) % ell == 0]
    return out


def unit_squares(mod):
    """Squares of Gaussian 2-adic units, reduced modulo mod."""
    return {((x * x - y * y) % mod, (2 * x * y) % mod) for x in range(mod) for y in range(mod) if (x + y) % 2}


def main():
    # ---------------------------------------------------------------- 1. local facts
    for name, f in (("f13", F13), ("f17", F17)):
        c0 = f[0]
        # Eisenstein: c0 a Gaussian prime (prime norm), dividing every non-leading coefficient, c0^2 not dividing c0
        n0 = c0[0] ** 2 + c0[1] ** 2
        check(f"{name}: monic, Eisenstein at its constant term {c0} (norm {n0}, a prime)",
              f[-1] == (1, 0) and all(gdivides(c0, c) for c in f[1:-1]) and prime_factors(n0) == [n0])
    print("     residue roots of f(d^2) at the primes over ell (r = image of i; d mod ell):")
    for name, f, ells in (("f13", F13, (13, 17, 29)), ("f17", F17, (13, 17, 29))):
        for ell in ells:
            print(f"       {name}, ell = {ell}: {roots_mod(f, ell)}")
    r13, r17 = roots_mod(F13, 17), roots_mod(F13, 29)
    check("f13(d^2) has no residue root at either prime over 17 or over 29 (PART5 §3 table)",
          all(not v for v in r13.values()) and all(not v for v in r17.values()))
    check("f17(d^2) has no residue root at either prime over 13 (PART5 §3 table)",
          all(not v for v in roots_mod(F17, 13).values()))
    # conjugate of the Eisenstein prime: 3+2i is (13, i - 5), 1-4i is (17, i - 13)
    c13, c17 = roots_mod(F13, 13)[5], roots_mod(F17, 17)[13]
    print(f"     at the conjugate prime 3+2i, f13(d^2) has residue roots d = {c13}; at 1-4i, f17(d^2) has d = {c17}")
    # dyadic class
    sq = unit_squares(64)
    for name, f in (("f13", F13), ("f17", F17)):
        c0 = f[0]
        # f(d^2) = c0 mod 64 for d in 8Z_2, since every other term carries d^2 = 0 mod 64
        n0 = c0[0] ** 2 + c0[1] ** 2
        inv = (pow(n0, -1, 64) * c0[0] % 64, pow(n0, -1, 64) * -c0[1] % 64)   # 1/c0 mod 64
        res = {}
        for kname, kappa_inv in (("1", (1, 0)), ("i", (0, -1)), ("f(0)", inv), ("i f(0)", gmul((0, -1), inv))):
            v = gmul(c0, kappa_inv)
            res[kname] = (v[0] % 64, v[1] % 64) in sq
        check(f"{name}: at 1+i the value f(d^2) (d in 8Z_2) is a square times kappa only for kappa = f(0) "
              f"among the Gaussian classes 1, i, f(0), i f(0) (square test mod 64: {res})",
              res == {"1": False, "i": False, "f(0)": True, "i f(0)": False})

    # ---------------------------------------------------------------- 2. the families through norm 500
    pairs = []
    for b in range(3, 501, 2):
        for a in range(1, b, 2):
            if gcd(a, b) == 1:
                s = (a * a + b * b) // 2
                c = isqrt(s)
                if c * c == s:
                    pairs.append((a, b, c))

    def in13(c):
        return c % 13 == 0 and set(prime_factors(c)) <= {13, 17, 29}

    def in17(c):
        return set(prime_factors(c)) == {17}

    fam = {(a, b): c for a, b, c in pairs if in13(c) or in17(c)}
    print(f"     square-boundary endpoint pairs of norm <= 500: {len(pairs)}; in the two families: "
          + ", ".join(f"({a},0,{b}) c={c}={'*'.join(map(str, prime_factors(c)))}" for (a, b), c in sorted(fam.items(), key=lambda t: t[0][1])))
    # c divisible by 13 or 17 outside the families (not claimed)
    other = [(a, b, c) for a, b, c in pairs if (c % 13 == 0 or c % 17 == 0) and (a, b) not in fam]
    print("     pairs with 13 | c or 17 | c outside the families (not claimed by PART5): "
          + ", ".join(f"({a},0,{b}) c={c}" for a, b, c in other))
    with open(ROOT + "chabauty-survivors-500.csv") as fh:
        rows = list(csv.DictReader(fh))
    with open(ROOT + "second-descent-500.csv") as fh:
        old = list(csv.DictReader(fh))
    p5 = {(int(r["a"]), int(r["b"])) for r in rows if r["chabauty_status"] == "excluded at every height in Part 5"}
    check(f"the {len(p5)} rows marked excluded in Part 5 are exactly the family members (none excluded in Part 4)",
          p5 == set(fam) and len(p5) == 8
          and all(r["verdict"] == "retained by this descent" for r in rows if (int(r["a"]), int(r["b"])) in p5)
          and all(r["placement"] == "endpoints" for r in rows if r["chabauty_status"] == "excluded at every height in Part 5"))
    agree, seen = True, 0
    for r in rows:
        k = (int(r["a"]), int(r["b"]))
        if r["placement"] == "endpoints" and k in fam:
            seen += 1
            c = fam[k]
            need = str(13 if c % 13 == 0 else 17)
            extra = " ".join(str(p) for p in prime_factors(c) if str(p) != need)
            agree = agree and r["factor_norm"] == need and r["extra_primes_checked"] == extra
    check(f"CSV factor norm and extra primes agree with the factorisation of c on all {seen} endpoint rows", agree and seen == 8)

    # ---------------------------------------------------------------- 3. counts
    key = lambda r: (r["profile"], r["placement"])
    same = [key(r) for r in rows] == [key(r) for r in old] and all(
        {k: r[k] for k in old[0]} == o for r, o in zip(rows, old))
    check(f"the new CSV keeps all {len(old)} rows and every Part 4 column of second-descent-500.csv unchanged", same)
    st = Counter((r["chabauty_status"]) for r in rows)
    st74 = Counter((r["chabauty_status"]) for r in rows if int(r["norm"]) <= 74)
    cons = all((r["chabauty_status"] == "excluded in Part 4") == (r["verdict"] == "excluded at every height") for r in rows)
    print(f"     norm <= 500: {dict(st)}; norm <= 74: {dict(st74)}")
    check("statuses consistent with Part 4 verdicts; remaining 204 of 233 (500) and 29 of 33 (74); 212 - 8 = 204, 31 - 2 = 29",
          cons and len(rows) == 233 and st["remaining after these descents"] == 204
          and sum(st74.values()) == 33 and st74["remaining after these descents"] == 29
          and st74["excluded at every height in Part 5"] == 2)
    print("part5_families.py: all checks passed" if not FAILED else f"part5_families.py: {FAILED} FAILURES")


if __name__ == "__main__":
    main()
