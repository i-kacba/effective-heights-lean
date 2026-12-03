#!/usr/bin/env python3
"""Burnside count for the sign assignments in the pure quartic screen."""

import json
from itertools import combinations, product

from geometry_orbits import canonical, cross


CELLS=[(1,i,j) for i,j in product((-1,0,1),repeat=2)]


def graph(kept=range(9)):
    points={}
    for i,j in combinations(kept,2):
        P=canonical(cross(CELLS[i],CELLS[j]))
        points.setdefault(P,set()).update((i,j))
    edges=[]
    components=[{i} for i in range(9)]
    for _,lines in sorted(points.items()):
        i,*others=sorted(lines)
        for j in others:
            tree=components[i]!=components[j]
            merged=components[i]|components[j]
            for h in merged:
                components[h]=merged
            edges.append((i,j,tree))
    return points,edges


def transport(mask,permutation,points,edges):
    labels={}
    edge_iter=iter(edges)
    for _,lines in sorted(points.items()):
        i,*others=sorted(lines)
        P=canonical(cross(CELLS[permutation[i]],CELLS[permutation[others[0]]]))
        labels[P]={permutation[i]:0}
        for j in others:
            old_i,old_j,tree=next(edge_iter)
            assert (i,j)==(old_i,old_j)
            labels[P][permutation[j]]=0 if tree else mask&1
            if not tree:
                mask>>=1
    tree=[[] for _ in range(9)]
    values=[]
    for i,j,fixed in edges:
        P=canonical(cross(CELLS[i],CELLS[j]))
        sign=labels[P][i]^labels[P][j]
        if fixed:
            tree[i].append((j,sign))
            tree[j].append((i,sign))
        else:
            values.append((i,j,sign))
    first=edges[0][0]
    gauge={first:0}
    pending=[first]
    while pending:
        i=pending.pop()
        for j,s in tree[i]:
            if j not in gauge:
                gauge[j]=gauge[i]^s
                pending.append(j)
    return sum((s^gauge[i]^gauge[j])<<k for k,(i,j,s) in enumerate(values))


def rank(rows):
    basis={}
    for row in rows:
        while row:
            pivot=row.bit_length()-1
            if pivot not in basis:
                basis[pivot]=row
                break
            row^=basis[pivot]
    return len(basis)


def main():
    points,edges=graph()
    fixed=[]
    for swap,st,sz in product((False,True),(-1,1),(-1,1)):
        perm=[CELLS.index((1,st*(j if swap else i),sz*(i if swap else j)))
              for _,i,j in CELLS]
        images=[transport(1<<k,perm,points,edges) for k in range(20)]
        assert rank(images)==20
        codimension=rank([(1<<k)^image for k,image in enumerate(images)])
        fixed.append(2**(20-codimension))
        print(json.dumps({"swap":swap,"signs":[st,sz],"fixed":fixed[-1]}))
    assert sum(fixed)%8==0
    print(json.dumps({"orbits":sum(fixed)//8}))


if __name__=="__main__":
    main()
