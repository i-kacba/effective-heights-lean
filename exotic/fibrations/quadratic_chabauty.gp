\\ Endomorphism specialization at seven. Part II already certifies absolute simplicity at thirteen.
read("residual.gp");
{
  my(P=frobenius(7),L=x^2+5*x+7,M=x^6+7*x^5+30*x^4+95*x^3+210*x^2+343*x+343);
  if(P!=L*M || !polisirreducible(M) || gcd(P,deriv(P))!=1,error("factors"));
  my(R=polresultant(P,subst(P,x,x*y),x)/(y-1)^8,f=factor(R)[,1]);
  if(sum(i=1,#f,poliscyclo(f[i])),error("root of unity ratio"));
  print("ordinary multiplicity-one factor ",L,", discriminant ",poldisc(L));
}
