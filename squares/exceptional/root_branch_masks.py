#!/usr/bin/env python3
"""Count bounded branch-support patterns on rational plane normalizations."""

import json
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import comb

from root_conic_contacts import CELLS, setup


def fixed_masks():
    points={}
    for P,lines in setup():
        for size in range(2,len(lines)+1):
            for subset in combinations(lines,size):
                points[sum(1<<j for j in subset)]=(P,lines)
    return points


def action_tables():
    tables=[]
    for swap,st,sz in product((False,True),(-1,1),(-1,1)):
        perm=[CELLS.index((1,st*(j if swap else i),sz*(i if swap else j)))
              for _,i,j in CELLS]
        tables.append([sum(1<<perm[j] for j in range(9) if x>>j&1) for x in range(512)])
    return tables


def pattern_counts(degree,with_masks=False):
    fixed=fixed_masks()
    possibilities=sorted(set(fixed)|{1<<j for j in range(9)})
    assert len(possibilities)==53
    actions=action_tables()
    counts=Counter()
    orbits=set()
    square_screen=set()
    for places in range(5):
        for candidate in combinations_with_replacement(possibilities,places):
            parity=0
            lower=[0]*9
            groups=Counter()
            for mask in candidate:
                parity^=mask
                if mask in fixed:
                    point,incidences=fixed[mask]
                    groups[point]+=1
                else:
                    incidences=[mask.bit_length()-1]
                for j in incidences:
                    lower[j]+=1 if mask>>j&1 else 2
            if parity!=511*(degree%2):
                continue
            counts["parity"]+=1
            if (max(lower)>degree
                or sum(comb(k,2) for k in groups.values())>(degree-1)*(degree-2)//2):
                continue
            counts["degree_and_delta"]+=1
            key=min(tuple(sorted(action[x] for x in candidate)) for action in actions)
            orbits.add(key)
            aggregate={}
            possible=0
            for mask in candidate:
                if mask in fixed:
                    point,_=fixed[mask]
                    aggregate[point]=aggregate.get(point,0)^mask
                else:
                    possible|=mask
            for mask in aggregate.values():
                possible|=mask
            if possible.bit_count()<=1:
                square_screen.add(key)
    result=dict(degree=degree,counts=counts,orbits_by_branch_places=Counter(map(len,orbits)),
                at_most_one_nonsquare_orbits=Counter(map(len,square_screen)))
    return (result,sorted(orbits-square_screen)) if with_masks else result


if __name__=="__main__":
    for degree in (3,4,5):
        print(json.dumps(pattern_counts(degree)),flush=True)
