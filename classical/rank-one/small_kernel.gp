\\ Integer fractions and cancellation witnesses for the Lean checker.
\\ The pureMultiples input contains the six checked multiplication fractions.
default(nbthreads,1);
default(parisizemax,"500M");

intFraction(f) = {
  my(a=numerator(f),b=denominator(f));
  my(s=lcm(concat(apply(denominator,Vecrev(a)),apply(denominator,Vecrev(b)))));
  [s*a,s*b]
};

{
  foreach([2,3], family,
    my(t=if(family==2,x^3,x^2-1),k=t^2*(t+1)^3);
    my(X=t*(t+1),Y=t*(t+1)^2,E=ellinit([0,k]),G=[X,Y]);
    my(e=-x^2*(t+1),m=t*x^3,T=if(family==2,[e,0],[0,m]));
    my(allowed=if(family==2,[-1,0,2],[-3,-1,0,1,3]), cache=Map());
    my(tab=matrix(12,family,i,j,
      my(n=if(i<=6,i-7,i-6), u=pureMultiples[abs(n)], j0=j-1);
      my(A=X*subst(Polrev(u[1]),x,t),B=subst(Polrev(u[2]),x,t));
      my(C=sign(n)*Y*subst(Polrev(u[3]),x,t),D=subst(Polrev(u[4]),x,t));
      my(raw=if(j0==0,[C,D],if(family==2,
        [-3*e^2*C*B^2,D*(A-e*B)^2],
        my(h=if(j0==1,m,-m));[h*(C-3*h*D),C+h*D])));
      my(red=intFraction(raw[1]/raw[2]),q=raw[2]/red[2]);
      if(denominator(q)!=1 || q*red[1]!=raw[1],error("table cancellation"));
      my(P=elladd(E,ellmul(E,G,n),ellmul(E,T,j0)));
      if(#P!=2 || P[2]!=red[1]/red[2],error("shifted ordinate table"));
      [red[1],red[2],q]));
    print([family,vector(12,i,vector(family,j,apply(Vecrev,tab[i,j])))]);
    foreach(smallWordList,w,
      forvec(o=vector(3,j,[0,family-1]),
        if(o==[0,0,0],next);
        my(F=vector(3,j,tab[if(w[j]<0,w[j]+7,w[j]+6),o[j]+1]));
        my(A=vector(3,j,F[j][1]),B=vector(3,j,F[j][2]));
        my(Q=k*prod(i=1,3,B[i]),P=Q+A[1]*A[2]*B[3]+A[1]*A[3]*B[2]+A[2]*A[3]*B[1]);
        my(f=intFraction(P/Q), q=Q/f[2], N=f[1], fa=factor(N), lin=List(), mods=List());
        if(!N || denominator(q)!=1 || N*q!=P,error("trace cancellation"));
        my(s=sign(pollead(N))*content(N));
        if(factorback(fa)*s!=N,error("factorization"));
        for(i=1,matsize(fa)[1],
          my(g=fa[i,1], power=fa[i,2], d=poldegree(g), p0);
          if(d==1,
            my(root=-polcoef(g,0)/polcoef(g,1));
            if(!setsearch(Set(allowed),root),error("unexpected small shifted root"));
            listput(lin,[root,power]);
            next);
          if(!mapisdefined(cache,g,&p0),
            p0=0;
            forprime(p=2,997,if(pollead(g)%p && #polrootsmod(g,p)==0,p0=p;break));
            if(!p0,error("missing projective prime"));
            mapput(cache,g,p0));
          listput(mods,[p0,power,Vecrev(g)]);
        );
        print([family,w,o,s,Vecrev(f[2]),Vecrev(q),Vec(lin),Vec(mods)]);
      )
    );
  );
}
quit
