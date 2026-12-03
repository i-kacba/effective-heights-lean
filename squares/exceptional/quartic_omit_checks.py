#!/usr/bin/env python3
"""Check the genus-zero case with at most one nonsquare cell restriction."""

import argparse
import json
from pathlib import Path

import sympy as sp

from quartic_root_checks import singular, singular_crossings


R,T,Z,P=sp.symbols("r t z p")


def genus_check(equation,binary):
    p=sp.sympify(equation,locals={"r":R,"t":T,"z":Z}).subs(Z,1)
    if sp.total_degree(p)<4:
        return "line at infinity"
    code=['LIB "absfact.lib";','LIB "normal.lib";','ring S=0,(r,t),dp;',
          'printlevel=-1;',f'poly F={str(p).replace("**","^")};',
          'def T=absFactorize(F); setring T;',
          'int fnum=absolute_factors[4];',
          'print("ABS="+string(fnum));',
          'setring S;']
    first,=singular(code,binary)
    if first!="ABS=1":
        return "geometrically reducible"
    second,=singular(code[:5]+['print("GENUS="+string(genus(ideal(F))));'],binary)
    return int(second.split("=")[1])


def even_family(equation):
    F=sp.Poly(sp.sympify(equation,locals={"r":R,"t":T,"z":Z,"p":P}),R,T,Z)
    assert all(all(n%2==0 for n in powers) for powers,_ in F.terms())
    c=[F.coeff_monomial(m) for m in (R**4,R**2*T**2,R**2*Z**2,T**4,T**2*Z**2,Z**4)]
    a,b,c0,d,e,f=c
    M=sp.Matrix(((2*a,b,c0),(b,2*d,e),(c0,e,2*f)))
    diagonal=[M[i,i] for i in range(3)]
    dual=[M.adjugate()[i,i] for i in range(3)]
    determinant=M.det()
    events=set()
    for w in [*diagonal,*dual,determinant]:
        for phi,_ in sp.factor_list(w,P)[1]:
            events.add(sp.Poly(phi,P,domain=sp.QQ).monic())

    def test(phi):
        vanish=lambda w:sp.Poly(w,P,domain=sp.QQ).rem(phi).is_zero if phi is not None else w==0
        if vanish(determinant):
            return "degenerate conic"
        tangents=[vanish(w) for w in dual]
        branch=2*(3-sum(tangents))
        for i,w in enumerate(diagonal):
            j,k=[h for h in range(3) if h!=i]
            if vanish(w) and not tangents[j] and not tangents[k]:
                branch-=1
        return branch-3 if branch>=3 else "not integral"

    return dict(generic_genus=test(None),special=[(str(phi.as_expr()),test(phi))
                for phi in sorted(events,key=str)])


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--singular",default="Singular")
    parser.add_argument("--omit",type=int,required=True)
    args=parser.parse_args()
    source=Path(__file__).with_name(f"quartic_reconstruct_{args.omit}.out")
    for line in source.read_text().splitlines():
        entry=json.loads(line)
        if "family" in entry:
            print(json.dumps({"mask":entry["mask"],**even_family(entry["family"])}),flush=True)
        else:
            data={"equation":entry["equation"],
                  "base_genus":genus_check(entry["equation"],args.singular)}
            if data["base_genus"]==0:
                data["singular_crossings"]=singular_crossings(sp.sympify(entry["equation"]))
            print(json.dumps(data),flush=True)
