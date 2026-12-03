#!/usr/bin/env python3
"""Finite footprints for the local theorems in Rank-two Model VII."""

from ast import literal_eval
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import gcd
from pathlib import Path

PSET = (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
PACKETS = ((0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8))
SIX = (None, (2,3), (0,1), (-1,0), (0,-1), (2,-3))


def dot(v,w):
    return v[0]*w[0]+v[1]*w[1]


def det(v,w):
    return v[0]*w[1]-v[1]*w[0]


def valuation(n,p):
    n = abs(n)
    assert n
    r = 0
    while n % p == 0:
        n //= p
        r += 1
    return r


@lru_cache(maxsize=None)
def field(p,b):
    pts = (None, *((x,y) for x,y in product(range(p),repeat=2) if (x**3+b-y*y)%p==0))

    @lru_cache(maxsize=None)
    def add(a,c):
        if a is None or c is None:
            return c if a is None else a
        x,y = a
        z,w = c
        if x == z and (y+w)%p == 0:
            return None
        n,d = (3*x*x,2*y) if x == z else (w-y,z-x)
        s = n*pow(d,-1,p)%p
        u = (s*s-x-z)%p
        return u,(s*(x-u)-y)%p

    cycles = {}
    for q in pts:
        cycle = [None]
        r = add(None,q)
        while r is not None:
            cycle.append(r)
            r = add(r,q)
        cycles[q] = cycle
    return pts,add,cycles


def modes(p):
    units = sorted({min(x*a**6%p for a in range(1,p)) for x in range(1,p)})
    yield 'origin', 1, (None,)
    for b in units:
        pts,_,_ = field(p,b)
        yield 'good', b, pts
        two = (None, *(q for q in pts[1:] if q[1]==0))
        flex = (None, *(q for q in pts[1:] if q[0]==0))
        if len(two)>1:
            yield 'two', b, two
        if len(flex)>1:
            yield 'flex', b, flex


def trace(mark,line,b):
    ys = [mark[i][1] for i in line if mark[i] is not None]
    if len(ys)==3:
        return ys[0]*(ys[1]+ys[2])+ys[1]*ys[2]+b
    if len(ys)==2:
        return sum(ys)
    return len(ys)


def jacobian(board,mark,line):
    out = [0,0]
    for i in line:
        if mark[i] is None:
            continue
        (y,a),(z,b) = [(1,0) if mark[j] is None else (mark[j][1],1) for j in line if j!=i]
        c = 3*mark[i][0]**2*(y*b+z*a)
        for k in range(2):
            out[k] += c*board[i][k]
    return out


def two_cubic(board,mark,slopes,rows,p,b):
    xs = sorted({q[0] for q in mark if q is not None})
    if not xs or len(slopes)!=1:
        return None
    zeta = next((w for w in range(2,p) if (w*w+w+1)%p==0),0)
    weights = {1:(1,0)} if not zeta else {1:(1,0),zeta:(0,1),zeta*zeta%p:(-1,-1)}
    N = pow(xs[0]**2,-1,p)
    exact = []
    for line in PACKETS:
        terms = [(weights[mark[i][0]**2*N%p],board[i]) for i in line if mark[i] is not None]
        exact.append([tuple(sum(w[k]*v[j] for w,v in terms) for k in range(2)) for j in range(2)])

    def mul(a,c):
        return a[0]*c[0]-a[1]*c[1],a[0]*c[1]+a[1]*c[0]-a[1]*c[1]

    s, = slopes
    cubics = [sum((1 if mark[i] is None else 6)*dot(board[i],s)**3 for i in line) for line in PACKETS]
    for i,j in product(range(6),repeat=2):
        if mul(exact[i][0],exact[j][1])!=mul(exact[i][1],exact[j][0]):
            continue
        for k,a in enumerate(rows[i]):
            if a%p and (a*cubics[j]-rows[j][k]*cubics[i])%p:
                return 'two-cubic',i,j,k,s
    return None


def flex_cut(board,mark,p,mode):
    groups = {}
    for j,line in enumerate(PACKETS):
        if not all(mark[i] is not None and mark[i][0]==0 for i in line):
            continue
        m = next(i for i in line if sum(mark[i]==mark[k] for k in line)==1)
        if mode=='flex':
            return 'fractional-flex',j
        v = board[m]
        n = gcd(*v)
        if not n%p:
            continue
        if v[0]<0 or (v[0]==0 and v[1]<0):
            n = -n
        D = tuple(x//n for x in v)
        a,c = [det(D,board[i]) for i in line if i!=m]
        if a*c%p:
            groups.setdefault(D,[]).append((j,n,2*mark[m][1]*(a*c)**3%p))
    for D,eq in groups.items():
        for k,line in enumerate(PACKETS):
            pair = [i for i in line if mark[i] is not None]
            if len(pair)!=2 or any(mark[i][0] for i in pair):
                continue
            if p%3==1 and any(det(D,board[i])%p==0 for i in pair):
                continue
            w = tuple(sum(board[i][j] for i in pair) for j in range(2))
            if not det(D,w) and gcd(*w)%(p*p):
                return 'flex-sum',eq[0][0],k,D
        if not any(all(((n*x)**3-c)%p==0 for _,n,c in eq) for x in range(1,p)):
            return 'flex-coefficients',D,eq
    return None


def flex_next(board,mark,p):
    """Compare the weighted terms after the first balance on a flex direction."""
    groups = {}
    for j,line in enumerate(PACKETS):
        if not all(mark[i] is not None and mark[i][0]==0 for i in line):
            continue
        m = next(i for i in line if sum(mark[i]==mark[k] for k in line)==1)
        x,y = board[m]
        n = gcd(x,y)
        if not n%p:
            continue
        D = x//n,y//n
        if D[0]<0 or (D[0]==0 and D[1]<0):
            D,n = (-D[0],-D[1]),-n
        if D[0]:
            h = -pow(D[1],-1,abs(D[0]))%abs(D[0])
            H = h,(1+h*D[1])//D[0]
        else:
            H = -D[1],0
        (a,b),(c,d) = [(det(board[i],H),det(D,board[i])) for i in line if i!=m]
        if b*d%p:
            A = Fraction(a,b)+Fraction(c,d)
            B = Fraction(a*c,b*d)
            key = D,mark[m][1],Fraction(b*d,n)
            groups.setdefault(key,[]).append((j,A,B,b**3+d**3,H))
    for (D,_,_),rows in groups.items():
        for (i,A,B,C,H),(j,a,b,c,_) in combinations(rows,2):
            for h,f in enumerate((A-a,B-b,C-c),1):
                if f:
                    if Fraction(f).numerator%p:
                        return 'flex-next',i,j,D,H,h
                    break
    return None


def convolve(a,b):
    return [sum(a[i]*b[j-i] for i in range(j+1)) for j in range(6)]


def jet(board,centres,line,S,T):
    ys = []
    zs = []
    for i in line:
        u = [board[i][0]*x+board[i][1]*y for x,y in zip(S,T)]
        if centres[i] is None:
            ys.append([1]+[0]*5)
            zs.append([-v for v in convolve(convolve(u,u),u)])
        else:
            x,y = centres[i]
            constants = (y,3*x*x,6*x*y,4*y*y+6*x**3,15*x*x*y,12*x*y*y+9*x**4)
            polynomial = [0]*6
            power = [1]+[0]*5
            for c in constants:
                polynomial = [a+c*b for a,b in zip(polynomial,power)]
                power = convolve(power,u)
            ys.append(polynomial)
            zs.append([1]+[0]*5)
    terms = [convolve(convolve(ys[i-1],ys[i-2]),zs[i]) for i in range(3)]
    terms.append(convolve(convolve(zs[0],zs[1]),zs[2]))
    return list(map(sum,zip(*terms)))


def graph_cut(board,mark,p):
    known = {None:None, **{(x%p,y%p):(x,y) for x,y in SIX[1:]}}
    if not all(q in known for q in mark):
        return None
    centres = [known[q] for q in mark]
    if any(trace(centres,line,1) for line in PACKETS):
        return None
    rows = [jacobian(board,centres,line) for line in PACKETS]
    pivot = next(((i,k) for i,a in enumerate(rows) for k,c in enumerate(a) if c%p),None)
    if pivot is None:
        return None
    i,k = pivot
    a = rows[i]
    if any(det(a,w) for w in rows):
        return None
    direction = (-a[1],a[0])
    g = gcd(*direction)
    direction = tuple(v//g for v in direction)
    f = [0]*6

    def pack(line):
        X = [0,direction[0],0,0,0,0]
        Y = [0,direction[1],0,0,0,0]
        path = [X,Y]
        path[k] = [v+w for v,w in zip(path[k],f)]
        return jet(board,centres,line,*path)

    for degree in range(2,6):
        f[degree] = -Fraction(pack(PACKETS[i])[degree],a[k])
    for j,line in enumerate(PACKETS):
        coef = pack(line)
        d = next((d for d in range(2,6) if coef[d]),None)
        if d and coef[d].numerator%p:
            return 'graph',i,k,j,d,int(coef[d].numerator),int(coef[d].denominator)
    return None


def depth_cut(board,mark,p,b,mode):
    _,add,_ = field(p,b)
    for j,line in enumerate(PACKETS):
        poles = [i for i in line if mark[i] is None]
        if len(poles)!=1:
            continue
        i, = poles
        a,c = [u for u in line if u!=i]
        if not mark[a][0] or add(mark[a],mark[c]) is not None:
            continue
        v = board[i]
        w = tuple(x+y for x,y in zip(board[a],board[c]))
        if det(v,w):
            continue
        c,d = gcd(*v),gcd(*w)
        if d==0:
            return 'zero-sum',j
        diff = valuation(d,p)-valuation(c,p)
        if (mode=='good' and diff<2) or (mode!='good' and diff<=0):
            return 'translated',j,diff
    return None


def nonunit_cycle(board,mark,p,b):
    _,add,_ = field(p,b)
    for j,line in enumerate(PACKETS):
        finite = [i for i in line if mark[i] is not None]
        if len(finite)!=2 or not mark[finite[0]][0] or add(*(mark[i] for i in finite)) is not None:
            continue
        x,y = (sum(board[i][k] for i in finite) for k in range(2))
        m = gcd(x,y)
        if not m or valuation(m,p)!=1:
            continue
        D = x//m,y//m
        pole, = set(line)-set(finite)
        if det(D,board[pole])%p==0:
            continue
        if D[0]:
            h = -pow(D[1],-1,abs(D[0]))%abs(D[0])
            H = h,(1+h*D[1])//D[0]
        else:
            H = -D[1],0
        for k,line in enumerate(PACKETS):
            if any(mark[i] is not None for i in line):
                continue
            a,b = zip(*[(det(board[i],H),det(D,board[i])) for i in line])
            if sum(v**3 for v in b)==0 and sum(u*v*v for u,v in zip(a,b))%p:
                return 'nonunit-cycle',j,k,D,H
    return None


def cut(board,mark,p,b,mode,uv):
    slopes = [(1,0), *((a,1) for a in range(p))]
    rows = [jacobian(board,mark,line) for line in PACKETS]
    rational_good_centres = mode=='good' and len(field(p,b)[0])%p!=0
    exact_trace = all(all(mark[i] is None for i in line) or
                      (sum(mark[i] is None for i in line)==1 and
                       field(p,b)[1](*(mark[i] for i in line if mark[i] is not None)) is None)
                      for line in PACKETS)
    if (rational_good_centres or mode!='good') and exact_trace:
        for (i,u),(j,v) in combinations(enumerate(rows),2):
            if det(u,v)%p:
                return 'torsion-centre',i,j
    if uv[0]==uv[1]:
        totals = [sorted(sum(board[i]) for i in line) for line in PACKETS]
        for i,j in combinations(range(6),2):
            if totals[i]==totals[j] and (rows[i][1]-rows[j][1])%p:
                return 'diagonal',i,j
    w = depth_cut(board,mark,p,b,mode)
    if w:
        return w
    is_two = all(q is None or q[1]==0 for q in mark)
    is_flex = all(q is None or q[0]==0 for q in mark)
    if is_two or is_flex:
        forms = []
        for n,line in enumerate(PACKETS):
            fin = [i for i in line if mark[i] is not None]
            if not fin:
                forms.append((n,3,list(line)))
            elif is_two:
                forms.append((n,1,fin))
            elif len(fin)==2:
                forms.append((n,3,fin))
            else:
                forms.append((n,1,[i for i in fin if sum(mark[i]==mark[j] for j in fin)==1]))
        if is_two:
            failures = [next((n for n,d,inds in forms if (dot(rows[n],s) if d==1 else
                        sum(dot(board[i],s)**3 for i in inds))%p),None) for s in slopes]
            live = [s for s,j in zip(slopes,failures) if j is None]
            if not live:
                return 'slope-two',failures
            w = two_cubic(board,mark,live,rows,p,b)
            if w:
                return w
        else:
            failures = [next((n for n,d,inds in forms if sum(dot(board[i],s)**d for i in inds)%p),None)
                        for s in slopes]
            if all(j is not None for j in failures):
                return 'slope-flex',failures
    w = flex_cut(board,mark,p,mode)
    if w:
        return w
    if mode=='good':
        w = flex_next(board,mark,p)
        if w:
            return w
        if b==1:
            return graph_cut(board,mark,p) or nonunit_cycle(board,mark,p,b)
    return None


def check(board,p):
    records = []
    for mode,b,domain in modes(p):
        _,add,cycles = field(p,b)
        for u,v in product(domain,repeat=2):
            a,c = cycles[u],cycles[v]
            mark = [add(a[x%len(a)],c[y%len(c)]) for x,y in board]
            if any(trace(mark,line,b)%p for line in PACKETS):
                continue
            records.append((mode,b,u,v,cut(board,mark,p,b,mode,(u,v))))
    return records


if __name__=='__main__':
    for line in Path(__file__).with_name('part7_inputs.txt').read_text().splitlines():
        name,raw = line.split(maxsplit=1)
        board = literal_eval(raw)
        for p in PSET:
            print(name,p,check(board,p),flush=True)
