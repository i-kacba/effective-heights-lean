\\ Numerical sanity check (not a proof) of the two height inputs used by
\\ exotic/rarity: the uniform floor hhat > 0.074 for nontorsion rational points
\\ on Mordell curves, and the comparison hhat - h(t)/6 in [-0.5216, 0.36621]
\\ with t = x^3/k. hhat is in the Voutier-Yabuta normalization = ellheight/2.
\\ Run: nice -n 19 gp -q height_sanity.gp
default(realprecision, 38);
K = 600; HB = 40;
hmin = [10^9, 0, 0]; dmin = [10^9, 0, 0]; dmax = [-10^9, 0, 0]; npts = 0;
{
for (k = -K, K,
  if (k == 0, next);
  E = ellinit([0, 0, 0, 0, k]);
  L = ellratpoints(E, HB);
  for (i = 1, #L,
    P0 = L[i];
    if (ellorder(E, P0) > 0, next);
    for (m = 1, 3,
      P = ellmul(E, P0, m);
      hh = ellheight(E, P) / 2;
      t = P[1]^3 / k;
      ht = log(max(abs(numerator(t)), abs(denominator(t))));
      df = hh - ht / 6;
      npts++;
      if (hh < hmin[1], hmin = [hh, k, P]);
      if (df < dmin[1], dmin = [df, k, P]);
      if (df > dmax[1], dmax = [df, k, P])));
);
}
print("points examined: ", npts, " (|k| <= ", K, ", ellratpoints bound ", HB, ", multiples 1..3)");
print("min hhat (VY normalization): ", hmin[1], "  at k=", hmin[2], " P=", hmin[3]);
print("min of hhat - h(t)/6: ", dmin[1], "  at k=", dmin[2], " P=", dmin[3]);
print("max of hhat - h(t)/6: ", dmax[1], "  at k=", dmax[2], " P=", dmax[3]);
print("floor 0.074 respected: ", hmin[1] > 0.074);
print("interval [-0.5216, 0.36621] respected: ", dmin[1] >= -0.5216 && dmax[1] <= 0.36621);
\\ Torsion orders of y^2 = x^3 + 16 d divide 6; discriminant bound for the
\\ splitting field of X^3 + 16 d: |Delta_K| <= 3^9 2^16 |d|^4.
bad = 0; worst = 0.;
{
forstep (d = -150, 150, 1,
  if (d == 0, next);
  f = factor(abs(d)); if (#f~ && vecmax(f[, 2]) >= 6, next);
  E = ellinit([0, 0, 0, 0, 16 * d]);
  if (6 % elltors(E)[1] != 0, bad++);
  pol = x^3 + 16 * d;
  S = nfsplitting(pol);
  D = abs(nfdisc(S));
  r = log(D) / log(3^9 * 2^16 * abs(d)^4);
  if (D > 3^9 * 2^16 * abs(d)^4, bad++);
  if (r > worst, worst = r));
}
print("torsion order divides 6 and |Delta_K| <= 3^9 2^16 |d|^4 for sixth-power-free |d| <= 150: ", bad == 0, "  (max log-ratio ", worst, ")");
quit;
