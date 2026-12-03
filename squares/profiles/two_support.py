#!/usr/bin/env python3
"""Exact two-support profile curves, genus certificates and bounded searches."""

import argparse
import csv
from fractions import Fraction
from functools import lru_cache
import gzip
from math import gcd, isqrt
from pathlib import Path

from cypari2 import Pari
from flint import fmpz_poly, nmod_poly

HERE = Path(__file__).resolve().parent
PARI = Pari()
PARI.default("nbthreads", 1)
GENUS_PRIMES = (65537, 65539, 65543, 65551)
SEARCH_PRIMES = (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53,
                 59, 61, 73, 79, 97, 103, 127, 149, 167, 197, 229,
                 307, 379, 541)


def profiles():
    with gzip.open(HERE/"residual-74.csv.gz", "rt", encoding="ascii") as file:
        for record in csv.DictReader(file):
            q = tuple(int(record[key]) for key in ("left", "middle", "right"))
            if q.count(0) == 1:
                yield q, record


def curve(q):
    """Return n_a,n_b and the affine weights of the missing middle.

    Coefficient a is at the first occupied position and b at the second.
    The indices of the actual multiples are therefore b and a.
    """
    occupied = [(i, u) for i, u in enumerate(q) if u]
    (i, a), (_, b) = occupied
    missing = q.index(0)
    if missing == 1:
        weights = (1, 1, 2)
    elif i == 1:
        weights = (2, -1, 1)
    else:
        weights = (-1, 2, 1)
    return b, a, *weights


@lru_cache(maxsize=12)
def elliptic(p):
    return PARI.ellinit([PARI.Mod(-1, p), PARI.Mod(0, p)] if p else [-1, 0])


@lru_cache(maxsize=64)
def xmap(n, p):
    """x(nR)=A_n(d)/B_n(d), R=(1,sqrt(1-d^2)) on E_d."""
    P, Q = elliptic(p).ellxn(n)
    if p:
        F = nmod_poly([int(x.lift()) for x in P.Vec()], p)
        coefficients = [0]*(n*n-1-int(Q.poldegree()))
        coefficients.extend(int(x.lift()) for x in Q.Vec())
        G = nmod_poly(coefficients, p)
        assert G.degree() == n*n-1
        if n % p:
            assert F.degree() == n*n-1
        return F, G
    result = tuple(fmpz_poly([int(x) for x in f.Vec()]) for f in (P, Q))
    assert all(f.degree() == n*n-1 for f in result)
    return result


def radicands(q, p):
    a, b, u, v, w = curve(q)
    A, B = xmap(a, p)
    C, E = xmap(b, p)
    d = nmod_poly([0, 1], p) if p else fmpz_poly([0, 1])
    F = u*A*E+v*C*B
    D = w*B*E
    return F-d*D, F, F+d*D, D


def squarefree_genus(q, p):
    a, b, *_ = curve(q)
    m = a*a+b*b-2
    low, middle, high, den = radicands(q, p)
    if (low.degree(), middle.degree(), high.degree(), den.degree()) != (m+1, m, m+1, m):
        return None
    if any(f.gcd(f.derivative()).degree() for f in (low, middle, high)):
        return None
    if any(f.gcd(den).degree() for f in (low, middle, high)):
        return None
    if not middle(0) or not den(1) or not den(-1):
        return None
    if low(1) or high(-1) or not (low(-1) and high(1) and middle(1) and middle(-1)):
        return None
    return 24*m-7


def odd_part(poly):
    ans = fmpz_poly([1])
    for f, m in poly.factor_squarefree()[1]:
        if m % 2:
            ans *= f
    return ans


