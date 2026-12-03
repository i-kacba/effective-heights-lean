\\ Quartic-field covers of h^3=t^6+(t+1)^3-1. Global and local cube classes.
default(nbthreads,1);
flog(K,v,pi,bid,x)={
  my(n=idealval(K,x,v));lift(Mod(1,3)*concat([n]~,ideallog(K,x/pi^n,bid)));
};
same(sig,row)={
  for(i=1,#sig,if(type(row[i])!="t_INT" && sig[i]!=row[i],return(0)));1;
};
sieveplace(K,beta,U,d,L,p,H)={
  my(V=idealprimedec(K,p),nv=#V,pi=vector(nv,i,nfbasistoalg(K,idealappr(K,V[i]))));
  my(k=vector(nv,i,if(p==3,2*V[i][3]+1,1)));
  my(bid=vector(nv,i,idealstar(K,idealpow(K,V[i],k[i]),1,3)));
  my(sig=vector(nv,i,Mat(vector(#U,j,flog(K,V[i],pi[i],bid[i],U[j])))));
  my(rows=List(),lo=0,hi=0);
  while(vecmin(vector(nv,i,idealval(K,beta,V[i])-(3*lo*V[i][3]+idealval(K,3*d,V[i]))-k[i]))<0,lo--);
  while(vecmin(vector(nv,i,3*hi*V[i][3]+idealval(K,3*d,V[i])-idealval(K,beta,V[i])-k[i]))<0,hi++);
  foreach([3*d,-beta],x,listput(rows,vector(nv,i,flog(K,V[i],pi[i],bid[i],x))));
  for(h=lo+1,hi-1,for(u=1,p^H,if(u%p,
    my(x=3*d*(u*p^h)^3-beta, precision=valuation(3*d,p)+3*h+H);
    my(r=vector(nv,i,if(idealval(K,x,V[i])+k[i]<=precision*V[i][3],
       flog(K,V[i],pi[i],bid[i],x),0)));
    if(!setsearch(Set(Vec(rows)),r),listput(rows,r)))));
  select(e->my(s=vector(nv,i,lift(Mod(1,3)*sig[i]*e)));sum(j=1,#rows,same(s,rows[j])),L);
};
covers()={
  my(K=bnfinit(y^4-12*y^3+57*y^2-135*y+162,1),beta=Mod(y,K.pol));
  if(!bnfcertify(K) || K.no!=2 || K.tu[1]!=2 || K.index!=27,error("unexpected quartic field"));
  my(S=concat(idealprimedec(K,2),idealprimedec(K,3)),U=bnfunits(K,S)[1]);
  U=vector(#U-1,i,nfbasistoalg(K,nffactorback(K,U[i])));
  print("generators ",lift(U));
  foreach([1,2,4,36,1/9],d,
    my(L=List());
    for(j=0,3^#U-1,my(e=digits(j,3));e=concat(vector(#U-#e),e)~;
      if(ispower(d*prod(i=1,#U,nfeltnorm(K,U[i])^e[i]),3),listput(L,e)));
    L=Vec(L);my(counts=[#L]);
    foreach([2,3,7,13,19,31,37,43,61,73,761],p,
      L=sieveplace(K,beta,U,d,L,p,if(p==2,4,if(p==3,4,1)));counts=concat(counts,#L));
    my(D=if(d==1,[3-beta],if(d==2,[6-beta,-6-beta],if(d==4,[12-beta],if(d==36,[-beta],[1/3])))));
    if(#D!=#L,error("unexpected class count"));
    foreach(D,delta,if(sum(j=1,#L,#nfroots(K,x^3-delta/prod(i=1,#U,U[i]^L[j][i])))!=1,error("representatives")));
    print("d ",d," sizes ",counts," exponent vectors ",L));
};
covers();
