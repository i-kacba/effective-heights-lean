\\ Numerical test of section 4 of squares/THEOREM.md on genuine rational points.
\\
\\ Data: "two-line boards".  For a squarefree n and two nonzero doubles P, Q on
\\ E_n : y^2 = x^3 - n^2 x with x(P) != x(Q), scale by the rational gcd g of (x(P), x(Q), n)
\\ (a rational square) to D = n/g, M_P = x(P)/g, M_Q = x(Q)/g.  Then
\\     M_P - D, M_P, M_P + D   and   M_Q - D, M_Q, M_Q + D
\\ are six integer squares with coprime roots: two full parallel lines of a board.  We keep the
\\ pairs with M_P, M_Q odd (the shape of a primitive board) and read them as the pair of marks
\\ (i,j) = (0,1) with centre m = M_P (or m = M_Q) and step S = |M_Q - M_P|, and also as the pair
\\ (-1,1) with m = (M_P+M_Q)/2, S = |M_Q-M_P|/2.  Every hypothesis used in the proof of the
\\ finite coupling identity is then satisfied (gcd(m,D,S)=1, M odd, 8 | D, the cells M +- D
\\ squares); the opposite depth K_S is defined by gcds only, so no third line is needed.
\\
\\ Normalisation: PARI's ellheight is  lim 4^-k h(x(2^k P)),  twice the theorem's hhat.
\\ We calibrate this below instead of trusting the documentation.
\\
\\ Run:  gp -q heights.gp

default(parisizemax, 1500000000);
default(realprecision, 77);
EPS = 1e-45;

xi(X0) = { my(X = X0*1., s = 0., w); for(l = 0, 110, if(X == 0, break); w = min(abs(X), 1/abs(X)); s += log(1+w^2)/4^(l+1); if(abs(X)==1, break); X = (X^2+1)^2/(4*X*(X^2-1))); s };
hnaive(X) = log(max(abs(numerator(X)), abs(denominator(X))));
hthm(E, P) = ellheight(E, P)/2;
dep(X, p) = max(0, -valuation(X, p))/2;

\\ ---- calibration of the normalisation --------------------------------------------------
{
  my(E = ellinit([-25, 0]), P = [-4, 6], R = P, k = 7);
  R = ellmul(E, P, 2^k);
  print("calibration: ellheight(P) = ", precision(ellheight(E, P), 19), " ; 4^-7 h(x(2^7 P)) = ", precision(hnaive(R[1])/4^k, 19));
  print("  => theorem's hhat = ellheight/2 (difference of the two numbers above is O(4^-7))");
  \\ the bilinear form: ellheight(E,P,Q) has ellheight(E,P,P) = ellheight(E,P), hence it is 2<P,Q> in
  \\ the theorem's normalisation (<P,P> = hhat(P) = ellheight/2)
  my(E2 = ellinit([-34^2, 0]), G = ellrank(E2)[4], A = G[1], B = G[2]);
  print("  bilinear form: ellheight(A,A)-ellheight(A) = ", precision(ellheight(E2, A, A) - ellheight(E2, A), 9),
        " ; ellheight(A,B) - (h(A+B)-h(A-B))/4 = ", precision(ellheight(E2, A, B) - (ellheight(E2, elladd(E2, A, B)) - ellheight(E2, ellsub(E2, A, B)))/4, 9));
}

nfail = 0;
fail(msg) = { nfail++; if(nfail < 40, print("FAIL ", msg)); };

