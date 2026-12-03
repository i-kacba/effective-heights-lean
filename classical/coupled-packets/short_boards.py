"""Exact necessary word and equality tests for torsion-free boards.

The determinant bound in this script is a *global* minor bound. A local
primitive-word bound alone does not impose this global bound.
"""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations
from math import gcd
from lattice_sieve import chart_points, det, hnf_lattices

ALLOWED={
    (-1,-1,1):"A",
    (-2,0,1):"B",
    (-2,1,1):"C",
    (-2,-2,1):"D-or-residual",
    (-2,-1,2):"octic",
    (-2,-2,-1):"octic",
    (-1,0,1):"equality",
}

def opposite(v):
    return (-v[0],-v[1])

@lru_cache(None)
def packet(v):
    if any(opposite(x) in v for x in v):
        return None
    a,b,c=v
    w=(det(b,c),det(c,a),det(a,b))
    g=gcd(*w)
    if not g:
        return "cyclic-equality" if len(set(v))<3 else None
    w=tuple(x//g for x in w)
    key=min(tuple(sorted(w)),tuple(sorted(-x for x in w)))
    return ALLOWED.get(key)

def check_types(row_types,col_types):
    all_types=row_types+col_types
    if "A" in all_types and "C" in all_types:
        return False
    for name in ("A","C"):
        if all_types.count(name)>2 or (name in row_types and name in col_types):
            return False
    return True

def maximal_sets(d):
    result=set()
    for h,b,k in hnf_lattices(d):
        mandatory=[(d,0),(0,d)]
        points=[p for p in chart_points(d,h,b,k) if p not in mandatory]
        def extend(selected,options):
            if len(selected)+len(options)<6:
                return
            if not options:
                result.add(tuple(sorted(selected)))
                return
            p,*rest=options
            extend(selected+[p],[q for q in rest if abs(det(p,q))<=d*d])
            extend(selected,rest)
        extend(mandatory,points)
    return result

def admissible_boards(d):
    for labels in sorted(maximal_sets(d)):
        signed=sorted(labels+tuple(map(opposite,labels)))
        possible=[row for row in combinations_with_replacement(signed,3)
                  if len(set(row))>=2 and packet(row)]
        # First row lexicographically least as a sorted multiset. The
        # remaining two rows are lexicographically ordered as rows.
        for first in possible:
            for upper in possible:
                if upper<first:
                    continue
                counts=set(first+upper)
                if len(counts)<5 or len({v for v in first}&set(upper))>1:
                    continue
                if sum(opposite(v) in counts for v in counts)>4:
                    continue
                covered=[row for row in possible if row>=first and
                         len(set(first+upper+row))>=8]
                for second in set(permutations(upper)):
                    if any(first[j]==second[k] for j in range(3) for k in range(3) if j!=k):
                        continue
                    if any(first[j]==opposite(second[j]) for j in range(3)):
                        continue
                    for third_raw in covered:
                        counts=set(first+upper+third_raw)
                        if sum(opposite(v) in counts for v in counts)>4:
                            continue
                        rt=[packet(first),packet(upper),packet(third_raw)]
                        if not check_types(rt,[]):
                            continue
                        if not {(d,0),(0,d)}.issubset({max(v,opposite(v)) for v in counts}):
                            continue
                        if gcd(*(det(x,y)//d for x,y in combinations(counts,2)))!=1:
                            continue
                        for third in set(permutations(third_raw)):
                            if third<second:
                                continue
                            if any(third[j] in (first[k],second[k]) for j in range(3)
                                   for k in range(3) if j!=k):
                                continue
                            ct=[packet(tuple(sorted(col))) for col in zip(first,second,third)]
                            if all(ct) and check_types(rt,ct):
                                yield (first,second,third)

def normalize(board):
    """Minimum labelled Cramer chart over pivot choices and grid symmetries."""
    a=list(sum(board,()))
    minors=[det(x,y) for x,y in combinations(a,2)]
    m=max(map(abs,minors))
    d=m//gcd(*minors)
    ans=None
    for x,y in permutations(a,2):
        delta=det(x,y)
        if abs(delta)!=m:
            continue
        coords=[(det(z,y)*d//delta,det(x,z)*d//delta) for z in a]
        for rows in permutations(range(3)):
            for cols in permutations(range(3)):
                for transpose in (False,True):
                    chart=tuple(coords[3*(c if transpose else r)+(r if transpose else c)]
                                for r in rows for c in cols)
                    if ans is None or chart<ans:
                        ans=chart
    return ans

def geometric_sign_screen(board):
    """Necessary sign and axis conditions for an exact, torsion-free board."""
    # board is a flat labelled array in packet order
    poss=[(r,c) for r in range(3) for c in range(3)]
    add_pos=[((r+c)%3,(r-c)%3) for r,c in poss]
    fixed={}
    signs=set()
    for axis in (0,1):
        for slot in range(3):
            idx=[i for i,(r,c) in enumerate(poss) if (r,c)[axis]==slot]
            v=[board[i] for i in idx]
            w=(det(v[1],v[2]),det(v[2],v[0]),det(v[0],v[1]))
            g=gcd(*w)
            if not g:
                continue
            word=tuple(x//g for x in w)
            kind=packet(tuple(sorted(v)))
            if kind=="A":
                signs.add(-1)
                k=next(k for k in range(3) if word[k]*word[(k+1)%3]<0
                       and word[k]*word[(k+2)%3]<0)
            elif kind=="C":
                signs.add(1)
                k=next(k for k in range(3) if abs(word[k])==2)
            else:
                continue
            for i,j in enumerate(idx):
                val=i==k
                if j in fixed and fixed[j]!=val:
                    return False
                fixed[j]=val
    if len(signs)==2:
        return False

    pairs=[(i,j) for i in range(9) for j in range(i+1,9) if board[i]==opposite(board[j])]
    equals=[(i,j) for i in range(9) for j in range(i+1,9) if board[i]==board[j]]
    # Each opposite pair has the same abscissa. Only the smallest
    # additive row or column can admit such a pair, and at most one each.
    axes=[(axis,add_pos[i][axis]) for i,j in pairs for axis in (0,1)
          if add_pos[i][axis]==add_pos[j][axis]]
    if len(axes)!=len(pairs) or len({a for a,_ in axes})!=len(axes):
        return False
    for rows in permutations(range(3)):
        for cols in permutations(range(3)):
            order=(rows,cols)
            if any(order[a][0]!=s for a,s in axes):
                continue
            pos=[(rows.index(r),cols.index(c)) for r,c in add_pos]
            for count in ((3,) if signs=={1} else range(4)):
                for indices in combinations(range(9),count):
                    S=set(indices)
                    if any((i in S)!=val for i,val in fixed.items()):
                        continue
                    if any((i in S)==(j in S) for i,j in pairs):
                        continue
                    if any((i in S)!=(j in S) for i,j in equals):
                        continue
                    if any(poss[i][0]==poss[j][0] or poss[i][1]==poss[j][1]
                           for i,j in combinations(S,2)):
                        continue
                    if any(pos[j][0]<=pos[i][0] and pos[j][1]<=pos[i][1]
                           for i in S for j in range(9) if j not in S):
                        continue
                    return True
    return False

if __name__=="__main__":
    for d in (1,2,3):
        boards=set(admissible_boards(d))
        print("delta",d,"raw boards",len(boards),flush=True)
        orbits=sorted({normalize(B) for B in boards})
        print("orbits",len(orbits))
        orbits=[board for board in orbits if geometric_sign_screen(board)]
        print("after geometric sign and axis screens",len(orbits))
        for board in orbits:
            print(board)

