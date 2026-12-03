\\ Referee replay for Programme B, Part II (PARI/GP 2.17).
\\ Run from the repository root:  nice -n 19 gp -fq reviews/programme-b/part2_checks.gp < /dev/null
\\ (A) pointwise lower bound hhat(Q) - h(t(Q))/6 >= -0.5216 (D>0), -0.50571 (D<0) on arbitrary
\\     rational points, not only on marks; (B) exact sector membership of the three-value families
\\     of section 5; (C) the (1,1,25) approximants; (D) the table of section 5.
default(nbthreads,1); default(realprecision,60);
setrand(20261203);
fails = 0;
chk(name, c) = if(c, print("PASS ", name), fails++; print("FAIL ", name));

\\ ---------- (A) pointwise correction ----------
corr(k, P) = my(E=ellinit([0,0,0,0,k]), t=P[1]^3/k); ellheight(E,P)/2 - log(max(abs(numerator(t)),abs(denominator(t))))/6;
worstp = 1.; worstn = 1.; npts = 0;
{
for(i=1, 400,
  my(x = random([-60,60])/random([1,12]), y = random([-90,90])/random([1,12]), k, E, P);
  k = y^2 - x^3; if(k==0 || y==0 || x==0, next);
  k = k*denominator(k)^6; P = [x*denominator(y^2-x^3)^2, y*denominator(y^2-x^3)^3];
  E = ellinit([0,0,0,0,k]);
  if(!ellisoncurve(E,P) || ellorder(E,P), next);
  foreach([P, ellmul(E,P,2), ellmul(E,P,3), ellmul(E,P,-5)], Q,
    my(c = corr(k,Q)); npts++;
    if(k>0, worstp = min(worstp,c), worstn = min(worstn,c))));
\\ targeted: real t close to 88, 3-adic t = -1 mod 27, 2-adic v_2(t) >= 2
for(X=2, 40000,
  my(y = round(sqrt(X^3*89/88)), k = y^2 - X^3, t);
  if(k<=0, next); t = X^3/k;
  if(valuation(t+1,3) >= 3 && valuation(t,2) >= 2,
    my(c = corr(k,[X,y])); npts++; worstp = min(worstp,c)));
}
print("  points tested: ", npts, "; min correction D>0: ", worstp, "; D<0: ", worstn);
chk("pointwise hhat - h(t)/6 >= -0.5216 for D>0", worstp >= -0.5216);
chk("pointwise hhat - h(t)/6 >= -0.50571 for D<0", worstn >= -0.50571);

