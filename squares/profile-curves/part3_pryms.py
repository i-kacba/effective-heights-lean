"""Hasse--Witt blocks of the six remaining sign-character orbits over B."""
from functools import lru_cache
from flint import nmod_poly,nmod_mat
from part3_sextic import sextic,terms,disc,pari
from part3_characters import sums

CHARS=((None,1),(0,1),(1,None),(1,0),(1,1),(1,-1))

def good(b,p):
    d=disc(b)*pari.Mod(1,p)
    return (d.poldegree()==54 and d.polcoef(0)!=0 and d.subst("t",1)!=0
            and pari.gcd(d,d.deriv()).poldegree()==0)

def poly(dic,p,stride):
    data=[0]*(max(i*stride+j for i,j in dic)+1)
    for (i,j),v in dic.items():
        data[i*stride+j]=v%p
    return nmod_poly(data,p)

def rad(e,f):
    # g_{W,e}=(u-e*s)*(1-s^2), g_{V,f}=(1-f*s)*(1-s^2).
    # f=0 contributes only 1-s^2.
    if e is None:
        return {(0,0):1,(1,0):f},1,0  # chosen orbit f=+1
    base={0:1,2:-1} if f is None else {0:1}
    if f:
        base[1]=-f
    D={(i,1):v for i,v in base.items()}
    for i,v in base.items():
        if e: D[i+1,0]=-e*v
    return D,(max(i for i,j in D)+1)//2,1

@lru_cache(maxsize=1)
def base_power(b,p):
    # The final polynomial has u degree at most 6(p-1)+(p-1)/2.
    stride=13*((p-1)//2)+1
    D={(2*i,j):v for (i,j),v in terms(sextic(b)).items()}
    return poly(D,p,stride)**(p-1)

def analyze(b,p,e,f,cutoff=0):
    stride=13*((p-1)//2)+1
    D,ls,lu=rad(e,f)
    out=base_power(b,p)*poly(D,p,stride)**((p-1)//2)
    indices=[(i,j) for i in range(1,28+ls) for j in range(1,6+lu)]
    def val(i,j):
        return out[i*stride+j] if i>=0 and 0<=j<stride and i*stride+j<=out.degree() else 0
    M=nmod_mat([[val(p*i-k,p*j-l) for k,l in indices] for i,j in indices],p)
    bound=max(cutoff,2*(135+len(indices)))
    z=nmod_poly([0,1],p)
    keep=[]
    for g,k in M.charpoly().factor()[1]:
        if not g[0] or any(z.pow_mod(n,g)==1 for n in range(1,bound+1)): continue
        keep.extend([g.degree()]*k)
    return sorted(keep)

def dimension(e,f):
    return 51+int(e is not None)+2*int(f is not None)

if __name__=="__main__":
    from sympy import primerange
    import sys
    for b in (-2,1):
        poss={key:{1,2} for key in CHARS}
        for p in primerange(17,int(sys.argv[1]) if len(sys.argv)>1 else 260):
            if p%8!=1 or not good(b,p): continue
            for key,remaining in poss.items():
                if not remaining: continue
                ds=analyze(b,p,*key)
                if sum(ds)==dimension(*key):
                    new=remaining & sums(ds)
                    if new!=remaining:
                        print(b,key,p,ds,sorted(new),flush=True)
                        poss[key]=new
        print("remaining",b,poss,flush=True)

