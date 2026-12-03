\\ Tests of squares/sector23/PART2.md, sections 1 to 4, on genuine rational six-square data.
\\
\\ Data: two nonzero doubles P, Q on one E_n, scaled to two full parallel lines of squares
\\ M_P +- D, M_P, M_Q +- D, M_Q with coprime roots and M_P, M_Q odd ("two-line board").
\\ A two-line board is read in up to three board frames:
\\   outer:  rows -1, +1;  centre m = (M_P+M_Q)/2, S = |M_P-M_Q|/2   (always positive)
\\   inner:  rows 0, +-1;  centre m = M_P or M_Q, S = |M_P-M_Q|      (kept when m > D + S)
\\ In a valid frame every hypothesis behind the refereed inequalities is met for the two marks,
\\ and the opposite contents g'_j = gcd(m + jD, S) are plain gcds.  A third line of squares is
\\ not available (it would be a magic square of squares), so claim (i) is tested in the form
\\   if A >= B are the two heights, A + 2B > 2L and e > 54, then AB - G^2 > 5 L^2/48,
\\ which is what the proof of section 1 shows once the third height is at most B.
\\
\\ T1  off-diagonal cap  |G| <= L/2 + (1/4)log 6 - (1/6)log 2 - (1/4)log prod g'_j   (< 7L/12 for e > 54)
\\ T2  conditional top minor as above; pairs with an integer relation must violate the premise
\\ T3  crossing heights (4) for the complete crossings available: h_i >= (1/2) log(M_i/g_i)
\\ T4  one sign per prime: on triples of doubles the three finite pair terms at a prime, when all
\\     nonzero, have negative product (A_p(i,j) = -eps_i eps_j w), at odd p and at 2
\\ T5  the Voutier-Yabuta floor as used in section 2, on doubles and on their halves
\\ T6  support-two relations: bound (3) with K and f(n)
\\
\\ Run:  gp -q part2_pairs.gp

default(parisizemax, 2000000000);
default(realprecision, 60);
nfail = 0;
fail(msg) = { nfail++; if(nfail < 40, print("FAIL ", msg)); };
EPS = 1e-40;
hh(E, P) = ellheight(E, P)/2;

