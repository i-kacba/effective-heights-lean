"""Simple geometric zero certificates for both orientations of the former conic."""
from functools import cache
from itertools import product
from math import isqrt
from part5_factors import forms, pari

CONICS=((1,-2),(-2,1),(1,1))
# 0..2 are the quadratic conics; 3..5 omit one of the three chord abscissae.
KINDS=range(6)
REFEREE_PRIMES={3:{13,59,349,1021,7321,9349,190979,1310999},
                5:{37,151,479,1021,1789,3433,107339,521041}}


def ratio(n,h,X,m):
    a,b=forms(n)[h],forms(n)[None]
    return (int(a(X))*pow(int(b(X)),-1,m))**2 % m


def doubled(X,m):
    return (X*X+1)**2 * pow(4*X*(X*X-1),-1,m) % m


def equations(a,b,h,kind,u,v,m):
    w=doubled(2*u-v,m)
    z=u*ratio(a,0,u,m)%m
    t=v*ratio(b,0,v,m)%m
    chord=((z-t)**2*w*w-2*(z+t)*(z*t-1)*w+(z*t+1)**2)%m
    if kind<3:
        A,B=ratio(a,h,u,m),ratio(b,h,v,m)
        c,e=CONICS[kind]
        conic=c*A+e*B
    else:
        conic=w+z+t-(w,z,t)[kind-3]+h
    return chord,conic%m


