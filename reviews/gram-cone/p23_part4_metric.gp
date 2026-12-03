\\ Referee numerical check of PART4 (3) and (4), the two inequalities behind the centroid bound.
\\ For rational points on y^2 = x^3 + k put f = (y + sqrt k)/(y - sqrt k) in Q(sqrt k), norm one.
\\   (3)  hhat(P) - 0.599 <= h(f(P))/3 <= hhat(P) + 1.024
\\   (4)  J(G) - 3.38 <= h(f(P)/f(Q))/3 <= hhat(P) + hhat(Q) + 2.048,   J(G) = max(2G, -G),
\\ for P, Q with distinct ordinates, G = <P,Q>. The proofs in PART4 §2 only use the
\\ t-coordinate identities and the exceptional-place bounds, so they apply to any such points.
\\ Heights: PARI ellheight/2 (SPEC normalisation). Numerical evidence only.
\\ Run from the repository root:
\\   nice -n 19 gp -fq reviews/gram-cone/p23_part4_metric.gp < /dev/null

\\ f as [alpha, beta] with f = alpha + beta sqrt k
cay(k, P) = [(P[2]^2 + k)/P[1]^3, 2*P[2]/P[1]^3];
\\ absolute Weil height of a norm-one element alpha + beta sqrt k (k not a square)
hnorm1(k, z) =
{
  my(pol = 'X^2 - 2*z[1]*'X + (z[1]^2 - k*z[2]^2), r);
  if(z[2] == 0, return(0));
  pol = pol/content(pol);
  r = polroots(pol);
  (log(abs(pollead(pol))) + sum(i = 1, 2, log(max(1, abs(r[i])))))/2;
}
mul(k, u, v) = [u[1]*v[1] + k*u[2]*v[2], u[1]*v[2] + u[2]*v[1]];
conj1(u) = [u[1], -u[2]];

{
  my(ks = [-343, 8, 9, 36, 80, 100, 108, 297, 784, 1225, -2, 17, -26, 37, 65, -107, 113, 182, -199, 254],
     m3lo = oo, m3hi = -oo, m4lo = oo, m4hi = -oo, npts = 0, npairs = 0);
  foreach(ks, k,
    if(issquare(k), next);                     \\ keep f quadratic (none of the listed k is a square)
    my(E = ellinit([0, 0, 0, 0, k]), r = ellrank(E), g = r[4], pts = List(), H = Map(), F = Map());
    if(#g == 0, next);
    \\ points m*g1 + n*g2 (or m*g1) with small coefficients
    my(c1 = if(#g >= 2, 3, 6), c2 = if(#g >= 2, 3, 0));
    for(m = -c1, c1, for(n = -c2, c2,
      my(P = ellmul(E, g[1], m)); if(c2, P = elladd(E, P, ellmul(E, g[2], n)));
      if(P != [0] && P[2] != 0, listput(pts, P))));
    pts = Vec(pts);
    foreach(pts, P, mapput(H, P, ellheight(E, P)/2); mapput(F, P, cay(k, P)));
    foreach(pts, P,
      my(d = hnorm1(k, mapget(F, P))/3 - mapget(H, P));
      m3lo = min(m3lo, d); m3hi = max(m3hi, d); npts++);
    for(i = 1, #pts, for(j = i + 1, #pts,
      my(P = pts[i], Q = pts[j]);
      if(P[2] == Q[2], next);                  \\ distinct ordinates
      my(hP = mapget(H, P), hQ = mapget(H, Q), S = elladd(E, P, Q), hS, G, z, d);
      hS = if(S == [0], 0, ellheight(E, S)/2);
      G = (hS - hP - hQ)/2;
      z = mul(k, mapget(F, P), conj1(mapget(F, Q)));   \\ f(P)/f(Q) = f(P) * conj f(Q)
      d = hnorm1(k, z)/3;
      m4lo = min(m4lo, d - max(2*G, -G)); m4hi = max(m4hi, d - hP - hQ); npairs++)));
  print("(3) on ", npts, " points: h(f)/3 - hhat in [", m3lo, ", ", m3hi, "]   (claimed [-0.599, 1.024])");
  print("(4) on ", npairs, " pairs: min of d - J(G) = ", m4lo, " (claimed >= -3.38); max of d - hhat(P) - hhat(Q) = ", m4hi, " (claimed <= 2.048)");
}
