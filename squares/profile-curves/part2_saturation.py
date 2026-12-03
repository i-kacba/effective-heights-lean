"""Certify independence mod 3 of four rational divisor classes by specialization."""
from flint import nmod_poly
from cypari2 import Pari
from sympy import primerange

pari=Pari()
pari.default("nbthreads",1)
f=pari("-23*x^12+820*x^11+1706*x^10-39820*x^9+118255*x^8-124248*x^7+110060*x^6-8376*x^5-100265*x^4+43940*x^3+3338*x^2-1340*x+49")
points=((0,7),(1,64),(4,23183),(-1,512))

def monic(u):
    return u*pow(int(u.leading_coefficient()),-1,u.modulus())

def plus(D,E,h):
    u,v=D
    s,w=E
    g,a,b=u.xgcd(s)
    k,c,e=g.xgcd(v+w)
    den=u*s//(k*k)
    num=((c*(a*u*w+b*s*v)+e*(v*w+h))//k)%den
    while den.degree()>5:
        den=monic((h-num*num)//den)
        num=(-num)%den
    assert (h-num*num)%den==0
    return den,num

def mul(D,n,h):
    zero=(h**0,0*h)
    out=zero
    for bit in bin(n)[2:]:
        out=plus(out,out,h)
        if bit=="1":
            out=plus(out,D,h)
    return out

def images(p,order,root):
    X=nmod_poly([0,1],p)
    F=nmod_poly([int(c) for c in f.Vecrev()],p)
    h=F.compose(X+root).reverse(degree=12)
    assert h.degree()==11
    zero=(h**0,0*h)
    out=[]
    for t,y in points:
        if (t-root)%p==0:
            D=zero
        else:
            z=pow((t-root)%p,-1,p)
            D=(X-z,0*X+y*pow(z,6,p))
        # P-iota(P) = 2(P-W) for this Weierstrass origin.
        out.append(mul(D,2*(order//3),h))
    g=next((D for D in out if D!=zero),zero)
    assert mul(g,3,h)==zero
    inv=(g[0],(-g[1])%g[0])
    assert all(D in (zero,g,inv) for D in out)
    return [(zero,g,inv).index(D) for D in out]

def row_rank(rows):
    return int(pari.matrank(pari.Mat([pari.Col(r) for r in rows])*pari.Mod(1,3))) if rows else 0

def main():
    assert int(pari.subst(pari.hyperellcharpoly(f*pari.Mod(1,7)),"x",1))==23560
    rows=[]
    for p in primerange(5,1500):
        if p in (23,89) or any(y%p==0 for t,y in points):
            continue
        F=nmod_poly([int(c) for c in f.Vecrev()],p)
        roots=sorted(int(r) for r,e in F.roots())
        if not roots:
            continue
        order=int(pari.subst(pari.hyperellcharpoly(f*pari.Mod(1,p)),"x",1))
        if order%3 or order%9==0:
            continue
        row=images(p,order,roots[0])
        if row_rank(rows+[row])>len(rows):
            assert all(images(p,order,r)==row for r in roots[1:])
            rows.append(row)
            print(p,order,roots[0],row,flush=True)
            if len(rows)==4:
                break
    print("rank of specialization tests modulo 3:",len(rows))
    assert len(rows)==4

if __name__=="__main__":
    main()

