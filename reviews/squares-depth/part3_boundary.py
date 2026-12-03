"""Independent side and projection-degree checks on the two degree-73 curves.

Reuse the first curve referee's chord-and-tangent multiplication over Q(X).
The side predictions, local charts, finite-field tests and Hensel lifts are
independent of the depth scripts. Requires python-flint.
"""
from functools import reduce
from math import comb, gcd, isqrt
from pathlib import Path
import sys

from flint import fmpz_poly

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"squares-profile-curves"))
import plane

X = fmpz_poly([0,1])


def poly(coeff):
    return fmpz_poly([coeff.get(i,0) for i in range(max(coeff, default=0)+1)])


def mult_vertex(terms, i, axis):
    # Row (resp. column) vertex in the S=1 (resp. D=1) chart:
    # m = u-i, D=v (resp. S=v). Look for the first nonzero homogeneous piece.
    result = {}
    for (m,d,s),a in terms.items():
        v = d if axis == "row" else s
        for k in range(m+1):
            pos = (k,v)
            result[pos] = result.get(pos,0)+a*comb(m,k)*(-i)**(m-k)
    return min(k+v for (k,v),a in result.items() if a)


def specialize(terms,m,d,s):
    return sum((a*m**i*d**j*s**k for (i,j,k),a in terms.items()),fmpz_poly([0]))


def hensel(f,p,x,depth=7):
    assert f(x)%p == 0
    slope = int(f.derivative()(x))%p
    assert slope
    for j in range(1,depth):
        x -= int(f(x)//(p**j))*pow(slope,-1,p)%(p)*p**j
    assert f(x)%p**depth == 0
    return x%p**depth


def v(a,p):
    assert a
    r = 0
    while a%p == 0:
        r += 1
        a //= p
    return r


def good_centre(terms,G,N):
    for p in range(5,4000,4):
        if any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        sq = {a*a%p for a in range(1,p)}
        order = 1+sum(1 if (r:=(a**3-a)%p)==0 else 2*(r in sq) for a in range(p))
        if order%N:
            continue
        for t in range(2,p-1):
            if G(t)%p or not all((t+j)%p in sq for j in (-1,0,1)):
                continue
            # At m=p^2 the double root splits on signed branches.
            f = specialize(terms,p*p,1,t+p*X)
            assert all(a%(p*p)==0 for a in f)
            f = f//(p*p)
            for u in range(p):
                if f(u)%p or f.derivative()(u)%p == 0:
                    continue
                s = t+p*hensel(f,p,u)
                assert specialize(terms,p*p,1,s)[0]%p**9 == 0
                print("centre witness",N,"p",p,"S mod p",t,"#E",order)
                return
    raise AssertionError("no simple centre lift")


def run():
    mult = plane.multiples(10)
    plane.check_group_law(mult)
    prod = fmpz_poly([1])
    for c in (4,6,10):
        den = mult[c][0].den
        # The denominator of x([c]P) is x(x^2-1) times a square.
        root = (den//plane.F).sqrt()
        coeff = [int(a*root.denom()) for a in root.coeffs()]
        common = reduce(gcd,coeff)
        prod *= fmpz_poly([a//common for a in coeff[::-1]])
    for q in ((2,3,5),(2,5,3)):
        raw = plane.plane(q,mult)
        content,factors = raw.factor()
        f, = [g for g,e in factors if g.total_degree()==73 and e==1]
        assert raw == plane.d**2*plane.s*f
        n = int(f.total_degree())
        terms = {(n-int(d+s),int(d),int(s)):int(a) for (d,s),a in f.terms()}
        assert all(d%2 == 0 for m,d,s in terms)
        D0 = specialize(terms,1,0,X)
        S0 = specialize(terms,1,X,0)
        a,b,c = q
        cubic = ((b*b*(1-X*X)-a*a*(1+X)-c*c*(1-X))**2-4*a*a*c*c*(1-X*X))//X
        assert D0 == (1-X)**(2*(a*a-1))*(1+X)**(2*(c*c-1))*cubic
        A = -56 if b==3 else 8
        assert S0 == A*(1-X*X)*prod
        Gw = specialize(terms,0,1,X)
        scalar,fac = Gw.factor()
        G, = [g for g,e in fac if e==2]
        assert scalar == 1 and Gw == X*G**2 and G.degree()==a*a+c*c-1
        rm = [mult_vertex(terms,i,"row") for i in (-1,0,1)]
        cm = [mult_vertex(terms,j,"column") for j in (-1,0,1)]
        assert rm==[2*(k*k-1) for k in q] and cm==[1,1,1]
        print(q,"S-side constant",A,"cubic",cubic,"m-side G degree",G.degree(),"vertex multiplicities",rm,cm)
        for p,t in ([(5,3),(7,2)] if b==3 else [(5,4)]):
            h = specialize(terms,1,p,p*X)
            assert all(co%p==0 for co in h)
            h = h//p
            u = hensel(h,p,t)
            assert len({(1+i*p*u+j*p)%p**7 for i in (-1,0,1) for j in (-1,0,1)}) == 9
            print("shared unit chart",p,"D=p, S/p mod p",u%p,"slope",int(h.derivative()(t))%p)
        if b==3:
            s = hensel(specialize(terms,1,43,X),43,3)
            assert s%(43**2)==1078
            print("cusp chart p=43, D=43, S mod 43^2",s%(43**2))
        else:
            d = hensel(specialize(terms,1,X,11),11,3)
            assert S0(d)%11 == 0
            print("opposite-step chart p=11, S=11, D mod 11^2",d%121)
            # A 5-adic central row with partial content: D=125, S=1, m=25u².
            h = specialize(terms,25*X**2,125,1)
            power = min(v(int(co),5) for co in h if co)
            h = h//5**power
            assert power == 100 and h(2)%25 == 0 and h.derivative()(2)%5 == 3
            u = hensel(h,5,2,depth=8)
            m = 25*u*u
            K = 625-250*m-431*m*m+120*m**3
            assert u%25 == 2 and (K//625)%25 == 15 and v(K,5)==5 and v(m,5)==2
            assert all(int((u*u+j*5)%5) in (1,4) for j in (-1,0,1))
            print("partial central content: v5(D)=3, v5(K)=5, u mod 25",u%25,
                  "polynomial content valuation",power,"slope",int(h.derivative()(2))%5)
        good_centre(terms,G,a*a+c*c)
    # P0 on E_2 at m=1, over Q_13. Ord(x(5P0)) and ord(x(130P0))
    # follow from the rational function for [5] and the formal multiplication law.
    x5 = mult[5][0]
    from flint import fmpq
    h = 2*x5.num(fmpq(1,2))/x5.den(fmpq(1,2))
    assert v(int(h.p),13)-v(int(h.q),13) == -2
    print("13-adic example: x(5P0) =",h,"depth 1; depth(130P0)=2")


if __name__=="__main__":
    run()
