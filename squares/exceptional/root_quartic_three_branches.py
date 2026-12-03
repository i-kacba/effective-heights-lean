#!/usr/bin/env python3
"""Quartic rational images with three root-cover branch places."""

import argparse
import json
from subprocess import run

import sympy as sp

from root_branch_masks import CELLS, pattern_counts


X,Y,a,b,c,v,w,h=sp.symbols("X Y a b c v w h")
SPECIAL=((X-Y)*Y*(a*X+Y)**2,
         X*Y*(b*X+(v-b)*Y)**2,
         X*(X-Y)*(w*X+c*Y)**2)


def masks():
    _,orbits=pattern_counts(4,with_masks=True)
    return [q for q in orbits if len(q)==3]


def square_equations(coords,forms):
    F=sp.Poly(sum(x*f for x,f in zip(coords,forms)),X,Y)
    A,B,C,D,E=(F.coeff_monomial(X**(4-j)*Y**j) for j in range(5))
    if not A:
        return [B,D*D-4*C*E]
    middle=4*A*C-B*B
    return [8*A*A*D-B*middle,64*A**3*E-middle**2]


def input_data(orbit):
    support=set(i for mask in orbit for i in range(9) if mask>>i&1)
    if len(support)==3 and all(x.bit_count()==2 for x in orbit):
        indices=[next(i for i in support if not mask>>i&1) for mask in orbit]
        return indices,SPECIAL,(a,b,c,v,w),["v*w"]
    assert len(support)==2 and sum(x.bit_count()==1 for x in orbit)==2
    i,j=sorted(support)
    k=next(n for n,L in enumerate(CELLS)
           if sp.Matrix([CELLS[i],CELLS[j],L]).det())
    forms=(X*Y*(a*X+b*Y)**2,(X-Y)*Y*(c*X+v*Y)**2,(X*X+w*X*Y+h*Y*Y)**2)
    return [i,j,k],forms,(a,b,c,v,w,h),["a,b","c,v"]


def check(orbit,binary):
    indices,forms,variables,inequations=input_data(orbit)
    support=set(i for mask in orbit for i in range(9) if mask>>i&1)
    rows=sp.Matrix([CELLS[i] for i in indices])
    assert rows.det()
    inv=rows.inv()
    residual=[list(sp.Matrix([L])*inv) for i,L in enumerate(CELLS) if i not in support]
    equations=[p for co in residual for p in square_equations(co,forms)]
    raw=[str(sp.Poly(e,*variables,domain=sp.QQ).clear_denoms()[1].as_expr()).replace("**","^")
         for e in equations]
    code=['LIB "elim.lib";',f'ring Q=0,({",".join(map(str,variables))}),dp;',
          'printlevel=-1;',f'ideal I={",".join(raw)};']
    code.extend(f'I=sat(I,ideal({p}))[1];' for p in inequations)
    code.extend(['I=std(I);','print("DIM="+string(dim(I)));',
                 'print("BASIS="+string(I));','quit;'])
    result=run([binary,"-q","--no-rc"],input="\n".join(code)+"\n",
               text=True,capture_output=True,check=True)
    if "error occurred" in result.stdout or result.stderr:
        raise ArithmeticError(result.stdout+result.stderr)
    (dimension,)= [int(line[4:]) for line in result.stdout.splitlines() if line.startswith("DIM=")]
    return dict(masks=orbit,cells=indices,dimension=dimension,
                basis=[line[6:] for line in result.stdout.splitlines() if line.startswith("BASIS=")])


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--singular",default="Singular")
    parser.add_argument("--orbit",type=int)
    args=parser.parse_args()
    for i,orbit in enumerate(masks()):
        if args.orbit is None or args.orbit==i:
            print(json.dumps({"orbit":i,**check(orbit,args.singular)}),flush=True)
