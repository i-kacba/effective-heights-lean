\\ Light numerical tests of the one-axis statements of section 3 of squares/THEOREM.md
\\ (not used by the main theorem).  Written from the referee's own reading of that
\\ section.  Run:  gp -q section3_tests.gp
\\
\\ Data: pairs of full lines (M-D, M, M+D), (M'-D, M', M'+D) of integer squares,
\\ both middles odd, gcd(M,M',D)=1, labelled P_0 = (M, y_0), P_1 = (M', y_1), S = M'-M.

default(realprecision, 60);
default(parisize, 1000000000);
nfail = 0; ntest = 0;
chk(name, cond) = { ntest++; if(!cond, nfail++; if(nfail<40, print("FAIL ", name))); };
cnt = vector(10);

combos(n, A) = {
  my(E=ellinit([-n^2,0]), rk=ellrank(E), G=rk[4], r=#G, out=List(), P);
  if(r==0, return([E,[]]));
  if(r==1, for(a=1,A, listput(out,[ellmul(E,G[1],a),[a]])));
  if(r>=2, for(a=0,A-1, for(b=-(A-1),A-1, if((a>0)||(b>0),
       P=elladd(E,ellmul(E,G[1],a),ellmul(E,G[2],b)); if(P!=[0], listput(out,[P,[a,b]]))))));
  [E, Vec(out)]
};
chi12(a) = kronecker(-3,a)*kronecker(-4,a);   \\ chi_3 * chi_4 on integers prime to 6
primesof(v) = { my(s=[]); for(k=1,#v, if(abs(v[k])>1, s=concat(s, factor(abs(v[k]))[,1]~))); Set(concat(s,[2])) };

\\ one pair: checks (a) cusp additivity of t = x/y, (b) the secant congruence for z(P_1 - P_0),
\\ (c) the coefficient test on an exact relation c0 P_0 + c1 P_1 = O when there is one.
pairtest(M, Mp, D, rel) = {
  my(E=ellinit([-D^2,0]), y0=sqrtint(M*(M^2-D^2)), y1=sqrtint(Mp*(Mp^2-D^2)), P0=[M,y0], P1, S=Mp-M, pr, p, d, s, T, zT, tsum, R, eps, c0, c1, C, found);
  pr=primesof([D,S]);
  \\ exact relation, if the two marks are dependent: search small coefficients
  found=0; c0=0; c1=0;
  if(rel, for(a=1,9, for(b=-9,9, if(!found && b!=0 && gcd(a,b)==1 && elladd(E,ellmul(E,P0,a),ellmul(E,[Mp,y1],b))==[0], found=1; c0=a; c1=b))));
  for(k=1,#pr, p=pr[k]; d=valuation(D,p); s=valuation(S,p);
    \\ (a) p | D, both marks with unit ordinate: t = x/y additive modulo p^(2d) (2^(2d+1) at two)
    if(d>0 && valuation(y0,p)==0 && valuation(y1,p)==0,
      forstep(sg=-1,1,2,
        R=elladd(E,P0,[Mp,sg*y1]);
        if(R!=[0] && R[2]!=0,
          cnt[1]++;
          tsum=R[1]/R[2]-M/y0-Mp/(sg*y1);
          chk(Str("cusp additivity p=",p," D=",D), tsum==0 || valuation(tsum,p) >= 2*d+(p==2)))));
    \\ (b) p | S, y_0 a unit at p: align y_1 with y_0 (mod p, or mod 4), then
    \\     z(P_1 - P_0) = S/(2 y_0) modulo p^(2s) (p odd), modulo 2^(2s-3) (p = 2)
    if(s>0 && valuation(y0,p)==0,
      eps=0;
      if(p>2, if((y1-y0)%p==0, eps=1, if((y1+y0)%p==0, eps=-1)), if((y1-y0)%4==0, eps=1, eps=-1));
      chk(Str("alignment exists p=",p), eps!=0);
      if(eps!=0,
        T=ellsub(E,[Mp,eps*y1],P0);
        zT=-T[1]/T[2];
        cnt[2]++;
        chk(Str("secant congruence p=",p," D=",D," S=",S), valuation(zT-S/(2*y0),p) >= if(p>2, 2*s, 2*s-3));
        chk(Str("depth of P_1-P_0 is s (s-1 at two), p=",p), valuation(zT,p) == if(p>2, s, s-1));
        \\ (c) coefficient test on the aligned relation c0 P_0 + (eps c1)(eps P_1) = O
        if(found,
          C=c0+eps*c1;
          if(d>0,
            cnt[3]++;
            chk(Str("shared prime: p^s | C (2^(s-1) at two), p=",p," rel=",[c0,c1]), C!=0 && valuation(C,p) >= if(p>2, s, s-1)),
            \\ good prime: [C] reduction of P_0 is zero
            cnt[4]++;
            my(Ep=ellinit([-D^2,0]*Mod(1,p)), ordp=ellorder(Ep,[M,y0]*Mod(1,p)));
            chk(Str("good prime: C kills the reduction of P_0, p=",p), C%ordp==0))))));
  if(found, cnt[5]++; chk("parity of the relation", (c0+c1)%2==0));
};

\\ a pair of marks (root numerator, root denominator, coefficient vector) on E_n
marktest(n, ma, mb) = {
  my(k, ra, rb, D, M, Mp, gg, v1, v2, dep, r1, r2, r3, dd);
  if(valuation(ma[2],2)!=valuation(mb[2],2), return);
  k=lcm(ma[2],mb[2]);
  ra=ma[1]*(k/ma[2]); rb=mb[1]*(k/mb[2]);
  if(ra==rb, return);
  D=n*k^2; M=ra^2; Mp=rb^2; gg=gcd([M,Mp,D]); D/=gg; M/=gg; Mp/=gg;
  if(log(abs(M-Mp))/log(10)>=44, return);
  v1=ma[3]; v2=mb[3];
  dep=(#v1==1) || (#v1==2 && v1[1]*v2[2]-v1[2]*v2[1]==0);
  \\ scaled lines: chi12(y_i) = chi12(d_i), d_i the gcd of the three roots
  r1=sqrtint(M-D); r3=sqrtint(M+D); r2=sqrtint(M); dd=gcd([r1,r2,r3]);
  if(gcd(r1*r2*r3,6)==1, cnt[8]++; chk("chi12(y_i) = chi12(d_i) on a scaled line", chi12(r1*r2*r3)==chi12(dd)));
  pairtest(M,Mp,D,dep);
};
\\ one curve E_n
curvetest(n) = {
  my(cb=combos(n,3), E=cb[1], pts=cb[2], marks=List(), R, x, al, c, yl, hh, bn, kap, ra2, rc2);
  \\ (d) the height floor for doubles on E_n:  hhat(2R) >= f(n) = (1/2) log sqrt((b_n+1)^2 + b_n^2)
  bn=4*n*(6/gcd(6,n))^2; kap=sqrt((bn+1)^2+bn^2*1.);
  for(q=1,#pts,
    cnt[6]++;
    hh=ellheight(E,pts[q][1])/2;
    chk(Str("height floor 4 hhat(R) >= f(n), n=",n), 4*hh >= log(kap)/2);
    R=elladd(E,pts[q][1],pts[q][1]); x=R[1]; al=sqrtint(numerator(x)); c=sqrtint(denominator(x));
    \\ (e) the primitive line of this double: roots sqrt(al^2 -+ n c^2), al; product = 1 mod 12 up to sign
    ra2=al^2-n*c^2; rc2=al^2+n*c^2;
    chk("double gives a line of squares", issquare(ra2) && issquare(rc2));
    yl=sqrtint(ra2)*al*sqrtint(rc2);
    if(gcd(yl,6)==1, cnt[7]++; chk(Str("chi12(product of primitive roots) = 1, n=",n), chi12(yl)==1));
    if(log(al)/log(10)<26, listput(marks,[al,c,pts[q][2]])));
  for(a=1,#marks, for(b=1,#marks, if(a!=b, marktest(n, marks[a], marks[b]))));
};
forstep(n=5, 330, 1, if(issquarefree(n), curvetest(n)));
print("cusp additivity checks: ", cnt[1], ";  secant congruences: ", cnt[2], ";  coefficient tests at shared primes: ", cnt[3], ", at good primes: ", cnt[4], ";  dependent pairs with a relation found: ", cnt[5]);
print("height-floor checks: ", cnt[6], ";  chi12 on primitive lines: ", cnt[7], ", on scaled lines: ", cnt[8]);
print();
print("checks run: ", ntest, ", failures: ", nfail);
if(nfail==0, print("ALL PASS"), print("SOME CHECK FAILED"));
quit(nfail>0);
