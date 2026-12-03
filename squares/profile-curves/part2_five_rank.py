"""Certified upper bound for the rational genus-five Jacobian."""
from part2_descent import p,theta,N,dy,real_sign,mask,add,reduce

def square_q2(x):
    if not x:
        return True
    n=int(p.valuation(x,2))
    return n%2==0 and int(p.lift(p.Mod(x/p(2)**n,8)))==1

def compute():
    f=p("hh")
    arch={}
    add(arch,mask(real_sign(-1)))
    for t in map(p,("-1","0","1/3","1")):
        assert f(t)>0
        add(arch,mask(real_sign((t-theta)/(-theta))))
    loc={}
    for s in (-1,2,5):
        add(loc,mask(dy(s)))
    scal=len(loc)
    for t in (-49,-45,-43):
        assert square_q2(f(t))
        assert add(loc,mask(dy((t-theta)/(-theta))))
    for a,b in ((-14,-7),(-14,9),(-10,13)):
        poly=p("x^2")+a*p("x")+b
        assert not square_q2(a*a-4*b)
        field=p.nfinit(poly)
        v=p.Mod(p("x"),poly)
        assert p.nfislocalpower(field,p.idealprimedec(field,2)[0],f(v),2)
        assert add(loc,mask(dy(theta**2+a*theta+b)))
    assert (len(arch),scal,len(loc))==(4,2,8)
    generators=list(p("concat(concat([-1],nf.fu),gen)"))
    assert len(generators)==12
    columns=[]
    for v in generators:
        cols=(reduce(arch,mask(real_sign(v))),int(p.idealval(N,v,p('prs[1]'))%2),
              reduce(loc,mask(dy(v))))
        columns.append(cols[0] | cols[1]<<8 | cols[2]<<9)
    basis={}
    for col in columns:
        add(basis,col)
    assert len(basis)==7
    print("S-unit dimension 12, constraint rank 7, kernel dimension 5, scalar -1 leaves 4")
    print("real dimension incl. scalars 4; dyadic scalar dimension 2; dyadic image modulo scalars 6")
    print("binary constraint columns",columns)

if __name__=="__main__":
    compute()

