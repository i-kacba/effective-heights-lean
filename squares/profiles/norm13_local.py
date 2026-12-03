#!/usr/bin/env python3
"""A dyadic check for the norm-13 cubic 2-descent unit classes."""

from itertools import product

from gaussian_elliptic import PARI,I,x,y,f13,pi

# L/K is unramified cubic here. Divide the centred Weber root by 4
# to obtain an integral generator with irreducible reduction.
s = (11+10*I)/3
f = f13.subst("x",s+4*x)/64
eta = PARI.Mod(x,f)
theta = s+4*eta
s_recip = -(7+4*I)/(3*pi)
eta_recip = (1/theta-s_recip)/4

absolute = x**6-22*x**5+235*x**4-228*x**3+39*x*x+26*x+13
field = PARI.bnfinit(absolute,1)

M = 8


def gaussian(z):
    z = PARI(z).lift()
    parts = [z.polcoef(j) for j in (0,1)]
    return tuple(int(q.numerator())*pow(int(q.denominator()),-1,M) % M for q in parts)


def coeffs(z):
    q = PARI(z).lift()
    # PARI may lift just the Gaussian coefficient when there is no x.
    return tuple(gaussian(q.polcoef(j,"x")) for j in range(3))


def ga(a,b):
    return ((a[0]+b[0])%M,(a[1]+b[1])%M)


def gm(a,b):
    return ((a[0]*b[0]-a[1]*b[1])%M,(a[0]*b[1]+a[1]*b[0])%M)


R = [gaussian(-f.polcoef(j)) for j in range(3)]


def mul(a,b):
    v = [(0,0)]*5
    for j in range(3):
        for k in range(3):
            v[j+k] = ga(v[j+k],gm(a[j],b[k]))
    for k in (4,3):
        for j in range(3):
            v[k-3+j] = ga(v[k-3+j],gm(v[k],R[j]))
    return tuple(v[:3])


def horner(q,u):
    v = 0
    for j in range(int(q.poldegree()),-1,-1):
        v = v*u+q.polcoef(j)
    return v


def main():
    # Irreducible cubic reduction over F2 at the ramified prime of K.
    coeff_2 = [sum(gaussian(f.polcoef(j)))%2 for j in range(4)]
    assert coeff_2[0] == 1 and sum(coeff_2)%2 == 1
    assert len(field.bnf_get_fu()) == 2 and field.bnf_get_no() == 1
    units = []
    for u in field.bnf_get_fu():
        a = horner(u.lift(),theta)
        norm = PARI.polresultant(f,a.lift())
        assert norm in (1,-1,I,-I)
        if norm in (I,-I):
            a *= I
        units.append(a)
    A,B = units
    reps = [1,A,B,A*B]

    gaussians = list(product(range(M),repeat=2))
    squares = {mul(z,z) for z in product(gaussians,repeat=3)}
    zeta = 1+I
    for label,local_eta,scale in (("direct",eta,1/pi),("reciprocal",eta_recip,pi)):
        assert any(sum(c)%2 for c in coeffs(local_eta)[1:])
        # When v_lambda(T-s)<4 it must be even. Valuations <=-2 all
        # give the same residues modulo lambda^6 = (8).
        candidates = set()
        for exponent,multiplier in ((-2,0),(0,4),(2,4/zeta**2),(4,1)):
            for a,b in gaussians:
                if exponent != 4 and (a+b) % 2 == 0:
                    continue
                q = scale*(a+b*I-multiplier*local_eta)
                candidates.add(coeffs(q))
        passing = [j for j,unit in enumerate(reps) if any(
                    mul(q,coeffs(1/unit)) in squares for q in candidates)]
        assert passing == ([0,2] if label == "direct" else [0,1,2,3])
        print(label,"residue candidates",len(candidates),"unit class indices",passing)


if __name__ == "__main__":
    main()

