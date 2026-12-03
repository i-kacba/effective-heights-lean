#!/usr/bin/env python3
"""Independent centre and witness replay using bivariate Taylor polynomials."""

from ast import literal_eval
from fractions import Fraction as Q
from itertools import product
from math import gcd
from pathlib import Path

P = 295*2**128+1
LINES = [tuple(range(3*r,3*r+3)) for r in range(3)]
LINES += list(zip(*LINES))
CENTRES = (None,(2,3),(0,1),(-1,0),(0,-1),(2,-3))


def plus(A,B):
    if A is None or B is None:
        return A if B is None else B
    x,y = A
    X,Y = B
    if x==X and y+Y==0:
        return None
    m = Q(3*x*x,2*y) if x==X else Q(Y-y,X-x)
    X2 = m*m-x-X
    return X2,m*(x-X2)-y


def times(n,A):
    if n<0:
        A = (A[0],-A[1]) if A is not None else None
    R = None
    for _ in range(abs(n)):
        R = plus(R,A)
    return R


def coord(A):
    return (1,0) if A is None else (A[1],1)


def constant(points):
    (x,a),(y,b),(z,c) = map(coord,points)
    return (x*y+a*b)*c+(x*b+y*a)*z


def mult(f,g):
    out = {}
    for (i,j),a in f.items():
        for (k,l),b in g.items():
            if i+j+k+l<=5:
                h = (i+k,j+l)
                out[h] = out.get(h,0)+a*b
    return out


def add(f,g):
    h = f.copy()
    for k,v in g.items():
        h[k] = h.get(k,0)+v
    return h


def series(A,label):
    t = {(1,0):label[0],(0,1):label[1]}
    if A is None:
        return {(0,0):1},{k:-c for k,c in mult(mult(t,t),t).items()}
    x,y = [A[0]],[A[1]]
    for n in range(5):
        x.append(Q(2*y[n],n+1))
        y.append(Q(3*sum(x[j]*x[n-j] for j in range(n+1)),n+1))
    f,power = {},{(0,0):1}
    for c in y:
        f = add(f,{k:c*v for k,v in power.items()})
        power = mult(power,t)
    return f,{(0,0):1}


def traces(points,board):
    y,z = zip(*(series(A,w) for A,w in zip(points,board)))
    out = []
    for i,j,k in LINES:
        f = mult(mult(z[i],z[j]),z[k])
        for a,b,c in ((i,j,k),(i,k,j),(j,k,i)):
            f = add(f,mult(mult(y[a],y[b]),z[c]))
        out.append(f)
    return out


def m(a):
    q = Q(a)
    return (q.numerator*pow(q.denominator,-1,P))%P


def slope_impossible(fs,geometric=False,allowed=()):
    polys,inf = [],True
    for f in fs:
        d = next((d for d in range(1,6) if any(v for (i,j),v in f.items() if i+j==d)),None)
        if d is None:
            continue
        r = [m(f.get((d-j,j),0)) for j in range(d+1)]
        if not any(r):
            continue
        inf &= not r[-1]
        while r and not r[-1]:
            r.pop()
        polys.append(r)
    if (inf and None not in allowed) or not polys:
        return False
    g = min(polys,key=len)
    d = len(g)-1
    if not d:
        return True

    def shift(a):
        c = a[-1]*pow(g[-1],-1,P)
        return [((0 if j==0 else a[j-1])-c*g[j])%P for j in range(d)]

    def reduce(f):
        a = [0]*d
        for c in reversed(f):
            a = shift(a)
            a[0] = (a[0]+c)%P
        return a

    def matrix(A,B):
        return [[sum(a*b for a,b in zip(row,col))%P for col in zip(*B)] for row in A]

    vectors = [reduce(f) for f in polys]
    if not geometric:
        T = [list(col) for col in zip(*(shift([int(i==j) for i in range(d)]) for j in range(d)))]
        U = [[int(i==j) for j in range(d)] for i in range(d)]
        e = P
        while e:
            if e%2:
                U = matrix(U,T)
            T = matrix(T,T)
            e //= 2
        vectors.append([(row[0]-x)%P for row,x in zip(U,reduce([0,1]))])
    basis = {}
    for a in vectors:
        for _ in range(d):
            row = a[:]
            for j in range(d):
                if not row[j]:
                    continue
                if j not in basis:
                    basis[j] = [x*pow(row[j],-1,P)%P for x in row]
                    break
                row = [(x-row[j]*y)%P for x,y in zip(row,basis[j])]
            a = shift(a)
    witness = reduce([1])
    for r in allowed:
        if r is not None:
            for _ in range(d):
                witness = [(x-r*y)%P for x,y in zip(shift(witness),witness)]
    for j in sorted(basis):
        witness = [(x-witness[j]*y)%P for x,y in zip(witness,basis[j])]
    return not any(witness)


