#!/usr/bin/env python3
"""Binary square identities for four-branch rational plane images."""

import argparse
import json
from subprocess import TimeoutExpired, run
from time import monotonic

import sympy as sp

from root_branch_masks import CELLS, fixed_masks, pattern_counts


X,Y,L=sp.symbols("X Y l")
POINTS=(sp.S.Zero,sp.S.One,None,L)
FACTORS=(X,X-Y,Y,X-L*Y)


def system(masks,degree):
    fixed=fixed_masks()
    masks=sorted(masks,key=lambda x:(-x.bit_count(),x))
    odd=[[j for j,mask in enumerate(masks) if mask>>i&1] for i in range(9)]
    even=[[j for j,mask in enumerate(masks)
           if mask in fixed and i in fixed[mask][1] and j not in odd[i]]
          for i in range(9)]
    nonzero=[(i,j) for i in range(9) for j,mask in enumerate(masks)
             if mask in fixed and i not in fixed[mask][1]]
    normalization=next(iter(nonzero),None)
    variables=[L]
    root_coefficients=[]
    binary=[]
    for i in range(9):
        size=(degree-len(odd[i]))//2-len(even[i])
        assert size>=0
        q=list(sp.symbols(f"q{i}a:{size+1}"))
        if normalization is not None and normalization[0]==i:
            j=normalization[1]
            if POINTS[j] is None:
                q[0]=sp.S.One
                variables.extend(q[1:])
            else:
                variables.extend(q[:-1])
                q[-1]=1-sum(coef*POINTS[j]**(size-k) for k,coef in enumerate(q[:-1]))
        else:
            variables.extend(q)
        p=sum(coef*X**(size-k)*Y**k for k,coef in enumerate(q))
        p*=sp.prod(FACTORS[j] for j in even[i])
        F=sp.Poly(p*p*sp.prod(FACTORS[j] for j in odd[i]),X,Y)
        binary.append([F.coeff_monomial(X**(degree-k)*Y**k) for k in range(degree+1)])
        root_coefficients.append(q)
    equations=[]
    for i,(_,a,b) in enumerate(CELLS):
        equations.extend(F-(1-a-b)*R-a*T-b*Z for F,R,T,Z in
                         zip(binary[i],binary[4],binary[7],binary[5]))
    leading=[]
    for i,j in nonzero:
        q=root_coefficients[i]
        leading.append(q[0] if POINTS[j] is None else sum(
            coef*POINTS[j]**(len(q)-k-1) for k,coef in enumerate(q)))
    return variables,equations,root_coefficients,leading


def solve(masks,degree,binary,seconds):
    variables,equations,roots,nonzero=system(masks,degree)
    string=lambda f:str(f).replace("**","^")
    raw=[string(f) for f in equations if f!=0]
    factors=sorted({string(f) for f in nonzero if f not in (1,-1)})
    test=[",".join(map(string,p)) for p in roots]
    code=['LIB "elim.lib";',f'ring Q=0,({",".join(map(str,variables))}),dp;',
          'printlevel=-1;',f'ideal I={",".join(raw) or "0"};',
          'I=sat(I,ideal(l*(l-1)))[1];']
    code.extend(f'if (I[1]!=1) {{ I=sat(I,ideal({p}))[1]; }}' for p in factors+test)
    code.extend(['I=std(I);','print("DIM="+string(dim(I)));',
                 'print("GBSIZE="+string(size(I)));','quit;'])
    begin=monotonic()
    try:
        result=run([binary,"-q","--no-rc"],input="\n".join(code)+"\n",
                   text=True,capture_output=True,check=True,timeout=seconds)
    except TimeoutExpired:
        return dict(masks=masks,parameters=len(variables),status="timeout",seconds=seconds)
    assert not result.stderr and "error occurred" not in result.stdout, result.stdout+result.stderr
    (dimension,)= [int(line[4:]) for line in result.stdout.splitlines() if line.startswith("DIM=")]
    return dict(masks=masks,parameters=len(variables),dimension=dimension,
                seconds=round(monotonic()-begin,3),
                basis_size=[int(line[7:]) for line in result.stdout.splitlines()
                            if line.startswith("GBSIZE=")][0])


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--singular",default="Singular")
    parser.add_argument("--degree",type=int,choices=(4,5),default=4)
    parser.add_argument("--start",type=int,default=0)
    parser.add_argument("--count",type=int,default=200)
    parser.add_argument("--timeout",type=float,default=8)
    args=parser.parse_args()
    _,orbits=pattern_counts(args.degree,with_masks=True)
    four=[q for q in orbits if len(q)==4]
    for i,orbit in enumerate(four[args.start:args.start+args.count],args.start):
        print(json.dumps({"orbit":i,**solve(orbit,args.degree,args.singular,args.timeout)}),flush=True)
