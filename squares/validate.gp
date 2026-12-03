\\ PARI/GP 2.17 or newer. Run as: nice -n 19 gp -q -f squares/validate.gp
default(realprecision, 90);
default(parisizemax, 268435456);
setrand(17202026);

check(ok, label) = if(!ok, error(label));

symbolic_checks() = {
  my(r='r, t='t, X, a='a, b='b, c='c, u='u, v='v,
     D=(b^2-a^2)/2, U=(c+a)*(c+b), V=U*(a+b), m,
     B=(u+v)*(u*v-1), f=(u^3-u)*(v^3-v));
  m=a+b+c;
  check(divrem(V^2-U*(U^2-D^2), 2*c^2-a^2-b^2,c)[2] == 0, "half on curve");
  check(divrem(2*V*m-3*U^2+D^2, 2*c^2-a^2-b^2,c)[2] == 0, "tangent slope");
  check(divrem(m^2-2*U-c^2, 2*c^2-a^2-b^2,c)[2] == 0, "tangent abscissa");
  check(m*(U-c^2)-V == a*b*c, "tangent ordinate");
  check(B^2-4*f == (u-v)^2*(u*v+1)^2, "pair product identity");
  check((u^2+v^2)^2-4*u*v*(u^2-v^2) == (u^2-2*u*v-v^2)^2, "real height numerator dominance");
  X=[r-t,r,r+t,(r-1)/t,r/t,(r+1)/t,r/(t-1),r/(t+1)];
  for(i=1,#X, for(j=i+1,#X,
    check(deriv(X[i],r)*deriv(X[j],t) != deriv(X[j],r)*deriv(X[i],t), "abscissa Jacobian")));
  check(r+(-1)*t+1 == -(t-1)+r, "short diagonal sign");
  print("Exact algebra: half, tangent, secants, real control, 28 abscissa Jacobians passed");
};

logheight(x) = log(max(abs(numerator(x)), denominator(x)));
depth(x,p) = if(x==0,0,max(0,-valuation(x,p))/2);
archdepth(x) = log(max(1,abs(x)))/2;
dyadic(x) = if(x && valuation(x,2)==0, -log(2)/4, 0);
archcorr(x) = {
  my(w=abs(x), q=1/4, total=0);
  if(w>1,w=1/w);
  w=w*1.;
  for(j=1,112,
    total+=q*log(1+w^2);
    w=abs(4*w*(1-w^2)/(1+w^2)^2);
    q/=4
  );
  total;
};
corr(x) = dyadic(x)+archcorr(x);

\\ Return normalized depths of the sum and difference, and the case number.
odd_depths(p, h, k, l, a, b, d) = {
  my(w, z, lo, hi, best);
  if(k && l,
    if(k!=l, return([min(k,l),min(k,l),1]));
    hi=h+3*k;
    if(hi==k, return([k,k,2]));
    best=valuation(a[1]/a[2]+b[1]/b[2],p)+d/2;
    return(if(best>k, [hi,k,3], [k,hi,3]));
  );
  if(k || l, return([0,0,4]));
  if(!h, return([0,0,5]));
  w=valuation(a[2]-b[2],p)-3*d/2;
  z=valuation(a[2]+b[2],p)-3*d/2;
  best=min(valuation(a[2],p),valuation(b[2],p))-3*d/2;
  if(!best,
    check(min(w,z)==0 && max(w,z)>=h, "finite nonbranch sign");
    return(if(w==0, [h,0,6], [0,h,6]));
  );
  lo=best; hi=h-best;
  check(lo<=hi && min(w,z)==lo && max(w,z)==hi, "finite branch valuation");
  if(lo==hi, return([lo,hi,7]));
  if(w<z, [hi,lo,8], [lo,hi,8]);
};

stats = matrix(3, 4, i, j, if(j==1, 1000, if(j==2, -1000, 0)));
patterns = vector(8);
dyadic_patterns = vector(3);
support = [0,0,0];
update(k, err, delta) = {
  stats[k,1]=min(stats[k,1],err);
  stats[k,2]=max(stats[k,2],err);
  stats[k,3]=max(stats[k,3],abs(delta));
  stats[k,4]++;
};

