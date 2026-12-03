"""Extend the certified positive, distinct cube-square height search by class."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import csv
from fractions import Fraction as Q
from itertools import product
import json
from math import gcd, isqrt, prod
import os
from pathlib import Path
import subprocess
import sys
from time import perf_counter

from cube_height_search import LOG2_LOW, add, cube_root_floor, grids, height_interval, scale


HEIGHTS = (32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1024, 1536, 2048)
PART2 = {68:(4096,44294,12,188),181:(16384,37838,0,183),199:(32768,31822,0,156)}
GAMMA_POWERS = (1, 1, Q(4,3), 2, 4, 8, Q(64,3), 64, 256)
FIELDS = ("d","d_sign","w","rank","rank_lower","rank_upper","rank_certificate","torsion_order",
          "torsion_invariants","basis_certificate","index_bound","h0","ellipse_size",
          "packet_survivors","survivors","Z_gt_10_pow","wall_seconds","status")


def torsion_points(order, invariants, generators):
    gens = [tuple(map(Q,g)) for g in generators]
    points = []
    for exps in product(*(range(v) for v in invariants)):
        acc = None
        for g,i in zip(gens,exps):
            acc = add(acc,scale(g,i))
        points.append(acc)
    if len(set(points)) != order:
        raise ValueError("torsion list incomplete")
    return points


def lower_floor(k, torsion, cap):
    """Prove a class-specific lower bound by a finite naive-height search."""
    m = (6*(cap+Q(72,100)))//LOG2_LOW+1
    lim = 2**m
    c = cube_root_floor(abs(k)*lim)
    excluded = {p[0] for p in torsion if p is not None}
    small = cap
    for b in range(1,cube_root_floor(isqrt(lim))+1):
        B = k*b**6
        for a in range(-c,c+1):
            if gcd(a,b)!=1:
                continue
            Y = a**3+B
            if Y<0 or isqrt(Y)**2!=Y:
                continue
            t = Q(a**3,B)
            if max(abs(t.numerator),t.denominator)>lim:
                continue
            x = Q(a,b*b)
            if x not in excluded:
                small = min(small,height_interval(k,x)[0])
    return max(small,Q(74,1000))  # uniform floor, independently replayed in reviews/rarity


def height_forms(k, basis, depth):
    rank = len(basis)
    diag = [height_interval(k,p[0],depth) for p in basis]
    lo = [[Q(0) for _ in basis] for _ in basis]
    hi = [[Q(0) for _ in basis] for _ in basis]
    for i,point in enumerate(basis):
        lo[i][i],hi[i][i] = diag[i]
        for j in range(i):
            previous = basis[j]
            yn = previous[0],-previous[1]
            plus = height_interval(k,add(point,previous)[0],depth)
            minus = height_interval(k,add(point,yn)[0],depth)
            lower,upper = (plus[0]-minus[1])/4,(plus[1]-minus[0])/4
            average,radius = (lower+upper)/2,(upper-lower)/2
            for matrix in (lo,hi):
                matrix[i][j] = matrix[j][i] = average
            for row in (i,j):
                lo[row][row]-=radius
                hi[row][row]+=radius
    return lo,hi


def decompose(matrix):
    """Exact positive LDL decomposition with an upper triangular factor."""
    n = len(matrix)
    diagonal = []
    upper = [[Q(0) for _ in matrix] for _ in matrix]
    for i in range(n):
        d = matrix[i][i]-sum(diagonal[k]*upper[k][i]**2 for k in range(i))
        if d<=0:
            return None
        diagonal.append(d)
        upper[i][i]=Q(1)
        for j in range(i+1,n):
            upper[i][j]=(matrix[i][j]-sum(diagonal[k]*upper[k][i]*upper[k][j] for k in range(i)))/d
    return diagonal,upper


def prepare_forms(k,basis):
    for depth in (4,5,6):
        lower,upper = height_forms(k,basis,depth)
        L,U = decompose(lower),decompose(upper)
        if L is not None and U is not None:
            return L,prod(U[0])
    raise ValueError("certified lower height form not positive definite")


def saturate(k,basis,bound,gp):
    expression = "["+",".join(f"[{x},{y}]" for x,y in basis)+"]"
    code = (
        "default(nbthreads,1);\n"
        f"V=ellsaturation(ellinit([0,0,0,0,{k}]),{expression},{bound});\n"
        "print(apply(v->apply(x->Str(x),v),V));\nquit;\n"
    )
    run=subprocess.run([gp,"-fq"],input=code,capture_output=True,text=True,timeout=60,check=True)
    return [tuple(map(Q,p)) for p in json.loads(run.stdout)]


def ceiling(q):
    return -((-q.numerator)//q.denominator)


def arc_bounds(inverse):
    z=Q(1,inverse)
    partial=sum((-1)**i*z**(2*i+1)/(2*i+1) for i in range(48))
    return partial,partial+z**97/97


def exponential_bounds(x):
    assert 0<x<1
    term=Q(1)
    acc=term
    for i in range(1,72):
        term*=-x/i
        acc+=term
    return acc,acc-term*x/72


def nonzero_central_value(k,gp,m=32768):
    """Prove L(E,1) != 0 for root number +1 using outward rational bounds."""
    source=("default(nbthreads,1);default(parisizemax,256000000);\n"
            f"E=ellinit([0,0,0,0,{k}]);print([ellglobalred(E)[1],ellan(E,{m})]);\nquit;\n")
    run=subprocess.run([gp,"-fq"],input=source,capture_output=True,text=True,timeout=60,check=True)
    conductor,coefficients=json.loads(run.stdout)
    if len(coefficients)!=m or coefficients[0]!=1:
        raise ValueError("incomplete Dirichlet coefficient vector")
    base=2**96
    a,b=arc_bounds(5)
    c,d=arc_bounds(239)
    pi_low,pi_high=16*a-4*d,16*b-4*c
    sqrt=isqrt(conductor*base**2)
    low_exp=2*pi_low*base/(sqrt+1)
    high_exp=2*pi_high*base/sqrt
    qlo=exponential_bounds(high_exp)[0]*base//1
    qhi=ceiling(exponential_bounds(low_exp)[1]*base)
    ylo=yhi=base
    lo=hi=0
    for n,an in enumerate(coefficients,1):
        ylo=ylo*qlo//base
        yhi=(yhi*qhi+base-1)//base
        lo+=min(an*ylo,an*yhi)//n
        hi+=-((-max(an*ylo,an*yhi))//n)
    next_hi=(yhi*qhi+base-1)//base
    tail=ceiling(Q(2*next_hi*base,base-qhi))
    return lo-tail>0 or hi+tail<0


def indices_for(factors, h0, proxy_limit):
    diag,upper=factors
    r=len(diag)
    entries=[0]*r
    found=[]
    def recurse(i, remaining):
        if i<0:
            found.append(tuple(entries))
            return len(found)<=proxy_limit
        offset=sum((upper[i][j]*entries[j] for j in range(i+1,r)),Q(0))
        num,den=offset.numerator,offset.denominator
        bound=isqrt((remaining*den*den/diag[i])//1)
        lo=-((bound+num)//den)
        hi=(bound-num)//den
        for n in range(lo,hi+1):
            entries[i]=n
            if not recurse(i-1,remaining-diag[i]*(n+offset)**2):
                return False
        return True
    return found if recurse(r-1,Q(h0)) else None


def choose_height(factors, torsion_order, target, minimum=32):
    # Keep the starting height even if it exceeds
    # the soft point budget, unless it exceeds the hard resource limit.
    h0=minimum
    hard=max(4*target,6000)//torsion_order
    indices=indices_for(factors,h0,hard)
    while indices is None:
        h0//=2
        if h0==0:
            raise ValueError("height point budget exhausted")
        indices=indices_for(factors,h0,hard)
    if h0==minimum:
        for h in (h for h in HEIGHTS if h>minimum):
            expanded=indices_for(factors,h,target//torsion_order)
            if expanded is None:
                break
            h0,indices=h,expanded
    return h0,indices


def reduce_point(point,p):
    if point is None or point[0].denominator%p==0:
        return None
    return tuple(x.numerator*pow(x.denominator,-1,p)%p for x in point)


def finite_adder(p):
    def plus(left,right):
        if left is None:
            return right
        if right is None:
            return left
        x,y=left
        z,w=right
        if x==z and (y+w)%p==0:
            return None
        if x==z:
            slope=(3*x*x)*pow(2*y,-1,p)%p
        else:
            slope=(w-y)*pow(z-x,-1,p)%p
        rx=(slope*slope-x-z)%p
        return rx,(slope*(x-rx)-y)%p
    return plus


def finite_candidates(indices,basis,torsion,p,root,helper=None,diagnostics=None):
    plus=finite_adder(p)
    basis_mod=[reduce_point(P,p) for P in basis]
    tors_mod=[reduce_point(P,p) for P in torsion]
    lookups=[]
    for point,bound in zip(basis_mod,(max(map(abs,a)) for a in zip(*indices))):
        powers=[None]
        for _ in range(bound):
            powers.append(plus(powers[-1],point))
        lookups.append({i:x for i,x in enumerate(powers)} |
                       {-i:(None if x is None else (x[0],-x[1]%p))
                        for i,x in enumerate(powers) if i})
    values={}
    for vector in indices:
        summand=None
        for table,i in zip(lookups,vector):
            summand=plus(summand,table[i])
        for j,t in enumerate(tors_mod):
            if not any(vector) and (torsion[j] is None or torsion[j][0]<=0):
                continue
            point=plus(summand,t)
            if point is None:
                return None
            y=point[1]
            if (y-root)%p==0 or (y+root)%p==0:
                return None
            u=(y+root)*pow(y-root,-1,p)%p
            values.setdefault(u,[]).append((j,vector))
    inverses=[pow(u,-1,p) for u in values]
    keys=list(values)
    if diagnostics is not None:
        diagnostics["modular_pairs"]=len(keys)*(len(keys)+1)//2
    if helper is not None:
        request = f"{p} {len(keys)}\n" + "".join(f"{u} {v}\n" for u,v in zip(keys,inverses))
        answer = subprocess.run([helper],input=request,capture_output=True,text=True,check=True)
        return {entry for i in map(int,answer.stdout.split()) for entry in values[keys[i]]}
    active=set()
    for i,u in enumerate(inverses):
        for j in range(i,len(inverses)):
            w=u*inverses[j]%p
            third=values.get(w)
            if third is not None:
                active.update(third)
                active.update(values[keys[i]])
                active.update(values[keys[j]])
    return active


def exact_points(active,basis,torsion):
    multiples={}
    for j,vector in sorted(active):
        point=torsion[j]
        for m,(P,n) in enumerate(zip(basis,vector)):
            key=(m,n)
            if key not in multiples:
                multiples[key]=scale(P,n)
            point=add(point,multiples[key])
        if point is not None and point[0]>0:
            yield point


def certify_basis(k,basis,torsion,gp):
    factors,det_upper=prepare_forms(k,basis)
    r=len(basis)
    floor=Q(74,1000) if r==1 else lower_floor(k,torsion,Q(1,2))
    gamma=GAMMA_POWERS[r] if r<len(GAMMA_POWERS) else r**r
    index=isqrt((det_upper*gamma/floor**r)//1)
    if index>=53:
        floor=lower_floor(k,torsion,Q(4,5))
        index=isqrt((det_upper*gamma/floor**r)//1)
    if index>=53:
        if index>2000:
            raise ValueError(f"saturation budget (index upper bound {index})")
        basis=saturate(k,basis,index+1,gp)
        factors,det_upper=prepare_forms(k,basis)
    return basis,factors,det_upper,index


def class_result(data,target,gp,reuse):
    started=perf_counter()
    d=data[0]
    row={name:None for name in FIELDS}
    row.update(d=d,d_sign=(-1 if d<0 else 1),status="open")
    if len(data)!=10:
        row["rank_certificate"]="PARI_error"
        return row
    _,w,rs,fields,order,invariants,generators,basis,primes,ms=data
    r,s,_=rs
    row.update(w=w,rank=(r if r==s else None),rank_lower=r,rank_upper=s,
               torsion_order=order,torsion_invariants="*".join(map(str,invariants)) or "1")
    cert=all(flag==1 for _,flag in fields)
    row["rank_certificate"] = "ellrank_actual_BNF_certified" if cert else "BNF_uncertified"
    try:
        if not cert:
            return row
        if r==0<s and w==1 and nonzero_central_value(k=16*d,gp=gp):
            r=s=0
            row.update(rank=0,rank_lower=0,rank_upper=0,
                       rank_certificate="rigorous_modular_L1_and_Coates_Wiles")
        if r!=s:
            return row
        if r==0:
            torsion=torsion_points(order,invariants,generators)
            if len({P[0] for P in torsion if P is not None and P[0]>0})>=3:
                raise ValueError("positive torsion abscissa count insufficient")
            row.update(status="excluded_rank_zero_torsion",survivors=0)
            return row
        if r==1:
            row.update(status="excluded_by_rank_floor_Prior",survivors=0)
            return row
        if reuse and d in PART2:
            h,count,active,seconds=PART2[d]
            row.update(h0=h,ellipse_size=count,packet_survivors=active,survivors=0,
                       basis_certificate="Part2_refereed",status="bounded_Part2_refereed",
                       Z_gt_10_pow=(h-Q(3,5))//Q(460518,100000),wall_seconds=seconds)
            return row
        if len(basis)!=r:
            row["basis_certificate"]="independent_points_missing"
            return row
        k=16*d
        torsion=torsion_points(order,invariants,generators)
        basis=[tuple(map(Q,P)) for P in basis]
        for P in basis+[P for P in torsion if P is not None]:
            if P[1]**2!=P[0]**3+k:
                raise ValueError("listed point off curve")
        basis,factors,_,index=certify_basis(k,basis,torsion,gp)
        row.update(basis_certificate="exact_height_index_and_PARIsaturation",index_bound=index)
        h0,vertices=choose_height(factors,order,target)
        for p,root in primes:
            if (root*root-k)%p or k%p==0 or p<=3:
                raise ValueError("bad reduction prime")
            active=finite_candidates(vertices,basis,torsion,p,root)
            if active is not None:
                break
        else:
            # The full-list fallback preserves completeness on exceptional reductions.
            active=set(product(range(order),vertices))
        survivors=len(set(grids(d,exact_points(active,basis,torsion))))
        row.update(h0=h0,ellipse_size=order*len(vertices),packet_survivors=len(active),survivors=survivors,
                   status="bounded" if not survivors else "grid_found")
        if not survivors:
            row["Z_gt_10_pow"]=(h0-Q(3,5))//Q(460518,100000)
        return row
    except (subprocess.TimeoutExpired,subprocess.CalledProcessError):
        row["basis_certificate"]="open: auxiliary PARI computation failed"
        return row
    except (ValueError,ZeroDivisionError) as error:
        row["basis_certificate"]=f"open: {error}"
        return row
    finally:
        if row["wall_seconds"] is None:
            row["wall_seconds"]=round(ms/1000+perf_counter()-started,4)


def sixth_free(n):
    p=2
    while p**6<=n:
        if n%(p**6)==0:
            return False
        p+=1
    return True


def get_ranks(gp,lo,hi):
    env=os.environ | {"CUBE_D_LO":str(lo),"CUBE_D_HI":str(hi)}
    script=Path(__file__).with_name("cube_class_ranks.gp")
    run=subprocess.run([gp,"-fq",str(script)],input="",capture_output=True,env=env,text=True,check=True)
    return [json.loads(line) for line in run.stdout.splitlines()]


def search_one(args):
    return class_result(*args)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lo",type=int,default=1)
    parser.add_argument("--hi",type=int,default=1000)
    parser.add_argument("--workers",type=int,choices=range(1,5),default=1)
    parser.add_argument("--target",type=int,default=1400)
    parser.add_argument("--gp",default="gp")
    parser.add_argument("--ranks",type=argparse.FileType())
    parser.add_argument("--reuse-part2",action="store_true")
    args=parser.parse_args()
    if args.ranks:
        ranks=[json.loads(line) for line in args.ranks]
    else:
        ranks=get_ranks(args.gp,args.lo,args.hi)
    by_d={x[0]:x for x in ranks}
    requested={s*d for d in range(args.lo,args.hi+1) if sixth_free(d) for s in (-1,1)}
    if len(by_d)!=len(ranks) or not requested<=by_d.keys():
        raise ValueError("incomplete or duplicate rank input")
    work=[(by_d[d],args.target,args.gp,args.reuse_part2) for d in sorted(requested,key=lambda d:(abs(d),d))]
    writer=csv.DictWriter(sys.stdout,fieldnames=FIELDS)
    writer.writeheader()
    if args.workers==1:
        for result in map(search_one,work):
            writer.writerow(result)
            sys.stdout.flush()
    else:
        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            for result in pool.map(search_one,work,chunksize=1):
                writer.writerow(result)
                sys.stdout.flush()


if __name__=="__main__":
    main()