def exact_genus(q):
    """Build the branch locus by direct chord addition over Q(d)."""
    a, b, u, v, w = curve(q)
    parameter = PARI("d")
    y_squared = 1-parameter**2

    def direct_x(index):
        # y = y(R)*relative_y, so all arithmetic is in Q(d).
        x, relative_y = PARI(1), PARI(1)
        for i in range(1, index):
            if i == 1:
                slope_over_y = (3-parameter**2)/(2*y_squared)
            else:
                slope_over_y = (relative_y-1)/(x-1)
            new_x = y_squared*slope_over_y**2-x-1
            relative_y = slope_over_y*(x-new_x)-relative_y
            x = new_x
        return x

    centre = (u*direct_x(a)+v*direct_x(b))/w
    den = fmpz_poly([int(c) for c in centre.denominator().Vec()[::-1]])
    middle = fmpz_poly([int(c) for c in centre.numerator().Vec()[::-1]])
    d = fmpz_poly([0, 1])
    low, high = middle-d*den, middle+d*den
    assert all(f.gcd(den).degree() == 0 for f in (low, middle, high))
    branch = [odd_part(f) for f in (low, middle, high)]
    for i, f in enumerate(branch):
        rest = fmpz_poly([-1, 0, 1])
        for j, g in enumerate(branch):
            if i != j:
                rest *= g
        assert f.degree() > f.gcd(rest).degree()
    factors = (1-d, 1+d, *branch)
    union = fmpz_poly([1])
    for f in factors:
        union = union*f//union.gcd(f)
    infinity = any((f.degree()-den.degree()) % 2 for f in (low, middle, high))
    assert infinity  # also follows from the pole of 1+d
    return (union.degree()+1)*8-31


