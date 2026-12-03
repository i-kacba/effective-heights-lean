\\ Worked examples for the PART4 rank-one argument: d = 3 and d = -3 (E: y^2 = x^3 + 16d).
\\ Also: the flex-orbit identity used for equal indices, checked symbolically and numerically.
default(parisize, 64000000);
example(d) =
{
  my(k = 16*d, E = ellinit([0,0,0,0,k]), R = ellrank(E, 1), G, h, B, W, P, Y, found, S);
  G = R[4][1]; h = ellheight(E, G)/2; B = floor(sqrt(h/0.074)) + 2;
  W = ellsaturation(E, [G], B)[1];
  print("d = ", d, ": ellrank ", R[1..3], ", torsion ", elltors(E)[1], ", root number ", ellrootno(E),
        ", class group certified ", bnfcertify(bnfinit(x^3 + k, 1)));
  print("   G = ", G, ", hhat(G) = ", h, ", index <= sqrt(hhat/0.074) = ", sqrt(h/0.074),
        ", saturation to ", B, " unchanged: ", W == G || W == ellneg(E, G));
  P = vector(149, i, ellmul(E, G, i - 75));
  Y = Map();
  for (i = 1, 149, if (i != 75, mapput(Y, P[i][2], i - 75)));
  found = List();
  for (i = 1, 149,
    for (j = i, 149,
      if (i == 75 || j == 75, next);
      my(a = P[i][2], b = P[j][2], c);
      if (a + b == 0, next);
      c = (-k - a*b)/(a + b);
      if (mapisdefined(Y, c), listput(found, vecsort([i - 75, j - 75, mapget(Y, c)])))));
  S = Set(Vec(found));
  print("   all packets with indices in [-74,74]: ", S);
  for (t = 1, #S, print("     abscissae: ", apply(n -> ellmul(E, G, n)[1], S[t])));
}
example(3);
example(-3);
{
  my(z = 'z, a = z, b = (z - 3)/(z + 1), c = (-z - 3)/(z - 1));
  print("flex orbit: pairwise product sum of the normalized ordinates = ", simplify(a*b + b*c + c*a),
        " (the packet identity needs -1)");
}
{
  my(E = ellinit([0,0,0,0,5776]), F = [0, 76], m = 76, R = ellrank(E, 1)[4], z, y1, y2, Q);
  for (n = 1, 3, Q = ellmul(E, R[1], n); z = Q[2]/m; y1 = elladd(E, Q, F)[2]/m; y2 = ellsub(E, Q, F)[2]/m;
    print("   chord-law check on y^2 = x^3 + 76^2 at Q = ", n, "*P1: ", [y1 == (z-3)/(z+1), y2 == (-z-3)/(z-1)]));
}
quit;
