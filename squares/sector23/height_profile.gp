\\ Replay for PART2. No search is used in a proof.
default(realprecision,85);
ck(b,s)=if(!b,error(s));
Ecurve(d)=ellinit([-d^2,0]);
hh(E,P)=ellheight(E,P)/2;

\\ The real part of the normalized local height (X > 1).
localreal(x)={
  my(u=x*1.,s=log(u)/2,w=1/4);
  for(k=1,130,
    s+=w*log(1+1/u^2);
    u=(u^2+1)^2/(4*u*(u^2-1)); w/=4
  ); s
};
globalx(x)=localreal(x)+log(denominator(x))/2;
chord(u,v,yp)=((u+v)*(u*v-1)-2*yp)/(u-v)^2;
realpair(u,v,ysign)={
  my(t=ysign*sqrt((u^3-u)*(v^3-v)));
  (localreal(chord(u,v,t))-localreal(chord(u,v,-t)))/2
};
\\ Heights over Qbar. Distinct ordinate characters give orthogonality.
gram(d,xx)={
  my(G=matrix(3,3),rad=vector(3,i,xx[i]*(xx[i]^2-d^2)));
  for(i=1,3,
    G[i,i]=globalx(xx[i]/d);
    for(j=i+1,3,
      my(t); if(issquare(rad[i]*rad[j],&t),
        my(u=xx[i]/d,v=xx[j]/d,z=t/d^3);
        G[i,j]=(globalx(chord(u,v,z))-globalx(chord(u,v,-z)))/4;
        G[j,i]=G[i,j]
      )
    )
  ); G
};
minor2(G,i,j)=G[i,i]*G[j,j]-G[i,j]^2;
topminor(G)={
  my(s=vecsort([1,2,3],(i,j)->sign(G[j,j]-G[i,i])));
  minor2(G,s[1],s[2])
};
inputs()={
  my(b=139/500,h=13/12,x=23/100-1/200,y=2-h-1/200,z=h-1/200);
  ck(x*y*z-b^2*(x+y+z+2*b)==7039161/10^9,"spectral certificate");
  ck(4/9-(7/12)^2==5/48 && 6^3<2^8,"minor constants");
  ck((13/12)^2<3*(63/100)^2 && 19/125+63/500==b,"pair cap");
  ck(8/(sqrt(3)*log(1201))<0.652 && 4*log(2)/(sqrt(3)*log(1201))<0.226,"absolute floor");
  my(E=Ecurve(34),A=ellmul(E,[-16,120],2),B=ellmul(E,[-2,48],2));
  for(q=3,7,
    my(T=elladd(E,ellmul(E,A,2),ellmul(E,B,q)),G=ellheightmatrix(E,[A,B,T])/2);
    my(c=[2,q,-1],f=log((1225)^2+1224^2)/4);
    ck(ellsub(E,elladd(E,ellmul(E,A,2),ellmul(E,B,q)),T)==[0],"rational relation");
    ck(q<=2*G[3,3]/(sqrt(3)*f),"genuine coefficient floor");
    for(i=1,3, for(j=i+1,3,
      my(k=6-i-j,t=(c[k]^2*G[k,k]-c[i]^2*G[i,i]-c[j]^2*G[j,j])/(2*c[i]*c[j]));
      ck(abs(G[i,j]-t)<1.e-65,"full-support inverse")
    ))
  );
  my(m=425^2,d=138600,s=41496,ed=Ecurve(d),es=Ecurve(s));
  \\ Identify every complete crossing directly, including an off-centre column.
  my(n=0);
  for(i=-1,1,for(j=-1,1,
    my(u=m+i*s,v=m+j*d,ys=u*(u^2-d^2),zs=v*(v^2-s^2),py,qy);
    if(issquare(ys,&py) && issquare(zs,&qy),
      ck(ellisoncurve(ed,[u,py]) && ellisoncurve(es,[v,qy]),"crossing points");
      ck(hh(ed,[u,py])+hh(es,[v,qy])>=log(425)-(i*j<0)*log(2)/2,"crossed heights");
      n++
    )
  ));
  print("Bremner complete crossing pairs: ",n); ck(n==2,"crossing control")
};

