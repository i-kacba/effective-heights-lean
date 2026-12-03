\\ Search for "weak boards": three rational points on E_n with abscissae in arithmetic progression,
\\ all with x > n.  If the three points are doubles this is a magic square of squares, so none can
\\ be expected; non-doubles would still satisfy every hypothesis used in the proof of (1) provided
\\ the common scaling is primitive with odd abscissae and even step.  Outcome is reported, whatever
\\ it is.   Run:  gp -q weak.gp
default(parisizemax, 1500000000);
hits = 0; shaped = 0; pairs = 0;
search(n, A) =
{
  my(E = ellinit([-n^2, 0]), G = ellrank(E)[4], L = List(), tors = [[0], [0, 0], [n, 0], [-n, 0]], seen = Map());
  if(#G == 0, return);
  if(#G > 3, G = G[1..3]);
  forvec(c = vector(#G, i, [-A, A]),
    my(R = [0]); for(i = 1, #G, R = elladd(E, R, ellmul(E, G[i], c[i])));
    for(t = 1, 4, my(T = elladd(E, R, tors[t]));
      if(T == [0] || T[1] <= n, next);
      if(sizedigit(numerator(T[1])) > 120, next);
      if(!mapisdefined(seen, T[1]), mapput(seen, T[1], 1); listput(L, T[1]))));
  L = vecsort(Vec(L));
  for(i = 1, #L, for(j = i + 1, #L,
    my(m = (L[i] + L[j])/2); pairs++;
    if(issquare(m*(m^2 - n^2)),
      hits++;
      my(g = content([L[i], m, L[j], n]), ok = issquare(g) && (numerator(L[i]/g) % 2 == 1) && (numerator(m/g) % 2 == 1) && ((n/g) % 2 == 0));
      shaped += ok;
      print("n=", n, ": progression of abscissae ", [L[i], m, L[j]], if(ok, "  PRIMITIVE ODD SHAPE", "")))));
  print("n=", n, ": rank>=", #G, ", points with x>n: ", #L);
};
{
  my(ns = [34, 41, 65, 138, 154, 210, 219, 330, 371, 434, 1254, 2605, 29274]);
  for(t = 1, #ns, search(ns[t], if(ns[t] == 1254 || ns[t] == 29274, 3, 6)));
  \\ rank one classes too: multiples up to 12 with torsion translates
  forstep(n = 5, 160, 1, if(issquarefree(n) && #ellrank(ellinit([-n^2, 0]))[4] == 1, search(n, 9)));
}
print("pairs examined: ", pairs, " ; progressions found: ", hits, " ; of primitive odd shape: ", shaped);
quit
