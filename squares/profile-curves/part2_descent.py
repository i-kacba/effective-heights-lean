"""Degree-twelve branch field and binary linear algebra for x-theta descent."""
from cypari2 import Pari

p=Pari()
p.allocatemem(128<<20,silent=True)
p.default("nbthreads",1)
p("aa=(5*x^2-2*x+1)*(x^4-12*x^3-26*x^2+52*x+1)")
p("bb=(x^2-2*x+5)*(x^4+52*x^3-26*x^2-12*x+1); hh=2*bb^2-aa^2")
p("pair=polredbest(hh,1); h=pair[1]; t=pair[2]; nf=bnfinit(h,1)")
p("prs=idealprimedec(nf,2); gen=apply(v->Mod(v,h),bnfsunit(nf,prs)[1])")
p("ids=vector(#prs,j,idealstar(nf,idealpow(nf,prs[j],2*prs[j][3]+1),2))")
p("dy(v)={my(vec=List());for(i=1,#prs,my(n=idealval(nf,v,prs[i]),m=ideallog(nf,v/gen[i]^n,ids[i]));listput(vec,n%2);for(j=1,#m,if(ids[i].cyc[j]%2==0,listput(vec,m[j]%2))));Vec(vec)}")
p("sgn(v)=apply(s->(1-s)/2,nfeltsign(nf,v))")
assert p("polisirreducible(hh) && subst(hh,x,t)==0 && (-subst(aa,x,t)/subst(bb,x,t))^2==2")
assert p("nf.no==1 && bnfcertify(nf)==1 && nf.sign==[8,2] && nf.tu[1]==2")
assert p("[[q.e,q.f]|q<-prs]==[[4,1],[4,2]] && matid(2)==matrix(2,2,i,j,idealval(nf,gen[i],prs[j]))")
assert p("poldisc(hh)==2^288*89*91842593 && isprime(89) && isprime(91842593)")
assert p("polsturm(hh)==8 && pollead(hh)==-23")

N,theta,dy,real_sign=[p(name) for name in ("nf","t","dy","sgn")]

def mask(values):
    return sum(int(v)<<i for i,v in enumerate(values))

def add(basis,value):
    while value:
        i=value.bit_length()-1
        if i not in basis:
            basis[i]=value
            return True
        value ^= basis[i]
    return False

def reduce(basis,value):
    for i in sorted(basis,reverse=True):
        if value >> i & 1:
            value ^= basis[i]
    return value

