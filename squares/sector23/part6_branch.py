"""Verify the repeated-root bound on reductions and the adjacent torsion obstruction."""
from functools import cache
from math import gcd
from cypari2 import Pari
from flint import fmpz_poly,nmod_poly
from part3_discs import entries

pari=Pari()
E=pari.ellinit([-1,0])
X=fmpz_poly([0,1])


@cache
def multiplication(n):
    return tuple(fmpz_poly([int(f.polcoef(i)) for i in range(f.poldegree()+1)]) for f in E.ellxn(n))


def verify():
    checks=0
    max_excess=0
    for a,b in ((1,5),(5,1),(3,5),(5,3),(1,7)):
        A,B=multiplication(a)
        C,D=multiplication(b)
        for adj in (False,True):
            for h in (-1,0,1):
                k,l=(2,h) if adj else (-1,-2*h)
                G,rem=divmod(k*A*D+l*B*D-C*B,X+h)
                assert not rem and G.degree()==a*a+b*b-2
                if adj:
                    for n in range(2,18):
                        assert G.gcd(multiplication(n)[1]).degree()==0
                for p in (101,103,107,109,113,127,131,137,139,149,151):
                    if p<=2*(a*a+b*b):
                        continue
                    F=nmod_poly([int(z)%p for z in G.coeffs()],p)
                    assert F.degree()==G.degree()
                    extra=F.gcd(F.derivative()).degree()
                    assert extra<=3 and extra==sum(f.degree()*(e-1) for f,e in F.factor()[1])
                    max_excess=max(max_excess,extra)
                    for x in range(2,p-1):
                        d=pow(x,-1,p)
                        U,Ba=entries(a,d,p)
                        V,Bb=entries(b,d,p)
                        u,v=V[1-h]*Ba,U[1-h]*Bb
                        raw=2*v*v-u*u if adj else u*u+v*v
                        assert (int(F(x))==0)==(raw%p==0)
                    checks+=1
    print('branch polynomials and reductions',checks,'largest observed excess',max_excess)


if __name__=='__main__':
    verify()
