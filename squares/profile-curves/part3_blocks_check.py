"""Independently recover the normalized Frobenius factors in the character certificates."""
from functools import lru_cache
from flint import nmod_poly,nmod_mat
from part3_check import chord_equation,gp

@lru_cache(maxsize=2)
def chord(b):
    return chord_equation(b)

def pack(dic,p,stride):
    # Reverse the Kronecker order used by the primary implementations.
    a=[0]*(1+max(i+stride*j for i,j in dic))
    for (i,j),v in dic.items():
        a[i+stride*j]=v%p
    return nmod_poly(a,p)

def keep(M,n):
    p=M.modulus()
    fac=gp.factor(gp.Polrev([int(v) for v in M.charpoly()])*gp.Mod(1,p))
    ds=[]
    for f,m in zip(*fac):
        if f.polcoef(0)==0: continue
        z=gp.Mod(gp('x')*gp.Mod(1,p),f)
        if all(z**k!=1 for k in range(1,n+1)):
            ds.extend([int(f.poldegree())]*int(m))
    return sorted(ds)

def linear(weight,p,a,b,c,cutoff=0):
    # Finite flat double cover y^2=t^a(1-t)^b u^c on the original surface.
    F=chord(weight)
    ls=(a+b+1)//2
    lu=c
    n=(p-1)//2
    stride=14*(p-1)+(a+b)*n+1
    powers=pack(F,p,stride)**(p-1)
    D={(a,c):1}
    if b: D[a+1,c]=-1
    powers*=pack(D,p,stride)**n
    indices=[(i,j) for j in range(1,6+lu) for i in range(1,14+ls)]
    def val(i,j):
        return powers[i+stride*j] if 0<=i<stride and j>=0 else 0
    M=nmod_mat([[val(p*i-k,p*j-l) for k,l in indices] for i,j in indices],p)
    return keep(M,max(cutoff,2*(65+len(indices))))

@lru_cache(maxsize=12)
def shifted(weight,e,f):
    # Rationalize the two branch points in s, and translate the u-line so its
    # marked branch is zero. Remove vertical fibres introduced by denominators.
    z,v=gp('t'),gp('x')
    s=((1-z)/(1+z) if f is None else z if f==0 else
       z-1 if e is None else f*(1-z))
    u=v+(e or 0)*s
    # Use Horner evaluation by u-degree for the polynomial F(s^2,u).
    coeff=chord(weight)
    F=gp(0)
    for j in reversed(range(7)):
        fj=gp.Polrev([coeff.get((i,j),0) for i in range(15)],z)
        F=F*u+fj.subst(z,s*s)
    F=F.numerator()
    F=F/F.content()
    m=max(int(v.poldegree(z)) for v in F.Vecrev() if v!=0)
    D={(i,j):int(F.polcoef(j).polcoef(i,z)) for j in range(7) for i in range(m+1)
       if F.polcoef(j).polcoef(i,z)}
    return D,m

def nonlinear(weight,p,e,f,cutoff=0):
    D,m=shifted(weight,e,f)
    dt=1 if f==0 else 2
    du=1 if e is None else 2
    stride=m*(p-1)+1
    power=pack(D,p,stride)**(p-1)
    indices=[(i,j) for j in range(1,6*du,du) for i in range(1,m*dt,dt)]
    def val(i,j):
        i,j=i//dt,j//du
        return power[i+stride*j] if 0<=i<stride and 0<=j<=6*(p-1) else 0
    M=nmod_mat([[val(p*i-k,p*j-l) for k,l in indices] for i,j in indices],p)
    return keep(M,max(cutoff,2*(m*dt-1)*(6*du-1)))

if __name__=="__main__":
    from part3_certificates import replay
    replay(independent=True)

