/* Referee's p-adic synthetic test of the local statements behind the denominator identity of
   squares/fibrations/UNTRIED.md §3 (B(H) = 2 * 7^eps * prod sqrt(g'_j)).
   Over Q_p (D = 1, E: y^2 = x^3 - x) build G = T + R(r) near a two-torsion point T = (e, 0) and a
   formal point H(z), then solve the signed progression for z by p-adic Newton:
     (2,3,5): x(G - 3H) - 2 x(G + 2H) + x(G) = 0      (marks P_- = G-3H, P_0 = G+2H, P_+ = G)
     (2,5,3): x(G + 3H) - 2 x(G) + x(G - 2H) = 0      (marks P_- = G+3H, P_0 = G,    P_+ = G-2H)
   so that 2P_- + 3P_0 - 5P_+ = O (resp. 2P_- - 5P_0 + 3P_+ = O) holds exactly.  With m = x(P_0),
   S = x(P_+) - x(P_0) and cells m + iS + jD, the report predicts at a good odd prime (p != 7 for
   (2,3,5)): v(z) = k, v(S) = 2k, the column j = -e has minimum cell valuation 2k and the other
   columns are units; at p = 7 for (2,3,5) with G at depth k-1: v(z) = k and column minimum 2k-2;
   at p = 7 with G far from two-torsion: v(z) = 1 and no column content. */
N = 160;
E = ellinit([-1, 0]);
F = ellformalpoint(E, 200, 't);
FX = truncate(F[1]*t^2); FY = truncate(F[2]*t^3);
fpt(z) = [subst(FX, t, z)/z^2, subst(FY, t, z)/z^3];
pts(prof, G, H) = {
  if(prof == 1,
    [ellsub(E, G, ellmul(E, H, 3)), elladd(E, G, ellmul(E, H, 2)), G],
    [elladd(E, G, ellmul(E, H, 3)), G, ellsub(E, G, ellmul(E, H, 2))])
};
prog(P) = P[1][1] - 2*P[2][1] + P[3][1];
solvez(prof, G, z0, p, k) = {
  my(z = z0, h = p^(k + 6), fz);
  for(it = 1, 60,
    fz = prog(pts(prof, G, fpt(z)));
    if(valuation(fz, p) >= 50, return(z));
    my(fh = prog(pts(prof, G, fpt(z + h))));
    z = z - fz*h/(fh - fz));
  error("Newton did not converge");
};
/* returns [label, p, where, v(z), v(B(H)), v(S), local column contents v(gcd(m + jD, S)), j = -1,0,1] */
report(prof, p, e, depthG, Ggen) = {
  my(G, Y, Q, c1, c2, z0, z, H, P, m, S, g);
  if(Ggen == 0, G = elladd(E, [e, 0], fpt(p^depthG*(1 + p) + O(p^N))), G = Ggen);
  Y = G[2]; Q = 3*G[1]^2 - 1;
  if(prof == 1, c1 = -14; c2 = 1, c1 = 2; c2 = 13);
  z0 = -c1*Y/(c2*Q);
  z = solvez(prof, G, z0, p, valuation(z0, p));
  H = fpt(z); P = pts(prof, G, H);
  m = P[2][1]; S = P[3][1] - P[2][1];
  if(valuation(P[1][1] - (m - S), p) < 40, error("progression not satisfied"));
  g = vector(3, jj, min(valuation(m + (jj-2), p), valuation(S, p)));
  [if(prof == 1, "(2,3,5)", "(2,5,3)"), p, if(Ggen == 0, Str("T=(", e, ",0)"), "G generic"),
   valuation(z, p), -valuation(H[1], p)/2, valuation(S, p), g]
};
{
  ok = 1; ncases = 0;
  print("[profile, p, base point, v(z), v(B(H)), v(S), column contents v(gcd(m+jD,S)) for j=-1,0,1]");
  \\ good primes: 2 v(B(H)) = content of the column j = -e, other columns 0
  foreach([11, 13, 17, 5], p,
    foreach([1, 2], prof,
      foreach([0, 1, -1], e,
        foreach([1, 2, 3], k,
          \\ at p = 13 the (2,5,3) balance 2Yz ~ 13Qz^2 puts G one level deeper than H;
          \\ the deepest such case exceeds the working precision of this Newton step and is skipped
          if(prof == 2 && p == 13 && k == 3, next);
          ncases++;
          my(r = report(prof, p, e, if(prof == 2 && p == 13, k + 1, k), 0));
          if(r[7] != vector(3, j, if(j - 2 == -e, 2*r[5], 0)) || r[5] < 1, ok = 0; print(r, "  MISMATCH"))))));
  print("good primes 5, 11, 13, 17: 2 v(B(H)) equals the column content, other columns 0, in all ", ncases, " cases: ", ok);
  foreach([11, 13], p, foreach([1, 2], prof, print(report(prof, p, 1, if(prof == 2 && p == 13, 3, 2), 0))));
  \\ p = 7, (2,3,5): G at depth k-1 near T gives v(B(H)) = k and column content 2k - 2 (extra factor 7)
  foreach([0, 1, -1], e,
    foreach([2, 3], k,
      my(r = report(1, 7, e, k - 1, 0));
      print(r);
      if(r[5] != k || r[7] != vector(3, j, if(j - 2 == -e, 2*k - 2, 0)), ok = 0; print("  MISMATCH"))));
  \\ p = 7, (2,3,5): G far from two-torsion gives v(B(H)) = 1 and no column content
  my(r = report(1, 7, 0, 0, [4 + O(7^N), sqrt(60 + O(7^N))]));
  print(r);
  if(r[5] != 1 || r[7] != [0, 0, 0], ok = 0; print("  MISMATCH"));
  \\ p = 7, (2,5,3): an ordinary good prime
  foreach([0, 1, -1], e, my(r = report(2, 7, e, 1, 0)); print(r);
    if(r[7] != vector(3, j, if(j - 2 == -e, 2*r[5], 0)), ok = 0; print("  MISMATCH")));
  print(if(ok, "ALL PASS", "FAILED"));
}
quit;
