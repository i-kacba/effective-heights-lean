"""Separate equal-dimensional simple classes using the same Frobenius cutoff on both models."""
from itertools import product
from part3_certificates import CHARS,dim,dimension,linear,nonlinear,block,analyze,good

for weight in (-2,1):
    seen=set()
    for key in [*product(range(2),repeat=3),*CHARS]:
        signature=[]
        for p in (17,41):
            assert good(weight,p)
            if len(key)==3:
                d=25 if not any(key) else dim(*key)
                first,second=block,linear
            else:
                d=dimension(*key)
                first,second=analyze,nonlinear
            ds=tuple(first(weight,p,*key,cutoff=1500))
            assert ds==tuple(second(weight,p,*key,cutoff=1500)),(weight,p,key)
            signature.append(ds)
        witness=(d,*signature)
        assert witness not in seen,(weight,key,witness)
        seen.add(witness)
    print(weight,len(seen),"distinct isogeny classes",flush=True)

