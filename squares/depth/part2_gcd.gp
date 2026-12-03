\\ A small numerical probe of Hypothesis G of squares/depth/PART2.md (NOT evidence for it at large height).
\\
\\ For squarefree n <= NMAX such that ellrank returns exactly two independent points G1, G2 on
\\ E_n: y^2 = x^3 - n^2 x, and for all pairs of independent rational doubles
\\        U = 2(a G1 + b G2),   V = 2(c G1 + d G2),   |a|,|b|,|c|,|d| <= 2,  ad - bc != 0,
\\ compute g_n(U,V) = the prime-to-2n part of gcd of the denominator roots of x(U), x(V), and print
\\ the largest values of   log g / (hhat(U) + hhat(V))   and of   log g - (1/2) log(4n), and the lower
\\ bound these pairs force on the constant gamma(1/160) of G(1/2).
\\ hhat = ellheight/2 (the normalisation hhat ~ h(x)/2 of the reports).
\\
\\ Run from the repository root:   gp -q squares/depth/part2_gcd.gp < /dev/null

default(parisizemax, 2000000000);
default(realprecision, 38);

strip(g, m) = { my(d); while((d = gcd(g, m)) > 1, g \= d); g };

{
  my(NMAX = 400, best = List(), curves = 0, pairs = 0, big = 0);
  forsquarefree(N = 5, NMAX,
    my(n = N[1], E = ellinit([-n^2, 0]), r = ellrank(E));
    if(r[1] != 2 || #r[4] != 2, next);
    my(G = r[4]);
    if(abs(matdet(ellheightmatrix(E, G))) < 1e-10, next);
    curves++;
    my(pts = List());
    for(a = 0, 2, for(b = -2, 2,
      if(a == 0 && b <= 0, next);
      my(R = ellmul(E, elladd(E, ellmul(E, G[1], a), ellmul(E, G[2], b)), 2));
      if(R == [0] || sizedigit(denominator(R[1])) > 600, next);
      listput(pts, [a, b, R, sqrtint(denominator(R[1])), ellheight(E, R)/2])));
    for(i = 1, #pts, for(j = i + 1, #pts,
      my(u = pts[i], v = pts[j]);
      if(u[1]*v[2] - u[2]*v[1] == 0, next);
      my(g = strip(gcd(u[4], v[4]), 2*n), lg = log(g) * 1.);
      pairs++;
      if(g > 1, big++);
      listput(best, [lg/(u[5] + v[5]), lg - log(4*n)/2, n, [u[1], u[2]], [v[1], v[2]], g, u[5], v[5]]))));
  print("curves with two generators: ", curves, "; independent pairs of doubles: ", pairs, "; pairs with g > 1: ", big);
  my(B = vecsort(Vec(best), (x, y) -> sign(y[1] - x[1])));
  print("largest log g / (hhat(U) + hhat(V)):   ratio, log g - (1/2)log(4n), n, coefficients of U, of V, g, hhat(U), hhat(V)");
  for(i = 1, min(#B, 8), my(t = B[i]); print("  ", precision(t[1], 6), "  ", precision(t[2], 6), "  ", t[3], " ", t[4], " ", t[5], " ", t[6], " ", precision(t[7], 6), " ", precision(t[8], 6)));
  B = vecsort(Vec(best), (x, y) -> sign(y[2] - x[2]));
  print("largest log g - (1/2) log(4n):");
  for(i = 1, min(#B, 5), my(t = B[i]); print("  ", precision(t[1], 6), "  ", precision(t[2], 6), "  ", t[3], " ", t[4], " ", t[5], " ", t[6]));
  \\ a lower bound for the constant gamma(1/160) of Hypothesis G(1/2) forced by these pairs
  my(gam = vecmax(vector(#best, i, my(t = best[i]); log(t[6]) - (t[7] + t[8])/160 - log(t[3])/2)));
  print("largest log g - (hhat(U) + hhat(V))/160 - (1/2) log n:  ", precision(gam, 6), "   (so gamma(1/160) >= this in G(1/2))");
}
quit
