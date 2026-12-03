#!/usr/bin/env python3
"""Plane and local certificates for the bounded full-support list."""
from argparse import ArgumentParser
from itertools import product
from pathlib import Path
import csv
import gzip
import sys

from flint import fmpz_mod_mpoly_ctx, nmod_poly
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "effective"))
from curves import E, RING, equation

PRIMES = (101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157)
TRIANGLES = ((2, 3, 5), (2, 5, 3))
t, u, v, x = sp.symbols("t u v x")


def degree(terms):
    return max(sum(ij) for ij in terms)


def plane(profile, balanced):
    terms = {tuple(powers): int(c) for powers, c in equation(profile).terms()}
    a = min(i for i, j in terms)
    b = min(j for i, j in terms)
    assert (a, b) == (2, int(balanced)), (profile, a, b)
    proper = {(i-a, j-b): c for (i, j), c in terms.items()}
    assert all(i % 2 == 0 for i, j in proper)
    assert degree(proper) == 2*sum(c*c for c in profile)-2-int(balanced)
    return proper


def eval_horner(coeffs, a, p):
    value = 0
    for c in coeffs:
        value = (a*value + c) % p
    return value


def abscissae(n, p):
    numerator, denominator = E.ellxn(n)
    num = list(map(int, numerator.Vec()))
    den = list(map(int, denominator.Vec()))
    values = []
    for z in range(p):
        d = eval_horner(den, z, p)
        values.append(eval_horner(num, z, p)*pow(d, -1, p) % p if d else None)
    return values


def smooth_point(profile, f, p):
    tables = [abscissae(n, p) for n in profile]
    derivs = [f.derivative(0), f.derivative(1)]
    for d in range(1, p):
        inv_d = pow(d, -1, p)
        b = tables[1][inv_d]
        if b is None:
            continue
        for s in range(1, p):
            a = tables[0][(1-s)*inv_d % p]
            c = tables[2][(1+s)*inv_d % p]
            if a is None or c is None:
                continue
            if ((a*b+a*c+b*c+1)**2-4*(a+b+c)*a*b*c) % p:
                continue
            if f(d, s) == 0 and any(g(d,s) != 0 for g in derivs):
                return d, s
    return None


def absolute_certificate(profile, terms):
    d = degree(terms)
    for p in PRIMES:
        r = fmpz_mod_mpoly_ctx.get(("d", "s"), p)
        f = r.from_dict({ij:c % p for ij,c in terms.items()})
        if f.total_degree() != d:
            continue
        _, factors = f.factor()
        if len(factors) == 1 and factors[0][1] == 1:
            point = smooth_point(profile, f, p)
            if point:
                return p, point
    return None


def directions(profile, balanced):
    a, b, c = profile
    if balanced:
        a, b, c = (n if n != max(profile) else -n for n in profile)
    w = -(a*u+b*v)/c
    q = sp.Poly(sp.expand(v*v*w*w-2*u*u*w*w+u*u*v*v).subs(v,1), u)
    if balanced:
        q = q.exquo(sp.Poly(u-1,u))
        assert q.eval(1) != 0
    return q.degree(), bool(q.discriminant())


def reduce_poly(f, p):
    return nmod_poly([int(f.nth(i)) % p for i in range(f.degree()+1)], p)


