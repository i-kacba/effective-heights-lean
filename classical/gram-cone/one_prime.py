"""Search all reductions of a Minkowski-reduced rank-two basis in one residue field."""
from itertools import permutations
from math import gcd
from common_kernel import GRID, projected_row

ELL = 5003
P = 90053

def shell(bound):
    # q(x,y)/mu = x^2 + 2txy + s*y^2, |t|<=1/2, s>=1.
    # Reflect the second basis vector to assume 0<=t<=1/2.
    # x^2 + y^2 - |xy| >= 3*max(x^2,y^2)/4.
    from math import isqrt
    lim = isqrt(4*bound//3)
    return [(x,y) for x in range(-lim, lim+1) for y in range(-lim, lim+1)
            if x*x+y*y+min(x*y,0) < bound]

def possible_shapes(row, bound):
    first = next(n for n in row if n)
    relative = [n*pow(first,-1,ELL)%ELL for n in row]
    coords = shell(bound)
    counts = [0]*len(row)
    for t in range(ELL+1):
        pool = {((x+t*y) if t < ELL else y)%ELL for x,y in coords}
        # In a projected basis (a,b) = a*(1,t) or b*(0,1).
        # The first mark can occupy any nonzero value in this normalized pool.
        candidates = [s for s in pool if s]
        for j, ratio in enumerate(relative):
            candidates = [s for s in candidates if s*ratio%ELL in pool]
            counts[j] += len(candidates)
            if not candidates:
                break
    return counts

def packet_lifts(row):
    # Merely tests the independent relation bound for each transversal.
    from common_kernel import centered
    result=[]
    for perm in permutations(range(3)):
        u,v,w = (row[3*r+perm[r]] for r in range(3))
        lifts=[]
        for a in range(-112,113):
            for b in range(-112,113):
                c = centered(-(a*u+b*v)*pow(w,-1,ELL),ELL)
                if max(abs(a),abs(b),abs(c)) <= 112 and gcd(a,b,c)==1:
                    lifts.append((a,b,c))
        result.append(min(lifts,key=lambda word:(sum(x*x for x in word),word)))
    return result

if __name__ == "__main__":
    row = projected_row(GRID,P,ELL)
    print("projected row", row)
    print("coordinate envelope", len(shell(97)))
    counts = possible_shapes(row,97)
    assert counts == [1847492,137188,9404,428,12,0,0,0,0]
    print("ordered prefix counts", counts)
    print("separate packet lifts", packet_lifts(row))