def digits_lower_bound(A, n):
    """Return the largest k with 10**k <= floor((A**(n*n)/4)**(1/4))+1."""
    floor = isqrt(isqrt(A**(n*n)//4))+1
    k = (floor.bit_length()-1)*30103//100000
    while 10**(k+1) <= floor:
        k += 1
    while 10**k > floor:
        k -= 1
    return k


def signed_words(q):
    first, second = [j for j in range(3) if q[j]]
    mirrored = list(q)
    mirrored[second] = -mirrored[second]
    return " ".join(map(str, q)), " ".join(map(str, mirrored))


def boundary_middle(q):
    a, b, u, v, w = curve(q)
    return (Fraction(u, a*a)+Fraction(v, b*b))/w


def curve_csv(rows):
    fields = ("left", "middle", "right", "orientation_same_sign", "orientation_opposite_sign",
              "norm", "leftmost_multiple", "rightmost_multiple", "weight_leftmost",
              "weight_rightmost", "weight_den", "old_centre_floor", "height_A",
              "new_floor_power_10", "boundary_Z", "everywhere_local_boundary",
              "alternate_boundary_Z", "alternate_boundary_square",
              "genus", "genus_certificate_prime")
    with (HERE/"two-support-74.csv").open("w", encoding="ascii", newline="") as file:
        output = csv.writer(file, lineterminator="\n")
        output.writerow(fields)
        for q, record, genus, prime in rows:
            n, A = max(q), int(record["height_A"])
            k = digits_lower_bound(A, n)
            assert k >= len(record["centre_floor"])-1
            for placement in (q, q[::-1]):
                a, b, u, v, w = curve(placement)
                alternate = Fraction(u*a*a+v*b*b, w)
                output.writerow((*placement, *signed_words(placement), n, *curve(placement),
                                 record["centre_floor"], A, k, str(boundary_middle(placement)),
                                 int(square(boundary_middle(placement))),
                                 str(alternate), int(square(alternate)),
                                 "" if genus is None else genus, "" if prime is None else prime))


def generator(t):
    C = (1-t*t)/(1+t*t)
    U = 2*t/(1+t*t)
    d = 2*C*U
    return d, (Fraction(1), (C-U)*(C+U))


def add(d, P, Q):
    if P is None or Q is None:
        return Q if P is None else P
    x, y = P
    X, Y = Q
    if x == X and y+Y == 0:
        return None
    slope = (3*x*x-d*d)/(2*y) if x == X else (Y-y)/(X-x)
    u = slope*slope-x-X
    return u, slope*(x-u)-y


def multiple(d, P, n):
    result = None
    while n:
        if n & 1:
            result = add(d, result, P)
        n //= 2
        if n:
            P = add(d, P, P)
    return result


def square(q):
    return q >= 0 and isqrt(q.numerator)**2 == q.numerator and isqrt(q.denominator)**2 == q.denominator


def midpoints(q, left, right, missing):
    occupied = [i for i in range(3) if q[i]]
    row = [missing]*3
    row[occupied[0]], row[occupied[1]] = left, right
    assert row[0]+row[2] == 2*row[1]
    return row


def exact_value(q, t, audit=False):
    a, b, u, v, w = curve(q)
    d, P = generator(t)
    assert P[1]**2 == 1-d*d and square(1-d) and square(1+d)
    if not d or abs(d) == 1:
        return "singular"
    points = multiple(d, P, a), multiple(d, P, b)
    if any(Q is None or Q[1] == 0 for Q in points):
        return "torsion"
    x, y = [Q[0] for Q in points]
    if audit:
        for n, value in ((a, x), (b, y)):
            F, G = xmap(n, 0)
            assert value*eval_exact(G, d) == eval_exact(F, d)
        assert all(square(X+j*d) for X in (x, y) for j in (-1, 0, 1))
    Z = (u*x+v*y)/w
    if not all(square(Z+j*d) for j in (-1, 0, 1)):
        return "no square lift"
    cells = [X+j*d for X in midpoints(q, x, y, Z) for j in (-1, 0, 1)]
    if not all(c > 0 for c in cells) or len(set(cells)) != 9:
        return "degenerate lift"
    return "physical lift"


def eval_exact(f, x):
    result = Fraction(0)
    for c in reversed(f.coeffs()):
        result = result*x+int(c)
    return result


def mask(q, p):
    a, b, *_ = curve(q)
    assert a % p and b % p
    low, middle, high, den = radicands(q, p)
    squares = {i*i % p for i in range(p)}
    ds = [d for d in range(p) if not den(d) or
          all(int(f(d))*pow(int(den(d)), -1, p) % p in squares
              for f in (low, middle, high))]
    good = set(ds)
    answer = []
    for t in range(p):
        k = (1+t*t)**2 % p
        d = 4*t*(1-t*t)*pow(k, -1, p) % p if k else None
        answer.append(d is None or d in good)
    return answer


def parameters(height):
    return [(u, v) for v in range(1, height+1) for u in range(-height, height+1)
            if gcd(u, v) == 1 and u not in (0, v, -v)]


def exact_small_audit(q, height=6):
    """Brute exact check without the modular search in the audit box."""
    from collections import Counter

    return Counter(exact_value(q, Fraction(u, v), audit=True) for u, v in parameters(height))


def bounded_search(q, height):
    from collections import Counter

    inputs = parameters(height)
    alive = inputs
    a, b, u, v, w = curve(q)
    for p in SEARCH_PRIMES:
        if a % p and b % p:
            ok = mask(q, p)
            inv = [0]+[pow(i, -1, p) for i in range(1, p)]
            alive = [(r, s) for r, s in alive if s % p == 0 or ok[r*inv[s % p] % p]]
    result = Counter()
    for r, s in alive:
        outcome = exact_value(q, Fraction(r, s))
        result[outcome] += 1
        if outcome != "no square lift":
            print("  exact", r, s, outcome)
    boundary = boundary_middle(q)
    return (len(inputs), len(alive), dict(result), boundary,
            ("0, ±1, infinity" if square(boundary) else "none"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--height", type=int, default=64)
    parser.add_argument("--limit", type=int)
    args = parser.parse_args()
    pairs = list(profiles())
    assert all(all(p % i for i in range(2, isqrt(p)+1)) for p in GENUS_PRIMES+SEARCH_PRIMES)
    assert all(all(n % 2 and n % 3 for n in q if n) for q, _ in pairs)
    rows = []
    for q, record in pairs[:args.limit]:
        genus, cert = None, None
        for p in GENUS_PRIMES:
            genus = squarefree_genus(q, p)
            if genus is not None:
                cert = p
                break
        if genus is None and len(rows) < 10:
            genus = exact_genus(q)
        rows.append((q, record, genus, cert))
    if args.limit is None:
        curve_csv(rows)
    print("Canonical profiles", len(rows), "genus certified", sum(g is not None for _, _, g, _ in rows))
    for q, _, g, p in rows[:10]:
        print(q, "curve", curve(q), "genus", g, "prime", p,
              "search", bounded_search(q, args.height), flush=True)
    for q, _, g, _ in rows[:3]:
        assert exact_genus(q) == g
        sample = exact_small_audit(q)
        result = bounded_search(q, 6)[2]
        assert all(sample[key] == result.get(key, 0) for key in sample if key != "no square lift")
        print("Independent sample", q, "exact genus", g, "brute", dict(sample))
    print("Square boundary middles:", [q for q, *_ in rows if square(boundary_middle(q))])
    print("Unresolved genera:", [q for q, _, g, _ in rows if g is None])


if __name__ == "__main__":
    main()
