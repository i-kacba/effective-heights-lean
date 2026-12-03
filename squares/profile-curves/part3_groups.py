"""Enumerate every subgroup and compute its quotient genus in two ways."""
from collections import Counter

def rot(v):
    return ((v&5)<<1)|((v&10)>>1)

def mul(x,y):
    return (x^y) if x<16 else (x^(y&16)^rot(y&15))

G=frozenset(range(32))
one=frozenset([0])

def cyclic(x):
    h={0}
    g=x
    while g not in h:
        h.add(g)
        g=mul(g,x)
    return frozenset(h)

def cosets(h):
    return {frozenset(mul(g,t) for t in h) for g in G}

def groups():
    # Build all subgroups by adjoining a generator; enumerate its closure by BFS.
    done={one}
    todo=[one]
    while todo:
        h=todo.pop()
        for x in G-h:
            s=set(h)
            new=list(h)
            gens=h|{x}
            while new:
                k=new.pop()
                for j in gens:
                    q=mul(k,j)
                    if q not in s:
                        s.add(q)
                        new.append(q)
            k=frozenset(s)
            if k not in done:
                done.add(k)
                todo.append(k)
    return done

def independent_groups():
    subs={one}
    for v in range(1,16):
        for h in subs.copy():
            subs.add(h|{x^v for x in h})
    allsubs=subs.copy()
    for h in subs:
        if h!={rot(x) for x in h}: continue
        for g in range(16,32):
            if mul(g,g) in h:
                allsubs.add(h|{mul(x,g) for x in h})
    return allsubs

def move(g,c):
    return frozenset(mul(g,k) for k in c)

def main():
    subs=groups()
    assert subs==independent_groups()
    inertia=[1,4,4,16,16,16,17,20,20]
    fixed=Counter()
    for g in inertia:
        for c in cosets(cyclic(g)):
            for v in G-{0}:
                fixed[v]+=move(v,c)==c
    table={}
    for h in subs:
        fibre=cosets(h)
        m=len(fibre)
        twice=48*m
        for g in inertia:
            remaining=fibre.copy()
            while remaining:
                c=remaining.pop()
                d=move(g,c)
                while d!=c:
                    remaining.remove(d)
                    twice+=1
                    d=move(g,d)
        assert 1704-sum(fixed[v] for v in h-{0})==len(h)*twice
        assert twice%2==0
        table.setdefault(m,Counter())[1+twice//2]+=1
    for m in sorted(table):
        print(m,sorted(table[m].items()))
    assert min(min(row) for row in table.values())==25
    print(len(subs),"subgroups")

if __name__=="__main__":
    main()