\\ ---------- sector data of a Latin board built from one primitive packet ----------
sixth(D) = my(m=factor(abs(D))); prod(i=1,#m~, m[i,1]^(m[i,2]\6));
sector(l) = {
  my(a=l[1],b=l[2],c=l[3],D=(a^3-b^3-c^3)^2-4*(b*c)^3, s=sixth(D), d=D/s^6, H=vecmax(abs(l)),
     xs=[4*b*c,4*c*a,4*a*b]/s^2, g=gcd(apply(x->sqrtint(denominator(x)),xs)),
     F=log(g), S=log(s)-F, rho=log(H)-log(abs(D))/6, L=log(abs(d)), T=max(1,max(L/6,F)), sec);
  sec = if(max(S,rho)<=T, "good", if(S>T && S>=rho, "finite", "real"));
  [D, d, s, g, S, rho, T, sec]
};

\\ ---------- (B) real family (3m^3-1, 3m^3+1, 3m) ----------
firstreal = 0; badD = 0;
{
for(m=2, 60,
  my(n=3*m^3, l=[n-1,n+1,3*m], r=sector(l));
  if(r[1] != 4-27*m^6 || gcd(l) != 1, badD++);
  if(r[8]=="real", if(!firstreal, firstreal=m), firstreal=0));
}
chk("real family: D = 4 - 27 m^6 and primitive for 2 <= m <= 60", badD==0);
print("  real family lies in the disjoint real sector for every m >= ", firstreal, " up to 60");
chk("real family in the real sector from some m on (checked to 60)", firstreal>0);

\\ ---------- (B) finite family a^2+ab+b^2 = p^3, c = p^2 ----------
\\ Eisenstein integers as [c0,c1] = c0 + c1*w, w^2 = -1 - w; norm c0^2 - c0 c1 + c1^2.
emul(x,y) = [x[1]*y[1]-x[2]*y[2], x[1]*y[2]+x[2]*y[1]-x[2]*y[2]];
eprime(p) = my(q = qfbsolve(Qfb(1,1,1), p)); [q[1], -q[2]];   \\ u - v w, norm u^2+uv+v^2 = p
cubed(p) = {
  my(z = emul(eprime(p), emul(eprime(p), eprime(p))));
  for(k=0,5, my(A = z[1], B = -z[2]);
     if(A>0 && B>0, return(if(A<B,[A,B],[B,A]))); z = emul(z,[1,1]));  \\ 1 + w is a unit of order 6
  error("no rotation");
};
nfin = 0; badfin = 0;
{
forprime(p=7, 3000, if(p%3 != 1, next);
  my(ab = cubed(p), a=ab[1], b=ab[2], r);
  if(a^2+a*b+b^2 != p^3 || a%p==0 || b%p==0 || a==b, badfin++; next);
  r = sector([a,b,p^2]); nfin++;
  if(r[8] != "finite" || r[3]%p || r[3] >= p^2 || r[4]%p == 0 || r[6] >= 1, badfin++));
}
print("  finite family: ", nfin, " primes p = 1 mod 3, 7 <= p < 3000");
chk("finite family: a^2+ab+b^2 = p^3, p !| ab, p | s < p^2, p !| g, rho < 1, disjoint finite sector", badfin==0 && nfin>0);

\\ ---------- (C) approximants of the finite template (1,1,25) ----------
approx(p) = {
  my(pi3 = emul(eprime(p), emul(eprime(p), eprime(p))), b2 = emul(pi3,[0,1]), M, t, best = 0);
  \\ lattice pi^3 Z[w] with basis pi3, pi3*w; target p^2 (1 - w)/25
  M = [pi3[1], b2[1]; pi3[2], b2[2]];
  t = matsolve(M*1., [p^2/25.; -p^2/25.]);
  for(du=-1,1, for(dv=-1,1,
     my(u = round(t[1,1])+du, v = round(t[2,1])+dv, z = u*pi3 + v*b2, A = z[1], B = -z[2]);
     if(A>0 && B>0 && A%p && B%p && A!=B && gcd([A,B,p]) == 1,
        if(!best || abs(A-p^2/25)+abs(B-p^2/25) < abs(best[1]-p^2/25)+abs(best[2]-p^2/25), best=[A,B]))));
  best
};
nap = 0; badap = 0; maxdev = 0.;
{
forprime(p=1000, 200000, if(p%3 != 1, next); if(random(30), next);
  my(ab = approx(p), r);
  if(!ab, next);
  r = sector([ab[1],ab[2],p^2]); nap++;
  if((ab[1]^2+ab[1]*ab[2]+ab[2]^2) % p^3 || r[8] != "finite", badap++);
  maxdev = max(maxdev, max(abs(ab[1]/p^2-1/25.), abs(ab[2]/p^2-1/25.)) * p^(1/2)));
}
print("  (1,1,25) approximants: ", nap, " primes in [1000,200000]; max |a/p^2 - 1/25| * sqrt(p) = ", maxdev);
chk("approximants of (1,1,25): p^3 | a^2+ab+b^2 and disjoint finite sector", badap==0 && nap>0);

\\ ---------- (D) table of section 5 ----------
gr(l) = {
  my(r=sector(l), d=r[2], s=r[3], a=l[1], b=l[2], c=l[3], E=ellinit([0,0,0,0,16*d]), m3=a^3+b^3+c^3,
     P=[[4*b*c/s^2,4*(2*a^3-m3)/s^3],[4*c*a/s^2,4*(2*b^3-m3)/s^3],[4*a*b/s^2,4*(2*c^3-m3)/s^3]],
     G=matrix(3,3,i,j,ellheight(E,P[i],P[j])/2), h=vecmax(vector(3,i,G[i,i])), mu=h);
  for(i=1,3, if(!ellisoncurve(E,P[i]), error("mark off curve")));
  forvec(v=[[-20,20],[-20,20],[-20,20]], my(n=v*G*v~); if(n>1e-30, mu=min(mu,n)));
  [r[8], h, mu, h/mu, r[5], r[6]]
};
foreach([[23,25,6],[3009009002,3009009004,3003],[1,18,49],[17,36,169]], l, my(g=gr(l)); printf("  %s %s h=%.6f mu=%.6f q=%.6f S=%.6f rho=%.6f\n", l, g[1], g[2], g[3], g[4], g[5], g[6]));

print(if(fails, "SOME CHECK FAILED", "ALL PASS"));
quit;
