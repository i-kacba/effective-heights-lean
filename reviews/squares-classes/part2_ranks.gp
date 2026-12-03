\\ Referee check (PART2): ranks of E_n : y^2 = x^3 - n^2 x for squarefree n <= 5000.
\\ Own script, independent of higher_ranks.gp / higher_ranks.py.
\\ For each n: the 2-descent interval [lo, hi] from ellrank (full rational 2-torsion, so no
\\ class-group or GRH input), the root number, and, when lo = 0 < hi, Tunnell's counts
\\ (necessary direction: a congruent n has A = 2B).  Output: one line per n with lo < hi
\\ after Tunnell, plus the rank lists.  Generators are not computed here.
default(nbthreads, 1);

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

{
my(cnt = Map(), open = List(), r2 = List(), r3 = List(), first2 = 0, first3 = 0, tun = 0);
forsquarefree(m = 1, 5000,
  my(n = m[1], E = ellinit([0,0,0,-n^2,0]), R = ellrank(E), lo = R[1], hi = R[2], how = "");
  if (lo < hi && lo == 0,
    my(T = tunnell(n)); if (T[1] != 2*T[2], hi = 0; tun++));
  if (lo < hi && hi >= 3 && #R[4] < hi, R = ellrank(E, 4, R[4]); lo = max(lo, R[1]); hi = min(hi, R[2]));
  if (lo < hi, listput(open, [n, lo, hi, ellrootno(E)]));
  if (lo == hi, mapput(cnt, lo, if (mapisdefined(cnt, lo), mapget(cnt, lo), 0) + 1));
  if (lo == hi && lo == 2, listput(r2, n); if (!first2, first2 = n));
  if (lo == hi && lo == 3, listput(r3, n); if (!first3, first3 = n));
  if (lo >= 4, print("rank >= 4 at ", n)));
printf("SUMMARY counts by certified rank: %s; Tunnell closures: %d\n", Mat(cnt), tun);
printf("SUMMARY open intervals (n, lo, hi, root number): %s\n", open);
printf("SUMMARY first rank 2: %d; first rank 3: %d\n", first2, first3);
printf("SUMMARY rank-three list: %s\n", r3);
printf("SUMMARY rank-two count %d; rank-two list: %s\n", #r2, r2);
}
quit;
