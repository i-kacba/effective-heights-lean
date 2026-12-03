"""Light simplicity and one-node reduction certificates for H_29."""
from math import gcd
from pathlib import Path
import sys

from cypari2 import Pari
from flint import fmpz_poly, nmod_mat, nmod_poly

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"sector23"))
from part4_pell import columns

gp=Pari()
gp.default("nbthreads",1)
gp.allocatemem(48 << 20,silent=True)
g=209
q=29


def independently_recover_forms():
    # The normalized elliptic abscissa at x=1/d, divided by that x, is A(d²)²/B(d²)².
    num,den=gp.ellinit([-1,0]).ellxn(q)
    def signed_root(poly,degree,constant):
        rev=fmpz_poly([int(poly.polcoef(i)) for i in reversed(range(degree+1))])
        root=rev.sqrt()
        if root[0]!=constant:
            root=-root
        assert root**2==rev and root[0]==constant and all(root[i]==0 for i in range(1,root.degree()+1,2))
        return fmpz_poly([root[i] for i in range(0,root.degree()+1,2)])
    return signed_root(num,q*q,1),signed_root(den,q*q-1,q)


def hom(poly,a,b):
    # Evaluate b^deg(poly) poly(a/b) by homogeneous Horner.
    v=0
    bp=1
    for c in reversed(poly.coeffs()):
        v=v*a+int(c)*bp
        bp*=b
    return v


def main():
    (A,B),_=columns()
    C,D=independently_recover_forms()
    assert (A,B)==(C,D)
    f=2*B**2-A**2
    x=gp("x")
    F=gp.Polrev([int(c) for c in 2*D**2-C**2])
    expected={3:[1,2,2,2,9,12,35,56,90],5:[1,2,18,29,36,37,86],7:[23,41,145]}
    candidates=set(range(1,105))
    for p,degs in expected.items():
        fp=nmod_poly([int(c)%p for c in f],p)
        assert fp.degree()==420 and fp.gcd(fp.derivative()).degree()==0
        h=fp**((p-1)//2)
        mat=nmod_mat([[h[p*j-i] if p*j>=i else 0 for i in range(1,g+1)] for j in range(1,g+1)],p)
        P=mat.charpoly()
        assert P[0]
        ds=sorted(a.degree() for a,e in P.factor()[1] for _ in range(e))
        assert ds==degs and sum(ds)==g
        # Independently use T -> T+1, the transposed convention, and PARI arithmetic.
        H=(F.subst(x,x+1)*gp.Mod(1,p))**((p-1)//2)
        coeff=[0]+list(H.Vecrev())
        m=gp.matrix(g,g,[coeff[1+p*j-i] if 0<=p*j-i<=H.poldegree() else gp.Mod(0,p)
                         for i in range(1,g+1) for j in range(1,g+1)])
        assert list(P)==[int(v.lift()) for v in m.charpoly().Vecrev()]
        subset={0}
        for d in ds: subset|={k+d for k in subset}
        candidates&=subset
        print(p,ds,"remaining dimensions:",len(candidates),flush=True)
    assert not candidates
    a,b=4*q*q-2,q*q-2
    N=gcd(hom(f,a,b),hom(f.derivative(),a,b))
    # Clear exactly the known denominator prime. No integer factorization.
    assert N%b==0
    n=N//b
    assert n.bit_length()==2560 and gcd(n,6*q*(2*q*q-1)*(q*q-2))==1
    t=gp(a)/b
    v=F.subst(x,t)*b**420
    dv=F.deriv().subst(x,t)*b**419
    assert gp.gcd(v,dv)==N
    print("common vanishing modulus:",n.bit_length(),"bits; T =",t,flush=True)


if __name__=="__main__":
    main()

