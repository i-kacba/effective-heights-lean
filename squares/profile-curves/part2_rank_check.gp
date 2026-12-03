\\ Alternative local coordinates by norm-residue pairings; count classes by enumeration.
default(nbthreads,1);
f=-23*x^12+820*x^11+1706*x^10-39820*x^9+118255*x^8-124248*x^7+110060*x^6-8376*x^5-100265*x^4+43940*x^3+3338*x^2-1340*x+49;
pr=polredbest(f,1); N=bnfinit(pr[1],1); th=pr[2]; ps=idealprimedec(N,2);
check(b)={if(!b,error("failed certificate"))};
check(N.no==1 && bnfcertify(N)==1 && subst(f,x,th)==0);
ug=vector(2,i,bnfisprincipal(N,ps[i],3)[2]);
sunits=concat(concat([-1],N.fu),ug);
probes=vector(2,i,concat([ug[i]],idealstar(N,idealpow(N,ps[i],2*ps[i][3]+1),2).gen));
unitmask(v)={my(m=0);for(i=1,2,for(j=1,#probes[i],m=2*m+(1-nfhilbert(N,v,probes[i][j],ps[i]))/2));m};
sig(v)=fromdigits(apply(i->(1-i)/2,nfeltsign(N,v)),2);
span(v)={my(s=[0]);for(i=1,#v,s=Set(concat(s,apply(z->bitxor(z,v[i]),s))));s};
squares=select(v->prod(i=1,2,nfislocalpower(N,ps[i],v,2)),[1,-1,2,-2,5,-5,10,-10]);check(squares==[1,2]);
locpts=apply(z->(z-th)/(-th),[-49,-45,-43]);check(prod(i=1,3,issquare(subst(f,x,[-49,-45,-43][i])+O(2^80))));
polys=[x^2-14*x-7,x^2-14*x+9,x^2-10*x+13];
{for(i=1,3,my(q=polys[i],F=nfinit(q),v=Mod(x,q),w=idealprimedec(F,2));check(#w==1 && nfislocalpower(F,w[1],subst(f,x,v),2));)};
localspan=span(apply(unitmask,concat(concat([-1,2,5],locpts),apply(q->subst(q,x,th),polys))));
archspan=span(concat([sig(-1)],apply(z->sig((z-th)/(-th)),[-1,0,1/3,1])));
check(#localspan==256 && #archspan==16);
val(v)=fromdigits([idealval(N,v,ps[1])%2,sig(v)],256)*2^(#probes[1]+#probes[2])+unitmask(v);
gs=apply(val,sunits); bins=[0,0,0]; width=2^(#probes[1]+#probes[2]);
{for(m=0,2^#gs-1,my(a=0);for(j=1,#gs,if(bittest(m,j-1),a=bitxor(a,gs[j])));if(!setsearch(archspan,(a\width)%256),next);bins[1]++;if((a\width)\256,next);bins[2]++;if(setsearch(localspan,a%width),bins[3]++))};
print("independent S-unit word counts after real, 2-norm, Hilbert conditions: ",bins);
check(bins[3]==32 && #sunits==12);

