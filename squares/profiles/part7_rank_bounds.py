#!/usr/bin/env python3
"""Unconditional but coarse bounds on the five endpoint Jacobian ranks."""

from math import factorial, isqrt

# Each entry specifies the prime and a positive integer above Minkowski's
# bound for the degree 2e ray class field, e=(p-1)/4.
CASES = ((29, 133), (37, 1374), (41, 4814), (53, 274910), (61, 4970880))


def primes_up_to(n):
    prime = bytearray(b"\1") * (n + 1)
    prime[:2] = b"\0\0"
    for p in range(2, isqrt(n) + 1):
        if prime[p]:
            prime[p*p::p] = b"\0" * ((n-p*p)//p+1)
    return prime


def count_ideal_generators(p, limit, primes):
    degree = (p - 1) // 4
    i = next(r for r in range(p) if r*r % p == p-1)
    order = {}
    for value in range(1, p):
        f = 1
        power = pow(value, 4, p)
        while power != 1:
            power = power * pow(value, 4, p) % p
            f += 1
        assert degree % f == 0
        order[value] = f

    def ideals(base_norm, residue):
        f = order[residue % p]
        return degree // f if base_norm**f <= limit else 0

    # Omit primes over 2 and p, since their classes vanish in the S-class
    # group if they are in S. Count all primes above conjugate-p separately.
    conjugate_p = next(
        a+sign*b*i
        for a in range(1, isqrt(p)+1)
        for b in range(1, a)
        for sign in (-1, 1)
        if a*a+b*b == p and (a+sign*b*i) % p
    )
    count = ideals(p, conjugate_p)
    for ell in range(3, isqrt(limit)+1, 4):
        if primes[ell]:
            count += ideals(ell*ell, ell)
    for a in range(2, isqrt(limit)+1):
        for b in range(1+(a % 2), min(a-1, isqrt(limit-a*a))+1, 2):
            ell = a*a+b*b
            if ell != p and primes[ell]:
                count += ideals(ell, a+b*i) + ideals(ell, a-b*i)
    return degree // order[(1+i) % p], count


def main():
    primes = primes_up_to(CASES[-1][1])
    print("p e S_primes ClS_2_generators rank_upper")
    for p, limit in CASES:
        e = (p-1)//4
        # pi > 3.1415926; square the bound so all arithmetic is integral.
        assert (80000000**e * factorial(2*e))**2 * p**(e-1) < (
            limit * 31415926**e * (2*e)**(2*e)
        )**2
        s2, classes = count_ideal_generators(p, limit, primes)
        s = 1 + s2
        dim = e + s + classes
        upper = dim - 3 if e % 2 else dim + 2
        print(p, e, s, classes, upper)


if __name__ == "__main__":
    main()
