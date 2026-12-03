\\ Quadratic twists (t^6+1)y^2=x^3+1. Run with gp -fq check.gp.
default(realprecision,60);

logheight(x) = log(max(abs(numerator(x)),denominator(x)));
logmax(x) = log(max(1,abs(x)));
numplus(t) = -2*t^3-3*t^2-2*t;
denplus(t) = t^4+2*t^3+2*t^2+2*t+1;
place(x,p) = if(x==0,0,max(0,-valuation(x,p))*log(p));

\\ Return h(x)/2 and its correction through j duplication steps.
\\ At finite p the coordinates a,b are integral and primitive.
approxheight(x,j) = {
  my(initial=logheight(x)/2, corr=0, a,b,f,g,arch,fin);
  for(i=1,j,
    a=numerator(x); b=denominator(x);
    f=a^4-8*a*b^3; g=4*b*(a^3+b^3);
    if(g==0,error("orbit reached infinity outside the chosen sample"));
    arch=log(max(abs(f),abs(g)))-4*log(max(abs(a),abs(b)));
    fin=sum(k=1,2,my(p=[2,3][k]); -min(valuation(f,p),valuation(g,p))*log(p));
    corr+=(arch+fin)/(2*4^i);
    x=f/g
  );
  if(abs(initial+corr-logheight(x)/(2*4^j))>1.e-48,error("telescoping mismatch"));
  [initial,initial+corr]
};

run() = {
  my(samples=[2,3,4,5,3/2,5/3,7/4,-7/3,11/7],j=6,
     lower=log(72)/6,upper=log(9)/6,mx=0,raw=0,baseerr=0,geo=0);
  for(k=1,#samples,
    my(t=samples[k],d=t^6+1,E=ellinit([0,d^3]),P=[d*t^2,d^2],
       Q=[d/t^2,d^2/t^3],S=elladd(E,P,Q),D=ellsub(E,P,Q),
       xs=[t^2,t^-2,numplus(t)/denplus(t),numplus(-t)/denplus(-t)],
       pts=[P,Q,S,D],h=vector(4),approx=vector(4),gr,ideal);
    if(!ellisoncurve(E,P)||!ellisoncurve(E,Q),error("mark off the curve"));
    if(S[1]!=d*xs[3] || D[1]!=d*xs[4],error("specialized boundary function"));
    for(i=1,4,
      my(x=xs[i],v=approxheight(x,j),exact=ellheight(E,pts[i])/2,
         localSum=logmax(x)/2);
      my(fa=factor(denominator(x)));
      for(z=1,matsize(fa)[1],localSum+=place(x,fa[z,1])/2);
      if(abs(localSum-v[1])>1.e-48,error("boundary decomposition"));
      if(exact-v[1] < -lower || exact-v[1] > upper,error("fixed-curve comparison"));
      if(exact-v[2] < -lower/4^j || exact-v[2] > upper/4^j,error("tail comparison"));
      raw=max(raw,abs(exact-v[1]));mx=max(mx,abs(exact-v[2]));
      h[i]=exact;approx[i]=v[2]
    );
    gr=ellheight(E,P,Q)/2;
    if(abs(gr-(h[3]-h[4])/4)>1.e-48,error("PARI normalization"));
    baseerr=max(baseerr,abs(gr-(approx[3]-approx[4])/4));
    ideal=logheight(t);geo=max(geo,max(abs(h[1]-ideal),abs(gr)));
  );
  print("PARI ",version(),", ",#samples," specializations, 4 points each, ",j," duplications");
  printf("max |canonical - boundary|                 %.10g\n",raw);
  printf("max |canonical - corrected boundary|       %.10g\n",mx);
  printf("max |pairing - corrected polarization|     %.10g\n",baseerr);
  printf("max sampled |diagonal - h(t)| or |pairing| %.10g\n",geo);
  printf("proved tail per height                     %.10g\n",lower/4^j);
  print("PASS")
};
iferr(run(),e,print(e);quit(1));
quit(0);

