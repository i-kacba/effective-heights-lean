\\ Referee checks for general/gram-formula §7: (t^6+1) y^2 = x^3 + 1, P = (t^2,1), Q = (t^-2,t^-3).
\\ Independent of the report's scripts: own algebra, own certificate loop, own regulator scan.
\\ Run: nice -n 19 gp -fq example.gp < /dev/null
default(realprecision, 60);

\\ 1. Symbolic checks over Q(t).
algebra() = {
  my(F=t^6+1, x1=t^2, y1=1, x2=t^-2, y2=t^-3, lam, xs, xd, p, q0, cP, cQ, one, sev);
  if(F*y1^2 != x1^3+1 || F*y2^2 != x2^3+1, error("marks not on curve"));
  lam=(y1-y2)/(x1-x2); xs=F*lam^2-x1-x2;          \\ chord on F y^2 = f(x): x3 = F*lam^2 - x1 - x2
  lam=(y1+y2)/(x1-x2); xd=F*lam^2-x1-x2;
  p=-2*t^3-3*t^2-2*t; q0=t^4+2*t^3+2*t^2+2*t+1;
  if(xs != p/q0, error("x(P+Q)")); if(xd != subst(p,t,-t)/subst(q0,t,-t), error("x(P-Q)"));
  cP=[2,4/3,5/3,4/3]; cQ=[1,2,8/3,0];
  one=sum(i=1,4,cP[i]*t^(i-1)*p)+sum(i=1,4,cQ[i]*t^(i-1)*q0);
  cP=[4/3,5/3,4/3,2]; cQ=[0,8/3,2,1];
  sev=sum(i=1,4,cP[i]*t^(i-1)*p)+sum(i=1,4,cQ[i]*t^(i-1)*q0);
  print("x(P+Q) = ", xs, "   x(P-Q) = ", xd);
  print("Bezout combinations give ", one, " and ", sev);
  if(one!=1 || sev!=t^7, error("Bezout"));
  \\ the homogeneous identities need deg 4 forms: p has degree 3, so p~ = S*p(T/S)*S^3 ... check degrees
  if(poldegree(p)>4 || poldegree(q0)!=4, error("degrees"));
  \\ constants: sum of |coefficients| of each Bezout vector, denominators, and the upper norm
  print("coefficient sums: ", vecsum([2,4/3,5/3,4/3,1,2,8/3,0]), " ", vecsum([4/3,5/3,4/3,2,0,8/3,2,1]),
        "; upper norm = ", max(normlp(Vec(p),1), normlp(Vec(q0),1)));
  my(L=log(72)/6, U=log(9)/6, C=L+(log(288)/2+L+U)/4);
  printf("C = %.6f, log 6 = %.6f, exp(24C) = 72^5*9*288^3 = 2^30*3^18 ? %d ; < 6^24 ? %d\n",
         C, log(6), 72^5*9*288^3==2^30*3^18, 72^5*9*288^3<6^24);
  if(C>=log(6), error("cutoff"));
};

\\ 2. Own certificate for the nine fractions, via doubling on the fixed model Y^2 = X^3 + 1.
dbl(x) = (x^4-8*x)/(4*(x^3+1));
H(x) = max(abs(numerator(x)), denominator(x));
cert() = {
  my(n=0, xs(t)=(-2*t^3-3*t^2-2*t)/(t^4+2*t^3+2*t^2+2*t+1));
  for(a=1,5, for(b=1,5, if(b>=a || gcd(a,b)>1, next);
    my(t=a/b, HP=H(dbl(t^2)), HQ=H(dbl(t^-2)), HS=H(dbl(xs(t))), HD=H(dbl(xs(-t))),
       H0=min(HP,HQ), I=min(HS,HD), J=max(HS,HD));
    if(H0^12*I^3 <= 72^5*9*J^3, error("dominance fails at t=",t));
    n++));
  if(n!=9, error("count")); if(H(dbl(1))^3<=72, error("t=1"));
  print("own certificate: 9 fractions pass; H(x(2P)) at t=1 is ", H(dbl(1)));
};

\\ 3. Regulator scan with PARI canonical heights on y'^2 = x'^3 + F^3, x' = F x, y' = F^2 y.
scan(B) = {
  my(n=0, minreg=1e9, argmin, ratio=0., dep=List(), minh=1e9);
  for(b=1,B, for(a=-B,B, if(a==0 || gcd(a,b)!=1, next);
    my(t=a/b, F=t^6+1, E=ellinit([0,F^3]), P=[F*t^2,F^2], Q=[F/t^2,F^2/t^3], hp, hq, g, reg);
    hp=ellheight(E,P)/2; hq=ellheight(E,Q)/2; g=ellheight(E,P,Q)/2;
    reg=hp*hq-g^2; n++;
    minh=min(minh, min(hp,hq));
    if(abs(reg)<1e-30, listput(dep,[t, hp, g]); next);
    \\ the proof's bounds: diagonal >= h(t) - L, |pairing| <= (log(288)/2 + L + U)/4
    if(min(hp,hq) < log(max(abs(a),b)) - log(72)/6 - 1e-40, error("diagonal bound at ", t));
    if(abs(g) > (log(288)/2+log(72)/6+log(9)/6)/4 + 1e-40, error("pairing bound at ", t));
    ratio=max(ratio, abs(g)/sqrt(hp*hq));
    if(reg<minreg, minreg=reg; argmin=t)));
  printf("scan |num|,den <= %d: %d values of t; dependent at %s\n", B, n, Str(apply(v->v[1],Vec(dep))));
  foreach(dep, v, printf("  t=%s: hhat(P)=%.8f, <P,Q>=%.8f\n", Str(v[1]), v[2], v[3]));
  printf("  min regulator elsewhere %.6f at t=%s; max |cos angle| %.6f; min diagonal %.6f\n", minreg, Str(argmin), ratio, minh);
  if(#dep!=2 || Set(apply(v->v[1],Vec(dep)))!=[-1,1], error("dependence set"));
};

main() = { algebra(); cert(); scan(40); print("PASS") };
iferr(main(), e, print(e); quit(1));
quit(0);
