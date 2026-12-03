\\ Referee checks of REPORT section 2 (cubes): local root-number table vs ellrootno,
\\ the rank census for 0 < |d| <= 200, and the example d = 1 vs 289.
default(parisize, 128*10^6);
w2(d) = my(e = valuation(d, 2), u = d / 2^e); if (e % 6 == 2 || e % 6 == 4, -1, if (u % 4 == 3, -1, 1));
w3(d) =
{
  my(e = valuation(d, 3) % 6, b = 16 * d / 3^valuation(d, 3));
  if (e == 0, if (b % 9 == 5 || b % 9 == 7, -1, 1),
  if (e == 1 || e == 2, if (b % 3 == 1, -1, 1),
  if (e == 3, if (b % 9 == 2 || b % 9 == 4, -1, 1),
  if (b % 3 == 2, -1, 1))));
}
wp(d) =
{
  my(f = factor(abs(d))[,1]~, s = 1);
  for (i = 1, #f, my(p = f[i], e = valuation(d, p) % 6);
    if (p < 5 || e == 0, next);
    s *= if (e % 2, kronecker(-1, p), kronecker(-3, p)));
  s;
}
sixfree(d) = my(f = factor(abs(d)), r = sign(d)); for (i = 1, #f~, r *= f[i,1]^(f[i,2] % 6)); r == d;
{
  my(bad = 0, tot = 0);
  for (d = -3000, 3000, if (d == 0 || !sixfree(d), next); tot++;
    my(E = ellinit([0, 0, 0, 0, 16*d]));
    if (ellrootno(E) != -w2(d) * w3(d) * wp(d), bad++; print("root number formula fails at d = ", d)));
  print("root-number table vs ellrootno, sixth-power-free 0 < |d| <= 3000: ", tot, " classes, ", bad, " failures");
}
{
  my(c = Map(), tot = 0, und = 0);
  for (d = -200, 200, if (d == 0 || !sixfree(d), next); tot++;
    my(E = ellinit([0, 0, 0, 0, 16*d]), R = ellrank(E), w = ellrootno(E), key);
    if (R[1] != R[2], und++);
    key = [w, R[1], R[2]];
    mapput(c, key, if (mapisdefined(c, key), mapget(c, key), 0) + 1));
  print("0 < |d| <= 200: ", tot, " classes; undetermined ranks: ", und);
  my(M = Mat(c)); for (i = 1, #M~, print("  [w, r1, r2] = ", M[i,1], ": ", M[i,2]));
  foreach ([68, 181, 199, -107], d, my(E = ellinit([0,0,0,0,16*d])); print("  d = ", d, ": w = ", ellrootno(E), ", ellrank = ", ellrank(E)[1..3]));
  print("  d = 1: w = ", ellrootno(ellinit([0,0,0,0,16])), "; d = 289: w = ", ellrootno(ellinit([0,0,0,0,16*289])));
  print("  289 a sixth power in Q_2, Q_3? ", ispower(289 + O(2^30), 6), " ", ispower(289 + O(3^30), 6));
}
quit;
