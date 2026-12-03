#!/usr/bin/env python3
"""Split-prime rank screen for nonzero mixed-block contact masks."""

import argparse
import json
from collections import Counter
from math import prod
from pathlib import Path

from flint import nmod_mat
from sympy import nextprime, sqrt_mod

from geometry_orbits import branch_data


def coordinates(line,point):
    r,t,z=point
    if line[0]:
        return t,z
    return (r,z) if line[1] else (r,t)


def hyperplane(line,root,point):
    x,y=coordinates(line,point)
    a,b=coordinates(line,root)
    return a*y-b*x


def layout(pattern):
    _,points=branch_data()
    odd={tuple(l):{tuple(P) for P in ps} for l,ps in pattern["odd"]}
    must=set().union(*odd.values())
    lines=[tuple(l) for l,_ in pattern["loads"]]
    widths=[3-k//2 for _,k in pattern["loads"]]
    starts=[sum(widths[:i]) for i in range(len(widths))]
    squares=set()
    contacts=[]
    components=[{i} for i in range(len(lines))]
    for P,ls in sorted(points.items()):
        if P in must:
            continue
        at=[]
        for i,l in enumerate(lines):
            if l not in ls:
                continue
            x,y=coordinates(l,P)
            H=prod(hyperplane(l,Q,P) for Q in odd.get(l,()))
            H*=prod(hyperplane(l,Q,P)**2 for Q in must if Q not in odd.get(l,()) and l in points[Q])
            assert H
            values=[x**(widths[i]-1-j)*y**j for j in range(widths[i])]
            squares.add(H)
            at.append((i,H,values))
        if not at:
            continue
        i,*others=at
        for j in others:
            a,b=i[0],j[0]
            merged=components[a]|components[b]
            fix=components[a]!=components[b]
            for h in merged:
                components[h]=merged
            contacts.append((i,j,fix))
    return starts,squares,contacts


def choose_prime(hs):
    prime=1009
    for _ in range(5000):
        if all(pow(h%prime,(prime-1)//2,prime)==1 for h in hs):
            return prime,{h:int(sqrt_mod(h,prime)) for h in hs}
        prime=int(nextprime(prime))
    raise ArithmeticError("no split prime in the search interval")


def report(pattern,cap,list_masks):
    starts,squares,contacts=layout(pattern)
    bits=sum(not fix for _,_,fix in contacts)
    d=pattern["dimension"]
    result=dict(mask=pattern["mask"],dimension=d,free_signs=bits)
    if 2**bits>cap:
        return dict(**result,status="budget")
    prime,roots=choose_prime(squares)
    rows=[]
    for i,j,fix in contacts:
        a,ha,va=i
        b,hb,vb=j
        v=[0]*d
        w=[0]*d
        v[starts[a]:starts[a]+len(va)]=[roots[ha]*x%prime for x in va]
        w[starts[b]:starts[b]+len(vb)]=[roots[hb]*x%prime for x in vb]
        rows.append((tuple(x-y for x,y in zip(v,w)),tuple(x+y for x,y in zip(v,w)),fix))
    full=0
    survivors=[]
    for m in range(1<<bits):
        matrix=[]
        state=m
        for plus,minus,fix in rows:
            matrix.append(minus if state&1 and not fix else plus)
            if not fix:
                state>>=1
        rank=nmod_mat(matrix,prime).rank() if matrix else 0
        if rank==d:
            full+=1
        else:
            survivors.append((m,d-rank))
    result.update(prime=prime,full_rank=full,residual_rank=Counter(n for _,n in survivors))
    if list_masks:
        result["surviving_signs"]=survivors
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--system",type=int)
    parser.add_argument("--cap",type=int,default=65536)
    parser.add_argument("--witnesses",action="store_true")
    args=parser.parse_args()
    source=Path(__file__).with_name("quartic_mixed_masks.out")
    for i,line in enumerate(source.read_text().splitlines()):
        if args.system is not None and args.system!=i:
            continue
        for pattern in json.loads(line)["patterns"]:
            if pattern["odd"]:
                print(json.dumps({"system":i,**report(pattern,args.cap,args.witnesses)}),flush=True)
