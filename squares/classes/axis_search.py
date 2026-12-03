"""Rank-three axis search, including exact 2- and 3-adic digits."""
import argparse
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, gcd, isqrt, lcm
from pathlib import Path
import subprocess
import tempfile

from search import exact_x, is_prime, multiply, rank_rows, square


SMALL = (11, 19, 43, 59, 67, 83, 107, 131, 139, 163, 179, 211)
LARGE = (1000000007, 1000000009)
DEPTH_CAP = 4
STATE_STRIDE = 32


def valuation(n, p):
    assert n
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def residue(x, modulus):
    assert gcd(x.denominator, modulus) == 1
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def log_residue(n, P, p, precision):
    x, y = P
    z = -x/y
    assert z.numerator % p == 0 and z.denominator % p
    # Invariant differential (1+4n^2 z^4)^(-1/2) dz.
    modulus = p**precision
    return sum(residue(Q((-1)**k*comb(2*k,k)*n**(2*k),4*k+1)*z**(4*k+1),modulus)
               for k in range(precision)) % modulus


def local_input(n, basis, p):
    nonformal_possible = p == 3 and n % 3 == 0
    scale = 3 if nonformal_possible else 1
    precision = DEPTH_CAP + (5 if p == 2 else 3) + int(nonformal_possible)
    points = [multiply(n,2,g) for g in basis]
    cusp = []
    for x,y in points:
        if x.denominator % p == 0:
            cusp.append(0)
        else:
            assert nonformal_possible and x.numerator%p and y.numerator%p
            cusp.append(residue(-x/y,p))
    logs = [log_residue(n,multiply(n,scale,point),p,precision) for point in points]
    return [p**precision, scale, *logs, *cusp]


def input_row(row, small, large):
    n = row["n"]
    basis = [tuple(map(Q,g)) for g in row["basis"]]
    return " ".join(map(str, [n, *(x for point in basis for x in point),
                              *local_input(n,basis,2), *local_input(n,basis,3),
                              *small, *large]))


def exact_board(n, abscissae):
    """Exact confirmation and the primitive root and step constraints."""
    x,y,z = abscissae
    if x+z != 2*y or x == z:
        return None
    x,z = min(x,z),max(x,z)
    cells = [v+j*n for v in (x,y,z) for j in (-1,0,1)]
    assert all(v>0 and square(v) for v in cells)
    assert len(set(cells)) == 9 # Fermat's four-square theorem for a collision.
    roots = [Q(isqrt(v.numerator),isqrt(v.denominator)) for v in cells]
    scale = lcm(*(r.denominator for r in roots))
    ints = [int(r*scale) for r in roots]
    assert gcd(*ints) == 1
    e = ints[4]
    D,S = n*scale**2, (y-x)*scale**2
    assert S.denominator == 1 and D%24 == S%24 == 0
    assert e>=65 and all(gcd(r,6)==1 for r in ints)
    assert e*e > D+S
    assert min(D,S)**2 >= 4*(e-1)**2*(2*e-1)
    return e,D,int(S)


