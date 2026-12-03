#!/usr/bin/env python3
"""Direct replay of the residue partition and every exclusion witness."""

from ast import literal_eval
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import gcd
from pathlib import Path

PRIMES = [p for p in range(5,50) if all(p%d for d in range(2,p))]
LINES = [tuple(range(3*r,3*r+3)) for r in range(3)]
LINES += list(zip(*LINES))
CENTRES = (None,(2,3),(0,1),(-1,0),(0,-1),(2,-3))


@lru_cache(maxsize=None)
def add(p,a,b):
    if a is None or b is None:
        return a if b is None else b
    x,y = a
    u,v = b
    if x!=u:
        m = (v-y)*pow(u-x,-1,p)%p
    elif y==v and y:
        m = 3*x*x*pow(2*y,-1,p)%p
    else:
        return None
    z = (m*m-x-u)%p
    return z,(m*(u-z)-v)%p


@lru_cache(maxsize=None)
def nsum(p,n,q):
    if n==0:
        return None
    r = nsum(p,n//2,q)
    r = add(p,r,r)
    return add(p,r,q) if n%2 else r


@lru_cache(maxsize=None)
def cases(p):
    units = set(range(1,p))
    out = [('origin',1,(None,),1)]
    roots = {a**6%p for a in range(1,p)}
    while units:
        B = min(units)
        units -= {B*r%p for r in roots}
        ys = {}
        for y in range(p):
            ys.setdefault(y*y%p,[]).append(y)
        pts = (None,*((x,y) for x in range(p) for y in ys.get((x**3+B)%p,())))
        out.append(('good',B,pts,len(pts)))
        for mode,coord in (('two',1),('flex',0)):
            small = tuple(q for q in pts if q is None or q[coord]==0)
            if len(small)>1:
                out.append((mode,B,small,len(pts)))
    return out


def coordinates(q):
    return (1,0) if q is None else (q[1],1)


def evaltrace(v,B):
    (y,a),(z,b),(w,c) = v
    return (y*z+B*a*b)*c+(y*b+z*a)*w


def value(v,s):
    return v[0]*s[0]+v[1]*s[1]


def addpoly(a,b):
    out = a.copy()
    for k,v in b.items():
        out[k] = out.get(k,0)+v
    return out


def mult(a,b):
    out = {}
    for i,x in a.items():
        for j,y in b.items():
            if i+j<=5:
                out[i+j] = out.get(i+j,0)+x*y
    return out


def at(q,u):
    cubed = mult(mult(u,u),u)
    if q is None:
        return {0:1},{n:-a for n,a in cubed.items()}
    x,y = q
    t = {0:y}
    for poly,k in ((u,3*x*x),(mult(u,u),6*x*y),(cubed,4*y*y+6*x**3),
                   (mult(cubed,u),15*x*x*y),(mult(mult(cubed,u),u),12*x*y*y+9*x**4)):
        t = addpoly(t,{n:a*k for n,a in poly.items()})
    return t,{0:1}


def expansion(board,marks,line,B,path):
    y = []
    z = []
    for i in line:
        u = {k:value(board[i],s) for k,s in path.items()}
        f,g = at(marks[i],u)
        y.append(f)
        z.append(g)
    out = {k:c*B for k,c in mult(mult(z[0],z[1]),z[2]).items()}
    for i in range(3):
        out = addpoly(out,mult(mult(y[i-1],y[i-2]),z[i]))
    return out


def minor(v,w):
    return value(w,(-v[1],v[0]))


def determinant_exact(mark,board,p,i,j):
    xs = sorted(q[0] for q in mark if q is not None)
    z = next((w for w in range(2,p) if pow(w,3,p)==1),1)
    lookup = {1:0} if z==1 else {pow(z,k,p):k for k in range(3)}
    rows = [[[0]*3 for axis in (0,1)] for k in (i,j)]
    for line,row in zip((LINES[i],LINES[j]),rows):
        for q in line:
            if mark[q] is not None:
                power = lookup[pow(mark[q][0],2,p)*pow(xs[0]**2,-1,p)%p]
                for axis in (0,1):
                    row[axis][power] += board[q][axis]
    (a,b),(c,d) = rows
    result = [0]*3
    for h,k in product(range(3),repeat=2):
        result[(h+k)%3] += a[h]*d[k]-b[h]*c[k]
    return len(set(result))==1


def verify_graph(board,mark,B,p,data):
    i,k,j,degree,n,d = data
    lifted = {None:None,**{(x%p,y%p):(x,y) for x,y in CENTRES[1:]}}
    centres = [lifted[q] for q in mark]
    assert B==1 and all(evaltrace(list(map(coordinates,(centres[t] for t in line))),1)==0 for line in LINES)
    gradients = [tuple(expansion(board,centres,line,1,{1:s}).get(1,0) for s in ((1,0),(0,1)))
                 for line in LINES]
    row = gradients[i]
    assert row[k]%p and all(minor(row,v)==0 for v in gradients)
    g = gcd(*row)
    branch = {1:(-row[1]//g,row[0]//g)}
    for h in range(2,6):
        c = expansion(board,centres,LINES[i],1,branch).get(h,0)
        branch[h] = tuple(-Fraction(c,row[k]) if t==k else 0 for t in (0,1))
    f = expansion(board,centres,LINES[j],1,branch)
    assert 2<=degree<=5 and not any(f.get(h,0) for h in range(degree))
    assert f[degree]==Fraction(n,d) and n%p and d%p


def verify(board,mark,p,B,mode,u,v,order,test):
    name,*args = test
    def lin(i,s):
        return expansion(board,mark,LINES[i],B,{1:s}).get(1,0)

    if name.startswith('slope-'):
        indices, = args
        assert len(indices)==p+1
        for i,s in zip(indices,[(1,0)]+[(r,1) for r in range(p)]):
            assert 0<=i<6
            pts = [mark[j] for j in LINES[i] if mark[j] is not None]
            coeff = expansion(board,mark,LINES[i],B,{1:s})
            if name=='slope-two' and pts:
                assert len(pts)==2 and not any(q[1] for q in pts) and coeff[1]%p
            else:
                assert not any(q[0] for q in pts) and coeff[3]%p
    elif name=='two-cubic':
        i,j,k,s = args
        assert all(q is None or q[1]==0 for q in mark)
        assert determinant_exact(mark,board,p,i,j)
        e = (1,0) if k==0 else (0,1)
        a,c = lin(i,e),lin(j,e)
        f,g = [expansion(board,mark,LINES[h],B,{1:s}).get(3,0) for h in (i,j)]
        assert a%p and (a*g-c*f)%p
    elif name in ('diagonal','torsion-centre'):
        i,j = args
        if name=='diagonal':
            assert u==v and sorted(sum(board[k]) for k in LINES[i])==sorted(sum(board[k]) for k in LINES[j])
            assert (lin(i,(0,1))-lin(j,(0,1)))%p
        else:
            assert mode!='good' or order%p
            for line in LINES:
                seen = [mark[k] for k in line if mark[k] is not None]
                assert not seen or (len(seen)==2 and add(p,*seen) is None)
            a,c = [(lin(h,(1,0)),lin(h,(0,1))) for h in (i,j)]
            assert minor(a,c)%p
    elif name in ('translated','zero-sum','nonunit-cycle'):
        i = args[0]
        pair = [k for k in LINES[i] if mark[k] is not None]
        assert len(pair)==2 and mark[pair[0]][0] and add(p,*(mark[k] for k in pair)) is None
        w = tuple(sum(board[k][a] for k in pair) for a in (0,1))
        pole, = set(LINES[i])-set(pair)
        if name=='zero-sum':
            assert w==(0,0)
        elif name=='translated':
            _,q = args
            z = next(k for k in (0,1) if board[pole][k])
            ratio = Fraction(w[z],board[pole][z])
            assert tuple(ratio*a for a in board[pole])==w and ratio
            n,d = abs(ratio.numerator),ratio.denominator
            if q>=0:
                assert n%p**(q+1) and n%p**q==0 and d%p
            else:
                assert d%p**(1-q) and d%p**(-q)==0 and n%p
            assert q < (2 if mode=='good' else 1)
        else:
            _,j,D,H = args
            assert mode=='good' and minor(D,H)==1 and minor(D,w)==0 and gcd(*w)%p==0 and gcd(*w)%p**2
            assert minor(D,board[pole])%p and all(mark[k] is None for k in LINES[j])
            b = [minor(D,board[k]) for k in LINES[j]]
            assert sum(x**3 for x in b)==0
            assert sum(minor(board[k],H)*x*x for k,x in zip(LINES[j],b))%p
    elif name=='fractional-flex':
        j, = args
        assert mode=='flex' and all(mark[k] is not None and mark[k][0]==0 for k in LINES[j])
    elif name in ('flex-coefficients','flex-sum'):
        D = args[0] if name=='flex-coefficients' else args[2]
        assert gcd(*D)==1
        tests = args[1] if name=='flex-coefficients' else [(args[0],None,None)]
        for j,n,c in tests:
            line = LINES[j]
            assert all(mark[k] is not None and mark[k][0]==0 for k in line)
            m = next(k for k in line if sum(mark[k]==mark[h] for h in line)==1)
            z = next(k for k in (0,1) if D[k])
            ratio = Fraction(board[m][z],D[z])
            assert ratio.denominator==1 and ratio.numerator%p and tuple(ratio*a for a in D)==board[m]
            a,b = [minor(D,board[k]) for k in line if k!=m]
            assert a*b%p
            if n is not None:
                assert ratio==n and c==2*mark[m][1]*(a*b)**3%p
        if name=='flex-coefficients':
            assert all(any(((n*x)**3-c)%p for _,n,c in tests) for x in range(1,p))
        else:
            k = args[1]
            fin = [i for i in LINES[k] if mark[i] is not None]
            assert len(fin)==2 and not any(mark[i][0] for i in fin) and add(p,*(mark[i] for i in fin)) is None
            if p%3==1:
                assert all(minor(D,board[i])%p for i in fin)
            w = tuple(sum(board[i][j] for i in fin) for j in (0,1))
            assert minor(D,w)==0 and gcd(*w)%p**2
    elif name=='flex-next':
        i,j,D,H,h = args
        assert mode=='good' and minor(D,H)==1
        weights = []
        summaries = []
        for line in (LINES[i],LINES[j]):
            assert all(mark[k] and not mark[k][0] for k in line)
            m = next(k for k in line if sum(mark[k]==mark[t] for t in line)==1)
            slot = next(t for t,x in enumerate(D) if x)
            n = Fraction(board[m][slot],D[slot])
            assert n.denominator==1 and n.numerator%p
            assert tuple(n*x for x in D)==board[m]
            (a,b),(c,d) = [(minor(board[k],H),minor(D,board[k])) for k in line if k!=m]
            assert b*d%p
            weights.append((mark[m][1],Fraction(b*d,n)))
            summaries.append((Fraction(a*d+c*b,b*d),Fraction(a*c,b*d),b**3+d**3))
        assert weights[0]==weights[1]
        assert 1<=h<=3 and summaries[0][:h-1]==summaries[1][:h-1]
        assert Fraction(summaries[0][h-1]-summaries[1][h-1]).numerator%p
    elif name=='graph':
        verify_graph(board,mark,B,p,args)
    else:
        raise ValueError(test)


if __name__=='__main__':
    here = Path(__file__).resolve().parent
    boards = {name:literal_eval(raw) for name,raw in
              (line.split(maxsplit=1) for line in (here/'part7_inputs.txt').read_text().splitlines())}
    expected = {(name,p) for name in boards for p in PRIMES}
    counts = Counter()
    for line in (here/'part7_certificates.txt').read_text().splitlines():
        name,p,raw = line.split(maxsplit=2)
        p = int(p)
        expected.remove((name,p))
        board = boards[name]
        entries = literal_eval(raw)
        cert = {(mode,b,u,v):w for mode,b,u,v,w in entries}
        assert len(cert)==len(entries)
        for mode,b,domain,order in cases(p):
            for u,v in product(domain,repeat=2):
                marked = [add(p,nsum(p,a%order,u),nsum(p,c%order,v)) for a,c in board]
                if any(evaltrace([coordinates(marked[i]) for i in line],b)%p for line in LINES):
                    continue
                witness = cert.pop((mode,b,u,v))
                if witness is not None:
                    verify(board,marked,p,b,mode,u,v,order,witness)
                    counts['eliminated'] += 1
                else:
                    counts['retained'] += 1
        assert not cert
    assert not expected
    print(dict(counts), 'all residue footprints and exclusion witnesses verified')
