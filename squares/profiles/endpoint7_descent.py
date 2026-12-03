#!/usr/bin/env python3
"""Check the Gaussian factor and independent rank certificate for (1,0,7)."""

from itertools import product

from cypari2 import Pari
from sympy import I, Poly, conjugate, expand, symbols

T = symbols("T")
pi = 1+2*I
P = 1-2*I

# Standard division recurrence evaluated on y^2=x^3-x, with T=x^2.
psi3 = 3*T**2-6*T-1
psi4_over_2y = 2*(T**3-5*T**2-5*T+1)
four_y_squared = 16*T*(T-1)**2
psi5 = four_y_squared*psi4_over_2y-psi3**3
psi7 = Poly(expand(psi5*psi3**3-four_y_squared*psi4_over_2y**3), T)
A = -psi7.as_expr()
B = sum(c*T**(12-k[0]) for k, c in psi7.terms())

F1 = T-pi
F2 = P*T-1
F3 = P*(T**5+(7+6*I)*T**4-(30+40*I)*T**3+(38+4*I)*T**2+(-3+24*I)*T)-1
F4 = T**5+(-45+30*I)*T**4+(-46-72*I)*T**3+(110+20*I)*T**2+(-19-8*I)*T-pi
assert expand(A+I*B-(-1+I)*(-F1*F2*F3*F4)) == 0
assert (A.subs(T,0), B.subs(T,0)) == (1,7)
resultants = [expand(f.subs(T,pi)) for f in (F2,F3,F4)]
assert resultants == [4,1024,1024*pi]
print("Gaussian identity and linear-factor resultants:", resultants)

# Independent multiplication-map computation via PARI on the fixed elliptic curve.
pari = Pari()
E1 = pari.ellinit([-1,0])
numerator, denominator = E1.ellxn(7)
d = pari("d")
p_num = numerator.subst("x", 1/d)
p_den = denominator.subst("x", 1/d)
pa = sum(int(c)*d**(2*k[0]) for k,c in Poly(A,T).terms())
pb = sum(int(c)*d**(2*k[0]) for k,c in Poly(B,T).terms())
assert d*p_num*pb**2 == p_den*pa**2
print("Saturated ratio checked independently by PARI multiplication map")

# Exhaust the primitive classes in the 2-isogeny certificate on the dual curve.
for b1, modulus in ((2,16), (5,25), (10,16)):
    prime = 5 if b1 == 5 else 2
    squares = {n*n % modulus for n in range(modulus)}
    tested = 0
    for u,v in product(range(modulus), repeat=2):
        if u % prime == v % prime == 0:
            continue
        tested += 1
        assert (b1*u**4+20*u*u*v*v-(400//b1)*v**4) % modulus not in squares
    print("Dual descent excluded square class", b1, "modulo", modulus, "pairs", tested)

orders = []
for p in (3,7):
    points = 1+sum((y*y-x*(x*x-10*x+125)) % p == 0
                   for x,y in product(range(p), repeat=2))
    orders.append(points)
assert orders == [2,10]
curve = pari.ellinit([0,-10,0,125,0])
rank = list(curve.ellrank()[:2])
torsion = int(curve.elltors()[0])
assert rank == [0,0] and torsion == 2
print("Good reduction orders", orders, "independent PARI rank interval", rank, "torsion", torsion)

