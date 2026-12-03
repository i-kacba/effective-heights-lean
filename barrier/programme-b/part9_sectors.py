"""Sharp planar thresholds, a positive repeated board, and the extra CRT step."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

from cypari2 import Pari
from part7_checks import add, multiple

gp = Pari()


def coefficients(v):
    m,n=v
    return m*m+n*n,2*m*n


def determinant(u,v):
    return u[0]*v[1]-u[1]*v[0]


def thresholds():
    # Normalized shortest-vector basis. Any vector with norm <= 9
    # satisfies 3*m^2/4,3*n^2/4 <=9, hence |m|,|n|<=3.
    labels=[u for u in product(range(-3,4),repeat=2) if u>(0,0)]
    for target in (6,9):
        optimum=100
        for u,v in combinations(labels,2):
            if abs(determinant(u,v))<target:
                continue
            A,B=coefficients(u)
            C,D=coefficients(v)
            tests=[F(0),F(1,2)]
            if B!=D:
                x=F(C-A,B-D)
                if 0<x<F(1,2):
                    tests.append(x)
            optimum=min(optimum,*(max(A+B*x,C+D*x) for x in tests))
        assert optimum==target

        # Independent check: divide the interval by every radius crossing,
        # enumerate entire disks, and compare actual polygon areas there.
        cuts={F(0),F(1,2)}
        for m,n in product(range(-5,6),repeat=2):
            if m*n:
                x=F(target-m*m-n*n,2*m*n)
                if 0<x<F(1,2):
                    cuts.add(x)
        cuts=sorted(cuts)
        samples=cuts+[(x+y)/2 for x,y in zip(cuts,cuts[1:])]
        for t in samples:
            disk=[(u,v) for u,v in product(range(-5,6),repeat=2)
                  if (u+v*t)**2 + (1-t*t)*v*v < target]
            assert max(abs(u*v-x*y) for (u,y),(x,v) in combinations(disk,2))<target
        print('first possible pair determinant >=',target,'at Q =',optimum)

    # Endpoint: enough labels up to negation in both examples, including pivots.
    for t,target,pivots in [(F(0),9,((3,0),(0,3))),(F(1,4),6,((1,2),(2,-2)))]:
        disk=[u for u in labels if sum(a*b for a,b in zip(coefficients(u),(1,t)))<=target]
        assert all(u in disk for u in ((0,1),(1,0),*pivots))
        assert abs(determinant(*pivots))==target
        assert len(disk)*(1 if target==9 else 2)>=9


def mass_thresholds():
    for c,first,second in ((F(677,1000),148,509),(F(354,1000),120,267)):
        def cap(h):
            return 4*h/(F(h,40)-c)
        assert cap(first)<14**2 and cap(second)<13**2
        if c==F(677,1000):
            assert cap(first-1)>=14**2 and cap(second-1)>=13**2
    for residue in range(9):
        direct={x%3 for x in range(9) if x%3 and any(
            (x**3+residue-y*y)%9==0 for y in range(9))}
        assert direct==({1},{2},{2},{1},set(),{2},{1},set(),{1,2})[residue]
    print('both rational height floors and the nine unit-abscissa residue tests: pass')


def repeated_board():
    a,b,c=12,4,13
    D=(a**3-b**3-c**3)**2-4*(b*c)**3
    k=16*D
    assert (D,k)==(-278343,-4453488)
    def mark(i,j,h):
        return 4*j*h,4*(i**3-j**3-h**3)
    P,Q,R=mark(a,b,c),mark(b,a,c),mark(c,a,b)
    assert add(P,Q)==R
    assert all(y*y==x**3+k for x,y in (P,Q,R))
    E=gp.ellinit([0,k])
    assert gp.elltors(E)[0]==1
    # An independent mod-2 rank certificate at one prime of good reduction.
    p=43
    points=[(x,y) for x,y in product(range(p),repeat=2) if (y*y-x**3-k)%p==0]
    doubles={None}|{add(T,T,p) for T in points}
    assert all((x%p,y%p) not in doubles for x,y in (P,Q,R))
    cp={int(l):int(gp.elllocalred(E,l)[3]) for l in gp.factorint(abs(k))[0] if l>3}
    assert cp=={13:3,61:1}
    heights=[F(x**3,k) for x,y in (P,Q,R)]
    cap=max(max(abs(t.numerator),t.denominator) for t in heights)
    assert cap==16384
    # 6M>U is a strict integer comparison after bounding 0.004 in
    # the Voutier--Yabuta constant via exp(0.144)< 6/5.
    # 18M=log|k|-4log2-(9/2)log3-0.072, 3U=log(cap)/2+log3.
    assert 5*abs(k)**2 > 6*2**8*3**11*cap
    bound=(gp.log(cap)/6+gp.log(3)/3)/(gp.log(abs(k))/18-2*gp.log(2)/9-gp.log(3)/4-gp('0.004'))
    print('positive three-value board: Tamagawa',cp,'U/M =',float(bound))


def simultaneous():
    p=2305843009213695023
    h=(p+1)//24
    A,B=(-2%p,3),(4,9)
    R=add(multiple(88,A,p),multiple(8,B,p),p)
    G=multiple(72,A,p)
    X=multiple(146,G,p)
    Y=(407179467614913079,972498897973659296)
    Z=(132687154561890247,1430754879010569133)
    assert all(x and (y*y-x**3-17)%p==0 for x,y in (X,Y,Z))
    assert X==(1854888895136651493,849058652658234657)
    x,y,z=X[1],Y[1],Z[1]
    assert (x*y+x*z+y*z+17)%p==0
    S=add(X,Y,p)
    assert S and multiple(3,S,p) is None
    for T in (X,add(Y,R,p),add(Z,(R[0],-R[1]%p),p)):
        assert multiple(h//2,T,p) is None
    assert int(gp.ellorder(gp.ellinit([0,17],p),list(multiple(2,G,p))))==h//2
    orders=(128102389311343951,h//2,67*401,6)
    assert all(gcd(m,n)==1 for m,n in combinations(orders,2))
    E=gp.ellinit([0,17])
    for prime,n,wanted in [(2,144,5),(3,144,2),(401,402,1)]:
        X,Y=gp.ellmul(E,[-2,3],n)
        assert prime!=401 or 67*144==24*n
        assert gp.valuation(-X/Y,prime)==wanted
    print('refined second sieve row and pairwise coprime odd step orders: pass')


if __name__=='__main__':
    thresholds()
    mass_thresholds()
    repeated_board()
    simultaneous()
