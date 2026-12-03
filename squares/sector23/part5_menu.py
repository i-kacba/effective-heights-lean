"""One strict residue point outside every resultant-supported conic twist at once."""
from itertools import product
from flint import nmod_poly
from part5_factors import forms, pari
from part5_twists import MENUS


def search(a, b, p):
    """Slice the chord eliminant at u, then factor the univariate polynomial in v."""
    E=pari.ellinit([-1,0])
    N,B=E.ellxn(b)
    def poly(f):
        return nmod_poly([int(f.polcoef(i))%p for i in range(f.poldegree()+1)],p)
    N,B=poly(N),poly(B)
    X=nmod_poly([0,1],p)
    F,G=forms(a),forms(b)
    squares={k*k%p for k in range(1,(p+1)//2)}
    for u in range(2,p-1):
        middle={(u+j)%p for j in (-1,0,1)}
        if not (middle<=squares or middle.isdisjoint(squares)):
            continue
        den=int(F[None](u))%p
        if not den:
            continue
        A={h:(int(F[h](u))*pow(den,-1,p))**2%p for h in (-1,0,1)}
        Y=u*A[0]%p
        if Y in (0,1,p-1):
            continue
        w=2*u-X
        nx,dx=(w*w+1)**2,4*(w**3-w)
        K=((Y*B-N)*nx)**2-2*(Y*B+N)*(Y*N-B)*nx*dx+((Y*N+B)*dx)**2
        for root, multiplicity in K.roots():
            v=int(root)
            cells={(t+j)%p for t,j in product((2*u-v,u,v),(-1,0,1))}
            if multiplicity!=1 or len(cells)!=9 or 0 in cells:
                continue
            if not (cells<=squares or cells.isdisjoint(squares)):
                continue
            den=int(G[None](v))%p
            if not den:
                continue
            for h in (-1,0,1):
                T=(int(G[h](v))*pow(den,-1,p))**2%p
                tests={(A[h]-2*T)%p,(T-2*A[h])%p,(A[h]+T)%p}
                if not A[h] or not T or 0 in tests or not tests.isdisjoint(squares):
                    break
            else:
                D=1 if cells<=squares else next(n for n in range(2,p) if n not in squares)
                return u,v,D
    raise AssertionError('No witness found')


def check(a,b,p,u,v,D):
    """Start from cell roots and signed group addition, independently of the eliminant."""
    E=pari.ellinit([pari.Mod(-D*D,p),pari.Mod(0,p)])
    points=[]
    ordinates=[]
    for t,n in zip((2*u-v,u,v),(2,a,b)):
        x=pari.Mod(t*D,p)
        roots=[(x+j*D).sqrt() for j in (-1,0,1)]
        P=[x,roots[0]*roots[1]*roots[2]]
        ordinates.append(P[1])
        points.append(E.ellmul(P,n))
    W,Y,Z=points
    assert len({int(T[0]) for T in points})==3
    signs=[(s,t) for s,t in product((-1,1),repeat=2)
           if E.elladd(E.elladd(W,E.ellmul(Y,s)),E.ellmul(Z,t))==[0]]
    # With u fixed, x(P_-) and x(P_+) move in opposite directions.
    assert any(-2/ordinates[0]+b*t/ordinates[2]!=0 for s,t in signs)
    for h in (-1,0,1):
        A=(Y[0]-h*D)/(D*(u-h))
        B=(Z[0]-h*D)/(D*(v-h))
        assert all(pari.kronecker(int(t.lift()),p)==-1 for t in (A-2*B,B-2*A,A+B))


if __name__=='__main__':
    for a,b,p,extra in ((3,5,122201,(517249,521041)),(5,3,339841,(7321,517249,1310999))):
        assert pari.isprime(p) and p%8==1
        assert all(pari.kronecker(q,p)==1 for q in MENUS[200+10*a+b]+extra)
        u,v,D=search(a,b,p)
        check(a,b,p,u,v,D)
        print((2,a,b),'all nine fail at',p,'u,v,D',u,v,D,flush=True)
