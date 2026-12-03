"""Compare saturated conics with actual three-term elliptic chords on smooth discs."""
from fractions import Fraction
from itertools import permutations, product
from math import isqrt, lcm
from part5_factors import forms, pari

EXCEPTIONAL = (7321, 517249, 521041, 1310999)


def add(P,Q,D,p):
    if P is None or Q is None:
        return Q if P is None else P
    x,y=P
    u,v=Q
    if x==u and (y+v)%p==0:
        return None
    rise,run=(3*x*x-D*D,2*y) if x==u else (v-y,u-x)
    m=rise*pow(run,-1,p)%p
    z=(m*m-x-u)%p
    return z,(m*(x-z)-y)%p


def mul(n,P,D,p):
    Q=None
    for _ in range(n):
        Q=add(P,Q,D,p)
    return Q


def search(a,b,p):
    sq={k*k%p:k for k in range(p)}
    forms_a,forms_b=forms(a),forms(b)
    out={}
    witness=None
    for D in (1,next(k for k in range(2,p) if k not in sq)):
        inv=pow(D,-1,p)
        points={x:(x,sq[x*(x*x-D*D)%p]) for x in range(p)
                if all((x+i*D)%p in sq and (x+i*D)%p for i in (-1,0,1))}
        multiples={n:{x:mul(n,P,D,p) for x,P in points.items()} for n in (2,a,b)}
        for u,v in product(points,repeat=2):
            w=(2*u-v)%p
            if w not in points or len({(z+j*D)%p for z,j in product((w,u,v),(-1,0,1))})!=9:
                continue
            W,F,G=multiples[2][w],multiples[a][u],multiples[b][v]
            if not all((W,F,G)) or len({W[0],F[0],G[0]})!=3:
                continue
            for s,t in product((1,-1),repeat=2):
                T=(F[0],s*F[1]%p)
                V=(G[0],t*G[1]%p)
                if add(W,T,D,p)!=(V[0],-V[1]%p):
                    continue
                y=(points[w][1],s*points[u][1]%p,t*points[v][1]%p)
                if (2*(-2*y[1])-a*y[0])%p==0 and (2*y[2]-b*y[0])%p==0:
                    continue
                slope=(T[1]-W[1])*pow(T[0]-W[0],-1,p)%p
                intercept=(W[1]-slope*W[0])%p
                assert slope*slope%p==(W[0]+T[0]+V[0])%p
                X,Y=u*inv%p,v*inv%p
                for h in (-1,0,1):
                    left=int(forms_a[h](X)*forms_b[None](Y))%p
                    right=int(forms_b[h](Y)*forms_a[None](X))%p
                    z=(slope*h*D+intercept)**2%p
                    assert z==(W[0]-h*D)*(T[0]-h*D)*(V[0]-h*D)%p
                    if not left or not right:
                        continue
                    U=left*left%p
                    V2=right*right%p
                    for orientation,values in enumerate(((U,V2),(V2,U))):
                        m,n=values
                        test=(2*n-m)%p
                        if test and test not in sq:
                            out.setdefault((h,orientation),(D,w,u,v,y,left,right,test))
                if witness is None:
                    witness=(D,w,u,v,y)
    return out,witness


def check(a,b,p,cert):
    # Independent multiplications on the physical curve; no division forms.
    for (h,orientation),(D,w,u,v,y,L,R,test) in cert.items():
        E=pari.ellinit([pari.Mod(-D*D,p),pari.Mod(0,p)])
        P=[[pari.Mod(x,p),pari.Mod(z,p)] for x,z in zip((w,u,v),y)]
        W=[E.ellmul(T,k) for T,k in zip(P,(2,a,b))]
        assert E.elladd(E.elladd(W[0],W[1]),W[2])==[0]
        assert all(pari.kronecker((x+j*D)%p,p)==1
                   for x,j in product((w,u,v),(-1,0,1)))
        # Compare the square ratio itself with the direct abscissa changes.
        ratio=(W[1][0]-h*D)/(u-h*D)/((W[2][0]-h*D)/(v-h*D))
        assert ratio==pari.Mod(L*L,p)/(R*R)
        if orientation:
            ratio=1/ratio
        assert int(pari.kronecker(int((2-ratio).lift()),p))==-1
        assert pow(test,(p-1)//2,p)==p-1


def rational_chord():
    """A genuine chord on the deleted diagonal, where all three row roots coincide."""
    D=24
    P=(Fraction(25),Fraction(35))
    E=pari.ellinit([-D*D,0])
    xs={}
    Q=P
    for n in range(2,6):
        x,y=Q
        u,v=P
        slope=(3*x*x-D*D)/(2*y) if Q==P else (v-y)/(u-x)
        X=slope*slope-x-u
        Q=(X,slope*(x-X)-y)
        assert Q==tuple(Fraction(str(z)) for z in E.ellmul([25,35],n))
        xs[n]=Q

    def root(z):
        t=Fraction(isqrt(z.numerator),isqrt(z.denominator))
        assert t*t==z
        return t

    for indices in ((2,3,-5),(2,-5,3)):
        W=[(xs[abs(n)][0],xs[abs(n)][1]*(1 if n>0 else -1)) for n in indices]
        (x,y),(u,v),(z,w)=W
        slope=(v-y)/(u-x)
        assert w-y==slope*(z-x) and slope*slope==x+u+z
        b=lcm(*(root(t).denominator for t in (x,u,z)))
        L=abs(slope)*b
        assert L.denominator==1 and L%4==3
        for shifts in [(0,0,0),*permutations((-1,0,1))]:
            U=[b*root(t-h*D) for t,h in zip((x,u,z),shifts)]
            assert all(t.denominator==1 for t in U) and sum(t*t for t in U)==L*L
            for t,sign in product(U,(-1,1)):
                N=int(L+sign*t)
                assert N>0
                rep=pari.qfbsolve(pari.Qfb(1,0,1),N,2)
                assert len(rep)==2 and sum(int(k)**2 for k in rep)==N
        print(indices,'degenerate rational control: b,L',b,L)


def verify():
    rational_chord()
    p=409
    assert all(p%q for q in range(2,isqrt(p)+1))
    assert p%8==1 and all(pow(q,(p-1)//2,p)==1 for q in EXCEPTIONAL)
    for a,b in ((3,5),(5,3)):
        for p0 in (43,73,97,p):
            cert,witness=search(a,b,p0)
            check(a,b,p0,cert)
            print((a,b),p0,'failed conics',sorted(cert),'strict chart',witness)
            if p0==p:
                assert set(cert)==set(product((-1,0,1),(0,1)))
                print('split-prime witnesses',cert)


if __name__=='__main__':
    verify()
