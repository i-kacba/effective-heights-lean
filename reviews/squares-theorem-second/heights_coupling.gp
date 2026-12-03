\\ Numerical tests of the height comparison and of the prime-by-prime coupling
\\ identity, written from PROOF-REWRITTEN.md (not from the repository's scripts).
\\
\\ Run:  gp -q heights_coupling.gp        (PARI/GP 2.15 or later; about 2 minutes)
\\
\\ Notation of the rewritten proof:
\\   E_D : y^2 = x^3 - D^2 x,   X = x/D,   depth_p(R) = (1/2) max(0, -v_p(X(R))),
\\   hhat = Silverman's canonical height = (1/2) lim 4^-l h(x(2^l R)),
\\   <P,Q> = (hhat(P+Q) - hhat(P-Q))/4, so <P,P> = hhat(P).
\\ PARI's ellheight is twice Silverman's; TEST H measures that factor instead of
\\ assuming it.
\\
\\ Data.  (i) generators from PARI's 2-descent (ellrank) on E_n, n squarefree,
\\ and small integer combinations of them; (ii) an exhaustive list of all
\\ three-term progressions of integer squares with middle root <= NB, grouped by
\\ common difference; (iii) Bremner's square with seven squares and Parker's
\\ square.  A "mark" is the point (M, .) on E_D with M-D, M, M+D integer squares.

default(realprecision, 230);
default(parisize, 1500000000);

nfail = 0; ntest = 0;
chk(name, cond) = { ntest++; if(!cond, nfail++; if(nfail<40, print("FAIL ", name))); };

\\ ---------- independent height machinery (from the proof) -------------------
Xdbl(X) = (X^2+1)^2/(4*X*(X^2-1));
hnaive(X) = log(max(abs(numerator(X)), abs(denominator(X))));
\\ xi(R) = sum_{l>=0} 4^(-l-1) log(1+w_l^2), w_l = min(|X_l|,1/|X_l|); real iteration.
\\ The doubling map loses about 2 bits per step; 230 digits cover 90 steps.
xi(X) = { my(s=0., Xr=X*1., w); for(l=0, 90, w=min(abs(Xr),1/abs(Xr)); s+=4.^(-l-1)*log(1+w^2); Xr=(Xr^2+1)^2/(4*Xr*(Xr^2-1))); s };
\\ the same sum with exact rational iterates for the first L terms
xiexact(X, L) = { my(s=0., Xq=X, w); for(l=0, L-1, w=min(abs(Xq),1/abs(Xq)); s+=4.^(-l-1)*log(1+w^2); Xq=Xdbl(Xq)); s };
hhatdouble(X) = hnaive(X)/2 + xi(X);          \\ claimed for X = X(R), R a nonzero double
vd(X,p) = max(0, -valuation(X,p));            \\ = 2*depth_p

\\ ---------- points on E_n from 2-descent --------------------------------------
\\ returns [E, list of [point, coefficient vector]] : combinations of the generators found
combos(n, A) = {
  my(E=ellinit([-n^2,0]), rk=ellrank(E), G=rk[4], r=#G, out=List(), P);
  if(r==0, return([E,[]]));
  if(r==1, for(a=1,A, listput(out,[ellmul(E,G[1],a),[a]])));
  if(r>=2, for(a=0,A-1, for(b=-(A-1),A-1, if((a>0)||(b>0),
       P=elladd(E,ellmul(E,G[1],a),ellmul(E,G[2],b)); if(P!=[0], listput(out,[P,[a,b]]))))));
  if(r>=3, listput(out,[G[3],[0,0,1]]); listput(out,[elladd(E,G[1],G[3]),[1,0,1]]));
  [E, Vec(out)]
};

\\ ======================= TEST H: height formula for doubles ====================
print("== TEST H: height comparison for nonzero doubles ==");
ximax = 0.; ximin = 1.; nH = 0; ratiomin = 10.; ratiomax = 0.; nondouble_n = 0; dmin = 1.; dmax = -1.; nHbig = 0;
{
forstep(n=5, 400, 1, if(issquarefree(n),
  my(cb = combos(n, 3), E = cb[1], pts = cb[2], R, X, A, B, hp, hf, Xq, A1, B1, xv, xe, lim, Xn, dn, T, R0);
  T = [[0,0],[n,0],[-n,0]];
  for(k=1, #pts,
    R0 = pts[k][1];
    \\ non-doubles and their torsion translates: the comparison is NOT claimed; record its behaviour
    Xn = R0[1]/n; nondouble_n++;
    dn = ellheight(E,R0)/2 - hnaive(Xn)/2; dmin = min(dmin, dn); dmax = max(dmax, dn);
    for(tt=1,3, my(R1=elladd(E,R0,T[tt])); dn = ellheight(E,R1)/2 - hnaive(R1[1]/n)/2; dmin=min(dmin,dn); dmax=max(dmax,dn));
    R = elladd(E, R0, R0);
    X = R[1]/n; A = numerator(X); B = denominator(X);
    nH++;
    chk("H1 odd numerator / even denominator", A%2==1 && B%2==0);
    chk("H1b h(X) >= log 2", hnaive(X) >= log(2));
    chk("H1c abscissa of a double is a square, as are x-n and x+n", issquare(R[1]) && issquare(R[1]-n) && issquare(R[1]+n));
    hp = ellheight(E, R);
    xv = xi(X);
    chk("H4 0 < xi <= log(2)/3", xv > 0 && xv <= log(2)/3);
    ximax = max(ximax, xv); ximin = min(ximin, xv);
    hf = hhatdouble(X);
    ratiomin = min(ratiomin, hp/hf); ratiomax = max(ratiomax, hp/hf);
    chk("H5 PARI height = 2*( h(X)/2 + xi )", abs(hp/2 - hf) < 1e-25);
    if(X > 1, chk("H7 (1/2)log A <= hhat < (1/2) log(A+B)", hf >= log(A)/2 && hf < log(A+B)/2));
    if(hnaive(X) < 60,
      nHbig++;
      \\ no cancellation in the next three duplications, first form dominates
      Xq = X;
      for(l=1,3,
         A1 = (numerator(Xq)^2+denominator(Xq)^2)^2; B1 = 4*numerator(Xq)*denominator(Xq)*(numerator(Xq)^2-denominator(Xq)^2);
         chk("H2 uncancelled duplication forms", gcd(A1,B1)==1);
         chk("H2b first form dominates", A1 >= abs(B1));
         chk("H2c sum and difference of the forms are squares", issquare(A1+B1) && issquare(A1-B1));
         Xq = Xdbl(Xq));
      xe = xiexact(X,4);
      chk("H3 float xi agrees with exact iterates", abs(xv-xe) <= 4.^(-4)*log(2)/3 + 1e-60);
      \\ direct limit, independent of PARI: (1/2) 4^-4 h(X(16 R)) within the tail bound
      Xq = X; for(l=1,4, Xq = Xdbl(Xq));
      lim = hnaive(Xq)/2/4^4;
      chk("H6 direct limit agrees within the tail", abs(lim - hf) <= 4.^(-4)*log(2)/3 + 1e-40));
  )));
}
print("doubles tested: ", nH, " (", nHbig, " with exact iterates);  xi range [", precision(ximin,9), ", ", precision(ximax,9), "],  (log 2)/3 = ", precision(log(2)/3,9));
print("ratio PARI/formula in [", precision(ratiomin,20), ", ", precision(ratiomax,20), "]  (expected exactly 2)");
print("non-doubles (comparison not claimed): hhat - h(X)/2 ranges over [", precision(dmin,9), ", ", precision(dmax,9), "] on ", 4*nondouble_n, " points");

\\ ======================= TEST C: coupling identity ==============================
cnt = vector(14);
\\ 1:a  2:b units  3:b unequal poles  4:b integral+pole  5:c l=0  6:c 0<l<s  7:c l>=s  8:p=2
\\ 9:pairs  10:skipped-even  11:bound tested  12:labellings tested  13:relations tested  14:(-1,1) labellings
maxslack = -1e9; minslack = 1e9; maxratio2 = 0.;

\\ primes: a vector containing every prime dividing 2*D*(M-Mp)
paircheck(M, Mp, D, primes, tag) = {
  my(E=ellinit([-D^2,0]), yP=sqrtint(M*(M^2-D^2)), yQ=sqrtint(Mp*(Mp^2-D^2)), P, Q, Rp, Rm, Xp, Xm, labs, i, j, S, m, aS, pr, ap, pred, g, KS, sumA, sumAabs, u, v, del, binf, cinf, Ainf, pairP, pairF, l, s, d, a, rho);
  chk(Str(tag," points on curve"), yP^2==M*(M^2-D^2) && yQ^2==Mp*(Mp^2-D^2));
  P=[M,yP]; Q=[Mp,yQ];
  Rp=elladd(E,P,Q); Rm=ellsub(E,P,Q); Xp=Rp[1]/D; Xm=Rm[1]/D;
  cnt[9]++;
  pr=primes;
  \\ the primes supplied do cover 2*D*(M-Mp):
  my(rest=2*D*abs(M-Mp)); for(k=1,#pr, rest/=pr[k]^valuation(rest,pr[k]));
  chk(Str(tag," prime list complete"), rest==1);
  \\ and outside them both sums are integral (depth zero):
  my(dd=denominator(Xp)*denominator(Xm)); for(k=1,#pr, dd/=pr[k]^valuation(dd,pr[k]));
  chk(Str(tag," no pole of P+Q, P-Q outside 2DS"), dd==1);
  labs=[[0,1],[1,0],[-1,1]];
  for(t=1,3,
    i=labs[t][1]; j=labs[t][2];
    S=(M-Mp)/(i-j); m=M-i*S;
    if(denominator(S)==1 && denominator(m)==1 && gcd([m,D,S])==1,
      cnt[12]++; if(t==3, cnt[14]++);
      aS=abs(S);
      g=vector(3,jj,gcd(m+(jj-2)*D,aS));
      chk(Str(tag," S-contents pairwise coprime"), gcd(g[1],g[2])==1 && gcd(g[1],g[3])==1 && gcd(g[2],g[3])==1);
      KS=log(aS/(g[1]*g[2]*g[3]))/2;
      sumA=0.; sumAabs=0.;
      for(k=1,#pr,
        my(p=pr[k]);
        ap=vd(Xp,p)-vd(Xm,p);                       \\ A_p = (ap/4) log p
        sumA+=ap/4*log(p); sumAabs+=abs(ap)/4*log(p);
        s=valuation(aS,p); d=valuation(D,p);
        if(p==2,
          pred=2*(s-2+valuation(i-j,2)); if(t==1, cnt[8]++);
          \\ formal-group fact at 2: depth(P+-Q) = d/2 + v_2(rho+-1), rho = tau_P/tau_Q
          rho=(M*yQ)/(Mp*yP);
          chk(Str(tag," p=2: rho is a 2-adic unit"), valuation(rho,2)==0);
          chk(Str(tag," p=2: 2depth(P+Q)=d+2v(rho+1)"), vd(Xp,2)==d+2*valuation(rho+1,2));
          chk(Str(tag," p=2: 2depth(P-Q)=d+2v(rho-1)"), vd(Xm,2)==d+2*valuation(rho-1,2));
          chk(Str(tag," p=2: min(v(rho-1),v(rho+1))=1"), min(valuation(rho+1,2),valuation(rho-1,2))==1);
        ,
          pred=2*(s-max(valuation(g[1],p),max(valuation(g[2],p),valuation(g[3],p))));
          l=valuation(m*(m^2-D^2),p);
          chk(Str(tag," odd p: (s-l)^+ form of the S-depth"), pred==2*max(0,s-l));
          if(t==1,
            if(d>0 && s>0, cnt[1]++);
            if(d>0 && s==0,
               a=max(valuation(M,p),valuation(Mp,p));
               if(a==0, cnt[2]++, if(a<d, cnt[3]++, cnt[4]++)));
            if(d==0 && s>0, if(l==0, cnt[5]++, if(l<s, cnt[6]++, cnt[7]++)));
            \\ formal-group fact at an odd prime with two poles of equal depth
            if(d>0 && valuation(M,p)==0 && valuation(Mp,p)==0,
               rho=(M*yQ)/(Mp*yP);
               chk(Str(tag," odd p poles: 2depth(P+Q)=d+2v(rho+1)"), vd(Xp,p)==d+2*valuation(rho+1,p));
               chk(Str(tag," odd p poles: 2depth(P-Q)=d+2v(rho-1)"), vd(Xm,p)==d+2*valuation(rho-1,p))));
        );
        chk(Str(tag," |A_p| = S-depth, p=",p," lab=",labs[t]), abs(ap)==pred);
      );
      chk(Str(tag," sum_p |A_p| = K_S - (1 - v2(i-j)/2) log 2"), abs(sumAabs-(KS-(1-valuation(i-j,2)/2)*log(2)))<1e-40);
      \\ real place
      u=M/D; v=Mp/D; del=u-v; binf=(u+v)*(u*v-1); cinf=2*sqrt((u^3-u)*(v^3-v)*1.);
      chk(Str(tag," real: chord formulas"), Xp==(binf-2*yP*yQ/D^3)/del^2 && Xm==(binf+2*yP*yQ/D^3)/del^2);
      chk(Str(tag," real: b^2-c^2 = delta^2 (uv+1)^2"), binf^2-4*(u^3-u)*(v^3-v)==del^2*(u*v+1)^2);
      chk(Str(tag," real: both sums have X >= 1"), Xp>=1 && Xm>=1);
      Ainf=log(Xp/Xm*1.)/4;
      chk(Str(tag," real: |A_inf| formula"), abs(abs(Ainf)-log((binf+cinf)/(abs(del)*(u*v+1)))/2)<1e-40);
      chk(Str(tag," real: |A_inf| < (1/2)log(2(u+v)/|delta|)"), abs(Ainf)<log(2*(u+v)/abs(del))/2);
      \\ global identity: PARI's bilinear height against the local sum
      pairP=ellheight(E,P,Q)/2;
      pairF=(sumA+Ainf)/2+(xi(Xp)-xi(Xm))/4;
      chk(Str(tag," global: 2<P,Q> = sum_v A_v + (xi+ - xi-)/2"), abs(pairP-pairF)<1e-25);
      \\ the sharper intermediate bound (before u+v, |delta| and the dyadic term are replaced by
      \\ their worst cases): |<P,Q>| <= (K_S-(1-v2(i-j)/2)log2)/2 + log(2(u+v)/|delta|)/4 + log(2)/12
      my(bd2=(KS-(1-valuation(i-j,2)/2)*log(2))/2+log(2*(u+v)/abs(del))/4+log(2)/12);
      chk(Str(tag," intermediate pair bound"), abs(pairP)<=bd2);
      if(bd2>0, maxratio2=max(maxratio2,abs(pairP)/bd2));
      \\ the bound of (1), when the board inequality m > D+S holds for this labelling
      if(m>D+aS,
        cnt[11]++;
        my(bd=KS/2+log(6*m/aS)/4-log(2)/6);
        chk(Str(tag," bound (1) on |<P,Q>|"), abs(pairP)<=bd);
        maxslack=max(maxslack,bd-abs(pairP)); minslack=min(minslack,bd-abs(pairP)));
    ));
};

\\ lattice minimum: every combination keeps the common pole depth, hhat >= K_pair
closurecheck(M, Mp, D, primesD, tag) = {
  my(E=ellinit([-D^2,0]), P=[M,sqrtint(M*(M^2-D^2))], Q=[Mp,sqrtint(Mp*(Mp^2-D^2))], pr=primesD, K=0., R, X, c, hh);
  for(k=1,#pr, c=min(vd(M/D,pr[k]),vd(Mp/D,pr[k])); K+=c/2*log(pr[k]));
  for(a=-2,2, for(b=-2,2, if(a!=0||b!=0,
    R=elladd(E,ellmul(E,P,a),ellmul(E,Q,b));
    if(R!=[0],
      X=R[1]/D;
      for(k=1,#pr, c=min(vd(M/D,pr[k]),vd(Mp/D,pr[k]));
         if(c>0, chk(Str(tag," closure of depth subgroup p=",pr[k]," (a,b)=",[a,b]), vd(X,pr[k])>=c)));
      hh=ellheight(E,R)/2;
      chk(Str(tag," hhat(aP+bQ) >= common depth"), hh>=K);
      chk(Str(tag," hhat(aP+bQ) >= (1/2)log 2"), hh>=log(2)/2)))));
};

primesof(v) = { my(s=[]); for(k=1,#v, if(abs(v[k])>1, s=concat(s, factor(abs(v[k]))[,1]~))); Set(concat(s,[2])) };

print("== TEST C1: pairs of lines from 2-descent generators (large, mixed rank) ==");
\\ one pair of marks given by (root numerator, root denominator, coefficient vector)
c1pair(n, ma, mb) = {
  my(k, ra, rb, gr, D, M, Mp, gg, pr, v1, v2, c1, c2, i0);
  if(valuation(ma[2],2)!=valuation(mb[2],2), cnt[10]++; return);
  k=lcm(ma[2],mb[2]);
  ra=ma[1]*(k/ma[2]); rb=mb[1]*(k/mb[2]);        \\ middle roots after common scaling
  if(ra==rb, return);
  D=n*k^2; M=ra^2; Mp=rb^2;
  gg=gcd([M,Mp,D]);
  if(!issquare(gg), error("gcd not a square"));   \\ squared gcd of the six roots
  D/=gg; M/=gg; Mp/=gg; ra=sqrtint(M); rb=sqrtint(Mp);
  chk("lines are squares", issquare(M-D)&&issquare(M+D)&&issquare(Mp-D)&&issquare(Mp+D));
  chk("M, M' odd, D = 0 mod 24, M = M' mod 8", M%2==1 && Mp%2==1 && D%24==0 && (M-Mp)%8==0);
  pr=primesof([n, k, ra-rb, ra+rb]);
  paircheck(M,Mp,D,pr,Str("n=",n));
  if(log(M)/log(10)<30, closurecheck(M,Mp,D,primesof([n,k]),Str("n=",n)));
  \\ parity lemma on an exact relation between the two marks, when their
  \\ coefficient vectors on the generators are parallel: c1*P = +-c2*Q
  v1=ma[3]; v2=mb[3];
  if(#v1==1 || (#v1==2 && v1[1]*v2[2]-v1[2]*v2[1]==0),
    i0=if(v1[1]!=0||v2[1]!=0,1,2);
    c1=v2[i0]; c2=v1[i0]; gg=gcd(c1,c2); c1/=gg; c2/=gg;
    cnt[13]++;
    chk(Str("parity: primitive relation between two odd marks has even coefficient sum, n=",n," ",v1,v2), (c1+c2)%2==0));
};
{
forstep(n=5, 330, 1, if(issquarefree(n),
  my(cb=combos(n,3), E=cb[1], pts=cb[2], marks=List(), R, x, al, c);
  for(q=1,#pts, R=elladd(E,pts[q][1],pts[q][1]); x=R[1]; al=sqrtint(numerator(x)); c=sqrtint(denominator(x));
     if(log(al)/log(10)<28, listput(marks,[al,c,pts[q][2]])));
  for(a=1,#marks, for(b=a+1,#marks, c1pair(n, marks[a], marks[b])))));
}
print("pairs tested so far: ", cnt[9], ";  pairs skipped (unequal 2-adic denominators, one line would be even): ", cnt[10], ";  relations for parity: ", cnt[13]);

print("== TEST C2: all pairs among progressions of squares with middle root <= NB, common difference, both odd, coprime ==");
{
my(NB=4500, mp=Map(), D, lst, keys, M, Mp, g, b);
for(X=2,NB, for(Y=1,X-1, b=X^2+Y^2; if(issquare(b) && sqrtint(b)<=NB,
   D=2*X*Y; if(mapisdefined(mp,D), mapput(mp,D,concat(mapget(mp,D),[b])), mapput(mp,D,[b])))));
keys=Vec(mp);
my(np=0);
for(q=1,#keys, D=keys[q]; lst=Set(mapget(mp,D));
  if(#lst>=2, for(a=1,#lst, for(c=a+1,#lst,
     M=lst[a]; Mp=lst[c];
     if(M%2==1 && Mp%2==1 && gcd([M,Mp,D])==1,
        np++;
        paircheck(M,Mp,D,primesof([D,M-Mp]),Str("D=",D));
        if(np%7==0, closurecheck(M,Mp,D,primesof([D]),Str("D=",D))))))));
print("pairs from the exhaustive list: ", np);
}
print("pairs tested in total: ", cnt[9], ";  labellings tested: ", cnt[12], " (of which (-1,1): ", cnt[14], ")");
print("sub-cases exercised (labelling (0,1)):  p|D,p|S: ", cnt[1], ";  p|D,p-not-|S units: ", cnt[2], ", unequal poles: ", cnt[3], ", integral+pole: ", cnt[4], ";  p-not-|D,p|S l=0: ", cnt[5], ", 0<l<s: ", cnt[6], ", l>=s: ", cnt[7], ";  p=2: ", cnt[8]);
print("intermediate pair bound: largest |<P,Q>|/bound over all labelled pairs = ", precision(maxratio2,6));
print("bound (1) tested on ", cnt[11], " labelled pairs with m > D+S; slack range [", precision(minslack,6), ", ", precision(maxslack,6), "]");

\\ ---------- named near-misses ----------------------------------------------------
print("== Bremner's square with seven squares (centre 425^2) ==");
{
my(m=425^2, D=565^2-425^2, S=425^2-373^2);
chk("Bremner D-line through centre", issquare(m-D)&&issquare(m+D));
chk("Bremner D-line through 373^2", issquare(m-S-D)&&issquare(m-S)&&issquare(m-S+D));
chk("Bremner S-line through 205^2", issquare(m-D-S)&&issquare(m-D)&&issquare(m-D+S));
chk("Bremner m > D+S", m > D+S);
print("m = ", m, ", D = ", D, " = ", factor(D), ", S = ", S, " = ", factor(S));
paircheck(m-S, m, D, primesof([D,S]), "Bremner");
closurecheck(m-S, m, D, primesof([D]), "Bremner");
my(E=ellinit([-D^2,0]), P=[m-S,sqrtint((m-S)*((m-S)^2-D^2))], Q=[m,sqrtint(m*(m^2-D^2))], g, KS, KD, gD, L=log(425));
g=vector(3,j,gcd(m+(j-2)*D,S)); KS=log(S/(g[1]*g[2]*g[3]))/2;
gD=vector(3,i,gcd(m+(i-2)*S,D)); KD=log(D/(gD[1]*gD[2]*gD[3]))/2;
print("contents on D: ", gD, ", on S: ", g);
print("K_S = ", precision(KS,9), ", K_D = ", precision(KD,9), ", L = ", precision(L,9), ",  K_S/L = ", precision(KS/L,6), ", K_D/L = ", precision(KD/L,6));
print("hhat(P_-) = ", precision(ellheight(E,P)/2,9), ", hhat(P_0) = ", precision(ellheight(E,Q)/2,9), ", <P_-,P_0> = ", precision(ellheight(E,P,Q)/2,9));
print("bound (1): ", precision(KS/2+log(6*m/S)/4-log(2)/6,9), ";  diagonal window [K_D, L+log(2)/2) = [", precision(KD,9), ", ", precision(L+log(2)/2,9), ")");
chk("Bremner K_D <= h < L + log2/2", ellheight(E,P)/2>=KD && ellheight(E,Q)/2>=KD && ellheight(E,P)/2<L+log(2)/2 && ellheight(E,Q)/2<L+log(2)/2);
chk("Bremner h >= (log S - 2K_S)/6", min(ellheight(E,P),ellheight(E,Q))/2 >= (log(S)-2*KS)/6);
\\ the single full S-line gives one mark on E_S; its height window
my(ES=ellinit([-S^2,0]), N=m-D, Qm=[N,sqrtint(N*(N^2-S^2))]);
chk("Bremner S-mark: K_S <= h < L + log2/2", ellheight(ES,Qm)/2>=KS && ellheight(ES,Qm)/2<L+log(2)/2);
print("hhat(Q_-) on E_S = ", precision(ellheight(ES,Qm)/2,9));
}
print("== Parker's square: the two progressions 1,29^2,41^2 and 23^2,37^2,47^2 (difference 840) ==");
{
paircheck(29^2, 37^2, 840, primesof([840,37^2-29^2]), "Parker");
closurecheck(29^2, 37^2, 840, primesof([840]), "Parker");
my(E=ellinit([-840^2,0]));
print("hhat = ", precision(ellheight(E,[29^2,29*41])/2,9), ", ", precision(ellheight(E,[37^2,23*37*47])/2,9), ", pairing ", precision(ellheight(E,[29^2,29*41],[37^2,23*37*47])/2,9));
}

\\ ======================= TEST G: general integral points ========================
\\ The local case analysis does not use that the points are doubles.  Test it on
\\ arbitrary pairs of rational points scaled to integral abscissae.
print("== TEST G: local identity on arbitrary integral pairs (odd primes not dividing gcd(M,M',D); p=2 when M,M' odd and D even) ==");
cg = vector(9);
{
forstep(n=5, 260, 1, if(issquarefree(n),
  my(cb=combos(n,3), E0=cb[1], pts0=cb[2], pts=List(), T=[[0,0],[n,0],[-n,0]], c1, c2, k, D, M, Mp, E, P, Q, Rp, Rm, Xp, Xm, S, pr, s, d, l, ap, a);
  for(q=1,min(#pts0,5), listput(pts,pts0[q][1]); listput(pts,elladd(E0,pts0[q][1],T[1+(q%3)])));
  for(a1=1,#pts, for(b1=a1+1,#pts,
    if(pts[a1][1]!=pts[b1][1] && log(max(abs(numerator(pts[a1][1])),abs(numerator(pts[b1][1]))))/log(10)<25,
    c1=sqrtint(denominator(pts[a1][1])); c2=sqrtint(denominator(pts[b1][1])); k=lcm(c1,c2);
    D=n*k^2; M=pts[a1][1]*k^2; Mp=pts[b1][1]*k^2;
    E=ellinit([-D^2,0]); P=[M,pts[a1][2]*k^3]; Q=[Mp,pts[b1][2]*k^3];
    Rp=elladd(E,P,Q); Rm=ellsub(E,P,Q);
    if(Rp!=[0] && Rm!=[0],
      Xp=Rp[1]/D; Xm=Rm[1]/D; S=abs(M-Mp);
      pr=primesof([n,k,M-Mp]);
      for(t=1,#pr, my(p=pr[t]);
        if(gcd([M,Mp,D])%p!=0,
          s=valuation(S,p); d=valuation(D,p); ap=vd(Xp,p)-vd(Xm,p);
          if(p>2,
            l=valuation(M*(M^2-D^2),p);
            chk(Str("G odd p=",p," n=",n), abs(ap)==2*max(0,s-l));
            if(d>0&&s>0, cg[1]++);
            if(d>0&&s==0, a=max(valuation(M,p),valuation(Mp,p)); if(a==0,cg[2]++, if(a<d,cg[3]++,cg[4]++)));
            if(d==0&&s>0, if(l==0,cg[5]++, if(l<s,cg[6]++,cg[7]++)));
          ,
            if(M%2==1 && Mp%2==1 && D%2==0,
              cg[8]++;
              chk(Str("G p=2 n=",n), abs(ap)==2*(s-2))))))))))));
}
print("sub-cases exercised:  p|D,p|S: ", cg[1], ";  p|D,p-not-|S units: ", cg[2], ", unequal poles: ", cg[3], ", integral+pole: ", cg[4], ";  p-not-|D,p|S l=0: ", cg[5], ", 0<l<s: ", cg[6], ", l>=s: ", cg[7], ";  p=2: ", cg[8]);

print();
print("checks run: ", ntest, ", failures: ", nfail);
if(nfail==0, print("ALL PASS"), print("SOME CHECK FAILED"));
quit(nfail>0);
