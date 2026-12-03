\\ Dual three-isogeny descent over the three pure cubic fields.
default(nbthreads,1);
model(j)={
  my(sign=if(j>0,1,-1));j=abs(j);
  my(w=[-999,46657,47385],v=vecextract(w,7-2^(j-1)),a=v[1],b=v[2],c=w[j]);
  my(D=[91,28,5957][j],K=bnfinit(y^3-D,1),th=Mod(y,K.pol),fac,z,h,X,H,xi,V);
  if(!ispower((a-b)/D,3,&fac),error("wrong pure cubic field"));
  th*=fac;
  if(!ispower((45657-a)*(45657-b)/(45657-c),3,&z),error("wrong marked point"));
  h=2*45657-a-b-z^3; X=z/th; H=h/(a-b); xi=X+1/X; V=H*(X+sign)/X^2;
  my(s=2*(a+b-2*c)/(a-b)-2*sign, q=denominator(s), A=-3*sign*q,B=s*q^3);
  my(P=[q^2*s/(xi+2*sign),q^3*s*V/(xi+2*sign)^2],T=[0,B]);
  my(E=ellinit([0,A^2,0,2*A*B,B^2],K),Ep=ellinit(ellisogeny(E,T,1),K));
  if(!ellisoncurve(E,P),error("marked point off curve"));
  [K,E,Ep,A,B,P];
};
gdata(j)={
  my(m=model(j),K=m[1],E=m[2],Ep=m[3],A=m[4],B=m[5],P=m[6]);
  my(ps=Set(concat([3],Vec(factor(abs(2*B*(4*A^3-27*B)))[,1]))),S=List());
  for(i=1,#K.gen,my(fs=idealfactor(K,K.gen[i]));ps=setunion(ps,Set(vector(matsize(fs)[1],h,fs[h,1][1]))));
  my(cval=-1);
  foreach(ps,p,foreach(idealprimedec(K,p),v,
    if(B*2%p==0 || #select(g->idealval(K,g,v)>0,K.gen),listput(S,v));
    my(a=elllocalred(E,v),b=elllocalred(Ep,v),u=3*nfbasistoalg(K,a[3][1])/nfbasistoalg(K,b[3][1]));
    my(c=a[4]/b[4]*(p^v[4])^idealval(K,u,v));
    if(c!=3^valuation(c,3),error("local ratio"));
    cval+=valuation(c,3);
    print("place ",[p,v[3],v[4]]," dual ratio ",c)));
  print("global dual ratio log3 ",cval," generators ",#bnfunits(K,Vec(S))[1]-1," class group ",K.cyc);
  [K,E,Ep,A,B,P,ps,Vec(S),cval];
};

loclog(K,v,pi,bid,z)={
  my(n=idealval(K,z,v));
  Mod(1,3)*concat([n]~,ideallog(K,z/pi^n,bid));
};
sample(K,v,pi,bid,A,B,M,target)={
  my(p=v[1],prec=if(p==3,2*v[3]+3,3),id=idealpow(K,v,prec),res=nfmodprinit(K,v));
  my(k=min(idealval(K,A,v),idealval(K,B,v)\3), aa=A/pi^k,bb=B/pi^(3*k));
  my(z=Mod(y,K.pol));
  if(p==2,return(M));
  for(i=1,300,
    if(matrank(M)==target,break);
    my(t=nfbasistoalg(K,vector(3,j,random(65)-32)~)*pi^(random(9)-3));
    if(!t,next);
    my(D=t^3+(aa*t+bb)^2);
    if(!D,next);
    my(n=idealval(K,D,v)); if(n%2,next);
    my(unit=D/pi^n,f=nfmodpr(K,unit,res)); if(!issquare(f),next);
    my(r=nfbasistoalg(K,nfmodprlift(K,sqrt(f),res)));
    for(j=1,logint(prec,2)+2,r=nfbasistoalg(K,nfeltreduce(K,(r+unit/r)/2,id)));
    if(idealval(K,r^2-unit,v)<prec,error("bad local square root"));
    my(yp=r*pi^(n/2),g=yp-(aa*t+bb),h=-yp-(aa*t+bb));
    if(!g || (h && idealval(K,h,v)<idealval(K,g,v)),g=h);
    if(!g || idealval(K,g,v)+prec-2 >= n/2+prec,next);
    M=matimage(matconcat([M,loclog(K,v,pi,bid,g)])));
  M;
};
descent(j)={
  my(data=gdata(j),K=data[1],E=data[2],Ep=data[3],A=data[4],B=data[5],P=data[6],ps=data[7],S=data[8]);
  if(!bnfcertify(K),error("field certification"));
  my(U=bnfunits(K,S)[1]);U=vector(#U-1,i,nfbasistoalg(K,nffactorback(K,U[i])));
  my(test=matrix(0,#U));
  foreach(ps,p,foreach(idealprimedec(K,p),v,
    my(a=elllocalred(E,v),b=elllocalred(Ep,v),u=3*nfbasistoalg(K,a[3][1])/nfbasistoalg(K,b[3][1]));
    my(c=a[4]/b[4]*(p^v[4])^idealval(K,u,v),mu=if(p==3,v[3]==2,(p^v[4])%3==1));
    my(target=valuation(c,3)+mu,prec=if(p==3,2*v[3]+1,1));
    my(pi=nfbasistoalg(K,idealappr(K,v)),bid=idealstar(K,idealpow(K,v,prec),1,3));
    my(W=Mat(vector(#U,i,loclog(K,v,pi,bid,U[i]))));
    if(idealval(K,2*B,v)==0,test=matconcat([test;Mat(W[1,])]));
    if(target==matsize(W)[1],next);
    my(g=P[2]-A*P[1]-B);
    my(M=matimage(matconcat([loclog(K,v,pi,bid,2*B),loclog(K,v,pi,bid,g)])));
    if(matrank(M)<target,M=sample(K,v,pi,bid,A,B,M,target));
    print("place ",[p,v[3],v[4]]," known and required image ranks ",[matrank(M),target]);
    if(matrank(M)>target,error("local quotient mismatch"));
    if(matrank(M)==target,test=matconcat([test;if(target,matker(M~)~*W,W)]))));
  my(sh=#U-matrank(test));
  print("case ",j," dual Selmer upper dimension ",sh," MW upper ",2*sh-data[9]);
  [sh,2*sh-data[9]];
};
{
  my(ex=[[3,4],[1,3],[2,5]]);
  for(j=1,3,setrand(87);if(descent(j)!=ex[j],error("unexpected bound")));
}
