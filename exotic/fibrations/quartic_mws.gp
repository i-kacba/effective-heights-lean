\\ Necessary finite-reduction tests on a fixed 2-primary Mordell-Weil coset.
read("quartic_points.gp");
mwsprime(K,m,P,cfs,n,p)={
  my(fv=factormod(K.pol,p)[,1],live=vector(p+1,j,j-1),sizes=List());
  foreach(fv,g,
    if(poldegree(g)!=1,next);
    my(v=ffgen(g,'a),b=fqsub(m[7],v),c=fqsub(m[6],v),u=fqsub(m[4],v),a=3*m[5],E=ellinit([0,fqsub(m[2],v)^2]));
    my(ex=ellgroup(E)[1],mult=ex/gcd(ex,n));if(mult==ex,next);
    my(R=[0]);for(i=1,#P,R=elladd(E,R,ellmul(E,apply(z->fqsub(z,v),P[i]),cfs[i])));
    R=ellmul(E,R,mult);my(keep=List(),nr=gcd(3,p^poldegree(g)-1),mu=if(nr==3,ffprimroot(v)^((p^poldegree(g)-1)/3),v^0));
    for(z=0,p,my(inf=z==p,T=if(inf,-a/b,(c-a*z^3)/b),w);
      if(!ispower(T,3,&w),next);
      if(inf,if(#R==1,listput(keep,z));next);
      for(j=0,nr-1,my(Q=[-4*a*b*z*w*mu^j/u^2,4*a*b*(2*a*z^3-c)/u^3]);
        if(ellmul(E,Q,mult)==R,listput(keep,z);break)));
    live=setintersect(live,Vec(keep));listput(sizes,[lift(-polcoef(g,0)),ex,Vec(keep)]));
  [live,Vec(sizes)];
};
