\\ Unconditional cubic-field rank and a single-disk Chabauty certificate.
default(nbthreads,1);

line_mark(K)={
  my(g=Mod(y,K.pol), q=37, lam=7168/37);
  \\ The genus-two coordinates are (w,h)=(-1,92); X=-w/g, H=-h/37.
  my(X=1/g,H=-92/37,xi=X+1/X,V=H*(X-1)/X^2);
  [q^2*lam/(xi-2),q^3*lam*V/(xi-2)^2];
};

line_signature(K,v,pi,bid,z)={
  my(n=idealval(K,z,v));
  Mod(1,3)*concat([n]~,ideallog(K,z/pi^n,bid));
};

line_rank_upper(K,E,A,B)={
  my(T=[0,B],Ep=ellinit(ellisogeny(E,T,1),K),S=Vec(idealfactor(K,2*B)[,1]));
  if(!bnfcertify(K) || K.cyc!=[3] || K.tu[1]!=2,error("uncertified field"));
  if(!sum(i=1,#S,bnfisprincipal(K,S[i],0)[1]%3),error("localized class group"));
  my(U=bnfunits(K,S)[1]);U=vector(#U-1,i,nfbasistoalg(K,nffactorback(K,U[i])));
  my(test=matrix(0,#U),total=-1,ps=Set(Vec(factor(abs(6*B*(4*A^3-27*B)))[,1])));
  foreach(ps,p,foreach(idealprimedec(K,p),v,
    my(re=elllocalred(E,v),rp=elllocalred(Ep,v),scale=3*nfbasistoalg(K,re[3][1])/nfbasistoalg(K,rp[3][1]));
    my(c=re[4]/rp[4]*(p^v[4])^idealval(K,scale,v),ell=valuation(c,3));
    if(c!=3^ell,error("local isogeny ratio"));
    total+=ell;
    my(mu=if(p==3,v[3]==2,p^v[4]%3==1),target=ell+mu,k=if(p==3,2*v[3]+1,1));
    my(pi=nfbasistoalg(K,idealappr(K,v)),bid=idealstar(K,idealpow(K,v,k),1,3));
    my(W=Mat(apply(z->line_signature(K,v,pi,bid,z),U)));
    if(target==0,test=matconcat([test;W]));
    if(p==3 && v[3]==2,
      my(Y=-6-3*Mod(y,K.pol),f=2^3+(2*A+B)^2,J=Y-2*A-B);
      if([idealval(K,Y,v),idealval(K,Y^2-f,v),idealval(K,J,v)]!=[3,9,0],error("Hensel input"));
      my(col=Mat(line_signature(K,v,pi,bid,J)));
      if(target!=1 || matrank(col)!=1,error("local Kummer generator"));
      test=matconcat([test;matker(col~)~*W]));
    print("place [p,e,f], log3 ratio, required local image dimension, remaining dimension ",
          [[p,v[3],v[4]],ell,target,#U-matrank(test)])));
  if(#U!=5 || total!=0 || matrank(test)!=4,error("three-descent upper bound"));
  print("global dual log ratio, S-unit dimension, constraint rank ",[total,#U,matrank(test)]);
};

\\ Jacobian doubling and mixed addition for the translated short Weierstrass model.
line_double(P,a)={
  my(X=P[1],Y=P[2],Z=P[3],M=3*X^2+a*Z^4,S=4*X*Y^2,N=M^2-2*S);
  [N,M*(S-N)-8*Y^4,2*Y*Z];
};
line_add(P,Q)={
  my(X=P[1],Y=P[2],Z=P[3],H=Q[1]*Z^2-X,R=Q[2]*Z^3-Y,N=R^2-H^3-2*X*H^2);
  [N,R*(X*H^2-N)-Y*H^3,Z*H];
};
line_log(Q,a,b,p,card)={
  my(k=ellinit([Mod(a,p),Mod(b,p)]),n=ellorder(k,apply(t->Mod(lift(t),p),Q)));
  if(card%n || (Q[2]^2-Q[1]^3-a*Q[1]-b)!=0,error("point modulo p^2"));
  my(bits=binary(n),P=concat(Q,[1]));
  for(j=2,#bits,P=line_double(P,a);if(bits[j],P=line_add(P,Q)));
  if(lift(P[3])%p || lift(P[2])%p==0,error("invalid formal group chart"));
  Mod((card/n)*lift(-P[1]*P[3]/P[2])/p,p);
};

line_maps()={
  my(z3=x*(x+999)/(27*(x-47385)),h=(2*x+999-27*z3)/27);
  if(h^2!=z3^2-7094*z3+1369,error("genus-two quotient"));
  my(q=37,lam=7168/37,xi=x+1/x,xx=q^2*lam/(xi-2));
  my(V2=(x^6+7094/37*x^3+1)*(x-1)^2/x^4,yy2=(q^3*lam)^2*V2/(xi-2)^4);
  if(yy2!=xx^3+(111*xx+9812992)^2,error("elliptic quotient"));
};

ramanujan_disk()={
  my(A=111,B=9812992,p=61,K=bnfinit(y^3-37,1),eq=[0,A^2,0,2*A*B,B^2]);
  my(E=ellinit(eq,K),P=line_mark(K),R=[384442663/8649,14054190574564/804357]);
  if(!ellisoncurve(E,P) || !ellisoncurve(E,R) || ellrank(ellinit(eq))[1..2]!=[1,1],error("marked points"));
  line_maps();
  line_rank_upper(K,E,A,B);
  my(cubes=Set(vector(p,j,(j-1)^3%p)),V=[-999,0,46657,47385]);
  if(#select(s->prod(i=1,4,setsearch(cubes,(s-V[i])%p)!=0),vector(p,j,j-1)),error("affine residue survives"));
  my(a=2*A*B-A^4/3,b=B^2-2*A^3*B/3+2*A^6/27,card=ellcard(ellinit([Mod(a,p),Mod(b,p)])));
  my(gs=select(g->(g^3-37)%p^2==0,vector(p^2,i,i-1)));
  if(card!=54 || #gs!=3,error("bad prime"));
  gs=vector(3,i,select(g->g%p==[18,51,53][i],gs)[1]);
  my(L=matrix(3,3));
  for(i=1,3,my(g=Mod(gs[i],p^2));L[i,3]=Mod(gs[i],p);
    for(j=1,2,my(U=if(j==1,R,P),Q=apply(z->subst(lift(z),y,g)*Mod(1,p^2),U));
      Q[1]+=A^2/3;L[i,j]=line_log(Q,a,b,p,card)));
  if(lift(L)!=[34,27,18;34,6,51;34,28,53] || lift(matdet(L))!=57,error("disk tangent or MW basis"));
  print("61-adic MW columns and tangent (up to a unit) ",lift(L),", determinant ",lift(matdet(L)));
  print("one boundary disk, one rational point at infinity, no affine completion");
};
ramanujan_disk();
