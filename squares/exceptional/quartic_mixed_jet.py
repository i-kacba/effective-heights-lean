#!/usr/bin/env python3
"""Screen mixed sign kernels by all quartic restriction equations."""

import argparse
import json
from itertools import combinations
from math import comb
from pathlib import Path

from flint import nmod_mat, nmod_poly

from geometry_orbits import branch_data
from quartic_mixed_screen import choose_prime, coordinates, layout

TERMS=[(a,b,4-a-b) for a in range(4,-1,-1) for b in range(4-a,-1,-1)]


def restriction(lines):
    rows=[]
    for l in lines:
        for k in range(5):
            row=[]
            for a,b,c in TERMS:
                if l[0]:
                    j=k-c
                    u,v=-l[1]//l[0],-l[2]//l[0]
                    row.append(comb(a,j)*u**(a-j)*v**j if 0<=j<=a else 0)
                elif l[1]:
                    row.append(int(b==0 and c==k))
                else:
                    row.append(int(c==0 and b==k))
            rows.append(row)
    return rows


def independent(matrix,p):
    ids=[]
    for j in range(len(matrix)):
        trial=ids+[j]
        if nmod_mat([matrix[i] for i in trial],p).rank()==len(trial):
            ids=trial
        if len(ids)==15:
            return ids,nmod_mat([matrix[i] for i in ids],p).inv()
    raise ArithmeticError("no injective restriction matrix")


def value_rows(pattern,p):
    starts,values,contacts=layout(pattern)
    prime,roots=choose_prime(values)
    assert prime==p
    dim=pattern["dimension"]
    result=[]
    for a,b,fix in contacts:
        rows=[]
        for i,h,value in (a,b):
            row=[0]*dim
            row[starts[i]:starts[i]+len(value)]=[roots[h]*k%p for k in value]
            rows.append(row)
        plus,minus=rows
        result.append((tuple(x-y for x,y in zip(plus,minus)),
                       tuple(x+y for x,y in zip(plus,minus)),fix))
    return result


def select(rows,mask,p):
    matrix=[]
    for a,b,fix in rows:
        matrix.append(b if mask&1 and not fix else a)
        if not fix:
            mask>>=1
    return nmod_mat(matrix,p)


def fillers(pattern,p):
    _,points=branch_data()
    odd={tuple(l):{tuple(P) for P in ps} for l,ps in pattern["odd"]}
    must=set().union(*odd.values())
    multipliers=[]
    widths=[]
    for l,k in pattern["loads"]:
        l=tuple(l)
        H=nmod_poly([1],p)
        for point in sorted(must):
            if l not in points[point]:
                continue
            x,y=coordinates(l,point)
            H*=nmod_poly([x,-y],p)**(1 if point in odd.get(l,()) else 2)
        multipliers.append(H)
        widths.append(3-k//2)
    return multipliers,widths


def residual(v,Hs,widths,p,interp,ids):
    values=[]
    start=0
    for H,w in zip(Hs,widths):
        f=nmod_poly(list(v[start:start+w][::-1]),p)
        h=H*f*f
        values.extend(int(h[j]) for j in range(4,-1,-1))
        start+=w
    image=interp*nmod_mat([[values[i]] for i in ids],p)
    return tuple((values[i]-int(image[i,0]))%p for i in range(len(values)))


def may_have_solution(basis,evaluate,p):
    diagonal=[evaluate(v) for v in basis]
    cross=[]
    for i,j in combinations(range(len(basis)),2):
        a,b=basis[i],basis[j]
        image=evaluate([(x+y)%p for x,y in zip(a,b)])
        cross.append(tuple((w-x-y)%p for w,x,y in zip(image,diagonal[i],diagonal[j])))
    if len(basis)==1:
        return not any(diagonal[0])
    if len(basis)==2:
        if not any(diagonal[1]):
            return True
        g=nmod_poly([],p)
        for co in zip(diagonal[0],cross[0],diagonal[1]):
            g=g.gcd(nmod_poly(list(co),p))
            if g.degree()==0:
                return False
        return True
    matrix=nmod_mat(list(zip(*diagonal,*cross)),p)
    return matrix.rank()<len(diagonal)+len(cross)


def solve(entry,pattern):
    p=entry["prime"]
    lines=[tuple(l) for l,_ in pattern["loads"]]
    rows=restriction(lines)
    ids,inv=independent(rows,p)
    interp=nmod_mat(rows,p)*inv
    Hs,widths=fillers(pattern,p)
    eq=value_rows(pattern,p)
    cache={}
    possible=[]
    for sign,expected in entry["surviving_signs"]:
        K,n=select(eq,sign,p).nullspace()
        assert n==expected
        basis=tuple(tuple(int(K[j,i]) for j in range(K.nrows())) for i in range(n))
        if basis not in cache:
            cache[basis]=may_have_solution(
                basis,lambda v:residual(v,Hs,widths,p,interp,ids),p)
        if cache[basis]:
            possible.append((sign,n))
    return dict(system=entry["system"],mask=entry["mask"],prime=p,
                value_survivors=len(entry["surviving_signs"]),distinct_kernels=len(cache),
                jet_survivors=possible)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--system",type=int)
    args=parser.parse_args()
    base=Path(__file__).parent
    inputs=[json.loads(l)["patterns"] for l in base.joinpath("quartic_mixed_masks.out").read_text().splitlines()]
    for line in base.joinpath("quartic_mixed_screen.out").read_text().splitlines():
        entry=json.loads(line)
        if "surviving_signs" in entry and (args.system is None or entry["system"]==args.system):
            pattern=next(q for q in inputs[entry["system"]] if q["mask"]==entry["mask"])
            print(json.dumps(solve(entry,pattern)),flush=True)
