"""Finite-field factor-degree certificates for the three column factors at q=29."""
from functools import cache
from flint import fmpz_poly, nmod_poly

Q = 29
x = fmpz_poly([0,1])
k = 16*(x**3-x)**2


@cache
def psi(n):
    if n <= 4:
        return (0*x,1+0*x,1+0*x,3*x**4-6*x*x-1,2*(x**6-5*x**4-5*x*x+1))[n]
    m = n//2
    if n % 2:
        u,v = psi(m+2)*psi(m)**3, psi(m-1)*psi(m+1)**3
        return k*u-v if m % 2 == 0 else u-k*v
    return psi(m)*(psi(m+2)*psi(m-1)**2-psi(m-2)*psi(m+1)**2)


def columns():
    w = psi(Q)
    s = (Q*Q-1)//2
    assert w.degree() == s and int(w[0]) == 1
    B = fmpz_poly(list(reversed(w.coeffs())))
    A = fmpz_poly([w[2*i] for i in range(s//2+1)])
    D = fmpz_poly([B[2*i] for i in range(s//2+1)])
    lo, hi = 1-x, 1+x
    out = fmpz_poly([w[s]])
    power = fmpz_poly([1])
    for degree in reversed(range(s)):
        power *= lo
        out = out*hi+w[degree]*power
    den = int(w(1))
    out, rem = divmod(out, fmpz_poly([den]))
    assert rem == 0 and out[0] == 1
    return (A,D), (out,B)


def mod(poly,p):
    return nmod_poly([int(c) % p for c in poly.coeffs()],p)


FACTOR_DEGREES = (
    ((17,6,[7,203]),(17,-6,[1,12,22,75,100])),
    ((17,6,[5,6,11,16,18,364]),(17,-6,[6,7,10,19,41,61,84,192]),
     (41,17,[11,17,33,359]),(41,-17,[1,1,7,18,22,38,115,218]))
)
CHARACTERS = (
    ((41,17,8,81),(41,17,33,26),(41,-17,11,66),(73,32,12,91),
     (137,-31,22,87),(137,-31,115,59),(31,8,3,37)),
    ((41,-17,4,125),(73,32,69,61),(73,-32,56,84),(89,25,86,24),(113,51,104,77))
)


@cache
def multiplication_map():
    """Coefficients after reversing the exact PARI map x([q]R) over Q."""
    from cypari2 import Pari
    pari = Pari()
    curve = pari.ellinit([-1,0])
    num, den = curve.ellxn(Q)
    # x(qR) in physical coordinates is d R_q(1/d).
    def reverse(poly,degree):
        return [int(poly.polcoef(i)) for i in reversed(range(degree+1))]
    return reverse(num,Q*Q), reverse(den,Q*Q-1)


@cache
def independent(p):
    """Recover the uniquely normalized column forms over F_p[d] from the map."""
    num, den = multiplication_map()
    F = nmod_poly([c % p for c in num],p)
    G = nmod_poly([c % p for c in den],p)
    d=nmod_poly([0,1],p)
    B=G.sqrt()
    if int(B(0))!=Q%p:
        B=-B
    assert B*B==G and int(B(0))==Q%p
    A=[]
    for h in (-1,0,1):
        sq,rem=divmod(F-h*d*G,1-h*d)
        assert not rem
        w=sq.sqrt()
        if int(w(0))!=1:
            w=-w
        assert w*w==sq and int(w(0))==1
        A.append(w)
    return A,B


def degree_check(f,degrees):
    """Use gcd with X^(p^i)-X independently of polynomial factorization."""
    p=f.modulus()
    X=nmod_poly([0,1],p)
    y=X
    assert f.gcd(f.derivative()).degree()==0 and sum(degrees)==f.degree()
    assert sorted(g.degree() for g,n in f.factor()[1])==sorted(degrees)
    # At every i in the proposed list, gcd gives the sum of *all* factor
    # degrees dividing i. Check all smaller i too to exclude extra divisors.
    for i in range(1,max(degrees)+1):
        y=y.pow_mod(p,f)
        assert (y-X).gcd(f).degree()==sum(n for n in degrees if i%n==0)


def verify():
    (A,B),(C,Db)=columns()
    for h,forms in enumerate(((A,B),(C,Db))):
        n=forms[0].degree()
        possible=set(range(n+1))
        for p,t,degrees in FACTOR_DEGREES[h]:
            assert p % 8 == 1 and t*t%p==2
            f=mod(forms[0],p)+t*mod(forms[1],p)
            a,b=independent(p)
            d=nmod_poly([0,1],p)
            assert (f(d*d) if h==0 else f)==a[1+h]+t*b
            degree_check(f,degrees)
            sums={0}
            for k in degrees:
                sums |= {i+k for i in sums}
            possible &= sums
        assert possible=={0,n}
        print("Irreducible over Q(zeta_8), degree",n)
    f=mod(A,17)-6*mod(B,17)
    assert not f(3) and f.derivative()(3) and pow(3,8,17)==16
    a,b=independent(17)
    d=nmod_poly([0,1],17)
    branch=[1-d,1+d]+[v+s*6*b for v in a for s in (1,-1)]
    integral=[mod(C,17)(-d),mod(A,17)(d*d),mod(C,17)]
    assert integral==a and mod(Db,17)==b
    assert [v.degree() for v in branch]==[1,1]+[420]*6
    for j,v in enumerate(branch):
        assert v.gcd(v.derivative()).degree()==0
        assert all(v.gcd(w).degree()==0 for w in branch[:j])
    for h,rows in enumerate(CHARACTERS):
        null=set(range(128))
        for p,t,d,mask in rows:
            a,b=independent(p)
            f=a[h+1]+t*b
            assert not f(d) and f.derivative()(d) and t*t%p==2
            vals=[1-d,1+d]
            for j in (-1,0,1):
                for sign in (1,-1):
                    if (j,sign)!=(h,1):
                        vals.append((int(a[j+1](d))+sign*t*int(b(d)))*pow(1+sign*t,-1,p))
            assert all(v%p for v in vals)
            direct=sum(1<<i for i,v in enumerate(vals) if pow(v%p,(p-1)//2,p)==p-1)
            assert direct==mask
            # Recompute the same signs with the characteristic-zero forms.
            numerators=[int(C(-d)),int(A(d*d)),int(C(d))]
            v2=[1-d,1+d]+[(numerators[j+1]+sg*t*int(Db(d)))*pow(1+sg*t,-1,p)
                           for j in (-1,0,1) for sg in (1,-1) if (j,sg)!=(h,1)]
            squares={k*k%p for k in range(p)}
            assert mask==sum(1<<i for i,v in enumerate(v2) if v%p not in squares)
            if p==31:
                assert null=={0,111}  # over K(i), before the inert Gaussian place
            null={i for i in null if (i & mask).bit_count()%2==0}
        assert null==({0} if h==0 else {0,2,60,62})
        print("Remaining character relations over K, column",h,sorted(null))
    H=mod(2*B*B-A*A,3)
    assert H.degree()==420 and H.gcd(H.derivative()).degree()==0
    a,b=independent(3)
    d=nmod_poly([0,1],3)
    assert H(d*d)==2*b*b-a[1]*a[1]
    pi_relation=x*x-2
    assert ((7-2*x)**2*(1+x)-(1+29*x)) % pi_relation==0
    assert (A(0),B(0),C(0),Db(0))==(1,29,1,29)
    assert 2*B(0)**2-A(0)**2==41**2
    print("q=29 middle quotient has good reduction at 3; Y(0)=+/-41")


if __name__=="__main__":
    verify()
