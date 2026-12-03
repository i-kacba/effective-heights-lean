"""Refine and report determinant slices; board tuples use actual lattice bases."""
from ast import literal_eval
from collections import Counter
from itertools import permutations, product, combinations
from math import gcd
import sys

from part4_boundary import (
    PACKETS, E1_TORSION, affine_rank, cubic_lift, flex_depth_conflict, good_model, inspect,
    ordinate, slopes, trace, wedge,
)
from real_log_screen import feasible as real, get_basis
from torsion_real import check as real_torsion
from uniform_cayley import certificate as cayley
from multiples_cayley import certificate as multiples
from cayley_order import feasible as order
from part4_multiples10 import identify
from part5_cayley import direction_certificate, pair_conflict
from part5_cross import certificate as cross_certificate
from part5_repeat import certificate as repeat_certificate
from torsion_residues import feasible as torsion_at_split, group, residue_trace, small_jet

SYMMETRIES = tuple(tuple(3*c[j]+r[i] if flip else 3*r[i]+c[j]
                         for i,j in product(range(3),repeat=2))
                   for r,c,flip in product(permutations(range(3)),permutations(range(3)),(0,1)))
PAIRS = tuple(combinations(range(9),2))


def key(board,m):
    D = [[wedge(u,v) for v in board] for u in board]
    best = None
    gauges = ((0,)*9,) if m==1 else tuple(
        tuple((t+a*x+b*y)%m for x,y,t in board)
        for a,b in product(range(m),repeat=2))
    for perm in SYMMETRIES:
        prefix = tuple(D[perm[i]][perm[j]] for i,j in PAIRS)
        prefix = min(prefix,tuple(-v for v in prefix))
        if best is not None and prefix>best[0]:
            continue
        suffix = min(tuple(g[i] for i in perm) for g in gauges)
        candidate = prefix,suffix
        if best is None or candidate<best:
            best=candidate
    return best


