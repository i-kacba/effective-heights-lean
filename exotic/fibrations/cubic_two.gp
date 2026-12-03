\\ Two-descent by local evaluation in the degree-nine two-division algebra.
default(nbthreads,1);
twolog(K,v,pi,bid,z)={
  my(n=idealval(K,z,v));
  Mod(1,2)*concat([n]~,ideallog(K,z/pi^n,bid));
};
clusterpoints(K,v,pi,f)={
  my(p=v[1],centers=[Mod(0,K.pol)],out=List());
  for(h=0,16,my(new=List());foreach(centers,g,
    my(co=Vec(subst(f,x,g+pi^h*x)),n=vecmin(vector(#co,i,if(co[i],idealval(K,co[i],v),10^6))));
    my(P=Pol(vector(#co,i,nfmodpr(K,co[i]/pi^n,v))));
    for(i=0,p-1,my(t=g+i*pi^h);
      for(j=0,3,listput(out,t+j*pi^(h+1)));
      if(!subst(P,x,i),listput(new,t))));centers=Vec(new));Vec(out);
};
two(j,cert=0)={
  my(D=[91,28,5957][j],K=bnfinit(y^3-D,1));
  my(v=[-999,46657,47385],c=v[j],ab=vecextract(v,7-2^(j-1)),k=2*(ab[1]+ab[2]-2*c)/(ab[1]-ab[2]));
  my(E=ellminimalmodel(ellinit([0,9,0,-6*(k-2),(k-2)^2])));
  \\ Complete the square in the minimal equation, scaling x by four.
  my(f=x^3+E.b2*x^2+8*E.b4*x+16*E.b6,R=rnfinit(K,f,1),L=bnfinit(R.polabs,1));
  my(a=rnfeltreltoabs(R,Mod(x,f)),b=rnfeltup(R,Mod(y,K.pol)));
  if(poldegree(L.pol)!=9,error("division algebra"));
  print("case, discriminant, class group ",[j,L.disc,L.cyc]);
  if(cert && (!bnfcertify(L) || !bnfcertify(K)),error("field certification"));
  my(ps=Set(Vec(factor(abs(2*poldisc(f)))[,1])));
  for(i=1,#L.gen,my(fa=idealfactor(L,L.gen[i]));ps=setunion(ps,Set(vector(matsize(fa)[1],h,fa[h,1][1]))));
  my(S=concat(vector(#ps,i,idealprimedec(L,ps[i]))),SK=concat(vector(#ps,i,idealprimedec(K,ps[i]))));
  my(U=bnfunits(L,S)[1]);
  U=vector(#U,i,my(A=U[i]);A[,2]=lift(Mod(1,2)*A[,2]);nfbasistoalg(L,nffactorback(L,A)));
  my(ns=vector(#U,i,rnfeltnorm(R,rnfeltabstorel(R,U[i]))),test=matrix(0,#U));
  forprime(p=3,47,foreach(idealprimedec(K,p),v,my(pi=nfbasistoalg(K,idealappr(K,v)),bid=idealstar(K,v,1,2));
    test=matconcat([test;Mat(vector(#U,i,twolog(K,v,pi,bid,ns[i])))])));
  my(rts=nfeltembed(L,a),re=L.sign[1]);
  if(re==3,my(order=vecsort(rts[1..3],,1),which=order[1]);
    my(mid=floor((rts[which]+rts[order[2]])/2));
    if(sum(i=1,3,nfeltsign(L,a-mid,[i])[1]<0)!=1 || nfeltsign(L,a-mid,[which])[1]>=0,error("real root isolation"));test=matconcat([test;Mat(vector(#U,i,Mod(nfeltsign(L,U[i],[which])[1]<0,2)))]));
  foreach(SK,v,
    my(p=v[1],V=select(w->w[1]==p && idealval(L,subst(lift(nfbasistoalg(K,v[2])),y,b),w)>0,S));
    if(!#V,error("missing place"));
    my(pis=vector(#V,i,nfbasistoalg(L,idealappr(L,V[i]))),bids=vector(#V,i,idealstar(L,idealpow(L,V[i],if(p==2,2*V[i][3]+1,1)),1,2)));
    my(W=Mat(vector(#U,i,concat(vector(#V,h,Vec(twolog(L,V[h],pis[h],bids[h],U[i]))))~)));
    my(goal=#V-1+if(p==2,v[3]*v[4],0),M=matrix(matsize(W)[1],0));
    my(pi=nfbasistoalg(K,idealappr(K,v)));
    for(i=1,350,if(matrank(M)==goal,break);
      my(t=nfbasistoalg(K,vector(3,h,random(65)-32)~)*pi^(random(9)-4),yy=subst(f,x,t));
      if(!yy || !nfislocalpower(K,v,yy,2),next);
      my(z=subst(lift(t),y,b)-a);
      M=matimage(matconcat([M,concat(vector(#V,h,Vec(twolog(L,V[h],pis[h],bids[h],z))))~])));
    if(matrank(M)<goal && v[4]==1,foreach(clusterpoints(K,v,pi,f),t,
      if(matrank(M)==goal,break);
      my(yy=subst(f,x,t));if(!yy || !nfislocalpower(K,v,yy,2),next);
      my(z=subst(lift(t),y,b)-a);
      M=matimage(matconcat([M,concat(vector(#V,h,Vec(twolog(L,V[h],pis[h],bids[h],z))))~]))));
    if(matrank(M)<goal,print("incomplete at ",[p,v[3],v[4],matrank(M),goal]));
    if(matrank(M)>goal,error("local dimension"));
    if(matrank(M)==goal,test=matconcat([test;if(goal,matker(M~)~*W,W)])));
  print("two-Selmer upper ",#U-matrank(test)," certified field data ",cert);
  #U-matrank(test);
};
