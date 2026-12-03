#!/usr/bin/env python3
"""Linear sign gluing for quartics square on all nine cell lines."""

import argparse
import json
from collections import Counter
from itertools import combinations, product

from flint import fmpz_mat, nmod_mat

from geometry_orbits import canonical, cross


CELLS = [(1,i,j) for i,j in product((-1,0,1),repeat=2)]
PRIME = 1000003


def chart():
    points = {}
    for i,j in combinations(range(9),2):
        P = canonical(cross(CELLS[i],CELLS[j]))
        points.setdefault(P,set()).update((i,j))
    # All lines have coefficient one on r, so t,z are coordinates
    # on each line and the evaluation triple is the same at a crossing.
    edges = []
    seen = [{j} for j in range(9)]
    for P,lines in sorted(points.items()):
        _,t,z = P
        values = (t*t,t*z,z*z)
        i,*others = sorted(lines)
        for j in others:
            fix = seen[i] != seen[j]
            component = seen[i]|seen[j]
            for h in component:
                seen[h]=component
            plus, minus = [0]*27, [0]*27
            plus[3*i:3*i+3] = minus[3*i:3*i+3] = values
            plus[3*j:3*j+3] = [-v for v in values]
            minus[3*j:3*j+3] = values
            edges.append((plus,minus,fix))
    assert len(edges)==28 and sum(fix for _,_,fix in edges)==8
    return points,edges


def row_system(edges,mask):
    rows = []
    for plus,minus,fix in edges:
        rows.append(minus if not fix and mask&1 else plus)
        if not fix:
            mask >>= 1
    return rows


def forced_crossings(points,kernel,dimension):
    forced=[]
    for P,ix in points.items():
        _,t,z = P
        i=min(ix)
        coeffs = (t*t,t*z,z*z)
        if all(not sum(a*kernel[3*i+k,j] for k,a in enumerate(coeffs))
               for j in range(dimension)):
            forced.append(P)
    return forced


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start",type=int,default=0)
    parser.add_argument("--count",type=int,default=2**20)
    parser.add_argument("--witnesses",action="store_true")
    args=parser.parse_args()
    start,end=args.start,args.start+args.count
    if not 0 <= start <= end <= 2**20:
        parser.error("range outside the 20 free edge signs")
    points,edges=chart()
    counts=Counter()
    dims=Counter()
    for mask in range(start,end):
        rows=row_system(edges,mask)
        if nmod_mat(rows,PRIME).rank()==27:
            counts["full_modular_rank"]+=1
            continue
        kernel,n=fmpz_mat(rows).nullspace()
        if not n:
            counts["full_exact_rank"]+=1
            continue
        forced=forced_crossings(points,kernel,n)
        if len(forced)>3:
            counts["too_many_singular_points"]+=1
            continue
        counts["needs_quadratic_gluing"]+=1
        dims[n]+=1
        if args.witnesses:
            print(json.dumps({"mask":mask,"dimension":n,"forced_singular":forced,
                              "basis":[[int(kernel[j,i]) for j in range(27)]
                                       for i in range(n)]}),flush=True)
    print(json.dumps({"range":[start,end],"counts":counts,"dimension":dims}),flush=True)


if __name__=="__main__":
    main()
