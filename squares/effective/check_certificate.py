#!/usr/bin/env python3
"""Independent verifier and pair lookup for the compressed first-place certificate.

Uses only the Python standard library. No imports from the production sieve.
"""

from argparse import ArgumentParser
from collections import defaultdict
from functools import lru_cache
import gzip
from itertools import product
import json
from math import gcd,isqrt
from time import perf_counter

OFFSETS=(-1,0,1)


def require(ok, text):
    if not ok:
        raise ValueError(text)


def set_bits(value):
    while value:
        first=value & -value
        yield first.bit_length()-1
        value -= first


def signs(row):
    x,y,z=row
    return ((x,y,z),(-x,y,z),(x,y,-z),(-x,y,-z))


def preliminary(row):
    """The analytic/local one-profile exclusions, in a fixed order."""
    vals=[sum(oriented) for oriented in signs(row)]
    if not any(v%4==0 for v in vals):
        return 2,"no signed sum divisible by four"
    if not any(v%3==0 for v in vals):
        return 3,"no signed sum divisible by three"
    if sorted(row)==[0,1,1]:
        return 2,"distinct abscissae cannot be equal in Q_2"
    if sorted(row)==[1,1,2]:
        return 3,"signed group-progression obstruction over Q_3"
    return None


def primitive_profiles(bound):
    return ((x,y,z) for x in range(bound+1) for y in range(bound+1)
            for z in range(x,bound+1) if gcd(x,y,z)==1)


def profile_list(bound):
    return [q for q in primitive_profiles(bound) if preliminary(q) is None]


@lru_cache(maxsize=None)
def square_roots(mod):
    # All choices of a square root are available, even in the dyadic chart.
    roots=defaultdict(list)
    for r in range(mod):
        roots[r*r%mod].append(r)
    return dict(roots)


def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def families(p):
    if p==2:
        return [(1,d,s) for d in range(0,128,8) for s in range(0,128,8)]
    if p==3:
        return [(1,d,s) for d in (0,3,6) for s in (0,3,6)]
    sq=square_roots(p)
    pos=[d for d in range(p) if (1+d)%p in sq and (1-d)%p in sq]

    def fits(m,d,s):
        return all((m+i*s+j*d)%p in sq for i,j in product(OFFSETS,repeat=2))

    rows=[(1,d,s) for d in pos for s in pos if fits(1,d,s)]
    if -1%p in sq:
        rows.extend((0,1,s) for s in range(p) if fits(0,1,s))
        rows.append((0,0,1))
    return rows


def power_divisor(t,p,modulus):
    power=1
    while power<p*modulus and t%(p*power)==0 and modulus%(p*power)==0:
        power*=p
    return power


@lru_cache(maxsize=256)
def cusp_data(p,d2,s):
    mod,modroot,align=(64,128,4) if p==2 else (9,9,3)
    middle=[(1+i*s)%modroot for i in OFFSETS]
    tau=[]
    for x in middle:
        ratio=x*pow((x*x-d2)%modroot,-1,modroot)%modroot
        roots={r%mod for r in square_roots(modroot)[ratio]}
        t=min(roots)
        require(roots=={t,-t%mod},"incorrect cusp sign cover")
        tau.append(t)
    tau=tuple(t if t%align==tau[1]%align else -t%mod for t in tau)
    depth=power_divisor(s,p,modroot)
    return mod,tau,depth//(2 if p==2 else 1),depth//(4 if p==2 else 1)


def field_add(a,b,p,d):
    if a is None:
        return b
    if b is None:
        return a
    x,y=a
    xx,yy=b
    if x==xx:
        if (y+yy)%p==0:
            return None
        numerator,denominator=3*x*x-d*d,2*y
    else:
        numerator,denominator=yy-y,xx-x
    slope=numerator*pow(denominator,-1,p)%p
    X=(slope*slope-x-xx)%p
    return X,(slope*(x-X)-y)%p


@lru_cache(maxsize=None)
def double_sizes(p):
    sq=square_roots(p)
    d2=next(r for r in range(1,p) if r not in sq)
    return tuple((1+sum(len(sq.get((x*x*x-d*d*x)%p,())) for x in range(p)))//4
                 for d in (1,d2))


def condition(p,m,d,s):
    if p<5:
        mod,tau,Cmod,Dmod=cusp_data(p,d*d%(128 if p==2 else 9),s)
        def additive(row):
            a,b,c=row
            for x,_,z in signs(row):
                total=x+b+z
                if (x*tau[0]+b*tau[1]+z*tau[2])%mod:
                    continue
                if (total%Cmod==0 if total else (z-x)%Dmod==0):
                    return True
            return False
        return additive

    xs=[(m+i*s)%p for i in OFFSETS]
    if not d:
        if 0 in xs:
            index=xs.index(0)
            sizes=double_sizes(p)
            return lambda row: row[index]%p==0 or any(gcd(row[index],v)>1 for v in sizes)
        if not s:
            return lambda row:any((sum(c)%p==0 and
                                   (sum(c)!=0 or (c[2]-c[0])%p==0)) for c in signs(row))
        sq=square_roots(p)
        ratios=[sq[pow(x,-1,p)][0] for x in xs]
        return lambda row:any(sum(a*b for a,b in zip(u,ratios))%p==0 for u in signs(row))

    sq=square_roots(p)
    points=[(x,sq[(x*x*x-d*d*x)%p][0]) for x in xs]
    multiples=[{0:None,1:q} for q in points]

    def multiple(index,k):
        store=multiples[index]
        if k not in store:
            # A left-to-right binary walk, separate from the generator's recursion.
            val=None
            for bit in bin(k)[2:]:
                val=field_add(val,val,p,d)
                if bit=="1":
                    val=field_add(val,points[index],p,d)
            store[k]=val
        return store[k]

    if not s and points[1][1]:
        def same_abscissa(row):
            for coeff in signs(row):
                total=sum(coeff)
                if not total and (coeff[2]-coeff[0])%p:
                    continue
                if multiple(1,abs(total)) is None:
                    return True
            return False
        return same_abscissa

    def general(row):
        a,b,c=row
        R,T,U=[multiple(i,n) for i,n in enumerate(row)]
        for x,_,z in signs(row):
            V=None if R is None else (R[0],R[1] if x>=0 else -R[1]%p)
            W=None if U is None else (U[0],U[1] if z>=0 else -U[1]%p)
            if field_add(field_add(V,W,p,d),T,p,d) is None:
                return True
        return False

    return general


