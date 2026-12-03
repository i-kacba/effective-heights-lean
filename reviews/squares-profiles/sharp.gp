\\ Referee: the "sharp local comparisons" of REPORT §2, solved numerically.
\\ Shared p >= 5: D = p, m = 1, word (1, -(p+2), p+1); 2-adic: D = 8, m = 1, word (1,-6,5).
\\ Solve the exact relation for S by p-adic Newton and report v_p(S), v_p(Delta) and
\\ whether all nine cells 1 + iS + jD are squares in Q_p.
W = 100;
\\ ordinates: sqrt in gp returns the root with a fixed normalisation; try all sign patterns
relz_signed(p, S, D, w, sg) = {
  my(Dp = D + O(p^W), E = ellinit([0,0,0,-Dp^2,0]), Q = [0]);
  for (k = 1, 3,
    my(i = k - 2, x = 1 + i*S, Y = sg[k]*sqrt(x*(x^2 - Dp^2)));
    Q = elladd(E, Q, ellmul(E, [x, Y], w[k])));
  if (Q == [0], return(O(p^W)));
  if (valuation(Q[2], p) >= W - 30, return(1));   \\ a 2-torsion sum: not a solution
  -Q[1]/Q[2];
}
solveS(p, D, w, sg, S0) = {
  my(S = S0, h = p^20, f, g);
  for (it = 1, 60,
    \\ C = 0, so S = 0 is a trivial root; divide it out
    f = relz_signed(p, S + O(p^W), D, w, sg) / S;
    if (valuation(f, p) >= 25, return(S));
    g = (relz_signed(p, S + h + O(p^W), D, w, sg)/(S + h) - f)/h;
    if (valuation(g, p) > 0, return(0));      \\ not a simple root from this start
    S = truncate(S + O(p^W) - f/g);
    if (valuation(S, p) < if(p == 2, 3, 1), return(0)));   \\ left the admissible disc
  0;
}
try(p, D, w) = {
  my(found = 0);
  forvec(sg = vector(3, k, [-1, 1]),
    for (u = 1, if(p == 2, 1, p - 1),
      my(S0 = if(p == 2, 8*u, p*u), S = solveS(p, D, w, sg, S0));
      if (S && !found,
        my(sq = 1);
        for (i = -1, 1, for (j = -1, 1, sq = sq && issquare(1 + i*S + j*D + O(p^W))));
        printf("p=%d D=%d word %s: S found with v_p(S)=%d, v_p(Delta)=%d, nine cells squares: %d\n",
               p, D, w, valuation(S, p), valuation(w[3] - w[1], p), sq);
        found = 1)));
  if (!found, printf("p=%d: no simple solution found\n", p));
}
forprime(p = 5, 31, try(p, p, [1, -(p+2), p+1]));
try(2, 8, [1, -6, 5]);
quit;
