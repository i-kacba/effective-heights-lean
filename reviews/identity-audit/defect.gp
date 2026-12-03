\\ Size and sign of the error in the earlier scalar identity for one primitive transversal.
\\ true:  K + sum X = (1/6) log(B3*B2/B1) - [2|D] log2/3      (general/gram-formula (16), refereed)
\\ old:   K + sum X = (1/6) log(B3)       - [2|D] log2/3
\\ The difference (1/6) log(B2/B1) is the real second-minus-first depth defect: it is >= 0, and the
\\ earlier referee bounds it by log(2+sqrt8)/6 for D>0 and log(4)/6 for D<0.
\\ Run: nice -n 19 gp -fq defect.gp < /dev/null
default(realprecision, 50);

gap(a,b,c) = {
  my(D=(a^3-b^3-c^3)^2-4*b^3*c^3, B=vecsort([max(abs(D),4*abs(b*c)^3), max(abs(D),4*abs(c*a)^3), max(abs(D),4*abs(a*b)^3)]));
  [D, log(B[2]/B[1])/6]
};

main() = {
  my(mx=[0.,0.], arg=[0,0], neg=0, n=0, N=14);
  \\ exhaustive small box
  forvec(v=[[-N,N],[-N,N],[-N,N]], my([a,b,c]=v);
    if(a*b*c==0 || gcd(gcd(a,b),c)!=1, next);
    my(g=gap(a,b,c)); if(g[1]==0, next); n++;
    if(g[2]<0, neg++);
    my(k=if(g[1]>0,1,2)); if(g[2]>mx[k], mx[k]=g[2]; arg[k]=v));
  \\ random larger coefficients, including near-cusp shapes (two large, one small)
  setrand(7);
  for(i=1,200000,
    my(R=10^random([1,6]), v=[random(2*R+1)-R, random(2*R+1)-R, random(2*R+1)-R]);
    if(i%2==0, v[3]=random(41)-20);
    my([a,b,c]=v);
    if(a*b*c==0 || gcd(gcd(a,b),c)!=1, next);
    my(g=gap(a,b,c)); if(g[1]==0, next); n++;
    if(g[2]<0, neg++);
    my(k=if(g[1]>0,1,2)); if(g[2]>mx[k], mx[k]=g[2]; arg[k]=v));
  printf("%d primitive lines; negative gaps: %d\n", n, neg);
  printf("max gap, D>0: %.6f at %s   (referee supremum log(2+sqrt8)/6 = %.6f)\n", mx[1], Str(arg[1]), log(2+sqrt(8))/6);
  printf("max gap, D<0: %.6f at %s   (referee supremum log(4)/6 = %.6f)\n", mx[2], Str(arg[2]), log(4)/6);
  if(neg>0 || mx[1]>log(2+sqrt(8))/6 || mx[2]>log(4)/6, error("gap bound"));
  print("PASS")
};
iferr(main(), e, print(e); quit(1));
quit(0);
