\\ Second-digit statements of squares/depth/REPORT.md, section 1.4-1.6, on boards over Z_p.
\\
\\ Part N (necessity, by enumeration).  Random boards over Z_p (m = 1, all nine cells p-adic squares)
\\ at p = 2 and p = 3, every integer vector c in a box with sum c_i P_i in the formal group at a high
\\ level; each such c must satisfy the stated valuations.
\\
\\ Part X (existence and the exact congruences).  For a prescribed word c the relation is solved for
\\ the step S (or for d) by a p-adic secant iteration, which produces a board over Z_p with an EXACT
\\ relation to the working precision.  On it the congruences modulo p^(3s) are checked:
\\      C = 0 :   Delta = (c_+ + c_-) f'(m) S / (4 y_0^2)                      mod p^(3s)
\\      C != 0:   z([C]P_0) = -(S/(2 y_0)) (Delta - (c_+ + c_-) f'(m) S/(4 y_0^2))   mod p^(3s)   (good p)
\\      C != 0:   v_p(C) = s + v_p(Delta)  if v_p(Delta) < s                    (p | D, p odd)
\\      p = 2 :   v_2(C) = s - 1 + v_2(Delta)  if v_2(Delta) < s - 2;   C = 0: v_2(Delta) = s - 2 + v_2(c_0)
\\ with f'(m) = 3 m^2 - D^2 and aligned ordinates.
\\
\\ Run from the repository root:   gp -q squares/depth/digits.gp < /dev/null

default(parisizemax, 2000000000);
nfail = 0;
fail(msg) = { nfail++; if(nfail < 40, print("FAIL ", msg)); };
cN = vector(8); cX = vector(12);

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

\\ the three aligned marks of the board (1, d, S) over Z_p, or 0 if it is not a board.
\\ Alignment: y_i = y_0 mod p (p odd), mod 4 (p = 2).  d, S are p-adic numbers or integers.
marks(p, d, S, PREC) =
{
  my(P = vector(3), al = if(p == 2, 4, p));
  for(i = -1, 1, for(j = -1, 1,
    my(c = 1 + i*S + j*d + O(p^PREC));
    if(valuation(c, p) > 0 || !issquare(c), return(0))));
  for(i = 1, 3,
    my(x = 1 + (i - 2)*S + O(p^PREC));
    P[i] = [x, sqrt(x*(x^2 - d^2))]);
  for(i = 1, 3, if(valuation(P[i][2] - P[2][2], p) < valuation(al, p), P[i] = pneg(P[i])));
  for(i = 1, 3, if(valuation(P[i][2] - P[2][2], p) < valuation(al, p), return(0)));
  P
};
word(P, c, D2) = padd(padd(pmul(P[1], c[1], D2), pmul(P[2], c[2], D2), D2), pmul(P[3], c[3], D2), D2);

\\ ------------------------------------------------------------------ part N
enumN(p, d, S, B, lev) =
{
  my(PREC = 260, D2 = d^2, P = marks(p, d, S, PREC), s = valuation(S, p));
  if(P === 0, return);
  cN[1]++;
  my(m1 = vector(2*B + 1, k, pmul(P[1], k - B - 1, D2)), m3 = vector(2*B + 1, k, pmul(P[3], k - B - 1, D2)));
  for(b = 0, B, my(Pb = pmul(P[2], b, D2));
    for(a = -B, B, my(U = padd(m1[a + B + 1], Pb, D2));
      for(c = -B, B,
        if(a == 0 && b == 0 && c <= 0, next);
        my(R = padd(U, m3[c + B + 1], D2));
        if(#R > 1 && R[1] != 0 && padicprec(R[1], p) - valuation(R[1], p) < 30, error("p-adic precision exhausted"));
        \\ depth in the chart z = -x/y of E_D; on a board over Z_2 or Z_3 the marks have depth 0
        if(pdepth(R, p) < lev, next);
        cN[2]++;
        my(C = a + b + c, De = c - a, vD = if(De, valuation(De, p), oo));
        if(p == 3,
          if(C == 0,
            cN[3]++;
            my(want = s + 1 + valuation(b, 3));
            if(want < 3*s && want < lev - s, if(vD != want, fail(Str("N3 C=0: v(Delta)=", vD, " expected ", want, " c=", [a, b, c], " s=", s))),
               if(vD < min(3*s, lev - s), fail(Str("N3 C=0: v(Delta) too small, c=", [a, b, c])))),
            cN[4]++;
            if(vD < s, if(valuation(C, 3) != s + vD, fail(Str("N3 C!=0: v(C)=", valuation(C, 3), " expected ", s + vD, " c=", [a, b, c]))),
               if(valuation(C, 3) < min(2*s, lev), fail(Str("N3 C!=0: v(C) < 2s, c=", [a, b, c]))))),
          \\ p = 2
          if(C == 0,
            cN[5]++;
            my(want = s - 2 + valuation(b, 2));
            if(valuation(b, 2) < 2*s - 4 && want < lev - s, if(vD != want, fail(Str("N2 C=0: v(Delta)=", vD, " expected ", want, " c=", [a, b, c], " s=", s)))),
            cN[6]++;
            if(vD < s - 2, if(valuation(C, 2) != s - 1 + vD, fail(Str("N2 C!=0: v(C)=", valuation(C, 2), " expected ", s - 1 + vD, " c=", [a, b, c], " s=", s))),
               if(valuation(C, 2) < min(2*s - 3, lev), fail(Str("N2 C!=0: v(C) < 2s-3, c=", [a, b, c])))))))));
};

\\ ------------------------------------------------------------------ part X
\\ secant iteration for h(t) = 0 over Q_p, from t0, t1; returns [t, valuation reached] or 0
secant(h, t0, t1, p, target) =
{
  my(h0 = h(t0), h1 = h(t1), t2);
  if(h0 === 0 || h1 === 0, return(0));
  for(it = 1, 400,
    if(h1 == 0 || valuation(h1, p) >= target, return([t1, if(h1 == 0, oo, valuation(h1, p))]));
    if(h1 - h0 == 0, return(0));
    t2 = t1 - h1*(t1 - t0)/(h1 - h0);
    t0 = t1; h0 = h1; t1 = t2; h1 = h(t1);
    if(h1 === 0, return(0)));
  0
};

\\ solve the relation c for S (d fixed), starting near S0; then check everything
solveS(p, d, c, S0, PREC) =
{
  my(D2 = d^2, C = c[1] + c[2] + c[3], De = c[3] - c[1], Su = c[3] + c[1]);
  my(h = (S -> my(P = marks(p, d, S, PREC)); if(P === 0, 0, my(R = word(P, c, D2)); if(#R == 1, O(p^PREC), pz(R)))));
  my(s0 = valuation(S0, p), r = secant(h, S0 + O(p^PREC), S0*(1 + p^3) + O(p^PREC), p, PREC - 40));
  if(r === 0, return(0));
  my(S = r[1], s = valuation(S, p), P = marks(p, d, S, PREC));
  if(P === 0 || s != s0, return(0));
  my(y0 = P[2][2], fp = 3 - D2, R = word(P, c, D2));
  if(pdepth(R, p) < (PREC - 60)/2, fail("X relation not exact"); return(0));
  [S, s, P, y0, fp]
};

checkX(p, d, c, r) =
{
  my(S = r[1], s = r[2], P = r[3], y0 = r[4], fp = r[5], D2 = d^2);
  my(C = c[1] + c[2] + c[3], De = c[3] - c[1], Su = c[3] + c[1]);
  if(p == 2,
    if(C == 0,
      cX[7]++;
      if(valuation(c[2], 2) < 2*s - 4 && valuation(De, 2) != s - 2 + valuation(c[2], 2), fail(Str("X2 C=0 valuation, c=", c, " s=", s)));
      if(valuation(De - Su*fp*S/(4*y0^2), 2) < 3*s - 6, fail(Str("X2 C=0 congruence mod 2^(3s-6), c=", c, " s=", s))),
      cX[8]++;
      if(valuation(De, 2) < s - 2 && valuation(C, 2) != s - 1 + valuation(De, 2), fail(Str("X2 C!=0 valuation, c=", c, " s=", s))));
    return);
  if(C == 0,
    cX[if(d % p == 0, 3, 1)]++;
    if(valuation(De - Su*fp*S/(4*y0^2), p) < 3*s, fail(Str("X C=0 congruence mod p^3s, p=", p, " c=", c, " s=", s)));
    return);
  if(d % p == 0,
    cX[4]++;
    if(valuation(De, p) < s && valuation(C, p) != s + valuation(De, p), fail(Str("X cusp C!=0 valuation, p=", p, " c=", c, " s=", s)));
    return);
  cX[2]++;
  my(Q = pmul(P[2], C, D2));
  if(valuation(pz(Q) + (S/(2*y0))*(De - Su*fp*S/(4*y0^2)), p) < 3*s, fail(Str("X good C!=0 congruence mod p^3s, p=", p, " c=", c, " s=", s)));
};

{
  \\ ---- N at p = 3: s = 1, 2, level 4s (and at least 5)
  my(ds = [3, 6, 12, 15, 9, 18, 45, 63], Ss = [3, 6, 12, 15, 21, 9, 18, 36, 45]);
  for(i = 1, #ds, for(k = 1, #Ss,
    my(s = valuation(Ss[k], 3));
    enumN(3, ds[i], Ss[k], 13, max(4*s, 5))));
  \\ ---- N at p = 2: s = 3, 4, 5, level 4s - 4
  ds = [8, 24, 40, 16, 48, 80]; Ss = [8, 24, 40, 56, 16, 48, 80, 32, 96];
  for(i = 1, #ds, for(k = 1, #Ss,
    my(s = valuation(Ss[k], 2));
    enumN(2, ds[i], Ss[k], 13, 3*s)));
  print("N. boards: ", cN[1], "; vectors c in the box at the high formal level: ", cN[2]);
  print("   p = 3: C = 0: ", cN[3], " (v_3(Delta) = s + 1 + v_3(c_0));  C != 0: ", cN[4], " (v_3(C) = s + v_3(Delta))");
  print("   p = 2: C = 0: ", cN[5], " (v_2(Delta) = s - 2 + v_2(c_0));  C != 0: ", cN[6], " (v_2(C) = s - 1 + v_2(Delta))");

  \\ ---- X, good primes, C = 0: choose p | Delta, start from the predicted S
  forprime(p = 5, 43,
    for(d = 2, p - 2,
      if(kronecker(1 - d, p) != 1 || kronecker(1 + d, p) != 1 || (3 - d^2) % p == 0, next);
      for(k = 1, 2, for(a = 1, 4, for(b = -6, 6,
        \\ c = (c_-, c_0, c_+) with zero sum and Delta = b * p^k
        my(De = b*p^k, c0 = 2*a - (De % 2), cm, cp);
        if(b == 0 || b % p == 0 || (De + c0) % 2, next);
        cp = (De - c0)/2; cm = (-De - c0)/2;
        if(gcd([cm, c0, cp]) != 1 || c0 % p == 0, next);
        my(PREC = 140, y02 = 1 - d^2, S0 = 4*y02*De/(-c0*(3 - d^2)), r);
        r = solveS(p, d, [cm, c0, cp], S0 + O(p^PREC), PREC);
        if(r === 0, cX[9]++, checkX(p, d, [cm, c0, cp], r)))))));
  \\ ---- X, good primes, C != 0: P_0 of order dividing C modulo p, start from S = -2 y_0 z([C]P_0)/Delta
  forprime(p = 5, 43,
    for(d = 2, p - 2,
      if(kronecker(1 - d, p) != 1 || kronecker(1 + d, p) != 1, next);
      my(PREC = 140, D2 = d^2, P0 = [1 + O(p^PREC), sqrt(1 - D2 + O(p^PREC))], n = 0, Q = P0);
      for(k = 1, 2*p + 4, if(pdepth(Q, p) > 0, n = k; break); Q = padd(Q, P0, D2));
      if(n < 3 || n > 16, next);
      for(mu = 1, 2, forvec(e = [[-5, 5], [-5, 5]],
        my(cm = e[1], cp = e[2], c0 = mu*n - cm - cp, De = cp - cm);
        if(De % p == 0 || gcd([cm, c0, cp]) != 1 || abs(c0) > 30, next);
        my(Qc = pmul(P0, mu*n, D2), S0 = -2*P0[2]*pz(Qc)/De, r);
        if(valuation(S0, p) < 1, next);
        r = solveS(p, d, [cm, c0, cp], S0, PREC);
        if(r === 0, cX[10]++, checkX(p, d, [cm, c0, cp], r))))));
  \\ ---- X at p = 3 (cusp): C = 0 with v_3(Delta) = s + 1 + v_3(c_0); C != 0 with v_3(C) = s + v_3(Delta)
  my(d3 = [3, 6, 12, 15, 9, 18]);
  for(i = 1, #d3, forvec(e = [[-14, 14], [1, 14], [-14, 14]],
    my(c = e, C = c[1] + c[2] + c[3], De = c[3] - c[1], d = d3[i], PREC = 220, y02 = 1 - d^2, S0, r);
    if(gcd(c) != 1 || C % 2 || De == 0, next);
    if(C == 0,
      S0 = 4*y02*De/(-c[2]*(3 - d^2)),
      S0 = 2*C/De);          \\ from C z(P_0) = -Delta S/(2 y_0), z(P_0) = -1/y_0
    if(valuation(S0, 3) < 1, next);
    r = solveS(3, d, c, S0 + O(3^PREC), PREC);
    if(r === 0, cX[11]++, checkX(3, d, c, r))));
  \\ ---- X at p = 2
  my(d2 = [8, 24, 16, 40]);
  for(i = 1, #d2, forvec(e = [[-14, 14], [1, 14], [-14, 14]],
    my(c = e, C = c[1] + c[2] + c[3], De = c[3] - c[1], d = d2[i], PREC = 300, y02 = 1 - d^2, S0, r);
    if(gcd(c) != 1 || C % 2 || De == 0, next);
    if(C == 0,
      S0 = 4*y02*De/(-c[2]*(3 - d^2)),
      S0 = 2*C/De);
    if(valuation(S0, 2) < 3, next);
    r = solveS(2, d, c, S0 + O(2^PREC), PREC);
    if(r === 0, cX[12]++, checkX(2, d, c, r))));
  print("X. exact local boards with a prescribed word (relation holds to the working precision):");
  print("   good primes: C = 0: ", cX[1], " boards;  C != 0: ", cX[2], " boards   (congruences mod p^3s)");
  print("   p = 3: C = 0: ", cX[3], ";  C != 0: ", cX[4]);
  print("   p = 2: C = 0: ", cX[7], ";  C != 0: ", cX[8]);
  print("   starts that did not converge (no statement): good C=0 ", cX[9], ", good C!=0 ", cX[10], ", p=3 ", cX[11], ", p=2 ", cX[12]);
  print("failures: ", nfail);
  if(nfail, quit(1));
}
quit
