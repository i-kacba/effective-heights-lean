#!/usr/bin/env python3
"""Characteristic-zero restrictions for the surviving mixed contact kernels."""

import argparse
import json
from itertools import combinations
from math import prod
from pathlib import Path
from subprocess import TimeoutExpired, run

import sympy as sp
from flint import fmpq_mat
from sympy.polys.domains import QQ
from sympy.polys.matrices import DomainMatrix

from geometry_orbits import branch_data
from quartic_mixed_jet import TERMS, independent, restriction
from quartic_mixed_screen import choose_prime, coordinates, layout


def multiply(a,b,zero):
    answer=[zero]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                answer[i+j]+=x*y
    return answer


def radicals(hs,p):
    expo={h:{int(l):int(k) for l,k in sp.factorint(h).items()} for h in hs}
    primes={l for d in expo.values() for l,k in d.items() if k%2}
    field=QQ.algebraic_field(*(sp.sqrt(l) for l in sorted(primes))) if primes else QQ
    in_mod={l:int(sp.sqrt_mod(l,p)) if sp.sqrt_mod(l,p) is not None else None for l in primes}
    if any(v is None for v in in_mod.values()):
        # The prime need only split the generated square classes. Choose an
        # orientation by solving their values in the group of square signs.
        raise ArithmeticError(("prime does not split a primitive radical",p,primes))
    _,values=choose_prime(hs)
    roots={}
    for h,qs in expo.items():
        factor=prod(l**(k//2) for l,k in qs.items() if l!=-1)
        expr=sp.Integer(factor)*sp.prod(sp.sqrt(l) for l,k in qs.items() if k%2)
        reduction=factor*prod(in_mod[l] for l,k in qs.items() if k%2)%p
        assert reduction in (values[h],-values[h]%p)
        roots[h]=field.from_sympy(expr if reduction==values[h] else -expr)
    return field,roots


def row_choices(pattern,prime):
    offsets,hs,contacts=layout(pattern)
    field,sqrt=radicals(hs,prime)
    result=[]
    dim=pattern["dimension"]
    for first,second,fix in contacts:
        rows=[]
        for i,k,value in (first,second):
            row=[field.zero]*dim
            row[offsets[i]:offsets[i]+len(value)]=[sqrt[k]*field.convert(v) for v in value]
            rows.append(row)
        a,b=rows
        result.append((tuple(u-v for u,v in zip(a,b)),tuple(u+v for u,v in zip(a,b)),fix))
    return field,result


def kernel(rows,sign,width,K):
    actual=[]
    for plus,minus,fix in rows:
        actual.append(list(minus if sign&1 and not fix else plus))
        if not fix:
            sign>>=1
    matrix=DomainMatrix(actual,(len(actual),width),K)
    return matrix.nullspace(divide_last=True).to_list()


def multipliers(pattern):
    _,points=branch_data()
    odd={tuple(l):{tuple(P) for P in ps} for l,ps in pattern["odd"]}
    must=set().union(*odd.values())
    Hs=[]
    widths=[]
    for l,k in pattern["loads"]:
        l=tuple(l)
        H=[1]
        for point in sorted(must):
            if l in points[point]:
                x,y=coordinates(l,point)
                for _ in range(1 if point in odd.get(l,()) else 2):
                    H=multiply(H,[x,-y],0)
        Hs.append(H)
        widths.append(3-k//2)
    return Hs,widths


def restrict(v,Hs,widths,K):
    answer=[]
    start=0
    for H,w in zip(Hs,widths):
        q=list(v[start:start+w][::-1])
        block=multiply([K.convert(h) for h in H],multiply(q,q,K.zero),K.zero)
        assert len(block)==5
        answer.extend(block[::-1])
        start+=w
    return answer


def vector_matrix(M,K):
    return [[K.convert(QQ(int(M[i,j].numerator),int(M[i,j].denominator)))
             for j in range(M.ncols())] for i in range(M.nrows())]


def dot(a,b,K):
    return sum((x*y for x,y in zip(a,b) if x and y),K.zero)


def kstring(value,K,alpha):
    if K==QQ:
        return str(value)
    return polynomial_string(value.to_list(),alpha)


def polynomial_string(coefficients,variable):
    n=len(coefficients)-1
    return "+".join(f"({c})*{variable}^{n-j}" for j,c in enumerate(coefficients) if c) or "0"


def exact_system(basis,forms,parts,K,singular,seconds):
    n=len(basis)
    alpha=sp.Symbol("a")
    if n==1:
        if any(forms[0]):
            return {"status":"incompatible restrictions"}
        return {"status":"point"}
    var=[f"u{i}" for i in range(n)]
    monomials=[f"{v}^2" for v in var]+[f"{var[i]}*{var[j]}" for i,j in combinations(range(n),2)]
    terms=lambda co:"+".join(f"({kstring(v,K,alpha)})*{m}" for v,m in zip(co,monomials) if v) or "0"
    row=lambda co:"+".join(f"({kstring(v,K,alpha)})*{m}" for v,m in zip(co,var) if v) or "0"
    if K==QQ:
        prefix='ring Q=0,('+','.join(var)+'),dp;'
    else:
        prefix='ring Q=(0,a),('+','.join(var)+'),dp;'
    code=['LIB "elim.lib";',prefix]
    if K!=QQ:
        code.append(f"minpoly={polynomial_string(K.mod.to_list(),alpha)};")
    code.extend(['printlevel=-1;',f'ideal I={",".join(terms(x) for x in zip(*forms))};'])
    for a,b in parts:
        generators=",".join(row(co) for co in zip(*(v[a:b] for v in basis)))
        code.append(f'if (I[1]!=1) {{ I=sat(I,ideal({generators}))[1]; }}')
    code.extend(['I=std(I);','print("DIM="+string(dim(I)));',
                 'print("BASIS="+string(I));','quit;'])
    try:
        re=run([singular,"-q","--no-rc"],input="\n".join(code)+"\n",
               text=True,capture_output=True,check=True,timeout=seconds)
    except TimeoutExpired:
        return {"status":"timeout"}
    if "error occurred" in re.stdout or re.stderr:
        raise ArithmeticError(re.stdout+re.stderr)
    d,=[int(l[4:]) for l in re.stdout.splitlines() if l.startswith("DIM=")]
    if d<0:
        return {"status":"empty"}
    return {"status":"residual","dimension":d,
            "basis":[l[6:] for l in re.stdout.splitlines() if l.startswith("BASIS=")]}


def solve(entry,pattern,binary,seconds):
    p=entry["prime"]
    K,rows=row_choices(pattern,p)
    Hs,widths=multipliers(pattern)
    parts=[(sum(widths[:i]),sum(widths[:i+1])) for i in range(len(widths))]
    line_rows=restriction([tuple(l) for l,_ in pattern["loads"]])
    ids,_=independent(line_rows,p)
    inv=fmpq_mat([line_rows[i] for i in ids]).inv()
    interp=vector_matrix(fmpq_mat(line_rows)*inv,K)
    coeff_matrix=vector_matrix(inv,K)
    cache={}
    counts={}
    candidates=[]
    for sign,_ in entry["jet_survivors"]:
        B=kernel(rows,sign,pattern["dimension"],K)
        key=tuple(tuple(v) for v in B)
        if key in cache:
            status=cache[key]
        elif not B:
            status="full exact rank"
        elif any(not any(any(v[a:b]) for v in B) for a,b in parts):
            status="forced line"
        else:
            samples=[restrict(v,Hs,widths,K) for v in B]
            D=list(samples)
            for i,j in combinations(range(len(B)),2):
                v=[x+y for x,y in zip(B[i],B[j])]
                D.append([x-y-z for x,y,z in zip(restrict(v,Hs,widths,K),samples[i],samples[j])])
            def fit(v,M):
                return [dot(row,[v[i] for i in ids],K) for row in M]
            cond=[[x-y for x,y in zip(v,fit(v,interp))] for v in D]
            result=exact_system(B,cond,parts,K,binary,seconds)
            status=result["status"]
            if status in ("point","residual"):
                coefficients=[fit(v,coeff_matrix) for v in D]
                candidates.append({"sign":sign,**result,
                    "quartic_coefficients":[[str(K.to_sympy(v)) for v in col] for col in coefficients]})
        cache[key]=status
        counts[status]=counts.get(status,0)+1
    return dict(system=entry["system"],mask=entry["mask"],counts=counts,
                distinct_kernels=len(cache),candidates=candidates)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--system",type=int)
    parser.add_argument("--singular",default="Singular")
    parser.add_argument("--timeout",type=float,default=5)
    args=parser.parse_args()
    base=Path(__file__).parent
    inputs=[json.loads(l)["patterns"] for l in base.joinpath("quartic_mixed_masks.out").read_text().splitlines()]
    for line in base.joinpath("quartic_mixed_jet.out").read_text().splitlines():
        entry=json.loads(line)
        if entry["jet_survivors"] and (args.system is None or entry["system"]==args.system):
            pattern=next(q for q in inputs[entry["system"]] if q["mask"]==entry["mask"])
            print(json.dumps(solve(entry,pattern,args.singular,args.timeout)),flush=True)
