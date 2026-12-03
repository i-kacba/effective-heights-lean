"""Census of rank filters and exhaustive rank-two boxes on congruent curves."""

import argparse
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
import json
from math import gcd, isqrt
import sys

from cube_height_search import LOG2_HIGH, LOG2_LOW, P, modulo
from square_steps import step_residues


def ternary_count(n, a, c):
    total = 0
    for x in range(isqrt(n//a)+1):
        bound = n-a*x*x
        for z in range(isqrt(bound//c)+1):
            y2 = bound-c*z*z
            if isqrt(y2)**2 == y2:
                total += (1 + bool(x)) * (1 + bool(z)) * (1 + bool(y2))
    return total


def tunnell_fails(n):
    target, a = (n, 2) if n % 2 else (n//2, 4)
    return ternary_count(target, a, 8) != 2*ternary_count(target, a, 32)


def height_upper(n, x):
    t = x/n
    a, b = t.numerator, t.denominator
    for _ in range(4):
        a, b = (a*a+b*b)**2, 4*a*b*(a*a-b*b)
        divisor = gcd(a,b)
        a, b = a//divisor,b//divisor
    return max(abs(a),abs(b)).bit_length()*LOG2_HIGH/512 + Q(1,256)


def square_rat(r):
    return r >= 0 and isqrt(r.numerator)**2 == r.numerator and isqrt(r.denominator)**2 == r.denominator


def audit_census(records):
    by_mod = Counter(n%8 for n,*_ in records)
    monsky = Counter(n%8 for n,s,w,*_ in records if s >= 2 + (w < 0))
    cassels = Counter(n%8 for n,s,w,lower,upper,_,__ in records if upper >= 2 + (w < 0))
    print("CENSUS", json.dumps({
        r: [by_mod[r],monsky[r],cassels[r]] for r in sorted(by_mod)
    }), flush=True)
    print("ORDERED_PAIRS",len(records)**2,sum(monsky.values())**2,sum(cassels.values())**2,flush=True)
    for a in (monsky,cassels):
        print("RESIDUE_PAIRS",sum(bool(a[i] and a[j]) for i in by_mod for j in by_mod),flush=True)
    for kind, axis in (("MONSKY",monsky),("CASSELS",cassels)):
        upper = {n:(nu if kind=="MONSKY" else rad,w) for n,nu,w,_,rad,__,___ in records}
        diagonal = Counter(n%8 for n,(s,w) in upper.items() if s >= 1 + (w > 0))
        print("FOUR_STEP_RESIDUES",kind,sum(bool(axis[a] and axis[b] and diagonal[c] and diagonal[d])
                                         for a,b,c,d in step_residues()),flush=True)
        parts = list(range(1001))
        for k in range(2,isqrt(1000)+1):
            for m in range(k*k,1001,k*k):
                while parts[m]%(k*k)==0:
                    parts[m] //= k*k
        axis_set = {n for n,(s,w) in upper.items() if s >= 2 + (w < 0)}
        diag_set = {n for n,(s,w) in upper.items() if s >= 1 + (w > 0)}
        count = kept_axes = kept_four = 0
        for s in range(2,501):
            for d in range(1,s):
                if s==2*d:
                    continue
                count+=1
                if parts[d] in axis_set and parts[s] in axis_set:
                    kept_axes+=1
                    kept_four+= parts[s-d] in diag_set and parts[s+d] in diag_set
        print("ACTUAL_STEP_QUADRUPLES",kind,count,kept_axes,kept_four,flush=True)
    print("TUNNELL_RESOLVED_ZERO", [n for n,s,w,lower,upper,_,__ in records
                                   if n<=300 and lower==0<upper and tunnell_fails(n)],flush=True)
    print("UNRESOLVED_SMALL",[(n,lo,hi) for n,s,w,lo,hi,_,__ in records
                              if n<=300 and lo!=hi and hi>=2 and not tunnell_fails(n)],flush=True)


def negative(point):
    return point[0], -point[1]


def add(n, left, right):
    if left is None:
        return right
    if right is None:
        return left
    x,y = left
    z,w = right
    if x == z and y == -w:
        return None
    slope = (3*x*x-n*n)/(2*y) if left==right else (w-y)/(z-x)
    result = slope*slope-x-z
    return result, slope*(x-result)-y


def double_points(n, basis, bound):
    tables = []
    for point in basis:
        q = add(n,point,point)
        positives = [None]
        for _ in range(bound):
            positives.append(add(n,positives[-1],q))
        tables.append({i:p for i,p in enumerate(positives)} |
                      {-i:negative(p) for i,p in enumerate(positives) if i})
    points = {}
    for i in range(bound+1):
        for j in range(1 if i==0 else -bound,bound+1):
            x,_ = add(n,tables[0][i],tables[1][j])
            assert x > n and x not in points
            points[x] = (i,j)
    return sorted(points.items())


def relation_norm(vectors):
    def det(x,y):
        return x[0]*y[1]-x[1]*y[0]
    a,b,c = vectors
    minors = (det(a,b),det(a,c),det(b,c))
    common = gcd(*minors)
    return max(map(abs,minors))//common if common else None


def near_and_exact(n, points):
    values = [(x.numerator,x.denominator) for x,_ in points]
    scale = 2**64
    while True:
        fixed = [a*scale//b for a,b in values]
        if all(v-u>=2 for u,v in zip(fixed,fixed[1:])):
            break
        scale *= 2
    hits = []
    best = None
    upper_scaled = scale
    for i,u in enumerate(fixed[:-2]):
        j = i+1
        for k in range(i+2,len(fixed)):
            approximate_sum = u+fixed[k]
            while j<k and 2*fixed[j] < approximate_sum:
                j += 1
            # Each truncated coordinate is within one unit. The nearest
            # points on each side of the true mean are at most one index
            # away from the adjacent points for the truncated mean.
            for h in range(max(i+1,j-2),min(k-1,j+1)+1):
                lower = max(0,abs(2*fixed[h]-approximate_sum)-2)
                if lower*scale >= (approximate_sum+2)*upper_scaled:
                    continue
                a,b = values[i]
                c,d = values[k]
                e,f = values[h]
                numerator,denominator = a*d+b*c,b*d
                error = abs(2*e*denominator-numerator*f)
                total = numerator*f
                gap = c*b-a*d
                distinct = all(gap != (m*n)*denominator for m in (1,2,4))
                vectors = [points[index][1] for index in (i,h,k)]
                if error==0:
                    hits.append((vectors,distinct,relation_norm(vectors),
                                 (points[k][0]-points[i][0])/2,points[h][0]))
                elif distinct and (best is None or error*best[1]<best[0]*total):
                    best = (error,total,vectors)
                    upper_scaled = (error*scale+total-1)//total
    return hits,best


def reciprocal_controls(points):
    # Two distinct abscissae per axis, with exact reciprocal normalized steps.
    # Compare both choices of centre on each axis after matching the step class.
    lookup = {}
    for n, rows in points.items():
        coords = [modulo(x) for x,_ in rows]
        inv_n = pow(n,-1,P)
        for i,k in combinations(range(len(rows)),2):
            gap = (coords[k]-coords[i])*inv_n % P
            if gap:
                lookup.setdefault(gap,[]).append((n,i,k))
    exact, scale_ok, best = 0,0,None
    for gap, left in lookup.items():
        reciprocal = pow(gap,-1,P)
        if reciprocal < gap or reciprocal not in lookup:
            continue
        for n,i,k in left:
            for m,j,l in lookup[reciprocal]:
                if gap==reciprocal and (n,i,k) > (m,j,l):
                    continue
                first, second = points[n], points[m]
                d = first[k][0]-first[i][0]
                s = second[l][0]-second[j][0]
                if d*s != m*n:
                    continue
                exact += 1
                if not square_rat(d/m):
                    continue
                if d/n in (Q(1,2),1,2):
                    continue
                for u in (i,k):
                    for v in (j,l):
                        x, y = first[u][0], second[v][0]*d/m
                        if min(x,y)<=n+d:
                            continue
                        scale_ok += 1
                        error = abs(x-y)/max(x,y)
                        if best is None or error<best[0]:
                            best=(error,n,m,first[u][1],second[v][1])
    return exact,scale_ok,None if best is None else [float(best[0]),*best[1:]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("census",type=argparse.FileType())
    parser.add_argument("--box",type=int,default=12)
    parser.add_argument("--census-only",action="store_true")
    args = parser.parse_args()
    records = [json.loads(line) for line in args.census]
    audit_census(records)
    if args.census_only:
        return
    sys.set_int_max_str_digits(0)
    axes = {}
    triples = {}
    for n,_,__,lo,hi,___,raw_basis in records:
        if n>300 or (lo,hi)!=(2,2):
            continue
        assert len(raw_basis)==2,n
        basis = [tuple(map(Q,p)) for p in raw_basis]
        assert all(y*y==x*(x*x-n*n) for x,y in basis),n
        floor = (n.bit_length()-1)*LOG2_LOW/8
        index_upper = sum(height_upper(n,p[0]) for p in basis)//floor
        assert index_upper<31,(n,index_upper)
        rows = double_points(n,basis,args.box)
        axes[n] = rows
        hits,best = near_and_exact(n,rows)
        triples[n] = hits
        print("AXIS",json.dumps([n,raw_basis,index_upper,len(rows),len(hits),sum(t[1] for t in hits),
                                 [float(Q(*best[:2])),best[2]]]),flush=True)
    matched=0
    for n, hits in triples.items():
        for vectors, distinct, norm, step, centre in hits:
            if not distinct:
                continue
            print("DISTINCT_AXIS",n,vectors,norm,flush=True)
            for m, other_hits in triples.items():
                if not square_rat(step/m):
                    continue
                for v, other_distinct, other_norm, other_step, other_centre in other_hits:
                    if other_distinct and step*other_step==n*m and centre==other_centre*step/m:
                        matched+=1
                        print("MATCH",n,m,vectors,v,norm,other_norm,flush=True)
    print("PAIRS_TRIED",len(axes)*(len(axes)+1)//2,"ORDERED_MATCHES",matched,flush=True)
    print("RECIPROCAL_PARTIALS",reciprocal_controls(axes),flush=True)


if __name__=="__main__":
    main()
