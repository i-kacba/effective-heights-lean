\\ Good-reduction certificate for the genus-four residual curve.
countC(p,n)={
  my(q=p^n, a=ffprimroot(ffgen(ffinit(p,n))), b=a^0, f, count=4);
  \\ At p = 1 mod 3 there are three infinity points and one point above t=0.
  for(i=1,q-1,
    f=b^6+(b+1)^3-1;
    count += if(f==0,1,if(f^((q-1)/3)==1,3,0));
    b*=a);
  count;
};
frobenius(p)={
  my(N=vector(4,i,countC(p,i)), s=vector(4,i,p^i+1-N[i]), a=vector(9));
  a[1]=1;
  for(i=1,4, a[i+1]=-sum(j=1,i,a[i+1-j]*s[j])/i);
  for(i=0,3,a[9-i]=a[1+i]*p^(4-i));
  my(P=Pol(a), factors=factor(polresultant(P,subst(P,x,x*y),x))[,1]);
  print([p,N,P,polisirreducible(P),vector(#factors,i,poliscyclo(factors[i]))]);
  P;
};
{
  my(f=x^6+(x+1)^3-1,P7=frobenius(7),P=frobenius(13));
  if(abs(poldisc(f))!=2^2*3^6*761,error("discriminant"));
  if(!polisirreducible(P),error("reducible characteristic polynomial"));
  my(R=polresultant(P,subst(P,x,x*y),x)/(y-1)^8,fac=factor(R)[,1]);
  if(!poldegree(R) || sum(i=1,#fac,poliscyclo(fac[i])),error("root of unity ratio"));
  if(gcd(subst(P7,x,1),subst(P,x,1))!=3,error("torsion bound"));
  foreach([1,2,3,4,5,10,11,14],d,
    my(E=ellinit([0,-432*d^2]),rank=ellrank(E),tor=elltors(E)[1]);
    if(rank[2] || tor!=if(d==1,3,if(d==2,2,1)),error("Fermat twist"));
    print("twist ",d," rank bounds ",rank[1..2]," torsion order ",tor));
}
