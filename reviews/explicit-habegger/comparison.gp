\\ Numerical sanity check of the height comparison used in section 4 (Viada, Prop. 2.1, for one factor):
\\   | h_2([x:y:1]) - 3*hhat_O(P) | <= C_E = 4 + log(110592)/4 + log(16)/2 < 8.29   on E_0: y^2 = x^3 + 16,
\\ where hhat_O is the canonical height of the divisor (O) (= ellheight/2 in PARI's normalisation) and h_2
\\ uses the L2 norm at archimedean places and the max norm at finite places.
\\ Points: n*P for P = (x0, sqrt(x0^3+16)) over quadratic fields, n = 1..6.  Run: gp -fq comparison.gp
default(realprecision, 60);
h2(nf, P) = {
  my(x = P[1], y = P[2], I, fin, arch = 0., r1 = nf.r1, emb);
  I = idealadd(nf, idealadd(nf, 1, x), y);
  fin = -log(idealnorm(nf, I));
  emb = nfeltembed(nf, x); my(emy = nfeltembed(nf, y));
  for(j = 1, #emb, arch += (if(j <= r1, 1, 2))*log(sqrt(abs(emb[j])^2 + abs(emy[j])^2 + 1)));
  (fin + arch)/poldegree(nf.pol);
}
{
  my(CE = 4 + log(110592)/4 + log(16)/2, worst = 0., cnt = 0);
  foreach([-2, 1, 2, 3, 5, 7, 10], x0,
    my(d = x0^3 + 16, nf, E, P);
    if(issquare(d), next);
    nf = nfinit(t^2 - d); E = ellinit([0, 16], nf);
    P = [x0, Mod(t, nf.pol)];
    for(n = 1, 6,
      my(Q = ellmul(E, P, n), diff);
      if(Q == [0], next);
      \\ PARI ellheight over a number field is not divided by the field degree
      diff = h2(nf, [lift(Q[1]), lift(Q[2])]) - 3*ellheight(E, Q)/2/poldegree(nf.pol);
      worst = max(worst, abs(diff)); cnt++));
  print("points tested: ", cnt, ";  max |h_2 - 3 hhat_O| = ", worst, "  <=  C_E = ", CE);
  if(worst > CE, error("comparison violated"));
}
