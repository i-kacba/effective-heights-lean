#!/usr/bin/env python3
"""A complete parity-incidence sieve for possible anomalous plane cubics."""
import argparse
import itertools
import json
from collections import Counter
from math import comb, prod

from geometry_orbits import branch_data, canonical, cross

MONS = [(i,j,3-i-j) for i in range(4) for j in range(4-i)]
MOD = 1000003


def group():
    for a,b,swap in itertools.product((0,1), repeat=3):
        p = ([2,1,0] if a else [0,1,2]) + ([5,4,3] if b else [3,4,5])
        yield tuple((i+3)%6 if swap else i for i in p)


def systems():
    blocks = [(a,) for a in itertools.combinations(range(6),4)]
    blocks += [(a,tuple(i for i in range(6) if i not in a))
               for a in itertools.combinations(range(6),3) if 0 in a]
    representatives=set()
    for block in blocks:
        representatives.add(min(tuple(sorted(tuple(sorted(p[i] for i in u)) for u in block))
                                for p in group()))
    return sorted(representatives)


def extended(echelon, rows):
    echelon = list(echelon)
    for row in rows:
        v = [x%MOD for x in row]
        for pivot, other in echelon:
            if v[pivot]:
                c = v[pivot]
                v = [(x-c*y)%MOD for x,y in zip(v,other)]
        pivot = next((i for i,x in enumerate(v) if x),None)
        if pivot is None:
            continue
        if len(echelon)==9:
            return None
        c = pow(v[pivot],-1,MOD)
        echelon.append((pivot,tuple(c*x%MOD for x in v)))
        echelon.sort()
    return tuple(echelon)


def direction(line,p):
    for q in ((1,0,0),(0,1,0),(0,0,1)):
        v = cross(line,q)
        if any(v) and any(cross(v,p)):
            return canonical(v)
    raise ArithmeticError("cannot find another point on the line")


def restriction(p,q,k):
    row=[]
    for e in MONS:
        s=0
        for ns in itertools.product(*(range(v+1) for v in e)):
            if sum(ns)==k:
                s+=prod(comb(v,n)*a**(v-n)*b**n for v,n,a,b in zip(e,ns,p,q))
        row.append(s)
    return tuple(row)


def partial(p,k):
    row=[]
    for e in MONS:
        row.append(e[k]*prod(p[i]**(e[i]-(1 if i==k else 0)) for i in range(3)) if e[k] else 0)
    return tuple(row)


def run(blocks):
    line_dict,point_dict=branch_data()
    lines=sorted(line_dict)
    n=len(lines)

    def good(mask):
        return all(len({mask>>j&1 for j in b})==1 for b in blocks)

    forbidden=sum(1<<j for j,line in enumerate(lines) if not good(line_dict[line]))
    point_options=[]
    for p,point_lines in point_dict.items():
        local=tuple(i for i,line in enumerate(lines) if line in point_lines)
        m=len(local)
        options=set()
        smooth=[]
        cusp=[]
        for mult,output in ((1,smooth),(2,cusp)):
            combos=[(mult,)*m]
            combos += [tuple(h if i==k else mult for i in range(m))
                       for k in range(m) for h in range(mult+1,4)]
            for contacts in combos:
                mask=0
                for j,v in zip(local,contacts):
                    if v%2:
                        mask^=line_dict[lines[j]]
                if good(mask):
                    output.append(contacts)
        options.update((contacts,False) for contacts in smooth)
        options.update((contacts,True) for contacts in cusp)
        for first,second in itertools.combinations_with_replacement(smooth,2):
            contacts=tuple(a+b for a,b in zip(first,second))
            if max(contacts)<=3:
                options.add((contacts,True))
        entries=[]
        for contacts,singular in sorted(options):
            val=tuple(zip(local,contacts))
            odd=sum(1<<i for i,v in val if v%2)
            constraints=set()
            for i,v in val:
                q=direction(lines[i],p)
                constraints.update(restriction(p,q,k) for k in range(v))
            if singular:
                constraints.update(partial(p,k) for k in range(3))
            entries.append((val,odd,singular,tuple(sorted(constraints))))
        capacity=sum(1<<i for i in local if any(odd>>i&1 for _,odd,_,_ in entries))
        point_options.append((p,tuple(entries),capacity))
    point_options.sort(key=lambda triple: ((triple[2]&forbidden).bit_count(),-len(triple[1])),
                       reverse=True)
    suffix=[0]*(len(point_options)+1)
    for j in reversed(range(len(point_options))):
        suffix[j]=suffix[j+1]|point_options[j][2]

    complete={}
    stats=Counter()
    sums=[0]*n

    def visit(k, parity, singular, rows, choices):
        stats["nodes"]+=1
        if forbidden & ~parity & ~suffix[k]:
            return
        if k==len(point_options):
            stats["incidence_systems"]+=1
            complete[choices]=tuple(sums)
            return
        p,entries,_=point_options[k]
        visit(k+1,parity,singular,rows,choices)
        for val,odd,bad,conditions in entries:
            if singular and bad or any(sums[i]+v>3 for i,v in val):
                continue
            next_rows=extended(rows,conditions)
            if next_rows is None:
                stats["rank_pruned"]+=1
                continue
            for i,v in val:
                sums[i]+=v
            visit(k+1,parity^odd,singular or bad,next_rows,
                  choices+((p,val,bad,conditions),))
            for i,v in val:
                sums[i]-=v

    visit(0,0,False,(),())
    from sympy import Matrix, Poly, symbols
    r,t,z=symbols('r t z')
    outputs=[]
    for choices,counts in complete.items():
        matrix=Matrix([row for _,_,_,rows in choices for row in rows])
        basis=matrix.nullspace() if matrix.rows else Matrix.eye(10).columnspace()
        if not basis:
            stats["exact_rank_pruned"]+=1
            continue
        family=[Poly(sum(c*r**i*t**j*z**k for c,(i,j,k) in zip(v,MONS)),r,t,z)
                for v in basis]
        if any(all(f.rem(Poly(a*r+b*t+c*z,r,t,z)).is_zero for f in family)
               for a,b,c in lines):
            stats["forced_line"]+=1
            continue
        outputs.append((family,choices,counts))
    stats["unresolved_linear_families"]=len(outputs)
    stats["basis_sizes"]=dict(Counter(len(f) for f,_,_ in outputs))
    print(json.dumps({"blocks":blocks,**stats},sort_keys=True),flush=True)
    for family,choices,counts in outputs:
        print("FAMILY", [str(f.as_expr()) for f in family], "contacts",
              [(p,val,bad) for p,val,bad,_ in choices], "counts", counts,flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--system",type=int)
    args=parser.parse_args()
    if args.system is None:
        for i,b in enumerate(systems()):
            print(i,b)
    else:
        run(systems()[args.system])


if __name__=="__main__":
    main()

