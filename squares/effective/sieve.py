#!/usr/bin/env python3
"""Exact finite-place sieve for two primitive axis relations."""

from argparse import ArgumentParser
from functools import lru_cache
from itertools import permutations, product
from math import gcd, isqrt

INDICES = (-1, 0, 1)
SIGNS = tuple(product((-1, 1), repeat=2))
CERTIFICATE_PRIMES = (
    5, 7, 11, 13, 19, 23, 29, 31, 37, 43, 47, 53, 59, 61, 67, 71, 79, 83,
    101, 103, 107, 109, 127, 131, 139, 149, 151, 157, 163, 173, 179, 181, 191,
    197, 199, 211, 227, 229, 251, 269, 277, 283, 293, 307, 317, 331, 347, 367,
    373, 379, 389, 397, 419, 443, 467, 491, 499, 523, 547, 563, 571, 587,
)


def primes_through(limit):
    return (p for p in range(5,limit+1,2)
            if all(p % j != 0 for j in range(3,isqrt(p)+1,2)))


def signed(profile):
    a, b, c = profile
    return tuple((left*a, b, right*c) for left, right in SIGNS)


def profiles(bound):
    return [(a, b, c) for a in range(bound+1) for b in range(bound+1)
            for c in range(a, bound+1) if gcd(gcd(a, b), c) == 1
            and any(sum(q) % 4 == 0 for q in signed((a, b, c)))
            and any(sum(q) % 3 == 0 for q in signed((a, b, c)))]


def square_step_units(p):
    """Normalize a nonzero central square or a nonzero axis step."""
    squares = {i*i % p for i in range(p)}
    offsets = {a for a in range(p) if (1+a) % p in squares and (1-a) % p in squares}
    out = [(1,d,s) for d,s in product(sorted(offsets), repeat=2)
           if (d+s) % p in offsets and (d-s) % p in offsets]
    if p % 4 == 1:
        out.append((0,0,1))
        out.extend((0,1,s) for s in sorted(squares)
                   if all((i*s+j) % p in squares for i,j in product(INDICES,repeat=2)))
    return tuple(out)


@lru_cache(maxsize=None)
def squares_to_roots(modulus):
    result = {}
    for y in range(modulus):
        result.setdefault(y*y % modulus, []).append(y)
    return result


@lru_cache(maxsize=None)
def additive_pattern(d, s, modulus, root_modulus):
    roots = squares_to_roots(root_modulus)
    middles = [1+i*s for i in INDICES]
    ordinates = [roots[x*(x*x-d*d) % root_modulus][0] % modulus for x in middles]
    weights = tuple(-x*pow(y, -1, modulus) % modulus for x,y in zip(middles, ordinates))
    p = 2 if modulus % 2 == 0 else 3
    # Match the central sign at 2 modulo 4 and at 3 modulo 3.
    m0 = 4 if p == 2 else 3
    align = tuple(1 if (v-weights[1]) % m0 == 0 else -1 for v in weights)
    return tuple(a*w % modulus for a,w in zip(align, weights))


def valuation_lower(x, prime, modulus):
    if x == 0:
        x = modulus
    out = 0
    while x % prime == 0:
        x //= prime
        out += 1
    return out


def allowed_additive(profile, d, s, modulus, root_modulus):
    p = 2 if modulus % 2 == 0 else 3
    depth = valuation_lower(s, p, root_modulus)
    weights = additive_pattern(d,s,modulus,root_modulus)
    for coeff in signed(profile):
        total = sum(coeff)
        diff = coeff[2]-coeff[0]
        if sum(a*w for a,w in zip(coeff, weights)) % modulus != 0:
            continue
        if total == 0 and diff % p**max(0,depth-(2 if p==2 else 0)) != 0:
            continue
        if total != 0 and total % p**max(0,depth-(1 if p==2 else 0)) != 0:
            continue
        return True
    return False


def point_add(p, d, p1, p2):
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2 and (y1+y2) % p == 0:
        return None
    if x1 == x2:
        slope = (3*x1*x1-d*d)*pow(2*y1, -1, p) % p
    else:
        slope = (y2-y1)*pow(x2-x1, -1, p) % p
    x3 = (slope*slope-x1-x2) % p
    return (x3, (slope*(x1-x3)-y1) % p)


def points(p,d,s,m):
    sq = squares_to_roots(p)
    return tuple(((m+i*s) % p, sq[(m+i*s)*((m+i*s)**2-d*d) % p][0])
                 for i in INDICES)


@lru_cache(maxsize=None)
def possible_good_double_orders(p):
    roots = squares_to_roots(p)
    nonsquare = next(i for i in range(1,p) if i not in roots)
    return tuple((1+sum(len(roots.get(x*(x*x-d*d) % p,())) for x in range(p)))//4
                 for d in (1,nonsquare))


