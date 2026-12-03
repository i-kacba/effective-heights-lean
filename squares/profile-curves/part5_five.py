"""Exact point counts, Frobenius fields and geometric endomorphisms at genus five."""
import numpy as np
from cypari2 import Pari

gp = Pari()
gp.default("nbthreads", 1)
x, y = gp("x"), gp("y")
A = (5*x*x-2*x+1)*(x**4-12*x**3-26*x*x+52*x+1)
B = (x*x-2*x+5)*(x**4+52*x**3-26*x*x-12*x+1)
f = 2*B**2-A**2


def curve_count(p, degree):
    # Encode polynomial-basis digits in base p. Iterate multiplication by a
    # primitive root to tabulate logs; a scalar changes only the lowest digit.
    size = p**degree
    modulus = gp.minpoly(gp.ffprimroot(gp.ffgen(size)))
    relation = [-int(modulus.polcoef(i).lift()) % p for i in range(degree)]
    powers = [p**i for i in range(degree)]
    logs = np.full(size, -1, dtype=int)
    exp = np.empty(size-1, dtype=int)
    digits = [1]+[0]*(degree-1)
    for k in range(size-1):
        a = sum(i*j for i, j in zip(digits, powers))
        assert logs[a] == -1
        logs[a], exp[k] = k, a
        lead = digits[-1]
        digits = [lead*relation[0] % p]+[(u+lead*v) % p for u,v in zip(digits, relation[1:])]
    assert digits == [1]+[0]*(degree-1) and logs[0] == -1
    # In parallel Horner-evaluate f at every nonzero element and at zero.
    xx = np.arange(size)
    result = np.zeros(size, dtype=int)
    for c in f.Vec():
        prod = np.where((xx != 0) & (result != 0), exp[(logs[xx]+logs[result]) % (size-1)], 0)
        result = prod-prod%p+(prod+int(c))%p
    char = np.where(result == 0, 0, 1-2*(logs[result]%2))
    lc = int(f.pollead())%p
    assert lc
    return size+int(char.sum())+2*int(logs[lc]%2 == 0)


def main():
    discs = []
    for p in (3,5,11):
        counts = [curve_count(p,k) for k in range(1,6)]
        traces = [p**k+1-n for k,n in enumerate(counts,1)]
        c = [1]
        for k in range(1,6):
            value = -sum(c[k-j]*traces[j-1] for j in range(1,k+1))
            assert value%k == 0
            c.append(value//k)
        P=gp.Pol(c+[p**j*c[5-j] for j in range(1,6)])
        assert P == gp.hyperellcharpoly(f*gp.Mod(1,p))
        print(p,counts,P,flush=True)
        if p==3:
            assert sorted(h.poldegree() for h in gp.factor(P)[0]) == [4,6]
            continue
        assert gp.polisirreducible(P) and c[1]%p
        res = gp.polresultant(P,x*x-y*x+p)
        R = gp.factor(res)[0][0]
        assert res==p**5*R**2 and R.poldegree()==5
        assert len(gp.nfsubfields(P,2,1)) == 0
        quintics=gp.nfsubfields(P,5,1)
        assert len(quintics)==1 and gp.nfisisom(quintics[0],R) != 0
        discs.append(int(gp.nfdisc(R)))
        print("real field",R,discs[-1],flush=True)
    assert discs == [1068692000,4790737088336]


if __name__=="__main__":
    main()

