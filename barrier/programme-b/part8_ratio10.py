"""Exact class-68 certificates for the ordinary 10:1 rectangle."""
from fractions import Fraction
from itertools import permutations, product
from math import gcd

from cypari2 import Pari
from part7_checks import add, multiple


def residue(value, p):
    value = Fraction(value)
    return value.numerator * pow(value.denominator, -1, p) % p


def check_limit():
    p, e, c, b = 401, -1124, 22, 8992
    H = c * (1 + b) + e
    D = H**2 - 4 * (c + 1) * c * b
    assert H == 196722 and D == 38681345476
    assert (16 * D - 17 * (-2)**6) % p == 0
    assert Fraction((1-e)*b, b-e) == 10**3
    assert residue(Fraction(-(1-e)*e, (b-e)**2), p)
    scale = pow(-2, -3, p)
    raw = {}
    for a, v in product((1,b), (0,e)):
        raw[(1,b).index(a),(0,e).index(v)] = 4 * Fraction(
            2*(c+1)*a*v - H*(a+v) + 2*c*b, a-v)
    for i, a in enumerate((1,b)):
        raw[i,2] = 4*(H-2*(c+1)*a)
    for j, v in enumerate((0,e)):
        raw[2,j] = 4*(2*(c+1)*v-H)
    ys = {ij: residue(y,p)*scale % p for ij,y in raw.items()}
    assert [ys[i,j] for i,j in sorted(ys)] == [386,307,308,94,15,185,116,304]
    A, B = (-2%p,3), (4,9)
    G = multiple(72,A,p)
    assert G == (78,97) and multiple(67,G,p) is None
    logs = {multiple(i,G,p): i for i in range(67)}
    assert len(logs) == 67 and multiple(72,B,p) in logs
    R = add(multiple(16,A,p),multiple(8,B,p),p)
    assert R == (93,230) and R in logs
    pts = {ij: (pow((y*y-17)%p,pow(3,-1,p-1),p),y) for ij,y in ys.items()}
    assert all(x and (x,y) in logs for x,y in pts.values())
    assert len(set(ys.values())) == 8
    for i in (0,1):
        assert add(pts[0,i],pts[1,1-i],p) is None
    assert pts[0,0][0] == 10*pts[0,1][0]%p
    # Rebuild the moving ordinates from opposite arms on every transversal.
    t = p**3
    grid = [[pi-cj for cj in (0,e*t,-1)] for pi in (t,b*t,c)]
    assert len({m for row in grid for m in row}) == 9
    for perm in permutations(range(3)):
        u = [grid[(i+1)%3][perm[(i+2)%3]] * grid[(i+2)%3][perm[(i+1)%3]]
             for i in range(3)]
        for i,j in enumerate(perm):
            Y = 4*(2*u[i]-sum(u))
            if (i,j) == (2,2):
                assert Y%p
            else:
                assert Y%t == 0 and Y//t*scale % p == ys[i,j]
    # Direct formal-depth check on a characteristic-zero point.
    gp = Pari()
    curve = gp.ellinit([0,17])
    X,Y = gp.ellmul(curve,[-2,3],402)
    assert gp.valuation(-X/Y,401) == 1
    print('401-adic log matrix', [logs[pts[ij]] if ij in pts else 0
                                  for ij in product(range(3),repeat=2)])


def check_sieve_cosets():
    # Order of the image of 72A, row-zero multiplier, and remaining two rows.
    cases = (
        (1152921504606848023, 128102389311343951, 1,
         (1079552854644028492,163071829732381094),
         (565070879053562319,772457617056444830)),
        (2305843009213695023, 96076792050570626, 14,
         (1481236367104384872,1516917785278169995),
         (524852254700374138,1970105456427034265)),
    )
    gp = Pari()
    h1,h2 = [case[1] for case in cases]
    assert gcd(h1,h2) == gcd(h1*h2,67*401) == 1
    for index,(p,h,i,Y,Z) in enumerate(cases):
        assert gp.isprime(p)
        curve = gp.ellinit([0,17],p)
        A,B = (-2%p,3),(4,9)
        R = add(multiple(16,A,p),multiple(8,B,p),p)
        G = multiple(72,A,p)
        X = multiple(i,G,p)
        cardinal = int(gp.ellcard(curve))
        assert gp.ellorder(curve,list(G)) == h
        assert multiple(h,G,p) is None
        for ell in gp.factorint(h)[0]:
            assert multiple(h//int(ell),G,p) is not None
        if index == 0:
            assert cardinal == 9*h and gcd(h,9) == 1
        else:
            assert cardinal == 24*h and gp.ellorder(curve,list(A)) == cardinal
        # The h-torsion is exactly <G> in this finite group, by the tests above.
        Xh = X
        Yh = add(Y,R,p)
        Zh = add(Z,(R[0],-R[1]%p),p)
        assert all(multiple(h,T,p) is None for T in (Xh,Yh,Zh))
        assert all(x and (y*y-x**3-17)%p == 0 for x,y in (X,Y,Z))
        x,y,z = [T[1] for T in (X,Y,Z)]
        assert (x*y+y*z+z*x+17)%p == 0
        D = add(X,Y,p)
        assert D is not None and multiple(3,D,p) is None
        assert gp.ellmul(curve,gp.elladd(curve,list(X),list(Y)),9) == gp('[0]')
        K = gp.sqrt(gp.Mod(17,p)) if gp.kronecker(17,p)==1 else None
        if K is not None:
            cayley = (x+K)/(x-K) * (y+K)/(y-K) * (z+K)/(z-K)
            assert cayley == 1
        print('sieve prime, image order, finite row ordinates:',p,h,(x,y,z))


if __name__ == '__main__':
    check_limit()
    check_sieve_cosets()
