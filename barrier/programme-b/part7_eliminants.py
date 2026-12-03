"""One-parameter certificates for three full-word determinant-six arrays.

Run with cypari2 and SymPy. The independent SymPy check works in rational
function fields. PARI uses its elliptic curve law and a separate group-law
coordinate chart. The final modular gcd checks are over the full polynomial.
"""
from cypari2 import Pari
from sympy import Poly, QQ, symbols


def sympy_numerators():
    x = symbols("x")
    F = QQ.frac_field(x)
    s = F.gens[0]
    def prepare(P,Q):
        a,b=P
        c,d=Q
        m=3*a*a/(2*b) if P==Q else (b-d)/(a-c)
        z=m*m-a-c
        return z,m*(a-z)-b
    def triple(y,b):
        return y*(y*y-9*b)*(y**6+225*b*y**4-405*b*b*y*y+243*b**3)/(27*(y*y-b)*(y*y+3*b)**3)
    r=(s,F.one/2)
    j=(s*s,s**3-F.one/2)
    b=F.one/4-s**3
    d=prepare(j,(r[0],-r[1]))
    h=prepare(d,d)
    l=prepare(prepare(r,r),j)
    y=(h[1]*j[1]+b)/(h[1]+j[1])
    first=triple(y,b)-l[1]

    v=prepare(r,(j[0],-j[1]))
    two_v=prepare(v,v)
    three_v=prepare(two_v,v)
    a=prepare(three_v,(r[0],-r[1]))
    six_v=prepare(three_v,three_v)
    c=prepare((a[0],-a[1]),two_v)
    ya,yb,yc=a[1],six_v[1],c[1]
    third=ya*yb+ya*yc+yb*yc+b

    # Here s=y(V)/K, and coordinates are (x(nV)/x(V),y(nV)/K).
    u=s*s-1
    def chord(P,Q):
        a,b=P
        c,d=Q
        slope=3*u*a*a/(2*b) if P==Q else (b-d)/(a-c)
        z=slope*slope/u-a-c
        return z,slope*(a-z)-b
    one=(F.one,s)
    two=chord(one,one)
    three=chord(two,one)
    five=chord(three,two)
    six=chord(three,three)
    def f(y):
        return (y+1)/(y-1)
    w2=1/(f(s)*f(five[1]))
    w5=w2/f(six[1])
    a,b,c=f(w2),three[1],-f(w5)
    e1,e2,e3=a+b+c,a*b+a*c+b*c,a*b*c
    second=27*(e3+e1)**2-e2*(e2+9)**2
    return [Poly(z.numer.as_expr(),x,domain=QQ).monic() for z in (first,second,third)]


def replay():
    g=Pari(48_000_000)
    def gp(code):
        return g(code)
    gp("B=1/4-x^3; E=ellinit([0,B]); R=[x,1/2]; J=[x^2,x^3-1/2]")
    gp("H=ellmul(E,ellsub(E,J,R),2); L=elladd(E,ellmul(E,R,2),J)")
    gp("Y=(H[2]*J[2]+B)/(H[2]+J[2])")
    gp("trip(y,b)=y*(y^2-9*b)*(y^6+225*b*y^4-405*b^2*y^2+243*b^3)/(27*(y^2-b)*(y^2+3*b)^3)")
    first=gp("numerator(trip(Y,B)-L[2])")
    gp("V=ellsub(E,R,J); A=ellsub(E,ellmul(E,V,3),R); S=ellmul(E,V,6); T=ellsub(E,ellmul(E,V,2),A)")
    third=gp("numerator(A[2]*S[2]+A[2]*T[2]+S[2]*T[2]+B)")
    # Alternative normalization: scale coordinates by x(V) to get the
    # rational-function point (v,v*x), v=x²-1, on constant term v².
    gp("v=x^2-1; M=ellinit([0,v^2]); V=[v,v*x]; w(n)=(ellmul(M,V,n)[2]+v)/(ellmul(M,V,n)[2]-v)")
    gp("iv(z)=(z+1)/(z-1)")
    gp("u=1/(w(1)*w(5)); a=iv(u); b=ellmul(M,V,3)[2]/v; c=-iv(u/w(6))")
    second=gp("numerator(27*(a*b*c+a+b+c)^2-(a*b+a*c+b*c)*(a*b+a*c+b*c+9)^2)")
    x = symbols("x")
    for poly,expected,degrees,power in zip((first,second,third),sympy_numerators(),
                                           ([1,1,3,62,128],[78,186],[62,128]),(1,2,1)):
        vector=[int(c) for c in poly.Vec()]
        other=Poly.from_list(vector,x,domain=QQ)
        assert other.monic()==expected
        fac=poly.factor()
        assert sorted(f.poldegree() for f in fac[0])==degrees
        assert all(e==1 for e in fac[1])
        if 1 in degrees:
            linear=Poly((x-1)*(2*x-1),x,domain=QQ)
            other=other.exquo(linear)
        primitive=other.clear_denoms()[1].primitive()[1]
        for p in (5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97):
            if primitive.LC()%p==0:
                continue
            red=primitive.set_modulus(p)
            base=Poly(x,x,modulus=p)
            acc=Poly(1,x,modulus=p)
            t=p**power
            while t:
                if t%2:
                    acc=(acc*base)%red
                base=(base*base)%red
                t//=2
            if (acc-Poly(x,x,modulus=p)).gcd(red).degree()==0:
                break
        else:
            raise AssertionError('no modular certificate')
        print('degree',poly.poldegree(),'factor degrees',degrees,'independent gcd prime',p)
    assert gp("ellsub(ellinit([0,8]),[1,-3],[2,4])")==g([-2,0])


if __name__=="__main__":
    replay()
