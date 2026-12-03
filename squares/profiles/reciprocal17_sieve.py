#!/usr/bin/env python3
"""A finite 2-primary Mordell--Weil sieve for the norm-17 reciprocal."""

from itertools import product

from elliptic_chabauty_scan import add


def multiply(P,n,c,p):
    Q=None
    for bit in bin(n)[2:]:
        Q=add(Q,Q,c,p)
        if bit=="1":
            Q=add(Q,P,c,p)
    return Q


def setup(p,i):
    a=1+4*i
    b=-20-12*i
    c=-10+28*i
    d=12-20*i
    curve=(i*a,-i*a,0)
    def image(P):
        if P is None:
            return 0
        X,Y=P
        s,q=(-18-4*i+16*X)%p, 64*Y%p
        N,D=(2*q+d*s+2*b)%p,(s*s-4*a)%p
        if D:
            return N*pow(D,-1,p)%p
        if N:
            return "inf"
        N,D=(d*d-4*s-4*c)%p,(d*s+2*b-2*q)%p
        if D:
            return N*pow(D,-1,p)%p
        if N:
            return "inf"
        raise ArithmeticError(("bad parameter model",p,i,P))
    rt={}
    for t in range(p):
        rt.setdefault(t*t%p,[]).append(t)
    pts=[None]+[(x,y) for x in range(p)
                for y in rt.get(x*(x*x+curve[0]*x+curve[1])%p,[])]
    m=len(pts)
    two=m&-m
    odd=m//two
    G=((-i)%p,(-2+i)%p)
    H=(1,1)
    tau=(0,0)
    assert all(P in pts for P in (G,H,tau))
    return curve,image,pts,set(rt),two,odd,(G,H,tau)


def inspect(p):
    r=next(i for i in range(p) if i*i%p==p-1)
    embeddings=[setup(p,i) for i in (r,-r)]
    projections=[]
    maps=[]
    for c,im,pts,squares,two,odd,gens in embeddings:
        m={}
        for P in pts:
            v=im(P)
            m.setdefault(v,set()).add(multiply(P,odd,c,p))
        maps.append(m)
        projections.append([multiply(g,odd,c,p) for g in gens])

    def direct_gate(T):
        if T=="inf":
            return all(pow(pow((1+4*i)%p,-1,p),(p-1)//2,p)==1 for i in (r,-r))
        return all((T**4+(12-20*i)*T**3+(-10+28*i)*T*T+(-20-12*i)*T+1+4*i)
                   *pow((1+4*i)%p,-1,p)%p in embeddings[0][3] for i in (r,-r))

    raw=set(range(p))|{"inf"}
    squares=embeddings[0][3]
    chart={d*d%p for d in range(p) if (1+d)%p in squares and (1-d)%p in squares}
    chart.add("inf")
    offers=[]
    for candidates in (raw,chart,{T for T in chart if direct_gate(T)}):
        allowed=set()
        for v in candidates:
            allowed.update(product(maps[0].get(v,()),maps[1].get(v,())))
        offers.append(allowed)
    return embeddings,projections,offers


def main():
    primes=(5,13,29,37,41,53)
    frames={p:inspect(p) for p in primes}
    mod=max(e[4] for frame in frames.values() for e in frame[0])
    all_words=set(product(range(mod),range(mod),range(2)))
    live=[all_words.copy() for _ in range(3)]
    for p in primes:
        emb,proj,offers=frames[p]
        reductions=[]
        for (c,im,pts,s,two,odd,gens), (G,H,tau) in zip(emb,proj):
            gg=[multiply(G,n,c,p) for n in range(mod)]
            hh=[multiply(H,n,c,p) for n in range(mod)]
            shifts=(None,tau)
            reductions.append({(a,b,t):add(add(gg[a],hh[b],c,p),shifts[t],c,p)
                               for a,b,t in all_words})
        for i in range(3):
            live[i]={word for word in live[i]
                     if (reductions[0][word],reductions[1][word]) in offers[i]}
        print("prime",p,"group orders",[len(e[2]) for e in emb],
              "modulus",mod,"remaining",*[len(l) for l in live])
    assert (0,0,0) in live[-1]
    print("two-place rational image, base chart, base and direct factor:",*[len(l) for l in live])
    print("Boundary class persists in the strongest sieve.")


if __name__=="__main__":
    main()

