"""Private branch polynomial, base automorphism tests, and residual norms."""
import csv
import gzip
from math import gcd
from pathlib import Path
from cypari2 import Pari
from flint import nmod_poly

ROOT=Path(__file__).resolve().parents[1]
gp=Pari()
P=65537

def poly(vals):
    return nmod_poly(vals,P)

def xmap(n):
    E=gp.ellinit([gp.Mod(-1,P),0])
    f,g=E.ellxn(n)
    return tuple(poly([int(a.lift()) for a in v.Vecrev()]) for v in (f,g))

def check(q):
    l,m,r=q
    a,b,w1,w2,w=(r,m,2,-1,1) if not l else (r,l,1,1,2)
    A,B=xmap(a)
    C,D=xmap(b)
    f=w1*A*D+w2*C*B
    g=w*B*D
    x=poly([0,1])
    N=a*a+b*b-2
    Ptot=poly([1])
    for j in (-1,0,1):
        block,rem=divmod(f+j*g,x+j)
        assert not rem and block.degree()==N and block.gcd(block.derivative()).degree()==0
        assert Ptot.gcd(block).degree()==0 and all(block(e) for e in (0,1,-1))
        Ptot*=block
    n=3*N
    c=(-n-4*int(Ptot[2])*pow(int(Ptot[0]),-1,P))%P
    rho=int(Ptot(1))*pow(int(Ptot(0)),-1,P)%P
    assert c and rho!=pow(2,n,P)
    # Independent chord-law evaluation at generic x points. M=(w1*x(aQ)+w2*x(bQ))/w.
    def multiple(x0,k):
        f0=(x0**3-x0)%P
        old,vy=x0,1
        for n0 in range(1,k):
            slope=(3*x0*x0-1)*pow(2*f0,-1,P) if n0==1 else (vy-1)*pow(old-x0,-1,P)
            nx=(f0*slope*slope-old-x0)%P
            vy=(slope*(x0-nx)-1)%P
            old=nx
        return old
    for x0 in (3,5,11):
        val=(w1*multiple(x0,a)+w2*multiple(x0,b))*pow(w,-1,P)%P
        assert val==int(f(x0)/g(x0))
        assert int(Ptot(x0))==int(g(x0)**3)*val*(val*val-1)*pow(x0**3-x0,-1,P)%P
    print(q,N,N//4-1,N//8-1,c,rho,pow(2,n,P))

if __name__=="__main__":
    with (ROOT/"profiles/two-support-74.csv").open() as fd:
        qs=[tuple(int(r[k]) for k in ("left","middle","right")) for r in csv.DictReader(fd)
            if not r["first_three_column_obstruction_prime"]]
    canonical=sorted({min(q,q[::-1]) for q in qs},key=lambda q:(max(q),q))
    cases=[q for q in canonical if q[0]!=0 or q[-1]!=1]
    assert len(canonical)==33
    for q in cases:
        if max(q)<=17: check(q)
    with gzip.open(ROOT/"profiles/residual-74.csv.gz","rt") as fd:
        residual=[tuple(int(r[k]) for k in ("left","middle","right")) for r in csv.DictReader(fd)]
    print("norm <= 6",sorted(q for q in residual if max(q)<=6))

