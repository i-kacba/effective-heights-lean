"""Integral Bezout bounds for the common factors of the two saturated evaluations."""
from functools import cache
from itertools import product
from math import gcd, lcm
from flint import fmpz_poly, nmod_poly
from cypari2 import Pari

x = fmpz_poly([0, 1])
pari = Pari()


@cache
def forms(n):
    p3 = 3*x**4-6*x*x-1
    p5 = 32*(x**3-x)**2*(x**6-5*x**4-5*x*x+1)-p3**3
    den = {3:p3, 5:p5}[n]
    output = {None:den}
    for h in (-1, 0, 1):
        linear = x-h
        numerator = h*linear+3*h*h-1
        translated = sum(den[j]*numerator**j*linear**(den.degree()-j)
                         for j in range(den.degree()+1))
        value, remainder = divmod(translated, fmpz_poly([den(h)]))
        assert not remainder and value.leading_coefficient()==1
        output[h] = value
    return output


def bezout(A, B):
    """Clear the unique bounded-degree rational Bezout identity."""
    from flint import fmpq_poly
    d,u,v = fmpq_poly(A).xgcd(fmpq_poly(B))
    assert d==1
    k = lcm(int(u.denom()), int(v.denom()))
    assert (u*k).numer()*A+(v*k).numer()*B==k
    # Independent Sylvester matrix determinant in PARI, resultant in FLINT.
    a = pari.Polrev(list(map(int,A.coeffs())))
    b = pari.Polrev(list(map(int,B.coeffs())))
    res = int(A.resultant(B))
    assert res == int(pari.polresultant(a,b)) and res%k==0
    return k


@cache
def factors(n):
    P,E = pari.factor(n)
    pairs = [(int(p),int(e)) for p,e in zip(P,E)]
    check=1
    for p,e in pairs:
        assert pari.isprime(p)
        check *= p**e
    assert check==n
    return pairs


def mod_roots(f,p):
    return [int(z) for z in pari.polrootsmod(pari.Polrev(list(map(int,f.coeffs()))),p)]


@cache
def independent_forms(n,p):
    """Obtain the shifted forms as polynomial square roots of PARI's x map."""
    E=pari.ellinit([-1,0])
    N,B2=E.ellxn(n)
    X=nmod_poly([0,1],p)
    def reduce(f):
        return nmod_poly([int(f.polcoef(i))%p for i in range(f.poldegree()+1)],p)
    N,B2=reduce(N),reduce(B2)
    outputs={None:B2.sqrt()}
    for h in (-1,0,1):
        square,rem=divmod(N-h*B2,X-h)
        assert not rem
        outputs[h]=square.sqrt()
    return outputs


def independent_candidates(a,b,target,H,p):
    """Common linear roots cut by Euler conditions in the residue polynomial ring."""
    A=independent_forms(a,p)[target]
    B=independent_forms(b,p)[target]
    X=nmod_poly([0,1],p)
    f=A.gcd(B(2*X-H))
    if not f.degree():
        return False
    linear=f.gcd(X.pow_mod(p,f)-X)
    for character in (1,-1):
        live=linear
        for z in (H+0*X,X,2*X-H):
            for j in (-1,0,1):
                if not live.degree():
                    break
                t=z+j
                live=live.gcd(t*(t.pow_mod((p-1)//2,live)-character))
        if live.degree():
            return True
    return False


def check_arc(a,b,target,H,u,v,p,symbols):
    D=1 if symbols=={1} else next(t for t in range(2,p) if pow(t,(p-1)//2,p)==p-1)
    E=pari.ellinit([pari.Mod(-D*D,p),pari.Mod(0,p)])
    points=[]
    for n,z in zip((2,a,b),(H,u,v)):
        X=pari.Mod(z*D,p)
        Y=(X*(X-D)*(X+D)).sqrt()
        P=[X,Y]
        W=E.ellmul(P,n)
        want=[0] if n==2 or target is None else [pari.Mod(target*D,p),0]
        assert W==want
        assert all(pari.kronecker(int((X+j*D).lift()),p)>=0 for j in (-1,0,1))
        points.append(P)
    assert points[1][1] and points[2][1]
    numerator=forms(a)[target]
    assert int(numerator.derivative()(u))%p
    assert int(forms(b)[target].derivative()(v))%p


def candidates(a, b, target, H, k):
    """Keep actual common reduction points which admit all nine cell roots."""
    A, B = forms(a)[target], forms(b)[target]
    primes = []
    for p,e in factors(k):
        if p<=5:
            continue
        # A divided coordinate vanishes at a non-branch preimage for p>5.
        for u in mod_roots(A,p):
            v=(2*u-H)%p
            if int(B(v))%p:
                continue
            cells = [(w+j)%p for w,j in product((H,u,v),(-1,0,1))]
            symbols = {pow(z,(p-1)//2,p) for z in cells if z}
            if len(symbols)==1:  # this square class of D makes all cells squares
                check_arc(a,b,target,H,u,v,p,symbols)
                primes.append((p,e))
                break
        assert independent_candidates(a,b,target,H,p)==any(l==p for l,_ in primes)
    return primes


def verify():
    for a,b in ((3,5),(5,3)):
        all_supports={}
        for target in (None,0,1):
            bounds={}
            for H in ((0,1) if target in (None,0) else (-1,0,1)):
                A, B = forms(a)[target], forms(b)[target](2*x-H)
                k = bezout(A,B)
                bounds[H] = candidates(a,b,target,H,k)
                print((a,b,target,H),'Bezout',k,'admissible',bounds[H],flush=True)
            all_supports[target]=set().union(*bounds.values())
        supports=({None:{7321,1310999},0:set(),1:{517249,521041}}
                  if a==3 else {None:{521041},0:{517249},1:{7321,1310999}})
        for h,qs in supports.items():
            assert all_supports[h]=={(p,1) for p in qs}
    for n in (3,5):
        for h in (-1,0,1):
            for p in (3,5):
                A,B=forms(n)[h],forms(n)[None]
                for u,v in [(1,0)]+[(r,1) for r in range(p)]:
                    c,d=(int(A(u)),int(B(u))) if v else (1,n)
                    assert c%p or d%p
                    if n==3 and p==5:
                        assert c%p and d%p


if __name__=='__main__':
    verify()
