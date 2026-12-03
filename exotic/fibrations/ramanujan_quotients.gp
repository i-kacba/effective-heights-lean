\\ The ten elliptic isogeny classes and irreducibility tests for the remaining factors.
default(nbthreads,1);
line_roots=[-999,0,46657,47385];
line_class(n)={my(f=factor(abs(n)));prod(i=1,matsize(f)[1],f[i,1]^(f[i,2]%3))};

\\ Witness abscissae for y^2=x^3-432*d^2, in the order printed by the driver.
{
line_abscissae=[
  [148,444],[3108],[84],[15132,46657],[156,676],[156,1092],
  [21049,26481,301476,703444/25],[40404,455988],
  [40404,23569,427609/4],[26481,35308,2207244/49]
];
}

line_independent(d,X)={
  my(n=#X,M=matrix(0,n),places=List());
  if(ispower(432*d^2,3),error("rational two-torsion"));
  foreach(X,u,if(!issquare(u^3-432*d^2),error("abscissa is not a point")));
  forprime(p=5,2000,
    if(d%p==0 || prod(i=1,n,denominator(X[i]))%p==0,next);
    foreach(polrootsmod(x^3-432*d^2,p),a,
      my(v=apply(t->Mod(t,p)-a,X));if(prod(i=1,n,v[i])==0,next);
      my(row=matrix(1,n,i,j,Mod(!issquare(v[j]),2)),N=matconcat([M;row]));
      if(matrank(N)>matrank(M),M=N;listput(places,[p,lift(a)]));
      if(matrank(M)==n,return(Vec(places)))));
  error("insufficient characters modulo two");
};

line_elliptics()={
  my(V=line_roots,constants=List(),traces=List());
  for(i=1,3,for(j=i+1,4,listput(constants,V[j]-V[i])));
  for(k=1,4,my(t=vecextract(V,15-2^(k-1)));listput(constants,(t[2]-t[1])*(t[3]-t[1])*(t[3]-t[2])));
  my(ds=apply(line_class,Vec(constants)),ps=select(p->vecprod(ds)%p!=0,primes([5,160])));
  if(ds!=[37,5957,28,46657,65,91,125615,44252,67340,203021],error("cubic twists"));
  for(i=1,10,
    my(d=ds[i],E=ellinit([0,-432*d^2]),rank=ellrank(E),X=line_abscissae[i],places=line_independent(d,X));
    if(rank[2]!=#X,error("descent upper bound"));
    listput(traces,apply(p->ellap(E,p),ps));
    print("twist, rank, abscissae, independent mod-two characters ",[d,#X,X,places]));
  if(#Set(Vec(traces))!=10,error("isogeny classes indistinguishable"));
};

line_rank_one()={
  my(rows=[[5957,3108,121212,4,183],[28,84,504,21,15]],ps=[61,211]);
  foreach(rows,r,my(d=r[1],E=ellinit([0,-432*d^2]),G=r[2..3]);
    if(elltors(E)[1]!=1,error("rank-one torsion"));
    for(i=1,2,my(p=ps[i],cubes=Set(vector(p,j,(j-1)^3%p)));
      if(#select(s->prod(j=1,4,setsearch(cubes,(s-line_roots[j])%p)!=0),vector(p,j,j-1)),error("affine residue survives"));
      if(ellorder(ellinit(E[1..5],p),G)!=r[i+3],error("rank-one reduction order"))));
};

line_sextic(j)={
  my(V=line_roots,skip=(j-1)\3+1,k=(j-1)%3+1,B,C);
  if(skip<=4,
    my(t=vecextract(V,15-2^(skip-1)),c=t[k],v=vecextract(t,7-2^(k-1)),a=v[1],b=v[2]);
    B=2*(a+b-2*c); C=a-b,
    my(t=V[1..3],v=vecextract(t,7-2^(k-1)),d=V[4],a=d-v[1],b=d-v[2],c=d-t[k]);
    B=(4*a*b-2*(a+b)*c)/c^2; C=(a-b)/c);
  x^6+B*x^3+C^2;
};

line_quartic(i)={
  my(V=line_roots);
  if(i==5,return(prod(j=1,4,x-V[j])));
  x*prod(j=1,4,if(j==i,1,1+(V[i]-V[j])*x));
};
line_count(f,p,k)={
  my(q=p^k,v=ffgen(ffinit(p,k,y),'g),u=ffprimroot(v),w=v^0,count=q+1);
  \\ Each nonzero cube contributes two extra points, each noncube costs one.
  for(i=0,q-1,my(t=if(i==q-1,0*w,w),s=subst(f,x,t));
    if(s,count+=if(s^((q-1)/3)==1,2,-1));w*=u);
  count;
};
line_higher_factors()={
  my(ps=[43,61,103,19,19,19,61,31,31,79,31,31,19,19,19]);
  for(i=1,15,my(f=line_sextic(i),p=ps[i]);
    if(valuation(poldisc(f),p) || !polisirreducible(hyperellcharpoly(Mod(1,p)*f)),error("genus-two factor")));
  ps=[31,19,31,31,19];
  for(i=1,5,my(f=line_quartic(i),p=ps[i]);
    if(poldegree(f)!=4 || poldisc(f)*pollead(f)%p==0,error("bad Picard reduction"));
    my(N=vector(3,k,line_count(f,p,k)),s=vector(3,k,p^k+1-N[k]));
    my(a=-s[1],b=(s[1]^2-s[2])/2,c=(-s[1]^3+3*s[1]*s[2]-2*s[3])/6);
    my(P=x^6+a*x^5+b*x^4+c*x^3+p*b*x^2+p^2*a*x+p^3);
    if(!polisirreducible(P),error("genus-three factor"));
    print("Picard factor, prime, point counts ",[i,p,N]));
  print("ten elliptic isogeny classes; all fifteen genus-two and five genus-three factors are Q-simple");
};
line_elliptics();
line_rank_one();
line_higher_factors();