def direct_key(n, x, small, large):
    states = []
    for p in (2,3):
        v = valuation(x.denominator,p)
        assert v%2 == 0
        r = min(v//2, DEPTH_CAP)
        digits = (min(5,4*r+2*valuation(n,2)) if p==2 else 3) if 0<r<DEPTH_CAP else 0
        u = residue(x*p**(2*r),p**digits) if digits else 0
        states.append(STATE_STRIDE*r+u)
    for p in (*small,*large):
        pole = p in small and p or -1
        states.append(pole if x.denominator%p==0 else residue(x,p))
    return states


def direct_candidates(n, abscissae, small, large, prefix):
    result, exact = set(), set()
    for i,j,k in combinations(range(len(abscissae)),3):
        for a,b,c in ((i,j,k),(i,k,j),(j,i,k)):
            x,y,z = (abscissae[t] for t in (a,b,c))
            denominators = (x.denominator,y.denominator,z.denominator)
            A,B,C = denominators
            F = x.numerator*B*C-2*y.numerator*A*C+z.numerator*A*B
            if F == 0:
                exact.add((a,b,c))
            for p in (2,3):
                depths = {min(valuation(d,p)//2,DEPTH_CAP) for d in denominators}
                if len(depths)!=1:
                    break
                r = depths.pop()
                if 0<r<DEPTH_CAP:
                    t = min(5,4*r+2*valuation(n,2)) if p==2 else 3
                    if residue((x+z-2*y)*p**(2*r),p**t):
                        break
            else:
                good = (*small[:prefix-2],*large)
                if all(F%p==0 and (p%8!=3 or sum(d%p==0 for d in denominators) in (0,3))
                       for p in good):
                    result.add((a,b,c))
    assert exact <= result
    return result, exact


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("join",type=Path)
    parser.add_argument("radius",type=int)
    parser.add_argument("--table",type=Path,default=Path(__file__).parent/"ranks-20000.jsonl")
    parser.add_argument("--only",type=int,nargs="+")
    parser.add_argument("--direct",action="store_true")
    parser.add_argument("--prefix",type=int,choices=range(2,10),default=2)
    args = parser.parse_args()
    rows = {r["n"]:r for r in rank_rows(args.table,3) if not args.only or r["n"] in args.only}
    assert rows and (not args.only or set(rows)==set(args.only))
    assert all(is_prime(p) for p in (*SMALL,*LARGE))
    if args.direct:
        assert args.radius <= 2
    primes = {n: [p for p in SMALL if n%p][:7] for n in rows}
    assert all(len(q)==7 for q in primes.values())
    large = (53,61) if args.direct else LARGE
    assert all(all(n%p for p in large) for n in rows)
    inp = "\n".join(input_row(r,primes[n],large) for n,r in rows.items())
    cmd = [str(args.join.resolve()),str(args.radius)]
    prefix = args.prefix if args.direct else 9
    print("radius",args.radius,"classes",len(rows),"prefix",prefix,"large",*large,flush=True)
    total = [0,0,0]
    completed = set()
    candidates = {n:set() for n in rows}
    labels = []
    if args.direct:
        labels = [v for v in product(range(-args.radius,args.radius+1),repeat=3) if v>(0,0,0)]
        point_x = {n:[exact_x(r,*v) for v in labels] for n,r in rows.items()}
        assert all(len(set(xs)) == len(labels) for xs in point_x.values())
        numbered = {v:i for i,v in enumerate(labels)}
        mapping = {}
        direct = subprocess.run([*cmd,"keys"],input=inp,text=True,capture_output=True,check=True)
        for line in direct.stdout.splitlines():
            _,n,i,*bits = line.split()
            n,i = int(n),int(i)
            assert (n,i) not in mapping
            mapping[n,i] = True
            assert list(map(int,bits)) == direct_key(n,point_x[n][i],primes[n],large),(n,i)
        assert len(mapping)==len(rows)*len(labels)
        print("direct residue vectors",len(mapping),flush=True)

    # A temporary input file keeps the stream safe even with many basis rows.
    with tempfile.TemporaryFile(mode="w+t") as src:
        src.write(inp)
        src.seek(0)
        with subprocess.Popen([*cmd,str(prefix)],stdin=src,stdout=subprocess.PIPE,text=True) as worker:
            for line in worker.stdout:
                tag,n,*values = line.split()
                n = int(n)
                values = tuple(map(int,values))
                if tag == "hit":
                    assert len(values)==9 and values not in candidates[n]
                    candidates[n].add(values)
                    continue
                assert tag=="case" and n not in completed
                size,*counts = values
                assert size == ((2*args.radius+1)**3-1)//2 and counts[-1]==len(candidates[n])
                exact = 0
                cache = {}
                for hit in sorted(candidates[n]):
                    coords = []
                    for i in (0,3,6):
                        key = hit[i:i+3]
                        if key not in cache:
                            cache[key] = exact_x(rows[n],*key)
                        coords.append(cache[key])
                    board = exact_board(n,coords)
                    if board is not None:
                        exact += 1
                        print("exact AP",n,*hit,board,flush=True)
                if args.direct:
                    expected, exact_direct = direct_candidates(n,point_x[n],primes[n],large,prefix)
                    witnessed = {tuple(numbered[h[i:i+3]] for i in (0,3,6)) for h in candidates[n]}
                    assert witnessed == expected,(n,len(witnessed),len(expected))
                    assert exact == len(exact_direct),(n,exact,len(exact_direct))
                print("class",n,"labels",size,"stages",*counts,"exact",exact,flush=True)
                total = [a+b for a,b in zip(total,counts,strict=True)]
                completed.add(n)
            assert worker.wait()==0
    assert completed==set(rows)
    print("total",*total,"direct",int(args.direct),flush=True)


if __name__=="__main__":
    main()
