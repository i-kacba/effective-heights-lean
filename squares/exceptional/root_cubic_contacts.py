#!/usr/bin/env python3
"""Contact systems for cubics with a low-genus nine-root component."""

import json
from collections import Counter
from itertools import combinations_with_replacement, product

from flint import fmpz_mat, nmod_mat

from cubic_incidence import MONS, direction, partial, restriction
from geometry_orbits import canonical
from root_conic_contacts import CELLS, setup


PRIME=1000003


def canonical_contacts(points):
    images=[]
    for swap,st,sz in product((False,True),(-1,1),(-1,1)):
        perm=[CELLS.index((1,st*(j if swap else i),sz*(i if swap else j)))
              for _,i,j in CELLS]
        transformed=[]
        for (r,t,z),contacts in points:
            p=canonical((r,st*(z if swap else t),sz*(t if swap else z)))
            transformed.append((p,tuple(sorted((perm[i],v) for i,v in contacts))))
        images.append(tuple(sorted(transformed)))
    return min(images)


def contact_options():
    cases=[]
    for P,lines in setup():
        rows=tuple(sorted(lines))
        cases.append((P,tuple((i,1) for i in rows),sum(1<<j for j in rows)))
        if len(rows)==3:
            for h in rows:
                cases.append((P,tuple((i,2 if i==h else 1) for i in rows),
                              sum(1<<j for j in rows if j!=h)))
    return cases


def systems():
    counts=Counter()
    options=contact_options()
    orbits=set()
    for k in (3,4):
        for selected in combinations_with_replacement(options,k):
            mask=0
            loads=[0]*9
            visit=Counter(P for P,_,_ in selected)
            if max(visit.values())>2 or k-len(visit)>1:
                continue
            for _,contacts,bits in selected:
                mask^=bits
                for j,v in contacts:
                    loads[j]+=v
            if max(loads)>3 or mask.bit_count()<9-(4-k):
                continue
            counts["incidence_choices"]+=1
            canonical_key=canonical_contacts([(P,cv) for P,cv,_ in selected])
            orbits.add(canonical_key)
    counts["incidence_orbits"]=len(orbits)
    survivors=[]
    for key in sorted(orbits):
        selected={}
        singular=[]
        for P,data in key:
            if P in selected:
                singular.append(P)
            row=selected.setdefault(P,Counter())
            for i,v in data:
                row[i]+=v
        rows=[]
        on_line=[[] for _ in CELLS]
        for P,cs in sorted(selected.items()):
            for j,k in sorted(cs.items()):
                q=direction(CELLS[j],P)
                rows.extend(restriction(P,q,h) for h in range(k))
                on_line[j].append((P,k))
        for P in singular:
            rows.extend(partial(P,j) for j in range(3))
        if nmod_mat(rows,PRIME).rank()==len(MONS):
            counts["full_modular_rank"]+=1
            continue
        kernel,n=fmpz_mat(rows).nullspace()
        if not n:
            counts["full_exact_rank"]+=1
            continue
        basis=[[int(kernel[j,i]) for j in range(len(MONS))] for i in range(n)]
        residual=[]
        for j,contacts in enumerate(on_line):
            if sum(k for _,k in contacts)==1:
                (P,_),=contacts
                q=direction(CELLS[j],P)
                residual.append([restriction(P,q,k) for k in (1,2,3)])
        survivors.append(dict(contacts=key,singular=singular,basis=basis,residual=residual))
    return survivors,counts


if __name__=="__main__":
    survivors,counts=systems()
    for i,entry in enumerate(survivors):
        print(json.dumps({"system":i,**entry}))
    print(json.dumps({"counts":counts,"dimension":Counter(len(x["basis"]) for x in survivors)}))
