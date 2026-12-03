#!/usr/bin/env python3
"""Characteristic-zero relation curves and rational intersections.

Requires cypari2 and python-flint. Optional geometric genus uses Singular.
All polynomial arithmetic and the point sieve are exact.
"""

from argparse import ArgumentParser
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement
from math import gcd, isqrt
from subprocess import TimeoutExpired, run

from cypari2 import Pari
from flint import ctx, fmpq, fmpq_poly, fmpz_mpoly_ctx

from sieve import profiles

PARI = Pari()
PARI.default("nbthreads", 1)
ctx.threads = 1
E = PARI.ellinit([-1, 0])
RING = fmpz_mpoly_ctx.get(("d", "s"))
D, S = RING.gens()
ONE = RING.constant(1)
ZERO = RING.constant(0)
INDICES = (-1, 0, 1)


@lru_cache(maxsize=None)
def division_map(n, index):
    if n == 0:
        return ONE, ZERO
    P, Q = E.ellxn(n)
    num = [int(a) for a in P.Vec()]
    den = [int(a) for a in Q.Vec()]
    degree = len(num)-1
    x = ONE+index*S
    def homogenize(cs):
        return sum((c*x**(len(cs)-1-j)*D**(degree-(len(cs)-1-j))
                    for j,c in enumerate(cs) if c), ZERO)
    return homogenize(num), homogenize(den)


def kummer(nums, dens):
    a,b,c = nums
    A,B,C = dens
    total = a*B*C+A*b*C+A*B*c
    pairs = a*b*C+a*B*c+A*b*c+A*B*C
    return pairs**2-4*total*a*b*c


@lru_cache(maxsize=None)
def equation(lam):
    nums,dens = zip(*(division_map(n,i) for i,n in zip(INDICES,lam)))
    return kummer(nums,dens)


@lru_cache(maxsize=None)
def components(lam):
    _, factors = equation(lam).factor()
    return tuple((f,k) for f,k in factors)


def swap(f):
    return RING.from_dict({(j,i):int(c) for (i,j),c in f.terms()})


def fmpq_coefficients(f, keep, value):
    out = [Fraction(0)]*(1+int(f.degrees()[keep]))
    for powers,c in f.terms():
        out[int(powers[keep])] += int(c)*value**int(powers[1-keep])
    return fmpq_poly([fmpq(c.numerator,c.denominator) for c in out])


def rational_roots(poly):
    if poly.is_zero():
        raise ValueError("the zero polynomial has infinitely many roots")
    if poly.degree() > 100:
        pari_poly = PARI.Pol([PARI(str(c)) for c in reversed(poly.coeffs())])
        return [Fraction(str(a)) for a in PARI.nfroots(None, pari_poly)]
    return [Fraction(str(a)) for a,_ in poly.roots()]


def saturated(lam):
    return product_polys(f for f,k in components(lam) if not boundary_factor(f))


def product_polys(items):
    result = ONE
    for f in items:
        result *= f
    return result


@lru_cache(maxsize=None)
def known_boundary():
    linear = [D,S,D-S,D+S,D-2*S,D+2*S,2*D-S,2*D+S]
    linear += [ONE+i*S+j*D for i in INDICES for j in INDICES if i or j]
    return tuple(linear)


def boundary_factor(f):
    return f.total_degree()==1 and any(f.gcd(g).total_degree()==1 for g in known_boundary())


