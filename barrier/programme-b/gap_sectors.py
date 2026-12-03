"""Seven-class census for primitive, canonically oriented eight-cube near-grids.

Run with Python 3 and PARI/GP (GP may name the executable). Class comparisons
and denominator tests use integers. Heights use PARI on minimal models.
"""
import argparse
import csv
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, log
from pathlib import Path

from check import discr, gp
from sectors import canonical, packets, value

HERE = Path(__file__).resolve().parent


def axes(flat):
    rows = [flat[i:i+3] for i in range(0, 9, 3)]
    for label, lines in (("R", rows), ("C", list(zip(*rows)))):
        for i, j in combinations(range(3), 2):
            pairs = list(zip(lines[i], lines[j]))
            gs = {value(y)-value(x) for x, y in pairs}
            assert len(gs) == 1 and min(gs) > 0
            yield f"{label}{i+1}{j+1}", gs.pop(), [(x,y) for x,y in pairs if x>0 and y>0]


def cell_discriminant(flat):
    v = list(map(value, flat))
    p = v[::3]
    q = [v[0]-x for x in v[:3]]
    s1 = sum(p)-sum(q)
    s2 = sum(a*b for a,b in combinations(p,2))-sum(a*b for a,b in combinations(q,2))
    s3 = p[0]*p[1]*p[2]-q[0]*q[1]*q[2]
    return s2*s2-4*s1*s3


def semiden(v):
    return v//gcd(2,v)


