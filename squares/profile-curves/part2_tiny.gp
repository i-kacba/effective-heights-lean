\\ Recompute logarithms using an odd-degree model and five separate tiny integrals.
default(nbthreads,1);
aa=(5*x^2-2*x+1)*(x^4-12*x^3-26*x^2+52*x+1);
bb=(x^2-2*x+5)*(x^4+52*x^3-26*x^2-12*x+1);
hh=2*bb^2-aa^2;
prec=9; modu=3^prec;
pp=z^6+2*z^5+z^2+2*z+1;
alg=Mod(Mod(1,modu)*z,pp*Mod(1,modu)); alg0=alg^0;
lift3(v)=Mod(liftall(v),pp*Mod(1,3));
unR(a)=Mod(liftall(a),pp*Mod(1,modu));
invR(a)={my(c=unR(1/lift3(a)));for(j=1,5,c*=2-a*c);c};
poly3(f)=sum(i=0,poldegree(f),lift3(polcoef(f,i))*x^i);
pinv(f,s)={
  my(c=lift(1/Mod(poly3(f),poly3(s))));
  c=sum(i=0,poldegree(c),unR(polcoef(c,i))*x^i);
  for(j=1,5,c=(c*(2-c*f))%s);
  c
};
fromint(n)=subst(Pol(digits(n,3)),x,alg);
rootlift(f,a)={my(g=deriv(f));for(j=1,5,a-=subst(f,x,a)*invR(subst(g,x,a)));a};
al=rootlift(hh,alg);
curve=sum(j=0,11,polcoef(subst(hh,x,x+al),12-j)*x^j);
if(poldegree(curve)!=11 || subst(hh,x,al)!=0,error("Weierstrass chart"));
monic(f)=f*invR(pollead(f));
red(U,V)={
  while(poldegree(U)>5,U=monic((curve-V^2)\U);V=(-V)%U);
  if((curve-V^2)%U,error("Mumford divisor"));
  [U,V]
};
plus(D,E)={
  my(u=D[1],v=D[2],s=E[1],w=E[2],g=((w-v)*pinv(u,s))%s);
  red(u*s,v+u*g)
};
twice(D)={
  my(u=D[1],v=D[2],g=(((curve-v^2)\u)*pinv(2*v,u))%u);
  red(u^2,v+u*g)
};
pointadd(D,P)={
  my(u=D[1],v=D[2],a=P[1],b=P[2],k=(b-subst(v,x,a))*invR(subst(u,x,a)));
  red(u*(x-a),v+k*u)
};
oddpoint(t,v)={my(a=invR(t-al));[a,v*a^6]};

\\ Choose a degree-five divisor with split support, avoiding nonunits in interpolation.
getbase(seed)={
  my(roots=Map(),pts=List(),U=x^0*alg0,V=x^0*alg0*0);
  for(k=0,728,my(t=fromint(k));mapput(roots,liftall(lift3(t*t)),t));
  for(i=0,728,
    my(t=fromint((seed+41*i)%729),Y0,a,b);
    if(!mapisdefined(roots,liftall(lift3(subst(hh,x,t))),&Y0)||lift3(Y0)==0||lift3(t-al)==0,next);
    for(j=1,5,Y0=(Y0+subst(hh,x,t)*invR(Y0))/2);
    [a,b]=oddpoint(t,Y0);
    V+=U*(b-subst(V,x,a))*invR(subst(U,x,a)); U*=x-a;
    listput(pts,[t,Y0,a]);
    if(#pts==5,return([[U,V],Vec(pts)]))
  );
  error("insufficient base support")
};
tiny(t,y,dlt)={
  my(c=vector(21),h0=subst(hh,x,x+t),out=vector(5));
  my(d3=Mod(liftall(dlt)/3,pp*Mod(1,modu)));
  c[1]=invR(y);
  for(n=1,20,
    my(q=sum(i=0,min(n,12),polcoef(h0,i)*sum(j=0,n-i,if(j>=n||n-i-j>=n,0,c[j+1]*c[n-i-j+1]))));
    c[n+1]=-q*invR(2*y)
  );
  for(k=0,4,for(j=1,20,
    my(e=valuation(j,3));
    out[k+1]+=sum(i=0,min(k,j-1),binomial(k,i)*t^(k-i)*c[j-i])*d3^j*(3^(j-e))/(j/3^e)
  ));
  out
};
calc(pair,seed,n)={
  my(B=getbase(seed),base=B[1],pts=B[2]);
  my(P=oddpoint(pair[1]*alg0,pair[2]*alg0),D=pointadd(base,P),bits=binary(n),logs=vector(5));
  for(i=2,#bits,
    D=plus(twice(D),[base[1],-base[2]]);
    if(bits[i],D=pointadd(D,P))
  );
  for(i=1,5,
    my(t=pts[i][1],y=pts[i][2],a=pts[i][3]);
    if(lift3(subst(D[1],x,a))!=0,error("base failed to return"));
    my(b=rootlift(D[1],a),h=al+invR(b)-t);
    if(lift3(subst(D[2],x,b)*invR(b)^6-y)!=0,error("wrong branch"));
    logs+=tiny(t,y,h)
  );
  apply(q->liftall(q),logs)
};
pts=[[0,7],[1,64],[4,23183],[-1,512]]; seeds=[4,6,3,4];
expected=[[12246,7908,3195,10332,18690],[7176,3195,2805,3381,18069],[17253,13206,1392,6873,13182],[2448,14040,15888,2937,7785]];
n=2*subst(hyperellcharpoly(hh*Mod(1,3)),x,1);
{if(n!=3128,error("reduction order"));
for(i=1,4,
  if(subst(hh,x,pts[i][1])!=pts[i][2]^2,error("rational point"));
  my(val=calc(pts[i],seeds[i],n));
  if(val!=expected[i],error("logarithm"));
  print("point ",pts[i]," logarithm mod ",modu,": ",val)
)};

