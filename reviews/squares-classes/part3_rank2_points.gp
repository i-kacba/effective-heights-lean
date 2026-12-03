\\ Referee: explicit witnesses of rank >= 2 for the five sampled rank-two classes where PARI's ellrank
\\ reports the lower bound 2 but lists only one point on E_n (part3_census.out).  The second unit of
\\ rank comes from points on a 2-isogenous curve; here they are found on each of the three 2-isogenous
\\ curves, carried back to E_n by the dual isogeny, and the two points are checked independent on E_n
\\ (Kummer images mod 2 together with E[2], else a nonzero regulator).
default(parisize, "256M");
default(parisizemax, "1G");
default(nbthreads, 1);
E_(n) = ellinit([0,0,0,-n^2,0]);

\\ points of E obtained through the 2-isogeny with kernel <(e,0)> and its dual.  With x = u + e,
\\ E is y^2 = u^3 + a u^2 + b u (a = 3e, b = 3e^2 - n^2); the isogenous curve is
\\ Y^2 = X^3 - 2a X^2 + (a^2 - 4b) X, and the dual isogeny back to E is
\\ (X, Y) -> (u, y) = (Y^2/(4X^2), Y((a^2 - 4b) - X^2)/(8X^2)).  Images are checked on E below.
via_isogeny(E, T, n) = {
  my(e = T[1], a = 3*e, b = 3*e^2 - n^2, c = a^2 - 4*b, out = []);
  my(E1 = ellinit([0, -2*a, 0, c, 0]), R = ellrank(E1, 2));
  for(i = 1, #R[4], my(P = R[4][i], X = P[1], Y = P[2]);
    if(X == 0, next);
    out = concat(out, [[Y^2/(4*X^2) + e, Y*(c - X^2)/(8*X^2)]]));
  out;
}

{
foreach([8258, 12809, 13513, 15763, 18562], n,
  my(E = E_(n), pts = ellrank(E, 2)[4]);
  foreach([[0,0],[n,0],[-n,0]], T, pts = concat(pts, via_isogeny(E, T, n)));
  pts = select(P -> ellisoncurve(E, P) && P != [0] && ellorder(E, P) == 0, pts);
  my(best = 0, pair = []);
  for(i = 1, #pts, for(j = i+1, #pts,
    my(d = matdet(ellheightmatrix(E, [pts[i], pts[j]])));
    if(d > best + 1e-6, best = d; pair = [pts[i], pts[j]])));
  if(best > 1e-6,
    print(n, ": two independent points on E_n, regulator ", best/4, " (h(x)/2 normalisation): ", pair),
    print(n, ": no two independent points found (", #pts, " points)")));
}
quit
