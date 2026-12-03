\\ Referee checks for squares/effective/PART3.md, section 1, on genuine rational configurations.
\\ PARI/GP 2.17.  Run:  nice -n 19 gp -q -f reviews/squares-22/part3_links.gp < /dev/null
\\
\\ No rational configuration is known that satisfies all hypotheses of section 1 at once (that would be a
\\ magic square of squares with an axis of rank two).  Each inequality is therefore tested where its own
\\ hypotheses hold, and the composite "Gram bound + spectral test" is tested on genuine triples of rank
\\ at most two:
\\   P1. boards with two full parallel lines (two doubles on one twist): the crossing inequality, the
\\       diagonal bound (3), the pair bound, and the off-diagonal bound (1) in the form with 6m/S;
\\   P2. three doubles on one twist spanning rank one or two, read pairwise as lines of a board (each pair
\\       has its own transverse step): |<P_a,P_b>| <= beta_ab from the Gram formula, and the necessary
\\       condition (4)  b sum_k 1/(h_k + b) >= 1  with b = max beta_ab; parity of the primitive relation;
\\   P3. every central progression: step^2 >= 4(2e-1)(e-1)^2;
\\   P4. genuine relations of profile (1,1,2) among doubles, P - Q, P, P + Q with P = 2A, Q = 2B: the 3-adic
\\       argument that their abscissae are never in arithmetic progression, checked ingredient by ingredient.
\\ Nothing here uses code of the report under review.

default(realprecision, 57);
default(parisizemax, 1000000000);
setrand(20261204);

LOG2 = log(2);
EPS = 1e-40;
fails = 0;
chk(ok, label) = if(!ok, fails++; if(fails <= 40, print("FAIL: ", label)));

CURV = Map();
getcurve(n) = {
  my(C, E, Em, v);
  if(mapisdefined(CURV, n, &C), return(C));
  E = ellinit([-n^2, 0]); Em = ellminimalmodel(E, &v);
  C = [E, Em, v]; mapput(CURV, n, C); C
};
hhat(C, P) = ellheight(C[2], ellchangepoint(P, C[3]))/2;                               \\ hhat ~ h(x)/2
gram(C, P, Q) = ellheight(C[2], ellchangepoint(P, C[3]), ellchangepoint(Q, C[3]))/2;   \\ <P,Q>, <P,P> = hhat(P)

\\ common finite pole depth of the axis of step T with middles c + j U, j = -1, 0, 1
depth(T, c, U) = { my(l = 1); for(j = -1, 1, l = lcm(l, gcd(T, c + j*U))); log(T/l)/2 };

\\ ====================== P1. two full parallel lines
stat1 = vector(8); mn3 = oo; mnpair = oo; mn1 = oo; mx1 = 0;
oneReading(n, k, m, S, ia, ib, ha, hb, Gab) = {
  my(D = n*k^2, KS, KD, idx = [ia, ib], hh = [ha, hb], Mi, gi, pg = 1, rhs, sl);
  if(denominator(m) != 1 || denominator(S) != 1 || m % 2 == 0 || S % 8 || D % 8, return);
  if(gcd(m, gcd(D, S)) != 1, return);
  stat1[1]++;
  KS = depth(S, m, D); KD = depth(D, m, S);
  for(j = -1, 1, pg *= gcd(S, m + j*D));
  for(t = 1, 2,
    Mi = m + idx[t]*S; gi = gcd(D, Mi);
    chk(pg*gi^3 <= Mi*(Mi^2 - D^2), "crossing inequality");
    rhs = (log(S) - 2*KS - log(1 - (D/Mi)^2))/6;
    chk(hh[t] >= rhs - EPS, "(3) diagonal bound");
    mn3 = min(mn3, hh[t] - rhs);
    chk(hh[t] >= KD - EPS, "h_i >= K_D");
    stat1[2]++);
  rhs = KD + log((m + ia*S)*(m + ib*S)/D)/2;
  chk(ha + hb >= rhs - EPS, "pair bound");
  mnpair = min(mnpair, ha + hb - rhs);
  if(m > S + D,                                   \\ positivity of the board, needed for the form with 6m/S
    rhs = KS/2 + log(6*m/S)/4 - LOG2/6;
    chk(abs(Gab) <= rhs + EPS, "(1) with 6m/S");
    mn1 = min(mn1, rhs - abs(Gab)); mx1 = max(mx1, abs(Gab)/rhs);
    stat1[3]++);
};

