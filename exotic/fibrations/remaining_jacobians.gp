\\ Four genus-ten subcovers on the surviving line, and their seven factors.
cubeclass(n)={my(F=factor(abs(n)));prod(i=1,matsize(F)[1],F[i,1]^(F[i,2]%3))};
rankE(n)={my(d=cubeclass(n),r=ellrank(ellinit([0,-432*d^2])));if(r[1]!=r[2],error("rank gap"));r[1]};
genus2(a,b,c,s)={
  my(T=x^6+2*(a+b-2*c)*x^3+(a-b)^2, G=0,z,y0,good=0);
  forprime(p=5,73,if(poldisc(T)%p, G=gcd(G,subst(hyperellcharpoly(Mod(1,p)*T),x,1))));
  if(G!=9,error("torsion bound"));
  if(!ispower((s-a)*(s-b)/(s-c),3,&z),error("expected cube"));
  y0=2*s-a-b-z^3;
  forprime(p=79,191,
    if(poldisc(T)%p && denominator(z*y0)%p && numerator(y0)%p,
      my(u=Mod(1,p)*x, Y=Mod(y0,p)*sqrt(subst(T,x,Mod(z,p)+u+O(x^18))/Mod(y0,p)^2));
      my(cols=concat(vector(10,i,u^(i-1)),vector(7,i,u^(i-1)*Y)));
      if(matrank(matrix(18,17,i,j,polcoef(cols[j],i-1)))==17,good=p;break)));
  if(!good,error("nontorsion certificate failed"));
  good;
};
{
  my(roots=[-999,0,46657,47385],known=[46656,45657,729,1]);
  for(skip=1,4,
    my(w=vecextract(roots,15-2^(skip-1)),d=[w[2]-w[1],w[3]-w[1],w[3]-w[2]]);
    my(r=concat(vector(3,i,rankE(d[i])),[rankE(vecprod(d))]));
    my(g=vector(3,k,my(v=vecextract(w,7-2^(k-1)));genus2(v[1],v[2],w[k],known[skip])));
    print("branch roots ",w," elliptic ranks ",r," genus-two jet primes ",g," rank lower bound ",vecsum(r)+3));
}

\\ Rational elliptic quotient used in the trace-zero description over a cubic field.
{
  my(w=[-999,46657,47385]);
  for(k=1,3,
    my(v=vecextract(w,7-2^(k-1)),a=v[1],b=v[2],c=w[k],s=2*(a+b-2*c)/(a-b)-2);
    my(E=ellminimalmodel(ellinit([0,9,0,-6*s,s^2])),r=ellrank(E));
    if(r[1]!=r[2],error("rational rank gap"));
    print("cubic field radicand ",cubeclass(b-a)," rational E ",E[1..5]," rank ",r[1]));
}
