\\ Referee's independent rank/torsion replay for PART4 on a sample of classes (part4_rank_sample.gp):
\\ 400 random classes, the 32 classes with descent interval [0,2], the 79 rank-one classes without a
\\ generator, and every class of rank >= 3. Fresh ellrank (effort 1, own seed), bnfcertify of every
\\ field factor of Q[x]/(x^3+16d), elltors, ellrootno; lfun(E,1) when r1 < r2.
\\ Output: [d, w, r1, r2, s, #points, torsion order, certified, L(E,1) or 0]
default(nbthreads, 1);
default(parisizemax, 400000000);
setrand(4242);
read("part4_rank_sample.gp");
certified(k) =
{
  my(f = factor(x^3 + k)[,1], ok = 1);
  for (i = 1, #f, if (poldegree(f[i]) > 1, ok = ok && (bnfcertify(bnfinit(f[i], 1)) == 1)));
  ok;
}
{
  foreach (S, d,
    my(k = 16*d, E = ellinit([0, 0, 0, 0, k]), R = ellrank(E, 1), w = ellrootno(E), L = 0);
    if (R[1] != R[2], L = lfun(E, 1));
    print([d, w, R[1], R[2], R[3], #R[4], elltors(E)[1], certified(k), L]));
}
quit;
