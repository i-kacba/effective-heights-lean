\\ Numerical spectral check on exact integer value tables with real cube roots.
default(nbthreads, 1);
default(realprecision, 42);
e2(v)=v[1]*v[2]+v[1]*v[3]+v[2]*v[3];

pair(A,B,h,k,D)={
  my(r=A/B, a=numerator(r), b=denominator(r));
  my(P,Q,E,na=sqrtnint(a,3), nb=sqrtnint(b,3));
  if(na^3==a && nb^3==b,
    E=ellinit([0,0,0,0,16*D*B^2]);
    P=[4*B*na/nb,4*h*B]; Q=[4*B,4*k*B];
    if(!ellisoncurve(E,P) || !ellisoncurve(E,Q),error("rational mark"));
    return(ellheight(E,P,Q)/2));
  my(K=nfinit(x^3-a*b^2),theta=Mod(x,K.pol)/b);
  E=ellinit([0,0,0,0,16*D*B^2],K);
  P=[4*B*theta,4*h*B]; Q=[4*B,4*k*B];
  if(!ellisoncurve(E,P) || !ellisoncurve(E,Q),error("cubic mark"));
  ellheight(E,P,Q)/6;
};

probe(m)={
  my(P=vector(3,i,m[3*i-2]), Q=vector(3,j,m[1]-m[j]));
  my(S=vecsum(P)-vecsum(Q), D=(e2(P)-e2(Q))^2-4*S*(vecprod(P)-vecprod(Q)));
  my( A=vector(9), L=vector(9));
  for(k=1,9,
    my(i=(k-1)\3, j=(k-1)%3);
    my(r=prod(c=0,2,if(c==j,1,m[3*i+c+1])), c=prod(a=0,2,if(a==i,1,m[3*a+j+1])));
    A[k]=r*c; L[k]=r+c-S*m[k];
    if(L[k]^2-4*A[k]!=D,error("Heron identity")));
  my(G=matrix(9,9));
  for(i=1,9,for(j=i,9,G[i,j]=pair(A[i],A[j],L[i],L[j],D);G[j,i]=G[i,j]));
  my(ev=vecsort(qfjacobi(G)[1]));
  my(f=factor(abs(D)), d=sign(D)*prod(i=1,matsize(f)[1],f[i,1]^(f[i,2]%6)));
  if(prod(i=1,matsize(f)[1],f[i,1]^f[i,2])!=abs(D) || sum(i=1,matsize(f)[1],!isprime(f[i,1])),error("D factors"));
  my(ts=apply(a->4*a/D,A), common=0., common_fg=0., total=vector(9,i,log(max(abs(numerator(ts[i])),denominator(ts[i])))/6));
  for(i=1,matsize(f)[1],
    my(p=f[i,1], k=vecmin(apply(t->max(0,-valuation(t,p))/6,ts)));
    common+=k*log(p);
    if(p>=5 && k>valuation(d,p)/6,common_fg+=k*log(p)));
  common+=vecmin(apply(t->log(max(1,abs(t)))/6,ts));
  my(L0=log(vecmax(m))/3, third=ev[7]);
  [third/(2*L0),third,log(abs(d))/L0,common,common_fg,vecmax(total)-common,ev[1],D,vecmax(m)];
};

run(name,data)={
  if(!#data,return());
  my(v=apply(probe,data));
  print(name," count=",#v," ratio=",[vecmin(apply(t->t[1],v)),vecmax(apply(t->t[1],v))],
        " lambda3=",[vecmin(apply(t->t[2],v)),vecmax(apply(t->t[2],v))],
        " min ell/L=",vecmin(apply(t->t[3],v))," small=",sum(i=1,#v,v[i][3]<1/10),
        " K=",[vecmin(apply(t->t[4],v)),vecmax(apply(t->t[4],v))],
        " max Kfg=",vecmax(apply(t->t[5],v))," max excess=",vecmax(apply(t->t[6],v)),
        " min lambda9=",vecmin(apply(t->t[7],v)));
  print(name," smallest ratio case=",v[vecsort(apply(t->t[1],v),,1)[1]]);
};

run("unit-class algebraic",algebraic_controls);
run("eight-cube completions",archive_controls);
quit;
