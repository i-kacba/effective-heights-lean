\\ Genuine rational configurations for the sanity test of the local sieve.
\\ Writes reviews/squares-effective/genuine_configs.txt (one configuration per line):
\\   n D S m  x_- y_- x_0 y_0 x_+ y_+  l_- l_0 l_+
\\ with integral scaled coordinates (missing mark: x = m + iS, y = "*", coefficient 0).
\\ Every listed relation holds exactly: l_- P_- + l_0 P_0 + l_+ P_+ = O on y^2 = x^3 - D^2 x.
\\ Also runs a three-point test of the zero-sum mechanism (C = 0) at primes of common reduction.
\\ Run: nice -n 19 gp -q -f reviews/squares-effective/genuine.gp < /dev/null
default(realprecision, 38);
default(parisizemax, 10^9);
setrand(1203);
check(ok, label) = if(!ok, error(label));
OUT = "reviews/squares-effective/genuine_configs.txt";
write1(OUT, "");   \\ (append mode below; start from an empty line)

NLIST = [5,6,7,13,14,15,21,22,23,29,30,31,34,37,38,39,41,46,47,53,55,61,62,65,69,70,71,79,85,86,87,94,95,101,102,103,109,110,111,137,138,141,145,154,210];
rowint(x) = { my(k = sqrtint(denominator(x))); check(k^2 == denominator(x), "square denominator"); k };

emit(n, P, Q, lP, lQ, iP, iQ) = {
  \\ place mark P at index iP, Q at index iQ (one of them is 0); scale to integral rows
  my(K = lcm(rowint(P[1]), rowint(Q[1])), D = n*K^2, MP = P[1]*K^2, MQ = Q[1]*K^2,
     yP = P[2]*K^3, yQ = Q[2]*K^3, m, S, X = vector(3), Y = vector(3), L = vector(3), E);
  if(iP == 0, m = MP; S = (MQ - MP)/iQ, m = MQ; S = (MP - MQ)/iP);
  if(type(S) != "t_INT", return(0));
  E = ellinit([0,0,0,-D^2,0]);
  for(t = 1, 3, X[t] = m + (t-2)*S; Y[t] = "*");
  X[iP+2] = MP; Y[iP+2] = yP; L[iP+2] = lP;
  X[iQ+2] = MQ; Y[iQ+2] = yQ; L[iQ+2] = lQ;
  check(X[iP+2] == MP && X[iQ+2] == MQ, "placement");
  check(ellisoncurve(E, [MP, yP]) && ellisoncurve(E, [MQ, yQ]), "scaled points");
  check(elladd(E, ellmul(E, [MP,yP], lP), ellmul(E, [MQ,yQ], lQ)) == [0], "relation");
  write(OUT, Str(n, " ", D, " ", S, " ", m, " ", X[1], " ", Y[1], " ", X[2], " ", Y[2], " ",
                 X[3], " ", Y[3], " ", L[1], " ", L[2], " ", L[3]));
  1;
};

