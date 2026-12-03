\\ Exact Riemann-Hurwitz for the crossing shape curves of PART2 section 2.
\\ Independent of the author's hand computations and of Singular's normalization.
\\
\\ Each branch gives a map from its shape curve to the line of the shared invariant
\\ z = x^3/(64 D) (x_a = 4bc, D = (a^3-b^3-c^3)^2 - 4b^3c^3).  For a rational shape
\\ curve this is a rational function N/M of the shape parameter.  For F (shape curve
\\ w^3 = (1-r+r^2)^2 over the r-line) the map factors through the r-line.
\\ For a crossing pair X, Y the normalised fibre product has, over a point z0 where X
\\ has a point of index e and Y a point of index f, exactly gcd(e,f) points of index
\\ lcm(e,f).  Hence, if the fibre product is irreducible,
\\    2g - 2 = -2 deg(X) deg(Y) + sum_{z0} sum_{P in X(z0), Q in Y(z0)} (e_P f_Q - gcd(e_P, f_Q)).
\\ If it is reducible the right side is sum over components of (2 g_i - 2).
\\ Ramification partitions are computed exactly over Q(z0) by squarefree decomposition.
\\ Run: gp -q part2_fibre_genus.gp

\\ ---------- invariants
inv(a, b, c, slot) = {
  my(D = (a^3 - b^3 - c^3)^2 - 4*b^3*c^3, pr = [b*c, a*c, a*b][slot]);
  pr^3 / D;
}
\\ F: c^3 = (1 - r + r^2)^2 enters only through c^3
invF(slot) = {
  my(a = x, b = 1 - x, c3 = (1 - x + x^2)^2, D, pr3);
  D = (a^3 - b^3 - c3)^2 - 4*b^3*c3;
  pr3 = [b^3*c3, a^3*c3, a^3*b^3][slot];
  pr3 / D;
}
branch(name, slot) = {
  my(t = x);
  if (name == "A", return(inv(t, 1 - t, 1 - t + t^2, slot)));
  if (name == "B", return(inv(t^3 + 2, 3*t, t^3 - 1, slot)));
  if (name == "C", return(inv(t + 1, t, 1, slot)));
  if (name == "D", return(inv(2*t - 1, 1 - t^2, t^2 - t + 1, slot)));
  if (name == "E", return(inv(t^3 + 1, 2*t, t^3 - 1, slot)));
  if (name == "F", return(invF(slot)));
  error("branch");
}

\\ ---------- squarefree multiplicity pattern of a polynomial in x over Q(z0)
\\ returns a vector of [multiplicity, number of distinct roots]
sqf_pattern(P) = {
  my(res = List(), k = 1, g, w, y1, z1);
  if (poldegree(P, x) <= 0, return([]));
  g = gcd(P, deriv(P, x));
  w = P / g;               \\ product of distinct roots
  while (poldegree(w, x) > 0,
    y1 = gcd(w, g);
    z1 = w / y1;            \\ roots of multiplicity exactly k
    if (poldegree(z1, x) > 0, listput(res, [k, poldegree(z1, x)]));
    w = y1; g = g / y1; k++);
  Vec(res);
}

