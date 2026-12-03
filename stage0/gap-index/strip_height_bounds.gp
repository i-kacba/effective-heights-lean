\\ Exact degree and homogeneous height loss for the four low index words.
default(nbthreads,1);
g = 1-t^3;
E = ellinit([0,0,0,0,-432*g^2]);
P = [12*g/(1-t),36*g*(1+t)/(1-t)];
reading(k) = {my(Q=ellmul(E,P,k)); [(Q[2]-36*g)/(6*Q[1]),(Q[2]+36*g)/(6*Q[1])]};
coeffden(p) = if(p==0,1,lcm(vector(poldegree(p)+1,j,denominator(polcoef(p,j-1)))));
coeffnorm(p) = if(p==0,0,sum(j=0,poldegree(p),abs(polcoef(p,j))));

forms(word) = {
  my(f=concat(apply(k->reading(k),word)), w=1, G, c=0, den=1);
  for(j=1,#f,w=lcm(w,denominator(f[j])));
  f=apply(p->p*w,f); G=f[1];
  for(j=2,#f,G=gcd(G,f[j]));
  f=apply(p->simplify(p/G),f);
  for(j=1,#f,den=lcm(den,coeffden(f[j])));
  f=apply(p->p*den,f);
  for(j=1,#f,c=gcd(c,content(f[j])));
  apply(p->p/c,f);
};

certificate(f) = {
  my(G=f[1], coeff=vector(#f), d, den=1, s=0);
  coeff[1]=1;
  for(j=2,#f,
    if(poldegree(G)==0,break);
    d=gcdext(G,f[j]);
    for(i=1,j-1,coeff[i]*=d[1]);
    coeff[j]=d[2]; G=d[3];
  );
  if(poldegree(G),error("base point"));
  coeff=apply(p->simplify(p/G),coeff);
  if(sum(i=1,#f,coeff[i]*f[i])!=1,error("Bezout failure"));
  for(j=1,#f,den=lcm(den,coeffden(coeff[j]));s+=coeffnorm(coeff[j]));
  [den,s];
};

{for(i=1,4,
  w=[[1,2,3],[1,2,4],[1,3,4],[2,3,4]][i];
  f=forms(w); D=vecmax(apply(poldegree,f));
  if(D!=[12,16,24,24][i],error("degree mismatch"));
  A=certificate(apply(p->simplify(t^D*subst(p,t,1/t)),f));
  B=certificate(f);
  loss=ceil(lcm(A[1],B[1])*B[2]);
  if(type(loss)!="t_INT",error("nonintegral height constant"));
  if(loss!=[522,96843,75059638,115456965][i],error("height constant mismatch"));
  print(w," degree ",D," Bezout denominators ",A[1]," ",B[1]," height loss ",loss);
)};
quit();
