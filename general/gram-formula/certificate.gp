\\ Finite integer comparisons for the two marks in the quadratic example.
sizeq(x)=max(abs(numerator(x)),denominator(x));
dup(x)=(x^4-8*x)/(4*(x^3+1));
sumx(t)=(-2*t^3-3*t^2-2*t)/(t^4+2*t^3+2*t^2+2*t+1);

certify()={
  my(count=0);
  if(72^5*9*288^3>=6^24,error("height cutoff"));
  for(a=2,5,for(b=1,a-1,if(gcd(a,b)==1,
    my(t=a/b, v=apply(x->sizeq(dup(x)),[t^2,t^-2,sumx(t),sumx(-t)]),
       lo=min(v[3],v[4]),hi=max(v[3],v[4]));
    if(min(v[1],v[2])^12*lo^3 <= hi^3*72^5*9,error("dominance at ",t));
    count++
  )));
  if(sizeq(dup(1))^3<=72,error("infinite order at t=1"));
  if(count!=9,error("candidate count"));
  print("PASS: nine reduced fractions, plus the t=1 torsion test (exact integers).")
};
iferr(certify(),e,print(e);quit(1));
quit(0);