\\ partition of the rational map f = N/M (degree m) over z0 (z0 = "inf" or a POLMOD/rational)
partition(f, z0) = {
  my(N = numerator(f), M = denominator(f), m = max(poldegree(N, x), poldegree(M, x)), P, pat, s);
  P = if (z0 === "inf", M, N - z0 * M);
  pat = sqf_pattern(P);
  s = sum(i = 1, #pat, pat[i][1] * pat[i][2]);
  if (s < m, pat = concat(pat, [[m - s, 1]]));   \\ the point x = infinity
  pat;
}

\\ F: partition of the composite (cubic cover w^3 = (1-r+r^2)^2) -> r -> z
partitionF(f, z0) = {
  my(N = numerator(f), M = denominator(f), m = max(poldegree(N, x), poldegree(M, x)), P,
     out = List(), q = x^2 - x + 1, g, rest, pat, s, sinf);
  P = if (z0 === "inf", M, N - z0 * M);
  \\ split off roots of q (branch points of the cube root)
  g = gcd(P, q^m);
  if (poldegree(g, x) > 0,
    pat = sqf_pattern(g);
    for (i = 1, #pat, listput(out, [3*pat[i][1], pat[i][2]])));
  rest = P / g;
  pat = sqf_pattern(rest);
  for (i = 1, #pat, listput(out, [pat[i][1], 3*pat[i][2]]));
  s = poldegree(P, x);
  if (s < m, listput(out, [3*(m - s), 1]));      \\ r = infinity is a branch point (order -4)
  Vec(out);
}

degF(f) = 3 * max(poldegree(numerator(f), x), poldegree(denominator(f), x));
degR(f) = max(poldegree(numerator(f), x), poldegree(denominator(f), x));

\\ critical values: factors of the discriminant, the value at infinity, and infinity
crit(f, isF) = {
  my(N = numerator(f), M = denominator(f), L = List(), h, c);
  h = poldisc(N - z * M, x);
  if (isF, h = h * polresultant(N - z*M, x^2 - x + 1, x));
  h = factor(h)[, 1];
  for (i = 1, #h, if (poldegree(h[i], z) > 0, listput(L, h[i])));
  if (poldegree(N, x) == poldegree(M, x), listput(L, z - pollead(N, x) / pollead(M, x)));
  if (poldegree(N, x) < poldegree(M, x), listput(L, z));
  Vec(L);
}

pair_genus(X, sx, Y, sy) = {
  my(fx = branch(X, sx), fy = branch(Y, sy), Fx = (X == "F"), Fy = (Y == "F"),
     m, n, total, hs, seen = List(), h, K, z0, a, b, contrib, dh, lst);
  m = if (Fx, degF(fx), degR(fx)); n = if (Fy, degF(fy), degR(fy));
  total = -2 * m * n;
  hs = concat(crit(fx, Fx), crit(fy, Fy));
  \\ distinct irreducible factors
  lst = List();
  for (i = 1, #hs, h = hs[i] / pollead(hs[i], z);
    if (!setsearch(Set(Vec(lst)), h), listput(lst, h)));
  lst = Vec(lst);
  for (i = 1, #lst + 1,
    if (i <= #lst,
      h = lst[i]; dh = poldegree(h, z);
      z0 = if (dh == 1, -polcoef(h, 0, z), Mod(z, h)),
      z0 = "inf"; dh = 1);
    a = if (Fx, partitionF(fx, z0), partition(fx, z0));
    b = if (Fy, partitionF(fy, z0), partition(fy, z0));
    contrib = sum(j = 1, #a, sum(k = 1, #b, a[j][2] * b[k][2] * (a[j][1]*b[k][1] - gcd(a[j][1], b[k][1]))));
    total += dh * contrib);
  [m, n, total/2 + 1];
}

\\ ---------- sign split for E/E and E/F: both discriminants are squares, so
\\ v = (ordinate)/(4 sqrt D) is a rational function on each shape and the fibre product
\\ over z splits into v_X = v_Y and v_X = -v_Y.
ordv(name, slot) = {
  my(a, b, c3, D, s, y);
  if (name == "E", a = x^3 + 1; b = 2*x; c3 = (x^3 - 1)^3);
  if (name == "F", a = x; b = 1 - x; c3 = (1 - x + x^2)^2);
  D = (a^3 - b^3 - c3)^2 - 4*b^3*c3;
  if (!issquare(D, &s), error("D not a square"));
  y = [a^3 - b^3 - c3, b^3 - a^3 - c3, c3 - a^3 - b^3][slot];
  y / s;
}
pair_genus_signed(X, sx, Y, sy, eps) = {
  my(fx = ordv(X, sx), fy = eps * ordv(Y, sy), Fx = (X == "F"), Fy = (Y == "F"),
     m, n, total, hs, h, z0, a, b, contrib, dh, lst);
  m = if (Fx, degF(fx), degR(fx)); n = if (Fy, degF(fy), degR(fy));
  total = -2 * m * n;
  hs = concat(crit(fx, Fx), crit(fy, Fy));
  lst = List();
  for (i = 1, #hs, h = hs[i] / pollead(hs[i], z);
    if (!setsearch(Set(Vec(lst)), h), listput(lst, h)));
  lst = Vec(lst);
  for (i = 1, #lst + 1,
    if (i <= #lst,
      h = lst[i]; dh = poldegree(h, z);
      z0 = if (dh == 1, -polcoef(h, 0, z), Mod(z, h)),
      z0 = "inf"; dh = 1);
    a = if (Fx, partitionF(fx, z0), partition(fx, z0));
    b = if (Fy, partitionF(fy, z0), partition(fy, z0));
    contrib = sum(j = 1, #a, sum(k = 1, #b, a[j][2] * b[k][2] * (a[j][1]*b[k][1] - gcd(a[j][1], b[k][1]))));
    total += dh * contrib);
  total/2 + 1;
}
{
  my(L = [["E","b","E","c"], ["E","a","F","c"], ["E","b","F","a"], ["E","c","F","a"]], S = Vec("abc"), sl, gp, gm);
  for (i = 1, #L,
    sl = vector(2, j, select(k -> S[k] == L[i][2*j], [1,2,3])[1]);
    gp = pair_genus_signed(L[i][1], sl[1], L[i][3], sl[2], 1);
    gm = pair_genus_signed(L[i][1], sl[1], L[i][3], sl[2], -1);
    printf("%s_%s / %s_%s split by the sign of v: genera %d and %d\n", L[i][1], L[i][2], L[i][3], L[i][4], gp, gm));
}
{
  my(L = [["A","c","B","a"], ["A","a","B","a"], ["A","a","B","b"], ["A","a","B","c"],
          ["A","c","B","b"], ["A","c","B","c"], ["B","b","B","c"],
          ["C","a","D","c"], ["C","b","D","a"], ["C","a","E","a"], ["C","b","E","b"],
          ["C","b","E","c"], ["C","a","F","c"], ["C","b","F","a"], ["D","a","E","b"],
          ["D","a","E","c"], ["D","c","E","a"], ["D","a","F","a"], ["D","c","F","c"],
          ["E","b","E","c"], ["E","a","F","c"], ["E","b","F","a"], ["E","c","F","a"]],
     S = Vec("abc"), r, sl);
  for (i = 1, #L,
    sl = vector(2, j, select(k -> S[k] == L[i][2*j], [1,2,3])[1]);
    r = pair_genus(L[i][1], sl[1], L[i][3], sl[2]);
    printf("%s_%s / %s_%s: degrees %d, %d; genus if irreducible (else sum over components of g_i - 1, plus 1) = %d\n",
           L[i][1], L[i][2], L[i][3], L[i][4], r[1], r[2], r[3]));
}
quit;
