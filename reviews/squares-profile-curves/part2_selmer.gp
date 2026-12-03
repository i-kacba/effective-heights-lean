\\ Referee's independent fake 2-Selmer computation for H : Y^2 = f(T) = 2B^2 - A^2.
\\ Written from Poonen-Schaefer (Crelle 1997) sections 11-12 and Stoll (Acta Arith. 2001);
\\ no code shared with squares/.  Run from this folder: gp -q part2_selmer.gp < /dev/null
\\ Every check() aborts on failure.
default(nbthreads,1);
check(b,msg)=if(!b,error(msg));
A=(5*x^2-2*x+1)*(x^4-12*x^3-26*x^2+52*x+1);
B=(x^2-2*x+5)*(x^4+52*x^3-26*x^2-12*x+1);
f=2*B^2-A^2;
check(polisirreducible(f),"f reducible");
check(poldegree(f)==12 && pollead(f)==-23,"degree/lc");
check(factor(poldisc(f))==[2,288;89,1;91842593,1],"disc");
check(apply(poldegree,factorpadic(f,2,40)[,1]~)==[4,8],"Q_2 factor degrees");

\\ ---------- the field L = Q[T]/(f), unconditionally ----------
pr=polredbest(f,1); K=bnfinit(pr[1],1); th=pr[2];
check(subst(f,x,th)==0,"theta");
check(K.sign==[8,2] && K.no==1 && K.tu[1]==2,"field invariants");
t0=getabstime(); cert=bnfcertify(K); print("bnfcertify = ",cert," (",getabstime()-t0," ms)");
check(cert==1,"certification");
check((subst(A,x,th)/subst(B,x,th))^2==2,"2 is a square in L");
P2=idealprimedec(K,2);
check(#P2==2,"two primes over 2");
P2=vecsort(P2,q->q.f); check([P2[1].e,P2[1].f,P2[2].e,P2[2].f]==[4,1,4,2],"e,f over 2");
\\ S-unit group mod squares: -1, 9 fundamental units, one generator for each prime over 2
pi=vector(2,i,my(g=bnfisprincipal(K,P2[i],1));check(g[1]==[]~,"P2 principal");nfbasistoalg(K,g[2]));
check(matrix(2,2,i,j,idealval(K,pi[i],P2[j]))==matid(2),"S-generators");
gens=concat(concat([Mod(-1,K.pol)],apply(u->Mod(u,K.pol),K.fu)),pi);
check(#gens==12,"12 generators");

\\ ---------- local square-class coordinates ----------
\\ At P in {P2[1],P2[2]}: parity of valuation, then the unit part modulo squares via the
\\ finite group (O/P^(2e+1))^*, whose kernel 1+P^(2e+1) consists of squares (Hensel).
unif=vector(2,i,my(c=P2[i].gen[2]);if(idealval(K,c,P2[i])!=1,c=pi[i]);check(idealval(K,c,P2[i])==1,"unif");c);
bid=vector(2,i,idealstar(K,idealpow(K,P2[i],2*(P2[i].e)+1),2));
evenpos=vector(2,i,select(j->bid[i].cyc[j]%2==0,[1..#bid[i].cyc]));
loccoord(a,i)={my(v=idealval(K,a,P2[i]),u=nfeltdiv(K,a,nfeltpow(K,unif[i],v)),l=ideallog(K,u,bid[i]));
  concat([v%2],vector(#evenpos[i],j,l[evenpos[i][j]]%2))};
dy(a)=concat(loccoord(a,1),loccoord(a,2));
check(#dy(Mod(3,K.pol))==16,"local group of dimension 16 = (4+2)+(8+2)");
\\ validate the coordinates against PARI's independent local-power test
{for(k=1,60,my(a=Mod(sum(j=0,11,(random(41)-20)*x^j),K.pol));
  if(a==0,next);
  my(sq=(dy(a)==vector(16,j,0)), loc=nfislocalpower(K,P2[1],a,2)&&nfislocalpower(K,P2[2],a,2));
  check(sq==loc,"coordinate test disagrees with nfislocalpower");
  my(a2=a*(subst(random(10^4)+x+x^5,x,th))^2); check(dy(a2)==dy(a),"square-class invariance"))};
print("dyadic coordinates validated against nfislocalpower on 60 random elements");

\\ ---------- F2 linear algebra helpers ----------
rk(M)=matrank(Mod(M,2));
inspan(S,v)=rk(S)==rk(concat(S,v~));

\\ ---------- scalars ----------
sc=Mat(apply(s->dy(Mod(s,K.pol)),[-1,2,5])~)~;
check(rk(sc)==2 && dy(Mod(2,K.pol))==vector(16,j,0),"Q_2 scalars give dimension 2; 2 is a local square");

\\ ---------- dyadic local image: own search for Q_2-points and quadratic divisors ----------
\\ image of a point difference P - P0 (P0=(0,7)): (T-theta)/(-theta); of D - 2P0, D quadratic: u(theta)/theta^2
img(t)=(t-th)/(-th);
cand=List(); \\ rational T with f(T) a 2-adic square
{for(n=-400,400, if(n==0,next); my(t=n); if(issquare(subst(f,x,t)+O(2^60)),listput(cand,t)))};
{for(n=-200,200, my(t=n/8); if(denominator(t)==8 && issquare(subst(f,x,t)+O(2^80)),listput(cand,t)))};
S=sc; pts=List();
{foreach(cand,t, my(v=dy(img(t))); if(!inspan(S,v), S=concat(S,v~); listput(pts,t)))};
print("independent dyadic images from Q_2-points: ",#pts," at T = ",Vec(pts));
quads=List();
{for(a=-20,20,for(b=-20,20, my(q=x^2+a*x+b);
   if(issquare(a^2-4*b+O(2^40)) , next);              \\ need irreducible over Q_2
   my(F=nfinit(q),w=idealprimedec(F,2));
   if(#w!=1, next);
   if(!nfislocalpower(F,w[1],Mod(subst(f,x,x),q),2), next);
   my(v=dy(subst(q,x,th)/th^2)); if(!inspan(S,v), S=concat(S,v~); listput(quads,q))))};
print("further independent images from quadratic divisors: ",Vec(quads));
dimloc=rk(S)-2;
print("dyadic image dimension found (modulo scalars): ",dimloc);
\\ Theory: dim J(Q_2)/2J(Q_2) = 5 + dim J[2](Q_2) = 5 + 2, kernel of order 2 (Poonen-Schaefer
\\ Thm 11.3: g = 5 odd, rational point, no Q_2-factor of odd degree), so the image has dimension 6.
check(dimloc==6,"dyadic image is not 6-dimensional");
check(rk(S)==8,"local image + scalars is not half of 16");

\\ J[2](Q_2): quadratic characters of Q_2 embedding in both local fields <=> scalar is a square in both
sqboth=select(s->nfislocalpower(K,P2[1],Mod(s,K.pol),2)&&nfislocalpower(K,P2[2],Mod(s,K.pol),2),[-1,2,-2,5,-5,10,-10]);
print("nonsquare scalars of Q_2 that become squares in both factors: ",sqboth);
check(sqboth==[2],"J[2](Q_2)");

\\ ---------- real image ----------
rr=vecsort(real(select(z->abs(imag(z))<1e-30,polroots(f*1.)))); check(#rr==8,"8 real roots");
sg(a)=apply(s->(1-s)/2,nfeltsign(K,a));
\\ f<0 at +-infinity: positive intervals are (r1,r2),(r3,r4),(r5,r6),(r7,r8)
reps=vector(4,k,bestappr((rr[2*k-1]+rr[2*k])/2,1000));
check(vecmin(apply(t->subst(f,x,t),reps))>0,"real reps");
R=Mat(concat([sg(Mod(-1,K.pol))],apply(t->sg(img(t)),reps))~)~;
print("real points used: T = ",reps,"; real image incl. -1 has dimension ",rk(R));
check(rk(R)==4,"real image");

\\ ---------- global fake Selmer group ----------
\\ Condition at odd primes: representative can be taken an S-unit (argued in REVIEW-PART2).
\\ Conditions: real signs in span R, dyadic class in span S, norm a square (v_P1 parity even).
cols=vector(12,k,concat(concat(sg(gens[k]),dy(gens[k])),[idealval(K,gens[k],P2[1])%2]));
\\ word w passes iff sign part in R, dyadic part in S, valuation parity 0
pass(w)={my(v=vector(25,j,0));for(k=1,12,if(w[k],v=(v+cols[k])%2));
  inspan(R,v[1..8]) && inspan(S,v[9..24]) && v[25]==0};
cnt=[0,0,0];
{forvec(w=vector(12,j,[0,1]),
   my(v=vector(25,j,0));for(k=1,12,if(w[k],v=(v+cols[k])%2));
   if(!inspan(R,v[1..8]),next); cnt[1]++;
   if(v[25],next); cnt[2]++;
   if(inspan(S,v[9..24]),cnt[3]++))};
print("S-unit words (of 4096) after real / norm-parity / dyadic conditions: ",cnt);
check(cnt[3]==32,"Selmer count");
print("=> fake Selmer group (mod Q^* = <-1>) has dimension ",valuation(cnt[3],2)-1,"; rank J(Q) <= 4 + 1 (kernel) - 1 (rational 2-torsion) = 4");

\\ ---------- consistency: images of the known rational points lie in it ----------
\\ write x = q * (S-unit) * square with q rational, then read the S-unit word
word(a)={my(fa=idealfactor(K,a),I=1,q=1);
  for(k=1,#fa[,1], my(P=fa[k,1],e=fa[k,2]);
    if(P.p==2,next);
    if(e%2,I=idealmul(K,I,P)));
  \\ I = odd part; needs a rational scalar: its norm-free description: try q = product of the p
  my(ps=Set(apply(P->P.p,idealfactor(K,I)[,1]~)));
  foreach(ps,p, my(b=nfeltmul(K,a,p),fb=idealfactor(K,b),ok=1);
     for(k=1,#fb[,1], if(fb[k,1].p==p && fb[k,2]%2, ok=0));
     if(ok,a=b));
  fa=idealfactor(K,a);
  for(k=1,#fa[,1], check(fa[k,1].p==2 || fa[k,2]%2==0,"odd valuation outside 2 after rational scaling"));
  my(J=1); for(k=1,#fa[,1], if(fa[k,1].p!=2, J=idealmul(K,J,idealpow(K,fa[k,1],fa[k,2]/2))));
  my(g=bnfisprincipal(K,J,1)); check(g[1]==[]~,"principal");
  my(u=a/nfbasistoalg(K,g[2])^2, fu=idealfactor(K,u));
  for(k=1,#fu[,1], check(fu[k,1].p==2,"representative is not an S-unit"));
  u};
\\ 2-adic and real conditions of a word given by its columns
inSel(a)={my(v=concat(concat(sg(a),dy(a)),[idealval(K,a,P2[1])%2]));
  inspan(R,v[1..8]) && inspan(S,v[9..24]) && v[25]==0};
ims=apply(t->img(t),[1,4,-1]);
{for(k=1,3,check(inSel(ims[k]),"known point image fails a local condition"))};
\\ global independence: exponent vectors of the S-unit representatives modulo squares
SU=bnfsunit(K,P2);
gw(a)={my(e=bnfissunit(K,SU,word(a))); check(type(e)=="t_COL","bnfissunit"); e%2};
W=Mat(concat(apply(gw,ims),[gw(Mod(-1,K.pol))]));
print("S-unit exponent words mod 2 of the three point images and of -1 (columns):");print(W~);
print("rank over F_2: ",rk(W));
\\ the coincidence behind rank 3 above: (1-theta)(4-theta) is a square in L, so delta(P1-P4) = 1
g2=subst(pr[1],x,t); K2=nfinit(g2); th2=Mod(subst(lift(pr[2]),x,t),g2);
check(poldegree(nffactor(K2,y^2-lift((1-th2)*(4-th2)))[1,1],y)==1,"(1-theta)(4-theta) square");
print("(1-theta)(4-theta) is a square in L: P1-P4 lies in the kernel of delta");
