"""A complete fibre check for the two nine-distinct determinant-seven arrays."""
from itertools import product
from cypari2 import Pari
from part8_delta7 import inputs, LINES


def words(row,board):
    # First basis direction (1,0) or (1,-1), with complement (0,1).
    return [(u,v+(u if row==447 else 0)) for u,v in board]


def affine_trace(g,points):
    poles=sum(len(p)==1 for p in points)
    ys=[p[1] for p in points if len(p)==2]
    if poles==3:
        return 0
    if poles==2:
        return 1
    if poles==1:
        return sum(ys)
    a,b,c=ys
    return a*b+a*c+b*c+9


def check(row,board):
    g=Pari(48000000)
    E=g.ellinit([0,9])
    V=g([3,6])
    assert g.ellorder(E,V)==0
    # i variable of higher priority than x, representing y(W).
    g('wvar=varhigher("vhigh",x)')
    g('h=Mod(wvar,wvar^2-(x^3+9)); E=ellinit([0,9]); V=[3,6]')
    W=g('[x,h]')
    coords=words(row,board)
    assert max(abs(s) for n,s in coords)==1
    numerators=[]
    ordinates=[]
    for n,s in coords:
        shift=g.ellmul(E,V,n)
        if not s:
            Z=shift
        else:
            generic=W if s==1 else g.ellneg(E,W)
            Z=g.elladd(E,generic,shift)
        ordinates.append(Z[1])
    for ids in LINES:
        a,b,c=[ordinates[i] for i in ids]
        trace=a*b+a*c+b*c+9
        norm=g.norm(trace) if trace.type()=='t_POLMOD' else trace**2
        numerators.append(g.numerator(norm))
    # Independent translated ordinate obtained by reducing the secant law
    # modulo y(W)^2=x^3+9 and y(nV)^2=u^3+9, without a field extension.
    x=g("x")
    F=x**3+9
    alt=[]
    for n,s in coords:
        shift=g.ellmul(E,V,n)
        if not s:
            alt.append((shift[1],0))
        elif n==0:
            alt.append((0,s))
        else:
            u,v=shift
            den=(x-u)**3
            alt.append((v*(x**3+3*x*x*u+36)/den,
                        -s*(3*x*u*u+u**3+36)/den))
    for ids,num in zip(LINES,numerators):
        rational,odd=9,0
        for i,j in ((0,1),(1,2),(2,0)):
            a,b=alt[ids[i]]
            c,d=alt[ids[j]]
            rational+=a*c+F*b*d
            odd+=a*d+b*c
        other=g.numerator(rational**2-F*odd**2)
        assert num*other.pollead()==other*num.pollead()
    common=numerators[0]
    for f in numerators[1:]:
        common=g.gcd(common,f)
    # All poles of a trace or its conjugate are among these rational points.
    exceptions={0}|{k for n,s in coords if s for k in (-n,n)}
    for k in sorted(exceptions):
        points=[g.ellmul(E,V,n+s*k) for n,s in coords]
        assert any(affine_trace(g,[points[i] for i in ids])!=0 for ids in LINES)
        if k:
            x=g.ellmul(E,V,k)[0]
            factor=g("x")-x
            while common.poldegree()>0 and common.subst("x",x)==0:
                common=common/factor
    assert common.poldegree()==0,common.factor()
    print(row,'trace norm degrees',[int(z.poldegree()) for z in numerators],
          'exceptional multiples',sorted(exceptions),'empty complete fibre')


if __name__=='__main__':
    rows=inputs()
    for row in (174,447):
        check(row,rows[row])
