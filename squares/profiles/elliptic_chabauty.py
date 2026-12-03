#!/usr/bin/env python3
"""Independent exact Gaussian group law and the two split-prime series."""

from fractions import Fraction


class K:
    """Gaussian rationals in the fixed basis (1,i)."""
    def __init__(self,a,b=0):
        self.a,self.b=Fraction(a),Fraction(b)

    def __add__(self,other):
        other=as_k(other)
        return K(self.a+other.a,self.b+other.b)

    __radd__=__add__

    def __neg__(self):
        return K(-self.a,-self.b)

    def __sub__(self,other):
        return self+-as_k(other)

    def __rsub__(self,other):
        return -self+other

    def __mul__(self,other):
        other=as_k(other)
        return K(self.a*other.a-self.b*other.b,self.a*other.b+self.b*other.a)

    __rmul__=__mul__

    def __truediv__(self,other):
        other=as_k(other)
        norm=other.a*other.a+other.b*other.b
        return self*K(other.a/norm,-other.b/norm)

    def __rtruediv__(self,other):
        return as_k(other)/self

    def __pow__(self,power):
        if power < 0:
            return (1/self)**(-power)
        result=K(1)
        for _ in range(power):
            result*=self
        return result

    def __eq__(self,other):
        other=as_k(other)
        return self.a==other.a and self.b==other.b

    def __repr__(self):
        return f"({self.a},{self.b})"


def as_k(a):
    return a if isinstance(a,K) else K(a)


I=K(0,1)


def add(P,Q,a):
    if P is None or Q is None:
        return Q if P is None else P
    x,y=P;X,Y=Q
    if x==X and y==-Y:
        return None
    if x==X:
        m=(3*x*x+2*a[0]*x+a[1])/(2*y)
    else:
        m=(Y-y)/(X-x)
    u=m*m-a[0]-x-X
    return u,m*(x-u)-y


def mul(P,k,a):
    if k < 0:
        return mul((P[0],-P[1]),-k,a)
    Q=None
    for bit in bin(k)[2:]:
        Q=add(Q,Q,a)
        if bit=="1":
            Q=add(Q,P,a)
    return Q


def root_i(p,prec,sgn):
    r=next(x for x in range(p) if x*x%p==p-1)
    if sgn<0:
        r=p-r
    q=p
    for j in range(1,prec):
        r += q*(-((r*r+1)//q)*pow(2*r,-1,p)%p)
        q*=p
    return r


def residue(z,p,prec,sgn):
    z=as_k(z)
    r=root_i(p,prec,sgn)
    v=z.a+r*z.b
    return v.numerator*pow(v.denominator,-1,p**prec)%p**prec


def models():
    pi=3-2*I
    E=(pi*(-11-10*I),pi*pi*(7+4*I),pi**4)
    G=(K(0),pi*pi)
    def T13(P):
        return P[0]/pi if P is not None else "inf"
    yield 13,E,G,None,5,T13
    rho=1+4*I
    E=(I*rho*rho,-I*rho**3,K(0))
    G=(4*I,-2+8*I)
    tors=(K(0),K(0))
    def T17(P):
        if P is None:
            return K(0)
        x,y=P
        s=-2+4*I+16*x/rho**2
        q=64*y/rho**3
        a,b,c,d=(1/rho,(12-20*I)/rho,(-10+28*I)/rho,(-20-12*I)/rho)
        if s*s-4*a != 0:
            return (2*q+d*s+2*b)/(s*s-4*a)
        if d*s+2*b-2*q != 0:
            return (d*d-4*s-4*c)/(d*s+2*b-2*q)
        return "inf"
    Q=add(tors,mul(G,-1,E),E)
    s=-2+4*I+16*Q[0]/rho**2
    q=64*Q[1]/rho**3
    assert (s,q)==(-6-12*I,-32-8*I) and T17(Q)==0
    yield 17,E,G,tors,4,T17


def main():
    for name,E,G,tors,M,T in models():
        H=mul(G,M,E)
        z25=[residue(-H[0]/H[1],5,2,s) for s in (1,-1)]
        assert all(z%5 == 0 for z in z25)
        h=[z//5 for z in z25]
        assert any(h)
        if name==13:
            pi=3-2*I
            lin=(residue(2*G[1]/pi,5,1,1)*h[0]-
                 residue(2*G[1]/pi,5,1,-1)*h[1])%5
            quad=(residue(pi,5,1,1)*h[0]**2-residue(pi,5,1,-1)*h[1]**2)%5
            assert lin and quad
            cases=[(None,2,quad),(G,1,lin),(mul(G,-1,E),1,-lin%5)]
        else:
            c=-(1+4*I)/2
            lin=(residue(c,5,1,1)*h[0]-residue(c,5,1,-1)*h[1])%5
            assert lin
            cases=[(None,1,lin),(add(tors,mul(G,-1,E),E),1,-lin%5)]
        print(name,"p=5 M=",M,"formal depths from z/p:",h)
        for Q,e,c in cases:
            # Divide difference by p^e. At the pole use 1/T.
            for k in (1,2):
                W=T(add(Q,mul(H,k,E),E))
                P=1/W if e==2 else W
                D=(residue(P,5,e+1,1)-residue(P,5,e+1,-1)) % 5**(e+1)
                assert D%5**e==0 and D//5**e==c*k**e%5
            print("  residue chart exponent / coefficient:",e,c,"confirmed at k=1,2")

    f13 = (3-2*I,7+4*I,-11-10*I,K(1))
    f17 = (1+4*I,-20-12*I,-10+28*I,12-20*I,K(1))
    for q,p,coeffs in ((13,17,f13),(13,29,f13),(17,13,f17)):
        def evaluate(T):
            out=K(0)
            for c in reversed(coeffs):
                out=out*T+c
            return out
        images = [r for r in range(p) if r*r % p == p-1]
        assert len(images)==2
        for r in images:
            values = [evaluate(d*d) for d in range(p)]
            assert all((u.a+r*u.b) % p for u in values)
        print("norm",q,"factor after T=d^2 has no residue root at",p)

    assert sum(f13) == (2-2*I)**2 and sum(f17) == (4*I)**2
    print("Both reciprocal curves have T=1, which fails the base square condition")

if __name__=="__main__":
    main()