\\ ====================== P2. triples of rank at most two
stat2 = vector(8); mnval = oo; mnval0 = oo; mnvallo = oo; mxdet = 0; mnbeta = oo;
oneTriple(n, C, E, T, co) = {
  \\ T = three doubles, co = their coordinates on the generators (rows), used only for the parity test
  my(k = 1, M = vector(3), h = vector(3), lo = vector(3), G = matrix(3, 3), D, b = 0, b0 = 0, beta, m, S, K, val, c, g);
  for(t = 1, 3, k = lcm(k, sqrtint(denominator(T[t][1]))));
  D = n*k^2;
  for(t = 1, 3, M[t] = T[t][1]*k^2; if(M[t] % 2 == 0, return));       \\ equal 2-adic pole depth, as on a board
  for(t = 1, 3, h[t] = hhat(C, T[t]); lo[t] = log(M[t]/gcd(M[t], D))/2; G[t, t] = h[t];
    chk(h[t] >= lo[t] - EPS && h[t] <= lo[t] + LOG2/3 + EPS, "height comparison"));
  for(a = 1, 3, for(c2 = a+1, 3,
    G[a, c2] = gram(C, T[a], T[c2]); G[c2, a] = G[a, c2];
    m = min(M[a], M[c2]); S = abs(M[a] - M[c2]);
    K = depth(S, m, D);
    beta = (K - LOG2 + log(2*(M[a] + M[c2])/S)/2 + LOG2/6)/2;
    chk(abs(G[a, c2]) <= beta + EPS, "pairwise Gram bound");
    mnbeta = min(mnbeta, beta - abs(G[a, c2]));
    b = max(b, beta); b0 = max(b0, abs(G[a, c2]))));
  mxdet = max(mxdet, abs(matdet(G))/(h[1]*h[2]*h[3]));
  chk(abs(matdet(G)) < 1e-30*h[1]*h[2]*h[3], "the triple is not of rank <= 2");
  val = b*sum(t = 1, 3, 1/(h[t] + b));
  chk(val >= 1 - EPS, "(4) fails with the Gram-formula bound");
  chk(h[1]*h[2]*h[3] <= b^2*(h[1]+h[2]+h[3]) + 2*b^3 + EPS, "(4) fails, product form");
  mnval = min(mnval, val);
  mnvallo = min(mnvallo, b*sum(t = 1, 3, 1/(lo[t] + b)));
  val = b0*sum(t = 1, 3, 1/(h[t] + b0));
  chk(val >= 1 - 1e-30, "(4) fails with the exact pairings");
  mnval0 = min(mnval0, val);
  stat2[1]++;
  \\ parity of the primitive relation
  if(#co[1] == 2,
    c = [co[2][1]*co[3][2] - co[3][1]*co[2][2], co[3][1]*co[1][2] - co[1][1]*co[3][2], co[1][1]*co[2][2] - co[2][1]*co[1][2]];
    g = gcd(c);
    if(g, c = c/g; stat2[2]++; chk((c[1] + c[2] + c[3]) % 2 == 0, "odd coefficient sum");
      if(vecmax(abs(c)) <= 2, stat2[3]++)));
};

