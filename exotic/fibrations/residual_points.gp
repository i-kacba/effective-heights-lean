\\ Unconditional certificate for the rational points of h^3=t^6+(t+1)^3-1.
default(nbthreads,1);
read("residual_covers.gp");
read("quartic_ranks.gp");
read("quartic_disk.gp");
read("quartic_disks.gp");
read("quartic_twoadic.gp");
read("quartic_mws.gp");
{
  my(K=qfield(),p=43,loc=fqlocal(K.pol,p,2));
  if(!polisirreducible(Mod(1,p)*K.pol) || !polisirreducible(K.pol),error("field"));
  for(i=1,6,if(i==4,next);
    my(m=quarticmodel(K,i),P=qbasis(K,i),B=m[2],v=loc[1],card=ellcard(ellinit([0,fqsub(B,v)^2])));
    if(card%p==0 || #select(Q->!ellisoncurve(m[1],Q),P),error("rank setup"));
    my(A=Mat(apply(Q->fqcoords(fqlg(Q,B,loc),v),P)),r=[2,3,3,1,2,2][i]);
    if(matrank(A)!=r,error("rank lower bound"));
    print("case, card at 43, rank, logarithm matrix ",[i,card,r,lift(A)]);
    if(r==2,
      my(D=gooddisks(K,i,43)[1],target=if(i==1,[[1,0,[0]],[6,0,[33]],[36,0,[9]]],if(i==5,[[0,0,[0]]],[[43,0,[0]]])));
      if(D!=target,error("unresolved good disks")),
      if(ispower(abs(nfeltnorm(K,B)),3),error("two-torsion check"));
      my(out=p4badcoeff(i),bad=mwsprime(K,m,out[1],out[2],4,11),good=mwsprime(K,m,out[1],out[4],4,11));
      if(#bad[1] || !setsearch(good[1],if(i==2,1,10)),error("sieve or positive control"));
      print("bad coset, local z at 11 (11 = infinity), good control ",[out[2],bad[2],good[1]])));
  foreach([[-1,0],[-1/3,-8/9],[0,0],[1/3,10/9],[1,2]],P,
    if(P[2]^3!=P[1]^6+(P[1]+1)^3-1,error("listed point")));
  print("five affine points and one rational point at infinity");
}