def transverse(a,b,h,kind,u,v,p):
    m=p*p
    f,g=equations(a,b,h,kind,u,v,m)
    fu,gu=equations(a,b,h,kind,u+p,v,m)
    fv,gv=equations(a,b,h,kind,u,v+p,m)
    return (((fu-f)//p)*((gv-g)//p)-((fv-f)//p)*((gu-g)//p))%p


def valuation_one_lift(a,b,h,kind,p,u,v):
    """Solve the two first-digit equations (chord, radicand) = (0,p)."""
    m=p*p
    f,g=equations(a,b,h,kind,u,v,m)
    fu,gu=equations(a,b,h,kind,u+p,v,m)
    fv,gv=equations(a,b,h,kind,u,v+p,m)
    A,B,C,D=(fu-f)//p,(fv-f)//p,(gu-g)//p,(gv-g)//p
    inv=pow(A*D-B*C,-1,p)
    y,z=-f//p,1-g//p
    U=u+p*((D*y-B*z)*inv%p)
    V=v+p*((A*z-C*y)*inv%p)
    assert equations(a,b,h,kind,U,V,m)==(0,p)
    # Independent evaluation from the line-coefficient eliminant and PARI maps.
    row=[fs[0](pari.Mod(t,m)) for fs,t in
         zip(independent_equations(a,b,h),(2*U-V,U,V))]
    x,y,z=row
    assert (x*y+x*z+y*z+1)**2==4*(x+y+z)*x*y*z
    c,e=CONICS[kind]
    assert c*(y-h)/(pari.Mod(U,m)-h)+e*(z-h)/(pari.Mod(V,m)-h)==p
    return U,V


@cache
def independent_equations(a,b,h):
    """Differentiate the line-coefficient eliminant using PARI multiplication maps."""
    x=pari('x')
    E=pari.ellinit([-1,0])
    functions=[]
    for n in (2,a,b):
        N,D=E.ellxn(n)
        R=N/D
        S=(R-h)/(x-h)
        functions.append((R,R.deriv(),S,S.deriv()))
    return functions


def verify_one(a,b,h,kind,p,u,v,det):
    funcs=independent_equations(a,b,h)
    z,w=pari.Mod(u,p),pari.Mod(v,p)
    row=[tuple(f(arg) for f in fs) for fs,arg in zip(funcs,(2*z-w,z,w))]
    (x,dx,_,_), (y,dy,A,dA), (t,dt,B,dB) = row
    s1=x+y+t
    s2=x*y+y*t+t*x+1
    s3=x*y*t
    assert s2*s2==4*s1*s3
    assert s1 and s3 and all(X!=j for X,j in product((x,y,t),(-1,0,1)))
    assert A and B
    def diff(X,Y,Z):
        return 2*s2*(Y+Z)-4*(s3+s1*Y*Z)
    fu=2*dx*diff(x,y,t)+dy*diff(y,t,x)
    fv=-dx*diff(x,y,t)+dt*diff(t,x,y)
    if kind<3:
        c,e=CONICS[kind]
        assert c*A+e*B==0
        gu,gv=c*dA,e*dB
    else:
        assert x+y+t-(x,y,t)[kind-3]+h==0
        gu=(2*dx if kind!=3 else 0)+(dy if kind!=4 else 0)
        gv=(-dx if kind!=3 else 0)+(dt if kind!=5 else 0)
    assert fu*gv-fv*gu==det and det%p
    for j,k in product((-1,0,1),KINDS):
        if (j,k)==(h,kind):
            continue
        L=(y-j)/(z-j)
        R=(t-j)/(w-j)
        if k<3:
            c,e=CONICS[k]
            assert c*L+e*R!=0
        else:
            assert x+y+t-(x,y,t)[k-3]+j!=0


def zero_candidates(a,b,h,kind,p):
    """Meet two one-variable lists, recovering the third abscissa by progression."""
    maps={}
    for n in (2,a,b):
        table={}
        for u in range(2,p-1):
            if n==2:
                table[u]=doubled(u,p)
            elif int(forms(n)[None](u))%p:
                table[u]=(ratio(n,h,u,p) if kind<3 else u*ratio(n,0,u,p))%p
        maps[n]=table
    left,right=(a,b) if kind<=3 else ((2,b) if kind==4 else (2,a))
    matches={}
    for v,z in maps[right].items():
        matches.setdefault(z,[]).append(v)
    for u,z in maps[left].items():
        if kind<3:
            c,e=CONICS[kind]
            target=-c*z*pow(e,-1,p)%p
        else:
            target=(-z-h)%p
        for v in matches.get(target,[]):
            if kind==4:
                yield ((u+v)*pow(2,-1,p)%p,v)
            elif kind==5:
                yield (v,(2*v-u)%p)
            else:
                yield (u,v)


def search(a,b,limit=400,physical=False):
    found={}
    keys=list(product((-1,0,1),range(3) if physical else KINDS))
    for p in range(7,limit+1,2):
        if any(p%n==0 for n in range(2,isqrt(p)+1)) or (physical and p in REFEREE_PRIMES[a]):
            continue
        squares={n*n%p for n in range(1,(p+1)//2)}
        for h,kind in keys:
            if (h,kind) in found:
                continue
            for u,v in zero_candidates(a,b,h,kind,p):
                w=(2*u-v)%p
                cells={(x+j)%p for x,j in product((w,u,v),(-1,0,1))}
                if len(cells)!=9 or 0 in cells:
                    continue
                if physical and not (cells<=squares or cells.isdisjoint(squares)):
                    continue
                if not int(forms(a)[None](u))%p or not int(forms(b)[None](v))%p:
                    continue
                marks=(doubled(w,p),u*ratio(a,0,u,p)%p,v*ratio(b,0,v,p)%p)
                if len(set(marks))!=3 or set(marks)&{0,1,p-1} or sum(marks)%p==0:
                    continue
                if equations(a,b,h,kind,u,v,p)!=(0,0):
                    continue
                if any(equations(a,b,j,k,u,v,p)[1]==0
                       for j,k in product((-1,0,1),KINDS) if (j,k)!=(h,kind)):
                    continue
                det=transverse(a,b,h,kind,u,v,p)
                if det:
                    verify_one(a,b,h,kind,p,u,v,det)
                    if physical:
                        D=1 if cells<=squares else next(n for n in range(2,p) if n not in squares)
                        E=pari.ellinit([pari.Mod(-D*D,p),pari.Mod(0,p)])
                        points=[]
                        for n,z in zip((2,a,b),(w,u,v)):
                            X=pari.Mod(D*z,p)
                            Y=(X*(X-D)*(X+D)).sqrt()
                            points.append(E.ellmul([X,Y],n))
                        even,middle,end=points
                        assert any(E.elladd(E.elladd(even,E.ellmul(middle,s)),
                                            E.ellmul(end,t))==[0] for s,t in product((1,-1),repeat=2))
                    digits=valuation_one_lift(a,b,h,kind,p,u,v) if physical else ()
                    found[h,kind]=(p,u,v,det,*digits)
                    break
        if len(found)==len(keys):
            break
    return found


if __name__=='__main__':
    for a,b in ((3,5),(5,3)):
        found=search(a,b)
        print((a,b),'geometric',sorted(found.items()),flush=True)
        assert len(found)==18
        physical=search(a,b,4000,True)
        print((a,b),'physical',sorted(physical.items()),flush=True)
        assert len(physical)==9
