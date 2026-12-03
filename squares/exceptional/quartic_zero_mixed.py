#!/usr/bin/env python3
"""Verify the zero odd-contact pattern for mixed six-mark blocks."""

import json
from itertools import product
from pathlib import Path

import sympy as sp


r,t,z,p=sp.symbols("r t z p")


def square(polynomial):
    return bool(polynomial) and all(k%2==0 for _,k in sp.factor_list(polynomial)[1])


def family_tests(F,axis):
    G=sp.Poly(F.subs(axis,0),r,z if axis==t else t)
    if not G:
        return []
    coefs=[G.coeff_monomial(m) for m in ((r**4,r*r*z*z,z**4) if axis==t else
                                        (r**4,r*r*t*t,t**4))]
    assert sum(coefs[i]*m for i,m in enumerate((r**4,r*r*z*z,z**4) if axis==t else
                                              (r**4,r*r*t*t,t**4)))==G.as_expr()
    a,b,c=coefs
    return [[b*b-4*a*c],[a,c]]


def check_family(F):
    tests=[family_tests(F,axis) for axis in (t,z)]
    possibilities=set()
    for pair in product(*tests):
        cand=sp.Poly(0,p,domain=sp.QQ)
        for equation in [*pair[0],*pair[1]]:
            cand=cand.gcd(sp.Poly(equation,p,domain=sp.QQ))
        if cand.is_zero:
            return {"status":"positive dimensional"}
        possibilities.update(g.monic() for g,_ in cand.factor_list()[1])
    solutions=[]
    for g in sorted(possibilities,key=str):
        factors=[]
        for axis in (t,z):
            G=sp.Poly(F.subs(axis,0),r,z if axis==t else t)
            factors.append(any(not sp.Poly(c,p,domain=sp.QQ).rem(g).is_zero
                               for _,c in G.terms()))
        if all(factors):
            solutions.append(str(g.as_expr()))
    return {"possible_parameters":solutions}


if __name__=="__main__":
    for name in ("quartic_linear_verify.out",*(f"quartic_reconstruct_{j}.out" for j in (0,1,4))):
        count=0
        for line in Path(__file__).with_name(name).read_text().splitlines():
            case=json.loads(line)
            if "family" in case:
                print(json.dumps({"input":name,"family_mask":case["mask"],
                                  **check_family(sp.sympify(case["family"]))}),flush=True)
            else:
                count+=1
                F=sp.sympify(case["equation"])
                if all(square(F.subs(i,0)) for i in (t,z)):
                    print(json.dumps({"input":name,"equation":case["equation"]}),flush=True)
        print(json.dumps({"input":name,"isolated_cases":count}),flush=True)
