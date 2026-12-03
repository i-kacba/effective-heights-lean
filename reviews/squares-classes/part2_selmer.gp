\\ Referee check (PART2): which squarefree n < 1254 have 2-Selmer bound >= 3 before the Cassels
\\ correction (ellrank: upper bound R[2] plus the Cassels correction R[3]); and which n < 34 have
\\ Selmer bound >= 2.  These are the only places where rank <= 2 (resp. <= 1) needs more than descent.
default(nbthreads, 1);
{
my(big = List(), small = List());
forsquarefree(m = 1, 1253,
  my(n = m[1], E = ellinit([0,0,0,-n^2,0]), R = ellrank(E), s = R[2] + R[3]);
  if (s >= 3, listput(big, [n, s, R[1], R[2], ellrootno(E)]));
  if (n < 34 && s >= 2, listput(small, [n, s, R[1], R[2], ellrootno(E)])));
printf("n < 1254 with Selmer bound >= 3 [n, selmer, lo, hi, root]: %s (%d)\n", big, #big);
printf("n < 34 with Selmer bound >= 2: %s\n", small);
}
quit;
