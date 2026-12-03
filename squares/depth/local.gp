\\ Exact tests of the local depth identity of squares/depth/REPORT.md, section 1.
\\
\\ A genuine board with a relation (three rational DOUBLES with abscissae in progression and rank at
\\ most two) would be a magic square of squares, so no such configuration is available.  Each part of
\\ the statement is therefore tested where its own hypotheses hold:
\\
\\  A. rational triples with abscissae in progression on congruent-number curves (general points,
\\     found by a height-bounded search): the secant parameters mod p^(2s), the second difference
\\     mod p^(3s), and the relation statements whenever the triple is dependent;
\\  B. rational pairs of doubles on one twist (two full parallel lines of a board, as in
\\     reviews/squares-theorem/local.gp), which carry an exact relation when the twist has rank one:
\\     the two-mark form of the identity (c_- = 0), unit and nonunit ordinates, and the global
\\     divisibility and height inequality for [C]P_0;
\\  C. boards over Z_p (all nine cells p-adic squares) with every integer vector c in a box such that
\\     sum c_i P_i lies in the formal group at level 2s: the three-mark identity with the term Delta.
\\
\\ Parts A and B are exact rational arithmetic (candidate relations in A are detected with the height
\\ matrix and confirmed exactly).  Part C is p-adic arithmetic with a precision guard.  The last
\\ table (heights) is numerical and labelled so.
\\
\\ Run from the repository root:   gp -q squares/depth/local.gp < /dev/null

default(parisizemax, 2000000000);
default(realprecision, 57);

nfail = 0;
fail(msg) = { nfail++; if(nfail < 40, print("FAIL ", msg)); };
cA = vector(8); cB = vector(8); cC = vector(8); listA = List();

zpar(P) = if(P == [0], 0, -P[1]/P[2]);
vz(P, p) = if(P == [0], oo, valuation(-P[1]/P[2], p));

\\ ------------------------------------------------------------------ part A
relationsA(E, P, G, B) =
{
  my(L = List());
  forvec(c = vector(3, i, [-B, B]),
    if(c == [0, 0, 0] || content(c) != 1, next);
    my(first = 0); for(i = 1, 3, if(c[i] != 0, first = c[i]; break)); if(first < 0, next);
    if(abs(c*G*c~) > 1e-30, next);
    my(R = [0]); for(i = 1, 3, R = elladd(E, R, ellmul(E, P[i], c[i])));
    if(R == [0], listput(L, c), if(R[2] == 0, listput(L, 2*c), fail("numerical relation is not a relation"))));
  Vec(L)
};

unitA(n, E, Q, M, Y, S, D, p, s, rels) =
{
  my(y0 = Y[2], fp = 3*M[2]^2 - D^2);
  my(e = vector(3, i, if((Y[i] - y0) % p == 0, 1, -1)));
  for(i = 1, 3, if((e[i]*Y[i] - y0) % p != 0, fail("A alignment")));
  my(T = vector(3, i, ellsub(E, [M[i], e[i]*Y[i]], Q[2])));
  forstep(i = 1, 3, 2,
    cA[4]++;
    my(z = zpar(T[i]), want = (i - 2)*S/(2*y0));
    if(valuation(z, p) != s, fail(Str("A secant depth, p=", p, " n=", n)));
    if(z != want && valuation(z - want, p) < 2*s, fail(Str("A secant congruence mod p^2s, p=", p, " n=", n))));
  my(R2 = elladd(E, T[1], T[3]), want2 = -fp*S^2/(4*y0^3));
  cA[5]++;
  if(R2 == [0], fail("A second difference vanishes"); return);
  my(z2 = zpar(R2));
  if(z2 != want2 && valuation(z2 - want2, p) < 3*s, fail(Str("A second difference mod p^3s, p=", p, " n=", n)));
  for(r = 1, #rels,
    my(c = rels[r], C = sum(i = 1, 3, e[i]*c[i]), De = e[3]*c[3] - e[1]*c[1]);
    if(C == 0,
      cA[7]++;
      if(valuation(De, p) < s, fail(Str("A  C = 0: p^s | Delta fails, p=", p, " n=", n)));
      next);
    cA[6]++;
    my(R = ellmul(E, Q[2], C), z = zpar(R), want = -De*S/(2*y0));
    if(R == [0] || valuation(z, p) < s, fail(Str("A [C]P_0 not at depth s, p=", p, " n=", n)));
    if(z != want && valuation(z - want, p) < 2*s, fail(Str("A [C]P_0 congruence mod p^2s, p=", p, " n=", n))));
};

