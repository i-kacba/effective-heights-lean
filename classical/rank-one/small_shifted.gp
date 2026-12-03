\\ Exact symbolic certificates for shifted words of index at most six.
\\ Set smallWordList and emitCertificates before loading.
default(nbthreads,1);
default(parisizemax,"500M");

ratPair(q) = [numerator(q),denominator(q)];
coeffPairs(p) = apply(ratPair,Vecrev(p));

{
  foreach([2,3], family,
    my(t=if(family==2,x^3,x^2-1),k=t^2*(t+1)^3);
    my(E=ellinit([0,k]),G=[t*(t+1),t*(t+1)^2]);
    my(T=if(family==2,[-x^2*(t+1),0],[0,t*x^3]));
    my(allowed=if(family==2,[-1,0,2],[-3,-1,0,1,3]));
    if(ellmul(E,T,family)!=[0],error("incorrect torsion generator"));
    my(ys=matrix(12,family,i,j,
      my(n=if(i<=6,i-7,i-6),P=elladd(E,ellmul(E,G,n),ellmul(E,T,j-1)));
      if(#P!=2,error("generic pole in small shifted table"));
      P[2]));
    if(emitCertificates,
      print(["ordinates",family,vector(12,i,vector(family,j,
        [coeffPairs(numerator(ys[i,j])),coeffPairs(denominator(ys[i,j]))]))]));
    my(cases=0, roots=0, tests=0, cache=Map());
    foreach(smallWordList,w,
      forvec(o=vector(3,j,[0,family-1]),
        if(o==[0,0,0],next);
        my(Y=vector(3,j,ys[if(w[j]<0,w[j]+7,w[j]+6),o[j]+1]));
        my(F=(k+Y[1]*Y[2]+Y[1]*Y[3]+Y[2]*Y[3])/k);
        if(!F,error("zero small shifted numerator"));
        my(N=numerator(F),D=denominator(F),fa=factor(N),linear=List(),nonlinear=List());
        my(scalar=sign(pollead(N))*content(N));
        if(factorback(fa)*scalar!=N,error("incorrect small shifted factorization"));
        my(A=vector(3,i,numerator(Y[i])),B=vector(3,i,denominator(Y[i])));
        my(closedDen=k*prod(i=1,3,B[i]), cancel=closedDen/D);
        my(closedNum=closedDen+A[1]*A[2]*B[3]+A[1]*A[3]*B[2]+A[2]*A[3]*B[1]);
        if(type(cancel)=="t_RFRAC",error("non-polynomial cancellation factor"));
        if(N*cancel!=closedNum || D*cancel!=closedDen,error("incorrect small shifted cancellation"));
        for(i=1,matsize(fa)[1],
          my(g=fa[i,1],m=fa[i,2],d=poldegree(g),p0);
          if(d==1,
            my(root=-polcoef(g,0)/polcoef(g,1));
            if(!setsearch(Set(allowed),root),error("unexpected small shifted root"));
            roots++;
            listput(linear,[root,m]);
            next);
          if(!mapisdefined(cache,g,&p0),
            p0=0;
            forprime(p=2,997,
              if(pollead(g)%p && #polrootsmod(g,p)==0, p0=p; break));
            if(!p0,error("missing projective prime ",[family,w,o,g]));
            mapput(cache,g,p0)
          );
          tests++;
          listput(nonlinear,[p0,m,coeffPairs(g)]);
        );
        cases++;
        if(emitCertificates,print(["case",family,w,o,ratPair(scalar),coeffPairs(D),coeffPairs(cancel),Vec(linear),Vec(nonlinear)]));
      )
    );
    print(["summary",family,cases,roots,tests,#cache]);
  );
}
quit
