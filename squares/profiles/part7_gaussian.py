#!/usr/bin/env python3
"""Small Gaussian Weber factors and twists for the five remaining endpoints."""

import csv
from math import isqrt
from resource import RLIMIT_AS,setrlimit
import sys

from cypari2 import Pari

from adjacent_factor import coordinates, psi

P=Pari()
P.allocatemem(16_000_000,256_000_000,silent=True)
x,y=P("x"),P("y")
NF=P.nfinit(y*y+1)
i=P.Mod(y,y*y+1)
E=P.ellinit([-1,0])


def smallest(c):
    # The two factors of the sum of abscissae are the norm-c torsion kernels.
    r,s=next((r,s) for r in range(1,isqrt(c)+1) for s in range(1,r)
             if r*r+s*s==c)
    R,D=E.ellxn(r)
    S,F=E.ellxn(s)
    N=(R/D+S/F).numerator()
    co=[int(v) for v in reversed(list(N.Vec()))]
    while co[0]==0:
        co.pop(0)
    assert all(v==0 for v in co[1::2])
    T=P.Polrev(co[::2][::-1],x)
    factors,_=P.nffactor(y*y+1,T)
    e=(c-1)//4
    assert len(factors)==2 and all(u.poldegree()==e for u in factors)
    f=factors[0]
    # Independent equation: primitive norm-c torsion is c-torsion.
    _,b=coordinates(c,0)
    assert P.Polrev([int(v) for v in b.coeffs()],x)%f==0
    psi.cache_clear()
    pi=f.polcoef(0)
    assert int(pi.norm())==c
    for k in range(e):
        assert NF.nfalgtobasis(f.polcoef(k)/pi).denominator()==1
    return f


def local_classes(pi,reciprocal):
    def residue(v,p):
        u=v.lift()
        return tuple(int(u.polcoef(j).numerator())*pow(
            int(u.polcoef(j).denominator()),-1,p) % p for j in (0,1))
    sq={( (a*a-b*b)%8,2*a*b%8) for a in range(8) for b in range(8)}
    z=P(1) if reciprocal else pi
    return [[eps,j] for eps in range(2) for j in range(2)
            if residue(z/(i**eps*pi**j),8) in sq and int(
                (z/(i**eps*pi**j)).norm().numerator()) *
                int((z/(i**eps*pi**j)).norm().denominator()) % 3 == 1]


def main():
    setrlimit(RLIMIT_AS,(1_500_000_000,1_500_000_000))
    out=csv.writer(sys.stdout,lineterminator="\n")
    out.writerow(("boundary_root","factor","degree","discriminant_rational_support",
                  "direct_unit_index_and_prime_exponent","reciprocal_unit_index_and_prime_exponent"))
    for c in (29,37,41,53,61):
        f=smallest(c)
        disc=NF.idealfactor(P.poldisc(f,x))[0]
        primes=sorted(set(int(v[0]) for v in disc))
        assert primes==[2,c]
        assert all(NF.idealval(f.polcoef(0),v)==1 for v in disc if int(v[0])==c)
        direct,reverse=(local_classes(f.polcoef(0),mode) for mode in (False,True))
        assert direct==[[0,1]] and reverse==[[0,0]], (c,direct,reverse)
        out.writerow((c,str(f),f.poldegree(),str(primes),str(direct),str(reverse)))


if __name__=="__main__":
    main()

