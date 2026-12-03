"""Polynomial certificates for the conic and the line relations."""
from sympy import expand, symbols

a,b,c,r,s,t = symbols("a b c r s t")

def D(a,b,c):
    return (a**3-b**3-c**3)**2-4*b**3*c**3

def check(identity):
    assert expand(identity) == 0, identity

T = a*a+a*b+b*b
W = T*T-c**3*(a+b)
U = a*b
La,Lb,Lc = (u**3-v**3-w**3 for u,v,w in [(a,b,c),(b,c,a),(c,a,b)])
check(La**2-D(a,b,c)-4*b**3*c**3)
check(La*Lb+La*Lc+Lb*Lc+D(a,b,c))
check(La+Lc+2*b**3)
check((b-a)*T-(b**3-a**3))
check(W-U*c*c-(T-c*(a+b))*(T+c*(a+b)+c*c))
check(c*b*b+T*(a-c)-a*(T-c*(a+b)))
q = r*r+r*s+s*s
check(D(r*(r+s),s*(r+s),q)+(r*s)**3*q*q*(4*r*r+7*r*s+4*s*s))
check((T-c*c+U).subs(c,a+b))
check((Lc-3*U*c).subs(c,a+b))
check((W-U*U+2*U*c*c).subs(c,a+b))
check((-2*T*(b*c**3-W)-c**3*La-2*U*(U*c*c-W)+c**3*Lc).subs(c,a+b))
check(D(a,b,a+b)-a*a*b*b*(9*a*a+14*a*b+9*b*b))
check(t*(t-8)**3+256*(t+1)**3-(t+4)*(t**3+228*t*t+48*t+64))
print("13 polynomial identities passed")