cnt = 0;
{
  foreach(NLIST, n,
    my(E = ellinit([0,0,0,-n^2,0]), R = iferr(alarm(60, ellrank(E)), err, 0), G);
    if(R == 0 || #R[4] == 0, next);
    G = R[4];
    foreach([G[1], elladd(E, G[1], [0,0]), elladd(E, G[1], [n,0])], base,
      for(j = 1, 3, for(k = j+1, 4,
        my(P = ellmul(E, base, 2*j), Q = ellmul(E, base, 2*k), sP = 1 - 2*random(2), sQ = 1 - 2*random(2));
        if(sP < 0, P = ellneg(E, P)); if(sQ < 0, Q = ellneg(E, Q));
        \\ k*P - j*Q = O for the unsigned points; adjust coefficients for the chosen signs
        foreach([[0,1],[0,-1],[1,0],[-1,0]], pl,
          cnt += emit(n, P, Q, k*sP, -j*sQ, pl[1], pl[2])))));
  );
  print("configurations written: ", cnt);
};

\\ Heard's near miss (Remark 5.3): E = 1201^2, a = 1319901, b = 117600 = 6*140^2; rows alpha = -1, 0.
{
  my(e2 = 1201^2, a = 1319901, b = 117600, E = ellinit([0,0,0,-b^2,0]), P, Q, found = 0);
  P = [e2 - a, sqrtint(e2-a-b)*sqrtint(e2-a)*sqrtint(e2-a+b)]; Q = [e2, sqrtint(e2-b)*sqrtint(e2)*sqrtint(e2+b)];
  check(ellisoncurve(E, P) && ellisoncurve(E, Q), "near miss points");
  for(u = 1, 3, for(v = -3, 3, if(gcd(u,v) == 1 && elladd(E, ellmul(E,P,u), ellmul(E,Q,v)) == [0],
     write(OUT, Str(6, " ", b, " ", a, " ", e2, " ", P[1], " ", P[2], " ", Q[1], " ", Q[2], " ",
                    e2 + a, " * ", u, " ", v, " 0")); found = 1; print("near miss relation: ", [u, v, 0]))));
  check(found, "near-miss relation found");
};

\\ Zero-sum mechanism with three genuine points: P1 = 2(R+U), P2 = 2(R-U), P0 = 2R satisfy
\\ P1 + P2 - 2 P0 = O (coefficient sum 0). At an odd prime p not dividing D where all three
\\ reduce to the same point with unit ordinate, aligned coefficients must satisfy
\\ c1 (x1 - x0) + c2 (x2 - x0) = 0 mod p^(2 min v_p(x_i - x0)) (the general form of C = 0 => p^s | Delta).
{
  my(tests = 0);
  foreach(NLIST, n,
    my(E = ellinit([0,0,0,-n^2,0]), R = iferr(alarm(60, ellrank(E)), err, 0), G, Rp, U, P0, P1, P2, pts, c, w);
    if(R == 0 || #R[4] == 0, next);
    G = R[4];
    for(t = 1, 12,
      Rp = ellmul(E, G[1], 1 + random(3)); U = if(#G >= 2, ellmul(E, G[2], 1 + random(2)), ellmul(E, G[1], 1 + random(3)));
      if(#G == 1 && ellmul(E, U, 1) == Rp, next);
      P0 = ellmul(E, Rp, 2); P1 = ellmul(E, elladd(E, Rp, U), 2); P2 = ellmul(E, ellsub(E, Rp, U), 2);
      if(P1 == [0] || P2 == [0] || P1[1] == P0[1] || P2[1] == P0[1], next);
      check(elladd(E, elladd(E, P1, P2), ellmul(E, P0, -2)) == [0], "zero-sum relation");
      forprime(p = 5, 2000,
        if(n % p == 0, next);
        my(xs = [P1[1], P2[1], P0[1]], ys = [P1[2], P2[2], P0[2]], h, sgn);
        if(vecmin(vector(3, i, valuation(xs[i], p))) < 0, next);         \\ integral at p only
        if(valuation(ys[3], p) != 0, next);
        h = vecmin([valuation(xs[1] - xs[3], p), valuation(xs[2] - xs[3], p)]);
        if(h < 1, next);
        \\ align ordinates with P0 modulo p and adjust coefficient signs
        sgn = vector(2, i, if(valuation(ys[i] - ys[3], p) > 0, 1, -1));
        c = [sgn[1], sgn[2], -2];
        \\ aligned coefficient sum must be zero for the mechanism; otherwise [C]P0 reduces to O
        if(c[1] + c[2] + c[3] == 0,
          w = c[1]*(xs[1] - xs[3]) + c[2]*(xs[2] - xs[3]);
          check(valuation(w, p) >= 2*h, Str("zero-sum mechanism ", [n, p, h, valuation(w,p)]));
          tests++)));
  );
  print("zero-sum mechanism tests (three genuine points, aligned C = 0): ", tests);
};
quit;