def decode(certificate):
    bound=certificate["bound"]
    character=certificate["character_exclusion"]
    require(certificate["version"]==1 and bound>=1,"bad header")
    # The coupled (1,2,3) proof is unnecessary for the published certificate.
    require(character is False,"checker requires the single-place certificate variant")
    qs=profile_list(bound)
    require(qs==[tuple(q) for q in certificate["profiles"]],"profile list mismatch")
    return qs


def check(certificate):
    qs=decode(certificate)
    n=len(qs)
    full=(1<<n)-1
    live=[full]*n
    stages=certificate["stages"]
    require([d["p"] for d in stages[:2]]==[2,3],"missing first stages")
    previous=1
    for stage in stages:
        p=stage["p"]
        require(prime(p) and p>previous,"nonincreasing/nonprime stage")
        previous=p
        residues=families(p)
        require(len(residues)==stage["configurations"],f"family count at {p}")
        require(0<=stage["examined"]<=len(residues),f"invalid visit count at {p}")
        erase=[]
        row_seen=0
        column_seen=0
        for r,c in stage["rectangles"]:
            x,y=int(r,16),int(c,16)
            require(x>0 and y>0 and (x|y)&~full==0,f"bad rectangle at {p}")
            require(not(x & row_seen),f"repeated row at {p}")
            row_seen |= x
            column_seen |= y
            erase.append((x,y))
            for i in set_bits(x):
                require(y & ~live[i]==0,f"already excluded at {p}")
                live[i] ^= y
        require(sum(x.bit_count() for x in live)==stage["survivors"],f"survivor count at {p}")

        if erase:
            require(stage["examined"]==len(residues),f"incomplete stage at {p}")
            relevant=[(i,qs[i]) for i in set_bits(row_seen|column_seen)]
            cache={}
            def allowed(m,d,s):
                key=(((d*d%(128 if p==2 else 9)),s) if p<5 else (m,d,s))
                if key not in cache:
                    test=condition(p,m,d,s)
                    cache[key]=sum(1<<i for i,q in relevant if test(q))
                return cache[key]
            for m,d,s in residues:
                left=allowed(m,d,s) & row_seen
                if left:
                    right=allowed(m,s,d) & column_seen
                    require(not any(left&x and right&y for x,y in erase),
                            f"compatible erased pair at {p}, chart {(m,d,s)}")
        print(p,len(residues),stage["survivors"],flush=True)
    require(not any(live),"certificate leaves uncovered profile pairs")
    print(f"verified {n*n} ordered pairs after one-profile obstructions at bound {certificate['bound']}")
    signed=sum((1 if q[0]==q[2] else 2)*(1<<sum(x!=0 for x in q))
               for q in primitive_profiles(certificate["bound"]))
    print(f"full ordered signed domain {signed*signed} pairs, including one-profile obstructions")


def lookup(cert,left,right):
    qs=decode(cert)
    raw=[tuple(map(int,s.split(","))) for s in (left,right)]
    normalized=[]
    for q in raw:
        require(len(q)==3 and gcd(*q)==1 and max(map(abs,q))<=cert["bound"],"profile is out of scope")
        a,b,c=map(abs,q)
        t=(min(a,c),b,max(a,c))
        obstruction=preliminary(t)
        if obstruction:
            print(t,obstruction)
            return
        normalized.append(t)
    a,b=(1<<qs.index(q) for q in normalized)
    for stage in cert["stages"]:
        if any(a&int(r,16) and b&int(c,16) for r,c in stage["rectangles"]):
            p=stage["p"]
            require(prime(p),"nonprime witness")
            search=families(p)
            require(len(search)==stage["configurations"]==stage["examined"],"incomplete witness")
            for m,d,s in search:
                require(not (condition(p,m,d,s)(normalized[0]) and
                             condition(p,m,s,d)(normalized[1])),
                        f"compatible witness at {p}, chart {(m,d,s)}")
            print(normalized,"verified place",p,"families examined",len(search))
            return
    raise ValueError("uncovered pair")


def main():
    parser=ArgumentParser()
    parser.add_argument("certificate")
    parser.add_argument("--pair",nargs=2,metavar=("ROW","COLUMN"))
    args=parser.parse_args()
    with gzip.open(args.certificate,"rt") as source:
        cert=json.load(source)
    t0=perf_counter()
    if args.pair:
        lookup(cert,*args.pair)
    else:
        check(cert)
        print(f"independent replay {perf_counter()-t0:.3f}s")


if __name__=="__main__":
    main()

