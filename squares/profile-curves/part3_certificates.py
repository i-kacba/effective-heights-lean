"""Short selected-prime replay for the simple constituents. Set --check for the other models."""
from itertools import product
from math import gcd
from part3_characters import block,dim,sums
from part3_pryms import analyze,dimension,good
from part3_sextic import sextic,pari
from part3_blocks_check import linear,nonlinear

# Linear keys in lexicographic order (a,b,c) != (0,0,0). Nonlinear keys are
# the six non-fixed CM orbits of sign characters in CHARS.
from part3_pryms import CHARS
LINEAR={
    -2:[[97,193],[137],[73],[257,401],[97,193],[193,337],[41,137]],
    1:[[97],[137],[17,41],[41],[17],[17,41],[89,113,257]],
}
NONLINEAR={
    -2:[[137,193],[73,137,233],[353,31],[137,193,11],[73,233,313],[41,73]],
    1:[[73,233,313],[233],[281],[137,233],[73,137],[193,233]],
}

def replay(independent=False):
    for w in (-2,1):
        for mode,keys,primes in [
                ("linear",list(product(range(2),repeat=3))[1:],LINEAR[w]),
                ("nonlinear",CHARS,NONLINEAR[w])]:
            for key,places in zip(keys,primes,strict=True):
                if mode=="linear":
                    d=dim(*key)
                    method=linear if independent else block
                else:
                    d=dimension(*key)
                    method=nonlinear if independent else analyze
                left=set(range(1,d//2+1))
                for p in places:
                    assert good(w,p)
                    # Separability over the generic point of the vertical divisor.
                    assert pari.poldisc(sextic(w)*pari.Mod(1,p))!=0
                    ds=method(w,p,*key)
                    assert sum(ds)<=d and (independent or sum(ds)==d),(w,key,p,ds)
                    parts=[]
                    for d0 in ds:
                        k=1 if p%8==1 else gcd(4,d0)
                        parts.extend([d0//k]*k)
                    left &= {n+j for n in sums(parts) for j in range(d-sum(ds)+1)}
                    print(w,mode,key,p,ds,flush=True)
                print("possible proper dimensions",sorted(left),flush=True)
                assert not left,(w,mode,key,left)

if __name__=="__main__":
    import sys
    replay("--check" in sys.argv)

