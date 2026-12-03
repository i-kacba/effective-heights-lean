"""Extend the cube-class table, with direct low-rank certificates."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import csv
from fractions import Fraction as Q
from itertools import combinations
import json
from math import prod
import os
import subprocess
import sys
from time import perf_counter

from cube_class_search import (
    FIELDS, HEIGHTS, ceiling, certify_basis, choose_height, exact_points,
    finite_candidates, grids, indices_for, nonzero_central_value, sixth_free,
    torsion_points,
)


EXTRA = (
    "all_height_input","positive_torsion_x","positive_scalene_packets",
    "regulator_lo","regulator_hi","next_height","next_ellipse_size",
    "modular_pairs","prefilter_seconds","rank_status",
)


def scalene_packets(k, points):
    """Count positive triples with distinct abscissae meeting the packet equation."""
    ordinates={y for _,y in points}
    result=set()
    for a,b in combinations(sorted(ordinates),2):
        if a+b==0:
            continue
        c=(-k-a*b)/(a+b)
        if c in ordinates and c>b:
            result.add((a,b,c))
    return len(result)


def prefilter(indices,basis,torsion,primes,k,helper,row):
    started=perf_counter()
    for p,s in primes:
        if p<=3 or k%p==0 or (s*s-k)%p:
            raise ValueError("bad reduction prime")
        active=finite_candidates(indices,basis,torsion,p,s,helper,row)
        if active is not None:
            break
    else:
        active={(j,v) for j in range(len(torsion)) for v in indices}
    row["prefilter_seconds"]=round(perf_counter()-started,4)
    return active


def class_row4(data,gp,target,weak_target,weak,helper,l1_terms):
    started=perf_counter()
    d=data[0]
    row={name:None for name in FIELDS+EXTRA}
    row.update(d=d,d_sign=(-1 if d<0 else 1),status="open")
    if len(data)!=10:
        row["rank_certificate"]="PARI_error"
        return row
    _,w,rs,fields,order,invariants,generators,basis,primes,ms=data
    r,s,_=rs
    row.update(w=w,rank=(r if r==s else None),rank_lower=r,rank_upper=s,
               torsion_order=order,torsion_invariants="*".join(map(str,invariants)) or "1")
    cert=all(flag==1 for _,flag in fields)
    row["rank_certificate"]="ellrank_actual_BNF_certified" if cert else "BNF_uncertified"
    try:
        if not cert:
            return row
        k=16*d
        if r==0<s and w==1 and nonzero_central_value(k,gp,l1_terms):
            r=s=0
            row.update(rank=0,rank_lower=0,rank_upper=0,rank_certificate="rigorous_modular_L1_and_Coates_Wiles")
        if r!=s:
            return row
        torsion=torsion_points(order,invariants,generators)
        row["positive_torsion_x"]=len({p[0] for p in torsion if p is not None and p[0]>0})
        if r==0:
            if row["positive_torsion_x"]>=3:
                raise ValueError("positive torsion abscissa count insufficient")
            row.update(status="excluded_rank_zero_torsion",all_height_input="three_positive_distinct_abscissae",
                       survivors=0,rank_status="certified_exact")
            return row
        if r==1:
            # The order-two point cannot be a packet mark by Fermat for exponent 3.
            if any(P[0]>0 and P[1]!=0 for P in torsion if P is not None):
                raise ValueError("unexpected positive non-2-torsion")
            if order>3 or order==3 and any(P[0]!=0 for P in torsion if P is not None):
                raise ValueError("torsion not in the equal-index argument")
            classification = "scalene_pure_classification_Prior" if order==1 else "scalene_shifted_classification_Prior"
            row["all_height_input"]=classification
        if len(basis)!=r:
            row["basis_certificate"]="independent_points_missing"
            if r==1:
                row.update(status="excluded_rank_one_classification_Prior",survivors=0,
                           rank_status="certified_at_most_one")
            return row
        basis=[tuple(map(Q,P)) for P in basis]
        for P in basis+[P for P in torsion if P is not None]:
            if P[1]**2!=P[0]**3+k:
                raise ValueError("listed point off curve")
        basis,factors,det_upper,index=certify_basis(k,basis,torsion,gp)
        row.update(basis_certificate="exact_height_index_and_PARIsaturation",index_bound=index,
                   regulator_lo=str(prod(factors[0])),regulator_hi=str(det_upper),
                   rank_status="certified_exact")
        if r==1:
            # Every scalar with |n| >= 75 has height >= 75^2 times this lower bound.
            h0=ceiling(75**2*factors[0][0])-1
            indices=[(i,) for i in range(-74,75)]
        else:
            higher_budget=weak or r>=4
            h0,indices=choose_height(factors,order,weak_target if higher_budget else target,minimum=64)
            if higher_budget:
                following=next((h for h in HEIGHTS if h>h0),None)
                if following is not None:
                    vertices=indices_for(factors,following,150000//order)
                    row.update(next_height=following,next_ellipse_size=(order*len(vertices) if vertices is not None else ">150000"))
        active=prefilter(indices,basis,torsion,primes,k,helper,row)
        points=list(exact_points(active,basis,torsion))
        packets=scalene_packets(k,points) if r==1 else None
        survivors=len(set(grids(d,points))) if packets!=0 else 0
        row.update(h0=h0,ellipse_size=order*len(indices),packet_survivors=len(active),survivors=survivors,
                   status="bounded" if not survivors else "grid_found",positive_scalene_packets=packets)
        if not survivors:
            row["Z_gt_10_pow"]=(h0-Q(3,5))//Q(460518,100000)
        if r==1 and packets==0:
            row.update(status="excluded_rank_one_index74",
                       all_height_input=("index74_pure_Gram_and_exact_packets" if order==1 else
                                         "index74_shifted_Gram_and_exact_packets"))
        return row
    except (subprocess.TimeoutExpired,subprocess.CalledProcessError):
        row["basis_certificate"]="open: auxiliary computation failed"
        return row
    except (ValueError,ZeroDivisionError) as error:
        row["basis_certificate"]=f"open: {error}"
        return row
    finally:
        row["wall_seconds"]=round(ms/1000+perf_counter()-started,4)


def search_one(args):
    return class_row4(*args)


def read_csv(path):
    return {int(row["d"]):row for row in csv.DictReader(path)} if path else {}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hi",type=int,default=3000)
    parser.add_argument("--lo",type=int,default=1)
    parser.add_argument("--workers",type=int,choices=range(1,5),default=1)
    parser.add_argument("--gp",default="gp")
    parser.add_argument("--ranks",type=argparse.FileType(),required=True)
    parser.add_argument("--base",type=argparse.FileType(),required=True)
    parser.add_argument("--upgrades",type=argparse.FileType())
    parser.add_argument("--weak-only",action="store_true")
    parser.add_argument("--target",type=int,default=2200)
    parser.add_argument("--weak-target",type=int,default=30000)
    parser.add_argument("--helper")
    parser.add_argument("--classes",type=int,nargs="+")
    parser.add_argument("--l1-terms",type=int,default=262144)
    args=parser.parse_args()
    ranks={data[0]:data for data in map(json.loads,args.ranks)}
    baseline=read_csv(args.base)
    upgrades=read_csv(args.upgrades)
    weak={d for d,row in baseline.items() if row["h0"] and int(row["Z_gt_10_pow"])<12}
    requested={s*d for d in range(args.lo,args.hi+1) if sixth_free(d) for s in (-1,1)}
    if args.classes is not None:
        requested &= set(args.classes)
    if args.weak_only:
        requested &= weak
    if not requested<=ranks.keys():
        raise ValueError("incomplete rank input")
    carry={} if args.weak_only else {
        d:row for d,row in baseline.items() if row["h0"] and d not in weak
    } | upgrades
    carry={d:row for d,row in carry.items() if d in requested}
    for d,row in carry.items():
        if "all_height_input" not in row:
            row.update(status="bounded_Part3_replay" if row["status"]=="bounded" else row["status"])
        row.setdefault("rank_status","certified_exact")
    helper=os.path.abspath(args.helper) if args.helper else None
    work=[(ranks[d],args.gp,args.target,args.weak_target,d in weak,helper,args.l1_terms)
          for d in sorted(requested-carry.keys(),key=lambda d:(abs(d),d))]
    writer=csv.DictWriter(sys.stdout,fieldnames=FIELDS+EXTRA)
    writer.writeheader()
    for d in sorted(carry,key=lambda d:(abs(d),d)):
        writer.writerow(carry[d])
    sys.stdout.flush()
    if args.workers==1:
        for row in map(search_one,work):
            writer.writerow(row)
            sys.stdout.flush()
    else:
        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            for row in pool.map(search_one,work,chunksize=1):
                writer.writerow(row)
                sys.stdout.flush()


if __name__=="__main__":
    main()
