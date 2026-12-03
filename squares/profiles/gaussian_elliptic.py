#!/usr/bin/env python3
"""Genus-one quotients from the norm-13 and norm-17 Gaussian factors."""

from itertools import product

from cypari2 import Pari

from adjacent_factor import coordinates

PARI = Pari()
x,y = PARI("x"),PARI("y")
I = PARI.Mod(y,y*y+1)
NF = PARI.nfinit(y*y+1)
pi = 3-2*I
rho = 1+4*I

f13 = x**3+(-11-10*I)*x**2+(7+4*I)*x+pi
f17 = x**4+(12-20*I)*x**3+(-10+28*I)*x**2+(-20-12*I)*x+rho


def reverse(f):
    m = int(f.poldegree())
    return sum(f.polcoef(k)*x**(m-k) for k in range(m+1))


def cubic_quotient(f,k):
    # y^2 = a*T^3 + b*T^2 + c*T + 1.
    a,b,c = (f.polcoef(j)/k for j in (3,2,1))
    return [0,b,0,a*c,a*a], [0,a]


def quartic_quotient(f,k):
    # Model obtained using u=(2(y+1)+d*T)/T^2 with +1 as origin.
    a,b,c,d = (f.polcoef(j)/k for j in (4,3,2,1))
    u = (d*d-4*c)/4
    return [0,c,0,b*d-4*a,b*b+a*d*d-4*a*c], [u,-(d*u+2*b)/2]


def count_order(coeffs,p,r):
    values = []
    for c in coeffs:
        z = PARI(c).lift()
        real,imag = (z.polcoef(j) for j in (0,1))
        if int(real.denominator()) % p == 0 or int(imag.denominator()) % p == 0:
            return None
        value = real+r*imag
        values.append(int(value.numerator())*pow(int(value.denominator()),-1,p) % p)
    a2,a4,a6 = values[1],values[3],values[4]
    disc = a2*a2*a4*a4-4*a4**3-4*a2**3*a6-27*a6*a6+18*a2*a4*a6
    if disc % p == 0:
        return None
    square_counts = [0]*p
    for j in range(p):
        square_counts[j*j % p] += 1
    return 1+sum(square_counts[(j**3+a2*j*j+a4*j+a6)%p] for j in range(p))


def check_curve(name, model, expected):
    coeffs,point = model
    E = PARI.ellinit(coeffs,NF)
    assert E.ellisoncurve(point) and E.ellorder(point) == 0
    assert int(E.elltors()[0]) == expected
    from math import gcd,isqrt
    upper_bound = 0
    witnesses = []
    for p in (5,13,17,29,37,41,53,61,73,89,97,101,109,113):
        for r in range(p):
            if (r*r+1) % p:
                continue
            try:
                order = count_order(coeffs,p,r)
            except ValueError:
                continue
            if order is None:
                continue
            # At the unramified split place with p>=5, rational torsion
            # injects in good reduction, including p-power torsion.
            upper_bound = gcd(upper_bound,order)
            witnesses.append((p,r,order))
            if upper_bound == expected:
                break
        if upper_bound == expected:
            break
    if upper_bound != expected:
        # A point of order four above the unique two-torsion point on
        # y²=x(x²+A*x+B) would have x²=B. The two quartic Jacobians
        # have translated/scaled B=-i*rho^j, j=1 or 3.
        assert expected == 2 and upper_bound == 4
        coefficients, multiplicities = PARI.nffactor(y*y+1,x**3+coeffs[1]*x*x+coeffs[3]*x+coeffs[4])
        linear = [g for g in coefficients if g.poldegree() == 1]
        assert len(linear) == 1
        root = -linear[0].polcoef(0)
        B = 3*root*root+2*coeffs[1]*root+coeffs[3]
        assert PARI.nffactor(y*y+1,x*x-B)[0][0].poldegree() == 2
    assert int(E.ellisoncurve(point))
    assert str(E.ellmul(point,upper_bound)) != "[0]"
    print(name, "torsion",expected,"non-torsion point",point,
          "independent good-reduction orders",witnesses)