def transverse(board,m,p):
    for line in PACKETS:
        for i in line:
            j,k=[h for h in line if h!=i]
            a,b,r=board[i]
            g=gcd(a,b)
            w=(a//g,b//g)
            s=tuple(board[j][h]+board[k][h] for h in range(2))
            c=s[0]//w[0] if w[0] else s[1]//w[1]
            if wedge(w,s) or not c%p or not wedge(w,board[j]):
                continue
            for t in range(m):
                if (g*t-r)%m==0 and (c*t-board[j][2]-board[k][2])%m==0:
                    yield (*w,t),j


def torsion_local(board,m,p):
    n=p+1
    tests=list(transverse(board,m,p))
    leads=[((s,t),[(a*s+b*t)%p for a,b,_ in board]) for s,t in slopes(p)]
    for s,t in product(range(m),repeat=2):
        residue = [(a*s+b*t+c)%m for a,b,c in board]
        footprint = [[i for i in line if residue[i]] for line in PACKETS]
        if any(len(r)==1 or (len(r)==2 and sum(residue[i] for i in r)!=m)
               or (len(r)==3 and (m==2 or len({residue[i] for i in r})!=2))
               for r in footprint):
            continue
        if m==3 and flex_depth_conflict(board,residue,p):
            continue
        centres=[E1_TORSION[i*(6//m)] for i in residue]
        if cubic_lift(board,centres,p):
            continue
        for (u,v),lead in leads:
            if any((a*s+b*t+c)%m==0 and (residue[j] or ((a*u+b*v)%p==0 and lead[j]))
                   for (a,b,c),j in tests):
                continue
            for l,r in zip(PACKETS,footprint):
                if not r:
                    ok=sum(lead[i]**3 for i in l)%p==0
                elif len(r)==2:
                    ok=sum(lead[i] for i in r)%p==0
                else:
                    lone=next(i for i in r if sum(residue[i]==residue[j] for j in r)==1)
                    ok=not lead[lone]
                if not ok:
                    break
            else:
                return "small-flex" if m==3 else "small-two"
    ns=next(b for b in range(2,p) if pow(b,(p-1)//2,p)==p-1)
    for b in ((1,ns) if m==2 else (1,)):
        reduced,tors,packet=good_model(p,b)
        for s,t in product(range(n),repeat=2):
            if n//gcd(n,s,t,n//m)==m:
                continue
            indices=[(a*s+c*t+k*(n//m))%n for a,c,k in board]
            if any((a*s+b*t+c*(n//m))%n==0 and indices[j] for (a,b,c),j in tests):
                continue
            instance=[packet(*(indices[i] for i in l)) for l in PACKETS]
            if any(row is None for row in instance):
                continue
            readings=[0 if reduced[i] is None or reduced[i][0] else
                      1 if reduced[i][1] == next((q[1] for q in reduced if q and not q[0]),-1)
                      else 2 for i in indices]
            if flex_depth_conflict(board,readings,p):
                continue
            jets = [(sum(t*board[i][0] for t,i in zip(J,l)),
                     sum(t*board[i][1] for t,i in zip(J,l)),r)
                    for l,(r,J) in zip(PACKETS,instance)]
            rank=affine_rank(jets,p)
            if rank is None:
                continue
            if b==1 and all(reduced[j] in tors for j in (s,t,n//m)):
                points=[tors[reduced[j]] for j in indices]
                if all(not trace([ordinate(points[i]) for i in l],1) for l in PACKETS):
                    if rank==2 or cubic_lift(board,points,p):
                        continue
            return f"good-{b}"
    return None


def split_local(board,p):
    remaining=set(range(1,p))
    sixths={pow(a,6,p) for a in range(1,p)}
    leads=[[(a*s+b*t)%p for a,b in board] for s,t in slopes(p)]
    while remaining:
        B=min(remaining)
        remaining.difference_update(B*u%p for u in sixths)
        points,add,mul=group(p,B)
        two={None,*(P for P in points if P is not None and P[1]==0)}
        three={None,*(P for P in points if P is not None and P[0]==0)}
        for U,V in product(points,repeat=2):
            marks=[add(mul(a,U),mul(b,V)) for a,b in board]
            if U in two and V in two:
                if any(small_jet(marks,lead,p,2) for lead in leads):
                    return True
            elif U in three and V in three:
                if any(small_jet(marks,lead,p,3) for lead in leads):
                    return True
            elif all(residue_trace([marks[i] for i in l],B,p) for l in PACKETS):
                return True
    return False


def final_algebra(board,m):
    plain=direction_certificate(board,m)
    if plain:
        return "extended-multiple-map",plain
    if m==1:
        repeat=repeat_certificate(board)
        if repeat:
            return "repeated-mark",repeat
    cross=cross_certificate(board,m)
    if cross:
        return "cross-direction",cross
    return "SURVIVOR",None


def screening(board,m,primes,base=False):
    for p in (5,11):
        modes=inspect(board,p,flex=True)[0] if m==1 else torsion_local(board,m,p)
        if not modes:
            return f"lift:{p}"
    if not (real(board) if m==1 else real_torsion(board,m)):
        return "real-log"
    if pair_conflict(board,m):
        return "pair-Cayley"
    if m==1:
        _,kind,_=cayley(board)
        if kind!="undecided":
            return kind
        if multiples(board) is not None or identify(get_basis(board)) is not None:
            return "multiple-map"
        if not order(board):
            return "real-Cayley"
    for p in primes:
        modes=inspect(board,p,flex=True)[0] if m==1 else torsion_local(board,m,p)
        if not modes:
            return f"lift:{p}"
    if base:
        return "SURVIVOR"
    for p in (7,13,19,31,37,43):
        if not (split_local(board,p) if m==1 else torsion_at_split(board,m,p)):
            return f"split:{p}"
    return final_algebra(board,m)[0]


if __name__=="__main__":
    m=int(sys.argv[1])
    canonical="--canonical" in sys.argv
    algebra_only="--algebra-only" in sys.argv
    base="--base-ledger" in sys.argv
    primes=tuple(int(a) for a in sys.argv[2:] if not a.startswith("--"))
    seen=set()
    raw=set()
    stages=Counter()
    for line in sys.stdin:
        if not line.startswith("("):
            continue
        board=literal_eval(line.split(") ",1)[0]+")" if ") " in line else line)
        stages["emitted"]+=1
        if not canonical:
            if board in raw:
                continue
            raw.add(board)
            invariant=key(board,m)
            if invariant in seen:
                continue
            seen.add(invariant)
        if algebra_only:
            stage,witness=final_algebra(board,m)
            print(board,stage,witness,flush=True)
        else:
            stage=screening(board,m,primes,base)
        stages[stage]+=1
        if not algebra_only and stage=="SURVIVOR":
            print(board,stage,flush=True)
        total=stages["emitted"] if canonical else len(seen)
        if total%100==0:
            print(total,dict(stages),flush=True,file=sys.stderr)
    print("counts",dict(stages),flush=True)
