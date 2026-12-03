#!/usr/bin/env python3
"""Genus certificates using the arithmetic-progression divisor on E squared."""

import argparse
import json
import sys
from math import gcd
from pathlib import Path

import sympy as sp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"effective"))
from curves import boundary_factor, components


def certificate(a,b,c):
    assert a+b==c and gcd(a,b)==1 and a%2==b%2==1
    u,v,m,t,h=sp.symbols("u v m t h")
    p=-(a*u+b*v)/c
    tangent=sp.Poly(v*v*p*p-2*u*u*p*p+u*u*v*v,u,v)
    triple=tangent.exquo(sp.Poly(u-v,u,v))
    line=sp.Poly(triple.as_expr().subs(v,1),u)
    assert line.degree()==3 and line.discriminant()!=0 and line.eval(1)!=0
    assert sp.diff(u*u-2*v*v+p*p,u).subs({u:1,v:1})!=0

    f=lambda x:x**3-x
    equations=[b*b*f(m-t)-4*a*a*f(m),b*b*f(m+t)-4*c*c*f(m),
               h*t*f(m)-1]
    small=sp.groebner(equations,h,m,t,order="grevlex",domain=sp.QQ)
    factors=[F for F,_ in components((a,b,c)) if not boundary_factor(F)]
    assert len(factors)==1
    F,=factors
    degree=int(F.total_degree())
    powers_m=[sp.Integer(1)]
    powers_t=[sp.Integer(1)]
    for k in range(degree):
        powers_m.append(small.reduce(powers_m[-1]*m)[1])
        powers_t.append(small.reduce(powers_t[-1]*t)[1])
    remainder=sp.Integer(0)
    for (i,j),coefficient in F.terms():
        term=int(coefficient)*powers_m[degree-int(i)-int(j)]*powers_t[int(j)]
        remainder=small.reduce(remainder+term)[1]
    conclusion=sp.groebner([*(g.as_expr() for g in small.polys),remainder],
                           h,m,t,order="grevlex",domain=sp.QQ)
    assert list(conclusion)==[1]
    squares=a*a+b*b+c*c
    return dict(profile=[a,b,c],plane_degree=degree,
                tangent_cubic=str(triple.as_expr()),gradient_intersection="unit ideal",
                arithmetic_genus=4*squares-5,ordinary_pole_nodes=squares-3,
                all_origin_delta=3,cover_genus=3*squares-5,
                involution_fixed=12,plane_genus=(3*squares-10)//2)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile",nargs=3,type=int)
    args=parser.parse_args()
    print(json.dumps(certificate(*args.profile)),flush=True)
