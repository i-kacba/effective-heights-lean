#!/usr/bin/env python3
"""Reconstruct the quartics from surviving one-dimensional jet systems."""

import argparse
import json
from itertools import product
from math import gcd, lcm
from pathlib import Path

from flint import fmpq_mat

from quartic_linear_gluing import independent_rows, restriction_matrix


def canonical(weights,terms):
    denominator=lcm(*(int(w.denominator) for w in weights))
    values=[int(denominator*w) for w in weights]
    divisor=gcd(*values)
    if not divisor:
        raise ArithmeticError("zero quartic")
    values=[v//divisor for v in values]
    images=[]
    for swap,t,z in product((False,True),(-1,1),(-1,1)):
        coeff=dict(zip(terms,values))
        new=[coeff[(a,c,b) if swap else e]*t**b*z**c
             for e in terms for a,b,c in (e,)]
        if next(v for v in new if v)<0:
            new=[-v for v in new]
        images.append(tuple(new))
    return min(images)


def reconstruct(omit):
    import sympy as sp
    r,t,z,p=sp.symbols("r t z p")
    terms,rows=restriction_matrix(4)
    kept=[i for i in range(len(rows)) if i//5!=omit]
    subrows=[rows[j] for j in kept]
    subids,inv=independent_rows(subrows,15)
    ids=[kept[j] for j in subids]
    seen={}
    filename="quartic_linear_gluing.out" if omit is None else f"quartic_omit_{omit}.out"
    for line in Path(__file__).with_name(filename).read_text().splitlines():
        if not line.startswith("{"):
            continue
        entry=json.loads(line)
        if "basis" not in entry:
            continue
        basis,mask=entry["basis"],entry["mask"]

        def lift(v):
            squares=[]
            for i in range(0,27,3):
                a,b,c=v[i:i+3]
                squares.extend((a*a,2*a*b,b*b+2*a*c,2*b*c,c*c))
            h=inv*fmpq_mat([[squares[i]] for i in ids])
            assert fmpq_mat(subrows)*h==fmpq_mat([[squares[i]] for i in kept])
            return h

        if len(basis)==2:
            A,B=map(lift,basis)
            AB=lift([a+b for a,b in zip(*basis)])-A-B
            family=sum((sp.Rational(str(A[j,0]))+p*sp.Rational(str(AB[j,0]))+
                        p*p*sp.Rational(str(B[j,0])))*r**a*t**b*z**c
                       for j,(a,b,c) in enumerate(terms))
            print(json.dumps({"mask":mask,"family":str(sp.factor(family)),
                              "omitted":omit}),flush=True)
            for h in (B,):
                key=canonical([h[i,0] for i in range(15)],terms)
                seen.setdefault(key,[]).append(mask)
            continue
        (v,)=basis
        h=lift(v)
        key=canonical([h[i,0] for i in range(15)],terms)
        seen.setdefault(key,[]).append(mask)
    for key,masks in sorted(seen.items()):
        equation=sum(c*r**a*t**b*z**e for c,(a,b,e) in zip(key,terms))
        print(json.dumps({"masks":masks,"equation":str(equation),
                          "factorization":str(sp.factor(equation))}))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--omit",type=int)
    args=parser.parse_args()
    reconstruct(args.omit)
