#!/usr/bin/env python3
"""Find useful split-prime residue charts for the two rank-one curves."""

import argparse
from math import isqrt,lcm


def add(P,Q,a,p):
    if P is None or Q is None:
        return Q if P is None else P
    x,y=P; X,Y=Q
    if x==X and (y+Y)%p==0:
        return None
    if x==X:
        m=(3*x*x+2*a[0]*x+a[1])*pow(2*y%p,-1,p)%p
    else:
        m=(Y-y)*pow((X-x)%p,-1,p)%p
    u=(m*m-a[0]-x-X)%p
    return u,(m*(x-u)-y)%p


def setup(name,i,p,gchoice=0):
    def div(x,y):
        return x*pow(y%p,-1,p)%p
    if name==13:
        pi=3-2*i
        c2,c1=-11-10*i,7+4*i
        a=(pi*c2%p, pi*pi*c1%p,pow(pi,4,p))
        def image(P):
            return "inf" if P is None else div(P[0],pi)
        return a,(0,pi*pi%p),(None,),image
    rho=1+4*i
    a=(i*rho*rho%p,-i*rho**3%p,0)
    root=-2+4*i
    aa=div(1,rho)
    bb=div(12-20*i,rho)
    cc=div(-10+28*i,rho)
    dd=div(-20-12*i,rho)
    def image(P):
        if P is None:
            return 0
        X,Y=P
        s=(root+div(16*X,rho*rho))%p
        q=div(64*Y,rho**3)
        v=(s*s-4*aa)%p
        t=(2*q+dd*s+2*bb)%p
        if v:
            return div(t,v)
        if t:
            return "inf"
        den=(dd*s+2*bb-2*q)%p
        num=(dd*dd-4*s-4*cc)%p
        if den:
            return div(num,den)
        assert num
        return "inf"
    if gchoice==1:
        s,q=-6-12*i,-32-8*i
        G=(div((s-root)*rho**2,16),div(q*rho**3,64))
    else:
        G=(4*i%p,(-2+8*i)%p)
    return a,G,(None,(0,0)),image


def orbit(G,a,p):
    P=None
    out=[]
    while not out or P is not None:
        out.append(P)
        P=add(P,G,a,p)
    return out


def chart_data(name,i,p,gchoice=0):
    a,G,tors,im=setup(name,i,p,gchoice)
    assert (G[1]**2-G[0]*(G[0]**2+a[0]*G[0]+a[1])-a[2])%p==0
    orb=orbit(G,a,p)
    tars=[[im(add(P,T,a,p)) for P in orb] for T in tors]
    sq={t*t%p for t in range(p)}
    c=1+sum(sum((y*y-x*(x*x+a[0]*x+a[1])-a[2])%p==0 for y in range(p))
            for x in range(p)) if p<=50 else 1+sum(1 if (v:= (x*(x*x+a[0]*x+a[1])+a[2])%p)==0 else 2 if v in sq else 0 for x in range(p))
    return tars,len(orb),c


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit",type=int,default=5)
    limit = parser.parse_args().limit
    for name in (13,17):
        for p in range(5,limit+1,4):
            if p==name or any(p % t==0 for t in range(2,isqrt(p)+1)):
                continue
            r=next(i for i in range(p) if i*i%p==p-1)
            A,n,N=chart_data(name,r,p)
            B,m,M=chart_data(name,-r,p)
            out=[]
            squares={k*k%p for k in range(p)}
            d2={t*t%p for t in range(p)
                if (1+t)%p in squares and (1-t)%p in squares}
            for j,(aa,bb) in enumerate(zip(A,B)):
                for k in range(lcm(n,m)):
                    s=aa[k%n]
                    if s==bb[k%m]:
                        out.append((j,k,s))
            if p==5:
                assert (n,m,N,M,out) == ((5,5,5,5,[(0,0,'inf'),(0,1,0),(0,4,0)]) if name==13
                        else (4,4,8,4,[(0,0,0),(1,3,0)]))
            if len(out)<=8 or p<=41:
                print(name,p,"orders",n,m,"groups",N,M,"classes",lcm(n,m),out,
                      "physical",[v for v in out if v[2] in d2 or v[2]=="inf"],flush=True)


if __name__=="__main__":
    main()