def dyadic_check():
    modulus = 32
    def add(a,b):
        return ((a[0]+b[0])%modulus,(a[1]+b[1])%modulus)
    def mul(a,b):
        return ((a[0]*b[0]-a[1]*b[1])%modulus,(a[0]*b[1]+a[1]*b[0])%modulus)
    def scale(a,k):
        return tuple(c*k % modulus for c in a)
    i = (0,1)
    rho = (1,4)
    A = scale(mul(i,mul(rho,rho)),-2)
    B = mul(i,mul(rho,mul(rho,rho)))
    residues = list(product(range(modulus),repeat=2))
    squares = {mul(z,z) for z in residues}
    for t in residues:
        t2 = mul(t,t)
        t4 = mul(t2,t2)
        assert add(add(mul(i,t4),mul(A,t2)),B) not in squares
        assert add(add(mul(B,t4),mul(A,t2)),i) not in squares

    # Independent residue reconstruction via PARI's Z[i] arithmetic.
    def key(z):
        f = PARI(z).lift()
        return tuple(int(f.polcoef(j)) % modulus for j in (0,1))
    Z = [a+b*I for a,b in residues]
    sq = {key(t*t) for t in Z}
    assert sq == squares
    A = -2*I*(1+4*I)**2
    B = I*(1+4*I)**3
    assert all(key(I*t**4+A*t*t+B) not in sq and key(B*t**4+A*t*t+I) not in sq for t in Z)
    print("Both independent dyadic replays reject the dual i-class modulo 32")


def rank_bound_13():
    absolute = (x**6-22*x**5+235*x**4-228*x**3+39*x*x+26*x+13)
    field = PARI.bnfinit(absolute,1)
    assert field.bnfcertify() and field.bnf_get_no() == 1
    assert len(field.bnf_get_fu()) == 2 and field.bnf_get_tu()[0] == 4
    assert sorted((int(q[2]),int(q[3])) for q in field.idealprimedec(2)) == [(2,3)]
    assert sorted((int(q[2]),int(q[3])) for q in field.idealprimedec(13)) == [(1,3),(3,1)]
    for data in (cubic_quotient(f13,pi),cubic_quotient(reverse(f13),1)):
        coeffs,_ = data
        disc = PARI.ellinit(coeffs,NF).disc()
        norm = disc.norm()
        for n in (norm.numerator(),norm.denominator()):
            absolute_value = abs(int(n))
            for p in (2,13):
                while absolute_value % p == 0:
                    absolute_value //= p
            assert absolute_value == 1
    print("Norm-13 curves: rank at most two by the norm-square unit bound")


def main():
    for prime,F in ((13,f13),(17,f17)):
        poly = PARI.Polrev([int(c) for c in coordinates(prime,0)[1].coeffs()],x)
        assert poly % F == 0 and poly % F.conj() == 0
    check_curve("norm 13 direct",cubic_quotient(f13,pi),1)
    check_curve("norm 13 reciprocal",cubic_quotient(reverse(f13),1),1)
    rank_bound_13()
    check_curve("norm 17 direct",quartic_quotient(f17,rho),2)
    check_curve("norm 17 reciprocal",quartic_quotient(reverse(f17),1),2)

    for k,j,u,w in ((1,1,I,2-I),(2,3,2,4+I)):
        A,B = I*rho**k,-I*rho**j
        assert w*w == I*u**4+A*u*u+B/I
        if k == 1:
            # On the dual, u=v=1 gives W=2 in class i.
            assert I-2*A+(A*A-4*B)/I == 4
    dyadic_check()
    print("Norm-17 direct rank 1 and reciprocal rank 2 by the 2-isogeny formula")


if __name__ == "__main__":
    main()

