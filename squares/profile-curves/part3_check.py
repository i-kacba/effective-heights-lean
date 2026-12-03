"""Independent chord elimination and characteristic-polynomial replay of the triangle factors."""
from math import comb
from cypari2 import Pari
from flint import nmod_poly

gp = Pari()
gp.default("nbthreads", 1)
gp.allocatemem(128 << 20, silent=True)

def chord_equation(b):
    t, u, z = (gp(v) for v in ("t", "y", "x"))
    h = 1-t
    k = (3-t)**2/(4*h)-2
    ell = (3-t)*(1-k)/(2*h)-1
    slope = (ell-1)/(k-1)
    k3 = h*slope**2-1-k
    ell3 = slope*(1-k3)-1
    rel = z*z-(u**3-t*u)/h
    lhs = (h*(z-ell3)**2-(2*u+k3)*(u-k3)**2)*(u-k)**2
    lhs += b*(h*(z+ell)**2-(2*u+k)*(u-k)**2)*(u-k3)**2
    num = gp.polresultant(lhs, rel, z).numerator()
    # Discard precisely the two extraneous pole sections and all vertical content.
    for pole in (k,k3):
        while num.subst(u,pole)==0:
            num = (num/(u-pole)).numerator()
    num = num/num.content()
    return {(i,j):int(num.polcoef(j,u).polcoef(i,t)) for i in range(15) for j in range(7)
            if num.polcoef(j,u).polcoef(i,t)}

def translated(f,p):
    # t -> t+1, u -> u+c, ensuring an invertible constant term.
    for c in range(p):
        a = {(k,l):sum(n*comb(i,k)*comb(j,l)*c**(j-l)
                        for (i,j),n in f.items() if i>=k and j>=l)%p
             for k in range(15) for l in range(7)}
        if a[0,0]:
            return {k:v for k,v in a.items() if v}

def check(b,p,f):
    entries = translated(f,p)
    stride = 14*(p-1)+1
    packing = {stride*j+i:v for (i,j),v in entries.items()}
    coefs = [0]*(max(packing)+1)
    for k,v in packing.items():
        coefs[k]=v
    interior=[(i,j) for j in range(1,6) for i in range(1,14)]
    # g^(p-1) = g(z^p) / g(z); only the requested coefficients of g^(p-1) are needed.
    first_indices=[i+j*stride for i,j in interior]
    inv=nmod_poly(coefs,p).inverse_series_trunc(p*max(first_indices)-min(first_indices)+1)
    def coeff(k):
        return sum(v*int(inv[k-p*e]) for e,v in packing.items() if k>=p*e)%p
    mat=gp.matrix(65,65,[coeff(p*k-l) for k in first_indices for l in first_indices])
    poly=gp.charpoly(mat*gp.Mod(1,p))
    factors=gp.factor(poly)
    keep=[]
    for g,e in zip(*factors):
        if g.polcoef(0)==0:
            continue
        alpha=gp.Mod(gp('x')*gp.Mod(1,p),g)
        if all(alpha**i!=1 for i in range(1,131)):
            keep.extend([int(g.poldegree())]*int(e))
    # Also compare the entire arithmetic-genus characteristic polynomial.
    from part3_cartier import matrix, sextic
    other=matrix(sextic(b),p).charpoly()
    assert [int(c.lift()) for c in poly.Vecrev()]==[int(c) for c in other]
    print(b,p,sorted(keep),"all 66 coefficients agree",flush=True)
    return sorted(keep)

def branch_check(weight,data):
    from flint import fmpz_mpoly_ctx,fmpz_poly
    from part3_certificates import LINEAR,NONLINEAR
    pair=fmpz_mpoly_ctx.get(("t","u")).from_dict(data)
    factors=[]
    for a,e in pair.discriminant("u").factor()[1]:
        coeffs=a.to_dict()
        assert all(j==0 for i,j in coeffs)
        n=max(i for i,j in coeffs)
        factors.append((n,e))
        if e==1:
            D=fmpz_poly([coeffs.get((i,0),0) for i in range(n+1)])
    assert sorted(factors)==[(1,3),(1,4),(2,2),(2,4),(4,2),(21,2),(54,1)]
    leading=fmpz_poly([data.get((i,6),0) for i in range(15)])
    assert D(0) and D(1) and D.gcd(leading).degree()==0
    for p in {193,241,257,17,41}|{p for ps in LINEAR[weight]+NONLINEAR[weight] for p in ps}:
        d=nmod_poly([int(x) for x in D],p)
        assert d.degree()==54 and d(0) and d(1) and d.gcd(d.derivative()).degree()==0
        for e in (-1,0,1):
            v=[0]*35
            for (i,j),k in data.items(): v[2*i+j]+=k*e**j
            assert nmod_poly(v,p) # no radical vanishes identically on a vertical component
        ok=False
        for t in range(p):
            g=nmod_poly([sum(data.get((i,j),0)*pow(t,i,p) for i in range(15)) for j in range(7)],p)
            if g.degree()==6 and g.gcd(g.derivative()).degree()==0:
                ok=True; break
        assert ok
    for t,pattern in zip((12,15) if weight==-2 else (2,6),((6,),(1,5))):
        f=nmod_poly([sum(data.get((i,j),0)*t**i for i in range(15)) for j in range(7)],17)
        assert sorted((h.degree(),e) for h,e in f.factor()[1])==[(k,1) for k in pattern]
    print(weight,"discriminant, cycle types and good branch reductions agree",flush=True)

if __name__=="__main__":
    from part3_sextic import sextic, terms
    for b,certs in ((-2,[(193,[2,8,15]),(241,[4,21])]),(1,[(257,[25])])):
        f=chord_equation(b)
        branch_check(b,f)
        other=terms(sextic(b))
        assert f==other or f=={k:-v for k,v in other.items()}
        for p,expected in certs:
            assert check(b,p,f)==expected

