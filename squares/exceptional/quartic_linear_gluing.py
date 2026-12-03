#!/usr/bin/env python3
"""Split quartic contact gluing into linear systems and retain templates."""

import argparse
import json
from collections import Counter
from itertools import product
from math import gcd

from flint import fmpq_mat, fmpz_mat, nmod_mat

from pure_quartic_gluing import CELLS, PRIME, chart, row_system
from quartic_sign_orbits import graph, transport


def orbit_tables(kept):
    points,edges=graph(kept)
    bits=sum(not tree for _,_,tree in edges)
    split=bits//2
    result=[]
    for swap,st,sz in product((False,True),(-1,1),(-1,1)):
        perm=[CELLS.index((1,st*(j if swap else i),sz*(i if swap else j)))
              for _,i,j in CELLS]
        if {perm[i] for i in kept}!=set(kept):
            continue
        images=[transport(1<<k,perm,points,edges) for k in range(bits)]
        halves=[]
        for half in (images[:split],images[split:]):
            table=[0]
            for col in half:
                table.extend(x^col for x in table[:])
            halves.append(table)
        result.append(halves)
    return split,result


def add_rows(rows,vector,start,multiplier):
    rows[start:start+3]=[multiplier*x for x in vector]


def graph_constraints(points,rows):
    edge=0
    crosses=[]
    jets={}
    for P,lines in sorted(points.items()):
        _,t,z=P
        i,*others=sorted(lines)
        values=(t*t,t*z,z*z)
        base=[0]*27
        add_rows(base,values,3*i,1)
        crosses.append((P,base))
        if len(others)==2:
            ids=[i,*others]
            assert len(ids)==3
            signs=[1,*[next(-value for value in rows[edge+k][3*j:3*j+3] if value)/next(v for v in values if v)
                     for k,j in enumerate(others)]]
            # At z=0 fix t and differentiate in z. Else fix z and differentiate in t.
            ax=1 if z else 2
            a,b,c=(CELLS[j][ax] for j in ids)
            derivative=(2*t,z,0) if z else (0,t,2*z)
            jet=[0]*27
            for j,s,cj in zip(ids,signs,(b-c,c-a,a-b)):
                add_rows(jet,derivative,3*j,int(s)*cj)
            jets[P]=jet
        edge+=len(others)
    return crosses,jets


def restriction_matrix(degree):
    from math import comb

    terms=[(a,b,degree-a-b) for a in range(degree,-1,-1)
           for b in range(degree-a,-1,-1)]
    rows=[]
    for _,i,j in CELLS:
        for k in range(degree+1):
            row=[]
            for a,b,c in terms:
                h=k-c
                row.append(comb(a,h)*(-i)**(a-h)*(-j)**h if 0<=h<=a else 0)
            rows.append(row)
    return terms,rows


def independent_rows(rows,n):
    ids=[]
    for i,row in enumerate(rows):
        trial=ids+[i]
        if nmod_mat([rows[j] for j in trial],PRIME).rank()==len(trial):
            ids=trial
        if len(ids)==n:
            return ids,fmpq_mat([rows[j] for j in ids]).inv()
    raise ArithmeticError("restriction is not injective")


def evaluate(row,basis):
    return [sum(a*b for a,b in zip(row,v)) for v in basis]


def cut(basis,lambdas):
    pivot=next(i for i,v in enumerate(lambdas) if v)
    ref=basis[pivot]
    vectors=[]
    for i,v in enumerate(basis):
        if i!=pivot:
            w=[lambdas[pivot]*b-lambdas[i]*a for a,b in zip(ref,v)]
            factor=gcd(*w)
            vectors.append([x//factor for x in w])
    return vectors


def vanishes_on_line(basis,kept):
    return any(all(not any(v[3*i:3*i+3]) for v in basis) for i in kept)


def global_square(basis,quad,ids,inv,kept):
    B=fmpq_mat(basis).transpose()
    M=fmpq_mat(quad)
    for eps in ((1,1,1),(1,1,-1),(1,-1,1),(1,-1,-1)):
        signs=dict(zip(kept[:3],eps))
        weights=fmpq_mat([[signs[i//3]*int(B[i,j]) for j in range(len(basis))] for i in ids])
        C=M*inv*weights
        if all(any(all(C[i,j]==s*B[i,j] for j in range(len(basis)) for i in range(k,k+3))
                   for s in (-1,1)) for k in (3*i for i in kept)):
            return True
    return False


def templates(basis,crosses,jets,counts,kept):
    if not basis:
        counts["zero_system"]+=1
        return
    if vanishes_on_line(basis,kept):
        counts["forced_cell_line"]+=1
        return
    zero={P for P,row in crosses if not any(evaluate(row,basis))}
    if len(zero)>3:
        counts["too_many_singular_points"]+=1
        return
    for P,row in crosses:
        if P not in jets or P in zero:
            continue
        d=evaluate(jets[P],basis)
        if any(d):
            first=cut(basis,evaluate(row,basis))
            second=cut(basis,d)
            yield from templates(first,crosses,jets,counts,kept)
            if second!=first:
                yield from templates(second,crosses,jets,counts,kept)
            return
    yield basis


def run(start,end,witnesses,kept):
    points,edges=chart(kept)
    split,action=orbit_tables(kept)
    _,quad=restriction_matrix(2)
    anchors=[3*i+j for i in kept[:3] for j in range(3)]
    small_ids,inv=independent_rows([quad[i] for i in anchors],6)
    ids=[anchors[i] for i in small_ids]
    zero_rows=[[int(j==3*i+k) for j in range(27)]
               for i in range(9) if i not in kept for k in range(3)]
    counts=Counter()
    dims=Counter()
    for mask in range(start,end):
        a,b=mask&((1<<split)-1),mask>>split
        if any(lo[a]^hi[b]<mask for lo,hi in action):
            continue
        counts["orbits"]+=1
        rows=row_system(edges,mask)+zero_rows
        if nmod_mat(rows,PRIME).rank()==27:
            counts["full_modular_rank"]+=1
            continue
        K,n=fmpz_mat(rows).nullspace()
        if not n:
            counts["full_exact_rank"]+=1
            continue
        B=[[int(K[j,i]) for j in range(27)] for i in range(n)]
        crosses,jets=graph_constraints(points,rows)
        for basis in templates(B,crosses,jets,counts,kept):
            if global_square(basis,quad,ids,inv,kept):
                counts["identically_square"]+=1
                continue
            counts["remaining_templates"]+=1
            dims[len(basis)]+=1
            if witnesses:
                print(json.dumps({"mask":mask,"basis":basis}))
    print(json.dumps({"range":[start,end],"counts":counts,"dimension":dims}),flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start",type=int,default=0)
    parser.add_argument("--count",type=int)
    parser.add_argument("--omit",type=int,choices=range(9))
    parser.add_argument("--witnesses",action="store_true")
    args=parser.parse_args()
    kept=tuple(i for i in range(9) if i!=args.omit)
    _,edges=chart(kept)
    limit=1<<sum(not fixed for _,_,fixed in edges)
    end=limit if args.count is None else args.start+args.count
    if not 0<=args.start<=end<=limit:
        parser.error("range outside the free edge signs")
    run(args.start,end,args.witnesses,kept)


if __name__=="__main__":
    main()
