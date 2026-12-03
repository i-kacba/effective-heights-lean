\\ Exact tests of the local statements of section 2 of squares/THEOREM.md, and of the class floor
\\ f(n) of section 3, on genuine rational points.  Same data as heights.gp: two full parallel
\\ lines of a board, i.e. two nonzero doubles with odd integer abscissae on E_D after primitive
\\ scaling.  Everything in L1-L6 is exact rational arithmetic; only L7 uses ellheight.
\\
\\ Run:  gp -q local.gp

default(parisizemax, 1500000000);
default(realprecision, 57);
nfail = 0;
fail(msg) = { nfail++; if(nfail < 40, print("FAIL ", msg)); };

doubles(n, A) =
{
  my(E = ellinit([-n^2, 0]), r = ellrank(E), G = r[4], L = List(), C = List(), R, seen = Map());
  if(#G == 0, return([E, [], G, []]));
  if(#G > 3, G = G[1..3]);
  if(#G == 1, A = 4);
  forvec(c = vector(#G, i, [-A, A]),
    if(c == vector(#G), next);
    my(first = 0); for(i = 1, #G, if(c[i] != 0, first = c[i]; break)); if(first < 0, next);
    R = [0]; for(i = 1, #G, R = elladd(E, R, ellmul(E, G[i], 2*c[i])));
    if(R == [0], next);
    if(sizedigit(denominator(R[1])) > 60, next);
    if(!mapisdefined(seen, R[1]), mapput(seen, R[1], 1); listput(L, R); listput(C, c)));
  [E, Vec(L), G, Vec(C)]
};

comb(E, P, Q, a, b) = elladd(E, ellmul(E, P, a), ellmul(E, Q, b));

cnt = vector(8);   \\ L1 parity, L2 cusp additivity, L3 depth of multiples, L4 secant, L5 relations, L6 progression, L7 floor, L5 primes
detail = List();

board(E, n, P, Q, cP, cQ) =
{
  my(g = content([P[1], Q[1], n]), sg, D = n/g, MP = P[1]/g, MQ = Q[1]/g);
  if(!issquare(g, &sg), fail("g square"); return);
  if(MP % 2 == 0 || MQ % 2 == 0, return);
  if(sizedigit(D) > 40, return);
  my(ED = ellinit([-D^2, 0]), Pp = [MP, P[2]/sg^3], Qp = [MQ, Q[2]/sg^3], S = MQ - MP);
  if(!ellisoncurve(ED, Pp) || !ellisoncurve(ED, Qp) || denominator(Pp[2]) != 1 || denominator(Qp[2]) != 1, fail("integral marks"); return);
  my(yP = Pp[2], yQ = Qp[2], kk = sqrtint(D/n), rP = sqrtint(MP), rQ = sqrtint(MQ));
  my(prD = Set(concat(factor(n)[, 1]~, factor(kk)[, 1]~)), prS = Set(concat(factor(abs(rQ - rP))[, 1]~, factor(rQ + rP)[, 1]~)));

  \\ L1 parity: z' = -x'/y' = -2x/y on y'^2 = x'^3 - (D/4)^2 x'; level one mod level two is Z/2
  for(a = -3, 3, for(b = -3, 3,
    my(R = comb(ED, Pp, Qp, a, b)); if(R == [0], next);
    my(v = valuation(-2*R[1]/R[2], 2));
    cnt[1]++;
    if(if((a + b) % 2, v != 1, v < 2), fail(Str("L1 parity (a,b)=", [a, b], " v=", v)))));

  \\ L2 cusp additivity of t = x/y on E_0(Q_p), p | D, both marks with unit abscissa
  \\ L3 depth of [C]P equals v_p(C)
  for(k = 1, #prD,
    my(p = prD[k], d = valuation(D, p), ex = if(p == 2, 2*d + 1, 2*d));
    if(MP % p == 0 || MQ % p == 0, next);
    my(tP = Pp[1]/Pp[2], tQ = Qp[1]/Qp[2]);
    for(a = -3, 3, for(b = -3, 3,
      my(R = comb(ED, Pp, Qp, a, b), tR = if(R == [0], 0, R[1]/R[2]));
      cnt[2]++;
      if(valuation(tR, p) < 0, fail("L2 integrality"));
      if(tR - a*tP - b*tQ != 0 && valuation(tR - a*tP - b*tQ, p) < ex, fail(Str("L2 additivity p=", p, " (a,b)=", [a, b])))));
    if(sizedigit(MP) < 25,
      for(C = 1, 2*p + 3, if(C > 14, break);
        my(R = ellmul(ED, Pp, C)); cnt[3]++;
        if(valuation(R[1]/R[2], p) != valuation(C, p), fail(Str("L3 depth p=", p, " C=", C))))));

  \\ L4 secant: z(P_i - P_0) = iS/(2 y_0) to the stated precision, both choices of the middle
  for(k = 1, #prS,
    my(p = prS[k], s = valuation(S, p));
    for(w = 1, 2,
      my(P0 = if(w == 1, Pp, Qp), P1 = if(w == 1, Qp, Pp), dx = P1[1] - P0[1], y0 = P0[2], y1 = P1[2], md = if(p == 2, 4, p));
      if(y0 % p == 0, next);
      if((y1 - y0) % md != 0, y1 = -y1);
      if((y1 - y0) % md != 0, fail(Str("L4 alignment impossible p=", p)); next);
      my(T = ellsub(ED, [P1[1], y1], P0), z = -T[1]/T[2], want = dx/(2*y0));
      cnt[4]++;
      if(valuation(z, p) != if(p == 2, s - 1, s), fail(Str("L4 depth p=", p)));
      if(z != want && valuation(z - want, p) < if(p == 2, 2*s - 3, 2*s), fail(Str("L4 congruence p=", p, " s=", s, " got ", valuation(z - want, p))))));

  \\ L5 genuine relations (the two marks are multiples of one point): coefficient tests
  if(#cP == 1,
    my(c0 = cQ[1], c1 = -cP[1], gg = gcd(c0, c1)); c0 /= gg; c1 /= gg;     \\ c0*P + c1*Q = 0
    if(comb(ED, Pp, Qp, c0, c1) != [0], fail("L5 relation"); return);
    cnt[5]++;
    if((c0 + c1) % 2 != 0, fail("L5 parity of the relation"));
    my(sh = setintersect(prD, prS), line = Str("  relation ", [c0, c1], " on class ", n, ", D=", D, ":"));
    for(k = 1, #prS,
      my(p = prS[k], s = valuation(S, p), md = if(p == 2, 4, p), e1 = c1);
      if(yP % p == 0, next);
      if((yQ - yP) % md != 0, e1 = -e1);
      my(C = c0 + e1, Delta = e1);
      cnt[8]++;
      if(setsearch(sh, p),
        if(C != 0,
          if(valuation(C, p) < if(p == 2, s - 1, s), fail(Str("L5 p^s | C fails p=", p, " s=", s, " C=", C))),
          if(valuation(Delta, p) < if(p == 2, s - 2, s), fail(Str("L5 p^s | Delta fails p=", p))));
        line = Str(line, " [p=", p, ",s=", s, ",C=", C, "]"),
        \\ good prime dividing S: [C] P_0 reduces to O
        my(R = ellmul(ED, Pp, C)); if(R != [0] && valuation(R[1], p) >= 0, fail(Str("L5 good prime p=", p)))));
    listput(detail, line));
};

\\ L6: the (1,1,2) identities and the absence of abscissa progressions P-Q, P, P+Q among doubles
prog(E, n, P, Q) =
{
  my(u = P[1], v = Q[1], r = v/u, k = n/u, F = (1 + r)*(r - k^2), J = 2*P[2]*Q[2]/u^3, Ps = elladd(E, P, Q), Pm = ellsub(E, P, Q));
  cnt[6]++;
  if(Ps[1]/u != (F - J)/(1 - r)^2 || Pm[1]/u != (F + J)/(1 - r)^2 || J^2 != 4*(1 - k^2)*r*(r^2 - k^2), fail("L6 identities"));
  if(F - (1 - r)^2 != r*(3 - k^2) - (1 + k^2), fail("L6 expansion"));
  if(!issquare(u) || !issquare(v), fail("L6 doubles have square abscissae"));
  if(Pm[1] + Ps[1] == 2*u || u + Ps[1] == 2*Pm[1] || u + Pm[1] == 2*Ps[1], fail(Str("L6 PROGRESSION FOUND n=", n, " P=", P, " Q=", Q)));
};

NS = [5, 6, 7, 13, 14, 15, 21, 22, 23, 29, 30, 31, 34, 37, 38, 39, 41, 46, 47, 65, 138, 154, 210, 330, 1254];
{
  for(t = 1, #NS,
    my(n = NS[t], r = doubles(n, if(n == 1254, 1, 2)), E = r[1], L = r[2], C = r[4]);
    for(i = 1, #L, for(j = 1, #L,
      if(L[i][1] == L[j][1], next);
      prog(E, n, L[i], L[j]);
      if(i < j, board(E, n, L[i], L[j], C[i], C[j])))));
}

\\ L7: class floor.  For every nonzero double R' = 2R found, the reduced denominator of X(2R) is
\\ 4n(j/g)^2 >= b_n, the numerator is at least denominator + 1, and hhat(2R) >= f(n).
minratio = 1e9; minat = 0;
{
  forstep(n = 5, 700, 1,
    if(!issquarefree(n), next);
    my(E = ellinit([-n^2, 0]), r = ellrank(E), G = r[4]);
    if(#G == 0, next);
    my(b = 4*n*(6/gcd(6, n))^2, f = log((b + 1)^2 + b^2)/4, pts = List());
    for(i = 1, #G, listput(pts, G[i]); for(j = i + 1, #G, listput(pts, elladd(E, G[i], G[j])); listput(pts, ellsub(E, G[i], G[j]))));
    \\ translates by 2-torsion have the same doubles; add them anyway as a check of the parity cases
    my(base = Vec(pts)); for(i = 1, #base, listput(pts, elladd(E, base[i], [0, 0])); listput(pts, elladd(E, base[i], [n, 0])));
    for(i = 1, #pts,
      my(R = pts[i], R2 = ellmul(E, R, 2), X = R2[1]/n, A1 = numerator(X), B1 = denominator(X), q);
      cnt[7]++;
      if(B1 % (4*n) != 0 || !issquare(B1/(4*n), &q) || q % (6/gcd(6, n)) != 0, fail(Str("L7 denominator shape n=", n)));
      if(B1 < b || A1 < B1 + 1 || A1 % 2 == 0, fail(Str("L7 b_n n=", n)));
      my(h = ellheight(E, R2)/2);
      if(h < f, fail(Str("L7 floor n=", n)));
      if(h/f < minratio, minratio = h/f; minat = n)));
}


\\ L5b: relations with larger coefficients, so that odd shared primes occur.  On a rank-one class
\\ take R' = 2G and the marks P = aR', Q = bR' (a, b odd, coprime): relation b*P - a*Q = 0.
\\ Only primes below 200 are tested (no factorisation of the large step is needed).
cntb = [0, 0, 0]; detailb = List();
relpair(n, a, b) =
{
  my(E = ellinit([-n^2, 0]), r = ellrank(E), G = r[4]);
  if(#G != 1, return);
  my(R = ellmul(E, G[1], 2), P = ellmul(E, R, a), Q = ellmul(E, R, b), g = content([P[1], Q[1], n]), sg);
  if(!issquare(g, &sg), fail("L5b g square"); return);
  my(D = n/g, MP = P[1]/g, MQ = Q[1]/g, yP = P[2]/sg^3, yQ = Q[2]/sg^3, S = MQ - MP);
  if(MP % 2 == 0 || MQ % 2 == 0, return);
  my(ED = ellinit([-D^2, 0]), c0 = b, c1 = -a, line = Str("  ", b, "*P - ", a, "*Q = 0 on class ", n, " (D has ", sizedigit(D), " digits):"));
  if(comb(ED, [MP, yP], [MQ, yQ], c0, c1) != [0], fail("L5b relation"); return);
  cntb[1]++;
  forprime(p = 2, 200,
    if(S % p != 0 || yP % p == 0, next);
    my(s = valuation(S, p), md = if(p == 2, 4, p), e1 = c1);
    if((yQ - yP) % md != 0, e1 = -e1);
    if((yQ*sign(e1)*sign(c1) - yP) % md != 0, fail("L5b alignment"));
    my(C = c0 + e1);
    if(D % p == 0,
      cntb[2]++;
      if(C != 0,
        if(valuation(C, p) < if(p == 2, s - 1, s), fail(Str("L5b p^s | C fails p=", p, " s=", s, " C=", C))),
        if(valuation(e1, p) < if(p == 2, s - 2, s), fail(Str("L5b Delta p=", p))));
      line = Str(line, " [p=", p, ",s=", s, ",C=", C, "]"),
      cntb[3]++;
      my(T = ellmul(ED, [MP, yP], C)); if(T != [0] && valuation(T[1], p) >= 0, fail(Str("L5b good prime p=", p)))));
  listput(detailb, line);
};
{
  my(ns = [5, 6, 7, 13, 14, 15, 21, 22, 23, 30, 31, 39, 46]);
  for(t = 1, #ns, my(n = ns[t]);
    relpair(n, 1, 3); relpair(n, 1, 5); relpair(n, 3, 5); relpair(n, 1, 7); relpair(n, 5, 7); if(n < 16, relpair(n, 3, 7); relpair(n, 1, 9)));
}

print("L1 parity (relations and non-relations aP+bQ):        ", cnt[1], " points");
print("L2 cusp additivity of x/y modulo p^(2v_p(D)) [2: +1]: ", cnt[2], " (point, prime) cases");
print("L3 depth of [C]P equals v_p(C):                       ", cnt[3], " cases");
print("L4 secant congruence z(P_i-P_0) = iS/(2y_0):          ", cnt[4], " (pair, prime, middle) cases");
print("L5 genuine relations between two marks:               ", cnt[5], " relations, ", cnt[8], " (relation, prime) tests");
for(i = 1, #detail, print(detail[i]));
print("L5b relations b*P - a*Q = 0 with a,b <= 9:              ", cntb[1], " relations ; shared-prime tests ", cntb[2], " ; good-prime tests ", cntb[3]);
for(i = 1, #detailb, print(detailb[i]));
print("L6 (1,1,2): identities and no progression P-Q,P,P+Q:  ", cnt[6], " ordered pairs of doubles");
print("L7 class floor hhat(2R) >= f(n), denominators >= b_n: ", cnt[7], " doubles on classes n < 700 ; min hhat/f = ", precision(minratio, 9), " at n = ", minat);
print(if(nfail == 0, "ALL PASS", Str("FAILURES: ", nfail)));
quit
