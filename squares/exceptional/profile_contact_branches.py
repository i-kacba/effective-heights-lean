#!/usr/bin/env python3
"""Local branch-parity data over the fixed cell arrangement."""

import argparse
import json
import sys
from itertools import combinations
from math import comb
from pathlib import Path

import sympy as sp

from geometry_orbits import canonical, cross
from root_genus import CELLS

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"effective"))
from curves import boundary_factor, components


u,v = sp.symbols("u v")


def blowup(F,order,tangent):
    a,b=sp.Poly(tangent,u,v).coeff_monomial(u),sp.Poly(tangent,u,v).coeff_monomial(v)
    if b:
        # Set v/u=y-a/b. The chosen tangent is y=0 after blowing up.
        expr=F.as_expr().subs({v:u*(v-a/b)},simultaneous=True)
    else:
        expr=F.as_expr().subs({u:u*v},simultaneous=True)
    strict=sp.Poly(sp.cancel(expr/(u if b else v)**order),u,v)
    depth=min(sum(m) for m in strict.monoms())
    leading=sum(w*u**i*v**j for (i,j),w in strict.terms() if i+j==depth)
    return depth,str(leading)


def nonlinear_tangent_blowup(F,order,tangent,multiplicity):
    a,y=sp.symbols("a y")
    field_polynomial=sp.Poly(tangent.subs({u:1,v:a},simultaneous=True),a,domain=sp.QQ)
    if field_polynomial.degree()!=sp.total_degree(tangent):
        raise ArithmeticError("nonlinear tangent contains the line at infinity")
    layers=[{} for _ in range(multiplicity+1)]
    weighted=[{} for _ in layers]
    for (i,j),coefficient in F.terms():
        excess=i+j-order
        if excess>multiplicity:
            continue
        for k in range(min(j,multiplicity-excess)+1):
            layer=layers[excess+k]
            term=coefficient*comb(j,k)*a**(j-k)
            layer[k]=layer.get(k,0)+term
            if 2*excess+k<=multiplicity:
                layer2=weighted[2*excess+k]
                layer2[excess]=layer2.get(excess,0)+term
    places=[]
    for layer in weighted:
        places.append({k:sp.Poly(c,a,domain=sp.QQ).rem(field_polynomial).as_expr()
                       for k,c in layer.items()})
    weighted_cone=sum(c*y**k for k,c in places[-1].items())
    weighted_regular=False
    if not any(any(layer.values()) for layer in places[:-1]) and weighted_cone:
        disc=sp.resultant(weighted_cone,sp.diff(weighted_cone,y),y)
        weighted_regular=(sp.degree(weighted_cone,y)*2==multiplicity
                          and weighted_cone.subs(y,0)!=0
                          and not sp.Poly(disc,a,domain=sp.QQ).rem(field_polynomial).is_zero)
    for n,layer in enumerate(layers):
        coefficient={k:sp.Poly(c,a,domain=sp.QQ).rem(field_polynomial).as_expr()
                     for k,c in layer.items()}
        cone=sum(c*y**k for k,c in coefficient.items())
        if cone:
            delta=sp.resultant(cone,sp.diff(cone,y),y)
            ordinary=(n==multiplicity and coefficient.get(n,0)!=0
                      and not sp.Poly(delta,a,domain=sp.QQ).rem(field_polynomial).is_zero)
            return dict(tangent=str(tangent),depth=n,leading=str(cone),
                        ordinary_transverse=ordinary,weighted_initial=str(weighted_cone),
                        weighted_regular=weighted_regular)
    raise ArithmeticError("missing strict transform")


def report(f):
    degree=int(f.total_degree())
    base=sp.symbols("r t z")
    r,t,z=base
    # The elimination script uses d=z/r and s=t/r, in that order.
    hom=sum(int(w)*z**int(i)*t**int(j)*r**(degree-int(i)-int(j)) for (i,j),w in f.terms())
    print(json.dumps({"step_zero_restriction":str(sp.factor(hom.subs(z,0)))}),flush=True)
    fixed={canonical(cross(a,b)) for a,b in combinations(CELLS,2)}
    for P in sorted(fixed):
        ax=next(i for i,k in enumerate(P) if k)
        free=[j for j in range(3) if j!=ax]
        if hom.subs(dict(zip(base,P)))!=0:
            continue
        local=list(map(sp.Integer,P))
        local[free[0]]+=u
        local[free[1]]+=v
        F=sp.Poly(hom.subs(dict(zip(base,local))),u,v)
        order=min(sum(m) for m in F.monoms())
        initial=sum(w*u**i*v**j for (i,j),w in F.terms() if i+j==order)
        lines=[]
        for i,C in enumerate(CELLS):
            if sum(a*b for a,b in zip(C,P))!=0:
                continue
            a,b=(C[j] for j in free)
            # (b,-a) spans the cell-line tangent in this local chart.
            fv=sp.Poly(F.as_expr().subs({u:b*u,v:-a*u},simultaneous=True),u)
            assert not fv.is_zero
            stop=min(m[0] for m in fv.monoms())
            tangent_order=0
            p=sp.Poly(initial,u,v)
            q=sp.Poly(a*u+b*v,u,v)
            while p.rem(q).is_zero:
                tangent_order+=1
                p=p.exquo(q)
            lines.append([i,stop,tangent_order])
        parts=sp.factor_list(initial,u,v)[1]
        print(json.dumps({"point":P,"multiplicity":int(order),"tangent_cone":[(str(f),int(k)) for f,k in parts],
                          "cells_intersection_tangent_multiplicity":lines,
                          "linear_repeated_tangent_blowups":[[str(g),*blowup(F,order,g)]
                              for g,k in parts if k>1 and sp.total_degree(g)==1],
                          "nonlinear_tangent_blowups":[nonlinear_tangent_blowup(F,order,g,int(k))
                              for g,k in parts if k>1 and sp.total_degree(g)>1],
                          "axis":ax}),flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile",nargs=3,type=int)
    args=parser.parse_args()
    for f,k in components(tuple(args.profile)):
        if not boundary_factor(f):
            print(json.dumps({"profile":args.profile,"plane_degree":int(f.total_degree())}))
            report(f)


if __name__=="__main__":
    main()
