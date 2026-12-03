\\ Referee checks for general/gram-formula §3, "Class height and exceptional regimes", table (10),
\\ and for Theorem 1 (hhat = h(t)/(2q) + eps, -L_E <= eps <= U_E) on the three twist families.
\\ Run: nice -n 19 gp -fq lang.gp < /dev/null
default(realprecision, 50);

hgt(x) = log(max(abs(numerator(x)), denominator(x)));      \\ absolute log height of a rational
\\ signed m-th-power-free part of a nonzero integer
mfree(N, m) = { my(f=factor(N), r=sign(N)); for(i=1,#f~, if(f[i,1]!=-1, r*=f[i,1]^(f[i,2]%m))); r };
nontors(E,P) = (P != [0]) && ellorder(E,P) == 0;
hh(E,P) = ellheight(E,P)/2;     \\ canonical height, normalisation hhat ~ h(x)/2

\\ General constants of §1 for Y^2 = X^3 + A X + B0 (integral A, B0), by the Bezout recipe.
consts(A, B0) = {
  my(X='X, Z='Z, P1=X^4-2*A*X^2*Z^2-8*B0*X*Z^3+A^2*Z^4, P2=4*Z*(X^3+A*X*Z^2+B0*Z^3),
     mons3=[X^3,X^2*Z,X*Z^2,Z^3], lInf=1, lfin=Map(), uInf, Lc, Uc, cs, M, v, c);
  M=matrix(8,8); \\ unknowns: coefficients of C (4) and D (4); equations: coefficients of X^k Z^(7-k)
  for(j=1,4, my(pc=mons3[j]*P1, pd=mons3[j]*P2);
    for(k=0,7, M[k+1,j]=polcoef(polcoef(pc,k,X),7-k,Z); M[k+1,j+4]=polcoef(polcoef(pd,k,X),7-k,Z)));
  foreach([X^7, Z^7], T,
    v=vectorv(8,k, polcoef(polcoef(T,k-1,X),8-k,Z));
    c=matsolve(M, v);
    lInf=max(lInf, normlp(c,1));
    foreach(factor(denominator(content(c)))[,1], p, mapput(lfin, p, max(if(mapisdefined(lfin,p),mapget(lfin,p),1), p^(-valuation(content(c),p))))));
  uInf=max(1, max(normlp(Vec(subst(P1,Z,1)),1), normlp(Vec(subst(P2,Z,1)),1)));
  Lc=log(lInf); foreach(Mat(lfin)[,1], p, Lc+=log(mapget(lfin,p)));
  [Lc/6, log(uInf)/6]
};

\\ ---------- sextic family y^2 = x^3 + F, t = x^3/F, q = 3 ----------
sextic() = {
  my(L=log(72)/6, U=log(9)/6, mar=1e9, mVY=1e9, lo=1e9, hi=-1e9, n=0, nr=0, B=60);
  for(b=1,B, for(a=-B,B, if(a==0 || a==-b || gcd(a,b)!=1, next);
    my(N=a^2*b*(a+b)^3, d0=mfree(N,6), s=sqrtnint(N/d0,6), E, P, h, t);
    if(N%d0, error("d0 does not divide N")); if(s^6*d0!=N, error("class"));
    E=ellinit([0,d0]); P=[a*(a+b)/s^2, a*(a+b)^2/s^3];
    if(!ellisoncurve(E,P), error("point")); if(!nontors(E,P), next);
    h=hh(E,P); t=P[1]^3/d0; if(t!=a/b, error("t"));
    lo=min(lo,h-hgt(t)/6); hi=max(hi,h-hgt(t)/6);
    mar=min(mar, h-((log(abs(d0))-3*log(2))/36-L));
    mVY=min(mVY, h-(log(abs(d0))/36-0.2262)); n++));
  \\ independent points: small search on sixth-power-free b
  forstep(k=-2999,3000,7, if(k==0 || mfree(k,6)!=k, next);
    my(E=ellinit([0,k]), pts=ellratpoints(E,300), got=0);
    foreach(pts, P, if(!nontors(E,P), next);
      my(h=hh(E,P), t=P[1]^3/k, a=numerator(t), bb=denominator(t), N=a^2*bb*(a+bb)^3);
      if(N%k, error("class divisibility fails at b=",k));
      lo=min(lo,h-hgt(t)/6); hi=max(hi,h-hgt(t)/6);
      mar=min(mar, h-((log(abs(k))-3*log(2))/36-L)); mVY=min(mVY, h-(log(abs(k))/36-0.2262)); got=1);
    nr+=got);
  printf("sextic: %d parametric points, %d searched twists with a nontorsion point\n", n, nr);
  printf("  hhat - h(t)/6 in [%.5f, %.5f], Theorem 1 interval [%.5f, %.5f]\n", lo, hi, -L, U);
  printf("  min margin over (10): %.5f ; over Voutier-Yabuta log|b|/36 - 0.2262: %.5f\n", mar, mVY);
  if(lo< -L || hi> U || mar<=0 || mVY<=0, error("sextic"));
};

\\ ---------- quartic family y^2 = x^3 + F x, t = x^2/F, q = 2 ----------
quartic() = {
  my(L=log(32)/6, U=log(8)/6, mar=1e9, mVY=1e9, lo=1e9, hi=-1e9, n=0, nr=0, B=60);
  for(b=1,B, for(a=-B,B, if(a==0 || a==-b || gcd(a,b)!=1, next);
    my(N=a*b*(a+b)^2, d0=mfree(N,4), s=sqrtnint(N/d0,4), E, P, h, t);
    if(N%d0, error("d0 does not divide N"));
    E=ellinit([d0,0]); P=[a*(a+b)/s^2, a*(a+b)^2/s^3];
    if(!ellisoncurve(E,P), error("point")); if(!nontors(E,P), next);
    h=hh(E,P); t=P[1]^2/d0; if(t!=a/b, error("t"));
    lo=min(lo,h-hgt(t)/4); hi=max(hi,h-hgt(t)/4);
    mar=min(mar, h-((log(abs(d0))-2*log(2))/16-L));
    mVY=min(mVY, h-(log(abs(d0))/16-log(2)/8)); n++));
  forstep(k=-2999,3000,7, if(k==0 || mfree(k,4)!=k, next);
    my(E=ellinit([k,0]), pts=ellratpoints(E,300), got=0);
    foreach(pts, P, if(!nontors(E,P), next);
      my(h=hh(E,P), t=P[1]^2/k, a=numerator(t), bb=denominator(t), N=a*bb*(a+bb)^2);
      if(N%k, error("class divisibility fails at a=",k));
      lo=min(lo,h-hgt(t)/4); hi=max(hi,h-hgt(t)/4);
      mar=min(mar, h-((log(abs(k))-2*log(2))/16-L)); mVY=min(mVY, h-(log(abs(k))/16-log(2)/8)); got=1);
    nr+=got);
  printf("quartic: %d parametric points, %d searched twists with a nontorsion point\n", n, nr);
  printf("  hhat - h(t)/4 in [%.5f, %.5f], Theorem 1 interval [%.5f, %.5f]\n", lo, hi, -L, U);
  printf("  min margin over (10): %.5f ; over Voutier-Yabuta log|a|/16 - log2/8: %.5f\n", mar, mVY);
  if(lo< -L || hi> U || mar<=0 || mVY<=0, error("quartic"));
};

\\ ---------- quadratic family F y^2 = f(x), f = x^3 + A x + B0, t = x, q = 1 ----------
quadratic(A, B0) = {
  my(c=consts(A,B0), L=c[1], U=c[2], mar=1e9, lo=1e9, hi=-1e9, n=0, nr=0, B=40);
  if(A==0 && B0==1, L=log(72)/6; U=log(9)/6);   \\ the sharper constants (5) for X^3+1
  printf("quadratic twists of y^2 = x^3 + (%d)x + (%d): L_E = %.5f, U_E = %.5f (recipe gives %.5f, %.5f)\n", A, B0, L, U, c[1], c[2]);
  for(b=1,B, for(a=-B,B, if(gcd(a,b)!=1, next);
    my(N=b*(a^3+A*a*b^2+B0*b^3), d0, s, E, P, h);
    if(N==0, next); d0=mfree(N,2); s=sqrtint(N/d0);
    if(N%d0, error("d0 does not divide N"));
    \\ F y^2 = f(x) with F = N/b^4 has the point (a/b, 1/b^2); move to d0 Y^2 = f(x), then to Weierstrass.
    E=ellinit([A*d0^2, B0*d0^3]); P=[d0*a/b, d0^2*s/b^2];
    if(!ellisoncurve(E,P), error("point")); if(!nontors(E,P), next);
    h=hh(E,P); lo=min(lo,h-hgt(a/b)/2); hi=max(hi,h-hgt(a/b)/2);
    mar=min(mar, h-((log(abs(d0))-log(1+abs(A)+abs(B0)))/8-L)); n++));
  forstep(k=-1999,2000,5, if(k==0 || mfree(k,2)!=k, next);
    my(E=ellinit([A*k^2,B0*k^3]), pts=ellratpoints(E,300), got=0);
    foreach(pts, P, if(!nontors(E,P), next);
      my(h=hh(E,P), x=P[1]/k, a=numerator(x), bb=denominator(x), N=bb*(a^3+A*a*bb^2+B0*bb^3));
      if(N%k, error("class divisibility fails at F=",k));
      lo=min(lo,h-hgt(x)/2); hi=max(hi,h-hgt(x)/2);
      mar=min(mar, h-((log(abs(k))-log(1+abs(A)+abs(B0)))/8-L)); got=1);
    nr+=got);
  printf("  %d parametric points, %d searched twists with a nontorsion point\n", n, nr);
  printf("  hhat - h(x)/2 in [%.5f, %.5f], Theorem 1 interval [%.5f, %.5f]; min margin over (10): %.5f\n", lo, hi, -L, U, mar);
  if(lo< -L || hi> U || mar<=0, error("quadratic"));
};

main() = {
  my(c=consts(0,1)); printf("Bezout recipe for X^3+1: L=%.5f U=%.5f vs (5): L=%.5f U=%.5f\n", c[1], c[2], log(72)/6, log(9)/6);
  c=consts(1,0); printf("Bezout recipe for X^3+X: L=%.5f U=%.5f vs §2: L=%.5f U=%.5f\n", c[1], c[2], log(32)/6, log(8)/6);
  sextic(); quartic(); quadratic(0,1); quadratic(-1,1); print("PASS")
};
iferr(main(), e, print(e); quit(1));
quit(0);
