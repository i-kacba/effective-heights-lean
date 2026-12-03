\\ Numerical sanity check (not a proof) of the two height inputs used in PART2 §2:
\\ for a rational point of E_n: y^2 = x^3 - n^2 x with normalized abscissa X = x/n,
\\ hhat = h(X)/2 + xi with 0 <= xi <= log(2)/3 whenever v_2(X) < 0
\\ (hhat in the (O)-normalisation, hhat ~ h(X)/2; PARI's ellheight is 2*hhat).
default(realprecision, 60);
hX(X) = log(max(abs(numerator(X)), abs(denominator(X))));
{
mn = 10.; mx = -10.; cnt = 0;
forstep (n = 5, 150, 1,
  if (!issquarefree(n), next);
  E = ellinit([-n^2, 0]);
  R = ellrank(E); G = R[4];
  if (G == [], next);
  T = [[0], [0, 0], [n, 0], [-n, 0]];
  for (g = 1, #G, for (k = 1, 12, for (s = 1, #T,
    P = ellmul(E, G[g], k);
    if (#T[s] == 2, P = elladd(E, P, T[s]));
    if (#P == 1, next);
    X = P[1] / n;
    if (valuation(X, 2) >= 0, next);
    xi = ellheight(E, P) / 2 - hX(X) / 2;
    mn = min(mn, xi); mx = max(mx, xi); cnt++))));
print("points with v_2(X) < 0: ", cnt, "   min xi = ", mn, "   max xi = ", mx,
      "   bound log(2)/3 = ", log(2)/3);
}
quit;
