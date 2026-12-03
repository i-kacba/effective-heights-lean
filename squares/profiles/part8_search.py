#!/usr/bin/env python3
"""Find strictly liftable finite-field boards for the two norm-five profiles."""

import argparse
from collections import Counter
from functools import cache
from hashlib import sha256
from pathlib import Path
import sys

from flint import fmpz_mod_poly_ctx, nmod_poly

SQUARES = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SQUARES / "profile-curves"))
sys.path.insert(0, str(SQUARES / "effective"))

from curves import components
from part3_sextic import pari, sextic, terms

WORDS = ((2, 3, 5), (2, 5, 3))
POSITIONS = ((0, 2, 1), (0, 1, 2))
BOUND = 2_950_013


def prime_list(n):
    from math import isqrt

    sieve = bytearray(b"\1") * (n + 1)
    sieve[:2] = b"\0\0"
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            sieve[p*p::p] = b"\0" * ((n-p*p)//p + 1)
    return (p for p in range(2, n + 1) if sieve[p])


def square(value, p):
    return pow(value % p, (p-1)//2, p) == 1


def root(value, p):
    # The fast chart is used at p=3,5 mod 8.
    if p % 4 == 3:
        return pow(value, (p+1)//4, p)
    assert p % 8 == 5
    y = pow(value, (p+3)//8, p)
    return y if y*y % p == value else y*pow(2, (p-1)//4, p) % p


def add(a, b, p):
    if a is None:
        return b
    if b is None:
        return a
    x, y = a
    u, v = b
    if x == u and (y+v) % p == 0:
        return None
    if x == u:
        slope = (3*x*x-1) * pow(2*y, -1, p) % p
    else:
        slope = (v-y) * pow(u-x, -1, p) % p
    r = (slope*slope-x-u) % p
    return r, (slope*(x-r)-y) % p


def neg(a):
    x, y = a
    return x, -y


@cache
def sextic_columns(index):
    data = terms(sextic((-2, 1)[index]))
    return tuple(tuple(data.get((i, j), 0) for i in range(15)) for j in range(7))


def evaluate(coeffs, a, p):
    value = 0
    for coefficient in reversed(coeffs):
        value = (value*a+coefficient) % p
    return value


def signed_board(index, p, q, q2, q3, r):
    raw = add(r, q3, p), r, add(r, neg(q2), p)
    if None in raw:
        return None
    marks = tuple(raw[i] for i in POSITIONS[index])
    x, m, z = (r[0] for r in marks)
    if (x + z - 2*m) % p:
        return None
    values = {(v+j) % p for v in (x, m, z) for j in (-1, 0, 1)}
    if len(values) != 9 or not all(square(v, p) for v in values):
        return None
    # In positional order the coefficient -5 belongs to R.
    word = WORDS[index]
    n = [c if c != 5 else -5 for c in word]
    w = tuple(k*P[1] for k, P in zip((1, -2, 1), marks))
    if all((n[0]*w[j]-n[j]*w[0]) % p == 0 for j in (1, 2)):
        return None
    return (*q, *r)


def fast(index, p):
    coeffs = sextic_columns(index)
    field = fmpz_mod_poly_ctx(p) if p.bit_length() > 63 else None
    for x in range(2, min(p-1, 1800)):
        if not all(square(x+j, p) for j in (0, -1, 1)):
            continue
        q = x, root((x*x*x-x) % p, p)
        q2 = add(q, q, p)
        if q2 is None:
            continue
        q3 = add(q2, q, p)
        if q3 is None:
            continue
        t = pow(x*x, -1, p)
        reduced = [evaluate(column, t, p) for column in coeffs]
        f = nmod_poly(reduced, p) if field is None else field(reduced)
        if not f:
            continue
        for u, _ in f.roots():
            z = int(u)*x % p
            if not all(square(z+j, p) for j in (0, -1, 1)):
                continue
            y = root((z*z*z-z) % p, p)
            for r in ((z, y), (z, -y)):
                point = signed_board(index, p, q, q2, q3, r)
                if point is not None:
                    return point
    return None


@cache
def plane(index):
    return next(f for f, _ in components(WORDS[index]) if f.total_degree() > 1)


def plane_columns(f):
    terms = f.to_dict()
    return tuple(tuple(int(terms.get((i, j), 0))
                       for i in range(int(f.degrees()[0])+1))
                 for j in range(int(f.degrees()[1])+1))


@cache
def models(index):
    f = plane(index)
    return tuple(plane_columns(h) for h in (f, f.derivative(0), f.derivative(1)))


def eval_plane(columns, d, s, p):
    return evaluate([evaluate(cs, d, p) for cs in columns], s, p)


def affine_units(index, p, all_points=False):
    """Enumerate smooth value points with all nine unit squares on m=1."""
    f, fd, fs = models(index)
    squares = {z*z % p for z in range(1, p)}
    result = set()
    for d in range(p):
        if (1+d) % p not in squares or (1-d) % p not in squares:
            continue
        F = nmod_poly([evaluate(column, d, p) for column in f], p)
        for s in (range(p) if not F else (int(z) for z, _ in F.roots())):
            if all((1+i*s+j*d) % p in squares
                   for i in (-1, 1) for j in (-1, 0, 1)) and (
                    eval_plane(fd, d, s, p) or eval_plane(fs, d, s, p)):
                if not all_points:
                    return d, s
                result.add((d, s))
    return result if all_points else None


def boundary_certificates():
    from fractions import Fraction

    for j in range(2):
        f = plane(j)
        assert f(1, 0) == 0
        fd, fs = f.derivative(0), f.derivative(1)
        slope = Fraction(int(fd(1, 0)), int(fs(1, 0)))
        assert slope == (Fraction(-840, 841), Fraction(120, 169))[j]
        assert int(f(0, 0)) == (-840, 120)[j]
        assert int(fs(0, 0)) == (-34079, 769)[j]
        print(WORDS[j], "origin F, Fs", f(0, 0), fs(0, 0),
              "slope at (1,0)", slope, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=BOUND)
    parser.add_argument("--start", type=int, default=2)
    parser.add_argument("--extra", type=int, nargs="*", default=[])
    args = parser.parse_args()
    boundary_certificates()

    primes = ([] if args.limit < args.start else
              [p for p in prime_list(args.limit) if p >= args.start])
    assert all(pari.isprime(p) for p in args.extra)
    primes.extend(sorted(set(args.extra).difference(primes)))
    modes = [Counter() for _ in WORDS]
    checksums = [sha256() for _ in WORDS]
    for p in sorted(primes):
        for j in range(2):
            if p in (2, 3, 5):
                mode, data = "origin", ()
            elif p % 8 in (1, 7):
                mode, data = "tangent", ()
            else:
                point = fast(j, p)
                if point is None:
                    if p > 20000:
                        print("no fast witness", WORDS[j], p, flush=True)
                        raise SystemExit(1)
                    point = affine_units(j, p)
                    assert point is not None, (WORDS[j], p)
                    if p < 150:
                        print("plane witness", WORDS[j], p, *point, flush=True)
                    mode, data = "unit-disc", point
                else:
                    mode, data = "signed", point
            if p in args.extra:
                print("exceptional prime", WORDS[j], p, mode, *data, flush=True)
            modes[j][mode] += 1
            checksums[j].update(f"{p} {mode} {data}\n".encode())
    for j in range(2):
        print(WORDS[j], "primes", len(primes), "modes", dict(modes[j]),
              "sha256", checksums[j].hexdigest())


if __name__ == "__main__":
    main()

