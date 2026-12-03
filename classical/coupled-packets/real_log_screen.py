"""Exact necessary real elliptic-log inequalities for torsion-free candidates."""
from ast import literal_eval
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import ceil, floor, gcd
import sys
from short_boards import det, opposite

LINES = tuple(tuple(3*i+j for j in range(3)) for i in range(3)) + \
        tuple(tuple(3*j+i for j in range(3)) for i in range(3))
ADD = tuple(((i//3+i%3)%3, (i//3-i%3)%3) for i in range(9))
BOX = [(Q(-1,2),Q(-1,2)), (Q(1,2),Q(-1,2)), (Q(1,2),Q(1,2)), (Q(-1,2),Q(1,2))]


def get_basis(board):
    d = gcd(*(det(a,b) for a,b in combinations(board,2)))
    pivots = [(u,v) for u,v in combinations(board,2) if abs(det(u,v))==d]
    if pivots:
        u,v = min(pivots, key=lambda uv: sum(abs(det(a,uv[1]))+abs(det(uv[0],a))
                                              for a in board))
        return [(det(a,v)//det(u,v),det(u,a)//det(u,v)) for a in board]
    def egcd(a,b):
        if not b:
            return abs(a),-1 if a<0 else 1,0
        g,s,t = egcd(b,a%b)
        return g,t,s-(a//b)*t
    k,v=0,0
    for a,b in board:
        k,s,t=egcd(k,b)
        v=s*v+t*a
    return [((a-v*(b//k))//(d//k),b//k) for a,b in board]


def dot(a,b):
    return a[0]*b[0]+a[1]*b[1]


def clip(poly,a,b,c):
    """Keep the strictly positive-area part of a*x+b*y+c>0."""
    vals=[a*x+b*y+c for x,y in poly]
    if min(vals)>=0:
        return poly if max(vals)>0 else None
    if max(vals)<=0:
        return None
    out=[]
    j=len(poly)-1
    for i,pt in enumerate(poly):
        u,v=vals[j],vals[i]
        if (u>0 and v<0) or (u<0 and v>0):
            x,y=poly[j]
            out.append(((u*pt[0]-v*x)/(u-v),(u*pt[1]-v*y)/(u-v)))
        if v>=0:
            out.append(pt)
        j=i
    return out


def imposed(board):
    signs=set()
    marked={}
    for l in LINES:
        a,b,c=[board[i] for i in l]
        w=(det(b,c),det(c,a),det(a,b))
        g=gcd(*w)
        if not g:
            continue
        w=tuple(x//g for x in w)
        typ=min(tuple(sorted(w)),tuple(sorted(-x for x in w)))
        if typ==(-1,-1,1):
            signs.add(-1)
            k=next(i for i in range(3) if w[i]*w[(i+1)%3]<0 and w[i]*w[(i+2)%3]<0)
        elif typ==(-2,1,1):
            signs.add(1)
            k=next(i for i in range(3) if abs(w[i])==2)
        else:
            continue
        for i,j in enumerate(l):
            if j in marked and marked[j]!=(i==k):
                return set(),{}
            marked[j]=i==k
    return signs or {-1,1},marked


def axis_templates():
    """Precompute the sign and comparison inequalities independent of the labels."""
    for rows in permutations(range(3)):
        for cols in permutations(range(3)):
            positions=[(rows.index(i),cols.index(j)) for i,j in ADD]
            for count in range(4):
                for indices in combinations(range(9),count):
                    S=frozenset(indices)
                    if any(sum(i in S for i in line)>1 for line in LINES):
                        continue
                    if any(positions[j][0]<=positions[i][0] and positions[j][1]<=positions[i][1]
                           for i in S for j in range(9) if j not in S):
                        continue
                    order_pairs=[(i,j) for i in range(9) for j in range(9)
                                 if i!=j and (i in S)==(j in S) and
                                 ((positions[i][0]==positions[j][0] and positions[i][1]<positions[j][1])
                                 or (positions[i][1]==positions[j][1] and positions[i][0]<positions[j][0]))]
                    cross_pairs=sorted({(i,j) for line in LINES for i in line if i in S
                                        for j in line if j not in S})
                    yield (rows[0],cols[0]),S,order_pairs,cross_pairs


AXIS_TEMPLATES=tuple(axis_templates())


def cases(board):
    dsign,marked=imposed(board)
    opp=[(i,j) for i,j in combinations(range(9),2) if board[i]==opposite(board[j])]
    eq=[(i,j) for i,j in combinations(range(9),2) if board[i]==board[j]]
    axes=[(axis,ADD[i][axis]) for i,j in opp for axis in (0,1) if ADD[i][axis]==ADD[j][axis]]
    for first,S,order_pairs,cross_pairs in AXIS_TEMPLATES:
        if any(first[a]!=s for a,s in axes):
            continue
        if any((i in S)!=val for i,val in marked.items()):
            continue
        if any((i in S)==(j in S) for i,j in opp):
            continue
        if any((i in S)!=(j in S) for i,j in eq):
            continue
        for sign in dsign:
            if sign==-1 or len(S)==3:
                yield S,sign,order_pairs,cross_pairs


def feasible_with_offsets(v, shifts, possible_cases):
    chosen=sorted(range(9),key=lambda i:(sum(abs(x) for x in v[i]),i))
    counts={i:k for k,i in enumerate(chosen)}
    for S,sgn,diffs,sums in possible_cases:
        constraints=[(i,j,-1) for i,j in diffs]+[(i,j,1) for i,j in sums]
        extra=[[] for _ in range(9)]
        for i,j,s in constraints:
            extra[max(counts[i],counts[j])].append((i,j,s))
        limit=Q(1,3) if sgn==1 else Q(1,2)
        offsets=[0]*9
        def search(k,poly):
            if k==9:
                return True
            i=chosen[k]
            a,b=v[i]
            lo,hi=(0,limit) if i in S else (-limit,0)
            vals=[dot(v[i],x)+shifts[i] for x in poly]
            for z in range(floor(min(vals)-hi)+1,ceil(max(vals)-lo)):
                offset=z-shifts[i]
                current=clip(poly,a,b,-offset-lo)
                if current is None: continue
                current=clip(current,-a,-b,offset+hi)
                if current is None: continue
                offsets[i]=offset
                for u,w,s in extra[k]:
                    # diff: theta_w-theta_u>0; sum: theta_u+theta_w>0.
                    an=v[w][0]+s*v[u][0]
                    bn=v[w][1]+s*v[u][1]
                    cn=-offsets[w]-s*offsets[u]
                    current=clip(current,an,bn,cn)
                    if current is None:break
                if current is not None and search(k+1,current):
                    return True
            return False
        if search(0,BOX):
            return True
    return False



def feasible(board):
    return feasible_with_offsets(get_basis(board), (0,)*9, cases(board))


if __name__=="__main__":
    counts=Counter()
    for line in sys.stdin:
        if line.startswith("("):
            board=literal_eval(line)
            ok=feasible(board)
            counts[ok]+=1
            if ok:
                print(board)
        elif line.startswith("delta "):
            print(line.strip(),"log-rejected",counts[False],"survive",counts[True],flush=True)
            counts.clear()
    if counts:
        raise ValueError("input ended before a complete delta block")
