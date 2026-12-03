\\ Family of independent rational doubles on squarefree congruent-number twists.
\\ Indices through 11 use the squarefree model; larger indices need no integer factorisation.
ck(test,msg)=if(!test,error(msg));
coprime_part(a,b)={my(d);while((d=gcd(a,b))>1,a/=d);a};
hcoord(x)=log(max(abs(numerator(x)),denominator(x)));
rootden(P)={my(b);ck(issquare(denominator(P[1]),&b),"nonsquare denominator");b};

twopoints(t,a,b,u,v,N)={
  my(r=N/6, y=(a^2-4*b^2)^2*u*v/(3*b^3));
  [[r*(t^2+2),y],[r*(-2-16/t^2),8*y/t^3]]
};

checkpair(j,Q)={
  my(t2=Q[1]/3,t,a,b,u,v);
  ck(issquare(t2,&t),"first square class"); if(t<=2,return);
  a=numerator(t); b=denominator(t);
  ck(issquare(a^2+8*b^2,&u) && issquare((a^2+2*b^2)/3,&v),"other square classes");
  my(N=2*(a^2-4*b^2), E=ellinit([-N^2,0]), A=twopoints(t,a,b,u,v,N));
  ck(vecmin(vector(2,i,ellisoncurve(E,A[i]))),"halves off curve");
  my(R=vector(2,i,ellmul(E,A[i],2)), G=coprime_part(gcd(rootden(R[1]),rootden(R[2])),2*N));
  my(U=coprime_part(u*v,6));
  ck(G%U==0 && gcd(U,2*N)==1,"missing simultaneous pole");
  my(delta=log(2)/3, lo=vector(2,i,hcoord(R[i][1]/N)/2));
  my(Splus=elladd(E,R[1],R[2]),Sminus=ellsub(E,R[1],R[2]));
  ck(#Splus==2 && #Sminus==2,"dependent signs");
  my(cross=(hcoord(Splus[1]/N)-hcoord(Sminus[1]/N))/8);
  ck(lo[1]*lo[2]>(abs(cross)+delta/4)^2,"Gram lower bound");
  if(j<=11,
    my(n=core(N),k=sqrtint(N/n),En=ellinit([-n^2,0]),As=vector(2,i,[A[i][1]/k^2,A[i][2]/k^3]));
    ck(vecmin(vector(2,i,ellisoncurve(En,As[i]))),"squarefree halves");
    my(Rs=vector(2,i,ellmul(En,As[i],2)),gn=coprime_part(gcd(rootden(Rs[1]),rootden(Rs[2])),2*n));
    my(hs=sum(i=1,2,ellheight(En,Rs[i])/2));
    ck(N==n*k^2 && gn%G==0 && sum(i=1,2,lo[i])<=hs+1.e-25 && hs<=sum(i=1,2,lo[i])+2*delta,"normalization");
    print("squarefree j=",j," n=",n," g=",gn," heights=",precision(hs,8)," gamma(1/160,1/2)>=",precision(log(gn)-hs/160-log(n)/2,8)));
  my(H=hcoord(t),hsup=lo[1]+lo[2]+2*delta);
  print("j=",j," h(t)=",precision(H,8)," log good gcd >= ",precision(log(G),8)," log n <= ",precision(log(N),8),
        "  lower bound on gamma(eps=1/10000,kappa=.9959): ",precision(log(G)-hsup/10000-.9959*log(N),8))
};

fixedranktwo()={
  my(ns=[34,41,65,54426], count=0, best=-oo, data);
  for(i=1,#ns,
    my(n=ns[i],E=ellinit([-n^2,0]),rank=ellrank(E));
    ck(rank[1]==2 && rank[2]==2 && #rank[4]==2,"rank-two control");
    my(P=rank[4][1],Q=elladd(E,P,rank[4][2]));
    for(j=1,12,
      my(U=ellmul(E,P,2*j),V=ellmul(E,Q,2*j));
      my(g=coprime_part(gcd(rootden(U),rootden(V)),2*n));
      my(value=log(g)-(ellheight(E,U)+ellheight(E,V))/320-log(n)/2);
      count++; if(value>best,best=value; data=[n,j,g])));
  print("rank-two controls: ",count," pairs, largest gamma statistic ",precision(best,9)," at [n,j,g]=",data)
};

run()={
  fixedranktwo();
  my(E=ellinit([0,30,0,144,0]),Q=[3,27]);
  ck(ellmul(E,Q,2)[1]==25/4,"infinite-order witness");
  forstep(j=1,65,2,checkpair(j,ellmul(E,Q,j)))
};
iferr(run(),err,print(err);quit(1));
quit
