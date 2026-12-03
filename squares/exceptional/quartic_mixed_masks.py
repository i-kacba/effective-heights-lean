#!/usr/bin/env python3
"""Aggregate odd-contact patterns for the nine six-mark block systems."""

import argparse
import json
from collections import Counter

from cubic_incidence import systems
from geometry_orbits import branch_data


def affine_space(rows,width):
    pivots={}
    low=(1<<width)-1
    for row in rows:
        while row&low:
            p=(row&low).bit_length()-1
            if p not in pivots:
                pivots[p]=row
                break
            row^=pivots[p]
        else:
            if row:
                return None,[]
    particular=0
    for j,row in sorted(pivots.items()):
        if ((row&particular).bit_count()^(row>>width))&1:
            particular|=1<<j
    vectors=[]
    for i in range(width):
        if i in pivots:
            continue
        x=1<<i
        for j,row in sorted(pivots.items()):
            if (row&x).bit_count()%2:
                x|=1<<j
        vectors.append(x)
    return particular,vectors


def patterns(blocks,degree=4):
    line_mask,points=branch_data()
    bad=sorted(l for l,m in line_mask.items()
               if any(len({m>>i&1 for i in v})!=1 for v in blocks))
    incidences=[(P,l) for P,lines in sorted(points.items()) for l in bad if l in lines]
    rows=[]
    for P in points:
        for block in blocks:
            for k in block[1:]:
                rows.append(sum(1<<j for j,(Q,l) in enumerate(incidences)
                                if P==Q and (line_mask[l]>>k^line_mask[l]>>block[0])&1))
    for line in bad:
        rows.append(sum(1<<j for j,(_,l) in enumerate(incidences) if l==line)
                    +((degree%2)<<len(incidences)))
    particular,ker=affine_space(rows,len(incidences))
    if particular is None:
        return dict(blocks=blocks,parity_dimension=None,reductions={"inconsistent":1},patterns=[])
    bits=[particular]
    for v in ker:
        bits.extend(u^v for u in bits[:])
    results=[]
    reductions=Counter()
    for m in bits:
        odd={l:set() for l in bad}
        must_vanish=set()
        for j,(P,l) in enumerate(incidences):
            if m>>j&1:
                odd[l].add(P)
                must_vanish.add(P)
        if any(len(s)>degree for s in odd.values()):
            reductions["excess_odd_contact"]+=1
            continue
        load={l:len(odd[l])+2*sum(P in must_vanish and P not in odd[l] and l in ls
                                for P,ls in points.items()) for l in bad}
        if max(load.values())>degree:
            reductions["forced_zeros"]+=1
            continue
        if degree!=4:
            singular=sum(sum(l in ls and P not in odd[l] for l in bad)>=2
                         for P,ls in points.items() if P in must_vanish)
            if singular>(degree-1)*(degree-2)//2:
                reductions["forced_singular_points"]+=1
                continue
        results.append(dict(mask=m,odd=[[l,sorted(p)] for l,p in odd.items() if p],
                            dimension=sum((degree-k)//2+1 for k in load.values()),
                            loads=[[l,k] for l,k in load.items()]))
    return dict(blocks=blocks,parity_dimension=len(ker),reductions=reductions,
                patterns=results)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--degree",type=int,choices=(4,5),default=4)
    args=parser.parse_args()
    for b in systems():
        print(json.dumps(patterns(b,args.degree)))