check_diag(E, n, P, kind) = {
  my(x=P[1]/n, hp=ellheight(E,P)/2, main=logheight(x)/2, c=corr(x));
  check(abs(hp-main-c)<1e-63, "diagonal height");
  update(kind,hp-main,hp-main-c);
};

check_pair(E, D, P, Q) = {
  my(u=P[1]/D, v=Q[1]/D, h=u-v, J=(u+v)*(u*v-1), C=2*P[2]*Q[2]/D^3,
     xp=(J-C)/h^2, xm=(J+C)/h^2,
     A=elladd(E,P,Q), B=ellsub(E,P,Q),
     primes=factor(2*D*abs(numerator(h))*denominator(u)*denominator(v),4096)[,1],
     local=0, p, a, b, d, k, l, j, ap, am, expected, real_part, xi, hp, naive,
     tlo, thi, ratio, complete=1);
  check(xp==A[1]/D && xm==B[1]/D, "pair secant");
  for(i=1,#primes,
    p=primes[i];
    if(!ispseudoprime(p), complete=0; next);
    a=depth(xp,p); b=depth(xm,p);
    d=valuation(D,p); k=depth(u,p); l=depth(v,p); j=valuation(h,p);
    if(p==2,
      ap=max(0,2*j-valuation(J-C,p))/2;
      am=max(0,2*j-valuation(J+C,p))/2;
      check([ap,am]==[a,b], "dyadic exact secant");
      dyadic_patterns[1+(k>0)+(l>0)]++;
      if(k==l && k,
        tlo=k+1; thi=j+3*k-1;
        ratio=(P[1]/P[2])/(Q[1]/Q[2]);
        expected=if(valuation(ratio+1,2)>1,[thi,tlo],[tlo,thi]);
        check(expected==[a,b], "dyadic formal signs");
      ),
      expected=odd_depths(p,j,k,l,P,Q,d);
      check(expected[1..2]==[a,b], Str("odd local types ",[p,j,k,l,expected,a,b]));
      patterns[expected[3]]++;
      if(a!=b, support[1]++; if(p%4==3,support[2]++));
    );
    local+=(a-b)*log(p)/2;
  );
  real_part=sign(C)*log(abs(h)*(u*v+1)/(J+abs(C)))/2;
  check(abs(real_part-(archdepth(xp)-archdepth(xm))/2)<1e-75, "real exact secant");
  naive=(logheight(xp)-logheight(xm))/4;
  if(complete,
    check(abs(naive-local-real_part)<1e-75, "prime support");
    support[3]++;
  );
  xi=(corr(xp)-corr(xm))/2;
  hp=ellheight(E,P,Q);
  check(abs(hp-naive-xi)<1e-63, "pair height");
  update(3,hp-naive,hp-naive-xi);
};

independent_controls() = {
  my(controls=[[34,[-16,120],[-2,48]],[41,[-9,120],[841,24360]]],
     n, E, G, P, Q, hP, hQ, hPQ);
  for(k=1,#controls,
    n=controls[k][1]; G=controls[k][2..3];
    E=ellinit([0,0,0,-n^2,0]);
    check(ellisoncurve(E,G[1]) && ellisoncurve(E,G[2]), "independent seed point equations");
    hP=ellheight(E,G[1])/2; hQ=ellheight(E,G[2])/2;
    hPQ=ellheight(E,G[1],G[2])/2;
    check(hP*hQ>hPQ^2+1e-10, "positive numerical Gram determinant");
    for(i=1,3, for(j=1,3,
      P=ellmul(E,G[1],2*i); Q=ellmul(E,G[2],2*j);
      check_diag(E,n,P,1); check_diag(E,n,Q,1);
      check_pair(E,n,P,Q);
    ));
  );
};

axis_weight(p, m, D, S) = {
  my(r=valuation(m,p), d=valuation(D,p), s=valuation(S,p), x=m/D);
  if(r<min(d,s), return(s-r));
  if(s>d && r>=d, return(max(0,s-d-valuation(x^3-x,p))));
  0;
};

