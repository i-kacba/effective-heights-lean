#!/usr/bin/env python3
"""Check rank of mixed contact families by specialized exact Wronskians."""

import argparse
import json
from itertools import combinations
from pathlib import Path
from subprocess import run

import sympy as sp

from quartic_root_checks import ranked
from geometry_orbits import branch_data

R,T,Z,P=sp.symbols("r t z p")
COLS=[(1,str(i)) for i in (-1,0,1)]+[("t",f"-r-({i})") for i in (-1,0,1)]
RAD=[]
for v in (-1,0,1):
    RAD.append("*".join(f"(r+({v})*t+({j}))" for j in (-1,0,1)))
for v in (-1,0,1):
    RAD.append("t*"+"*".join(f"(r+({j})*t+({v}))" for j in (-1,0,1)))


def fibre(F,indices,binary,slices):
    f=str(sp.Poly(F,R,T,P,domain=sp.QQ).clear_denoms()[1].as_expr()).replace("**","^")
    code=['ring Q=0,(r,t,p),dp;','short=0;',f'poly F={f};',
          'poly Fr=diff(F,r); poly Ft=diff(F,t);',
          'proc deriv(poly a) { return(Ft*diff(a,r)-Fr*diff(a,t)); }',
          'poly g,h,n,k; matrix M[3][3]; matrix A[3][3];']
    for i,j in enumerate(indices,1):
        a,b=COLS[j]
        code.extend([f'g={RAD[j]};','h=deriv(g);',f'n=Ft*({a})-Fr*({b});',
                     f'M[1,{i}]=g^2*n;','k=2*g*deriv(n)-h*n;',
                     f'M[2,{i}]=g*k;',f'M[3,{i}]=2*g*deriv(k)-3*h*k;'])
    for k,(var,value) in enumerate(slices):
        for i in range(1,4):
            for j in range(1,4):
                code.append(f'A[{i},{j}]=subst(M[{i},{j}],{var},{value});')
        code.extend([f'print("F{k}="+string(subst(F,{var},{value})));',
                     f'print("W{k}="+string(det(A)));'])
    code.append("quit;")
    result=run([binary,"-q","--no-rc"],input="\n".join(code)+"\n",
               text=True,capture_output=True,check=True)
    if "error occurred" in result.stdout or result.stderr:
        raise ArithmeticError(result.stdout+result.stderr)
    results=dict(line.split("=",1) for line in result.stdout.splitlines() if "=" in line)
    return [(var,sp.sympify(results[f"F{k}"].replace("^","**")),
             sp.sympify(results[f"W{k}"].replace("^","**")))
            for k,(var,_) in enumerate(slices)]


def guard_conditions(data):
    possible=sp.Poly(0,P,domain=sp.QQ)
    for var,F,W in data:
        if not F:
            continue
        x=R if var=="t" else T
        f=sp.Poly(F,x,domain=sp.QQ[P])
        w=sp.Poly(W,x,domain=sp.QQ[P])
        residual=w.prem(f)
        rem=sp.Poly(0,P,domain=sp.QQ)
        for coeff in residual.all_coeffs():
            rem=rem.gcd(sp.Poly(coeff,P,domain=sp.QQ))
        possible=possible.gcd(rem*sp.Poly(f.LC(),P,domain=sp.QQ))
    return possible


def survives_at(data,factor):
    field=sp.QQ if factor.degree()==1 else sp.QQ.algebraic_field(sp.CRootOf(factor,0))
    point=-factor.TC()/factor.LC() if factor.degree()==1 else field.ext.as_expr()
    for var,F,W in data:
        x=R if var=="t" else T
        f=sp.Poly(F.subs(P,point),x,domain=field)
        w=sp.Poly(W.subs(P,point),x,domain=field)
        if f and not w.rem(f).is_zero:
            return False
    return True


def gcd_family(F,indices,binary):
    slices=(("t",3),("t",5),("r",2),("r",4))
    data=[]
    possible=sp.Poly(0,P,domain=sp.QQ)
    witnesses=[]
    for triple in combinations(indices,3):
        data+=fibre(F,triple,binary,slices)
        possible=guard_conditions(data)
        witnesses.append((triple,str(possible.as_expr())))
        if possible.degree()==0:
            return {"tested_triples":witnesses,"possible":[]}
    if possible.is_zero:
        return {"tested_triples":witnesses,"positive_dimensional":True}
    return {"tested_triples":witnesses,"possible":[str(g.as_expr()) for g,_ in possible.factor_list()[1]
                                                  if survives_at(data,g)]}