\\ Evaluate f_q(T)/f_q(-T), div(f_q)=q(P)-([q]P)-(q-1)(O).
\\ Vertical factors and line normalizations cancel in the ratio.
miller(E,P,q,T)={
  my(Q=P,r=1);
  for(k=1,q-1,
    my(s=if(k==1,(3*P[1]^2+E.a4)/(2*P[2]),(Q[2]-P[2])/(Q[1]-P[1])));
    my(yline=P[2]+s*(T[1]-P[1]));
    r*=(T[2]-yline)/(-T[2]-yline); Q=elladd(E,Q,P)
  ); r
};
\\ Interpolate a function of pole order at most q+1 at O with a q-fold
\\ zero at P. Its last zero is -[q]P. This uses no group addition.
interpolated(E,P,q,T)={
  my(xp=P[1]+'z,yp=P[2]*sqrt((xp^3+E.a4*xp)/P[2]^2+O('z^q)));
  my(nx=(q+1)\2+1,terms=vector(q+1,i,if(i<=nx,xp^(i-1),xp^(i-nx-1)*yp)));
  my(K=matker(matrix(q,q+1,i,j,polcoef(terms[j],i-1,'z))));
  ck(matsize(K)==[q+1,1],"unique interpolating function");
  my(a=sum(i=1,nx,K[i,1]*T[1]^(i-1)),b=sum(i=nx+1,q+1,K[i,1]*T[1]^(i-nx-1))*T[2]);
  (a+b)/(a-b)
};
near(q,doMiller)={
  my(d=4896,x0=145^2,E=Ecurve(d),P=[x0,127*145*161],Q=ellmul(E,P,q));
  my(X=Q[1],b=sqrtint(denominator(X)),m=x0*b^2,D=d*b^2,S=(X-x0)*b^2);
  my(t=abs(S),e=145*b,L=log(e),F=[m-S,m,m+S],N=[m-D,m,m+D]);
  ck(denominator(X)==b^2 && denominator(S)==1 && m>D+t && t%24==0,"positive integral chart");
  my(v=1/17,step=4*v*(1-v^2)/(1+v^2)^2);
  ck(step==d/x0 && ellmul(Ecurve(step),[1,P[2]/145^3],q)[1]==X/x0,"curve parameter and moving middle");
  for(j=-1,1,ck(issquare(x0+j*d) && issquare(X+j*d),"six genuine squares"));
  my(g=vector(3,i,gcd(D,F[i])),gg=vector(3,j,gcd(t,N[j])));
  ck(g==[1,b^2,1] && gcd(t,b)==1 && gcd(m,gcd(D,t))==1,"actual contents");
  ck(vector(3,j,issquare(gg[j]))==[1,1,1],"column contents square");
  for(i=1,3,for(j=1,3,ck((F[i]+(j-2)*D)%(g[i]*gg[j])==0,"crossing divisibility")));
  my(K=log(D/prod(i=1,3,g[i]))/2,J=log(t/prod(j=1,3,gg[j]))/2);
  my(G=gram(D,F),B=gram(t,N),sg=sign(Q[2]));
  ck(abs(G[2,2]-hh(E,P))<1.e-65 && abs(G[3,3]-q^2*hh(E,P))<1.e-60,"elliptic multiples");
  ck(norml2(G*[0,q,-sg]~)<1.e-100,"exact-profile Gram numerical");
  ck(J>.23*L && K<=2*(L+log(2)/2)/(q*sqrt(3)),"depth window");
  ck(q^2*log(1201)/4<L+log(2)/2,"two-support square-root bound");
  ck(topminor(G)>5*L^2/48 && topminor(B)>5*L^2/48,"both top minors");
  ck(matsize(B)==[3,3] && vecmin(qfjacobi(B)[1])>L/200,"opposite spectral gap");
  for(i=1,3,for(j=1,3,
    ck(G[i,i]+B[j,j]>=L-(sign(S)*(i-2)*(j-2)<0)*log(2)/2,"cross on six-square data");
    if(i!=j,
      ck(abs(G[i,j])<=J/2+log(6*m/t)/4-log(2)/6,"deficient pairing cap");
      ck(abs(B[i,j])<=K/2+log(6*m/D)/4-log(2)/6,"opposite pairing cap")
    )
  ));
  my(Tx=2*x0-X,fy=Tx*(Tx^2-d^2));
  ck(!issquare(fy),"missing row product nonsquare");
  if(doMiller,
    my(T=[Tx,sqrt(fy*1.)],r=miller(E,P,q,T));
    my(delta=realpair(Tx/d*1.,X/d*1.,sg)-q*realpair(Tx/d*1.,x0/d*1.,1));
    ck(abs(log(abs(r))+2*delta)<1.e-44,"Miller vs archimedean local heights");
    my(U=Mod('y,'y^2-fy),r0=miller(E,P,q,[Tx,U]));
    ck(lift(r0)!=1 && lift(r0)!=-1 && norm(r0)==1,"nonsplit exact obstruction");
    ck(r0==interpolated(E,P,q,[Tx,U]),"exact independent Miller cross-check")
  );
  print("q=",q,", S sign=",sign(S),", log e=",L*1.,", K_D/L=",K/L*1.,", K_S/L=",J/L*1.,", smallest opposite eigenvalue/L=",vecmin(qfjacobi(B)[1])/L)
};
iferr(inputs(); near(7,1); near(29,0); near(55,0),err,print(err); quit(1));
print("All assertions passed."); quit

