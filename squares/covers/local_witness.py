"""Exact rational and valuation certificates for local points on the odd covers."""

from fractions import Fraction
from itertools import product
from math import gcd, isqrt
from resource import RUSAGE_SELF, getrusage
from time import monotonic

D = 6
H = Fraction(12), Fraction(36)


def add(P, Q):
    if P is None or Q is None:
        return Q if P is None else P
    x, y = P
    u, v = Q
    if x == u:
        if y == -v:
            return None
        slope = (3*x*x-D*D)/(2*y)
    else:
        slope = (v-y)/(u-x)
    first = slope*slope-x-u
    return first, slope*(x-first)-y


def multiple(n, P):
    result = None
    while n:
        if n % 2:
            result = add(result, P)
        n //= 2
        if n:
            P = add(P, P)
    return result


def normalized_rows(ell):
    rows = {tuple([0]*i+[1]+list(tail)) for i in range(3)
            for tail in product(range(ell), repeat=2-i)}
    from_full_orbits = set()
    for vec in product(range(ell), repeat=3):
        if any(vec):
            from_full_orbits.add(min(tuple(u*v % ell for v in vec) for u in range(1, ell)))
    assert rows == from_full_orbits
    return rows


def valuation(x, p):
    def order(n):
        exponent = 0
        while n % p == 0:
            n //= p
            exponent += 1
        return exponent
    return order(x.numerator)-order(x.denominator)


def square_root(q):
    u, v = isqrt(q.numerator), isqrt(q.denominator)
    z = Fraction(u, v)
    assert z*z == q
    return z


def frobenius_checks():
    # The trace certificates determine the Cartan image for these primes.
    for p, expected in ((5,8),(37,40)):
        brute = 1+sum((y*y-x**3+x) % p == 0 for x,y in product(range(p),repeat=2))
        nonzero_squares = {y*y % p for y in range(1,p)}
        counts = 1+sum(1 if r == 0 else 2 if r in nonzero_squares else 0
                       for r in ((x**3-x) % p for x in range(p)))
        assert brute == counts == expected and p+1-counts == -2

    for ell in (3,7):
        assert all((u*u+2*u+5) % ell for u in range(ell))

        def multiply(left, right):
            a,b = left
            c,d = right
            return (a*c-5*b*d) % ell, (a*d+b*c-2*b*d) % ell

        seen = set()
        power = (1,0)
        while power not in seen:
            seen.add(power)
            power = multiply(power,(0,1))
        assert power == (1,0) and len(seen) == ell*ell-1
    assert {u for u in range(5) if (u*u+2*u+37) % 5 == 0} == {1,2}
    print("full Cartan witnesses: Frob 5 at ell=3,7; Frob 37 and its conjugate at ell=5")


def main():
    before = monotonic()
    frobenius_checks()
    primes = [p for p in range(2, 98) if all(p % d for d in range(2, isqrt(p)+1))]
    good_counts = [1+sum((y*y-x*x*x+D*D*x) % p == 0
                         for x,y in product(range(p), repeat=2)) for p in (5,7,11)]
    assert gcd(*good_counts) == 4
    for ell in (3,5,7):
        rows = normalized_rows(ell)
        admissible = rows
        if ell == 3:
            admissible = {a for a in rows if sum(bool(c) for c in a) >= 2}
            direct = {a for a in rows if any(sum(c*e for c,e in zip(a, signs)) % 3 == 0
                                             for signs in product((-1,1), repeat=3))}
            assert admissible == direct
        R = multiple(2, H)
        P = multiple(ell, R)
        assert P == multiple(2, multiple(ell, H))
        m, ordinate = P
        roots = [square_root(m+j*D) for j in (-1,0,1)]
        assert roots[0]*roots[1]*roots[2] == abs(ordinate)
        assert m>D

        largest_N = 0
        for p in primes:
            val = lambda x: valuation(x, p)
            n = 4+2*max(abs(val(x)) for x in [*roots, m, ordinate])
            root_differences = [n-2*val(x)-val(Fraction(2)) for x in roots]
            assert min(root_differences) >= 3
            depth = n-val(2*ordinate)
            assert depth >= 3 and 2*depth > -val(m) and 3*depth > -val(ordinate)
            if p in (2,3):
                # Relative to the center root, all three roots are units.
                assert all(val(x) == val(roots[1]) for x in roots)
                assert val(Fraction(D)/m) >= (3 if p == 2 else 1)
                assert n-val(m) >= (3 if p == 2 else 1)
            largest_N = max(largest_N, n)
        print(f"ell={ell}: {len(rows)} classes, {len(admissible)} relation classes; "
              f"{len(primes)} primes, max perturbation exponent {largest_N}")
        print(f"  x([2*ell]H) = {m}")

    print(f"elapsed {monotonic()-before:.3f}s, peak RSS {getrusage(RUSAGE_SELF).ru_maxrss} KiB")


if __name__ == "__main__":
    main()
