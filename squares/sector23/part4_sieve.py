"""Flagship signed-column residue test using the differential Kummer addition law."""
import argparse
from math import isqrt


def primes(limit):
    return [p for p in range(3, limit+1, 2) if all(p % i for i in range(3, isqrt(p)+1, 2))]


def double(P, p):
    a, b = P
    return (a*a+b*b)**2 % p, 4*a*b*(a*a-b*b) % p


def adjacent_multiples(m, x, p, xinv):
    """Normalized (phi_n, psi_n^2) at x for n=m and m+1."""
    P, Q = (1, 0), (x, 1)
    for digit in bin(m)[2:]:
        a, b = P
        c, e = Q
        mixed = (a*c+b*e)**2*xinv % p, (a*e-b*c)**2 % p
        P, Q = (double(P,p), mixed) if digit == '0' else (mixed, double(Q,p))
    return P, Q


class Place:
    def __init__(self, p):
        self.p = p
        self.squares = {t*t % p for t in range((p+1)//2)}
        self.roots = [t for t in range(p) if t*t % p == 2]
        self.reverse = bool(self.roots) or p-1 in self.squares
        self.discs = []
        # Reflection exchanges the two shifted columns.
        for d in range(2, (p+1)//2):
            if (1+d) % p in self.squares and (1-d) % p in self.squares:
                x = pow(d, -1, p)
                inv = [pow(x-h, -1, p) for h in (-1,0,1)]
                self.discs.append((d, x, inv))

    def pair(self, u, v, sign):
        p = self.p
        return (2*v*v-u*u) % p in self.squares and all(
            (u+t*v)*sign*(1+t) % p in self.squares for t in self.roots)

    def generic(self, q, chart):
        d, x, inv = chart
        p = self.p
        (a,b), (c,e) = adjacent_multiples(q//2, x, p, d)
        den = (a*e-b*c) % p
        return [((a-h*b)*(c-h*e)-(3*h*h-1)*b*e)*i % p
                for h,i in zip((-1,0,1),inv)], den

    def witness(self, q):
        sign = 1 if q % 4 == 1 else -1
        if self.pair(1,q,sign):
            return 0
        if self.reverse and self.pair(q,1,1):
            return 1 if self.roots else "infinity"
        for chart in self.discs:
            nums, den = self.generic(q,chart)
            if all(self.pair(u,den,sign) for u in nums):
                return chart[0]
        return None


def sieve(limit, prime_limit, verbose=False):
    live = list(range(3, limit+1, 2))
    first = {}
    for p in primes(prime_limit):
        place = Place(p)
        kept = []
        for q in live:
            if place.witness(q) is None:
                first[q] = p
            else:
                kept.append(q)
        live = kept
        if verbose and p in (7,31,151,307,499,997,1999,4999,9973):
            print(p, len(live), live[:25], flush=True)
    return live, first


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--norm", type=int, default=10000)
    parser.add_argument("--primes", type=int, default=5000)
    args = parser.parse_args()
    live, first = sieve(args.norm,args.primes,True)
    print("Non-Pell survivors:", [q for q in live if isqrt(2*q*q-1)**2 != 2*q*q-1])
