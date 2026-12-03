\\ Symbolic checks for the two surfaces and the integer constants in THEOREM.md.
fermat(a,b) = [12*(a^3+b^3)/(a+b),36*(a^3+b^3)*(a-b)/(a+b)];
twiceF(a,b) = [-b*(2*a^3+b^3)/(a^3-b^3),a*(a^3+2*b^3)/(a^3-b^3)];
f(x)=x^3-x;
dblx(x)=(x^2+1)^2/(4*f(x));
check()={
  my(D=a^3+b^3,p=fermat(a,b),q=twiceF(a,b),m=3*p[1]^2/(2*p[2]),xx=m^2-2*p[1]);
  if(p[2]^2!=p[1]^3-432*D^2,error("Fermat map"));
  if(p[1]^3/(-432*D^2)!=-4*(a^2-a*b+b^2)/(a+b)^2,error("boundary coordinate"));
  if(q[1]^3+q[2]^3!=D,error("second representation"));
  if(fermat(q[1],q[2])!=[xx,m*(p[1]-xx)-p[2]],error("Fermat doubling"));
  if(fermat(b,a)!=[p[1],-p[2]],error("Fermat inversion"));
  my(orbit=[-1/x,(x+1)/(x-1),(1-x)/(x+1)], roots=[0,1,-1]);
  for(i=1,3,
    my(e=roots[i],s=f(x)/(x-e)^2-x-e);
    if(orbit[i]!=s,error("2-torsion translation"))
  );
  if((3*x^2-1)^2/(4*f(x))-2*x!=dblx(x),error("congruent doubling"));
  my(v=List());
  for(i=0,2,for(j=-2,2,if((i>0 || j>0) && gcd(i,j)==1,listput(v,[i,j]))));
  if(#v!=8,error("primitive word enumeration"));
  print("Primitive sup-norm <=2, up to simultaneous sign: ",Vec(v));
  \\ A nonempty large-class diagonal on each surface. M521 is proved prime here;
  \\ on the congruent surface x=p, p divides p^3-p exactly once.
  my(p0=2^521-1);
  if(!isprime(p0),error("M521"));
  if(valuation(1+(p0-1)^3,p0)!=1 || valuation(f(p0),p0)!=1,error("witness class"));
  \\ A distinct positive taxicab pair of small height and two exact rational
  \\ points on the area-34 congruent curve also exercise the charts.
  if(1^3+12^3!=9^3+10^3,error("taxicab example"));
  if(48^2!=(-2)^3-34^2*(-2) || 120^2!=(-16)^3-34^2*(-16),error("area-34 points"));
  \\ A strictly positive, unordered-distinct large-class taxicab pair.
  my(p1=p0+888,R=6/5,k=R^2,K=(k^3-1)/3,t=p1/p0,
     l1=(t+K/t)/2,l2=(t-K/t)/(2*R),
     vline=[(1+l1)/2,(1-l1)/2,(k+l2)/2,(k-l2)/2]);
  if(!isprime(p1),error("second witness prime"));
  my(den=lcm(apply(denominator,vline)),aa=den*vline);
  aa=aa/content(aa);
  my(HH=vecmax(aa),D0=vline[1]^3+vline[2]^3);
  if(vecmin(aa)<=0 || vecsort(aa[1..2])==vecsort(aa[3..4]) ||
      D0!=vline[3]^3+vline[4]^3,error("distinct positive representations"));
  if(valuation(D0,p0)!=-2 || valuation(D0,p1)!=-2 ||
      HH^3>=(p0*p1)^4 || HH<=2^300,error("taxicab sector"));
  print("Distinct positive taxicab pair: certified height and two-prime class lower bound.");
  \\ Two different triangles in the stronger class sector.
  my(t0=10000,xx=(t0^2+2)/(t0^2-1),zz=xx+1,ww=xx*(xx+1)*t0*(xx-1),
     N=3*(t0^2+2)*(2*t0^2+1)*(t0^2-1),fac=factor(N));
  if(f(zz)*f(xx)!=ww^2 || factorback(fac)!=N,error("area pair"));
  for(i=1,matsize(fac)[1],if(!isprime(fac[i,1]),error("uncertified factor")));
  my(dc=prod(i=1,matsize(fac)[1],fac[i,1]^(fac[i,2]%2)),
     Hc=max(abs(numerator(xx)),denominator(xx))*max(abs(numerator(zz)),denominator(zz)));
  if(dc!=74074075185185174074074 || Hc!=2222222277777778 ||
      !issquare(N/f(xx)) || dc<Hc || Hc<=2^48,error("area sector"));
  if(setsearch(Set([xx,-1/xx,(xx+1)/(xx-1),(1-xx)/(xx+1)]),zz),error("area relation"));
  print("Distinct area pair: d=",dc,", H=",Hc,", no abscissa translation.");
  print("PASS: symbolic group laws, eight words, prime witnesses and sample points.")
};
iferr(check(),e,print(e);quit(1));
quit(0);