def grad_exclusions(profile, terms):
    a, b, c = profile
    A = sp.Poly(b*b*(1-t)**3-4*a*a,t)
    B = sp.Poly(4*a*a-b*b*(1-t),t)
    C = sp.Poly(b*b*(1+t)**3-4*c*c,t)
    D = sp.Poly(4*c*c-b*b*(1+t),t)
    results = []
    for factor, _ in (A*D-B*C).factor_list()[1]:
        if factor.eval(0) == 0 or any(g % factor == 0 for g in [A,B,A+B]):
            continue
        no_point = False
        for p in PRIMES:
            q = reduce_poly(factor,p)
            if q.degree() != factor.degree():
                continue
            q = q / q.leading_coefficient()
            den = reduce_poly(B,p) % q
            if den.gcd(q).degree() != 0:
                continue
            z = nmod_poly([0,1],p) % q
            gcd, inverse, _ = den.xgcd(q)
            assert gcd == nmod_poly([1],p)
            d2 = (-reduce_poly(A,p)*inverse) % q
            da = [nmod_poly([1],p)]
            sa = [nmod_poly([1],p)]
            for _ in range(max(i//2 for i,j in terms)):
                da.append(da[-1]*d2 % q)
            for _ in range(max(j for i,j in terms)):
                sa.append(sa[-1]*z % q)
            value = nmod_poly([],p)
            for (i,j), coeff in terms.items():
                value += (coeff % p)*da[i//2]*sa[j]
            if value.gcd(q).degree() == 0:
                results.append((factor.degree(),p))
                no_point = True
                break
        if not no_point:
            return None
    return results


def chord_map(n):
    # Work in the quotient by y^2 = x^3-x, writing a multiple's ordinate
    # as a rational function of x times the original y.
    f = x**3-x
    xx, yy = x, sp.Integer(1)
    for k in range(2,n+1):
        slope = (3*x*x-1)/(2*f) if k == 2 else sp.cancel((yy-1)/(xx-x))
        new_x = sp.cancel(f*slope*slope-xx-x)
        yy = sp.cancel(slope*(x-new_x)-1)
        xx = new_x
    return xx


def check_small(profile, terms):
    for n in profile:
        a, b = E.ellxn(n)
        rationals = []
        for pol in (a,b):
            rationals.append(sp.Poly.from_list(list(map(int,pol.Vec())),x).as_expr())
        assert sp.cancel(rationals[0]/rationals[1]-chord_map(n)) == 0
    # Independent degree of the plane projection by valuation of a generic
    # linear form, summing the branches pair by pair and at the triple pole.
    degree_c = sum(4*(n*n-1) for n in profile)+6
    assert degree(terms) == degree_c//2 == 73
    q = sum(n*n for n in profile)
    # Two-torsion group in bit coordinates, with T_+ and T_- the basis.
    # Use ordinary component orders first, and then divide at the fixed
    # branches of simultaneous inversion.
    xs = (None,1,-1,0)
    fixed = cm = branch = 0
    masks = set()
    for P in product(range(4),repeat=3):
        tot = 0
        for n,i in zip(profile,P):
            if n % 2:
                tot ^= i
        if tot:
            continue
        poles = P.count(0)
        if poles == 3:
            mult = 3
            mask = 0
        elif poles == 2:
            mult = 2
            row = next(i for i,torsion in enumerate(P) if torsion)
            mask = sum(1 << (3*row+j) for j in range(3) if xs[P[row]]+j-1)
        elif poles == 0:
            aa, bb, cc = (xs[i] for i in P)
            if aa + cc != 2*bb:
                continue
            mult = 1
            mask = sum(1 << (3*i+1-aa) for i in range(3))
        else:
            continue
        fixed += mult
        cm += mult*all(i in (0,3) for i in P)
        if mask:
            branch += mult
            masks.add(mask ^ 511 if mask & 16 else mask)
    span = {0}
    for mask in masks:
        span |= {t ^ mask for t in span}
    assert (fixed,cm,branch,len(span)) == (12,6,9,16)
    # Signed residual genus via individual delta contributions. Compute the
    # root genus a second way using the ramified-degree loss at nine places.
    pa = 1+(8*q-12)//2
    gc = pa-sum(n*n-1 for n in profile)-3
    gb = (2*gc+2-fixed)//4
    gu = (2*gb+2-cm)//4
    gr = (16*(2*gb-2)+branch*8+2)//2
    assert (gb,gu,gr) == (52,25,853)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--triangles",action="store_true")
    parser.add_argument("--profile",nargs=3,type=int)
    args = parser.parse_args()
    if args.profile:
        profiles = [tuple(args.profile)]
    elif args.triangles:
        profiles = TRIANGLES
    else:
        with gzip.open(ROOT/"profiles/residual-74.csv.gz","rt") as source:
            profiles = [tuple(map(int,(r["left"],r["middle"],r["right"])))
                        for r in csv.DictReader(source) if int(r["norm"]) <= 10
                        and all(int(r[k]) for k in ("left","middle","right"))]
        assert len(profiles) == 29
    for profile in profiles:
        a,b,c = profile
        q = a*a+b*b+c*c
        balanced = 2*max(profile) == sum(profile)
        terms = plane(profile,balanced)
        pole = directions(profile,balanced)
        finite_exception = b*b == 2*(a*a+c*c)
        absolute = absolute_certificate(profile,terms)
        gradient = grad_exclusions(profile,terms)
        print(profile, degree(terms), pole, "finite_exception", finite_exception,
              "irreducibility", absolute, "gradient", gradient, flush=True)
        assert absolute and gradient is not None and pole[1]
        if profile in TRIANGLES:
            check_small(profile,terms)
            print("  norm-five chord and genus cross-check passed",flush=True)


if __name__ == "__main__":
    main()
