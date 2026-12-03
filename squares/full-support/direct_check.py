"""Literal small-field reconstruction independent of the screened join."""
from functools import lru_cache
from itertools import product
from math import isqrt
import csv
import gzip

import descent as fast


def literal_column(word,p):
    a,b,c = map(abs,word)
    z = 2*(a*a+c*c)-b*b
    if not z or abs(z)%p:
        return ()
    k = isqrt(abs(z)//p)
    if k*k*p != abs(z):
        return ()
    red = p if z>0 else -p
    if (z>0 and p%8 not in (1,5)) or (z<0 and p%8 != 7):
        return ()
    for q in range(5,2*(a+b+c)+k+1):
        if q == p or q%8==3 or any(q%i==0 for i in range(2,isqrt(q)+1)):
            continue
        if red%q in {x*x%q for x in range(1,q)}:
            continue
        if k%q==0:
            return ()
        for x,y,w in product((1,-1),repeat=3):
            C=x*a+y*b+w*c
            if (C if C else w*c-x*a)%q==0:
                return ()
    return (0,1,2) if z>0 else (1,)


@lru_cache(maxsize=None)
def ring_squares(p,k):
    return {((a*a+k*b*b)%p,2*a*b%p) for a,b in product(range(p),repeat=2)}


def norm_square(row,p):
    l,b,r = row
    if any((w*w-2)%p==0 for w in range(p)):
        for end in (l,r):
            if ((2*b-end)%p,(end-b)%p) not in ring_squares(p,2):
                return False
    if p%4 == 1:
        half = (p+1)//2
        if ((l+r)*half%p,(r-l)*half%p) not in ring_squares(p,-1):
            return False
    return True


def addition(A,B,D,p):
    if not A or not B:
        return A or B
    x,y = A
    z,w = B
    if x==z and (y+w)%p==0:
        return ()
    num,den = (3*x*x-D*D,2*y) if A==B else (w-y,z-x)
    slope = (num*pow(den,p-2,p))%p
    X = (slope*slope-x-z)%p
    return X,(slope*(x-X)-y)%p


@lru_cache(maxsize=None)
def multiple(a,P,D,p):
    if a<0:
        P = P[0],-P[1]%p
    result = ()
    for _ in range(abs(a)):
        result = addition(result,P,D,p)
    return result


@lru_cache(maxsize=None)
def boards(p):
    recover = [[x for x in range(p) if x*x%p==e] for e in range(p)]
    all_values = []
    for m,D,S in product(range(p),repeat=3):
        if m==D==S==0:
            continue
        grid = [[(m+i*S+j*D)%p for j in (-1,0,1)] for i in (-1,0,1)]
        if all(recover[v] for row in grid for v in row):
            all_values.append((m,D,S,grid))
    return recover,all_values


def literal(word,p,cols):
    recover, all_values = boards(p)
    for m,D,S,grid in all_values:
        roots = []
        for a,row in zip(word,grid):
            a = abs(a)
            if a==1 and not any(row):
                break
            power = a
            while power%p==0:
                power //= p
            fixed = a==1 or (p%8==7 and a!=power and power==1 and any(row))
            roots.append([r for r in product(*(recover[v] for v in row))
                          if not fixed or norm_square(r,p)])
        if len(roots)!=3:
            continue
        for signed in product(*roots):
            if any(any(grid[i][j] for i in range(3)) and
                   not norm_square(tuple(signed[i][j] for i in range(3)),p) for j in cols):
                continue
            y = tuple(l*b*r%p for l,b,r in signed)
            if not D and not all((m+s*S)%p for s in (-1,0,1)):
                return True
            if not S and y[1]:
                a,b,c = (a if v==y[1] else -a for a,v in zip(word,y))
                if a+b+c==0 and (a-c)%p:
                    continue
            if D:
                pieces=[]
                for a,(l,b,r) in zip(word,signed):
                    u = (l+b)*(b+r)%p
                    pieces.append(multiple(a,(u,u*(l+r)%p),D,p))
                if not addition(addition(*pieces[:2],D,p),pieces[2],D,p):
                    return True
            else:
                if sum(a*(m+i*S)*pow(v,p-2,p) for a,i,v in zip(word,(-1,0,1),y))%p==0:
                    return True
    return False


def main():
    with gzip.open(fast.MENU,"rt") as source:
        values = [(int(r[0]),int(r[1]),int(r[2])) for r in list(csv.reader(source))[1:]
                  if all(int(v) for v in r[:3])]
    assert len(set(values))==len(values)==14560
    total=0
    special=0
    for p in (5,7,17,23,31,41):
        sample = {w for w in values if max(w)<=10}
        special_words = [w for w in values if literal_column(w,p)]
        assert set(special_words) == {w for w in values if fast.discriminant_columns(w)[0]==p}
        sample.update(special_words[:4])
        for a,b,c in sorted(sample):
            cols=literal_column((a,b,c),p)
            for u,v in product((1,-1),repeat=2):
                word=u*a,b,v*c
                expected=literal(word,p,cols)
                got=(any(fast.column_chart_passes(word,t,p,cols) for t in fast.charts(p)) if cols
                     else any(fast.chart_passes(word,t,p) for t in fast.charts(p)))
                assert got==expected,(p,word,cols,got)
                total+=1
                special+=bool(cols)
    print("full-support profiles",len(values),"independent phase comparisons", total,
          "column-restricted comparisons",special)
    # Hand residue from the coefficient-one row, checked independently.
    p,D,S,m=73,15,6,3
    P=[(70,8),(3,3),(9,50)]
    assert [v[0] for v in P] == [(m+i*S)%p for i in (-1,0,1)]
    assert all((y*y-x*(x*x-D*D))%p==0 for x,y in P)
    assert all((m+i*S+j*D)%p in {x*x%p for x in range(1,p)}
               for i,j in product((-1,0,1),repeat=2))
    W=[multiple(a,M,D,p) for a,M in zip((6,1,7),P)]
    assert not addition(addition(W[0],W[1],D,p),W[2],D,p)
    assert (6*(-2*P[1][1])-P[0][1])%p
    assert pow(59,(p-1)//2,p)==p-1
    assert all(not norm_square(r,p) for r in product((34,39),(21,52),(23,50)))
    assert not any(fast.chart_passes((6*u,1,7*v),(m,D,S),p) for u,v in product((1,-1),repeat=2))
    print("smooth local residue excluded by fixed row content: (6,1,7) at 73, (m,D,S)=(3,15,6)")


if __name__=="__main__":
    main()
