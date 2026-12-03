"""Cube-grid certificates for the class-68 words and every local 2-torsion twist at 3.

The proof of infinite lifting is analytic. This replay brackets the simple
root in a digit disk and checks that the reconstructed cells are distinct.
"""
from functools import reduce
from itertools import combinations, permutations
from operator import mul

from cypari2 import Pari

g = Pari(32000000)
Kvar = g('k')
PAIRS = ((5,-4),(7,-2),(8,-1),(10,1),(11,2),(13,4),(11,-7),(13,-5),(14,5),(14,-13))


def val(x,p):
    return int(g.valuation(x,p)) if x != 0 else 1000


def point(B,z,p):
    # If t=-x/y then x=v/t^2, y=-v/t^3, v=1-Bt^6/v^2.
    if z == 0:
        return g('[0]')
    precision = g(f'O({p}^520)')
    z = z + precision
    v = 1+precision
    for _ in range(10):
        v -= (v**3-v**2+B*z**6)/(3*v*v-2*v)
    assert v**3-v**2+B*z**6==0
    return g([v/z**2,-v/z**3])


def relative_ordinate(B,R,C):
    if len(C)==1:
        return R
    y = (R[1]*C[1]+B)/(R[1]+C[1])
    return g([g.sqrtn(y*y-B,3),y])


def reconstruct(B,grid,p):
    K=(g.sqrt(B+g('O(2^520)')) if p==2 else g.Mod(Kvar,Kvar**2-B))
    def f(P):
        return (P[1]+K)/(P[1]-K)
    def product(xs):
        return reduce(mul,xs,1)
    def e2(xs):
        return sum(a*b for a,b in combinations(xs,2))
    arr = [[f(P) for P in row] for row in grid]
    lhs = [row[0] for row in arr]
    rhs = [arr[0][0]/v for v in arr[0]]
    assert product(lhs)==product(rhs)
    t = (sum(lhs)-sum(rhs))/(e2(lhs)-e2(rhs))
    nodes = [[t*s/(t*s-1) for s in axis] for axis in (lhs,rhs)]
    raw = [a-b for a in nodes[0] for b in nodes[1]]
    vals = [x/raw[0] for x in raw]
    if p==3:
        vals = [g.lift(v) for v in vals]
        assert all(v.polcoef(1)==0 for v in vals)
        vals = [v.polcoef(0) for v in vals]
    # The distinctness margin is measured in a unit-normalized chart.
    m = min(val(x,p) for x in vals)
    norm = [x/g(p)**m for x in vals]
    margin = max(val(a-b,p) for a,b in combinations(norm,2))
    assert margin < 100
    for v in vals:
        assert int(g.padicprec(v,p)) > val(v,p)+4
        # The cube quotient of Q_3 is read off from valuation and unit mod 9.
        n=val(v,p)
        unit=v/g(p)**n
        assert n%3==0
        if p==3:
            assert int(g.lift(unit+g('O(3^2)')))%9 in (1,8)
        assert g.sqrtn(v,3)**3 == v
    P=[vals[3*i] for i in range(3)]
    C=[P[0]-v for v in vals[:3]]
    assert all(P[i]-C[j]==vals[3*i+j] for i in range(3) for j in range(3))
    D=(e2(P)-e2(C))**2-4*(sum(P)-sum(C))*(product(P)-product(C))
    k=16*D/B
    assert int(g.padicprec(k,p)) > val(k,p)+4 and g.sqrtn(k,6)**6 == k
    # Forward reconstruction from cube roots via the four arms and the
    # complementary products, independently of the inverse Cayley chart.
    roots=[g.sqrtn(v,3) for v in vals]
    w=g.sqrtn(k,6)
    ys=[]
    for i,j in ((i,j) for i in range(3) for j in range(3)):
        r=[3*i+t for t in range(3) if t!=j]
        c=[3*t+j for t in range(3) if t!=i]
        x=4*product(roots[t] for t in r+c)/w**2
        y=4*(product(vals[t] for t in r)+product(vals[t] for t in c)
             -(sum(P)-sum(C))*vals[3*i+j])/w**3
        assert int(g.padicprec(x,p))>val(grid[i][j][0],p)+4 and x==grid[i][j][0]
        assert int(g.padicprec(y,p))>val(grid[i][j][1],p)+4
        ys.append(y/grid[i][j][1])
    assert all(v==1 for v in ys) or all(v==-1 for v in ys)
    return margin


