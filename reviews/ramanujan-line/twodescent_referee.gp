\\ Referee: an independent bound for rank E(K), K = Q(37^(1/3)), by a full
\\ 2-descent (the author uses a 3-isogeny descent).  Own implementation.
\\
\\   E : y^2 = f(x) = x^3 + (A x + B)^2,  L = K[theta]/(f)  (degree 9 over Q)
\\   Sel^2(E/K) = { a in L(S,2) : N_{L/K}(a) in K^{*2},
\\                  res_v(a) in delta_v(E(K_v)) for v in S },  delta(P) = x(P) - theta.
\\ Local images are found by sampling local points until the dimension
\\      dim E(K_v)/2E(K_v) = dim E(K_v)[2] + [K_v:Q_2] (v | 2),  dim E(K_v)[2] (v odd)
\\ is reached, so every image is exact.  f is irreducible over K, hence
\\ E(K)[2] = 0 and  rank E(K) <= dim Sel^2.
\\
\\   gp -fq -D parisize=2G twodescent_referee.gp
\\ The class group and units of L come from bnfinit; the script then tries
\\ bnfcertify(L) under a time limit and reports whether the result is
\\ unconditional or assumes GRH for that one field.
default(nbthreads,1);
A=111; B=9812992;
K=bnfinit(y^3-37,1);
if(!bnfcertify(K),error("K not certified"));
f=x^3+A^2*x^2+2*A*B*x+B^2;
if(#nffactor(K,f)[,1]!=1,error("f reducible over K"));
eq=rnfequation(K,f,1); pol=eq[1]; yL=Mod(lift(eq[2]),pol); thL=Mod(x,pol)-eq[3]*yL;
if(subst(f,x,thL)!=0 || yL^3!=37,error("compositum"));
t0=getabstime();
L=bnfinit(pol,1);
print("L: degree ",poldegree(pol),", signature ",L.sign,", disc ",factor(abs(L.disc))~,", class group ",L.cyc,"  (bnfinit ",getabstime()-t0," ms)");
toL(a)=subst(lift(a),y,yL);              \\ K -> L
ps=[2,3,5,7,13,37];
SK=concat(vector(#ps,i,idealprimedec(K,ps[i])));
SL=concat(vector(#ps,i,idealprimedec(L,ps[i])));
above(v)=select(w->w.p==v.p && idealval(L,toL(nfbasistoalg(K,v.gen[2])),w)>0,SL);
\\ every prime of SL lies above exactly one prime of SK
if(vecsum(vector(#SK,i,#above(SK[i])))!=#SL,error("splitting bookkeeping"));
\\ S-class group must have odd order for L(S,2) = S-units mod squares
scl=bnfsunit(L,SL)[5];
print("S-class group of L: ",scl[2]);
if(scl[1]%2==0,error("even S-class number: enlarge S"));
su=bnfunits(L,SL)[1];
U=vector(#su,i,nfbasistoalg(L,nffactorback(L,su[i])));
print("#S_L = ",#SL,", S-unit generators (with torsion): ",#U,", expected ",#SL+L.r1+L.r2);
if(#U!=#SL+L.r1+L.r2,error("S-unit rank"));

\\ ---- classes modulo squares at a prime w of a number field N
sqdata(N,w)={my(k=if((w.p)==2,2*(w.e)+1,1));[w,nfbasistoalg(N,idealappr(N,w)),idealstar(N,idealpow(N,w,k),1,2)]};
sqclass(N,d,a)={my(n=idealval(N,a,d[1]));Mod(1,2)*concat([n]~,ideallog(N,a/d[2]^n,d[3]))};
DK=vector(#SK,i,sqdata(K,SK[i]));
DL=vector(#SL,i,sqdata(L,SL[i]));
issq_local(i,a)=my(c=sqclass(K,DK[i],a));c==0*c;

\\ ---- norm condition through quadratic characters at auxiliary primes
auxp=select(p->poldisc(pol)%p && L.index%p && K.index%p,primes([41,400]));
normrows=List(); kchar=List();
SUK=bnfunits(K,SK)[1]; UK=vector(#SUK,i,nfbasistoalg(K,nffactorback(K,SUK[i])));
{
foreach(auxp,p,foreach(idealprimedec(K,p),q,
  my(bq=idealstar(K,q,1,2),Q=select(w->idealval(L,toL(nfbasistoalg(K,q.gen[2])),w)>0,idealprimedec(L,p)));
  if(#bq.cyc==0,next);
  my(bQ=apply(w->idealstar(L,w,1,2),Q));
  \\ character of N_{L/K}(u) at q = product of the characters of u at the primes above q
  listput(normrows,vector(#U,j,Mod(1,2)*vecsum(vector(#Q,k,my(l=ideallog(L,U[j],bQ[k]));if(#l,l[1],0)))));
  listput(kchar,vector(#UK,j,Mod(1,2)*ideallog(K,UK[j],bq)[1]))));
}
if(matrank(Mat(Col(Vec(kchar))))!=#UK,error("auxiliary characters do not separate K(S,2)"));
print("auxiliary characters: ",#normrows," primes of K, rank on K(S,2) = ",#UK," (full)");
test=Mat(Col(Vec(normrows)));
print("dim of the norm-square part of L(S,2): ",#U-matrank(test));

\\ ---- local images by sampling
{
for(i=1,#SK,
  my(v=SK[i],W=above(v),idx=select(j->#select(w->w==SL[j],W),[1..#SL]));
  my(nroots=#select(w->w.e==v.e && w.f==v.f,W),tgt=if(nroots==3,2,nroots)+if(v.p==2,v.e*v.f,0));
  my(sig(a)=concat(vector(#idx,j,sqclass(L,DL[idx[j]],a))),im=matrix(#sig(thL),0),tries=0);
  my(g=Mod(y,K.pol));
  while(matrank(im)<tgt && tries<40000,
    tries++;
    my(e=random(7)-4,xx=(random(41)-20+(random(21)-10)*g+(random(21)-10)*g^2)*v.p^e,fx=subst(f,x,xx));
    if(fx==0,next);
    if(issq_local(i,fx),
      my(c=sig(toL(xx)-thL),N=matconcat([im,c]));
      if(matrank(N)>matrank(im),im=N)));
  if(matrank(im)!=tgt,error("local image not reached at ",[v.p,v.e,v.f]));
  my(R=matconcat(vector(#U,j,sig(U[j]))));
  \\ trivial image: the class must be trivial; full image: no condition
  if(tgt==0,test=matconcat([test;R]),if(tgt<matsize(R)[1],test=matconcat([test;matker(im~)~*R])));
  print("place ",[v.p,v.e,v.f],": primes of L above ",apply(w->[w.e,w.f],W),", #E(K_v)[2] = ",nroots+1,
        ", dim local image = ",tgt,", samples used ",tries,", remaining dimension ",#U-matrank(test)));
}
\\ real place: f has one real root, E(R) is connected, the image is trivial:
\\ the class must be positive at the real place of L
if(L.r1!=1 || #polrootsreal(f)!=1,error("real places"));
test=matconcat([test;Mat(vector(#U,j,Mod(1,2)*(nfeltsign(L,U[j],1)<0)))]);
sel=#U-matrank(test);
print("dim Sel^2(E/K) <= ",sel,"   (E(K)[2] = 0, so rank E(K) <= ",sel,")");
\\ the two known points must lie in the Selmer group: lower bound for its dimension
{
my(g=Mod(y,K.pol),q=37,lam=7168/37,X=1/g,H=-92/37,xi=X+1/X,xP=q^2*lam/(xi-2),xR=384442663/8649);
my(cols=matconcat(vector(2,j,my(a=if(j==1,toL(xP),xR)-thL);
     concat(vector(#SL,k,sqclass(L,DL[k],a))))));
print("independent classes of x(P)-theta, x(R)-theta modulo squares (local signatures): ",matrank(cols));
}
\\ certification of L
cert=alarm(1500,bnfcertify(L));
print("bnfcertify(L) = ",cert,"  (1 = unconditional; an alarm error means not finished in 25 minutes: then the bound assumes GRH for L)");
