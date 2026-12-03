\\ Referee check of PART4.md section 1 (uniform multipliers at small and bad primes). Own code.
\\   U1  the normalised model E1: Y^2 = X^3 + 1 has invariant differential (sum c_k z^(6k)) dz with
\\       integral c_k (z = -X/Y), so its formal logarithm has only the denominators 6k+1;
\\   U2  random Q_p-points P on y^2 = x^3 + B, for every valuation v_p(B) = 0..5 and several unit
\\       classes, p in {2, 3, 5, 7, 11, 13}: the multiple [m_p]P of the report's table is computed with
\\       PARI's p-adic group law, and its depth on E1, e = (-v_p(x^3/B))^+/6, is compared with the claims:
\\       p = 2: m = 12, e >= 4/3;  p = 3: m = 36, e >= 3/2;  p = 5 (and bad p >= 11): m = 6, e >= 1/6
\\       (e >= 1 at good 5);  p = 7 good: m = #E(F_7), e >= 1;  p = 7 bad: m = 42, e >= 1/3.
\\       Q_p-points include all rational points, so this tests a stronger statement.
\\ Run from the repository root:  nice -n 19 gp -fq reviews/rank2-uniform/part4_multipliers.gp < /dev/null

default(parisizemax, 5*10^8);

\\ ---------- U1 ----------
{
  my(E1 = ellinit([0,0,0,0,1]), w = ellformaldifferential(E1, 60, 'z)[1], bad = 0, c);
  for(k = 0, 58, c = polcoeff(truncate(w), k, 'z);
    if(k % 6 && c != 0, bad++);
    if(k % 6 == 0 && denominator(c) != 1, bad++));
  printf("U1 invariant differential of E1 through z^58: %s\n",
         if(bad, "FAIL", "only powers z^(6k), integral coefficients"));
}

\\ ---------- U2 ----------
dep1(P, B, p) = if(P == [0], oo, max(0, -valuation(P[1]^3/B, p))/6);
{
  setrand(4);
  my(N = 220, report = List());
  foreach([2, 3, 5, 7, 11, 13], p,
    for(k = 0, 5,
      if(p >= 11 && k == 0, next);           \\ good primes >= 11 are not in the set E
      my(mins = oo, cnt = 0, m, need, units = if(p == 2, [1,3,5,7], if(p == 3, [1,2,4,5,7,8], vector(p-1, i, i))));
      foreach(units, u0,
        my(B = p^k*(u0 + p^(if(p <= 3, 3, 1))*random(10^5)) + O(p^N));
        m = if(p == 2, 12, if(p == 3, 36, if(p == 7, if(k == 0, ellcard(ellinit([0,0,0,0,Mod(truncate(B), 7)])), 42), 6)));
        need = if(p == 2, 4/3, if(p == 3, 3/2, if(p == 7, if(k == 0, 1, 1/3), if(p == 5 && k == 0, 1, 1/6))));
        my(E = ellinit([0,0,0,0,B]));
        for(trial = 1, 60,
          my(x = p^(random(9) - 4)*(1 + random(10^6)) + O(p^N), w2 = x^3 + B);
          if(w2 == 0 || !issquare(w2), next);
          my(P = [x, sqrt(w2)], R = ellmul(E, P, m), e = dep1(R, B, p));
          cnt++; mins = min(mins, e)));
      listput(report, [p, k, m, cnt, mins, need]);
      if(mins < need, printf("U2 FAIL p=%d v(B)=%d: min depth %s < %s\n", p, k, mins, need))));
  printf("U2 [p, v_p(B), multiplier (last), points, min depth of [m]P on E1, claimed lower bound]:\n");
  foreach(report, r, printf("   %s\n", r));
}