def graph(fs,statement):
    i,k,j,d,n,r = statement
    grad = lambda f: [f.get((1,0),0),f.get((0,1),0)]
    a,b = grad(fs[i])
    assert m((a,b)[k]) and all(a*v==b*u for u,v in map(grad,fs))
    a,b = int(a),int(b)
    g = gcd(a,b)
    x = {(0,1):-b//g}
    y = {(0,1):a//g}

    def subst(f):
        out = {}
        for (i,j),c in f.items():
            poly = {(0,0):c}
            for _ in range(i):
                poly = mult(poly,x)
            for _ in range(j):
                poly = mult(poly,y)
            out = add(out,poly)
        return out

    for h in range(2,d+1):
        (x,y)[k][(0,h)] = -Q(subst(fs[i]).get((0,h),0),(a,b)[k])
    residual = subst(fs[j])
    assert not any(residual.get((0,h),0) for h in range(d))
    assert residual[(0,d)]==Q(n,r) and m(Q(n,r))


def det(v,w):
    return v[0]*w[1]-v[1]*w[0]


def flex_row(board,pts,line,D):
    i = next(i for i in line if sum(pts[i]==pts[k] for k in line)==1)
    assert all(pts[k] is not None and pts[k][0]==0 for k in line)
    v = board[i][:2]
    j = next(j for j in (0,1) if D[j])
    n = Q(v[j],D[j])
    assert tuple(n*x for x in D)==v and m(n)
    a,b = [det(D,board[k]) for k in line if k!=i]
    assert m(a*b)
    return m(2*pts[i][1]*Q(a*b,n)**3)


def validate(board,pts,rule,mode,free):
    label,*args = rule
    if label=='uniform-small':
        vs = {tuple(v[:2]) for v in board}
        assert free and len(vs | {(-a,-b) for a,b in vs})==18
        assert any(det(v,w) for v,w in product(vs,repeat=2))
        assert all(q in (None,(0,1),(0,-1),(-1,0)) for q in pts) and any(pts)
        assert P>50000*max(max(map(abs,v)) for v in vs)**15
    elif label=='translated':
        i, = args
        R, = [j for j in LINES[i] if pts[j] is None]
        a,b = [j for j in LINES[i] if j!=R]
        assert plus(pts[a],pts[b]) is None
        v,w = board[R],tuple(x+y for x,y in zip(board[a][:2],board[b][:2]))
        k = next(k for k in (0,1) if v[k])
        ratio = Q(w[k],v[k])
        assert tuple(ratio*t for t in v[:2])==w and (not ratio or m(ratio))
    elif label=='fractional-flex':
        i, = args
        assert mode=='bad-flex' and all(pts[k] and not pts[k][0] for k in LINES[i])
    elif label=='flex-coefficient':
        i,j,D = args
        assert flex_row(board,pts,LINES[i],D)!=flex_row(board,pts,LINES[j],D)
    elif label=='flex-sum':
        i,j,D = args
        flex_row(board,pts,LINES[i],D)
        pair = [k for k in LINES[j] if pts[k] is not None]
        assert len(pair)==2 and not any(pts[k][0] for k in pair)
        assert plus(*(pts[k] for k in pair)) is None
        w = tuple(sum(board[k][l] for k in pair) for l in (0,1))
        assert det(D,w)==0
    else:
        fs = traces(pts,board)
        if label=='linear':
            i,j = args
            assert m(det([fs[i].get((1,0),0),fs[i].get((0,1),0)],
                         [fs[j].get((1,0),0),fs[j].get((0,1),0)]))
        elif label=='first-slopes':
            assert slope_impossible(fs)
        elif label=='origin-gcd':
            assert all(q is None for q in pts) and slope_impossible(fs,geometric=True)
        elif label=='origin-rational':
            vs = set(board)
            assert free and all(q is None for q in pts)
            assert len(vs | {(-a,-b) for a,b in vs})==18
            assert any(det(v,w) for v,w in product(vs,repeat=2))
            tangents = set()
            for a,b in vs:
                if all(sum(c*b**i*(-a)**j for (i,j),c in f.items() if i+j==3)==0
                       for f in fs):
                    tangents.add(None if not b else m(Q(-a,b)))
            assert tangents and slope_impossible(fs,allowed=tangents)
        elif label=='graph':
            graph(fs,args)
        else:
            raise ValueError(rule)


if __name__=='__main__':
    directory = Path(__file__).resolve().parent
    rows = (directory/'part8_inputs.txt').read_text().splitlines()
    output = (directory/'part8_certificates.txt').read_text().splitlines()
    assert len(rows)==len(output)
    assert P%3==2 and P-1==295*2**128 and pow(3,(P-1)//2,P)==P-1
    assert P>216*(9*51**3)**6
    assert P>50000*51**15 and P>64*51**8
    assert tuple(times(i,(2,3)) for i in range(6))==CENTRES
    found = excluded = cubic_checks = 0
    for row,line in zip(rows,output):
        kind,i,val = row.split(maxsplit=2)
        kind2,j,out = line.split(maxsplit=2)
        assert (kind,i)==(kind2,j)
        board = literal_eval(val)
        entries = literal_eval(out)
        cert = {(mode,a,b):w for mode,a,b,w in entries}
        assert len(cert)==len(entries)
        free = not kind.startswith('C2')
        if kind!='free9':
            assert slope_impossible(traces([None]*9,board),geometric=True)
            cubic_checks += 1
        small = [('good-square',range(6)),('good-nonsquare-two',(0,3)),('bad-two',(0,3))]
        if free:
            small += [('bad-origin',(0,)),('bad-flex',(0,2,4))]
        for mode,domain in small:
            for a,b in product(domain,repeat=2):
                mark = [plus(plus(times(v[0],CENTRES[a]),times(v[1],CENTRES[b])),
                             None if free or not v[2] else (-1,0)) for v in board]
                if any(constant([mark[j] for j in line]) for line in LINES):
                    continue
                rule = cert.pop((mode,a,b))
                found += 1
                if rule is not None:
                    validate(board,mark,rule,mode,free)
                    excluded += 1
        assert not cert
    print(len(rows),'labels;',found,'selected footprints;',excluded,'verified exclusions')
    print(cubic_checks,'projective cubic gcd checks on the original free-coordinate arrays')
