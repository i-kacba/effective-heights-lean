\\ Three-isogeny rank bounds for six covering cubics over the same quartic field.
default(nbthreads,1);
qlog(K,v,pi,bid,z)={
  my(n=idealval(K,z,v));
  Mod(1,3)*concat([n]~,ideallog(K,z/pi^n,bid));
};
qrank(K,B)={
  B*=denominator(content(lift(B)))^3;
  my(E=ellinit([0,B^2],K),Ep=ellinit(ellisogeny(E,[0,B],1),K));
  my(S=idealfactor(K,6*B)[,1],U=bnfunits(K,Vec(S))[1]);
  U=vector(#U-1,i,nfbasistoalg(K,nffactorback(K,U[i])));
  my(test=matrix(0,#U),cval=-K.sign[2]);
  foreach(S,v,
    my(p=v[1],a=elllocalred(E,v),b=elllocalred(Ep,v),pi=nfbasistoalg(K,idealappr(K,v)));
    my(u=3*nfbasistoalg(K,a[3][1])/nfbasistoalg(K,b[3][1]));
    my(c=a[4]/b[4]*(p^v[4])^idealval(K,u,v));
    if(c!=3^valuation(c,3),error("ratio")); cval+=valuation(c,3);
    my(mu=if(p==3,(v[3]%2==0) && issquare(nfmodpr(K,-3/pi^v[3],v)),(p^v[4])%3==1));
    my(target=valuation(c,3)+mu,k=if(p==3,2*v[3]+1,1));
    my(bid=idealstar(K,idealpow(K,v,k),1,3),W=Mat(vector(#U,i,qlog(K,v,pi,bid,U[i]))));
    if(idealval(K,2*B,v)==0,test=matconcat([test;Mat(W[1,])]));
    if(target==matsize(W)[1],next);
    my(M=matimage(Mat(qlog(K,v,pi,bid,2*B))));
    for(i=1,1000,if(matrank(M)==target,break);
      my(unit=nfbasistoalg(K,vector(4,j,random(25)-12)~)); if(!unit || idealval(K,unit,v),next);
      my(yy=B*((-1)^random(2)+unit*pi^(random(11)-5)),z=(yy-B)*(yy+B));
      if(!z || vecsum(lift(qlog(K,v,pi,bid,z))),next);
      M=matimage(matconcat([M,qlog(K,v,pi,bid,yy-B)])));
    if(p==3 && matrank(M)<target,
      for(h=-4,9,for(l=1,3^k-1,if(l%3,
        my(unit=sum(j=0,k-1,(floor(l/3^j)%3)*pi^j));
        foreach([-1,1],sg,my(yy=B*(sg+unit*pi^h),z=(yy-B)*(yy+B));
          if(z && !vecsum(lift(qlog(K,v,pi,bid,z))),M=matimage(matconcat([M,qlog(K,v,pi,bid,yy-B)])))));
        if(matrank(M)==target,break(2)))));
    if(matrank(M)>target,error("local image"));
    if(matrank(M)==target,test=matconcat([test;if(target,matker(M~)~*W,W)]),
      print("omitted restriction at ",v[1..4]," attained/required ",[matrank(M),target])));
  my(sh=#U-matrank(test));
  [sh,cval,2*sh-cval];
};
{
  my(K=bnfinit(y^4-12*y^3+57*y^2-135*y+162,1),b=Mod(y,K.pol));
  if(!bnfcertify(K) || K.no!=2 || #nfroots(K,x^2+x+1),error("field"));
  my(cases=[[1,3-b],[2,6-b],[2,-6-b],[4,12-b],[36,-b],[1/9,1/3]],expected=[[2,2,2],[3,3,3],[3,3,3],[2,3,1],[2,2,2],[2,2,2]]);
  for(i=1,#cases,my(v=cases[i]);setrand(87);my(out=qrank(K,4*(3*v[1])*v[2]*b));
    if(out!=expected[i],error("unexpected rank bound"));
    print("d, delta, [dual Selmer upper, log ratio, rank upper] ",[v[1],lift(v[2]),out]));
}
