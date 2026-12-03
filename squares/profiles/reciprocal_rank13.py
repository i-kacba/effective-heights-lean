#!/usr/bin/env python3
"""Rank-two certificate for the reciprocal norm-13 elliptic quotient."""

from cypari2 import Pari
from elliptic_chabauty_scan import add

P=Pari()
x,y=P("x"),P("y")
f=y**6-22*y**5+235*y**4-228*y**3+39*y*y+26*y+13
NF=P.nfinit(f)
theta=P.Mod(y,f)
i=theta**5/128-3*theta**4/16+139*theta**3/64-169*theta**2/32+273*theta/128+P(9)/32
assert i*i == -1
pi=3-2*i
assert theta**3+(-11-10*i)*theta*theta+(7+4*i)*theta+pi == 0
assert pi/theta != 0
a=-1-8*i-pi/theta
b=7+4*i-pi/theta
assert all(not P.nfroots(NF,x*x-z) for z in (a,b,a*b))
print("Independent nonzero Kummer classes: P, Q, P+Q are nonsquares in the 2-division field.")

K=P.nfinit(y*y+1)
I=P.Mod(y,y*y+1)
pi=3-2*I
E=P.ellinit([0,7+4*I,0,pi*(-11-10*I),pi*pi],K)
G=[-1-8*I,16+24*I]
H=[7+4*I,-16-24*I]
assert E.ellisoncurve(G) and E.ellisoncurve(H)
assert E.ellmul(G,2)==[0,pi] and E.ellmul(H,2)==[pi,2-10*I]
assert int(E.elltors()[0])==1
print("Exact halving witnesses on the monic reciprocal model:",G,H)

missing={0,1,2}
for p in (5,17,29,37,41,53,61,73,89,97,101,109,113,137,149,157,173):
    for r in range(p):
        if r*r % p != p-1:
            continue
        ii=r
        pp=3-2*r
        c=(7+4*r,pp*(-11-10*r),pp*pp)
        A,B,C=c
        D=A*A*B*B-4*B**3-4*A**3*C-27*C*C+18*A*B*C
        if D % p == 0:
            continue
        roots={}
        for y in range(p):
            roots.setdefault(y*y%p,[]).append(y)
        pts=[None]+[(x,y) for x in range(p) for y in roots.get((x*(x*x+A*x+B)+C)%p,[])]
        double={add(Z,Z,c,p) for Z in pts}
        R=((-1-8*ii)%p,(16+24*ii)%p)
        S=((7+4*ii)%p,(-16-24*ii)%p)
        for k,Z in enumerate((R,S,add(R,S,c,p))):
            if k in missing and Z not in double:
                missing.remove(k)
                print("Independent finite group nondivisibility:",
                      ["P","Q","P+Q"][k],"prime",p,"i->",r,
                      "group/order of doubles",len(pts),len(double))
    if not missing:
        break
assert not missing
print("Rank 2 exactly by the Part 4 upper bound. The displayed subgroup is 2-saturated.")

