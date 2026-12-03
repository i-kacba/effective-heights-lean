\\ Six short integral Mordell models. The rational parameter on each is z.
qfield()=nfinit(y^4-y^3+y^2+3);
quarticmodel(K,i)={
  my(g=Mod(y,K.pol),be=3+3/g,cases=[[1,3-be],[2,6-be],[2,-6-be],[4,12-be],[36,-be],[1/9,1/3]]);
  my(scales=[g^3-g^2+g,2*g^3-2*g^2+2*g,-2*g^3+2*g^2-2*g-6,2*g^3-2*g^2-4*g,6*g^2-6*g+6,-(g^2+g)/3]);
  my(d=cases[i][1],a=3*d,b=-cases[i][2],u=scales[i],B=4*a*b*be/u^3,M=8*a^2*b,E=ellinit([0,B^2],K));
  [E,B,M/u^3,u,d,be,b];
};

\\ Formal logarithm modulo an inert good prime, in trace coordinates.
fqdouble(P)={
  my(X=P[1],Y=P[2],Z=P[3],M=3*X^2,S=4*X*Y^2,N=M^2-2*S);
  [N,M*(S-N)-8*Y^4,2*Y*Z];
};
fqadd(P,Q)={
  my(X=P[1],Y=P[2],Z=P[3],H=Q[1]*Z^2-X,R=Q[2]*Z^3-Y,N=R^2-H^3-2*X*H^2);
  [N,R*(X*H^2-N)-Y*H^3,Z*H];
};
fqmul(n,Q)={
  my(P=concat(Q,[Q[1]^0]),bits=binary(n));
  for(i=2,#bits,P=fqdouble(P);if(bits[i],P=fqadd(P,Q)));P;
};
fqsub(z,g)=subst(lift(z),y,g);
fqlocal(f,p,h)={
  my(v=ffgen(Mod(1,p)*f,'b),b=Mod(y,Mod(1,p^h)*f));[v,b,p,h];
};
fqinv(x,p,h)={
  my(a=x^(p^4-2));for(i=1,logint(h,2)+1,a=a*(2-x*a));a;
};
fqdisc(Q,N,loc)={
  my(v=loc[1],p=loc[3],P=fqmul(N,Q));
  if(Mod(1,p)*liftall(P[3])!=0 || Mod(1,p)*liftall(P[2])==0,error("formal parameter"));
  my(L=-liftall(P[1]*P[3]*fqinv(P[2],p,loc[4])));
  if(Mod(1,p)*L!=0,error("parameter outside maximal ideal"));
  fqsub(L/p,v);
};
fqcoords(t,v)=vector(4,j,trace(t*v^(j-1)))~;
fqlg(P,B,loc)={
  my(v=loc[1],Q=apply(z->fqsub(z,v),P),E=ellinit([0,fqsub(B,v)^2]),N=ellorder(E,Q));
  fqdisc(apply(z->fqsub(z,loc[2]),P),N,loc)/Mod(N/loc[3]^valuation(N,loc[3]),loc[3]);
};

\\ Exact 2-saturation. No F-rational two-torsion for the two rank-three curves.
qhalf(K,E,P)={
  my(B2=E.a6,U=P[1],roots=nfroots(K,x^4-4*U*x^3-8*B2*x-4*U*B2));
  foreach(roots,z,foreach(nfroots(K,x^2-(z^3+B2)),h,my(Q=[z,h]);if(ellmul(E,Q,2)==P,return(Q))));
  [];
};
qsat(K,E,points)={
  my(P=points,rep=1);
  while(rep,rep=0;
    for(mask=1,2^#P-1,my(Q=[0],idx=0);for(j=1,#P,if(bittest(mask,j-1),Q=elladd(E,Q,P[j]);idx=j));
      my(R=qhalf(K,E,Q));if(#R,P[idx]=R;print("saturated relation ",mask);rep=1;break)));
  P;
};

\\ Read explicit abscissa witnesses on y^2=x^3+B^2 or its isogenous partner.
fromwitness(K,m,s)={
  my(g=Mod(y,K.pol),z=Polrev(s[3..6],y)/s[2]^2+g*0,A=m[2]^2*if(s[1],-27,1));
  my(ys=nfroots(K,x^2-(z^3+A)));if(!#ys,return([]));my(h=ys[1]);if(pollead(lift(h))>0,h=-h);
  if(s[1],return([(z^3+4*A)/(9*z^2),h*(z^3-8*A)/(27*z^3)]));[z,h];
};
qwitnesses(i)={
  [
    [[1,1,0,-12,-12,-12],[0,1,-6,4,1,-3]],
    [[0,1,-11,-3,8,-6],[1,1,0,0,0,-3],[0,1,1,1,0,-1]],
    [[1,1,9,3,3,-3],[0,1,0,-4,-2,-2],[0,1,3,0,-1,-2]],
    [],
    [[0,1,-6,-3,-1,2],[1,1,9,-18,-15,-12]],
    [[0,1,-30,30,0,-6],[0,1,-18,10,-4,-2]]
  ][i];
};
qbasis(K,i)={my(m=quarticmodel(K,i));apply(s->fromwitness(K,m,s),qwitnesses(i))};
