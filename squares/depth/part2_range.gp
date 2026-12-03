\\ The secant parameters to fifth order, and the exact range of "depth of [C]P_0 = s + v(Delta)".
\\ (squares/depth/REPORT.md, section 1.2, as corrected; squares/depth/PART2.md, section 0.)
\\
\\ For a board over Z_p with m = 1, unit central ordinate, s = v_p(S), f' = 3 m^2 - D^2:
\\     z(T_+) - z(T_-) = S/y0 + c3 S^3                      mod p^(5s),   c3 = f'^2/(8 y0^5) - m/(2 y0^3)
\\     z(T_+) + z(T_-) = -f' S^2/(4 y0^3) + q4 S^4          mod p^(5s),   q4 = -1/(8 y0^3) + 9 m f'/(16 y0^5) - 5 f'^3/(64 y0^7)
\\ hence for all integers c_-, c_+ (Delta = c_+ - c_-, Sigma = c_+ + c_-)
\\     z([c_-]T_- + [c_+]T_+) = (Delta/2)(S/y0 + c3 S^3) + (Sigma/2)(-f' S^2/(4 y0^3) + q4 S^4)   mod p^(5s).
\\
\\ Part 1 checks these three congruences on boards over Z_p, including boards with p | f'.
\\ Part 2 reconstructs the referee's two examples with the referee's data (p = 59, s = 1, v(f') = 5):
\\ v(Delta) = 4 and Delta = 0, each with an EXACT relation and depth of [C]P_0 equal to 4, where the
\\ first version of the report predicted 5 and 7: the quartic term q4 S^4 is a unit times p^4.
\\
\\ Run from the repository root:   gp -q squares/depth/part2_range.gp < /dev/null

default(parisizemax, 1000000000);
nfail = 0; cnt = vector(4);
fail(msg) = { nfail++; if(nfail < 30, print("FAIL ", msg)); };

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
pz(R) = if(#R == 1, 0, -R[1]/R[2]);
geq(x, p, n) = (x == 0) || (valuation(x, p) >= n);

\\ aligned marks of the board (1, d, S); 0 if the three abscissae do not carry points
marks(p, d, S, PREC) =
{
  my(P = vector(3));
  for(i = 1, 3,
    my(x = 1 + (i - 2)*S + O(p^PREC), f = x*(x^2 - d^2));
    if(valuation(f, p) > 0 || !issquare(f), return(0));
    P[i] = [x, sqrt(f)]);
  for(i = 1, 3, if(valuation(P[i][2] - P[2][2], p) < 1, P[i] = pneg(P[i])));
  P
};
nine(p, d, S, PREC) = { for(i = -1, 1, for(j = -1, 1, my(c = 1 + i*S + j*d + O(p^PREC)); if(valuation(c, p) > 0 || !issquare(c), return(0)))); 1 };

formula(S, y0, fp, De, Su) =
{
  my(c3 = fp^2/(8*y0^5) - 1/(2*y0^3), q4 = -1/(8*y0^3) + 9*fp/(16*y0^5) - 5*fp^3/(64*y0^7));
  (De/2)*(S/y0 + c3*S^3) + (Su/2)*(-fp*S^2/(4*y0^3) + q4*S^4)
};

check(p, d, S) =
{
  my(PREC = 200, D2 = d^2, P = marks(p, d, S, PREC), s = valuation(S, p));
  if(P === 0, return);
  my(y0 = P[2][2], fp = 3 - D2, T = vector(3, i, padd(P[i], pneg(P[2]), D2)), zm = pz(T[1]), zp = pz(T[3]));
  cnt[1]++;
  if(!geq(zp - zm - formula(S, y0, fp, 2, 0), p, 5*s), fail(Str("difference, p=", p, " d=", d, " S=", S)));
  if(!geq(zp + zm - formula(S, y0, fp, 0, 2), p, 5*s), fail(Str("sum, p=", p, " d=", d, " S=", S)));
  for(a = -5, 5, for(b = -5, 5,
    if(a == 0 && b == 0, next);
    my(R = padd(pmul(T[1], a, D2), pmul(T[3], b, D2), D2));
    cnt[2]++;
    if(!geq(pz(R) - formula(S, y0, fp, b - a, a + b), p, 5*s), fail(Str("combination, p=", p, " d=", d, " S=", S, " c=", [a, b])))));
};

secant(h, t0, t1, p, target) =
{
  my(h0 = h(t0), h1 = h(t1), t2);
  for(it = 1, 400,
    if(h1 == 0 || valuation(h1, p) >= target, return(t1));
    if(h1 - h0 == 0, return(0));
    t2 = t1 - h1*(t1 - t0)/(h1 - h0);
    t0 = t1; h0 = h1; t1 = t2; h1 = h(t1));
  0
};

{
  \\ ---- part 1: generic boards, and boards with p | f' = 3 - d^2
  forprime(p = 5, 61,
    for(k = 1, 2, for(u = 1, 2,
      for(d = 2, p - 2, check(p, d, u*p^k));
      \\ d with d^2 = 3 mod p^3, when 3 is a square
      if(kronecker(3, p) == 1,
        my(r = truncate(sqrt(3 + O(p^3))));
        check(p, r, u*p^k); check(p, r + p^2, u*p^k); check(p, p^3 - r, u*p^k)))));
  print("part 1: boards over Z_p: ", cnt[1], "; sum, difference and ", cnt[2], " combinations agree with the fifth-order formula modulo p^(5s)");

  \\ ---- part 2: the referee's two examples (reviews/squares-depth/REVIEW.md): p = 59, m = 1,
  \\ D = 153732358, v(f') = 5, C = 54*15*59^3, words (1, C - 2 - 59^4, 1 + 59^4) and (1, C - 2, 1); S = 59 u, u = 1 mod 59
  my(p = 59, PREC = 260, d = 153732358, D2 = d^2, fp = 3 - D2, C = 54*15*59^3);
  my(P0 = [1 + O(p^PREC), sqrt(1 - D2 + O(p^PREC))], n = 0, Q = P0);
  for(k = 1, 200, if(#Q == 1 || valuation(Q[1], p) < 0, n = k; break); Q = padd(Q, P0, D2));
  print("part 2: p = 59, D = ", d, ", v(f') = ", valuation(fp, p), ", order of the central mark modulo p: ", n, ", depth of [C]P_0: ", -valuation(pmul(P0, C, D2)[1], p)/2);
  my(found = 0, words = [[1, C - 2 - p^4, 1 + p^4], [1, C - 2, 1]]);
  for(w = 1, 2,
    my(c = words[w], De = c[3] - c[1], Su = c[3] + c[1], ok = 0);
    my(h = (S -> my(M = marks(p, d, S, PREC)); if(M === 0, 1 + O(p), pz(padd(padd(pmul(M[1], c[1], D2), pmul(M[2], c[2], D2), D2), pmul(M[3], c[3], D2), D2)))));
    \\ the root is simple in u modulo 59: scan the residues u and refine each by the secant iteration
    for(u = 1, p - 1, if(ok, break);
      my(S0 = u*p + O(p^PREC));
      if(valuation(h(S0), p) < 5, next);
      my(S = secant(h, S0, S0 + p^2, p, PREC - 60));
      if(S === 0 || valuation(S, p) != 1, next);
      my(M = marks(p, d, S, PREC));
      if(M === 0, next);
      my(R = padd(padd(pmul(M[1], c[1], D2), pmul(M[2], c[2], D2), D2), pmul(M[3], c[3], D2), D2));
      if(#R > 1 && -valuation(R[1], p)/2 < 80, next);
      my(zz = pz(pmul(M[2], C, D2)), y0 = M[2][2], want = -formula(S, y0, fp, De, Su));
      ok = 1; found++; cnt[3]++;
      print("        word (1, C - 2", if(w == 1, " - 59^4, 1 + 59^4)", ", 1)"), ": exact local relation at S = 59 u, u = ", u, " mod 59; nine cells squares: ", nine(p, d, S, PREC), "; gcd of the word: ", gcd(c));
      print("          v(Delta) = ", if(De, valuation(De, p), "oo"), ", v(Sigma) = ", valuation(Su, p), ";  depth of [C]P_0 = ", valuation(zz, p),
            ";  s + v(Delta) = ", if(De, 1 + valuation(De, p), "oo"), ";  2s + v(Sigma f') = ", 2 + valuation(Su*fp, p),
            ";  first version of the report predicted ", if(De, 5, 7));
      if(valuation(zz, p) != 4, fail("example: depth is not 4"));
      if(!geq(zz - want, p, 5), fail("example: fifth-order formula"));
      \\ the corrected range v(Delta) <= v(Sigma) + min(s + v(f'), 3s) = 3 is violated in both, as it must be
      if(De && valuation(De, p) <= valuation(Su, p) + min(1 + valuation(fp, p), 3), fail("example lies inside the corrected range")));
    if(!ok, fail(Str("example ", w, " not reconstructed"))));
  found = (found == 2);
  if(!found, fail("example not reconstructed"));
  print("failures: ", nfail);
  if(nfail, quit(1));
}
quit
