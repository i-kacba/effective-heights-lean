#!/usr/bin/env python3
"""Check reducibility after the exact mixed-block gluing."""

import json
from itertools import combinations
from pathlib import Path

import sympy as sp

from quartic_mixed_exact import radicals
from quartic_mixed_jet import TERMS
from quartic_mixed_screen import layout

R,T,Z=sp.symbols("r t z")


def factorizations(answer,extension):
    params=sp.symbols("u0:5")
    cols=answer["quartic_coefficients"]
    if len(cols)==1:
        params=()
        monomials=[1]
    else:
        n=next(n for n in range(2,6) if n*(n+1)//2==len(cols))
        params=params[:n]
        monomials=[u*u for u in params]+[u*v for u,v in combinations(params,2)]
    F=sp.expand(sum(m*sum(sp.sympify(c)*R**a*T**b*Z**d
                          for c,(a,b,d) in zip(col,TERMS))
                    for m,col in zip(monomials,cols)))
    if "basis" in answer:
        (equation,)=answer["basis"]
        alpha=sp.Symbol("a")
        G=sp.expand(sp.sympify(equation.replace("^","**")).subs(alpha,extension or 0))
        if sp.Poly(G,*params).total_degree()==1:
            hyperplanes=[G]
        else:
            _, factors=sp.factor_list(G,*params,extension=extension)
            hyperplanes=[v for v,_ in factors]
    else:
        hyperplanes=[None]
    conclusions=[]
    for H in hyperplanes:
        result=F
        if H is not None:
            hp=sp.Poly(H,*params,extension=extension)
            assert hp.total_degree()==1
            q=next(v for v in params if hp.coeff_monomial(v))
            coefficient=hp.coeff_monomial(q)
            result=sp.expand(F.subs(q,q-H/coefficient))
        if not result:
            conclusions.append({"status":"zero quartic"})
            continue
        active=[u for u in params if result.has(u)]
        forms=sp.Poly(result,*active).coeffs() if active else [result]
        G=None
        for form in forms:
            plane=sp.Poly(form,R,T,Z,extension=True)
            G=plane if G is None else sp.gcd(G,plane)
            if G.total_degree()==0:
                break
        if 0<G.total_degree()<4:
            conclusions.append({"status":"common plane factor","factor":str(G.as_expr())})
            continue
        if G.total_degree()==4:
            result=G.as_expr()
            active=[]
        if active:
            conclusions.append({"status":"family", "equation":str(result),
                                "parameters":list(map(str,active))})
            continue
        _,parts=sp.factor_list(result,R,T,Z,*active,extension=True)
        plane_parts=[(F,k) for F,k in parts if F.has(R,T,Z)]
        factors=[(str(F),int(k)) for F,k in plane_parts]
        status="reducible" if sum(k for _,k in plane_parts)>1 else "single factor"
        conclusions.append({"status":status,"factors":factors,"parameter_count":len(active)})
    return conclusions


if __name__=="__main__":
    base=Path(__file__).parent
    mask_data=[json.loads(line)["patterns"] for line in
               base.joinpath("quartic_mixed_masks.out").read_text().splitlines()]
    source=base.joinpath("quartic_mixed_exact.out")
    for line in source.read_text().splitlines():
        entry=json.loads(line)
        if not entry.get("candidates"):
            continue
        pattern=next(q for q in mask_data[entry["system"]] if q["mask"]==entry["mask"])
        _,hs,_=layout(pattern)
        K,_=radicals(hs,1009)
        extension=K.ext.as_expr() if hasattr(K,"ext") else None
        for record in entry["candidates"]:
            print(json.dumps({"system":entry["system"],"mask":entry["mask"],
                              "sign":record["sign"],"result":factorizations(record,extension)}),flush=True)
