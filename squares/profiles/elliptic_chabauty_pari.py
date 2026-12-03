#!/usr/bin/env python3
"""Verify the split-place group, saturation and coefficients using PARI."""

from itertools import product

from cypari2 import Pari

P = Pari()
j = P("j")
NF = P.nfinit(j*j+1)
I = P.Mod(j,j*j+1)


def model(q,i):
    if q == 13:
        pi = 3-2*i
        G = [0,pi*pi]
        A = [0,pi*(-11-10*i),0,pi*pi*(7+4*i),pi**4]
        def image(z):
            return "inf" if len(z) == 1 else z[0]/pi
        return A,G,[[0]],image
    rho = 1+4*i
    A = [0,i*rho*rho,0,-i*rho**3,0]
    G = [4*i,-2+8*i]
    def image(z):
        if len(z) == 1:
            return P(0)
        s = -2+4*i+16*z[0]/rho**2
        v = 64*z[1]/rho**3
        a,b,c,d = (1/rho,(12-20*i)/rho,(-10+28*i)/rho,(-20-12*i)/rho)
        N,D = 2*v+d*s+2*b,s*s-4*a
        if D != 0:
            return N/D
        if N != 0:
            return "inf"
        D = d*s+2*b-2*v
        N = d*d-4*s-4*c
        assert N != 0 or D != 0
        return N/D if D != 0 else "inf"
    return A,G,[[0],[0,0]],image


def chart(q):
    M = 5 if q == 13 else 4
    images = []
    for r in (2,3):
        A,G,tors,image = model(q,P.Mod(r,5))
        E = P.ellinit(A,5)
        count = int(E.ellcard())
        assert count == (5 if q == 13 else (8 if r == 2 else 4))
        assert E.ellorder(G) == M
        if q == 17 and count == 4:
            for T in tors:
                # G and G+T have order four in a group of order four.
                assert E.ellorder(E.elladd(G,T)) == 4
        values = []
        for T,k in product(tors,range(M)):
            u = image(E.elladd(E.ellmul(G,k),T))
            values.append(u if isinstance(u,str) else int(u.lift()))
        images.append(values)
    passing = [divmod(k,M)+(s,) for k,(s,t) in enumerate(zip(*images)) if s == t]
    assert passing == ([(0,0,"inf"),(0,1,0),(0,4,0)] if q == 13
                       else [(0,0,0),(1,3,0)])
    print(q,"PARI residue classes:",passing)


def eval_p(z,e,r):
    ball = P(f"O(5^{e})")
    root = P.sqrt(-1+ball)
    if int(root.lift()) % 5 != r:
        root = -root
    absolute = P(z).lift()
    value = absolute.polcoef(0)+absolute.polcoef(1)*int(root.lift())
    return int(P.Mod(value,5**e).lift())


def exact_series(q):
    A,G,tors,T = model(q,I)
    E = P.ellinit(A,NF)
    assert E.ellisoncurve(G) and E.ellorder(G) == 0
    order = 5 if q == 13 else 4
    H = E.ellmul(G,order)
    z = -H[0]/H[1]
    z25 = [eval_p(z,2,r) for r in (2,3)]
    assert z25 == ([20,10] if q == 13 else [5,10])
    if q == 13:
        cases = [([0],2,1),(G,1,4),(E.ellmul(G,-1),1,1)]
    else:
        Q = E.elladd(tors[1],E.ellmul(G,-1))
        assert T(Q) == 0
        cases = [([0],1,1),(Q,1,4)]
    for Q,e,c in cases:
        assert T(Q) == ("inf" if e == 2 else 0)
        for k in (1,2,-1):
            S = T(E.elladd(Q,E.ellmul(H,k)))
            if e == 2:
                S = 1/S
            D = (eval_p(S,e+1,2)-eval_p(S,e+1,3)) % 5**(e+1)
            assert D == 5**e*(c*k**e % 5)
    print(q,"PARI coefficients and saturation depth:",z25,[(e,c) for _,e,c in cases])


def extra_prime_check():
    d = P("d")
    for q,p in ((13,17),(13,29),(17,13)):
        for r in range(p):
            if r*r % p != p-1:
                continue
            i = P.Mod(r,p)
            f = (d**6+(-11-10*i)*d**4+(7+4*i)*d*d+3-2*i if q == 13 else
                 d**8+(12-20*i)*d**6+(-10+28*i)*d**4+(-20-12*i)*d*d+1+4*i)
            assert int(P.gcd(f,d**p-d).poldegree()) == 0
            print("norm",q,"factor after T=d^2 has no residue root at",p,"i->",r)


if __name__ == "__main__":
    for q in (13,17):
        chart(q)
        exact_series(q)
    extra_prime_check()
