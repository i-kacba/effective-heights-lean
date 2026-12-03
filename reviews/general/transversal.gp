\\ Referee checks for general/gram-formula §6 (one transversal).
\\ (1) The scalar identity (16) for K + sum X_i, the (2,3,4) example, the two-sided interval.
\\ (2) The good-prime coefficients 2 and -1 of 2<P_a,P_b>, tested against PARI canonical heights.
\\ Run: nice -n 19 gp -fq transversal.gp < /dev/null
default(realprecision, 60);

lp(x, p) = if(x == 0, 0, max(0, -valuation(x, p)) * log(p));   \\ log^+ |x|_p
la(x) = log(max(1, abs(x)));                                   \\ log^+ |x|_inf

\\ The three t-values t(P_a)=4b^3c^3/D etc.
tvals(a,b,c) = my(D=(a^3-b^3-c^3)^2-4*b^3*c^3); [4*b^3*c^3/D, 4*c^3*a^3/D, 4*a^3*b^3/D];

\\ K + sum X_i computed place by place from the definition (all places).
KXdirect(a,b,c) = {
  my(D=(a^3-b^3-c^3)^2-4*b^3*c^3, t=tvals(a,b,c), f=factor(abs(D))[,1], s=0, e);
  for(k=1,#f, e=vector(3,i,lp(t[i],f[k])/6); s += vecsum(e) - 2*vecmin(e));
  e=vector(3,i,la(t[i])/6); s += vecsum(e) - 2*vecmin(e);
  s
};
\\ Formula (16) of the report and the earlier "exact identity".
KX16(a,b,c) = {
  my(D=(a^3-b^3-c^3)^2-4*b^3*c^3, B=vecsort([max(abs(D),4*abs(b*c)^3), max(abs(D),4*abs(c*a)^3), max(abs(D),4*abs(a*b)^3)]));
  log(B[3]*B[2]/B[1])/6 - if(D%2==0, log(2)/3, 0)
};
KXold(a,b,c) = {
  my(D=(a^3-b^3-c^3)^2-4*b^3*c^3, M=max(abs(a*b),max(abs(b*c),abs(c*a))));
  log(max(abs(D),4*M^3))/6 - if(D%2==0, log(2)/3, 0)
};

part1() = {
  my(a=2,b=3,c=4, kx=KXdirect(a,b,c), H=4);
  print("(2,3,4): D = ", (a^3-b^3-c^3)^2-4*b^3*c^3);
  printf("  direct K+sum X = %.12f, formula (16) = %.12f, earlier identity = %.12f\n", kx, KX16(a,b,c), KXold(a,b,c));
  printf("  direct - earlier = %.12f, log(4/3)/2 = %.12f\n", kx-KXold(a,b,c), log(4/3)/2);
  printf("  interval [log H - log8/6, log H + log5/6] = [%.6f, %.6f]\n", log(H)-log(8)/6, log(H)+log(5)/6);
  my(N=14, cnt=0, bad16=0, badold=0, mx16=0., lo=1e9, hi=-1e9, d);
  forvec(v=[[-N,N],[-N,N],[-N,N]],
    my([a,b,c]=v, D);
    if(a*b*c==0 || gcd(gcd(a,b),c)!=1, next);
    D=(a^3-b^3-c^3)^2-4*b^3*c^3; if(D==0, next);
    cnt++;
    d=KXdirect(a,b,c);
    mx16=max(mx16, abs(d-KX16(a,b,c)));
    if(abs(d-KXold(a,b,c))>1e-40, badold++);
    my(H=vecmax(abs([a,b,c])));
    lo=min(lo, d-log(H)); hi=max(hi, d-log(H)));
  printf("Scan |a|,|b|,|c| <= %d primitive, abcD != 0: %d triples\n", N, cnt);
  printf("  max |direct - (16)| = %.3g ; earlier identity wrong on %d triples\n", mx16, badold);
  printf("  observed range of K+sum X - log H: [%.6f, %.6f], claimed [%.6f, %.6f]\n", lo, hi, -log(8)/6, log(5)/6);
  if(mx16 > 1e-40 || lo < -log(8)/6 || hi > log(5)/6, error("part 1 failed"));
};

\\ Depth of the three marks at prime p, in units of log p.
depths(a,b,c,p) = my(t=tvals(a,b,c)); vector(3,i, if(t[i]==0,0,max(0,-valuation(t[i],p)))/6);

\\ Leading term of 2<P_a,P_b> from the type rule: coefficient on x_{p,c} is
\\ 2 if a = b mod p (type 1), -1 otherwise (type omega), for p >= 5; 2 at p = 2, 3.
\\ mu_c(inf) as defined in §6.  With swap=1 the type rule is deliberately inverted.
lead(a,b,c,swap) = {
  my(D=(a^3-b^3-c^3)^2-4*b^3*c^3, f=factor(abs(D))[,1], s=0, d, x, Nc, mu, ty=[0,0]);
  for(k=1,#f, my(p=f[k]); d=depths(a,b,c,p); x=(d[3]-vecmin(d))*log(p);
    if(x>0,
      if(p<5, s+=2*x,
        if(((a-b)%p==0) != swap, s+=2*x; ty[1]++, s-=x; ty[2]++))));
  Nc=(a^2+a*b+b^2)^2-c^3*(a+b);
  mu=(log(max(abs(4*Nc^3),abs(c^6*D))) - log(max(abs(4*b^3*c^3),abs(D))) - log(max(abs(4*a^3*c^3),abs(D))))/6;
  my(ti=tvals(a,b,c), ei=vector(3,i,la(ti[i])/6), xinf=ei[3]-vecmin(ei));
  [s+mu, ty, s+2*xinf]
};

part2() = {
  my(lo2=1e9, hi2=-1e9, lst=List(), N=40, res, Pa, Pb, E, D, r, rs, lo=[1e9,1e9], hi=[-1e9,-1e9], nom=0, n1=0, cnt=0, swaplo=1e9, swaphi=-1e9);
  \\ Systematic family with type-omega primes: c divisible by p = 1 mod 3, a^3 = b^3 mod p, a != b mod p.
  forprime(p=7,61, if(p%3==1,
    for(a=1,p-1, for(b=a+1,p-1, if(Mod(a,p)^3==Mod(b,p)^3,
      for(k=1,3, listput(lst,[a,b,k*p]); listput(lst,[a,-(p-b),k*p])))))));
  \\ Type-1 family: p | c and a = b mod p with a != b.
  forprime(p=5,47, for(a=1,6, for(j=1,2, for(k=1,2, listput(lst,[a,a+j*p,k*p]); listput(lst,[-a,-a+j*p,k*p])))));
  \\ A random-ish sample of small primitive triples.
  setrand(12345);
  for(i=1,600, my(v=vector(3,j,random(2*N+1)-N)); listput(lst,v));
  for(i=1,#lst,
    my([a,b,c]=lst[i]);
    if(a*b*c==0 || gcd(gcd(a,b),c)!=1, next);
    D=(a^3-b^3-c^3)^2-4*b^3*c^3; if(D==0, next);
    E=ellinit([0,16*D]); Pa=[4*b*c,4*(a^3-b^3-c^3)]; Pb=[4*c*a,4*(b^3-c^3-a^3)];
    if(!ellisoncurve(E,Pa)||!ellisoncurve(E,Pb), error("mark"));
    r=lead(a,b,c,0); rs=lead(a,b,c,1);
    my(g=ellheight(E,Pa,Pb));   \\ PARI bilinear form = 2<.,.> in the half normalisation
    my(res=g-r[1], ix=if(D>0,1,2));
    lo[ix]=min(lo[ix],res); hi[ix]=max(hi[ix],res);
    lo2=min(lo2,g-r[3]); hi2=max(hi2,g-r[3]);
    if(r[2]!=rs[2], swaplo=min(swaplo,g-rs[1]); swaphi=max(swaphi,g-rs[1]));
    n1+=r[2][1]; nom+=r[2][2]; cnt++);
  printf("Pair test: %d lines, %d type-1 and %d type-omega excess primes p>=5\n", cnt, n1, nom);
  printf("  residual 2<Pa,Pb> - A_fin - mu_c(inf): D>0 [%.4f, %.4f] (claimed in [-1.616,1.092]); D<0 [%.4f, %.4f] (claimed in [-1.600,1.060])\n", lo[1],hi[1],lo[2],hi[2]);
  printf("  residual with 2 x_{inf,c} in place of mu_c(inf): [%.4f, %.4f] (claimed in [-4.504,2.825])\n", lo2, hi2);
  printf("  same residual with the type rule inverted: [%.4f, %.4f]\n", swaplo, swaphi);
  if(lo2<-4.504||hi2>2.825, error("2x_inf interval violated"));
  if(lo[1]<-1.616||hi[1]>1.092||lo[2]<-1.600||hi[2]>1.060, error("pair interval violated"));
};

iferr(part1(); part2(); print("PASS"), e, print(e); quit(1));
quit(0);
