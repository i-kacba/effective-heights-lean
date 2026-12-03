"""Sextic projections of the two triangle curves and their geometric branch loci."""
from functools import cache
from cypari2 import Pari

pari=Pari()
pari.default("nbthreads",1)
pari.allocatemem(128<<20,silent=True)
t,x=pari("t"),pari("x")

@cache
def sextic(b):
    h=1-t
    E=pari.ellinit([-t*h*h,0])
    Q=[h,h*h]
    r,y=E.ellmul(Q,3)
    s,z=E.ellmul(Q,-2)
    r,s,y,z=r/h,s/h,y/h**2,z/h**2
    def numerator(k):
        return -x**3+3*k*x*x-t*x-t*k
    m=numerator(r)*(x-s)**2+b*numerator(s)*(x-r)**2
    n=2*h*(y*(x-s)**2+b*z*(x-r)**2)
    result=(m*m-(x**3-t*x)*n*n/h)/((x-r)**2*(x-s)**2)
    f=result.numerator()
    return f/f.content()

def terms(f):
    return {(i,j):int(v) for j,a in enumerate(f.Vecrev())
            for i,v in enumerate(
                                  [a.polcoef(i,"t") for i in range(max(0,int(a.poldegree("t")))+1)]) if v}

@cache
def disc(b):
    f=sextic(b)
    factors=pari.factor(pari.poldisc(f))
    data=[(a,int(e)) for a,e in zip(*factors)]
    branch,=[a for a,e in data if e==1]
    assert int(branch.poldegree())==54
    assert sorted((int(a.poldegree()),e) for a,e in data)==[(1,3),(1,4),(2,2),(2,4),(4,2),(21,2),(54,1)]
    return branch

def cycles(f,p):
    seen={}
    for t0 in range(2,p):
        g=f.subst("t",t0)*pari.Mod(1,p)
        if g.poldegree()!=6 or not pari.poldisc(g):
            continue
        fac=pari.factor(g)
        pattern=tuple(sorted(int(a.poldegree()) for a in fac[0]))
        seen.setdefault(pattern,t0)
    return seen

if __name__=="__main__":
    for b in (-2,1):
        f=sextic(b)
        print("profile weight",b,"bidegree",max(i for i,j in terms(f)),max(j for i,j in terms(f)))
        branch=disc(b)
        for p in (17,41,73,97):
            seen=cycles(f,p)
            if (6,) in seen and (1,5) in seen:
                print("S6 witnesses",p,seen[(6,)],seen[(1,5)])
                break
        else:
            raise AssertionError("missing cycle types")

