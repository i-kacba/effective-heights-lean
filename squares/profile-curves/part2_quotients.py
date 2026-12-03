"""All subgroup quotients of the root signs and the reflection, by coset cycles."""
from collections import Counter

def reflect(v):
    # The two base roots are exchanged, as are the two outside roots.
    return ((v&1)<<1) | ((v&2)>>1) | ((v&4)<<1) | ((v&8)>>1) | (v&16)

def mul(a,b):
    v=b&31
    return (a&31)^(reflect(v) if a&32 else v)^((a^b)&32)

def subgroups():
    # Project to the reflection. The kernel is a subspace of the signs.
    spaces={frozenset([0])}
    last=spaces.copy()
    while last:
        last={s|frozenset(x^v for x in s) for s in last for v in range(1,32) if v not in s}-spaces
        spaces.update(last)
    groups=spaces.copy()
    for s in spaces:
        if s!=frozenset(map(reflect,s)):
            continue
        for g in range(32,64):
            if mul(g,g) in s:
                groups.add(s|frozenset(mul(g,v) for v in s))
    return groups

def ramification(h):
    cosets={frozenset(mul(g,v) for v in h) for g in range(64)}
    def index(g):
        left=cosets.copy()
        ncycles=0
        while left:
            orbit=left.pop()
            ncycles+=1
            c=frozenset(mul(g,v) for v in orbit)
            while c!=orbit:
                left.remove(c)
                c=frozenset(mul(g,v) for v in c)
        return len(cosets)-ncycles
    return len(cosets),[index(g) for g in (32,1,33,16,4)]

def main():
    groups=subgroups()
    minima={q:[] for q in (3,5,7,29)}
    counts=Counter()
    for h in groups:
        assert all(mul(a,b) in h for a in h for b in h)
        m,(zero,one,infty,center,outer)=ramification(h)
        counts[m]+=1
        for q,values in minima.items():
            n=q*q-1
            twice=-2*m+zero+one+infty+(n//2)*center+n*outer
            assert twice%2==0
            genus=1+twice//2
            assert genus>=0
            if center or outer:
                assert genus>=n//4-1
                values.append(genus)
            else:
                assert genus==0
            if len(h)==1:
                assert genus==24*q*q-31
    print("subgroups by index",sorted(counts.items()))
    for q,values in minima.items():
        assert min(values)==(q*q-1)//4-1
        print("q",q,"minimum positive genus",min(values))

if __name__=="__main__":
    main()

