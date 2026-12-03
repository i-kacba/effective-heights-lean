\\ Numerical tests on genuine data, written from PROOF-REWRITTEN.md of this folder
\\ (not from the repository's replays).  PARI/GP 2.15 or later.
\\
\\ Run:  gp -q genuine.gp
\\
\\ Conventions of the rewritten proof.
\\   E_N : y^2 = x^3 - N^2 x,  X = x/N.
\\   hhat = Silverman's canonical height, hhat(R) = (1/2) lim 4^-l h(x(2^l R));
\\   PARI's ellheight is twice that (measured below, test H0).
\\   <P,Q> = (hhat(P+Q) - hhat(P-Q))/4, so <P,P> = hhat(P).
\\   For a point whose abscissa X is rational (its ordinate may be quadratic),
\\   hhat = (1/2) h(X) + xi(X) when X has odd numerator and even denominator, and
\\   hhat(R) = hhat(2R)/4 otherwise (after one duplication the shape always holds).
\\   Two points with rational abscissae and quadratic ordinates of different square
\\   classes, or one rational and one not, pair to zero (a Galois automorphism negates
\\   exactly one of them).
\\
\\ A "configuration" is m = e^2, D, S with two full D-lines of integer squares (two
\\ rational marks) and the third D-mark at a rational abscissa with, in general, a
\\ quadratic ordinate.  Its Gram matrices over Qbar satisfy every input of Theorem A
\\ that the proof uses (the third mark has the same height window; its pairings vanish),
\\ so Theorem A's conclusion must hold for them.  This is the genuine data available:
\\ no magic square of nine squares is known.

default(realprecision, 150);
default(parisize, 800000000);
\\ 2-descent generators of E_n, n squarefree, 5 <= n <= 400, computed once
RK = vector(400, n, if(n >= 5 && issquarefree(n), ellrank(ellinit([-n^2, 0]))[4], []));

nfail = 0; ntest = 0;
chk(name, c) = { ntest++; if(!c, nfail++; if(nfail < 60, print("FAIL ", name))); };

\\ ---------------------------------------------------------------- heights
hnaive(X) = log(max(abs(numerator(X)), abs(denominator(X))));
Xdbl(X) = (X^2+1)^2/(4*X*(X^2-1));
xi(X) = { my(s = 0., Xr = X*1., w); for(l = 0, 110, w = min(abs(Xr), 1/abs(Xr)); s += 4.^(-l-1)*log(1+w^2); Xr = (Xr^2+1)^2/(4*Xr*(Xr^2-1))); s };
shapeok(X) = (abs(numerator(X)) % 2 == 1) && (denominator(X) % 2 == 0);
hq(X) = if(shapeok(X), hnaive(X)/2 + xi(X), my(X2 = Xdbl(X)); (hnaive(X2)/2 + xi(X2))/4);

\\ pairing of two points with rational abscissae x1 != x2 on E_N, ordinates y_i = +sqrt(Y_i),
\\ Y1*Y2 a perfect square (same class, or both rational)
pairx(x1, x2, Y1, Y2, N) = {
  my(yy = sqrtint(Y1*Y2), xs, xd);
  xs = (Y1 + Y2 - 2*yy)/(x1-x2)^2 - x1 - x2;     \\ x(P+Q)
  xd = (Y1 + Y2 + 2*yy)/(x1-x2)^2 - x1 - x2;     \\ x(P-Q)
  (hq(xs/N) - hq(xd/N))/4
};

\\ Gram matrix over Qbar of the three marks at integer abscissae xs on E_N.
\\ Returns [G, rat (0/1 vector), crosscheck error with PARI on rational pairs]
axisgram(xs, N) = {
  my(Y = vector(3, i, xs[i]*(xs[i]^2 - N^2)), rat = vector(3, i, issquare(Y[i])), G = matrix(3,3), E, err = 0., pp);
  for(i = 1, 3, G[i,i] = hq(xs[i]/N));
  for(i = 1, 3, for(j = i+1, 3,
     if(issquare(Y[i]*Y[j]), G[i,j] = pairx(xs[i], xs[j], Y[i], Y[j], N), G[i,j] = 0.);
     G[j,i] = G[i,j]));
  \\ PARI's ellheight factors the discriminant: cross-check only when N is small enough
  if(N > 10^40, return([G, rat, 0.]));
  E = ellinit([-N^2, 0]);
  for(i = 1, 3, if(rat[i], err = max(err, abs(ellheight(E, [xs[i], sqrtint(Y[i])])/2 - G[i,i]))));
  for(i = 1, 3, for(j = i+1, 3, if(rat[i] && rat[j],
     pp = ellheight(E, [xs[i], sqrtint(Y[i])], [xs[j], sqrtint(Y[j])])/2; err = max(err, abs(pp - G[i,j])))));
  [G, rat, err]
};

\\ top-pair Gram determinant (two largest diagonals; ties broken arbitrarily)
toppair(G) = { my(h = vector(3, i, G[i,i]), o = vecsort(h, , 1+4)); G[o[1],o[1]]*G[o[2],o[2]] - G[o[1],o[2]]^2 };

\\ inputs of Theorem A on one axis: marks at Mv on E_N, opposite step Sp, opposite middles Nv
\\ returns [windows ok, trace ok, pairing ok, K (own depth), Kopp]
inputsA(G, Mv, N, Sp, Nv, m) = {
  my(L = log(m)/2, g = vector(3, i, gcd(Mv[i], N)), gp = vector(3, j, gcd(Nv[j], Sp)), K, Kp, win = 1, tr, pr = 1, cap);
  K = log(N/(g[1]*g[2]*g[3]))/2; Kp = log(Sp/(gp[1]*gp[2]*gp[3]))/2;
  for(i = 1, 3, win = win && (G[i,i] >= log(Mv[i]/g[i])/2) && (G[i,i] < log((Mv[i]+N)/g[i])/2) && (G[i,i] < L + log(2)/2) && (G[i,i] >= K));
  tr = (G[1,1]+G[2,2]+G[3,3] > 2*L + K);
  cap = Kp/2 + log(6*m/Sp)/4 - log(2)/6;
  \\ the cancelled form of the same bound (Theorem A, Step 1)
  chk("cancelled form of the pairing bound equals the original", abs(cap - (L/2 + log(6)/4 - log(2)/6 - log(gp[1]*gp[2]*gp[3])/4)) < 1e-100);
  for(i = 1, 3, for(j = i+1, 3, pr = pr && (abs(G[i,j]) < cap)));
  [win, tr, pr, K, Kp, cap]
};

Tfun(e) = 2*(e-1)*sqrt(2*e-1);
fcl(n) = { my(d = gcd(6, n), b = 4*n*(6/d)^2); log((b+1)^2 + b^2)/4 };

\\ ================================================================== TEST H0
print("== H0: x-only height formula against PARI (factor 2 measured) ==");
{
  my(E = ellinit([-34^2, 0]), G = ellrank(E)[4], R, X, r1 = 10., r2 = 0.);
  for(a = 1, 3, for(b = -3, 3, R = elladd(E, ellmul(E, G[1], a), ellmul(E, G[2], b));
     if(R != [0], X = R[1]/34; my(q = ellheight(E, R)/hq(X)); r1 = min(r1, q); r2 = max(r2, q))));
  print("ellheight / hq on 21 points of E_34: [", precision(r1, 25), ", ", precision(r2, 25), "]");
  chk("H0 PARI height = 2 * x-only formula", abs(r1-2) < 1e-60 && abs(r2-2) < 1e-60);
}

\\ ================================================================== TEST F: class floor
print("== F: class floor  mu >= f(n)  on rational doubles of E_n (Lemma 3.2) ==");
cF = vector(4); minratio = 100.; minratioN = 0; minvy = 100.;
{
forstep(n = 5, 400, 1, if(issquarefree(n),
  my(E = ellinit([-n^2, 0]), G = RK[n], r = #G, pts = List(), T = [[0,0],[n,0],[-n,0]], R, R2, X, X1, A1, B1, bn, d, h);
  if(r == 0, next);
  d = gcd(6, n); bn = 4*n*(6/d)^2;
  for(a = 0, 3, for(b = if(r >= 2, -3, 0), if(r >= 2, 3, 0), if(a != 0 || b != 0,
     R = ellmul(E, G[1], a); if(r >= 2, R = elladd(E, R, ellmul(E, G[2], b)));
     if(R != [0], listput(pts, R)))));
  for(k = 1, #pts, for(t = 0, 3,
     R = if(t == 0, pts[k], elladd(E, pts[k], T[t]));
     if(R == [0], next);
     cF[1]++;
     h = ellheight(E, R)/2;
     chk(Str("F1 4 hhat(R) >= f(n), n=", n), 4*h >= fcl(n));
     \\ the key step: first reduced denominator >= b_n and numerator >= denominator + 1
     X1 = Xdbl(R[1]/n); A1 = numerator(X1); B1 = abs(denominator(X1));
     chk(Str("F2 B_1 >= b_n and A_1 >= B_1 + 1, n=", n), B1 >= bn && A1 >= B1 + 1);
     R2 = elladd(E, R, R); cF[2]++;
     h = ellheight(E, R2)/2;
     chk(Str("F3 hhat(double) >= f(n), n=", n), h >= fcl(n));
     \\ side claim of PART2 s2 (not used by the statement): four times the Voutier-Yabuta floor
     \\ is (1/2)log n + (5/4)log 2 (n even), (1/2)log n + (9/4)log 2 (n odd); numerical sanity check only
     my(vy = log(n)/2 + if(n % 2 == 0, 5/4, 9/4)*log(2));
     cF[3]++; if(h < vy, cF[4]++);
     minvy = min(minvy, h/vy);
     if(h/fcl(n) < minratio, minratio = h/fcl(n); minratioN = n)))));
}
print("points: ", cF[1], ", doubles: ", cF[2], "; least hhat(double)/f(n) = ", precision(minratio, 8), " (n = ", minratioN, ")");
print("side claim (VY clause, diagnostic): doubles below (1/2)log n + c log 2: ", cF[4], " of ", cF[3], "; least ratio ", precision(minvy, 6));

\\ ================================================================== TEST T: rank-two lattices
print("== T: rank-two lattices of doubles: covolume relation bound with the class floor ==");
cT = vector(3); worstT = 0.;
{
forstep(n = 5, 400, 1, if(issquarefree(n),
  my(E = ellinit([-n^2, 0]), Gn = RK[n], G0, V, B, GL, mu, nn, c, P, h, Del, ok);
  if(#Gn < 2, next);
  G0 = matrix(2, 2, i, j, 4*ellheight(E, Gn[i], Gn[j])/2);       \\ Gram of 2G1, 2G2
  forvec(w = [[-2,2],[-2,2],[-2,2],[-2,2],[-2,2],[-2,2]],
    V = [w[1], w[2]; w[3], w[4]; w[5], w[6]];
    if(matrank(V) < 2 || cT[1] > 4000, next);
    if(V[1,] == 0 || V[2,] == 0 || V[3,] == 0, next);
    if(random(9) != 0, next);                                    \\ thin the sample
    cT[1]++;
    B = mathnf(V~);                                              \\ basis of the lattice, coordinates in (2G1,2G2)
    GL = B~ * G0 * B;
    mu = qfminim(GL, , , 2)[2];
    nn = [V[2,1]*V[3,2]-V[3,1]*V[2,2], V[3,1]*V[1,2]-V[1,1]*V[3,2], V[1,1]*V[2,2]-V[2,1]*V[1,2]];
    c = nn/content(nn);
    h = vector(3, k, (V[k,] * G0 * V[k,]~));
    Del = matdet(GL);
    \\ identity: Gram det of the pair complementary to k = (minor in a lattice basis)^2 * covolume^2
    my(Cf = matsolve(B, V~), mn = [Cf[1,2]*Cf[2,3]-Cf[1,3]*Cf[2,2], Cf[1,3]*Cf[2,1]-Cf[1,1]*Cf[2,3], Cf[1,1]*Cf[2,2]-Cf[1,2]*Cf[2,1]]);
    for(k = 1, 3, my(i = (k%3)+1, j = ((k+1)%3)+1);
       chk("T1 Gram det of a pair = minor^2 * covolume", abs(h[i]*h[j] - (V[i,]*G0*V[j,]~)^2 - mn[k]^2*Del) < 1e-80*(1+h[i]*h[j])));
    chk("T2 c is the primitive minor vector", abs(content(mn)) == 1 && (mn == c || mn == -c));
    chk("T3 covolume >= (3/4) mu^2", Del >= 3/4*mu^2 - 1e-80);
    chk(Str("T4 mu >= f(n), n=", n), mu >= fcl(n));
    chk("T5 |c|_sup <= 2 max h /(sqrt3 mu)", vecmax(abs(c)) <= 2*vecmax(h)/(sqrt(3)*mu) + 1e-80);
    chk("T6 |c|_sup < 8 max h /(sqrt3 log 1201)", vecmax(abs(c)) < 8*vecmax(h)/(sqrt(3)*log(1201)));
    worstT = max(worstT, vecmax(abs(c))/(2*vecmax(h)/(sqrt(3)*mu))));
  cT[2]++));
}
print("curves of rank >= 2: ", cT[2], "; triples: ", cT[1], "; largest |c|_sup / (2 max h/(sqrt3 mu)) = ", precision(worstT, 8));

\\ ================================================================== configurations
\\ common bookkeeping for a configuration (m, D, S); xsD = D-mark abscissae (index -1,0,1)
cP = vector(12); minA_D = 100.; minA_S = 100.; maxpair = 0.; maxpair712 = 0.;
sevens = List();

\\ returns [GD, ratD, GS, ratS, inD, inS, L]
config(m, D, S, tag) = {
  my(e = sqrtint(m), L = log(e), xsD = [m-S, m, m+S], xsS = [m-D, m, m+D], gD, gS, inD, inS, GD, GS, nsq);
  if(e^2 != m, error("centre not a square"));
  gD = axisgram(xsD, D); gS = axisgram(xsS, S);
  GD = gD[1]; GS = gS[1];
  chk(Str("x-only heights agree with PARI on rational marks ", tag), gD[3] < 1e-60 && gS[3] < 1e-60);
  inD = inputsA(GD, xsD, D, S, xsS, m);
  inS = inputsA(GS, xsS, S, D, xsD, m);
  \\ number of squares among the nine cells
  nsq = sum(i = -1, 1, sum(j = -1, 1, issquare(m + i*S + j*D)));
  [GD, gD[2], GS, gS[2], inD, inS, L, nsq]
};

testA(cf, tag) = {
  my(GD = cf[1], GS = cf[3], inD = cf[5], inS = cf[6], L = cf[7], e = exp(L), r);
  chk(Str("inputs on D hold ", tag), inD[1] && inD[2] && inD[3]);
  chk(Str("inputs on S hold ", tag), inS[1] && inS[2] && inS[3]);
  if(e > 54.5,
    for(i = 1, 3, for(j = i+1, 3,
       chk(Str("|<P,Q>| < 7L/12 ", tag), abs(GD[i,j]) < 7*L/12 && abs(GS[i,j]) < 7*L/12);
       if(GD[i,j] != 0, maxpair712 = max(maxpair712, abs(GD[i,j])/(7*L/12)));
       if(GD[i,j] != 0, maxpair = max(maxpair, abs(GD[i,j])/inD[6])))));
  if(e >= 65,
    cP[1]++;
    r = toppair(GD)/L^2; minA_D = min(minA_D, r);
    chk(Str("Theorem A on D: top-pair det > 5L^2/48 ", tag), r > 5/48);
    r = toppair(GS)/L^2; minA_S = min(minA_S, r);
    chk(Str("Theorem A on S: top-pair det > 5L^2/48 ", tag), r > 5/48));
};

print("== P: pairs of full D-lines from the exhaustive list of progressions of squares ==");
{
  my(NB = 60000, mp = Map(), keys, lst, M, Mp, D, m, S, b0, X0, Y0, cf, npair = 0);
  for(r = 2, sqrtint(NB), for(s = 1, r-1,
     if(gcd(r, s) != 1 || (r - s) % 2 == 0, next);
     b0 = r^2 + s^2; if(b0 > NB, next);
     X0 = r^2 - s^2; Y0 = 2*r*s;
     for(k = 1, NB\b0,
        D = 2*k^2*X0*Y0;
        if(mapisdefined(mp, D), mapput(mp, D, concat(mapget(mp, D), [(k*b0)^2])), mapput(mp, D, [(k*b0)^2])))));
  keys = Vec(mp);
  for(q = 1, #keys, D = keys[q]; lst = Set(mapget(mp, D));
    if(#lst < 2, next);
    for(a = 1, #lst, for(c = a+1, #lst,
      M = lst[a]; Mp = lst[c];
      if(M % 2 == 0 || Mp % 2 == 0 || gcd([M, Mp, D]) != 1, next);
      npair++;
      \\ orientation o2: m = larger middle, P_- at the smaller, P_+ algebraic at 2M'-M
      \\ orientation o1: m = smaller middle, P_+ at the larger, P_- algebraic at 2M-M'
      for(o = 1, 2,
        if(o == 2, m = Mp; S = Mp - M, m = M; S = Mp - M);
        if(D % 24 || S % 24 || gcd([m, D, S]) != 1 || m <= D + S, next);
        cP[2]++;
        cf = config(m, D, S, Str("D=", D, " m=", m));
        if(cf[8] >= 7, listput(sevens, [m, D, S, cf[8]]));
        testA(cf, Str("D=", D, " m=", m))))));
  print("pairs of full lines with common D, both middles odd, gcd 1: ", npair, "; board-like orientations: ", cP[2], "; with e >= 65: ", cP[1]);
}
print("largest |<P,Q>| / pairing bound = ", precision(maxpair, 6), ";  largest |<P,Q>|/(7L/12) = ", precision(maxpair712, 6));
print("least top-pair det / L^2: D-axis ", precision(minA_D, 6), ", S-axis ", precision(minA_S, 6), "   (claimed > 5/48 = ", precision(5/48., 6), ")");
print("configurations with at least seven square cells: ", Vec(sevens));

\\ ================================================================== Bremner
print("== Bremner's square with seven squares (centre 425^2) as a configuration ==");
{
  my(m = 425^2, D = 565^2 - 425^2, S = 425^2 - 373^2, cf, GD, GS, L);
  cf = config(m, D, S, "Bremner");
  GD = cf[1]; GS = cf[3]; L = cf[7];
  print("squares among the nine cells: ", cf[8], "; rational marks D: ", cf[2], ", S: ", cf[4]);
  print("G_D/L = ", precision(GD/L, 6));
  print("G_S/L = ", precision(GS/L, 6));
  print("K_D/L = ", precision(cf[5][4]/L, 6), ", K_S/L = ", precision(cf[6][4]/L, 6));
  print("top-pair det/L^2: D ", precision(toppair(GD)/L^2, 6), ", S ", precision(toppair(GS)/L^2, 6));
  testA(cf, "Bremner");
  \\ crossing inequality (4) of PART2, on the full crossing pairs (rational marks on both axes)
  for(i = 1, 3, for(j = 1, 3, if(cf[2][i] && cf[4][j],
     my(ii = i-2, jj = j-2, bd = if(ii*jj >= 0, L, L - log(2)/2));
     chk(Str("crossing (4) at (", ii, ",", jj, ")"), GD[i,i] + GS[j,j] >= bd);
     print("crossing pair (", ii, ",", jj, "): h+k = ", precision(GD[i,i]+GS[j,j], 8), " >= ", precision(bd, 8)))));
}

\\ ================================================================== TEST R: dependent pairs
print("== R: two marks that are multiples of one point (genuine two-support relations) ==");
cR = vector(12); worstTwo = 0.; minKS = 100.; minEig = 100.; normsR = List();

\\ local coefficient tests of THEOREM s3 on a relation cm*P_- + c0*P_0 + cp*P_+ = O (rational marks with
\\ positive ordinates ym, y0, yp; use 0 for an absent mark), at every prime p | gcd(D,S) and at 2.
localtests(m, D, S, cv, yv, tag) = {
  my(pr = factor(gcd(D, S), 10^5)[,1], p, s, a, C, Del, ok, yvv);
  for(t = 1, #pr, p = pr[t]; if(p > 10^5 || !isprime(p), next); s = valuation(S, p);
    if(yv[2] % p == 0, next);                       \\ y_0 must be a unit
    a = cv;
    for(i = 1, 3, if(i != 2 && a[i] != 0,
       if(p == 2, if((yv[i] - yv[2]) % 4 != 0, a[i] = -a[i]), if((yv[i] - yv[2]) % p != 0, a[i] = -a[i]))));
    C = a[1] + a[2] + a[3]; Del = a[3] - a[1];
    if(p == 2,
      ok = if(C != 0, valuation(C, 2) >= s - 1, valuation(Del, 2) >= s - 2),
      ok = if(C != 0, valuation(C, p) >= s, valuation(Del, p) >= s));
    cR[7]++;
    chk(Str("coefficient test at p=", p, " ", tag), ok));
};

{
forstep(n = 5, 400, 1, if(issquarefree(n),
  my(E = ellinit([-n^2, 0]), Gn = RK[n], G, A, mk = List(), x, al, cc);
  if(#Gn == 0, next);
  G = Gn[1];
  A = if(ellheight(E, G) < 4, 6, if(ellheight(E, G) < 12, 4, 3));
  for(a = 1, A, x = ellmul(E, G, 2*a)[1]; al = sqrtint(numerator(x)); cc = sqrtint(denominator(x));
     if(al^2 != numerator(x) || cc^2 != denominator(x), error("double abscissa not a square"));
     listput(mk, [al, cc, a]));
  for(i = 1, #mk, for(j = i+1, #mk,
    my(ka = mk[i], kb = mk[j], k, ra, rb, D, M1, M2, gg, aa, bb, gab, E2, P1, P2, M, Mp, m, S, cf, cv, yv, rel, q, H, L, e);
    if(valuation(ka[2], 2) != valuation(kb[2], 2), next);
    k = lcm(ka[2], kb[2]); ra = ka[1]*(k/ka[2]); rb = kb[1]*(k/kb[2]);
    D = n*k^2; M1 = ra^2; M2 = rb^2; gg = gcd([M1, M2, D]);
    D /= gg; M1 /= gg; M2 /= gg;
    if(M1 % 2 == 0 || M2 % 2 == 0, next);
    cR[1]++;
    gab = gcd(ka[3], kb[3]); aa = ka[3]/gab; bb = kb[3]/gab;    \\ bb*mark(a) = +- aa*mark(b)
    E2 = ellinit([-D^2, 0]);
    P1 = [M1, sqrtint(M1*(M1^2-D^2))]; P2 = [M2, sqrtint(M2*(M2^2-D^2))];
    rel = if(ellmul(E2, P1, bb) == ellmul(E2, P2, aa), -1, if(ellmul(E2, P1, bb) == ellmul(E2, P2, -aa), 1, 0));
    chk("R0 relation between the two marks recovered", rel != 0);
    \\ relation bb*P1 + rel*aa*P2 = O ; parity (Lemma 6.1): 8 | D and odd middles
    if(D % 8 == 0, cR[2]++; chk(Str("R1 parity of a genuine relation, n=", n), (aa + bb) % 2 == 0));
    q = max(aa, bb);
    \\ two-support: q^2 hhat(R) = max of the two heights, hhat(R) >= f(n)
    \\ heights by the x-only formula (PARI's ellheight would factor the huge discriminant of E_D)
    my(h1 = hq(M1/D), h2 = hq(M2/D), hR = 4*gab^2*ellheight(E, G)/2);
    chk("R2 Bezout: heights are aa^2 hhat(R), bb^2 hhat(R)", abs(h1 - aa^2*hR) < 1e-50*h1 && abs(h2 - bb^2*hR) < 1e-50*h2);
    chk("R3 q^2 f(n) <= max height", q^2*fcl(n) <= max(h1, h2));
    \\ board-like orientation o2 (m = larger middle; P_- at the smaller; P_+ algebraic)
    if(M1 < M2, M = M1; Mp = M2; cv = [bb, rel*aa, 0], M = M2; Mp = M1; cv = [rel*aa, bb, 0]);
    m = Mp; S = Mp - M;
    if(D % 24 || S % 24 || gcd([m, D, S]) != 1 || m <= D + S || !issquare(m), next);
    cR[3]++;
    e = sqrtint(m); L = log(e); H = L + log(2)/2;
    chk("R4 two-support bound q < 2 sqrt(H/log1201) on a board-like orientation", q < 2*sqrt(H/log(1201)));
    worstTwo = max(worstTwo, q/(2*sqrt(H/log(1201))));
    yv = [sqrtint(M*(M^2-D^2)), sqrtint(m*(m^2-D^2)), 0];
    localtests(m, D, S, cv, yv, Str("n=", n));
    \\ norm five for a two-support relation needs: parity (8|D), 3|D, 3|S, 3 not dividing m
    if(D % 8 == 0 && D % 3 == 0 && S % 3 == 0 && m % 3 != 0,
       cR[4]++; listput(normsR, q);
       chk(Str("R5 norm >= 5 for a genuine relation under the lemma's hypotheses, n=", n, " (", aa, ",", bb, ")"), q >= 5));
    if(e < 65, next);
    cR[5]++;
    cf = config(m, D, S, Str("R n=", n));
    testA(cf, Str("R n=", n));
    my(GD = cf[1], GS = cf[3], KD = cf[5][4], KS = cf[6][4], stepok, ev);
    \\ the D-axis Gram over Qbar has rank two here (relation (cv))
    chk("R6 G_D singular in the relation direction", abs(cv*GD*cv~) < 1e-60*L);
    \\ K_S > 0.23 L  (needs the step bound log S >= 3/2 L + 1.47 log 2, i.e. S an offset; record it)
    stepok = (S >= Tfun(e));
    if(stepok, cR[6]++; chk("R7 K_S > 0.23 L", KS > 23/100*L); minKS = min(minKS, KS/L));
    \\ K_D < 2H/(5 sqrt3) whenever |c| >= 5
    if(q >= 5, cR[8]++; chk("R8 K_D < 2H/(5 sqrt 3)", KD < 2*H/(5*sqrt(3))));
    \\ lambda_min of the opposite Gram over Qbar
    ev = vecmin(real(polroots(charpoly(GS))));
    minEig = min(minEig, ev/L);
    chk("R9 lambda_min(G_S) > L/200", ev > L/200);
    cR[9]++));
));
}
print("dependent pairs with odd middles: ", cR[1], "; with 8 | D (parity tested): ", cR[2], "; board-like orientations: ", cR[3]);
print("local coefficient tests at shared primes: ", cR[7], "; relations under the norm-five hypotheses: ", cR[4], ", their norms: ", Set(Vec(normsR)));
print("largest q / (2 sqrt(H/log1201)): ", precision(worstTwo, 6));
print("configurations with e >= 65: ", cR[5], "; with S >= T(e) (K_S test): ", cR[6], ", least K_S/L there: ", precision(minKS, 6), "; with |c| >= 5 (K_D test): ", cR[8]);
print("least lambda_min(G_S)/L over these configurations: ", precision(minEig, 6));

\\ ================================================================== the PART2 s5 controls
print("== PART2 s5 controls, recomputed independently: P = (145^2, 127*145*161) on E_4896, multiples q ==");
{
  my(d = 4896, x0 = 145^2, E = ellinit([-d^2, 0]), P = [x0, 127*145*161]);
  chk("control point on the curve", ellisoncurve(E, P));
  foreach([7, 29], q,
    my(X = ellmul(E, P, q)[1], a, b, m, D, S, cf, L, GD, GS, sgn);
    a = sqrtint(numerator(X)); b = sqrtint(denominator(X));
    chk("x([q]P) is a rational square", a^2 == numerator(X) && b^2 == denominator(X));
    m = x0*b^2; D = d*b^2; S = (X - x0)*b^2; sgn = sign(S); S = abs(S);
    \\ reflecting S -> -S exchanges the two outer D-lines; the configuration is the same board
    cf = config(m, D, S, Str("control q=", q));
    L = cf[7]; GD = cf[1]; GS = cf[3];
    print("q = ", q, ": sign(X - x0) = ", sgn, ", e = 145 b, L = ", precision(L, 9), ", K_S/L = ", precision(cf[6][4]/L, 6),
          ", K_D = ", precision(cf[5][4], 6), " (claimed (1/2)log 4896 = ", precision(log(4896)/2, 6), ")",
          ", lambda_min(G_S)/L = ", precision(vecmin(real(polroots(charpoly(GS))))/L, 6));
    print("     top-pair det/L^2: D ", precision(toppair(GD)/L^2, 6), ", S ", precision(toppair(GS)/L^2, 6), "; rational marks D ", cf[2], " S ", cf[4],
          "; m > D+S: ", m > D + S, "; S >= T(e): ", S >= Tfun(sqrtint(m)));
    if(m > D + S, testA(cf, Str("control q=", q))));
}

print();
print("checks run: ", ntest, ", failures: ", nfail);
if(nfail == 0, print("ALL PASS"), print("SOME CHECK FAILED"));
quit(nfail > 0);
