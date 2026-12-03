\\ Referee check: ranks, torsion and saturation of y^2 = x^3 - n^2 x for squarefree n <= 1000.
\\ Own script (PARI/GP 2.17), independent of bases.gp / check_table.py.
\\ Heights: hhat = ellheight/2 (the report's normalisation, ~ h(x)/2).
\\ Output: one line per n, then a summary.  Tunnell (necessary direction) closes rank 0 when
\\ ellrank leaves an interval [0, R].
default(nbthreads, 1); default(realprecision, 38);

tunnell(n) = {
  my(t, a, A = 0, B = 0);
  if (n % 2, t = n; a = 2, t = n/2; a = 4);
  for (x = -sqrtint(t\a), sqrtint(t\a),
    for (z = -sqrtint(t\8), sqrtint(t\8),
      my(r = t - a*x^2 - 8*z^2); if (r >= 0 && issquare(r), A += if (r, 2, 1)));
    for (z = -sqrtint(t\32), sqrtint(t\32),
      my(r = t - a*x^2 - 32*z^2); if (r >= 0 && issquare(r), B += if (r, 2, 1))));
  [A, B];
}

\\ Voutier-Yabuta floor, weaker even-n form, valid for every n: log(n)/8 + (5/16) log 2.
vy(n) = log(n)/8 + 5*log(2)/16;

{
my(cnt = vector(3), unresolved = List(), rank2 = List(), worst = [0, 0], torsbad = 0, out = List());
forsquarefree(n = 1, 1000,
  my(N = n[1], E = ellinit([0,0,0,-N^2,0]), R = ellrank(E), lo = R[1], hi = R[2], W = R[4], how = "descent");
  if (elltors(E)[1] != 4, torsbad++);
  if (lo < hi,
    my(T = tunnell(N));
    if (lo == 0 && T[1] != 2*T[2], hi = 0; how = Str("Tunnell ", T),
      listput(unresolved, [N, lo, hi]); next));
  if (lo > 2, listput(unresolved, [N, lo, hi]); next);
  cnt[lo+1]++;
  if (lo == 0, next);
  my(e = 1);
  while (#W < lo && e <= 16, W = ellrank(E, e, W)[4]; e *= 2);
  if (#W < lo && lo == 1, W = [ellheegner(E)]);
  if (#W < lo, listput(unresolved, [N, "generators"]); next);
  W = ellsaturation(E, W, 200);
  my(G = ellheightmatrix(E, W)/2, mu = vy(N), ib);
  ib = if (lo == 1, G[1,1]/mu, 4*G[1,1]*G[2,2]/(3*mu^2));
  if (ib >= 211^2, listput(unresolved, [N, "index bound", ib]));
  worst[lo] = max(worst[lo], ib);
  if (lo == 2, listput(rank2, N));
  printf("n=%d rank %d (%s) gens %s index^2 <= %.3f\n", N, lo, how, W, ib));
printf("SUMMARY counts rank0,1,2 = %s; torsion != Z/2xZ/2: %d; unresolved: %s\n", cnt, torsbad, unresolved);
printf("SUMMARY worst index^2 bounds rank1 %.3f rank2 %.3f (need < 211^2 = 44521 after saturation at p <= 200)\n", worst[1], worst[2]);
printf("SUMMARY rank-two list (%d): %s\n", #rank2, rank2);
}
quit;