points(n, A) =
{
  my(E = ellinit([-n^2, 0]), G = ellrank(E)[4], L = List(), C = List(), seen = Map(), R);
  if(#G == 0, return([E, [], []]));
  if(#G > 3, G = G[1..3]);
  if(#G == 1, A = 4);
  forvec(c = vector(#G, i, [-A, A]),
    if(c == vector(#G), next);
    my(first = 0); for(i = 1, #G, if(c[i] != 0, first = c[i]; break)); if(first < 0, next);
    R = [0]; for(i = 1, #G, R = elladd(E, R, ellmul(E, G[i], 2*c[i])));
    if(R == [0] || sizedigit(denominator(R[1])) > 110, next);
    if(!mapisdefined(seen, R[1]), mapput(seen, R[1], 1); listput(L, R); listput(C, c)));
  [E, Vec(L), Vec(C)]
};

cnt = vector(12); maxoff = 0.; minminor = 1e9; maxrel = 0.; minrelgap = 1e9;

frame(E, n, P, Q, MP, MQ, D, m, S, rel) =
{
  my(L = log(m)/2, gg = 1, hP = hh(E, P), hQ = hh(E, Q), G = ellheight(E, P, Q)/2);
  if(gcd(m, gcd(D, S)) != 1 || S >= m || m - S - D <= 0, return);
  if(S == D || 2*S == D || S == 2*D, return);
  cnt[1]++;
  for(j = -1, 1, gg *= gcd(m + j*D, S));
  my(cap = L/2 + log(6)/4 - log(2)/6 - log(gg)/4);
  if(abs(G) > cap + EPS, fail(Str("T1 cap n=", n)));
  if(m > 54^2,
    cnt[2]++;
    if(abs(G) >= 7*L/12, fail("T1 7L/12"));
    maxoff = max(maxoff, abs(G)/(7*L/12)));
  \\ heights below H, above the content bound
  my(Hh = L + log(2)/2);
  if(hP >= Hh || hQ >= Hh, fail("h < H in frame"));
  my(A = max(hP, hQ), B = min(hP, hQ), det = hP*hQ - G^2);
  if(A + 2*B > 2*L && m > 54^2,
    cnt[3]++;
    if(det <= 5*L^2/48, fail(Str("T2 top minor n=", n, " det/L^2=", precision(det/L^2, 9))));
    minminor = min(minminor, det/(5*L^2/48)));
  if(rel,
    cnt[4]++;
    if(abs(det) > EPS, fail("relation flag"));
    if(A + 2*B > 2*L && m > 54^2, fail("a dependent pair meets the premise of claim (i)"));
    maxrel = max(maxrel, (A + 2*B)/(2*L)); minrelgap = min(minrelgap, 2*L - A - 2*B));
};

board(E, n, P, Q, cP, cQ) =
{
  my(g = content([P[1], Q[1], n]), D = n/g, MP = P[1]/g, MQ = Q[1]/g);
  if(MP % 2 == 0 || MQ % 2 == 0, return);
  if(sizedigit(D) > 120, return);
  cnt[5]++;
  my(rel = (abs(hh(E, P)*hh(E, Q) - (ellheight(E, P, Q)/2)^2) < EPS));
  frame(E, n, P, Q, MP, MQ, D, (MP + MQ)/2, abs(MP - MQ)/2, rel);
  frame(E, n, P, Q, MP, MQ, D, MP, abs(MP - MQ), rel);
  frame(E, n, P, Q, MP, MQ, D, MQ, abs(MP - MQ), rel);
  \\ T3: h >= (1/2) log(M/g)
  if(hh(E, P) < log(MP/gcd(MP, D))/2 - EPS || hh(E, Q) < log(MQ/gcd(MQ, D))/2 - EPS, fail("T3 content bound"));
  \\ T6: support-two relation b*P = a*Q, P = a R, Q = b R (rank one: coefficients known)
  if(rel && #cP == 1,
    my(a = abs(cP[1]), b = abs(cQ[1]), gab = gcd(a, b)); a /= gab; b /= gab;
    my(q = max(a, b), mx = max(hh(E, P), hh(E, Q)), f = log((4*n*(6/gcd(6, n))^2 + 1)^2 + (4*n*(6/gcd(6, n))^2)^2)/4, Kc = 0.);
    my(pr = factor(n)[, 1]~, kk = sqrtint(D/n)); pr = Set(concat(pr, factor(kk, 10^6)[, 1]~));
    for(k = 1, #pr, my(p = pr[k]); if(D % p == 0, Kc += min(max(0, valuation(D, p) - valuation(MP, p)), max(0, valuation(D, p) - valuation(MQ, p)))*log(p)/2));
    cnt[6]++;
    if(q^2*max(Kc, f) > mx + EPS, fail(Str("T6 bound (3) n=", n, " q=", q))));
};

\\ T4 on triples
dep(X, p) = max(0, -valuation(X, p))/2;
triple(E, n, P1, P2, P3) =
{
  my(g = content([P1[1], P2[1], P3[1], n]), M = [P1[1], P2[1], P3[1]]/g, D = n/g, PP = [P1, P2, P3]);
  if(M[1] % 2 == 0 || M[2] % 2 == 0 || M[3] % 2 == 0, return);
  if(sizedigit(D) > 45, return);
  cnt[7]++;
  my(pr = Set(concat(factor(n)[, 1]~, factor(sqrtint(D/n))[, 1]~)));
  for(i = 1, 3, for(j = i + 1, 3, my(r1 = sqrtint(M[i]), r2 = sqrtint(M[j])); pr = setunion(pr, Set(concat(factor(abs(r1 - r2))[, 1]~, factor(r1 + r2)[, 1]~)))));
  my(Xs = matrix(3, 3), Xm = matrix(3, 3));
  for(i = 1, 3, for(j = i + 1, 3, Xs[i, j] = elladd(E, PP[i], PP[j])[1]/n; Xm[i, j] = ellsub(E, PP[i], PP[j])[1]/n));
  for(k = 1, #pr,
    my(p = pr[k], a = vector(3));
    a[1] = dep(Xs[1, 2], p) - dep(Xm[1, 2], p); a[2] = dep(Xs[1, 3], p) - dep(Xm[1, 3], p); a[3] = dep(Xs[2, 3], p) - dep(Xm[2, 3], p);
    if(a[1]*a[2]*a[3] != 0,
      cnt[if(p == 2, 8, 9)]++;
      if(a[1]*a[2]*a[3] > 0, fail(Str("T4 sign cocycle p=", p, " n=", n, " a=", a)))));
};

NS = [5, 6, 7, 13, 14, 15, 21, 22, 23, 29, 30, 31, 34, 37, 38, 39, 41, 46, 47, 65, 138, 154, 210, 330, 1254];
{
  for(t = 1, #NS,
    my(n = NS[t], r = points(n, if(n == 1254, 1, 2)), E = r[1], L = r[2], C = r[3]);
    for(i = 1, #L, for(j = i + 1, #L, if(L[i][1] != L[j][1], board(E, n, L[i], L[j], C[i], C[j]))));
    if(#L <= 13, for(i = 1, #L, for(j = i + 1, #L, for(k = j + 1, #L,
      if(L[i][1] != L[j][1] && L[i][1] != L[k][1] && L[j][1] != L[k][1], triple(E, n, L[i], L[j], L[k])))))));
}

\\ Bremner's seven-square board as a genuine frame: centre 425^2, D = 138600, S = 41496, rows 0 and -1
{
  my(m = 425^2, D = 138600, S = 41496, n = core(D), g = D/n, sg = sqrtint(g), E = ellinit([-n^2, 0]));
  my(P0 = [m/g, 205*425*565/sg^3], P1 = [(m - S)/g, 23*373*527/sg^3], c = cnt[3]);
  frame(E, n, P0, P1, m, m - S, D, m, S, 0);
  my(L = log(425), h0 = hh(E, P0), h1 = hh(E, P1), G = ellheight(E, P0, P1)/2);
  print("Bremner (e = 425): premise A + 2B > 2L met: ", cnt[3] - c, " ; (AB - G^2)/(5L^2/48) = ", precision((h0*h1 - G^2)/(5*L^2/48), 9), " ; |G|/(7L/12) = ", precision(abs(G)/(7*L/12), 9));
  \\ crossing (4): row 0 with column -1 (both complete lines), and row -1 with column -1
  my(Es = ellinit([-core(S)^2, 0]), gs = S/core(S), ss = sqrtint(gs), Q = [(m - D)/gs, 23*205*289/ss^3], k = hh(Es, Q));
  if(!ellisoncurve(Es, Q), fail("Bremner column mark"));
  if(h0 + k < L || h1 + k < L, fail("crossing (4) on Bremner"));
  print("  crossing sums / L for (row 0, column -1) and (row -1, column -1): ", precision((h0 + k)/L, 9), ", ", precision((h1 + k)/L, 9));
}

\\ T5: Voutier-Yabuta floor in the normalisation hhat ~ h(x)/2
minvy = 1e9; minvy2 = 1e9; atvy = 0;
{
  forstep(n = 5, 700, 1,
    if(!issquarefree(n), next);
    my(E = ellinit([-n^2, 0]), G = ellrank(E)[4]);
    if(#G == 0, next);
    my(fl = log(n)/8 + if(n % 2, 9, 5)*log(2)/16, pts = List());
    for(i = 1, #G, listput(pts, G[i]); for(j = i + 1, #G, listput(pts, elladd(E, G[i], G[j])); listput(pts, ellsub(E, G[i], G[j]))));
    my(base = Vec(pts)); for(i = 1, #base, listput(pts, elladd(E, base[i], [0, 0])); listput(pts, elladd(E, base[i], [n, 0])));
    for(i = 1, #pts,
      my(h = hh(E, pts[i]));
      cnt[10]++;
      if(h <= fl, fail(Str("T5 Voutier-Yabuta n=", n)));
      if(h/fl < minvy, minvy = h/fl; atvy = n);
      minvy2 = min(minvy2, 4*h/(4*fl))));
}

print("valid board frames of two-line boards: ", cnt[1], " (from ", cnt[5], " odd two-line boards) ; with e > 54: ", cnt[2]);
print("T1 off-diagonal cap holds in all ; max |G|/(7L/12) = ", precision(maxoff, 9));
print("T2 frames meeting the premise A + 2B > 2L: ", cnt[3], " ; min (AB - G^2)/(5L^2/48) = ", precision(minminor, 9));
print("   dependent pairs in valid frames: ", cnt[4], " ; none meets the premise ; max (A + 2B)/(2L) among them = ", precision(maxrel, 9));
print("T4 triples of doubles: ", cnt[7], " ; primes with three nonzero pair terms: ", cnt[9], " odd, ", cnt[8], " dyadic ; product of the three signs negative in all");
print("T5 nontorsion points on classes n < 700: ", cnt[10], " ; min hhat/L_VY(n) = ", precision(minvy, 9), " at n = ", atvy);
print("T6 support-two relations tested for (3): ", cnt[6]);
print(if(nfail == 0, "ALL PASS", Str("FAILURES: ", nfail)));
quit