run(NLIST) = {
  my(E, r, G, C, pts, cos, R, P, k, M1, M2, np = 0, r1 = 0, r2 = 0, co, T, ntr);
  for(t = 1, #NLIST,
    my(n = NLIST[t]);
    E = ellinit([-n^2, 0]); r = ellrank(E); G = r[4];
    if(#G == 0, next);
    if(#G > 2, G = G[1..2]);
    if(#G == 1, r1++, r2++);
    C = getcurve(n);
    pts = List(); cos = List();
    co = if(#G == 1, 7, 3);
    for(a = 0, co, for(b = if(#G == 2, if(a == 0, 1, -co), 0), if(#G == 2, co, 0),
      if(a == 0 && b == 0, next);
      R = ellmul(E, G[1], a);
      if(#G == 2, R = elladd(E, R, ellmul(E, G[2], b)));
      P = ellmul(E, R, 2);
      if(P != [0] && sizedigit(numerator(P[1])) < 1500,
        listput(pts, P); listput(cos, if(#G == 2, [a, b], [a])))));
    \\ P1
    for(a = 1, #pts, for(b = a+1, #pts,
      my(P1 = pts[a], P2 = pts[b], h1, h2, Gab);
      if(P1[1] == P2[1], next);
      if(random(100) < 40 || #pts < 12,
        k = lcm(sqrtint(denominator(P1[1])), sqrtint(denominator(P2[1])));
        M1 = P1[1]*k^2; M2 = P2[1]*k^2;
        if(M1 % 2 == 0 || M2 % 2 == 0, next);
        h1 = hhat(C, P1); h2 = hhat(C, P2); Gab = gram(C, P1, P2);
        if(M1 > M2, my(tmp = M1); M1 = M2; M2 = tmp; tmp = h1; h1 = h2; h2 = tmp);
        np++;
        oneReading(n, k, M1, M2 - M1, 0, 1, h1, h2, Gab);
        oneReading(n, k, (M1+M2)/2, (M2-M1)/2, -1, 1, h1, h2, Gab))));
    \\ P2
    ntr = 0;
    for(a = 1, #pts, for(b = a+1, #pts, for(c = b+1, #pts,
      if(ntr < 400 && (#pts < 9 || random(100) < 12),
        if(pts[a][1] != pts[b][1] && pts[a][1] != pts[c][1] && pts[b][1] != pts[c][1],
          ntr++;
          oneTriple(n, C, E, [pts[a], pts[b], pts[c]], [cos[a], cos[b], cos[c]])))))));
  print("curves: ", r1, " with one generator found, ", r2, " with two");
  print("P1. boards with two full parallel lines: pairs of doubles ", np, "; board-like primitive readings ", stat1[1],
        "; marks tested ", stat1[2]);
  print("    crossing inequality and (3): all hold; min of h_i - (log S - 2K_S - log(1-(D/M_i)^2))/6 = ", precision(mn3, 9));
  print("    pair bound h_i + h_j >= K_D + (1/2)log(M_i M_j/D): min slack = ", precision(mnpair, 9));
  print("    (1) with 6m/S on the ", stat1[3], " readings with m > S + D: max |G_ij|/bound = ", precision(mx1, 9),
        ", min slack = ", precision(mn1, 9));
  print("P2. triples of doubles of rank <= 2 with equal 2-adic depth: ", stat2[1], " (max |det G|/(h1 h2 h3) = ", precision(mxdet, 3), ")");
  print("    pairwise Gram bound: min of beta_ab - |<P_a,P_b>| = ", precision(mnbeta, 9));
  print("    (4) with b = max beta_ab and the true heights: min of b sum 1/(h_k+b) = ", precision(mnval, 9), " (must be >= 1)");
  print("    (4) with b = max beta_ab and the lower bounds (1/2)log(M_k/g_k): min = ", precision(mnvallo, 9));
  print("    (4) with the exact pairings: min = ", precision(mnval0, 12), " (sharp value 1)");
  print("    parity: primitive relations tested ", stat2[2], ", all with even coefficient sum; of norm <= 2: ", stat2[3]);
};

\\ ====================== P4. the profile (1,1,2) on genuine doubles
stat4 = vector(6);
oneProgression(E, n, A, B) = {
  my(P = ellmul(E, A, 2), Q = ellmul(E, B, 2), u, v, z, k, Sm, Df, L1, R2, h, xs, xd);
  if(P == [0] || Q == [0] || P[1] == Q[1], return);
  u = P[1]; v = Q[1]; z = v/u; k = n/u;                 \\ k = D/x(P) does not depend on the scaling of the model
  xs = elladd(E, P, Q)[1]; xd = ellsub(E, P, Q)[1];
  stat4[1]++;
  chk(issquare(u) && issquare(u - n) && issquare(u + n) && issquare(z), "doubles: square conditions");
  chk(valuation(k, 3) >= 1, "v_3(D/x(P)) > 0");
  h = valuation(z, 3);
  chk(h % 2 == 0, "v_3(z) even");
  L1 = z*(3 - k^2) - (1 + k^2);
  R2 = 36*z*(1 - k^2)*(z^2 - k^2);
  \\ case 1: P in the middle  <=>  L1 = 0;  predicted valuation of z(3-k^2) is h+1 (odd), of 1+k^2 is 0
  chk(xs + xd - 2*u == L1*u^3/(u - v)^2*2, "case 1 identity");
  chk(valuation(z*(3 - k^2), 3) == h + 1 && valuation(1 + k^2, 3) == 0 && L1 != 0, "case 1 valuations");
  \\ case 2: P + Q or P - Q in the middle  =>  L1^2 = R2;  predicted valuations 0 and >= 2, or 2h+2 and 3h+2
  chk((2*xs - u - xd)*(2*xd - u - xs)*(u - v)^4 == (L1^2 - R2)*u^6, "case 2 identity");
  if(h >= 0,
    chk(valuation(L1, 3) == 0 && valuation(R2, 3) >= 2, "case 2 valuations, h >= 0"); stat4[2]++,
    chk(2*valuation(L1, 3) == 2*h + 2 && valuation(R2, 3) == 3*h + 2, "case 2 valuations, h < 0"); stat4[3]++);
  chk(xs + xd != 2*u && 2*xs != u + xd && 2*xd != u + xs, "abscissae in arithmetic progression!");
};
partP4(NLIST) = {
  my(E, G, pts);
  for(t = 1, #NLIST,
    E = ellinit([-NLIST[t]^2, 0]); G = ellrank(E)[4];
    if(#G == 0, next);
    pts = List();
    for(a = -3, 3, for(b = if(#G > 1, -2, 0), if(#G > 1, 2, 0),
      if(a || b, listput(pts, if(#G > 1, elladd(E, ellmul(E, G[1], a), ellmul(E, G[2], b)), ellmul(E, G[1], a))))));
    \\ also translates by the points of order two: the same doubles, reached through other halves
    for(a = 1, #pts, for(b = 1, #pts, if(a != b, oneProgression(E, NLIST[t], pts[a], pts[b])))));
  print("P4. relations P - Q, P, P + Q among doubles: ", stat4[1], " triples; v_3(D/x(P)) > 0 and v_3(z) even in all;");
  print("    both chord identities exact; predicted 3-adic valuations in all (", stat4[2], " with v_3(z) >= 0, ", stat4[3],
        " with v_3(z) <= -2); no triple has its abscissae in arithmetic progression");
};

\\ ====================== P3. central progressions
partP3(U, RMAX) = {
  my(a, c, b, cnt = 0, eq = 0, e, D, below = 0, mxe = 0);
  for(u = 2, U, for(v = 1, u-1,
    if(gcd(u, v) == 1 && (u+v) % 2 == 1,
      a = abs(u^2-2*u*v-v^2); c = u^2+v^2; b = u^2+2*u*v-v^2;
      for(k = 1, RMAX\b,
        e = k*c; D = k^2*(c^2-a^2); cnt++;
        chk(D^2 >= 4*(2*e-1)*(e-1)^2, "step bound");
        if(D^2 == 4*(2*e-1)*(e-1)^2, eq++);
        if(D^100 <= 2^149*e^150, below++; mxe = max(mxe, e))))));
  print("P3. central progressions: ", cnt, "; step^2 >= 4(2e-1)(e-1)^2 in all, with equality in ", eq);
  print("    step^2 <= 2^(149/50) e^3 (the constant of the report, claimed only for e > 2^18) occurs ", below,
        " times, largest e = ", mxe);
};

{
  run([5, 6, 7, 13, 14, 15, 21, 22, 23, 29, 30, 31, 34, 37, 38, 39, 41, 46, 47, 53, 55, 61, 62, 65, 69, 70, 77, 78, 85, 86,
       93, 94, 101, 102, 109, 110, 111, 118, 119, 133, 134, 137, 138, 141, 142, 145, 149, 154, 157, 158, 161, 165, 166,
       173, 174, 181, 182, 190, 194, 205, 210, 219, 221, 226, 330, 546, 1155]);
  partP3(160, 60000);
  partP4([5, 6, 7, 13, 14, 15, 21, 22, 23, 29, 30, 31, 34, 37, 38, 39, 41, 46, 47, 65, 137, 138, 145, 154, 210]);
  print(if(fails, Str("FAILURES: ", fails), "ALL CHECKS PASSED"));
}
quit;