def intersect(lam, mu):
    f,g = saturated(lam),swap(saturated(mu))
    if f.is_constant() or g.is_constant():
        return [],[]
    common = f.gcd(g)
    dres = (f//common).resultant(g//common, 1)
    if dres.is_zero():
        raise ArithmeticError("residual resultant zero")
    if dres.degrees()[1] != 0:
        raise ArithmeticError("nonzero eliminated variable degree")
    roots = rational_roots(fmpq_coefficients(dres,0,Fraction(0)))
    points = []
    for d in roots:
        if d == 0:
            continue
        fst = fmpq_coefficients(f//common,1,d)
        snd = fmpq_coefficients(g//common,1,d)
        for s in rational_roots(fst.gcd(snd)):
            if on_open(d,s):
                points.append((d,s))
    return points,[str(f) for f,k in common.factor()[1]]


def on_open(d,s):
    if not d or not s:
        return False
    cells = {1+i*s+j*d for i in INDICES for j in INDICES}
    return len(cells)==9 and 0 not in cells


def square(x):
    return x>=0 and isqrt(x.numerator)**2==x.numerator and isqrt(x.denominator)**2==x.denominator


def physical(d,s):
    return on_open(d,s) and all(1+i*s+j*d>0 and square(1+i*s+j*d)
                                for i in INDICES for j in INDICES)


def points_up_to_height(f,H,base_box=False):
    """Enumerate distinct nonzero base arrays with projective height at most H."""
    by_d = {}
    for m in range(1,H+1):
        steps = (d for d in range(-H,H+1) if d) if base_box else range(1,m)
        for d in steps:
            transverse = range(-H,H+1) if base_box else range(-m+d+1,m-d)
            for s in transverse:
                if not s or gcd(gcd(m,d),s)!=1:
                    continue
                q,t = Fraction(d,m),Fraction(s,m)
                if not on_open(q,t):
                    continue
                if q not in by_d:
                    by_d[q] = fmpq_coefficients(f,1,q)
                if not by_d[q](fmpq(t.numerator,t.denominator)):
                    yield q,t


def singular_check(binary, lam, timeout, mode):
    factors = [f for f,k in components(lam) if not boundary_factor(f)]
    library = "normal.lib" if mode == "genus" else "absfact.lib"
    result = []
    for f in factors:
        code = [f'LIB "{library}";','ring R=0,(d,s),dp;','printlevel=-1;',
                f'poly P={str(f).replace("**","^")};']
        if mode == "genus":
            code += ['print("RESULT="+string(genus(ideal(P))));']
        else:
            code += ['def T=absFactorize(P);','setring T;',
                     'print("RESULT="+string(absolute_factors[4]));']
        code.append("quit;")
        try:
            proc = run([binary,"-q","--no-rc"], input="\n".join(code)+"\n",
                       text=True,capture_output=True,check=True,timeout=timeout)
        except TimeoutExpired:
            result.append("uncomputed (time limit)")
            continue
        values = [line for line in proc.stdout.splitlines() if line.startswith("RESULT=")]
        if len(values) != 1:
            raise RuntimeError(proc.stdout + proc.stderr)
        result.append(int(values[0].split("=")[-1]))
    return result


def choices(bound, mode):
    if mode == "all":
        return [(a,b,c) for a in range(bound+1) for b in range(bound+1)
                for c in range(a,bound+1) if gcd(gcd(a,b),c)==1]
    return profiles(bound)


def main():
    J = 3-6*(D**2+S**2)-(S**2-D**2)**2
    assert equation((1,1,1)) == -D**2*J
    assert swap(J)==J
    parser = ArgumentParser()
    parser.add_argument("--bound", type=int, default=3)
    parser.add_argument("--mode", choices=("all","locally-eligible"), default="locally-eligible")
    parser.add_argument("--height", type=int, default=0)
    parser.add_argument("--base-box", action="store_true",
                        help="include all signed arrays in the base point height search")
    parser.add_argument("--intersect", action="store_true")
    parser.add_argument("--equations", action="store_true")
    parser.add_argument("--singular")
    parser.add_argument("--singular-timeout", type=int, default=25)
    parser.add_argument("--absolute", action="store_true")
    parser.add_argument("--select", nargs="*", default=[])
    args = parser.parse_args()
    if args.select:
        qs = [tuple(map(int,val.split(","))) for val in args.select]
    else:
        qs = choices(args.bound,args.mode)
    for lam in qs:
        factors = components(lam)
        cap = [(int(f.total_degree()),k) for f,k in factors if not boundary_factor(f)]
        print(lam,"nonboundary degrees and multiplicities",cap,flush=True)
        if args.equations:
            for f,multiplicity in factors:
                if not boundary_factor(f):
                    print(lam,"factor",str(f),"multiplicity",multiplicity,flush=True)
        if args.singular:
            print(lam,"genus outputs",singular_check(args.singular,lam,args.singular_timeout,"genus"),flush=True)
            if args.absolute:
                print(lam,"absolute component counts",singular_check(args.singular,lam,args.singular_timeout,"abs"),flush=True)
        if args.height and cap:
            pts = list(points_up_to_height(saturated(lam),args.height,args.base_box))
            print(lam, "small distinct base points", pts, "boards",
                  [p for p in pts if physical(*p)],flush=True)
    if args.intersect:
        total = 0
        for a,b in combinations_with_replacement(qs,2):
            pts,common = intersect(a,b)
            total += len(pts)
            print(a,b,"rational points",pts,"common factors",common,"boards",
                  [p for p in pts if physical(*p)],flush=True)
        print("Open rational incidence count",total,flush=True)


if __name__ == "__main__":
    main()

