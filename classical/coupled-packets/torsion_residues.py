"""Replay a torsion survivor over extra inert or split primes."""
from ast import literal_eval
from functools import lru_cache
from itertools import product
import sys


PACKETS = ((0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8))


def field_models(p,m):
    sixths = {pow(a,6,p) for a in range(1,p)}
    representatives = set(range(1,p))
    while representatives:
        b = min(representatives)
        representatives.difference_update(b*c%p for c in sixths)
        two = [(x,0) for x in range(p) if (x**3+b)%p==0]
        flex = [(0,y) for y in range(1,p) if (y*y-b)%p==0]
        torsion = two if m==2 else flex[:1]
        if torsion:
            yield b, two, flex, torsion


@lru_cache(maxsize=None)
def group(p,b):
    points = [None]+[(x,y) for x,y in product(range(p),repeat=2) if (y*y-x**3-b)%p==0]

    @lru_cache(maxsize=None)
    def add(A,B):
        if A is None:
            return B
        if B is None:
            return A
        x,y = A
        u,v = B
        if x==u and (y+v)%p==0:
            return None
        a,d = (3*x*x,2*y) if x==u else (v-y,u-x)
        s = a*pow(d%p,-1,p)%p
        r = (s*s-x-u)%p
        return r,(s*(x-r)-y)%p

    @lru_cache(maxsize=None)
    def multiple(n,P):
        if n<0:
            Q = None if P is None else (P[0],-P[1]%p)
            return multiple(-n,Q)
        Q = None
        for _ in range(n):
            Q = add(Q,P)
        return Q
    return points,add,multiple


def residue_trace(pts,b,p):
    (y,a),(z,c),(w,d) = [(1,0) if x is None else (x[1],1) for x in pts]
    return (y*z*d+y*w*c+z*w*a+b*a*c*d)%p==0


def small_jet(mark,lead,p,m,packets=PACKETS):
    for line in packets:
        nonzero = [i for i in line if mark[i] is not None]
        if not nonzero:
            if sum(lead[i]**3 for i in line)%p:
                return False
        elif len(nonzero)==2:
            i,j = nonzero
            if m==2:
                if (mark[i][0]**2*lead[i]+mark[j][0]**2*lead[j])%p:
                    return False
            else:
                if mark[i][1]==mark[j][1] or (lead[i]**3+lead[j]**3)%p:
                    return False
        elif len(nonzero)==3 and m==3:
            values = [mark[i][1] for i in nonzero]
            singleton = [i for i in nonzero if values.count(mark[i][1])==1]
            if len(singleton)!=1 or lead[singleton[0]]:
                return False
        else:
            return False
    return True


def feasible(board,m,p):
    leads = [[(a*s+b*t)%p for a,b,_ in board]
             for s,t in [(j,1) for j in range(p)]+[(1,0)]]
    for b,two,flex,generators in field_models(p,m):
        pts,add,mul = group(p,b)
        small = {None, *(two if m==2 else flex)}
        for T,U,V in product(generators,pts,pts):
            mark = [add(add(mul(a,U),mul(b,V)),mul(c,T)) for a,b,c in board]
            if U in small and V in small:
                # This test covers both good and bad models with small image.
                if any(small_jet(mark,lead,p,m) for lead in leads):
                    return True
            elif all(residue_trace([mark[j] for j in l],b,p) for l in PACKETS):
                return True
    return False


E1_TORSION = (None,(2,3),(0,1),(-1,0),(0,-1),(2,-3))


def packet_derivative(board,marks,line):
    a=b=0
    for i in line:
        if marks[i] is None:
            continue
        (yj,Zj),(yk,Zk) = [(1,0) if marks[j] is None else (marks[j][1],1)
                          for j in line if j!=i]
        c = 3*marks[i][0]**2*(yj*Zk+yk*Zj)
        a += c*board[i][0]
        b += c*board[i][1]
    return a,b


def hensel_five(board,m):
    """Return determinants of invertible minors at every admissible lift."""
    p=5
    leads = [[(a*s+b*t)%p for a,b,_ in board]
             for s,t in [(j,1) for j in range(p)]+[(1,0)]]
    reduced = {None:None}
    reduced.update({(x%p,y%p):(x,y) for x,y in E1_TORSION[1:]})
    determinants = []
    for b,two,flex,generators in field_models(p,m):
        pts,add,mul = group(p,b)
        small = {None, *(two if m==2 else flex)}
        for T,U,V in product(generators,pts,pts):
            marks = [add(add(mul(a,U),mul(b,V)),mul(c,T)) for a,b,c in board]
            if U in small and V in small:
                if any(small_jet(marks,lead,p,m) for lead in leads):
                    return None
                continue
            if not all(residue_trace([marks[j] for j in l],b,p) for l in PACKETS):
                continue
            if b!=1:
                return None
            # The six displayed points are the successive multiples of
            # (2,3), and their reductions exhaust E_1(F_5).
            indices = [E1_TORSION.index(reduced[q]) for q in (U,V,T)]
            lift = [E1_TORSION[(a*indices[0]+b*indices[1]+c*indices[2])%6]
                    for a,b,c in board]
            assert [None if q is None else (q[0]%5,q[1]%5) for q in lift]==marks
            rows = []
            for l in PACKETS:
                (y,a),(z,c),(w,d) = [(1,0) if lift[j] is None else (lift[j][1],1) for j in l]
                if y*z*d+y*w*c+z*w*a+a*c*d:
                    return None
                rows.append(packet_derivative(board,lift,l))
            minors = [a*d-b*c for a,b in rows for c,d in rows]
            unit = next((q for q in minors if q%p),None)
            if unit is None:
                return None
            determinants.append((tuple(indices),unit))
    return determinants


if __name__=="__main__":
    hensel = sys.argv[-1]=="--hensel"
    m,*primes = map(int,sys.argv[1:-1] if hensel else sys.argv[1:])
    for i,line in enumerate(l for l in sys.stdin if l.startswith("(")):
        board = literal_eval(line)
        if hensel:
            certificate=hensel_five(board,m)
            if certificate is None:
                print(board,flush=True)
            print(i,certificate,flush=True,file=sys.stderr)
            continue
        rejection = next((p for p in primes if not feasible(board,m,p)),None)
        if rejection is None:
            print(board,flush=True)
        print(i,rejection,flush=True,file=sys.stderr)
