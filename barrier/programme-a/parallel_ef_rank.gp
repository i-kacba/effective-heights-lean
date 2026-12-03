/* Rank-zero certificates for the three elliptic quotients of parallel E/F triples. */
{
  my(f=[(x+1)*(x^3+3*x^2-x+1), (x^2-x+1)*(x^2+3*x+1), (x+2)*(x^3-3*x-14)],
     expected=[5,4,3]);
  for(i=1,#f,
    if(poldegree(gcd(f[i],deriv(f[i])))!=0,error("quartic singular"));
    my(e=ellinit(ellfromeqn(y^2-f[i])), r=ellrank(e), tors=elltors(e),
       symbol=msfromell(e,1), value=mseval(symbol[1],symbol[2],[oo,0]),
       counts=vector(5,j,ellcard(ellinit(e,[7,13,17,19,23][j]))));
    if(r[2]!=0 || tors[1]!=expected[i],error("unexpected rank or torsion"));
    if(!value || gcd(counts)!=if(i==2,8,expected[i]),error("independent rank or torsion check failed"));
    if(i==2,
      my(g=x^3-x^2+12, half=(3*x^2-2*x)^2-4*g*(1+2*x));
      if(sum(j=1,matsize(factor(g))[1],poldegree(factor(g)[j,1])==1)!=1 || sum(j=1,matsize(factor(half))[1],poldegree(factor(half)[j,1])==1),error("extra two-primary torsion"));
      if(ellmul(e,[2,4],2)!=[-2,0],error("wrong generator"))
    );
    print([e.a1,e.a2,e.a3,e.a4,e.a6]," conductor ",ellglobalred(e)[1],
          " rank bounds ",r[1..2]," torsion ",tors[1],
          " modular symbol ",value," good counts ",counts)
  )
}
quit;
