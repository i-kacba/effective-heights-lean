#!/usr/bin/env python3
"""Enumerate contact systems for low-genus root covers of smooth plane conics."""

import argparse
import json
from collections import Counter
from itertools import combinations

from flint import fmpz_mat, nmod_mat

from geometry_orbits import canonical, cross
from root_genus import CELLS


P = 1000003
MONS = ((0,0),(0,1),(0,2),(1,0),(1,1),(2,0))


def restriction_row(point, direction=None):
    a,b,c = point
    r,t,z = direction if direction else (0,0,0)
    if direction is None:
        return (a*a,a*b,a*c,b*b,b*c,c*c)
    return (2*a*r,a*t+b*r,a*z+c*r,2*b*t,b*z+c*t,2*c*z)


def setup():
    points={}
    for i,j in combinations(range(9),2):
        x=canonical(cross(CELLS[i],CELLS[j]))
        points.setdefault(x,set()).update((i,j))
    return sorted(points.items(),key=lambda entry:(-len(entry[1]),entry[0]))


def orbit(points, flags):
    answer=set()
    for swap in (0,1):
        for neg_t in (-1,1):
            for neg_z in (-1,1):
                def image(p):
                    r,t,z=p
                    return canonical((r,neg_t*(z if swap else t),neg_z*(t if swap else z)))
                changed=tuple(sorted((image(point),image(line) if line else ())
                                     for point,line in points))
                answer.add((changed,tuple(sorted(map(image,flags)))))
    return min(answer)


def enumerate_systems():
    arrangement=setup()
    stats=Counter()
    systems={}
    loads=[0]*9
    tangent=[False]*9
    def visit(k,contacts,linear):
        if k==len(arrangement) or len(contacts)==4:
            even=[i for i,n in enumerate(loads) if n==0]
            one=loads.count(1)
            mandatory=(len(contacts)+one+2*len(even)-4+1)//2
            mandatory=max(0,mandatory)
            if mandatory>len(even):
                return
            for more in combinations(even,mandatory):
                all_tangent=set(more)|{i for i,yes in enumerate(tangent) if yes}
                if any(len(all_tangent&ix)>2 for _,ix in arrangement):
                    continue
                flags=tuple(CELLS[i] for i in more)
                key=orbit(contacts,flags)
                systems.setdefault(key,(contacts,flags,linear))
                stats["surviving_before_orbits"]+=1
            return
        point,ix=arrangement[k]
        visit(k+1,contacts,linear)
        if any(loads[i]==2 for i in ix):
            return
        for i in ix:
            loads[i]+=1
        data=linear+[restriction_row(point)]
        if nmod_mat(data,P).rank()<6:
            visit(k+1,contacts+[(point,())],data)
            for i in sorted(ix):
                if loads[i]==2 or tangent[i]:
                    continue
                line=CELLS[i]
                dx=next(v for e in ((1,0,0),(0,1,0),(0,0,1))
                        if any(v:=cross(line,e)) and any(cross(v,point)))
                more=data+[restriction_row(point,dx)]
                if nmod_mat(more,P).rank()<6:
                    loads[i]+=1
                    tangent[i]=True
                    visit(k+1,contacts+[(point,line)],more)
                    tangent[i]=False
                    loads[i]-=1
        for i in ix:
            loads[i]-=1
    visit(0,[],[])
    result=[]
    for key in sorted(systems):
        contacts,flags,linear=systems[key]
        kernel,n=fmpz_mat(len(linear),6,[z for row in linear for z in row]).nullspace()
        if n:
            result.append((contacts,flags,[[int(kernel[j,i]) for j in range(6)]
                                          for i in range(n)]))
    return result,stats


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--witnesses",action="store_true")
    args=parser.parse_args()
    systems,stats=enumerate_systems()
    if args.witnesses:
        for j,(contacts,flags,basis) in enumerate(systems):
            print(json.dumps({"system":j,"contacts":contacts,"extra_tangent":flags,
                              "basis":basis}))
    print(json.dumps({"systems":len(systems),"dimension":Counter(len(b) for _,_,b in systems),
                      **stats}),flush=True)


if __name__=="__main__":
    main()
