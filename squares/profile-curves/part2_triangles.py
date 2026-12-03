"""All normalized square-cell residues and their second digits at inert primes."""
from itertools import product
from fractions import Fraction
from math import isqrt
from pathlib import Path
import sys
from flint import nmod_poly
from sympy import primerange

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"squares/effective"))
from curves import components

def charts(f,p):
    # Evaluate by rows in d, then factor the univariate polynomial in s.
    terms={}
    for (i,j),c in f.terms():
        terms.setdefault(int(i),{})[int(j)]=int(c)%p
    polys=[nmod_poly([row.get(j,0) for j in range(max(row)+1)],p)
           if (row:=terms.get(i)) else nmod_poly([],p) for i in range(max(terms)+1)]
    squares={x*x%p for x in range(p)}
    result=set()
    for d in range(p):
        if (1+d)%p not in squares or (1-d)%p not in squares:
            continue
        s_poly=nmod_poly([],p)
        for coeff in reversed(polys):
            s_poly=s_poly*d+coeff
        for s in (range(p) if not s_poly else (int(z) for z,_ in s_poly.roots())):
            if all((1+i*s+j*d)%p in squares for i in (-1,1) for j in (-1,0,1)):
                result.add((d,s))
    return result

def second_digits(f,d,s,p):
    fd,fs=[int(f.derivative(i)(d,s))%p for i in (0,1)]
    cells={(j,i):1+i*s+j*d for j,i in product((-1,0,1),repeat=2)}
    zeros={k:v for k,v in cells.items() if not v%p}
    if not zeros and (fd or fs):
        return p, True
    eq=[(fd,fs,int(f(d,s))//p%p)]
    eq.extend((j,i,n//p%p) for (j,i),n in zeros.items())
    # Every square with zero first digit has zero second digit.
    return sum(all((a*u+b*v+c)%p==0 for a,b,c in eq)
               for u,v in product(range(p),repeat=2)), False

def independent(profile,p,planes):
    # Glue an outside square progression to its reflection. The second plane
    # equation comes from repeated rational chord addition in referee code.
    from plane import plane
    raw=plane(profile,planes)
    _,fac=raw.factor()
    g,=[a for a,e in fac if a.total_degree()>1]
    sq={z*z%p for z in range(p)}
    pairs=set()
    for lo,hi in product(sq,repeat=2):
        mid=(lo+hi)*pow(2,-1,p)%p
        d=(hi-mid)%p
        if {mid,(2-lo)%p,(2-mid)%p,(2-hi)%p,(1-d)%p,(1+d)%p}<=sq:
            s=(mid-1)%p
            if int(g(d,s))%p==0:
                pairs.add((d,s))
    # Lift literally on small primes, including nonunit cells.
    counts={}
    if p<=67:
        sq2={z*z%(p*p) for z in range(p*p)}
        for d,s in pairs:
            count=0
            for u,v in product(range(p),repeat=2):
                D,S=d+p*u,s+p*v
                if all((1+i*S+j*D)%(p*p) in sq2 for i,j in product((-1,0,1),repeat=2)):
                    count+=int(int(g(D,S))%(p*p)==0)
            counts[d,s]=count
    return pairs,counts

if __name__=="__main__":
    sys.path.insert(0,str(ROOT/"reviews/squares-profile-curves"))
    from plane import multiples
    planes=multiples(5)
    for profile in ((2,3,5),(2,5,3)):
        f,=[g for g,_ in components(profile) if g.total_degree()>1]
        w=Fraction(int(f.derivative(0)(1,0)),int(f.derivative(1)(1,0)))
        assert w=={(2,3,5):Fraction(-840,841),(2,5,3):Fraction(120,169)}[profile]
        for ratio in (1-w,1+w):
            assert isqrt(ratio.numerator)**2==ratio.numerator
            assert isqrt(ratio.denominator)**2==ratio.denominator
        print("profile",profile,flush=True)
        for p in (p for p in primerange(7,300) if p%4==3):
            pairs=charts(f,p)
            lifts={k:second_digits(f,*k,p) for k in sorted(pairs)}
            if p in (7,11,19,23,31,43,59,67,83,107,139,211,283) or not any(a for a,b in lifts.values()):
                other,counts=independent(profile,p,planes)
                assert other==pairs
                assert all(lifts[k][0]==v for k,v in counts.items())
            live=[k for k,(a,b) in lifts.items() if a]
            good=[k for k,(a,b) in lifts.items() if b]
            assert good or (profile==(2,5,3) and p==7)
            if p==43:
                for d,s in live:
                    c=int(f(d,s))//p%p
                    a,b=[int(f.derivative(i)(d,s))%p for i in (0,1)]
                    digit=(-c*pow(a or b,-1,p))%p
                    assert not (a and b)
                    assert digit=={(0,3):25,(20,20):19,(23,20):23}[d,s]
            print(p,len(pairs),len(live),len(good),sum(a for a,b in lifts.values()),
                  live if len(live)<=6 else "",flush=True)

