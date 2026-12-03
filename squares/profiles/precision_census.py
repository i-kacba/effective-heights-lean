#!/usr/bin/env python3
"""Replay the surviving one-axis words at two higher cusp precisions."""

import argparse
import csv
import gzip
from collections import defaultdict
from pathlib import Path
import sys

import profile_sieve as author

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/"reviews/squares-profiles"))
import direct_sieve as referee


def compressed_d(R,step):
    return {d*d % R:d for d in range(0,R,step)}


def author_patterns(p,k):
    M,R = p**k,p**(k+(p==2))
    step = 8 if p==2 else 3
    roots = author.unit_roots(p,k+(p==2))
    out = set()
    for d in compressed_d(R,step).values():
        central = author.residue_log(roots[pow(1-d*d,-1,R)],d,p,k)
        inv = pow(central,-1,M)
        for s in range(0,R,step):
            weights = []
            for x in (1-s,1+s):
                t = roots[x*pow(x*x-d*d,-1,R)%R]
                weights.append(author.residue_log(t,d,p,k)*inv%M)
            depth = author.valuations(s,p,k+(p==2))
            out.add((*weights,depth,s != 0))
    return out


def jacdouble(P,D2,W):
    X,Y,Z=P
    S = 4*X*Y*Y % W
    U = (3*X*X-D2*pow(Z,4,W)) % W
    x = (U*U-2*S) % W
    return (x,(U*(S-x)-8*pow(Y,4,W))%W,2*Y*Z%W)


def jacadd(P,x,y,W):
    X,Y,Z=P
    H = (x*Z*Z-X) % W
    R = (y*Z**3-Y) % W
    S = X*H*H % W
    Q = (R*R-H**3-2*S) % W
    return (Q,(R*(S-Q)-Y*H**3)%W,Z*H%W)


def group_log(x,d,p,k,roots=None):
    M=p**k
    r=2
    W=p**(k+r)
    extra=(2 if p==2 else 1)
    align=4 if p==2 else 3
    if roots is None:
        roots={y*y%(W*extra):y%W for y in range(W*extra) if (x-y)%align==0}
    y=roots[x*(x*x-d*d)%(W*extra)]
    S=(x%W,y,1)
    for _ in range(2 if p==2 else 3):
        S=jacdouble(S,d*d,W)
    if p==3:
        S=jacadd(S,x%W,y,W)
    X,Y,Z=S
    assert Y%p and Z%p**r==0
    return (X*Z//p**r*pow(Y,-1,M))%M


def group_patterns(p,k):
    M,R = p**k,p**(k+(p==2))
    W = p**(k+2+(p==2))
    step = 8 if p==2 else 3
    align = 4 if p==2 else 3
    roots = {y*y%W:y%p**(k+2) for y in range(1,W,align)}
    # x = 1 mod the alignment modulus, so the same square-root sign applies.
    out = set()
    for d in compressed_d(R,step).values():
        inv = pow(group_log(1,d,p,k,roots),-1,M)
        for s in range(0,R,step):
            weights = [group_log(x,d,p,k,roots)*inv%M for x in (1-s,1+s)]
            depth = referee.vp(s,p,cap=k+(p==2))
            out.add((*weights,depth,s != 0))

    # From the referee's rational chord law, at actual chart lifts rather than
    # reducing the arithmetic to modular Jacobian coordinates.
    for d,s in ((0,0),(step,step),(3*step,7*step),(R-step,R-2*step)):
        for x in (1-s,1,1+s):
            assert group_log(x,d,p,k,roots) == referee.cusp_log(x,d,p,k)
    return out


def menus(rows,p,k,patterns):
    """Arrange the same linear word equations by endpoint sizes."""
    M=p**k
    profiles={q for q in rows}
    pairs={q[::2] for q in profiles}
    norm=max(map(max,profiles))
    accepted=defaultdict(set)
    for left,right,depth,exact in patterns:
        for i,j in ((1,1),(1,-1),(-1,1),(-1,-1)):
            for a,c in pairs:
                b = (-i*a*left-j*c*right)%M
                q=(a,b,c)
                if b>norm or q not in profiles:
                    continue
                total,diff=i*a+b+j*c,j*c-i*a
                if author.depth_ok(total,diff,p,depth) and author.zero_cusp_refinement(
                        total,diff,b,p,depth,exact) and (not exact or author.valuation_gate(
                        i*a,b,j*c,p,depth)):
                    accepted[q].add((i*a,b,j*c))
    return accepted


def agrees(q,u,v):
    # The author indexes orientations by endpoint signs.
    u_signs=tuple(1 if n>=0 else -1 for n in u)
    v_signs=tuple(1 if n>=0 else -1 for n in v)
    fixed=author.rigid_at_small_places(q)
    return len({u_signs[i]==v_signs[i] for i in fixed})<=1


def direct_sample(rows,maps,patterns,precision):
    # Include every removed word and a deterministic sample of survivors.
    for p,k in precision:
        table = maps[p]
        data = patterns[p]
        brute = referee.cusp_pass(p,k,data,"new")
        for q in rows:
            expected={u for u in referee.words(q) if brute(u)}
            assert expected == table[q], (p,k,q,expected,table[q])
    assert all(any(agrees(q,u,v) for u in maps[2][q] for v in maps[3][q]) ==
               any(referee.rigid_ok(q,u,v) for u in maps[2][q] for v in maps[3][q])
               for q in rows)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--k2",type=int,required=True,choices=(11,12))
    parser.add_argument("--k3",type=int,required=True,choices=(6,7))
    args=parser.parse_args()
    with gzip.open(HERE/"residual-74.csv.gz","rt",encoding="ascii") as file:
        baseline={(int(r["left"]),int(r["middle"]),int(r["right"])):r
                  for r in csv.DictReader(file)}
    assert len(baseline)==14663
    precision=((2,args.k2),(3,args.k3))
    patterns={}
    maps={}
    for p,k in precision:
        primary=author_patterns(p,k)
        independent=group_patterns(p,k)
        assert independent==primary, (p,k,len(primary),len(independent))
        patterns[p]=independent
        maps[p]=menus(baseline,p,k,primary)
        print(f"p={p} K={k}: both chart methods give {len(primary)} patterns",flush=True)
    keep=[q for q in baseline if any(agrees(q,u,v) for u in maps[2][q] for v in maps[3][q])]
    survivors=set(keep)
    dropped=[q for q in baseline if q not in survivors]
    assert not any(baseline[q]["exact_cusp_pair"] for q in dropped)
    direct_sample(dropped+keep[::479],maps,patterns,precision)
    print("Independent direct word checks agree on",len(dropped+keep[::479]),"profiles")
    print("Two-support profiles",sum(q.count(0)==1 for q in keep))
    print("Removed",len(dropped),"remain",len(keep),"removed words:",dropped)
    name=f"residual-74-2e{args.k2}-3e{args.k3}.csv.gz"
    with (HERE/name).open("wb") as stream:
        with gzip.GzipFile(filename="",mode="wb",fileobj=stream,mtime=0) as compressed:
            compressed.write(("left,middle,right\n"+"".join(
                ",".join(map(str,q))+"\n" for q in keep)).encode("ascii"))


if __name__=="__main__":
    main()