def fixed_rank(F,indices,binary):
    if not F:
        return "zero equation"
    f=rational_polynomial(F.subs(Z,1),R,T).as_expr()
    for triple in combinations(indices,3):
        if ranked(f,3,binary,triple):
            return list(triple)
        data=fibre(f,triple,binary,(("t",3),("t",5),("r",2),("r",4)))
        if not survives_at(data,sp.Poly(P,P)):
            return list(triple)
    return None


def rational_polynomial(F,*variables):
    p=sp.Poly(F,*variables)
    if p.is_zero:
        return sp.Poly(0,*variables,domain=sp.QQ)
    normalized=sp.expand(p.as_expr()/p.LC())
    return sp.Poly(normalized,*variables,domain=sp.QQ).clear_denoms()[1]


def rational_family(F,params):
    for scale in (sp.S.One,sp.sqrt(2),sp.I,sp.I*sp.sqrt(2)):
        try:
            family=rational_polynomial(F.subs({params[0]:1,params[1]:P*scale}),R,T,Z,P)
            return family.as_expr(),str(scale)
        except sp.polys.polyerrors.CoercionFailed:
            continue
    raise ArithmeticError("family has no tested rational scaling")


def different_blocks(pattern,selected):
    line_mask,points=branch_data()
    odd={tuple(l):{tuple(Q) for Q in ps} for l,ps in pattern["odd"]}
    bad={tuple(l) for l,_ in pattern["loads"]}
    witness={}
    for k in set(range(6))-set(selected):
        for Q,ls in points.items():
            difference=lambda mask:(mask>>k^mask>>selected[0])&1
            known=sum(difference(line_mask[l]) for l in ls if Q in odd.get(l,()))
            if known%2 and not any(difference(line_mask[l]) for l in ls-bad):
                witness[k]=Q
                break
    assert len(witness)==6-len(selected)
    return witness


def check_parameter(F,parameter,indices,binary):
    g=sp.Poly(parameter,P,domain=sp.QQ)
    value=-g.TC()/g.LC() if g.degree()==1 else sp.CRootOf(g,0)
    f=sp.expand(F.subs(P,value))
    if not f:
        return dict(parameter=parameter,status="zero equation")
    _,factors=sp.factor_list(f,R,T,Z,extension=True)
    if sum(k for _,k in factors)>1:
        return dict(parameter=parameter,status="reducible",
                    factors=[(str(form),int(k)) for form,k in factors])
    return dict(parameter=parameter,status="remaining",equation=str(f),
                rank_witness=fixed_rank(f,indices,binary) if g.degree()==1 else None)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--singular",default="Singular")
    args=parser.parse_args()
    base=Path(__file__).parent
    masks=[json.loads(line) for line in base.joinpath("quartic_mixed_masks.out").read_text().splitlines()]
    source=base.joinpath("quartic_mixed_factor.out")
    seen=set()
    for line in source.read_text().splitlines():
        q=json.loads(line)
        block=masks[q["system"]]
        b=tuple(block["blocks"][0])
        pat=next(pattern for pattern in block["patterns"] if pattern["mask"]==q["mask"])
        separate=different_blocks(pat,b)
        for res in q["result"]:
            if res["status"]=="single factor":
                (equation,k),=res["factors"]
                key=b,equation
                if key in seen:
                    continue
                seen.add(key)
                F=sp.sympify(equation)
                print(json.dumps({"system":q["system"],"equation":equation,
                                  "rank_witness":fixed_rank(F,b,args.singular),
                                  "separating_crossings":separate}),flush=True)
            elif res["status"]=="family":
                params=sp.symbols(res["parameters"])
                assert len(params)==2
                F=sp.sympify(res["equation"])
                finite,scale=rational_family(F,params)
                key=b,str(finite)
                if key in seen:
                    continue
                seen.add(key)
                infinite=F.subs({params[0]:0,params[1]:1})
                data=gcd_family(finite.subs(Z,1),b,args.singular)
                refined=[check_parameter(finite,parameter,b,args.singular)
                         for parameter in data.get("possible",[])]
                print(json.dumps({"system":q["system"],"sign":q["sign"],"finite_family":str(finite),
                                  "parameter_scaling":scale,
                                  "infinity_witness":fixed_rank(infinite,b,args.singular),
                                  "infinity_equation":str(infinite),
                                  "separating_crossings":separate,"refined":refined,**data}),flush=True)
