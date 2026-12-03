/* Small exact checks of the all-odd written proof. Invoking ellxn and using
   symbolic chords compute the same rational map by different identities. */
chord_x(q)={
  my(f=x^3-x, X=x, Y=1, slope, Z);
  for(k=2,q,
    slope=if(k==2, (3*x*x-1)/(2*f), (Y-1)/(X-x));
    Z=f*slope^2-X-x;
    Y=slope*(x-Z)-1;
    X=Z
  );
  X
};

check_word(q)={
  my(E=ellinit([-1,0]), pair=ellxn(E,q), N=pair[1], B=pair[2], R=N/B,
     r=q*q, Q=vector(3), P, p0, c, u4, a=2-r, b=(r^3-r)/5);
  if(R!=chord_x(q), error("symbolic chord check"));
  if(poldegree(N)!=r || poldegree(B)!=r-1 || pollead(N)!=1 || pollead(B)!=r,
     error("degree calculation"));
  if(subst(R,x,-x)!=-R || poldegree(gcd(N,B))!=0, error("parity or gcd"));
  if(polcoeff(B,2)/polcoeff(B,0)!=r*(r-1)/6, error("denominator jet"));
  if(polcoeff(R+O(x^5),3)!=(r-r^3)/5, error("multiplication jet"));
  for(j=-1,1,
    Q[j+2]=((2*x+j)*B-N)/(x+j);
    if(type(Q[j+2])!="t_POL" || poldegree(Q[j+2])!=r-1, error("private divisor degree"));
    if(poldegree(gcd(Q[j+2], deriv(Q[j+2]))) || poldegree(gcd(Q[j+2], x*(x^2-1))),
       error("non-simple or non-private branch"));
    for(k=-1,j-1,
      if(poldegree(gcd(Q[j+2],Q[k+2])), error("overlap of branch blocks")));
    for(e=-1,1,
      if(subst(Q[j+2],x,e)!=if(e+j==0,2-r,1)*subst(B,x,e), error("torsion evaluation")))
  );
  P=vecprod(Q);
  p0=subst(P,x,0);
  c=polcoeff(P,2)/p0;
  if(c!=b/a+1-a^2+r*(r-1)/2, error("total polynomial jet"));
  u4=-4*c-3*(r-1);
  if(u4!=4*r*(r*r-1)/(5*(r-2))+(r-1)*(2*r-15) || u4<=0, error("rotation check"));
  if(subst(P,x,1)/p0!=2^(3*(r-1)/2), error("octahedral check"));
  for(scale=1,3,
    my(d=1/(5*r*scale), eta=d*subst(R,x,1/d)-1/r);
    if(eta<=r*d^2/6 || eta>=r*d^2/3, error("reflected-row bound"))
  );
  print([q, poldegree(P)+3, 24*r-31, (r-5)/4, (r-9)/8, u4]);
};

print("[odd q, branch places, root genus, middle-square genus, quadratic descent genus, rotation coefficient]");
forstep(q=3,9,2,check_word(q));

{
  my(k=7,q=5,n=0,A,B,alpha=101/100);
  for(i=1,12,
     if(k*k-2*q*q != -1 || q%4 != 1, error("Pell recurrence"));
     forstep(sign=-1,1,2,
        A=(2*q-1+sign*k)/2; B=(2*q-1-sign*k)/4;
        if(denominator(B)==1 && issquare(A) && issquare(B) && 4*A*B==(q-1)^2,
           n++;break)
     );
     [k,q]=[3*k+4*q,2*k+3*q]
  );
  if(n!=12,error("Pell boundary square"));
  if((9/8)^4>=2 || (5/4)^5>=4 || (5/9)^2<=1/(4*(15/16)^3)
     || alpha^-2*(1/(5*alpha^4)-1/324)<=1/6 || alpha^4/4>=1/3
     || (6*(2/3+1/9))^2>=27, error("real gap constants"));
  print("12 Pell boundary squares and both real gap bounds checked")
}
quit;
