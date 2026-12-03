"""Exact square remainders and independent mod-2 divisor characters."""
from fractions import Fraction
from itertools import combinations
from math import isqrt


B, C = 24010, 91
QUADRATICS = [(-21, -14), (-17, 28)]  # z^2 + m*z + n


def square_root(n):
    if n < 0:
        return None
    h = isqrt(n)
    return h if h * h == n else None


def certificate(m, n):
    # z^3 = a*z+b and z^6+B*z^3+C^2 = r*z+s.
    a, b = m*m-n, m*n
    r = 2*a*b-m*a*a+B*a
    s = b*b-n*a*a+B*b+C*C
    norm = square_root(s*s-m*r*s+n*r*r)
    assert norm is not None
    for d in (norm, -norm):
        trace = square_root(2*s-m*r+2*d)
        if trace:
            u, v = Fraction(r, trace), Fraction(s+d, trace)
            assert (2*u*v-m*u*u, v*v-n*u*u) == (r, s)
            return u, v
    raise AssertionError("no square remainder")


def main():
    z = Fraction(5, 3)
    f = z**6+B*z**3+C*C
    assert square_root(f.numerator) is not None and square_root(f.denominator) is not None
    for m, n in QUADRATICS:
        print((m, n), "square root coefficients", certificate(m, n))
    span = {0}
    for p in range(5, 2000):
        if any(p % v == 0 for v in range(2, isqrt(p)+1)) or (C*(B*B-4*C*C)) % p == 0:
            continue
        roots = [i for i in range(p) if (i**6+B*i**3+C*C) % p == 0]
        for a, b in combinations(roots, 2):
            values = [(3*a-5)*(3*b-5)]
            values.extend((a*a+m*a+n)*(b*b+m*b+n) for m, n in QUADRATICS)
            if any(v % p == 0 for v in values):
                continue
            row = [int(pow(v, (p-1)//2, p) != 1) for v in values]
            bits = sum(c << i for i, c in enumerate(row))
            if bits not in span:
                print("p, alpha, beta, row", p, a, b, row)
                span |= {bits ^ v for v in span}
                if len(span) == 8:
                    return
    raise AssertionError("missing independent rows")


if __name__ == "__main__":
    main()
