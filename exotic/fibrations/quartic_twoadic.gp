\\ Local arithmetic at the two unramified factors of F at 2.
read("quartic_points.gp");
p4val(z,p)={my(x=lift(z));if(type(x)!="t_POL",return(valuation(x,p)));
  vecmin(apply(c->valuation(c,p),Vec(x)))};
p4coords(z,h,p)=vector(h,j,polcoef(lift(z),j-1))~;
p4mul(n,Q)={
  my(P=Q,bits=binary(n));
  for(i=2,#bits,
    my(s=3*P[1]^2/(2*P[2]),x=s^2-2*P[1]);P=[x,s*(P[1]-x)-P[2]];
    if(bits[i],s=(P[2]-Q[2])/(P[1]-Q[1]);x=s^2-P[1]-Q[1];P=[x,s*(P[1]-x)-P[2]]));P;
};
p4log(Q,B,M,h)={
  if(#Q==1,return(vector(h)~));
  my(P=p4mul(M,Q),t=-P[1]/P[2],v=p4val(t,2));if(v<2 || p4val(P[1],2)!= -2*v || p4val(P[2],2)!= -3*v,error("outside formal chart"));
  \\ The first nonlinear term has degree seven; the total error has valuation >= 6*v.
  my(V=p4coords(t,h,2));if(vecmin(apply(c->padicprec(c,2),V))<40 || 6*v<40,error("formal-log accuracy"));
  V+vector(h,j,O(2^40))~;
};
p4cube(x,g,h)={
  my(v=p4val(x,2));if(v%3,return([]));my(u=x/2^v);
  my(F=ffgen(Mod(1,2)*liftall(g),'b),red=subst(liftall(lift(u)),y,F));
  my(a=red^if(h==1,1,5)); \\ 3*5 = 1 mod 7 in F_8^*.
  my(r=Mod(qffpoly2(a,F,h),g));
  for(i=1,7,r=(2*r+u/r^2)/3);
  \\ The derivative of the unit cube is a unit. Retain only verified digits.
  my(digits=min(120,p4val(r^3-u,2)));
  if(digits<80,error("local cube-root precision"));
  r+=Mod(Polrev(vector(h,j,O(2^digits)),y),g);
  [r*2^(v/3)];
};
qffpoly2(t,v,h)={
  my(H=matrix(h,h,i,j,trace(v^(i+j-2))),V=vector(h,i,trace(t*v^(i-1)))~);
  Polrev(lift(H^-1*V),y);
};
p4factor(K,prec)={
  my(v=factorpadic(K.pol,2,prec)[,1]);
  vector(2,i,my(h=poldegree(v[i]));y^h+sum(j=0,h-1,polcoef(v[i],j)*y^j));
};
p4vec(K,m,fac,Z,M,ispoint=0)={
  my(V=List());foreach(fac,f,
    my(h=poldegree(f),G=Mod(y,f),Q);
    if(ispoint,Q=apply(z->fqsub(z,G),Z),
      my(a=3*m[5],b=fqsub(m[7],G),c=fqsub(m[6],G),u=fqsub(m[4],G),w=p4cube((c-a*Z^3)/b,f,h));
      if(!#w,return([]));Q=[-4*a*b*Z*w[1]/u^2,4*a*b*(2*a*Z^3-c)/u^3]);
    my(L=p4log(Q,fqsub(m[2],G),M,h));foreach(L,co,listput(V,co)));
  Vec(V)~;
};
p4lambda(K,m,fac,points,M)={
  my(V=Mat(apply(P->p4vec(K,m,fac,P,M,1),points)));
  my(L=vector(4,j,(-1)^j*matdet(vecextract(V,15-2^(j-1),7))));
  my(e=vecmin(apply(x->valuation(x,2),L)));
  print("minor valuation ",e," column minimum valuations ",vector(3,i,vecmin(apply(x->valuation(x,2),Vec(V[,i])))));
  my(A=L/2^e);if(vecmin(apply(x->padicprec(x,2),A))<22,error("annihilator precision")); A;
};
p4integral(K,i,J)={
  my(m=quarticmodel(K,i),fac=p4factor(K,180),pts=qbasis(K,i),M=2^8*3^2);
  my(lam=p4lambda(K,m,fac,pts,M),f1=fac[1],f3=fac[2],g1=Mod(y,f1),g3=Mod(y,f3));
  my(a=3*m[5],b1=lift(fqsub(m[7],g1)),c1=lift(fqsub(m[6],g1)),u1=lift(fqsub(m[4],g1)),b=fqsub(m[7],g3),c=fqsub(m[6],g3),u=fqsub(m[4],g3));
  my(k=(valuation(b1,2)-2)/3,base=2^k,e=b1/(2^(3*k)*c1),s=b1/(2^(3*k)*(c-c1)),Z=lift(p4cube(c1/a,f1,1)[1]),W=p4cube((c-c1)/b,f3,3)[1]);
  my(A=-u1/(2*a*base*Z^2),B=-u*Z*e/(2*b*W^2),vA=valuation(A,2),vB=p4val(B,2),coeff=vector(3*J+4));
  for(j=0,J,
    my(Aj=binomial(-2/3,j)*(-e)^j, Bj=sum(l=0,j,binomial(-2/3,l)*(-e)^l*binomial(-2/3,j-l)*s^(j-l)));
    coeff[3*j+2]=lam[1]*A*Aj/(3*j+1);
    coeff[3*j+4]=lam[2..4]*p4coords(B*Bj,3,2)/(3*j+3));
  if(valuation(e,2)!=1 || p4val(s,2)!=2 || vA!= -1 || vB!=1,error("series bounds"));
  coeff[1]=-sum(j=2,#coeff,coeff[j]*base^(j-1));
  print("case, base, scalar valuations, lambda mod 4096 ",[i,base,[vA,vB],lift(Mod(1,4096)*liftall(lam))]);
  [coeff,base,vA,vB];
};
p4at(K,m,fac,v,M)={
  my(a=3*m[5],g=Mod(y,fac[1]),b=lift(fqsub(m[7],g)),c=lift(fqsub(m[6],g)),k=(valuation(b,2)-2)/3);
  my(z=polcoef(lift(p4cube((c-b*(v/2^k)^3)/a,fac[1],1)[1]),0,y));
  my(V=List());for(i=1,2,my(G=Mod(y,fac[i]),bi=fqsub(m[7],G),ci=fqsub(m[6],G),u=fqsub(m[4],G));
    my(w=if(i==1,v/2^k,p4cube((ci-a*z^3)/bi,fac[2],3)[1]));
    my(Q=[-4*a*bi*z*w/u^2,4*a*bi*(2*a*z^3-ci)/u^3]);
    foreach(p4log(Q,fqsub(m[2],G),M,poldegree(fac[i])),co,listput(V,co)));
  Vec(V)~;
};
p4badcoeff(i)={
  my(K=qfield(),m=quarticmodel(K,i),P=qsat(K,m[1],qbasis(K,i)),F=p4integral(K,i,36),V=F[1]);
  if(vecmin(apply(c->padicprec(c,2),V))<18,error("integral precision"));
  my(f=Polrev(vector(#V,j,lift(Mod(polcoef(liftall(V[j]),0,y),2^18))),x));
  if(Mod(1,2)*f!=Mod(1,2)*(x+x^4),error("unexpected reduction"));
  my(r=if(i==2,0,1));for(j=1,17,if(subst(f,x,r)%2^(j+1),r+=2^j));
  if(subst(f,x,r)%2^18 || r!=if(i==2,130644,170869),error("lift"));
  my(fac=p4factor(K,180),M=2^8*9,cols=Mat(apply(Q->p4vec(K,m,fac,Q,M,1),P)),Z=p4at(K,m,fac,r,M));
  Z+=vector(4,j,O(2^25))~;
  my(sig=matinverseimage(cols[1..3,],Z[1..3]));
  if(#sig!=3 || vecmin(apply(c->padicprec(c,2),sig))<2,error("coefficient precision"));
  my(c4=lift(Mod(1,4)*liftall(sig)));
  if(c4!=(if(i==2,[2,3,0],[0,1,2])~),error("coset"));
  print("extra root mod 2^18, MW coset mod 4, minimum coefficient precision ",[r,c4,vecmin(apply(c->padicprec(c,2),sig))]);
  my(good=p4at(K,m,fac,F[2],M),gs=matinverseimage(cols[1..3,],good[1..3]));
  [P,c4,r,lift(Mod(1,4)*liftall(gs))];
};
