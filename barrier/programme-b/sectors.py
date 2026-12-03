"""Exhaustive positive eight-cube search plus PARI heights of both complete packets.

The hole is recorded as minus its positive cube value. Input archive rows use
additive order. Canonicalization removes positive scaling, axis permutations
and transposition. Requires PARI/GP and the adjacent check.py.
"""
import argparse
import csv
import itertools
import math
from fractions import Fraction
from pathlib import Path

from check import assess, discr, gp, primitive


def value(n):
    return n**3 if n > 0 else -n


def canonical(board):
    rows = [sorted(row, key=value) for row in board]
    rows.sort(key=lambda row: value(row[0]))
    flat = min(tuple(itertools.chain(*rows)), tuple(itertools.chain(*zip(*rows))))
    scale = math.gcd(*(a for a in flat if a > 0))
    assert all(a > 0 or a % scale**3 == 0 for a in flat)
    return tuple(a // (scale if a > 0 else scale**3) for a in flat)


def search(bound):
    cubes = [x**3 for x in range(bound+1)]
    roots = {v: i for i,v in enumerate(cubes)}
    bits = bound.bit_length()
    mask = (1 << bits)-1
    records = sorted(((cubes[y]-cubes[x]) << bits) | x
                     for y in range(2,bound+1) for x in range(1,y))
    repeats = {}
    for i in range(1,len(records)):
        d = records[i] >> bits
        if records[i-1] >> bits == d:
            if d not in repeats:
                repeats[d] = [records[i-1] & mask]
            repeats[d].append(records[i] & mask)
    del records
    grids = set()
    for d, group in repeats.items():
        for starts in itertools.combinations(group,3):
            for i,j in itertools.combinations(range(3),2):
                gap = cubes[starts[j]]-cubes[starts[i]]
                for z in repeats[gap]:
                    shift = cubes[z]-cubes[starts[i]]
                    if shift in (0,d):
                        continue
                    board = []
                    for x in starts:
                        w = cubes[x]+shift
                        if not 1 <= w <= cubes[-1]:
                            break
                        board.append([x,roots[cubes[x]+d],roots.get(w,-w)])
                    if len(board) == 3 and len({value(a) for row in board for a in row}) == 9:
                        grids.add(canonical(board))
    return grids


def packets(flat):
    m = [[flat[3*((i+j)%3)+(i-j)%3] for j in range(3)] for i in range(3)]
    out = []
    for orient in (m,list(zip(*m))):
        complete = [row for row in orient if min(row)>0]
        for a,b in itertools.combinations(complete,2):
            out.append(tuple(sorted(primitive(tuple(x*y for x,y in zip(a,b))))))
    return tuple(sorted(out))


def analyze(inputs):
    Ds = sorted({discr(line) for lns in inputs for line in lns})
    setup = ["default(nbthreads,1);", "default(realprecision,45);",
             r"sf(D)={my(m=factor(abs(D)));prod(i=1,matsize(m)[1],m[i,1]^(m[i,2]\6))};",
             "marks(l,s)=vector(3,i,[4*l[i%3+1]*l[(i+1)%3+1]/s^2,4*(2*l[i]^3-sum(j=1,3,l[j]^3))/s^3]);",
             "gr(d,P)={my(E=ellinit([0,0,0,0,16*d]),v,M=ellminimalmodel(E,&v));P=apply(q->ellchangepoint(q,v),P);matrix(#P,#P,i,j,ellheight(M,P[i],P[j])/2)};"]
    scales = dict(zip(Ds, map(int,gp(setup+[f"print(sf({D}));" for D in Ds])), strict=True))
    cmds = []
    for lns in inputs:
        D = discr(lns[0])
        parts = [f"marks({list(line)},{scales[discr(line)]})" for line in lns]
        assert len(parts) in (1,2), "a full ninth cube needs all nine marks"
        points = parts[0] if len(parts)==1 else f"concat({','.join(parts)})"
        cmds.append(f"print(gr({D//scales[D]**6},{points}));")
    for lns,raw in zip(inputs,gp(setup+cmds),strict=True):
        matrix = [[Fraction(v.replace(" ","")) for v in row.split(",")] for row in raw[1:-1].split(";")]
        keep = [i for i in range(len(matrix)) if matrix[i] not in matrix[:i]]
        assert len(keep) == (3 if len(lns)==1 else 5)
        yield lns, assess(lns,scales,matrix,keep)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bound", type=int, default=3000)
    parser.add_argument("--table", type=Path)
    args = parser.parse_args()
    found = search(args.bound)
    archives = set()
    src = Path(__file__).resolve().parent.parent/"programme-a"
    for name in ("archive","archive400","small"):
        with (src/(name+".csv")).open() as f:
            for row in csv.reader(f):
                a = list(map(int,row[1:]))
                archives.add(canonical([a[:3],a[3:6],a[6:]]))
    unique = sorted(archives|found)
    print("search", len(found), "archive",len(archives),"new",len(found-archives),"union",len(unique))
    full = [a for a in unique if min(a)>0]
    print("full positive squares",full)
    by_packet = {}
    for a in unique:
        if min(a)<0:
            by_packet.setdefault(packets(a),[]).append(a)
    print("distinct pairs",len(by_packet))
    results = []
    for lns,res in analyze(by_packet):
        h,mu,q,upper,d,s,F,S,rho,regime,_ = res
        T = max(1,math.log(abs(d))/6,F)
        for a in by_packet[lns]:
            results.append([a,int(a in found),h,mu,q,upper,d,s,F,S,rho,T,regime])
    for i,j in ((4,"ratio"),(9,"S"),(10,"rho")):
        for key in ([lambda a:a[i],lambda a:a[i]/a[11]] if i!=4 else [lambda a:a[i]]):
            print(j, max(results,key=key))
    for fraction in (1/25,1/10464):
        target = (fraction,1,1) if fraction==1/25 else (fraction,fraction,1)
        def distance(row):
            p = [value(x)**(1/3) for x in row[0]]
            p = [x/max(p) for x in p]
            return min(max(abs(x-target[i//3 if orientation==0 else i%3])
                           for i,x in enumerate(p)) for orientation in (0,1))
        closest = min(results,key=distance)
        print("deformation",target,distance(closest),closest)
    print("regimes",{k:sum(r[-1]==k for r in results) for k in ("good","finite","real")})
    repeated = []
    for m in (2,9,50,1001):
        n = 3*m**3
        line = (n-1,n+1,3*m)
        assert discr(line) == 4-27*m**6 and math.gcd(*line)==1
        repeated.append((line,))
    for p in (7,13,31,43):
        a,b = next((a,b) for a in range(1,math.isqrt(p**3)+1)
                   for t in [4*p**3-3*a*a] if t>0 and math.isqrt(t)**2==t
                   for b in [(math.isqrt(t)-a)//2] if a<b and a*a+a*b+b*b==p**3 and a%p)
        repeated.append(((a,b,p*p),))
    for (line,),res in analyze(repeated):
        print("three-value Latin",line,res)
    if args.table:
        with args.table.open("w") as f:
            out = csv.writer(f,lineterminator="\n")
            out.writerow(["primitive_additive_roots","box_search","h","mu","q","upper","d","s","F","S","rho","T","sector"])
            for a,*r in results:
                out.writerow([" ".join(map(str,a)),*r])


if __name__=="__main__":
    main()
