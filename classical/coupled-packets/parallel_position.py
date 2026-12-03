"""Positive distinct witnesses for the parallel alignments of branches A--E."""
from fractions import Fraction
from itertools import combinations_with_replacement, permutations
from parallel_components import seed
from pair_certificate import cert, d, positive_distinct

def pos(shape):
    cubes=[a**3 for a in shape]
    return next(i for i,val in enumerate(cubes) if 2*val>sum(cubes))

def shapes(branch):
    if branch=="A":
        params=[Fraction(i,j) for i in range(1,8) for j in range(1,8) if i!=j]
    elif branch in ("B","E"):
        params=[Fraction(i,j) for i in range(2,11) for j in range(1,5) if i>j]
    elif branch=="C":
        params=[Fraction(i,j) for i in range(1,8) for j in range(1,8) if i!=j]
    else:
        params=[Fraction(i,j) for j in range(3,14) for i in range(j//2+1,j)]
    return sorted({tuple(map(Fraction,seed(branch,t))) for t in params})

def may_be_distinct(a,b):
    # Fast candidate selection only. Exact rational boxes are required
    # before any witness is recorded.
    scale=(abs(float(d(a)/d(b))))**(1/2)
    a3=[float(x**3) for x in a]
    b3=[scale*float(x**3) for x in b]
    u=[x+y for x,y in zip(a3,b3)]
    k=[sum(u)/2-x for x in u]
    if min(k)<=0:
        return False
    values=sorted([k[1]*k[2],k[0]*k[2],k[0]*k[1]]+
                  [x*y for x,y in zip(a3,k)]+[x*y for x,y in zip(b3,k)])
    return min(y-x for x,y in zip(values,values[1:]))>max(values)*1e-10

if __name__=="__main__":
    by={branch:shapes(branch) for branch in "ABCDE"}
    for x,y in combinations_with_replacement("ABCDE",2):
        sx=d(by[x][0])>0
        sy=d(by[y][0])>0
        if sx!=sy:
            print(x,y,"no: discriminant signs")
            continue
        p,q=pos(by[x][0]),pos(by[y][0])
        for perm in permutations(range(3)):
            if perm[p]==q:
                print(x,y,perm,"no: coincident positive slots")
                continue
            result=None
            for a in by[x]:
                for b0 in by[y]:
                    b=tuple(b0[i] for i in perm)
                    if not may_be_distinct(a,b):
                        continue
                    try:
                        positive_distinct(a,b,display=False)
                        certificate=cert(a,b,cubic=(x==y=="E"),display=False)
                    except (AssertionError,ZeroDivisionError,ValueError):
                        continue
                    result=(tuple(map(str,a)),tuple(map(str,b)),certificate)
                    break
                if result:
                    break
            print(x,y,perm,result or "unresolved",flush=True)