def modular_profile_test(p, d, s, bound, m=1):
    """Return a predicate on coefficient profiles, solving all ordinate signs."""
    pts = points(p,d,s,m)
    if d == 0:
        singular = [i for i,(x,y) in enumerate(pts) if x == 0]
        if singular:
            assert len(singular)==1
            i = singular[0]
            orders = possible_good_double_orders(p)
            return lambda q: q[i] % p == 0 or any(gcd(q[i],n)>1 for n in orders)
        weights = tuple(-x*pow(y, -1, p) % p for x,y in pts)
        if s == 0:
            return lambda q: any(sum(c) % p == 0 and (sum(c) != 0 or (c[2]-c[0]) % p == 0)
                                 for c in signed(q))
        return lambda q: any(sum(a*w for a,w in zip(c,weights)) % p == 0
                             for c in signed(q))
    @lru_cache(maxsize=None)
    def multiple(j,n):
        assert 0 <= n <= bound
        if n == 0:
            return None
        half = multiple(j,n//2)
        out = point_add(p,d,half,half)
        return point_add(p,d,out,pts[j]) if n % 2 else out
    if s == 0 and pts[1][1] != 0:
        # The three reductions have the same ordinate choice. In the zero-sum
        # orientation the first secant digit forces endpoint difference zero mod p.
        return lambda q: any(multiple(1,abs(sum(c))) is None
                             and (sum(c) != 0 or (c[2]-c[0]) % p == 0)
                             for c in signed(q))
    def test(q):
        for coeff in signed(q):
            items = [multiple(j,abs(a)) for j,a in enumerate(coeff)]
            for j,a in enumerate(coeff):
                if a<0 and items[j] is not None:
                    x,y = items[j]
                    items[j] = (x, -y % p)
            if point_add(p,d,point_add(p,d,*items[:2]),items[2]) is None:
                return True
        return False
    return test


def sieve(bound, verbose=True, prime_max=None):
    qs = [q for q in profiles(bound)
          if sorted(q) not in ([0,1,1], [1,1,2], [1,2,3])]
    mask_all = (1<<len(qs))-1
    surviving = [mask_all]*len(qs)
    tables = []
    for mod, root_mod, stride in ((64,128,8),(9,9,3)):
        options = ((1,d,s) for d,s in product(range(0,root_mod,stride),repeat=2))
        tables.append((str(mod), options, mod, root_mod, 0))
    primes = CERTIFICATE_PRIMES if prime_max is None else tuple(primes_through(prime_max))
    assert set(primes) <= set(primes_through(max(primes, default=5)))
    tables.extend((str(p), square_step_units(p), 0, 0, p) for p in primes)

    for label, coords, mod, root_mod, prime in tables:
        rows = [0]*len(qs)
        cache = {}
        eligible = [(i,q) for i,q in enumerate(qs) if surviving[i]]
        def mask(m,d,s):
            key = (m,d,s)
            if key not in cache:
                predicate = (modular_profile_test(prime,d,s,3*bound,m) if prime
                             else lambda q: allowed_additive(q,d,s,mod,root_mod))
                cache[key] = sum((1<<i) for i,q in eligible if predicate(q))
            return cache[key]
        for m,d,s in coords:
            left = mask(m,d,s)
            if not left:
                continue
            right = mask(m,s,d)
            while left:
                low = left & -left
                rows[low.bit_length()-1] |= right
                left ^= low
        surviving = [a & b for a,b in zip(surviving, rows)]
        count = sum(x.bit_count() for x in surviving)
        if verbose:
            print(label, count)
        if count == 0:
            return []

    pairs = set()
    for a,mask in zip(qs,surviving):
        while mask:
            low = mask & -mask
            b = qs[low.bit_length()-1]
            pairs.add(tuple(sorted((a,b))))
            mask ^= low
    return sorted(pairs)


def previous_relation_controls():
    # For 1 and 3, the line-contents argument gives the same relative
    # orientation at 2 and 3. Check all remaining signed patterns.
    for q in set(permutations((1,2,3))):
        i,j = q.index(1),q.index(3)
        for at3 in signed(q):
            total = sum(at3)
            if total % 3 or (total == 0 and (at3[-1]-at3[0]) % 3):
                continue
            for at2 in signed(q):
                if at2[i]*at2[j] == at3[i]*at3[j]:
                    assert sum(at2) % 4 != 0
    for mags in ((1,2,5),(3,4,5)):
        left = set(permutations(mags))
        for p in (19,3 if mags[0]==1 else 43):
            if p==3:
                left={q for q in left if any(allowed_additive(q,d,s,9,9)
                                             for d,s in product(range(0,9,3),repeat=2))}
            else:
                left={q for q in left if any(modular_profile_test(p,d,s,16,m)(q)
                                             for m,d,s in square_step_units(p))}
            print(mags, "one-axis placements after",p,sorted(left))
        assert not left


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("bound", type=int)
    parser.add_argument("--prime-max", type=int,
                        help="use all primes through this bound instead of the certificate prime list")
    args = parser.parse_args()
    previous_relation_controls()
    pairs = sieve(args.bound, prime_max=args.prime_max)
    print("Pair counts modulo axis exchange", len(pairs))
    print("Magnitude profiles among survivors", sorted({tuple(sorted(q)) for ab in pairs for q in ab}))
    if len(pairs) <= 100:
        for a,b in pairs:
            print(a,b)

