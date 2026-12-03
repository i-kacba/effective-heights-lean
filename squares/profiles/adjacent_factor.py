#!/usr/bin/env python3
"""Modular and bounded exact factorisation screens on adjacent profiles."""

import argparse
import csv
from functools import cache
from pathlib import Path
from resource import RLIMIT_AS, setrlimit

from flint import fmpz_poly, nmod_poly

HERE = Path(__file__).resolve().parent
SPLIT = (7,17,23,31,41,47,71,73,79,89,97,103,113,127,137,151)


@cache
def psi(n, p):
    def poly(coeffs):
        return nmod_poly(coeffs,p) if p else fmpz_poly(coeffs)

    T = poly([0,1])
    if n <= 4:
        return (poly([]), poly([1]), poly([1]), 3*T*T-6*T-1,
                2*(T**3-5*T*T-5*T+1))[n]
    m = n//2
    if n % 2:
        lhs = psi(m+2,p)*psi(m,p)**3
        rhs = psi(m-1,p)*psi(m+1,p)**3
        four_y_squared = 16*T*(T-1)**2
        return (lhs*four_y_squared-rhs if m % 2 == 0 else lhs-rhs*four_y_squared)
    return psi(m,p)*(psi(m+2,p)*psi(m-1,p)**2-psi(m-2,p)*psi(m+1,p)**2)


def coordinates(n, p):
    polynomial = psi(n,p)
    degree = (n*n-1)//4
    delta = (-1)**((n-1)//2)
    if p:
        return delta*polynomial, nmod_poly([polynomial[k] for k in range(degree,-1,-1)],p)
    return delta*polynomial, fmpz_poly([polynomial[k] for k in range(degree,-1,-1)])


def pair(a,b,p):
    A,B = coordinates(a,p)
    C,D = coordinates(b,p)
    return C*B,A*D


def squarefree_polynomials(a,b,p,degree):
    U,V = pair(a,b,p)
    r = next(k for k in range(p) if k*k % p == 2)
    for f in (U+r*V, U-r*V):
        if f.degree() == degree and f.gcd(f.derivative()).degree() == 0:
            yield f


def full_screen(a,b,degree):
    # Possible factor degrees are subset sums of residue-factor degrees.
    candidates = (1 << (degree+1))-1
    for p in SPLIT:
        for f in squarefree_polynomials(a,b,p,degree):
            sums = 1
            for factor, exponent in f.factor()[1]:
                assert exponent == 1
                sums |= sums << factor.degree()
            candidates &= sums
        psi.cache_clear()
        if candidates == (1 << degree)+1:
            break
    return [k for k in range(1,degree//2+1) if candidates >> k & 1]


def low_screen(a,b,degree):
    for p in SPLIT:
        for f in squarefree_polynomials(a,b,p,degree):
            T = nmod_poly([0,1],p)
            tp = T
            for k in range(1,5):
                tp = tp.pow_mod(p,f)
                if (tp-T).gcd(f).degree() > 0:
                    break
            else:
                psi.cache_clear()
                return p
        psi.cache_clear()
    return None


def exact_degrees(a,b):
    from cypari2 import Pari
    pari = Pari()
    pari.allocatemem(16_000_000, 700_000_000, silent=True)
    U,V = pair(a,b,0)
    x,y = pari("x"),pari("y")
    u = pari.Polrev([int(c) for c in U.coeffs()],x)
    v = pari.Polrev([int(c) for c in V.coeffs()],x)
    factors = pari.nffactor(y*y-2,u+pari.Mod(y,y*y-2)*v)
    degrees = sorted(int(f.poldegree()) for f in factors[0])
    assert sum(degrees) == U.degree()
    return degrees


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--norm",type=int,default=74)
    parser.add_argument("--exact-degree",type=int,default=130)
    parser.add_argument("--low-degree",type=int,default=125000)
    args = parser.parse_args()
    setrlimit(RLIMIT_AS,(2_000_000_000,2_000_000_000))
    with (HERE/"two-support-500.csv").open(newline="",encoding="ascii") as file:
        rows = [r for r in csv.DictReader(file) if r["placement"] == "adjacent"
                and not r["extension_first_obstruction"] and int(r["norm"]) <= args.norm]
    for row in rows:
        a,b = (int(row[k]) for k in ("a","b"))
        d = (a*a+b*b-2)//4
        if (a,b) == (1,29):
            status = "parallel work on this profile"
        elif d <= 2200 or (a,b) == (113,173):
            possible = full_screen(a,b,d)
            if not possible:
                status = f"irreducible degree {d}"
            elif d <= args.exact_degree:
                degrees = exact_degrees(a,b)
                assert all(min(k,d-k) in possible or k == d for k in degrees)
                status = "PARI factors " + " ".join(map(str,degrees))
            else:
                status = "unresolved; minimum possible degree " + str(min(possible))
        elif d <= args.low_degree:
            p = low_screen(a,b,d)
            status = f"no degree at most four, prime {p}" if p else "unresolved low factors"
        else:
            status = "above modular degree budget"
        print(a,b,d,status,flush=True)
        psi.cache_clear()


if __name__ == "__main__":
    main()

