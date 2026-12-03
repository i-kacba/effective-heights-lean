"""Exact projective ray pools and equality-pattern enumeration through norm seven."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product

from pivot_boxes import mul, sub, conjugate
from reference_sieve import norm

EDGES=tuple(product(range(3),repeat=2))
STARS=tuple(tuple(3*i+j for j in range(3)) for i in range(3)) + tuple(tuple(3*i+j for i in range(3)) for j in range(3))
ARMS=tuple(tuple(k for k,(r,c) in enumerate(EDGES) if (r==i)!=(c==j)) for i,j in EDGES)
GRAPH_ACTIONS=[tuple(3*rows[c if swap else r]+cols[r if swap else c] for r,c in EDGES)
               for rows,cols,swap in product(permutations(range(3)),permutations(range(3)),(False,True))]


def primitive_shape(board):
    seen={}
    return tuple(seen.setdefault(x,len(seen)) for x in board)


def allowed(board):
    return len(set(board))>=3 and all(len({board[i] for i in star})>=2 for star in STARS) and all(
        len({board[i] for i in arms})>=2 for arms in ARMS)


def consistent_repeats(board):
    singletons={}
    for star in STARS:
        multiplicities=Counter(board[i] for i in star)
        if len(multiplicities)!=2:
            continue
        repeated=next(ray for ray,count in multiplicities.items() if count==2)
        lone=next(ray for ray,count in multiplicities.items() if count==1)
        if singletons.setdefault(repeated,lone)!=lone:
            return False
    return True


def partitions(size,prefix=(0,)):
    if len(prefix)==size:
        yield prefix
    else:
        for next_label in range(max(prefix)+2):
            yield from partitions(size,(*prefix,next_label))


def count_shapes(repeat_test):
    shapes={board for board in partitions(9) if allowed(board) and (not repeat_test or consistent_repeats(board))}
    counts=Counter(max(board)+1 for board in shapes)
    reps=Counter()
    while shapes:
        board=shapes.pop()
        reps[max(board)+1]+=1
        shapes.difference_update(primitive_shape(tuple(board[i] for i in action)) for action in GRAPH_ACTIONS)
    return counts,reps


def rays(bound):
    limit=int((4*bound/3)**.5)+1
    members=[(a,b) for a,b in product(range(-limit,limit+1),repeat=2) if norm((a,b))<=bound]
    seen={}
    for first,second in product(members,repeat=2):
        if first==second==(0,0):
            continue
        if second==(0,0):
            key=None
        else:
            numer=mul(first,conjugate(second))
            key=tuple(Fraction(value,norm(second)) for value in numer)
        seen.setdefault(key,(first,second))
    return tuple(seen.values())


def size(d):
    return norm(sub(mul(d[0][0],d[1][1]),mul(d[0][1],d[1][0])))


def norm_one_uncovered():
    pool=rays(1)
    determinant_table=[[size((f,g)) for g in pool] for f in pool]
    rows=[]
    for triple in product(range(len(pool)),repeat=3):
        support=set(triple)
        if len(support)<2:
            continue
        if all(determinant_table[i][j]==1 for i,j in combinations(support,2)):
            continue
        rows.append(triple)
    row_set=set(rows)
    result=Counter()
    with_repeats=Counter()
    for board_rows in product(rows,repeat=3):
        if any(col not in row_set for col in zip(*board_rows)):
            continue
        board=tuple(sum(board_rows,()))
        if not allowed(board):
            continue
        support=set(board)
        ds={determinant_table[i][j] for i,j in combinations(support,2)}
        # For norm one the nonzero minors have norms 1, 3 or 4. A unit
        # minor, or both the ramified and the inert prime, gives saturation.
        assert ds <= {1,3,4}
        if 1 in ds or {3,4} <= ds:
            result[len(support)]+=1
            if consistent_repeats(board):
                with_repeats[len(support)]+=1
    return result,with_repeats


if __name__=='__main__':
    pools={bound:len(rays(bound)) for bound in (1,3,4,7)}
    counts,orbits=count_shapes(False)
    reduced,reduced_orbits=count_shapes(True)
    print('projective ray pools:',pools)
    print('normalised equality patterns:',dict(sorted(counts.items())))
    print('up to row/column permutations and transpose:',dict(sorted(orbits.items())))
    print('equality patterns after the repeat test:',dict(sorted(reduced.items())))
    print('surviving patterns up to row/column permutations and transpose:',dict(sorted(reduced_orbits.items())))
    original,remaining=norm_one_uncovered()
    print('norm-one labelled saturated projective boards without a unit reference:',dict(sorted(original.items())))
    print('same norm-one enumeration after the repeat test:',dict(sorted(remaining.items())))
