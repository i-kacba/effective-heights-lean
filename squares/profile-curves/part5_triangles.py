"""Independently check the single ordinary node in each triangle reduction."""
from math import comb
from flint import fmpz_mpoly_ctx,nmod_poly
from part3_sextic import sextic,disc,pari
from part3_check import chord_equation


def run(b,p,t0,u0,spec):
    t,x=pari("t"),pari("x")
    f=sextic(b)
    d=disc(b)
    for good,n in ((11,27),(13,26)):
        dg=d*pari.Mod(1,good)
        assert dg.poldegree()==54 and dg.subst(t,0) and dg.subst(t,1) and pari.gcd(dg,dg.deriv()).poldegree()==0
        assert pari.poldisc(f*pari.Mod(1,good))!=0
        assert good**(2*n-2)<=4*comb(50,25)**2*good**25<good**(2*n)
    dp=d*pari.Mod(1,p)
    assert dp.poldegree()==54 and dp.subst(t,0) and dp.subst(t,1)
    assert d.poldisc().valuation(p)==1
    shared=pari.gcd(dp,dp.deriv())
    assert shared.poldegree()==1 and shared.subst(t,t0)==0
    lc=f.polcoef(6).subst(t,t0)
    assert int(lc)%p
    value=lambda h:int(h.subst(t,t0).subst(x,u0))
    assert value(f)%p==value(f.deriv(t))%p==value(f.deriv(x))%p==0
    second=value(f.deriv(t).deriv(x))**2-value(f.deriv(t).deriv(t))*value(f.deriv(x).deriv(x))
    assert second%p and value(f)//p%p
    fibre=f.subst(t,t0)*pari.Mod(1,p)
    assert pari.gcd(fibre,fibre.deriv()).poldegree()==1
    # Fresh chord elimination and FLINT's discriminant of a binary projection.
    terms=chord_equation(b)
    F=fmpz_mpoly_ctx.get(("t","u")).from_dict(terms)
    cc,fac=F.discriminant("u").factor()
    assert int(cc)%p
    for a,e in fac:
        data=a.to_dict()
        a=nmod_poly([int(data.get((i,0),0))%p for i in range(1+max(i for i,j in data))],p)
        if e==1:
            assert a.degree()==54 and a(0) and a(1)
            shared=a.gcd(a.derivative())
            assert shared.degree()==1 and not shared(t0)
        else:
            assert a(t0)
    val=lambda h:int(h(t0,u0))
    assert val(F)%p==val(F.derivative("t"))%p==val(F.derivative("u"))%p==0
    det=val(F.derivative("t").derivative("u"))**2-val(F.derivative("t").derivative("t"))*val(F.derivative("u").derivative("u"))
    assert det%p==second%p and val(F)//p%p
    for tt,wanted in [(t0,None),(spec[0],[6]),(spec[1],[1,5])]:
        v=nmod_poly([sum(int(k)*pow(tt,i,p) for (i,jj),k in terms.items() if jj==j)%p for j in range(7)],p)
        assert v.degree()==6
        if wanted is None:
            shared=v.gcd(v.derivative())
            assert shared.degree()==1 and not shared(u0)
        else:
            assert sorted((g.degree(),e) for g,e in v.factor()[1])==[(n,1) for n in wanted]
    print(b,p,(t0,u0),"Hessian discriminant",second%p,"F/p mod p",value(f)//p%p,"cycle fibres",spec)


if __name__=="__main__":
    run(-2,179,36,172,(4,2))
    run(1,109,32,15,(3,2))