\\ ---- point supply ------------------------------------------------------------------------
doubles(n, A) =
{
  my(E = ellinit([-n^2, 0]), r = ellrank(E), G = r[4], L = List(), R, seen = Map());
  if(#G == 0, return([E, [], G]));
  if(#G > 3, G = G[1..3]);
  if(#G == 1, A = 4);
  forvec(c = vector(#G, i, [-A, A]),
    if(c == vector(#G), next);
    \\ one representative of +-c
    my(first = 0); for(i = 1, #G, if(c[i] != 0, first = c[i]; break)); if(first < 0, next);
    R = [0]; for(i = 1, #G, R = elladd(E, R, ellmul(E, G[i], 2*c[i])));
    if(R == [0], next);
    if(sizedigit(denominator(R[1])) > 140, next);
    if(!mapisdefined(seen, R[1]), mapput(seen, R[1], 1); listput(L, R)));
  [E, Vec(L), G]
};

\\ ---- T1: hhat = h(X)/2 + xi, 0 <= xi <= log(2)/3, for nonzero doubles ---------------------
cntT1 = 0; maxxi = 0.; minxi = 1.; worstT1 = 0.;
testT1(E, n, R) =
{
  my(X = R[1]/n, x = xi(X), d = hthm(E, R) - hnaive(X)/2 - x);
  cntT1++;
  if(numerator(X) % 2 == 0 || denominator(X) % 2 == 1, fail(Str("T1 parity of X at n=", n)));
  if(abs(d) > EPS, fail(Str("T1 identity n=", n, " diff=", precision(d, 9))));
  worstT1 = max(worstT1, abs(d));
  if(x < 0 || x > log(2)/3, fail(Str("T1 xi range n=", n)));
  if(hnaive(X) < log(2) - EPS, fail("T1 h(X) >= log 2"));
  maxxi = max(maxxi, x); minxi = min(minxi, x);
};

\\ ---- T2: the pair tests ---------------------------------------------------------------------
cntPair = 0; cntOdd = 0; cntPrime = 0; cntCase = vector(5); minslack = 1e9; minreal = 1e9; maxratio = 0.; worstT2 = 0.;
cntLat = 0; minlat = 1e9; minlatratio = 1e9; cntRel = 0; cntSub = vector(7);
KSp(m, D, S, p) = { my(s = valuation(S, p), mx = 0); for(j = -1, 1, mx = max(mx, min(valuation(m + j*D, p), s))); (s - mx)/2 };
KS(m, D, S) = { my(g = 1); for(j = -1, 1, g *= gcd(m + j*D, S)); log(S/g)/2 };

testpair(E, n, P, Q) =
{
  my(xP = P[1], xQ = Q[1], g = content([xP, xQ, n]), MP = xP/g, MQ = xQ/g, D = n/g, S1 = abs(MQ - MP));
  cntPair++;
  if(denominator(MP) != 1 || denominator(MQ) != 1 || denominator(D) != 1 || !issquare(g), fail("scaling"); return);
  if(!issquare(MP) || !issquare(MP - D) || !issquare(MP + D) || !issquare(MQ) || !issquare(MQ - D) || !issquare(MQ + D), fail("six squares"); return);
  if(MP % 2 == 0 || MQ % 2 == 0, return);
  if(sizedigit(D) + sizedigit(S1) > 150, return);
  cntOdd++;
  if(D % 24 != 0 || S1 % 8 != 0, fail("24 | D, 8 | S"));
  my(Ps = elladd(E, P, Q), Pm = ellsub(E, P, Q), Xs = Ps[1]/n, Xm = Pm[1]/n);
  \\ D = n k^2 and S1 = |rQ - rP| (rQ + rP): factor the small pieces
  my(rP = sqrtint(MP), rQ = sqrtint(MQ), kk = sqrtint(D/n));
  my(pr = Set(concat([factor(n)[, 1]~, factor(kk)[, 1]~, factor(abs(rQ - rP))[, 1]~, factor(rQ + rP)[, 1]~])));
  if(kk^2*n != D || abs(rQ - rP)*(rQ + rP) != S1, fail("factor pieces"));
  \\ denominators of X(P+-Q) are supported on D*S1
  if(#select(q -> !setsearch(pr, q), factor(denominator(Xs)*denominator(Xm))[, 1]~) > 0, fail("support of denominators"));
  my(fm = 0., signed = 0.);
  for(k = 1, #pr,
    my(p = pr[k], a = (dep(Xs, p) - dep(Xm, p))/2, pA, pA2, pB);
    cntPrime++;
    if(p == 2,
      pA = (valuation(S1, 2) - 2)/2; pA2 = pA; pB = (valuation(S1/2, 2) - 2 + 1)/2,
      pA = KSp(MP, D, S1, p); pA2 = KSp(MQ, D, S1, p); pB = KSp((MP + MQ)/2, D, S1/2, p);
      \\ which of the four cases of the text
      my(c = if(D % p == 0, if(S1 % p == 0, 1, 2), if(S1 % p == 0, 3, 4))); cntCase[c]++;
      if(c == 2, my(aa = max(valuation(MP, p), valuation(MQ, p)), dd = valuation(D, p)); cntSub[if(aa == 0, 1, if(aa < dd, 2, 3))]++);
      if(c == 3, my(ll = valuation(MP*(MP^2 - D^2), p), ss = valuation(S1, p)); cntSub[if(ll == 0, 4, if(ll < ss, 5, 6))]++; if(pA > 0, cntSub[7]++)));
    if(p == 2, cntCase[5]++);
    if(abs(a) != pA || pA != pA2 || pA != pB, fail(Str("coupling at p=", p, " n=", n, " |A_p|/log p=", abs(a), " predicted ", [pA, pA2, pB])));
    fm += abs(a)*log(p); signed += a*log(p));
  \\ finite mass against K_S (three readings of the same pair)
  my(kA = KS(MP, D, S1), kB = KS((MP + MQ)/2, D, S1/2));
  if(abs(fm - (kA - log(2))) > EPS, fail("finite mass, reading (0,1)"));
  if(abs(fm - (kB - log(2)/2)) > EPS, fail("finite mass, reading (-1,1)"));
  \\ polarisation with PARI heights
  my(Ainf = log(max(1, abs(Xs))/max(1, abs(Xm)))/4, corr = (xi(Xs) - xi(Xm))/2, lhs = ellheight(E, P, Q), d);
  d = lhs - (signed + Ainf + corr);
  worstT2 = max(worstT2, abs(d));
  if(abs(d) > EPS, fail(Str("polarisation n=", n, " diff=", precision(d, 9))));
  if(abs(corr) > log(2)/6, fail("correction term"));
  \\ real term
  my(rb = log(2*(MP + MQ)/S1)/2);
  if(abs(Ainf) > rb, fail("real bound"));
  minreal = min(minreal, rb - abs(Ainf));
  \\ the pair bound of (1), in the form before S is replaced:  reading (0,1)
  my(bound = (kA - log(2))/2 + log(2*(MP + MQ)/S1)/4 + log(2)/12, slack = bound - abs(lhs)/2);
  if(slack < 0, fail(Str("pair bound n=", n)));
  minslack = min(minslack, slack);
  if(bound > 0, maxratio = max(maxratio, abs(lhs)/2/bound));
  \\ marks: (M/g)/2-log lower bound and the strict upper bound
  my(gP = gcd(MP, D), gQ = gcd(MQ, D), hP = hthm(E, P), hQ = hthm(E, Q));
  if(hP < log(MP/gP)/2 - EPS || hP >= log((MP + D)/gP)/2, fail("mark bounds P"));
  if(hQ < log(MQ/gQ)/2 - EPS || hQ >= log((MQ + D)/gQ)/2, fail("mark bounds Q"));
  if(gcd(gP, gQ) != 1 || !issquare(gP) || !issquare(gQ), fail("contents coprime squares"));
  \\ crossing: g_i g'_j divides the cell, and contents coprime
  for(j = -1, 1, my(gj = gcd(MP + j*D, S1)); if(gcd(gP, gj) != 1 || (MP + j*D) % (gP*gj) != 0, fail("crossing")));
  \\ T3: lattice minimum against the common pole depth of the pair
  my(fD = matconcat(select(q -> D % q == 0, pr)~), Kc = 0.);
  for(k = 1, #fD~, my(p = fD[k, 1]); Kc += min(dep(MP/D, p), dep(MQ/D, p))*log(p));
  cntRel += (abs(ellheight(E, P)*ellheight(E, Q) - ellheight(E, P, Q)^2) < EPS);
  my(AB = if(sizedigit(D) > 40, 1, 3));
  for(a = -AB, AB, for(b = -AB, AB,
    if([a, b] == [0, 0], next);
    my(R = elladd(E, ellmul(E, P, a), ellmul(E, Q, b)));
    if(R == [0], next);
    cntLat++;
    my(hR = hthm(E, R));
    if(hR < Kc - EPS, fail(Str("lattice minimum n=", n, " (a,b)=", [a, b])));
    for(k = 1, #fD~, my(p = fD[k, 1], mn = min(dep(MP/D, p), dep(MQ/D, p))); if(mn > 0 && dep(R[1]/n, p) < mn, fail("depth closure")));
    minlat = min(minlat, hR - Kc); if(Kc > 0, minlatratio = min(minlatratio, hR/Kc))));
};

\\ ---- run -------------------------------------------------------------------------------------
NS = [5, 6, 7, 13, 14, 15, 21, 22, 23, 29, 30, 31, 34, 37, 38, 39, 41, 46, 47, 65, 138, 154, 210, 330, 1254];
{
  for(t = 1, #NS,
    my(n = NS[t], r = doubles(n, if(n == 1254, 1, 2)), E = r[1], L = r[2]);
    if(#L == 0, print("n=", n, ": no point found"); next);
    for(i = 1, #L, testT1(E, n, L[i]));
    my(c0 = cntOdd);
    for(i = 1, #L, for(j = i + 1, #L, if(L[i][1] != L[j][1], testpair(E, n, L[i], L[j]))));
    print("n=", n, ": rank>=", #r[3], ", doubles ", #L, ", odd two-line boards tested ", cntOdd - c0));
}

\\ ---- Bremner's seven-square board: two full lines on D, centre 425^2 --------------------------
{
  my(m = 425^2, D = 565^2 - 425^2, S = 425^2 - 373^2, n = core(D), g = D/n, E = ellinit([-n^2, 0]));
  my(P0 = [m/g, 205*425*565/sqrtint(g)^3], P1 = [(m - S)/g, 23*373*527/sqrtint(g)^3]);
  print("Bremner board: m=425^2, D=", D, ", S=", S, ", squarefree class ", n, "; on curve: ", ellisoncurve(E, P0), ellisoncurve(E, P1));
  my(c = cntOdd); testpair(E, n, P0, P1);
  my(gp = 1); for(j = -1, 1, gp *= gcd(m + j*D, S));
  print("  tested as an odd two-line board: ", cntOdd - c, " ; K_S = ", precision(log(S/gp)/2, 9), " ; 2<P0,P1> = ", precision(ellheight(E, P0, P1), 9),
        " ; h0, h1 = ", precision(hthm(E, P0), 9), ", ", precision(hthm(E, P1), 9), " ; L = ", precision(log(425), 9));
}

\\ ---- controls ---------------------------------------------------------------------------------
\\ (a) (-4,6) on E_5 is not a double, but X = -4/5 has numerator and denominator of opposite parity:
\\     the comparison holds for it too (only "not both odd" is used).
\\ (b) (45,300) on E_5 has X = 9/1, both odd: the first duplication cancels 4 and the comparison
\\     fails by exactly -(log 2)/4.  So the test above can fail.
{
  my(E = ellinit([-25, 0]), P = [-4, 6], X = P[1]/5, d = hthm(E, P) - hnaive(X)/2 - xi(X));
  print("control (a): hhat - h(X)/2 - xi = ", precision(d, 9));
  P = [45, 300]; X = P[1]/5; d = hthm(E, P) - hnaive(X)/2 - xi(X);
  print("control (b): hhat - h(X)/2 - xi = ", precision(d, 19), " ; -(log 2)/4 = ", precision(-log(2)/4, 19));
  if(abs(d + log(2)/4) > EPS, fail("control b"));
}

print();
print("T1 doubles tested: ", cntT1, " ; max |hhat - h(X)/2 - xi| = ", precision(worstT1, 9), " ; xi in [", precision(minxi, 9), ", ", precision(maxxi, 9), "], bound log(2)/3 = ", precision(log(2)/3, 9));
print("pairs of doubles: ", cntPair, " ; odd two-line boards tested: ", cntOdd, " ; (pair, prime) incidences: ", cntPrime);
print("  odd-prime cases [p|D,p|S ; p|D,p!|S ; p!|D,p|S ; neither ; p=2]: ", cntCase);
print("  sub-cases: p|D only [both middles units ; nonunit middle, still a pole ; nonunit middle, integral]: ", cntSub[1..3]);
print("  sub-cases: p|S only [l=0 ; 0<l<s ; l>=s]: ", cntSub[4..6], " ; of these with nonzero |A_p|: ", cntSub[7]);
print("  max |2<P,Q> - (sum_v A_v + correction)| = ", precision(worstT2, 9));
print("  min slack of the pair bound: ", precision(minslack, 9), " ; max |<P,Q>|/bound: ", precision(maxratio, 9), " ; min slack of the real bound: ", precision(minreal, 9));
print("pairs with a singular 2x2 Gram (a genuine integer relation between the two marks): ", cntRel);
print("lattice vectors tested: ", cntLat, " ; min (hhat - K_common) = ", precision(minlat, 9), " ; min hhat/K_common = ", precision(minlatratio, 9));
print(if(nfail == 0, "ALL PASS", Str("FAILURES: ", nfail)));
quit
