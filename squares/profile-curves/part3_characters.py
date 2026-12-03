"""Cartier blocks for the seven index-two quotients of each triangle group."""
from functools import lru_cache
from math import comb
from flint import nmod_poly,nmod_mat
from part3_sextic import sextic,terms

def change_t(data,a,b):
    # t=z, 1-z, z/(z-1) for the branch pairs {0,inf}, {1,inf}, {0,1}.
    if not b:
        return data
    out={}
    for (i,j),v in data.items():
        degree=14-i if a else i
        shift=i if a else 0
        for k in range(degree+1):
            sign=(-1)**(degree-k if a else k)
            key=shift+k,j
            out[key]=out.get(key,0)+v*sign*comb(degree,k)
    return {k:v for k,v in out.items() if v}

@lru_cache(maxsize=1)
def power(b,p,a,e):
    stride=6*(p-1)+1
    data=[0]*(14*stride+7)
    for (i,j),v in change_t(terms(sextic(b)),a,e).items():
        data[i*stride+j]=v%p
    return nmod_poly(data,p)**(p-1)

def block(weight,p,a,b,c,cutoff=0):
    powf=power(weight,p,a,b)
    dt,du=1+int(bool(a or b)),1+c
    stride=6*(p-1)+1
    indices=[(i,j) for i in range(1,14*dt,dt) for j in range(1,6*du,du)]
    def val(i,j):
        i,j=i//dt,j//du
        return powf[i*stride+j] if 0<=i<=14*(p-1) and 0<=j<stride else 0
    M=nmod_mat([[val(p*i-k,p*j-l) for k,l in indices] for i,j in indices],p)
    z=nmod_poly([0,1],p)
    bound=max(cutoff,2*(14*dt-1)*(6*du-1))
    keep=[]
    for f,e in M.charpoly().factor()[1]:
        if not f[0]: continue
        if any(z.pow_mod(n,f)==1 for n in range(1,bound+1)): continue
        keep.extend([f.degree()]*e)
    return sorted(keep)

def dim(a,b,c):
    return 27 if a else 24+c+2*(b^c)

def sums(degs):
    poss={0}
    for d in degs: poss|={n+d for n in poss}
    return poss

if __name__=="__main__":
    import sys
    from sympy import primerange
    for weight in (-2,1):
        poss={(a,b,c):set(range(1,dim(a,b,c)//2+1)) for a in range(2)
              for b in range(2) for c in range(2) if a or b or c}
        for p in primerange(17,int(sys.argv[1]) if len(sys.argv)>1 else 600):
            if p%8!=1: continue
            for key,remaining in poss.items():
                if not remaining: continue
                ds=block(weight,p,*key)
                if sum(ds)==dim(*key):
                    new=remaining & sums(ds)
                    if new!=remaining:
                        print(weight,key,p,ds,sorted(new),flush=True)
                        poss[key]=new
        print("remaining",weight,poss,flush=True)

