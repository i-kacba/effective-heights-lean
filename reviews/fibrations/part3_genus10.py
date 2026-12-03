"""Referee's independent check of PART3 section 2 (rank of the last genus-ten Jacobian >= 11).

Stock Python.  For the genus-two factor Y^2 = z^6 + B z^3 + C^2, (B, C) = (24010, 91):
  * the scaled equation is derived from PART2's factor with c = -999 (z -> 2z);
  * the Mumford pairs (g, Y_g) are re-solved here (square root of f modulo g) and checked exactly;
  * the 2-torsion characters (z - alpha)/(z - beta) are evaluated at many primes (the author
    used 5 and 79); the F_2-rank of the three classes is computed from all of them;
  * #J(F_p) is computed from point counts over F_p and F_{p^2}; the gcd over good primes is odd.
Usage: python3 -B part3_genus10.py
"""
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt

B, C = 24010, 91


def f(z):
    return z ** 6 + B * z ** 3 + C * C


def is_prime(n):
    return n > 1 and all(n % q for q in range(2, isqrt(n) + 1))


def polmod(a, g):
    """Remainder of polynomial a (ascending coeffs, Fractions) modulo monic quadratic g."""
    a = list(a)
    for i in range(len(a) - 1, 1, -1):
        c = a[i]
        if c:
            a[i] = 0
            a[i - 1] -= c * g[1]
            a[i - 2] -= c * g[0]
    return a[:2]


def mumford(m, n):
    """Find linear Y_g = u z + v with Y_g^2 = f mod g, g = z^2 + m z + n (exact rationals)."""
    g = [Fraction(n), Fraction(m)]
    F = [Fraction(C * C), 0, 0, Fraction(B), 0, 0, Fraction(1)]
    r, s = polmod(F, g)[1], polmod(F, g)[0]          # f = r z + s mod g
    # (u z + v)^2 = u^2 z^2 + 2uv z + v^2 = (2uv - m u^2) z + (v^2 - n u^2)
    # brute force over the norm equation solved in the author's script is replaced by
    # a search for rational u with v determined: v^2 - n u^2 = s and 2uv - m u^2 = r
    for den in range(1, 50):
        for num in range(-20000, 20001):
            u = Fraction(num, den)
            if not u:
                continue
            v = (r + m * u * u) / (2 * u)
            if v * v - n * u * u == s:
                return u, v
    return None


def legendre(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)


def count_curve(p):
    """#C(F_p), #C(F_{p^2}) for Y^2 = f(z) (two points at infinity, leading coeff 1)."""
    n1 = 2 + sum(1 + legendre(f(z), p) for z in range(p))
    # F_{p^2} = F_p[i]/(i^2 - r) with r a non-residue
    r = next(x for x in range(2, p) if legendre(x, p) == -1)
    def mul(a, b):
        return ((a[0] * b[0] + r * a[1] * b[1]) % p, (a[0] * b[1] + a[1] * b[0]) % p)
    def pw(a, e):
        out = (1, 0)
        while e:
            if e & 1:
                out = mul(out, a)
            a = mul(a, a)
            e >>= 1
        return out
    q = p * p
    n2 = 2
    for x0 in range(p):
        for x1 in range(p):
            z = (x0, x1)
            z3 = mul(mul(z, z), z)
            val = mul(z3, z3)
            val = ((val[0] + B * z3[0] + C * C) % p, (val[1] + B * z3[1]) % p)
            if val == (0, 0):
                n2 += 1
            else:
                n2 += 2 if pw(val, (q - 1) // 2) == (1, 0) else 0
    return n1, n2


def main():
    # PART2 factor for S = {-999, 46657, 47385}, distinguished c = -999: a, b = 46657, 47385
    a, b, c = 46657, 47385, -999
    B0, C0sq = 2 * (a + b - 2 * c), (a - b) ** 2
    assert (B0 * 8 // 64, C0sq // 64) == (B, C * C) and B0 * 8 % 64 == 0 and C0sq % 64 == 0
    print("scaled factor: Y^2 = z^6 + %d z^3 + %d^2 (from PART2 with z -> 2z, Y -> 8Y)" % (B, C))
    z0 = Fraction(5, 3)
    val = f(z0)
    assert isqrt(val.numerator) ** 2 == val.numerator and isqrt(val.denominator) ** 2 == val.denominator
    divisors = []
    for m, n in [(-21, -14), (-17, 28)]:
        uv = mumford(m, n)
        assert uv is not None, (m, n)
        print("g = z^2 %+d z %+d: Y_g = %s z + %s" % (m, n, uv[0], uv[1]))
        divisors.append((m, n))
    # characters at many good odd primes
    rows = []
    disc_bad = 3 * C * (B * B - 4 * C * C)
    for p in range(5, 400):
        if not is_prime(p) or disc_bad % p == 0:
            continue
        roots = [t for t in range(p) if f(t) % p == 0]
        for al, be in combinations(roots, 2):
            vals = [(3 * al - 5) * (3 * be - 5)]
            vals += [(al * al + m * al + n) * (be * be + m * be + n) for m, n in divisors]
            if any(v % p == 0 for v in vals):
                continue
            rows.append(tuple(int(legendre(v, p) == -1) for v in vals))
    basis = []
    for r in rows:
        r = list(r)
        for bv in basis:
            piv = bv.index(1)
            if r[piv]:
                r = [x ^ y for x, y in zip(r, bv)]
        if any(r):
            basis.append(r)
    print("character rows from %d (prime, root pair) choices; F2-rank %d" % (len(rows), len(basis)))
    assert len(basis) == 3
    # torsion: gcd of #J(F_p) = (N1^2 + N2)/2 - p over good primes
    g = 0
    for p in range(5, 60):
        if not is_prime(p) or disc_bad % p == 0:
            continue
        n1, n2 = count_curve(p)
        g = gcd(g, (n1 * n1 + n2) // 2 - p)
    print("gcd of #J(F_p), good primes 5..59:", g)
    assert g % 2 == 1
    print("rank J(C_S)(Q) >= 1+1+2+2 (elliptic) + 3 + 1 + 1 (genus two) = 11")


if __name__ == "__main__":
    main()
