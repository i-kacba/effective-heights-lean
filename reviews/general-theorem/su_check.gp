\\ Checks for the referee report on general/theorem/SINGLE-UNION.md (commit 362d595).
\\ Run: nice -n 19 gp -q -s 64M su_check.gp
\\ 1. disc(t^6-d) = 6^6 d^5, so every subfield K of Q(d^(1/6)) has normalized log discriminant
\\    log|D_K|/[K:Q] <= (6 log 6 + 5 log|d|)/6 <= 6 log 6 + 5 log|d| (the file's bound, with F = Q).
\\ 2. The floor max(0.074, x/36-0.265) >= (1+x)/200 for all x >= 0 (exact rational endpoints).
\\ 3. The two packet identities behind the twist to E_0 and the fifteen elliptic curves of S.
ok = 1;
chk(c, msg) = if(!c, ok = 0; print("FAIL: ", msg));

print("== 1. Discriminant bound over the sextic fields ==");
{
  chk(poldisc('t^6 - 'd, 't) == 6^6*'d^5, "poldisc");
  worst = 0; cnt = 0;
  forstep(d = -60, 60, 1,
    if(d == 0, next);
    fa = factor(abs(d)); if(#fa~ && vecmax(fa[,2]) >= 6, next);   \\ keep sixth-power-free d
    P = factor('t^6 - d)[1,1];            \\ minimal polynomial of one sixth root over Q
    if(poldegree(P) == 1 || abs(d) == 1, next);
    bound = (6*log(6) + 5*log(abs(d)))/6;
    S = nfsubfields(P);
    for(k = 1, #S,
      g = S[k][1]; n = poldegree(g);
      if(n == 1, next);
      v = log(abs(nfdisc(g)))/n; cnt++;
      worst = max(worst, v/bound);
      chk(v <= bound + 1e-30, Str("subfield bound fails at d=", d, " g=", g))));
  printf("checked %d subfields of Q(d^(1/6)), |d| <= 60 sixth-power-free; max ratio to (6log6+5log|d|)/6 = %.4f\n", cnt, worst);
}

print("== 2. Rational floor versus (1+x)/200 ==");
{
  \\ below the crossover x* = 36(0.074+0.265) the floor is 0.074 >= (1+x)/200 iff x <= 13.8;
  \\ above it x/36 - 0.265 - (1+x)/200 is increasing, so check at x*.
  xs = 36*(74/1000 + 265/1000);
  chk(xs <= 138/10, "crossover below 13.8");
  chk(xs/36 - 265/1000 - (1+xs)/200 >= 0, "floor at crossover");
  chk(1/36 - 1/200 > 0, "slope");
  printf("crossover x* = %s; margin at x*: %.5f; ratio bound 200C uses M_d >= (1+log|d|)/200\n", xs, xs/36 - 0.265 - (1 + xs)/200);
}

print("== 3. Packet identities ==");
{
  \\ twist: y_i = th^3 Y_i, x_i = th^2 X_i, th^6 = d
  e2 = 'y1*'y2 + 'y1*'y3 + 'y2*'y3;
  E2 = subst(subst(subst(e2, 'y1, 'th^3*'Y1), 'y2, 'th^3*'Y2), 'y3, 'th^3*'Y3);
  chk(E2 == 'th^6*('Y1*'Y2 + 'Y1*'Y3 + 'Y2*'Y3), "e2 scales by th^6");
  chk(('th^3*'Y)^2 - ('th^2*'X)^3 - 16*'th^6 == 'th^6*('Y^2 - 'X^3 - 16), "curve scales by th^6");
  \\ coordinate curves: P1 = (0,4), P2 = (0,-4), P3 free
  chk(4*(-4) + 4*'Y3 + (-4)*'Y3 == -16, "coordinate curve lies on S");
  \\ graphs P2 = -[w]^j P1: Y2 = -Y1, so as Y3 -> oo the closure needs Y1 + Y2 = 0; the leading
  \\ coefficient of Y3 in e2 + 16 is Y1 + Y2, which vanishes identically on these graphs.
  f = 'Y1*'Y2 + 'Y3*('Y1 + 'Y2) + 16;
  chk(polcoef(subst(f, 'Y2, -'Y1), 1, 'Y3) == 0, "graphs: Y3-coefficient vanishes");
}
print(if(ok, "PASS", "FAIL"));
quit;