def depth_test(z3, u, w, power):
    return u**(3*power) >= z3 or w**power >= z3


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--table", type=Path, default=HERE/"gap_samples.csv")
    args = parser.parse_args()
    with (HERE/"sector_samples.csv").open() as f:
        samples = {tuple(map(int, row["primitive_additive_roots"].split())):row for row in csv.DictReader(f)}
    boards = {}
    with (HERE.parent/"programme-a"/"archive.csv").open() as f:
        for i,*raw in csv.reader(f):
            v = list(map(int,raw))
            flat = canonical([v[:3],v[3:6],v[6:]])
            assert sum(x<0 for x in flat)==1 and len(set(map(value,flat)))==9
            boards[i] = flat
    assert set(boards.values())==samples.keys()
    factors = sorted({(3,g) for flat in boards.values() for _,g,_ in axes(flat)} |
                     {(6,abs(cell_discriminant(flat))) for flat in boards.values()} |
                     {(6,abs(discr(line))) for flat in boards.values() for line in packets(flat)})
    setup = ["default(nbthreads,1);", "default(realprecision,38);",
             r"sc(v,p)={my(f=factor(v));prod(i=1,matsize(f)[1],f[i,1]^(f[i,2]\p))};"]
    scales = dict(zip(factors,map(int,gp(setup+[f"print(sc({v},{p}));" for p,v in factors])),strict=True))
    # Verify both rational flex translations, the dual abscissa and the archimedean
    # height interval independently in PARI. Cache identical reduced readings.
    points = {}
    for flat in boards.values():
        for _,g,pairs in axes(flat):
            n = scales[3,g]
            m = g//n**3
            for x,y in pairs:
                k = gcd(x,y)
                assert n%k==0
                a,b,v = x//k,y//k,n//k
                assert b**3-a**3==m*v**3
                points[m,a,b,v] = None
    ht = ("ht(m,a,b,v)={my(E=ellinit([0,0,0,0,16*m^2]),T=[0,4*m],"
          "P=[-4*m*a*v/b^2,4*m*(2*a^3-b^3)/b^3],ch,M=ellminimalmodel(E,&ch),"
          "F=ellinit([0,0,0,0,-432*m^2]),Q=[12*m*v/(b-a),36*m*(b+a)/(b-a)],"
          "h=ellheight(M,ellchangepoint(P,ch))/2);"
          "if(!ellisoncurve(E,P) || elladd(E,P,T)[1]!=4*m*v*b/a^2 || "
          "ellsub(E,P,T)[1]!=4*a*b/v^2,error(\"flex translation\"));"
          "if((P[1]^3+64*m^2)/P[1]^2 != 4*(b^6-a^3*b^3+a^6)/(a*b*v)^2,"
          "error(\"dual isogeny\"));if(!ellisoncurve(F,Q) || abs(2*h-3*ellheight(F,Q))>1e-22,"
          "error(\"source height\"));h};")
    results = gp(setup+[ht]+[f"print(ht({m},{a},{b},{v}));" for m,a,b,v in points])
    for key,s in zip(points,results,strict=True):
        points[key] = float(s)
        m,a,b,v = key
        assert log(b)-.354 <= points[key] <= log(b)+.136
        assert points[key] >= max(.4467,log(m)/3-2.080,log(m)/9-.496)
    for B,x,y,approx in [(6400,20,120,.29670520),(-432*49,84,756,.14904596)]:
        actual, = gp(setup+[f"print(ellheight(ellinit([0,0,0,0,{B}]),[{x},{y}])/2);"])
        assert abs(float(actual)-approx)<1e-8
    out = []
    collision = Counter()
    for ident,flat in boards.items():
        z3 = max(map(value,flat))
        sample = samples[flat]
        rawD = cell_discriminant(flat)
        s = scales[6,abs(rawD)]
        d = rawD//s**6
        assert d==int(sample["d"])
        semidens = []
        for line in packets(flat):
            D = discr(line)
            t = scales[6,abs(D)]
            assert D//t**6==d
            for a,b in combinations(line,2):
                den = Fraction(4*a*b,t**2).denominator
                assert isqrt(den)**2==den
                semidens.append(isqrt(den))
        F = gcd(*semidens)
        assert abs(log(F)-float(sample["F"]))<1e-10
        records = [("cell",rawD,d,s,5,9,F,1,float(sample["h"]))]
        for name,g,pairs in axes(flat):
            n = scales[3,g]
            m = g//n**3
            data = [(x//gcd(x,y),y//gcd(x,y),n//gcd(x,y)) for x,y in pairs]
            U = max(gcd(*ws) for ws in product(*(tuple(map(semiden,row)) for row in data)))
            W = gcd(*(semiden(a*b*v) for a,b,v in data))
            h = max(points[m,*row] for row in data)
            records.append((name,g,m,n,len(data),3,U,W,h))
        collision[len({r[2] for r in records[1:]})]+=1
        for name,raw,cls,scale,known,total,U,W,h in records:
            tests = []
            for power in (1,2):
                tests.extend([int(abs(cls)**(3*power)>=z3),int(depth_test(z3,U,W,power))])
            out.append((ident,name,z3,raw,cls,scale,known,total,U,W,format(h,".12g"),*tests))
    headers = ("id","system","z_cubed","raw_discriminant_or_gap","class","raw_scale","known_marks",
               "total_marks","known_U_or_cell_gcd","known_W_or_one","known_max_height",
               "class_at_1","known_depth_at_1","class_at_half","known_depth_at_half")
    with args.table.open("w") as f:
        w = csv.writer(f,lineterminator="\n")
        w.writerow(headers)
        w.writerows(out)
    print("boards, systems, distinct reduced gap readings",len(boards),len(out),len(points))
    print("distinct gap classes by board", sorted(collision.items()))
    for kind in ("cell","complete gap","partial gap"):
        group = [r for r in out if ("cell" if r[1]=="cell" else
                                   "complete gap" if r[6]==3 else "partial gap")==kind]
        print(kind,len(group),"class/depth/both at thresholds 1 and 1/2",
              [(sum(r[i] for r in group),sum(r[i+1] for r in group),
                sum(r[i]*r[i+1] for r in group)) for i in (11,13)])
    gaps = [r for r in out if r[1]!="cell"]
    for i in (11,13):
        per_id = Counter(r[0] for r in gaps if r[i])
        print("favourable gap class count per board", sorted(Counter(per_id[k] for k in boards).items()))
    print("largest full gap U, W",*(max(r[i] for r in gaps if r[6]==3) for i in (8,9)))


if __name__=="__main__":
    main()
