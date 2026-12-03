\\ Exact pure-word replay and projective residue certificates.
\\ Set pureWordList to a GP vector of signed index triples before loading.
default(nbthreads,1);
default(parisizemax,"500M");
{
  my(N=17,U=vector(N),V=vector(N),table=vector(N));
  U[1]=V[1]=1;
  table[1]=[[1],[1],[1],[1],[1],[1]];
  for(i=1,N-1,
    my(A=numerator(U[i]),B=denominator(U[i]),C=numerator(V[i]),D=denominator(V[i]));
    my(L=if(i==1,3*x,(C-D)*B),M=if(i==1,2*(x+1),(A-B)*D));
    my(Q=x*M^2*B,P=(x+1)*L^2*B-x*M^2*(A+B));
    U[i+1]=P/Q;
    my(A1=numerator(U[i+1]),B1=denominator(U[i+1]),qU=Q/B1);
    my(QY=M*B1,PY=L*(B1-A1)-QY);
    V[i+1]=PY/QY;
    my(C1=numerator(V[i+1]),D1=denominator(V[i+1]),qV=QY/D1);
    if(qU*A1!=P || qV*C1!=PY, error("multiple cancellation"));
    table[i+1]=[Vecrev(A1),Vecrev(B1),Vecrev(C1),Vecrev(D1),Vecrev(qU),Vecrev(qV)];
  );
  print(table);
  pureOrdinates=V;
}
{
  my(V=pureOrdinates,words=0,factors=0);
  foreach(pureWordList,w,
    my(a=abs(w[1]),b=abs(w[2]),c=abs(w[3]), e=sign(w[1]*w[2]), h=sign(w[1]*w[3]));
    my(F=1+(1+x)*(e*V[a]*V[b]+h*V[a]*V[c]+e*h*V[b]*V[c]));
    my(A=numerator(F), D=denominator(F), fa=factor(A), roots=List(), modular=List());
    my(scalar=content(A)*sign(pollead(A)), q=denominator(V[a])*denominator(V[b])*denominator(V[c])/D);
    if(factorback(fa)*scalar!=A,error("factorization"));
    for(j=1,matsize(fa)[1],
      my(g=fa[j,1],d=poldegree(g),witness=0,m=fa[j,2]);
      if(d==1,
        my(root=-polcoef(g,0)/polcoef(g,1));
        if(denominator(root)!=1,error("nonintegral linear root"));
        for(i=1,m,listput(roots,root));
        next);
      factors++;
      forprime(p=2,997,
        if(pollead(g)%p && #polrootsmod(g,p)==0, witness=p; break));
      if(!witness,error("no projective test prime"));
      for(i=1,m,listput(modular,[witness,Vecrev(g)]));
    );
    words++;
    print([w,Vec(roots),Vec(modular),[scalar,Vecrev(D),Vecrev(q)]]);
  );
  if(words!=184 || factors!=252,error("unexpected census"));
}
quit
