\\ Referee: construct the designated-prime families of REPORT §5 numerically.
\\ For a certificate [p, d, y, a', b', c'] put m = 1, S = p^k and solve
\\   a' P_- + b' P_0 + c' P_+ = O  on  E_D : Y^2 = X^3 - D^2 X,  P_i = (1 + i S, Y_i),
\\ for D near d by p-adic Newton (ordinates on the branch Y_i = y mod p).
\\ Checks: the relation holds to high p-adic precision, all nine cells 1+iS+jD are
\\ nonzero squares in Q_p, D is a unit, and (D(S1)-D(S2))/(S1-S2) = D Delta/C mod p.
\\ Usage: gp -q sample.gp family.gp < /dev/null   (sample.gp defines SAMPLE)

W = 100;

relz(p, S, D, y, w) = {
  my(E = ellinit([0,0,0,-D^2,0]), Q = [0]);
  for (k = 1, 3,
    my(i = k - 2, x = 1 + i*S, Y = sqrt(x*(x^2 - D^2)));
    if (valuation(Y - y, p) < 1, Y = -Y);
    if (valuation(Y - y, p) < 1, error("ordinate branch"));
    Q = elladd(E, Q, ellmul(E, [x, Y], w[k])));
  if (Q == [0], return(O(p^W)));
  -Q[1]/Q[2];
}

\\ Newton in D with a difference-quotient slope (step p^20 at precision p^100).
\\ Each iterate is truncated to an integer (an exact candidate), so no precision
\\ is lost between steps. The report asserts that the D-derivative of the
\\ relation parameter is a unit at the residue d; that is checked at every step.
TARGET = 30;
solveD(p, d, y, w, S) = {
  my(D = d, h = p^20, f, g);
  for (it = 1, 40,
    f = relz(p, S, D + O(p^W), y, w);
    if (valuation(f, p) >= TARGET, return(D + O(p^W)));
    g = (relz(p, S, D + h + O(p^W), y, w) - f) / h;
    if (valuation(g, p) != 0, error("derivative not a unit"));
    D = truncate(D + O(p^W) - f/g));
  error("no convergence");
}

{
  my(nok = 0, minv = oo);
  for (t = 1, #SAMPLE,
    my(c = SAMPLE[t], p = c[1], d = c[2], y = c[3], w = c[4..6]);
    my(C = vecsum(w), Dl = w[3] - w[1]);
    my(S1 = p^2 + O(p^W), S2 = p^3 + O(p^W));
    my(D1 = solveD(p, d, y, w, S1), D2 = solveD(p, d, y, w, S2));
    my(v1 = valuation(relz(p, S1, D1, y, w), p), v2 = valuation(relz(p, S2, D2, y, w), p));
    minv = min(minv, min(v1, v2));
    my(sq = 1);
    for (i = -1, 1, for (j = -1, 1,
      sq = sq && issquare(1 + i*S1 + j*D1) && valuation(1 + i*S1 + j*D1, p) == 0
              && issquare(1 + i*S2 + j*D2) && valuation(1 + i*S2 + j*D2, p) == 0));
    my(slope = (D1 - D2)/(S1 - S2), pred = D2*Dl/C);
    my(ok = sq && valuation(D1, p) == 0 && valuation(slope - pred, p) >= 1
            && (D1 - d) % p == 0 && C % p != 0);
    if (ok, nok++, print("FAIL ", c, " v=", [v1, v2], " sq=", sq, " slope ok=", valuation(slope - pred, p)));
  );
  printf("family.gp: %d of %d sampled certificates give exact p-adic families (S = p^2, p^3);\n", nok, #SAMPLE);
  printf("           relation parameter valuation at least %d (precision %d)\n", minv, W);
}
quit;
