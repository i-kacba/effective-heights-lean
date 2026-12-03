"""Verify the displayed residue witnesses by repeated group addition."""
import json
from itertools import product
from math import isqrt
from pathlib import Path

from direct_check import addition


for line in Path(__file__).with_name("overlap.out").read_text().splitlines():
    p,D,word,P = json.loads(line)
    assert p>5 and all(p%d for d in range(2,isqrt(p)+1))
    assert 2*P[1][0]%p == (P[0][0]+P[2][0])%p
    assert len({x for x,y in P}) == 3
    assert P[0][1] == 0 and P[1][1] and P[2][1]
    # At the two odd-order rows dx = 2y dt; the row of order two has dx=0.
    assert (word[1]*P[2][1]+2*word[2]*P[1][1])%p
    for a,(x,y) in zip(word,P):
        assert (y*y-(x*x*x-D*D*x))%p == 0
        roots = [[r for r in range(p) if r*r%p==(x+j*D)%p] for j in (-1,0,1)]
        for l,b,r in product(*roots):
            if l*b*r%p == y:
                u=(l+b)*(b+r)%p
                H=(u,u*(l+r)%p)
                assert addition(H,H,D,p) == (x,y)
                break
        else:
            raise AssertionError((p,x))
        W=()
        for _ in range(a):
            W=addition(W,(x,y),D,p)
        assert not W
    print(tuple(word),"prime",p,"three doubles and exact orders verified")