def run(B,a,b,p,at_two_torsion=False):
    if b%p==0:
        a,b=b,a  # interchange the two rectangle diagonals
    e=2 if p==3 else 4
    n1,n2=(3,4) if p==3 else (7,8)
    if p==3 and (a-b)%27==0:
        n1,n2=4,5
    accuracy=110 if p==3 else 260
    E=g.ellinit([0,B])
    if not at_two_torsion:
        R=g.elladd(E,g.ellmul(E,[-2,3],16),g.ellmul(E,[4,9],8))
    else:
        torsion=g([g.sqrtn(-B+g(f'O({p}^520)'),3),0])
        R=g.elladd(E,torsion,point(B,9,p))
        if a-b==6:
            n1,n2=4,5
    simultaneous = (B,p,a,b)==(17,2,10,1)
    if simultaneous:
        R=g.elladd(E,R,g.ellmul(E,[-2,3],72))
        e=5
        assert val(g.ellmul(E,R,9)[0],2)==-12
    R=g([x+g(f'O({p}^520)') for x in R])
    C1,C2=point(B,p**n1,p),point(B,p**n2,p)
    P1=relative_ordinate(B,R,C1)
    def equation(z):
        C0=point(B,z,p)
        P0=relative_ordinate(B,R,C0)
        left=g.ellmul(E,g.elladd(E,C0,P1),b)
        right=g.ellmul(E,g.elladd(E,C1,P0),a)
        # Compare with an exact central translate. The two sides need
        # not have a unit ordinate derivative after multiplication by a,b.
        W=g.ellsub(E,left,right)
        if len(W)==1:
            return 1000
        assert val(W[0],p)<0
        return -val(W[0],p)//2
    z=0
    for n in range(e,accuracy):
        hits=[z+i*p**n for i in range(p) if equation(z+i*p**n)>n]
        assert len(hits)==1,(B,a,b,n,hits)
        z=hits[0]
    Cs=[point(B,z+g(f'O({p}^{accuracy})'),p),C1,C2]
    # Independent word check in the additive formal logarithm, after
    # first translating off the nonformal centres. The differential is
    # integral, so the coefficient of degree j loses at most v_p(j).
    series=g.truncate(g.ellformallog(E,accuracy+20))
    def logarithm(P):
        if len(P)==1:
            return 0
        z=-P[0]/P[1]
        assert val(P[0],p)<0 and val(z,p)>=e
        return g.subst(series,'x',z)
    exact0=point(B,z,p)
    shifts=[g.ellsub(E,relative_ordinate(B,R,C),R) for C in (exact0,C1)]
    defect=(b*logarithm(exact0)-a*logarithm(C1)
            +b*logarithm(shifts[1])-a*logarithm(shifts[0])
            -logarithm(g.ellmul(E,R,a-b)))
    assert int(g.padicprec(defect,p))>=accuracy and val(defect,p)>=accuracy
    Ps=[relative_ordinate(B,R,C) for C in Cs]
    Qs=[]
    for j in range(3):
        others=[i for i in range(3) if i!=j]
        i,k=others
        # Inverse of f(P_i)f(C_k), covering all six packet equations.
        y=-(Ps[i][1]*Cs[k][1]+B)/(Ps[i][1]+Cs[k][1])
        Qs.append(g([g.sqrtn(y*y-B,3),y]))
    pole_depths=[val(-C[0]/C[1],p) for C in Cs]
    pair_logs={}
    for i,j,k in permutations(range(3)):
        u,v,w=Ps[i][1],Qs[j][1],Cs[k][1]
        assert u*v+u*w+v*w+B==0
        S=g.elladd(E,Ps[i],Qs[j])
        m=val(-S[0]/S[1],p)
        assert m-val(Ps[i][0],p)==3*pole_depths[k]-(p==3)
        pair_logs[i,j]=logarithm(S)
    for i,j in combinations(range(3),2):
        ratio=pair_logs[i,j]/pair_logs[j,i]
        precision=3*min(pole_depths)-(p==3)
        assert int(g.padicprec(ratio,p))>precision
        assert val(ratio-1,p)>=precision
    margin=reconstruct(B,[Cs,Ps,Qs],p)
    # C1 is deeper than the constant term in (3) in each example.
    # Thus the fixed point has the same depth as [a-b]R.
    centre_term=g.ellmul(E,R,a-b)
    centre_depth=-val(centre_term[0],p)//2
    assert centre_depth<n1
    assert val(Cs[0][0],p)==-2*centre_depth
    if p==3 and not at_two_torsion and (a,b) in PAIRS[:8]:
        assert centre_depth==2 and n1==3
    print(B,p,a,b,'z0 mod p^9',z%p**9,'grid separation',margin,flush=True)


if __name__=='__main__':
    for p in (3,2):
        for a,b in PAIRS:
            run(17,a,b,p)
    for B in (1,-1,27,-27,17):
        run(B,5,1,3,True)
    run(17,13,7,3,True)