coupling_controls() = {
  my(p, m, D, S, g, k, M, Y, s, h, U, C, ap, am, expected);
  setrand(64312026);
  for(i=1,3000,
    p=[3,5,7,11,13,17,19,23,29][1+random(9)];
    D=p^random(6)*(1+random(60)); S=p^random(6)*(1+random(60));
    m=D+S+1+random(300);
    g=gcd(m,gcd(D,S)); m/=g; D/=g; S/=g;
    k=vecmin(vector(3,j,depth((m+(j-2)*D)/S,p)));
    check(axis_weight(p,m,D,S)==2*k, "opposite minimum depth");
  );
  print("Exact arithmetic: 3000 primitive odd-prime coupling controls passed");
  for(i=1,300,
    D=2^(3+random(16))*(1+2*random(9));
    S=2^(3+random(16))*(1+2*random(9));
    m=D+S+1+8*random(150);
    M=vector(3,j,m+(j-2)*S);
    Y=vector(3,j,(-1)^random(2)*prod(l=-1,1,sqrt(M[j]+l*D+O(2^100))));
    s=valuation(S,2);
    for(k=1,3, for(l=k+1,3,
      h=(M[k]-M[l])/D;
      U=(M[k]/D+M[l]/D)*(M[k]*M[l]/D^2-1);
      C=2*Y[k]*Y[l]/D^3;
      check(U-C!=0 && U+C!=0, "dyadic precision");
      ap=max(0,2*valuation(h,2)-valuation(U-C,2))/2;
      am=max(0,2*valuation(h,2)-valuation(U+C,2))/2;
      expected=s-2+valuation(k-l,2);
      check(abs(ap-am)==expected, "dyadic opposite depth with endpoint shift");
    ));
  );
  print("Exact p-adic arithmetic: 900 dyadic axis pairs passed");
};

run_example(a,b,j,k,orient,scale) = {
  my(A=a^2-b^2,B=2*a*b,w=a^2+b^2,d=2*A*B, n=core(d,1),
     c=abs(A-B), z=A+B,U=(w+c)*(w+z),V=U*(c+z),
     E=ellinit([0,0,0,-n[1]^2,0]), H=[U/n[2]^2,V/n[2]^3],
     P,Q,x,s=n[2]);
  check(ellisoncurve(E,H), "seed half");
  check(ellmul(E,H,2)==[w^2/s^2,c*w*z/s^3], "seed tangent");
  P=ellmul(E,H,2*j); Q=ellmul(E,H,2*k*orient);
  for(i=1,2,
    x=if(i==1,P[1],Q[1]);
    check(x>n[1] && issquare(x-n[1]) && issquare(x) && issquare(x+n[1]), "square progression");
  );
  check_diag(E,n[1],P,1); check_diag(E,n[1],Q,1);
  if(scale!=1,
    P=[scale^2*P[1],scale^3*P[2]];
    Q=[scale^2*Q[1],scale^3*Q[2]];
    E=ellinit([0,0,0,-(n[1]*scale^2)^2,0]);
  );
  check_pair(E,n[1]*scale^2,P,Q);
  if(orient>0,
    E=ellinit([0,0,0,-n[1]^2,0]);
    for(i=1,2, check_diag(E,n[1],elladd(E,H,[if(i==1,0,n[1]),0]),2));
  );
};

run() = {
  my(a,b,j,k,s);
  symbolic_checks();
  for(i=1,2400,
    a=2+random(98); b=1+random(a-1);
    j=1+random(4); k=j+1+random(3);
    s=if(i%10==0,2^(1+random(8))*3^(1+random(7)),1);
    run_example(a,b,j,k,if(i%2,1,-1),s);
  );
  for(a=2,12, for(b=1,a-1,
    if(gcd(a,b)==1, for(j=1,4, for(k=j+1,5,
      run_example(a,b,j,k,if((j+k)%2,1,-1),if(k==5,144,1))
    )));
  ));
  independent_controls();
  coupling_controls();
  for(i=1,3, printf("kind %d: numerical residual [%+.12f, %+.12f], max corrected deviation %.4g, count %d\n",
    i,stats[i,1],stats[i,2],stats[i,3],stats[i,4]));
  print("odd local counts: ",patterns);
  print("dyadic counts by number of pole marks: ",dyadic_patterns);
  print("nonzero odd pair terms, including p=3 mod 4: ",support[1..2]);
  print("pair samples with complete finite-support check: ",support[3]);
};

iferr(run(), err, print(err); quit(1));
quit;
