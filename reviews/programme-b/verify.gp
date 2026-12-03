\\ Independent checks for the referee report on barrier/programme-b.
\\ Run from the repository root:  nice -n 19 gp -fq reviews/programme-b/verify.gp < /dev/null
\\ Convention: hhat = ellheight/2 (Silverman, Voutier-Yabuta).  All marks live on E_d: y^2 = x^3 + 16 d.
default(nbthreads,1);
default(realprecision,60);
setrand(20261203);

c0 = log(5)/6 + log(3)/3;              \\ 0.634443..., the report's c
sixpart(D) = my(f=factor(abs(D))); prod(i=1,#f~, f[i,1]^(f[i,2]\6));
semiden(x) = my(q=denominator(x)); if(!issquare(q), error("odd denominator")); sqrtint(q);
\\ primitive packet -> [d, s, H, D, marks on E_d]
packet(l) = {
  my(a=l[1],b=l[2],c=l[3],A=a^3,B=b^3,C=c^3,D,s,d);
  D = (A-B-C)^2 - 4*B*C; if(D==0, return(0));
  s = sixpart(D); d = D/s^6;
  [d, s, vecmax(abs(l)), D,
   [[4*b*c/s^2, 4*(A-B-C)/s^3], [4*c*a/s^2, 4*(B-C-A)/s^3], [4*a*b/s^2, 4*(C-A-B)/s^3]]];
}
supnorm(M) = my(m=0); for(i=1,#M[,1], for(j=1,#M, m=max(m,abs(M[i,j])))); m;
sect(l) = {
  my(pk=packet(l), L=log(abs(pk[1])), pd=poledata(pk[1],pk[5]), S=log(pk[2])-pd[1],
     rho=log(pk[3])-log(abs(pk[4]))/6, T=max(1,max(L/6,pd[1])));
  [pk[1], pk[2], precision(pd[1],6), precision(S,6), precision(rho,6), precision(T,6),
   if(S<=T && rho<=T, "favourable", if(S>=rho, "finite", "real"))];
}
gram(E,P) = matrix(#P,#P,i,j, ellheight(E,P[i],P[j])/2);
\\ minimum of a numerical positive definite Gram matrix (0 if numerically singular)
lmin(G) = { my(n=#G); if(abs(matdet(G)) < 1e-30*prod(i=1,n,G[i,i]), return(0)); qfminim(G,,,2)[2]; }
\\ common-pole data: [F, K_*]
poledata(d, P) = {
  my(g = gcd(vector(#P,i,semiden(P[i][1]))), F = log(g), K = F, f);
  if(g>1, f = factor(g); for(i=1,#f~, K += valuation(16*d,f[i,1])*log(f[i,1])/6));
  [F, K];
}
\\ Voutier-Yabuta Theorem 1.2 lower bound on E_d (reduced coefficient b = 16d or 16d/64)
vyrow(d) = {
  my(b = 16*d, E, f, cs = [], row, al, cc, u=log(2), v=log(3));
  if(valuation(b,2) >= 6, b /= 64);
  E = ellinit([0,0,0,0,b]); f = factor(abs(b));
  for(i=1,#f~, if(f[i,1]>3, cs = concat(cs, elllocalred(E,f[i,1])[4])));
  if(#cs==0 || vecmax(cs)==1, row=1,
     if(#select(x->x%3==0,cs)==0, row=2,
        if(#select(x->x%2==0,cs)==0, row=3, row=4)));
  al = [1/6,1/24,1/18,1/36][row];
  cc = if(b<0, [u+v/2, u/4+5*v/48, 2*u/9+v/4+0.004, 0.2247][row],
               [2*u/3+3*v/4+0.006, u/6+v/6+0.002, u/3+v/6+0.004, 0.2262][row]);
  [row, al*log(abs(b)) - cc, b];
}

print("== A. Voutier-Yabuta on whole Mordell-Weil lattices of E_d, 1 <= |d| <= 300 ==");
{
  my(cnt=[0,0,0,0], worst=[1e9,1e9,1e9,1e9], wd=[0,0,0,0], uncert=0, lang=1e9, ld=0, fl=1e9);
  forstep(sg=1,-1,-2, for(m=1,300, my(d=sg*m, E, R, L, mu, vy, LL);
    if(sixpart(d)>1, next);
    E = ellinit([0,0,0,0,16*d]); R = ellrank(E);
    if(R[1]!=R[2], uncert++; next); if(R[1]==0, next);
    if(#R[4] < R[1], uncert++; next);
    L = ellsaturation(E, R[4], 200); mu = lmin(gram(E,L)); if(mu==0, error("singular"));
    vy = vyrow(d); LL = log(abs(d));
    cnt[vy[1]]++;
    if(mu - vy[2] < worst[vy[1]], worst[vy[1]] = mu - vy[2]; wd[vy[1]] = d);
    if(mu - (LL/36 - 0.265) < lang, lang = mu - (LL/36-0.265); ld = d);
    fl = min(fl, mu)));
  print("curves per VY row ", cnt, "  (rank or generators not obtained by ellrank: ", uncert, ")");
  print("min (mu - VY row bound) per row ", apply(x->precision(x,10),worst), " at d = ", wd);
  print("min (mu - (L/36-0.265)) = ", precision(lang,10), " at d = ", ld, ";  min mu = ", precision(fl,10));
}

print("== A2. Targeted classes with bad primes >= 5 of additive type (rows 2-4) ==");
{
  my(cnt=[0,0,0,0], worst=[1e9,1e9,1e9,1e9], wd=[0,0,0,0], P=[5,7,11,13,17,19], E, R, L, mu, vy, LL, lang=1e9, nogen=0);
  for(i=1,#P, for(j=1,#P, if(i==j, next); for(e1=2,4, for(e2=2,4, forstep(sg=1,-1,-2, for(t=1,3,
    my(d = sg*[1,2,3][t]*P[i]^e1*P[j]^e2);
    E = ellinit([0,0,0,0,16*d]); R = ellrank(E);
    if(R[1]!=R[2] || R[1]==0, next);
    if(#R[4] < R[1], nogen++; next);                \\ rank certified but generators not found
    L = ellsaturation(E, R[4], 200); mu = lmin(gram(E,L)); if(mu==0, error("singular"));
    vy = vyrow(d); LL = log(abs(d)); cnt[vy[1]]++;
    lang = min(lang, mu - (LL/36 - 0.265));
    if(mu - vy[2] < worst[vy[1]], worst[vy[1]] = mu - vy[2]; wd[vy[1]] = d)))))));
  print("curves per VY row ", cnt, "  (skipped: rank certified, no generator found: ", nogen, ")");
  print("min (mu - VY row bound) per row ", apply(x->precision(x,10),worst), " at d = ", wd);
  print("min (mu - (L/36-0.265)) = ", precision(lang,10));
}

print("== B. Random primitive packets: upper bound h <= log H + c and the three floors ==");
{
  my(n=0, up=-1e9, upl, flo=[1e9,1e9,1e9], sing=0, sizes=[10,100,10^3,10^4,10^6], l, pk, E, G, mu, pd, cfl);
  for(it=1,600,
    my(N = sizes[(it%5)+1], sgn = (it%3==0));
    l = vector(3,i, random(N)+1); if(!sgn, l = vector(3,i,l[i]*(-1)^random(2)));
    if(it%7==0, l = [N, N, 1+random(3)]);           \\ near the discriminant sextic
    l = l/gcd(l); pk = packet(l); if(pk==0, next);
    E = ellinit([0,0,0,0,16*pk[1]]);
    G = gram(E, pk[5]); n++;
    for(i=1,3, if(G[i,i]-log(pk[3]) > up, up = G[i,i]-log(pk[3]); upl = l));
    mu = lmin(G); if(mu==0, sing++; next);
    pd = poledata(pk[1], pk[5]); cfl = if(pk[1]>0, 0.354, log(2)/3);
    flo[1] = min(flo[1], mu - 0.074);
    flo[2] = min(flo[2], mu - (log(abs(pk[1]))/36 - 0.265));
    flo[3] = min(flo[3], mu - (pd[2] - cfl)));
  print(n, " packets; max(hhat - log H) = ", precision(up,10), " (c = ", precision(c0,10), ") at ", upl);
  print("numerically singular 3-mark Gram (skipped for mu): ", sing);
  print("min margins mu-0.074, mu-(L/36-0.265), mu-(K*-c): ", apply(x->precision(x,8),flo));
}

print("== B2. Stress near the extremal discriminant D ~ 5 H^6 and near the sextic ==");
{
  my(up=-1e9, upl, n=0);
  for(N=2,400, for(j=0,3, for(k=0,3, foreach([[N,N-j,-(N-k)],[N,-(N-j),N-k],[N,N-j,1+k],[N,1+j,1+k]], l,
    if(vecmin(abs(l))==0, next); l=l/gcd(l); my(pk=packet(l)); if(pk==0, next); n++;
    my(E=ellinit([0,0,0,0,16*pk[1]]));
    for(i=1,3, my(hh=ellheight(E,pk[5][i])/2-log(pk[3])); if(hh>up, up=hh; upl=l))))));
  print(n, " packets; max(hhat - log H) = ", precision(up,10), " at ", upl, "  (bound c = ", precision(c0,10), ")");
}

print("== B3. Local constants behind the floors, on marks and on words with coefficients in [-2,2] ==");
{
  my(diag=[1e9,-1e9], fl=[1e9,1e9], wq=-1e9, n=0, sizes=[10,100,1000], l, pk, E, x, t, hh);
  for(it=1,150,
    l = vector(3,i,(random(sizes[(it%3)+1])+1)*(-1)^random(2)); l=l/gcd(l); pk=packet(l); if(pk==0, next);
    E = ellinit([0,0,0,0,16*pk[1]]);
    forvec(w=vector(3,i,[-2,2]), if(w==[0,0,0], next);
      my(Q=[0]); for(i=1,3, Q=elladd(E,Q,ellmul(E,pk[5][i],w[i]))); if(Q==[0] || Q[1]==0, next);
      x=Q[1]; t=x^3/(16*pk[1]); hh=ellheight(E,Q)/2; n++;
      if(vecsum(abs(w))==1,
        my(dc = hh - log(max(abs(numerator(t)),abs(denominator(t))))/6);
        diag[1]=min(diag[1], dc - if(pk[1]>0,-0.5216,-0.50571)); diag[2]=max(diag[2], dc));
      my(k=if(pk[1]>0,1,2)); fl[k]=min(fl[k], hh - log(denominator(t))/6);
      my(W=t/4); wq=max(wq, log(max(abs(numerator(W)),abs(denominator(W)))) - 6*hh)));
  print(n, " points; on marks: min margin of hhat-h(t)/6 over its lower bound (-0.5216 / -0.50571) = ", precision(diag[1],8), ",  max hhat-h(t)/6 = ", precision(diag[2],8), " [bound 0.36621]");
  print("min(hhat - finite depths): d>0 ", precision(fl[1],8), " [bound -0.354],  d<0 ", precision(fl[2],8), " [bound ", precision(-log(2)/3,6), "]");
  print("max(h(W) - 6 hhat) = ", precision(wq,8), "  [prior bound log 18 = ", precision(log(18),8), "]");
}

print("== C. Common-pole floor with poles at 2, 3 (and 5): exhaustive small packets ==");
{
  my(found=[0,0,0], worst=[1e9,1e9,1e9], wl=vector(3), N=45, l, pk, E, G, mu, pd, g, cfl);
  for(a=1,N, for(b=-N,N, for(c=-N,N,
    if(b==0||c==0, next); l=[a,b,c]; if(gcd(l)!=1, next);
    my(D=(a^3-b^3-c^3)^2-4*b^3*c^3); if(D==0, next);
    if(valuation(D,2)<6 && valuation(D,3)<6 && valuation(D,5)<6, next);
    pk = packet(l); g = gcd(vector(3,i,semiden(pk[5][i][1])));
    if(g==1, next);
    E = ellinit([0,0,0,0,16*pk[1]]); mu = lmin(gram(E,pk[5])); if(mu==0, next);
    pd = poledata(pk[1], pk[5]); cfl = if(pk[1]>0, 0.354, log(2)/3);
    for(j=1,3, my(p=[2,3,5][j]); if(g%p==0, found[j]++;
      if(mu-(pd[2]-cfl) < worst[j], worst[j] = mu-(pd[2]-cfl); wl[j] = [l, pk[1], g, precision(mu,8), precision(pd[2],8)]))))));
  print("packets with common pole at 2,3,5: ", found);
  for(j=1,3, print("  p=", [2,3,5][j], " min(mu-(K*-c)) = ", precision(worst[j],8), "  witness [line,d,g,mu,K*] ", wl[j]));
}

print("== C2. Deep common poles at 2 and 3 (constructed packets), subgroup check on words ==");
{
  \\ (a,1,4) with a^3 = 81 mod 2^N makes v2(D) large and all three marks 2-adic poles;
  \\ (a,1,9) with a^3 = (1+27)^2 mod 3^N does the same at 3 (cubing is bijective on these unit groups only
  \\ up to the 3-adic caveat, so we just search a over a residue class).
  my(ex = List(), Ns = [13,14,15,16,17,18,19,20,24,25,26,27]);
  for(k=1,#Ns, my(N=Ns[k], a=truncate(sqrtn(81+O(2^(N+3)),3)), l);
    if(a%2==0, a += 2^(N+3)); l=[a,1,4]/gcd([a,1,4]); if(!setsearch(Set(apply(x->x[2],Vec(ex))),l), listput(ex, [2,l])));
  for(N=8,14, my(m=3^N, l, found=0);
    forstep(a=1, 2*10^6, 1, if(a%3 && (Mod(a,m)^3==Mod(28^2,m)), l=[a,1,9]; if(!setsearch(Set(apply(x->x[2],Vec(ex))),l), listput(ex,[3,l])); found=1; break));
    if(!found, print("no 3-adic example for N=",N)));
  for(i=1,#ex, my(p=ex[i][1], l=ex[i][2], pk=packet(l), g, j, E, mu, pd, cfl, bad=0, nw=0);
    if(pk==0, next);
    g = gcd(vector(3,t,semiden(pk[5][t][1]))); j = valuation(g,p); if(j==0, print("  ",l," no common pole at ",p); next);
    E = ellinit([0,0,0,0,16*pk[1]]);
    forvec(w=vector(3,t,[-3,3]), if(w==[0,0,0], next);
      my(Q=[0]); for(t=1,3, Q = elladd(E, Q, ellmul(E, pk[5][t], w[t])));
      if(Q==[0], next); nw++; if(valuation(Q[1],p) > -2*j, bad++));
    mu = lmin(gram(E,pk[5])); pd = poledata(pk[1],pk[5]); cfl = if(pk[1]>0, 0.354, log(2)/3);
    print("  p=",p," v_p(g)=",j," v_p(16d)=",valuation(16*pk[1],p)," words ",nw," leaving depth: ",bad,
          "  mu=",precision(mu,6)," K*-c=",precision(pd[2]-cfl,6)));
}

print("== D. Section 3 examples ==");
{
  my(b=6291751, m=1, l=[1,b,25], pk=packet(l));
  print("p=5 local example: b^3 congruence ", Mod(b,5^(3*m+7))^3 == (1+5^(3*m))^2+5^(3*m+6),
        ", v5(D)=", valuation(pk[4],5), ", v5(s)=", valuation(pk[2],5),
        ", 5-depths ", vector(3,i,valuation(semiden(pk[5][i][1]),5)));
}
{
  print("(1,1,25): [d,s,F,S,rho,T,sector] ", sect([1,1,25]));
  print("(10464,10464,1): ", sect([10464,10464,1]));
  my(ok=1); forstep(q=3,61,2, my(r=sect([1,1,q^2])); if(r[7]!="finite", ok=0; print("  q=",q," ",r)));
  print("(1,1,q^2), q odd 3..61 all in finite sector: ", ok);
}
{
  \\ conic identity, with sign
  my(D=('a^3-'b^3-'c^3)^2-4*'b^3*'c^3, Dc = subst(subst(subst(D,'a,'u*('u+'v)),'b,'v*('u+'v)),'c,'u^2+'u*'v+'v^2));
  print("conic D identity: ", Dc + 'u^3*'v^3*('u^2+'u*'v+'v^2)^2*(4*'u^2+7*'u*'v+4*'v^2) == 0);
  print("(2,3,4): D = ", (8-27-64)^2-4*27*64);
}

print("== E. Lattice lemma: integral basis of the saturated kernel with sup-norm <= Delta ==");
{
  my(tests=0, worstratio=0, fails=0);
  for(it=1,400,
    my(r=1+random(5), n=r+1+random(5), M, Bs, Mc, best=0, I, A, J, R, P, Hn, lift, sup, idx);
    M = matrix(r,n,i,j, random(13)-6);
    if(it%4==0, M = M*matrix(n,n,i,j,(i==j)+(j==i+1)*random(3)));   \\ correlated columns
    if(matrank(M)<r, next);
    Bs = mathnf(M); Mc = Bs^-1*M;                       \\ coordinates in an integral basis of the span
    forsubset([n,r], S, my(v=abs(matdet(vecextract(Mc,"..",Vec(S))))); if(v>best, best=v; I=Vec(S)));
    J = setminus([1..n], I);
    R = matkerint(Mc);                                   \\ saturated relation lattice (n x k)
    P = vecextract(R, J, "..");                          \\ projection to the k extra slots
    idx = abs(matdet(P)); if(idx != best, fails++; print("index mismatch ", M));
    Hn = mathnf(P); A = vecextract(Mc,"..",I);
    lift = matrix(n,#J); for(j=1,#J, my(z=Hn[,j], x=-A^-1*vecextract(Mc,"..",J)*z);
      for(t=1,r, lift[I[t],j]=x[t]); for(t=1,#J, lift[J[t],j]=z[t]));
    if(denominator(lift)!=1 || Mc*lift != 0, fails++; print("not a relation ", M));
    if(abs(matdet(matsolve(R~*R, R~*lift))) != 1, fails++; print("not a basis ", M));
    sup = supnorm(lift); if(sup > best, fails++; print("bound fails ", M));
    tests++; worstratio = max(worstratio, sup/best));
  print(tests, " random tests, failures ", fails, ", max sup/Delta = ", worstratio);
}

print("== F. Hermite constants, coefficient bounds and counts ==");
{
  my(gr = [1, 4/3, 2, 4, 8, 64/3, 64, 256]);   \\ gamma_r^r, r = 1..8
  for(r=2,8, my(B = sqrtint(floor(gr[r]*97^r)));
    \\ guard: B^2 <= gamma^r 97^r < (B+1)^2 exactly
    if(!(B^2 <= gr[r]*97^r && (B+1)^2 > gr[r]*97^r), error("floor"));
    my(c1 = binomial(9,r)*B*(2*B+1)^(r*(9-r)), c2 = 4*binomial(9,r)*3^(r*(9-r))*B^9);
    print("r=",r," B_r=",B,"  pivot-chart digits ",#digits(c1),"  refined bound digits ",#digits(c2)));
  for(r=4,6, my(th=sum(j=-9,9,'x^(j^2))^r, N=sum(k=0,96,polcoef(th,k,'x)));
    print("r=",r," N_r=",N,"  N_r^(9-r) ~ 10^", precision(log(N^(9-r))/log(10),5)));
  print("prod_{j=2}^8 zeta(j) = ", precision(prod(j=2,8,zeta(j)),6));
}
