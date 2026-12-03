"""Cartier-Manin factors from the bidegree-(14,6) model in P1 x P1."""
import sys
from flint import nmod_poly,nmod_mat
from part3_sextic import sextic,terms,disc,cycles

def matrix(f,p):
    # The stride separates all exponents of the second variable in f^(p-1).
    stride=6*(p-1)+1
    data=[0]*(14*stride+7)
    for (i,j),v in terms(f).items():
        data[i*stride+j]=v%p
    power=nmod_poly(data,p)**(p-1)
    interior=[(i,j) for i in range(1,14) for j in range(1,6)]
    def coeff(i,j):
        return int(power[i*stride+j]) if 0<=i<=14*(p-1) and 0<=j<stride else 0
    return nmod_mat([[coeff(p*i-k,p*j-l) for k,l in interior] for i,j in interior],p)

def analyze(b,p):
    M=matrix(sextic(b),p)
    z=nmod_poly([0,1],p)
    long=[]
    for f,e in M.charpoly().factor()[1]:
        if not f[0] or any(z.pow_mod(n,f)==1 for n in range(1,131)):
            continue
        long.extend([f]*e)
    return sorted(f.degree() for f in long)

if __name__=="__main__":
    from sympy import primerange
    for p in primerange(17,int(sys.argv[1]) if len(sys.argv)>1 else 260):
        if p%8!=1:
            continue
        for b in (-2,1):
            factors=analyze(b,p)
            print(p,b,sum(factors),factors,flush=True)