nonunitA(n, E, Q, M, Y, S, D, p, s, l) =
{
  my(y0 = Y[2], j = 0);
  for(jj = -1, 1, if((M[2] + jj*D) % p == 0, j = jj));
  for(i = 1, 3, if(valuation(M[i] + j*D, p) != l, fail("A cell valuation")));
  if(l % 2, fail("A odd l"); return);
  my(e = vector(3, i, if(valuation(Y[i] - y0, p) > l/2, 1, -1)));
  forstep(i = 1, 3, 2,
    cA[8]++;
    my(T = ellsub(E, [M[i], e[i]*Y[i]], Q[2]));
    if(vz(T, p) != s - l/2, fail(Str("A nonunit secant depth, p=", p, " n=", n))));
};

tripleA(n, P) =
{
  my(K = 1); for(i = 1, 3, K = lcm(K, sqrtint(denominator(P[i][1]))));
  my(D = n*K^2, E = ellinit([-D^2, 0]), Q = vector(3, i, [P[i][1]*K^2, P[i][2]*K^3]));
  for(i = 1, 3, if(!ellisoncurve(E, Q[i]) || denominator(Q[i]) != 1, fail("scaling"); return));
  my(M = vector(3, i, Q[i][1]), Y = vector(3, i, Q[i][2]), S = M[3] - M[2]);
  if(M[2] - M[1] != S || S == 0, fail("progression"); return);
  cA[1]++;
  my(G = ellheightmatrix(E, Q)/2, rels = []);
  if(abs(matdet(G)) < 1e-30, cA[2]++; rels = relationsA(E, Q, G, 9); cA[3] += #rels);
  my(f0 = M[2]^3 - D^2*M[2], pr = factor(abs(S))[, 1]~);
  listput(listA, [n, D, M, #rels]);
  for(k = 1, #pr,
    my(p = pr[k], s = valuation(S, p), l);
    if(p == 2 || D % p == 0, next);
    l = valuation(f0, p);
    if(l == 0, unitA(n, E, Q, M, Y, S, D, p, s, rels));
    if(l > 0 && l < s, nonunitA(n, E, Q, M, Y, S, D, p, s, l)));
};

searchA(n, B) =
{
  my(E = ellinit([-n^2, 0]), raw = ellratpoints(E, B), pts = List(), seen = Map());
  for(i = 1, #raw, my(P = raw[i]);
    if(P[2] > 0 && !mapisdefined(seen, P[1]), mapput(seen, P[1], #pts + 1); listput(pts, P)));
  pts = Vec(pts);
  for(i = 1, #pts, for(k = i + 1, #pts,
    my(x2 = (pts[i][1] + pts[k][1])/2, t);
    if(mapisdefined(seen, x2, &t),
      tripleA(n, if(pts[i][1] < pts[k][1], [pts[i], pts[t], pts[k]], [pts[k], pts[t], pts[i]])))));
};

\\ ------------------------------------------------------------------ part B
heights = List();

doubles(n, A) =
{
  my(E = ellinit([-n^2, 0]), r = ellrank(E), G = r[4], L = List(), C = List(), R, seen = Map());
  if(#G != 1, return([E, [], G, []]));
  for(c = 1, A,
    R = ellmul(E, G[1], 2*c);
    if(R == [0] || sizedigit(denominator(R[1])) > 80, next);
    if(!mapisdefined(seen, R[1]), mapput(seen, R[1], 1); listput(L, R); listput(C, c)));
  [E, Vec(L), G, Vec(C)]
};

\\ P0 = c0-th, P1 = c1-th even multiple of the generator; relation  c1*P0 - c0*P1 = O
pairB(n, P0, P1, k0, k1) =
{
  my(g = content([P0[1], P1[1], n]), sg);
  if(!issquare(g, &sg), fail("B g square"); return);
  my(D = n/g, E = ellinit([-D^2, 0]), A0 = [P0[1]/g, P0[2]/sg^3], A1 = [P1[1]/g, P1[2]/sg^3]);
  if(denominator(A0) != 1 || denominator(A1) != 1 || !ellisoncurve(E, A0) || !ellisoncurve(E, A1), fail("B integral"); return);
  if(A0[1] % 2 == 0 || A1[1] % 2 == 0 || sizedigit(D) > 30, return);
  my(gg = gcd(k0, k1), c0 = k1/gg, c1 = -k0/gg, S = A1[1] - A0[1], y0 = A0[2], f0 = y0^2);
  if(elladd(E, ellmul(E, A0, c0), ellmul(E, A1, c1)) != [0], fail("B relation"); return);
  cB[1]++;
  if((c0 + c1) % 2, fail("B parity of the relation"));
  my(pr = factor(abs(S))[, 1]~, need = List());
  for(k = 1, #pr,
    my(p = pr[k], s = valuation(S, p));
    if(p == 2 || D % p == 0, next);
    my(l = valuation(f0, p));
    if(l == 0,
      my(e = if((A1[2] - y0) % p == 0, 1, -1));
      if((e*A1[2] - y0) % p != 0, fail("B alignment"); next);
      my(T = ellsub(E, [A1[1], e*A1[2]], A0), z = zpar(T), C = c0 + e*c1, De = e*c1);
      cB[2]++;
      if(valuation(z, p) != s || (z != S/(2*y0) && valuation(z - S/(2*y0), p) < 2*s), fail(Str("B secant, p=", p, " n=", n)));
      if(C == 0,
        cB[4]++; if(valuation(De, p) < s, fail(Str("B  C = 0: p^s | Delta fails, p=", p, " n=", n))),
        cB[3]++;
        if(abs(C) > 40, next);
        my(R = ellmul(E, A0, C), zz = zpar(R), want = -De*S/(2*y0));
        if(R == [0] || valuation(zz, p) < s, fail(Str("B [C]P_0 not at depth s, p=", p, " n=", n)));
        if(zz != want && valuation(zz - want, p) < 2*s, fail(Str("B [C]P_0 congruence mod p^2s, p=", p, " n=", n)));
        if(valuation(De, p) < s && valuation(zz, p) != s + valuation(De, p), fail(Str("B exact depth, p=", p, " n=", n)));
        \\ order of P_0 modulo level s divides C and is at least three
        if(abs(C) < 3, fail("B |C| < 3 at a unit prime"));
        listput(need, [p, s, C])),
      if(l >= s, cB[7]++; next);
      \\ nonunit ordinate, 0 < l < s
      my(j = -2); for(jj = -1, 1, if((A0[1] + jj*D) % p == 0, j = jj));
      if(j == -2 || valuation(A0[1] + j*D, p) != l || valuation(A1[1] + j*D, p) != l || l % 2, fail("B nonunit cell"); next);
      my(e = if(valuation(A1[2] - y0, p) > l/2, 1, -1));
      if(valuation(e*A1[2] - y0, p) != s - l/2, fail(Str("B nonunit alignment, p=", p, " n=", n)));
      my(T = ellsub(E, [A1[1], e*A1[2]], A0), C = c0 + e*c1, De = e*c1, F0 = elladd(E, A0, [-j*D, 0]));
      cB[5]++;
      if(vz(T, p) != s - l/2 || vz(F0, p) != l/2, fail(Str("B nonunit depths, p=", p, " n=", n)));
      if(C == 0,
        if(valuation(De, p) < s - l, fail(Str("B nonunit, C = 0: p^(s-l) | Delta fails, p=", p, " n=", n))),
        cB[6]++;
        if(C % 2 || valuation(C, p) < s - l, fail(Str("B nonunit: p^(s-l) | C fails, p=", p, " n=", n, " C=", C, " s=", s, " l=", l)));
        if(abs(C) <= 40,
          my(R = ellmul(E, A0, C));
          if(vz(R, p) != l/2 + valuation(C, p), fail(Str("B nonunit: depth of [C]P_0, p=", p, " n=", n)));
          listput(need, [p, s - l/2, C])))));
  \\ global: denominators and heights
  my(Cs = Set(apply(v -> v[3], Vec(need))));
  for(a = 1, #Cs,
    my(C = Cs[a], R = ellmul(E, A0, C), X = R[1]/D, den = denominator(X), tot = 0., ok = 1);
    for(b = 1, #need, my(v = need[b]);
      if(v[3] == C, tot += v[2]*log(v[1]); if(valuation(den, v[1]) < 2*v[2], ok = 0)));
    cB[8]++;
    my(hh = C^2*ellheight(E, A0)/2);
    if(!ok, fail("B global divisibility"));
    if(hh < log(den)/2 - 1e-30 || log(den)/2 < tot - 1e-30, fail("B height chain"));
    listput(heights, [n, D, A0[1], A1[1], [c0, c1], C, tot, log(den)/2, hh]));
};

\\ ------------------------------------------------------------------ part C
padd(P, Q, D2) =
{
  my(dx, l, x3);
  if(#P == 1, return(Q)); if(#Q == 1, return(P));
  dx = P[1] - Q[1];
  if(dx == 0,
    if(P[2] + Q[2] == 0, return([0]));
    l = (3*P[1]^2 - D2)/(2*P[2]),
    l = (P[2] - Q[2])/dx);
  x3 = l^2 - P[1] - Q[1];
  [x3, l*(P[1] - x3) - P[2]]
};
pneg(P) = if(#P == 1, P, [P[1], -P[2]]);
pmul(P, k, D2) =
{
  my(R = [0], Q = if(k < 0, pneg(P), P)); k = abs(k);
  while(k, if(k % 2, R = padd(R, Q, D2)); Q = padd(Q, Q, D2); k \= 2);
  R
};
pdepth(R, p) = if(#R == 1, oo, my(v = valuation(R[1], p)); if(v >= 0, 0, -v/2));
pz(R) = if(#R == 1, 0, -R[1]/R[2]);

\\ board m = 1 over Z_p; returns the number of relations mod level 2s found in the box
boardC(p, d, s, B) =
{
  my(PREC = 160, D2 = d^2, P = vector(3), found = 0);
  for(i = -1, 1, for(j = -1, 1,
    my(c = 1 + i*s + j*d);
    if(c == 0 || !issquare(c + O(p^PREC)), return(-1))));
  my(sv = valuation(s, p), l = vecmax(vector(3, j, valuation(1 + (j - 2)*d, p))));
  if(d % p == 0 || l >= sv, return(-1));
  for(i = 1, 3, my(x = 1 + (i - 2)*s); P[i] = [x + O(p^PREC), sqrt(x*(x^2 - D2) + O(p^PREC))]);
  my(y0 = P[2][2], lev = 2*sv - if(l, 3*l/2, 0), r = sv - l/2);
  \\ alignment
  for(i = 1, 3, if(valuation(P[i][2] - y0, p) <= l/2, P[i] = pneg(P[i])));
  for(i = 1, 3, if(valuation(P[i][2] - y0, p) <= l/2, fail("C alignment")));
  my(T = vector(3, i, padd(P[i], pneg(P[2]), D2)));
  forstep(i = 1, 3, 2,
    if(pdepth(T[i], p) != r, fail(Str("C secant depth p=", p)));
    if(valuation(pz(T[i]) - (i - 2)*s/(2*y0), p) < lev, fail(Str("C secant congruence p=", p))));
  my(m1 = vector(2*B + 1, k, pmul(P[1], k - B - 1, D2)), m3 = vector(2*B + 1, k, pmul(P[3], k - B - 1, D2)));
  for(b = 0, B, my(Pb = pmul(P[2], b, D2));
    for(a = -B, B, my(U = padd(m1[a + B + 1], Pb, D2));
      for(c = -B, B,
        if(a == 0 && b == 0 && c <= 0, next);
        my(R = padd(U, m3[c + B + 1], D2));
        if(#R > 1 && R[1] != 0 && padicprec(R[1], p) - valuation(R[1], p) < 20, error("p-adic precision exhausted"));
        \\ relation modulo the formal group at level lev
        if(pdepth(R, p) < lev, next);
        found++; cC[2]++;
        my(C = a + b + c, De = c - a);
        if(l == 0,
          if(C == 0,
            cC[3]++; if(valuation(De, p) < sv, fail(Str("C  C = 0: p^s | Delta fails, p=", p, " c=", [a, b, c]))),
            cC[4]++;
            my(Q = pmul(P[2], C, D2));
            if(pdepth(Q, p) < sv, fail(Str("C [C]P_0 not at depth s, p=", p, " c=", [a, b, c])); next);
            if(valuation(pz(Q) + De*s/(2*y0), p) < 2*sv, fail(Str("C [C]P_0 congruence mod p^2s, p=", p, " c=", [a, b, c])));
            if(abs(C) < 3, fail("C |C| < 3 at a unit prime"))),
          \\ nonunit
          if(C % 2, fail(Str("C odd signed sum, nonunit p=", p)); next);
          if(C == 0,
            cC[5]++; if(valuation(De, p) < sv - l, fail(Str("C nonunit C = 0: p^(s-l) | Delta fails, p=", p, " c=", [a, b, c]))),
            cC[6]++;
            if(valuation(C, p) < sv - l, fail(Str("C nonunit: p^(s-l) | C fails, p=", p, " c=", [a, b, c])));
            my(Q = pmul(P[2], C, D2));
            if(pdepth(Q, p) != l/2 + valuation(C, p), fail(Str("C nonunit depth of [C]P_0, p=", p))))))));
  cC[1]++;
  found
};

{
  \\ ---- A
  my(extra = [1254]);
  forsquarefree(N = 1, 3000, searchA(N[1], 3000));
  print("A. rational triples with abscissae in progression: ", cA[1], "   dependent: ", cA[2], "   exact relations: ", cA[3]);
  print("   unit primes: secant depth s and congruence mod p^2s: ", cA[4], " checks; second difference mod p^3s: ", cA[5], " checks");
  print("   relations at unit primes: C != 0: ", cA[6], ", C = 0: ", cA[7], "; nonunit secants: ", cA[8]);

  \\ ---- B
  my(NS = [5, 6, 7, 13, 14, 15, 21, 22, 23, 29, 30, 31, 37, 38, 39, 46, 47, 53, 55, 61, 62, 69, 70, 71, 77, 78, 79, 85, 86, 87, 93, 94, 95, 101, 102, 103, 109, 110, 111, 118, 119, 127, 133, 134, 141, 142, 143, 149, 151, 157, 158, 159, 165, 166, 167, 173, 174, 181, 182, 183, 190, 191, 197, 199]);
  for(t = 1, #NS,
    my(n = NS[t], r = doubles(n, 7), L = r[2], C = r[4]);
    for(i = 1, #L, for(k = 1, #L, if(i != k, pairB(n, L[i], L[k], C[i], C[k])))));
  print("B. rational pairs of doubles with an exact relation (two lines of a board): ", cB[1]);
  print("   unit primes: secant ", cB[2], " checks; [C]P_0 at depth s with z = -Delta S/(2 y_0) mod p^2s: ", cB[3], "; C = 0: ", cB[4]);
  print("   nonunit primes 0 < l < s: depths ", cB[5], " checks; p^(s-l) | C and depth of [C]P_0: ", cB[6], "; primes with l >= s: ", cB[7]);
  print("   global: forced depths divide the denominator of X([C]P_0), and C^2 hhat(P_0) >= (1/2) log den >= forced: ", cB[8], " checks");

  \\ ---- C
  my(total = 0);
  \\ unit ordinates: p | s only
  forprime(p = 5, 60,
    for(k = 1, 2, for(u = 1, 3, forstep(d = 1, 2*p, 1,
      my(f = boardC(p, d, u*p^k, 14)); if(f > 0, total += f)))));
  \\ nonunit ordinates: p^l exactly divides 1 + j d, l = 2, s = u p^3 and u p^4
  forprime(p = 5, 60,
    for(j = -1, 1, for(w = 1, 4, for(k = 3, 4,
      my(d = if(j == 0, 0, -j*(1 - (w*p)^2)), f);
      if(j == 0, next);
      f = boardC(p, d, 2*p^k, 14); if(f > 0, total += f)))));
  print("C. boards over Z_p: ", cC[1], "; vectors c in the box with sum c_i P_i at formal level 2s: ", cC[2]);
  print("   unit: C = 0 (p^s | Delta): ", cC[3], "; C != 0 (depth s and z = -Delta S/(2 y_0) mod p^2s): ", cC[4]);
  print("   nonunit: C = 0: ", cC[5], "; C != 0 (p^(s-l) | C, depth l/2 + v(C)): ", cC[6]);
  print("failures: ", nfail);
  print("");
  print("numerical (part B): largest forced depth relative to C^2 hhat(P_0); columns");
  print("  n, D, x(P_0), x(P_1), relation, C, forced depth, (1/2) log den X([C]P_0), C^2 hhat(P_0), ratio");
  my(H = vecsort(Vec(heights), (a, b) -> sign(b[7]/b[9] - a[7]/a[9])));
  for(i = 1, min(#H, 10), my(v = H[i]);
    print("  ", v[1], " ", v[2], " ", v[3], " ", v[4], " ", v[5], " ", v[6], " ", precision(v[7], 9), " ", precision(v[8], 9), " ", precision(v[9], 9), " ", precision(v[7]/v[9], 6)));
  if(nfail, quit(1));
}
quit
