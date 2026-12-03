#!/usr/bin/env python3
"""Certify independence of root-cover square classes by smooth local points."""

import argparse
import json
import sys
from itertools import product
from pathlib import Path

import sympy as sp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"effective"))
from curves import boundary_factor, components


CELLS=[(i,j) for i,j in product((-1,0,1),repeat=2) if i or j]


def point_masks(f,p):
    terms=[(int(i),int(j),int(c)%p) for (i,j),c in f.terms()]
    powers=[[pow(a,k,p) for k in range(f.total_degree()+1)] for a in range(p)]
    squares={x*x%p for x in range(1,p)}
    for d,s in product(range(p),repeat=2):
        if not d or not s:
            continue
        values=[(1+i*s+j*d)%p for i,j in CELLS]
        if 0 in values:
            continue
        U,V=powers[d],powers[s]
        if sum(c*U[i]*V[j] for i,j,c in terms)%p:
            continue
        fd=sum(i*c*U[i-1]*V[j] for i,j,c in terms if i)
        fs=sum(j*c*U[i]*V[j-1] for i,j,c in terms if j)
        if fd%p or fs%p:
            ordinate_class=d*(1-s)*((1-s)**2-d*d)%p
            yield (d,s),sum(1<<l for l,w in enumerate(values+[ordinate_class]) if w not in squares)


def insert(row,pivots):
    while row:
        pivot=row.bit_length()-1
        if pivot not in pivots:
            pivots[pivot]=row
            return True
        row^=pivots[pivot]
    return False


def rank_certificate(f,cap):
    pivots={}
    augmented={}
    witness=[]
    # Differences are taken at a common prime, since the descended
    # constant may have different quadratic characters at other primes.
    for p in sp.primerange(5,cap+1):
        p=int(p)
        masks=point_masks(f,p)
        first=next(masks,None)
        if first is None:
            continue
        for point,mask in masks:
            initial=first[1]^mask
            new_root=insert(initial&255,pivots)
            new_augmented=insert(initial,augmented)
            if new_root or new_augmented:
                witness.append([p,first[0],point,initial])
        if len(pivots)==5 or (len(pivots)==4 and len(augmented)==5):
            break
    return dict(rank_lower_bound=len(pivots),augmented_rank_lower_bound=len(augmented),
                ordinate_outside_root_span=(len(augmented)>len(pivots)),witness=witness)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile",nargs=3,type=int)
    parser.add_argument("--prime-cap",type=int,default=59)
    args=parser.parse_args()
    for f,k in components(tuple(args.profile)):
        if not boundary_factor(f):
            print(json.dumps({"profile":args.profile,"plane_degree":int(f.total_degree()),
                              **rank_certificate(f,args.prime_cap)}),flush=True)


if __name__=="__main__":
    main()
