"""Independent determinant-five and index-two torsion calibration replays."""
from ast import literal_eval
from functools import lru_cache
from itertools import combinations, permutations, product
from math import gcd
from pathlib import Path
import sys

from torsion_residues import PACKETS, field_models, group, residue_trace, small_jet
from transverse_boundary import orbit_key


def ordinary(independent, computed):
    pairs = list(combinations(range(9),2))
    expected = set()
    for line in Path(independent).read_text().splitlines():
        key = tuple(map(int,line.split()))
        a = [[0]*9 for _ in range(9)]
        for (i,j),v in zip(pairs,key,strict=True):
            a[i][j],a[j][i] = v,-v
        # A sum is zero iff its determinants with all spanning marks vanish.
        if all(any(v+w for v,w in zip(a[i],a[j])) for i,j in pairs):
            expected.add(key)
    lines = Path(computed).read_text().splitlines()
    in_five = False
    actual = set()
    for l in lines:
        if l.startswith("delta "):
            in_five = int(l.split()[1])==5
        if in_five and l.startswith("("):
            actual.add(orbit_key(literal_eval(l)))
    assert len(expected)==1134
    assert actual==expected, (len(actual-expected),len(expected-actual))
    print("All 1,134 independent determinant-five orbit keys agree.")


def det(u,v):
    return u[0]*v[1]-u[1]*v[0]


def signs_from_definition():
    add = tuple(((i+j)%3,(i-j)%3) for i,j in product(range(3),repeat=2))
    signs = set()
    for r,c in product(permutations(range(3)),repeat=2):
        rank=[(r.index(a),c.index(b)) for a,b in add]
        for n in range(4):
            for S in combinations(range(9),n):
                if any(sum(i in l for i in S)>1 for l in PACKETS):
                    continue
                if all(j in S or rank[j][0]>rank[i][0] or rank[j][1]>rank[i][1]
                       for i in S for j in range(9)):
                    signs.add(frozenset(S))
    return sorted(signs,key=lambda s:(len(s),sorted(s)))


def torsion_calibration(m,output):
    p = 5
    marks = [(a,b,t) for a,b,t in product(range(-2,3),range(-2,3),range(m))
             if (a or b) and abs(2*a+b)<=2]
    signs = [s for s in signs_from_definition() if m==2 or len(s)==3]
    local = []
    for b,two,flex,generators in field_models(p,m):
        points,add,mul = group(p,b)
        small = {None, *(two if m==2 else flex)}
        for T,U,V in product(generators,points,points):
            images = tuple(add(add(mul(a,U),mul(c,V)),mul(t,T)) for a,c,t in marks)
            if U not in small or V not in small:
                local.append((b,images,None))
            else:
                for x,y in [(s,1) for s in range(p)]+[(1,0)]:
                    d = tuple((a*x+b*y)%p for a,b,_ in marks)
                    local.append((b,images,d))

    @lru_cache(maxsize=None)
    def residue_mask(triple):
        result=0
        for k,(b,images,leads) in enumerate(local):
            pts=[images[i] for i in triple]
            if leads is None:
                ok=residue_trace(pts,b,p)
            else:
                ok=small_jet(pts,[leads[i] for i in triple],p,m,packets=((0,1,2),))
            if ok:
                result|=1<<k
        return result

    @lru_cache(maxsize=None)
    def packet(triple):
        A,B,C = (marks[j] for j in triple)
        repeated=len(set(triple))<3
        word=(det(B,C),det(C,A),det(A,B))
        g=gcd(*word)
        if not g:
            return (0,-1) if repeated else None
        word=tuple(w//g for w in word)
        if sum(w*t[2] for w,t in zip(word,(A,B,C)))%m or repeated:
            return 0,-1
        shape=min(sorted(word),sorted(-w for w in word))
        if shape==[-1,-1,1] and m==2:
            return 1,word.index(1 if word.count(-1)==2 else -1)
        if shape==[-2,1,1]:
            return 2,next(j for j,w in enumerate(word) if abs(w)==2)
        if shape in ([-2,0,1],[-2,-2,1],[-2,-1,2],[-2,-2,-1],[-1,0,1]):
            return 0,-1
        return None

    @lru_cache(maxsize=None)
    def pair_bits(i,j,a,b):
        x,y,s=marks[a]
        u,v,t=marks[b]
        if abs(x*v-y*u)>2:
            return 0
        if a==b:
            if not any(i in l and j in l for l in PACKETS):
                return 0
            test=lambda S:i not in S and j not in S
        elif (x,y) in ((u,v),(-u,-v)):
            align=1 if (x,y)==(u,v) else -1
            shift=(t-align*s)%m
            if not shift:
                return 0
            def test(S):
                p=(i in S)==(align==1)
                q=j in S
                return p!=q if m==2 else (q and not p if shift==1 else p and not q)
        else:
            return (1<<len(signs))-1
        return sum(1<<k for k,S in enumerate(signs) if test(S))

    force = {(kind,l,j):sum(1<<k for k,s in enumerate(signs)
                             if s.intersection(PACKETS[l])=={j} and (kind!=2 or len(s)==3))
             for kind in (1,2) for l in range(6) for j in PACKETS[l]}
    assembly=[2,3,6,4,7,5,8]
    complete=lambda S: {i for i,l in enumerate(PACKETS) if set(l)<=S}
    new_lines=[]
    done={0,1}
    for slot in assembly:
        after=done|{slot}
        new_lines.append(complete(after)-complete(done))
        done=after

    result=set()
    def visit(placed,depth,sign_mask,possible,repeated,branch):
        if depth==len(assembly):
            board=tuple(marks[placed[i]] for i in range(9))
            if gcd(*(det(a,b) for a,b in combinations(board,2)))==1 and any(x[2] for x in board):
                result.add(board)
            return
        j=assembly[depth]
        for b in range(len(marks)):
            pairs=sum(a==b for a in placed.values())
            if repeated+pairs>1:
                continue
            bits=sign_mask
            for i,a in placed.items():
                bits&=pair_bits(i,j,a,b)
                if not bits:
                    break
            if not bits:
                continue
            placed[j]=b
            selected=branch
            allowed=possible
            for l in new_lines[depth]:
                triple=tuple(placed[k] for k in PACKETS[l])
                kind=packet(triple)
                if kind is None:
                    break
                if kind[0]:
                    tag=kind[0],l<3
                    if selected is not None and tag!=selected:
                        break
                    selected=tag
                    bits&=force[kind[0],l,PACKETS[l][kind[1]]]
                allowed&=residue_mask(triple)
                if not bits or not allowed:
                    break
            else:
                visit(placed,depth+1,bits,allowed,repeated+pairs,selected)
            del placed[j]

    for s,t in product(range(m),repeat=2):
        if (s,t)!=min(((s+i)%m,(t-i+2*j)%m) for i,j in product(range(m),repeat=2)):
            continue
        visit({0:marks.index((1,0,s)),1:marks.index((-1,2,t))},
              0,(1<<len(signs))-1,(1<<len(local))-1,0,None)
    other=[literal_eval(l) for l in Path(output).read_text().splitlines() if l.startswith("(")]
    assert len(other)==len(set(other))
    assert result==set(other),(len(result),len(other),len(result-set(other)),len(set(other)-result))
    print(f"C{m} index-two calibration: all {len(result):,} marked arrays agree.")


if __name__=="__main__":
    if sys.argv[1]=="ordinary":
        ordinary(*sys.argv[2:])
    else:
        torsion_calibration(int(sys.argv[1]),sys.argv[2])
