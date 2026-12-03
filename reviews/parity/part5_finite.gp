\\ Independent check of PART5 section 3 (height-64 exclusion on the 2-cover) and a positive control.
\\ For each d: certify the descent fields of the ellrankinit state, take the unique 2-cover, check the
\\ cover map numerically at real points, bound H(x(G)) <= (72|k|)^(1/3) exp(128/9) for hhat(G) <= 64/9,
\\ rebuild the Bezout bound H(u)^4 <= B H(x) in both charts, and search the quartic up to 2*cap.
\\ Controls (d = 3, -3, 5): the search within the cap must find a cover point over +-G.
default(nbthreads, 1);
default(parisizemax, 800000000);
rev4(P) = Pol(Vecrev(Vec(P), 5));                 \\ x^4 P(1/x), coefficients padded to degree 4
intscale(P) = P * denominator(content(P));
chartUV(N, R) =
{
  my(Ni = intscale(N), Ri = intscale(R), g = gcdext(Ni, Ri), U = g[1], V = g[2], c = g[3]);
  if (poldegree(c) != 0 || c == 0, error("not coprime"));
  U /= c; V /= c;                                   \\ U N + V R = 1 over Q (integral N, R)
  if (max(poldegree(U), poldegree(V)) > 3, error("multiplier degree"));
  [U, V];
}
\\ One common clearing denominator C for both charts: gcd(N(a,v), R(a,v)) divides C at primitive
\\ (a, v), and in the chart where |v| (resp. |a|) is the height, C H(u)^7 <= B H(u)^3 max(|N|,|R|).
cover(d, control) =
{
  my(k = 16*d, E = ellinit([0,0,0,0,k]), S = ellrankinit(E), C, R, M, F, ok, Hx, b1, b2, B, cap, pts, rng);
  ok = vecprod(apply(g -> if (#g == 10, bnfcertify(g), bnfcertify(bnfinit(g.pol, 1))), S[3]));
  C = ell2cover(S);
  R = C[1][1]; M = C[1][2]; F = M[1] * y^2;
  if (#C != 1 || elltors(E)[1] != 1, error("Selmer dimension or torsion"));
  if (subst(F, y, 2) != subst(F, y, 3), error("abscissa map depends on y")); F = subst(F, y, 1);
  \\ numeric check of the cover map at real points with R(u) > 0
  rng = 0; forstep (u = -3.1, 3.3, 0.37, my(r = subst(R, x, u)); if (r > 0,
      my(X = subst(F, x, u)/r, Y = substvec(M[2], [x, y], [u, sqrt(r)]));
      rng = max(rng, abs(Y^2 - X^3 - k)/max(1, abs(Y)^2))));
  Hx = floor(exp(log(72*abs(k))/3 + 128/9)) + 1;
  my(w1 = chartUV(F, R), w2 = chartUV(rev4(F), rev4(R)), Cc, b1, b2);
  Cc = lcm(apply(z -> denominator(content(z)), [w1[1], w1[2], w2[1], w2[2]]));
  b1 = vecsum(apply(abs, Vec(w1[1]*Cc))) + vecsum(apply(abs, Vec(w1[2]*Cc)));
  b2 = vecsum(apply(abs, Vec(w2[1]*Cc))) + vecsum(apply(abs, Vec(w2[2]*Cc)));
  B = max(b1, b2);
  cap = sqrtnint(B * Hx, 4);
  pts = hyperellratpoints(R, if (control, cap + 1, 2*cap + 2));
  print("d = ", d, ": descent fields certified ", ok, ", one 2-cover, trivial torsion; R = ", R,
        "; leading coefficient square? ", issquare(pollead(R)), "; cover map residual ", rng);
  print("   H(x) bound ", Hx, ", common C = ", Cc, ", Bezout B = ", B, ", cap = ", cap,
        ", searched up to ", if (control, cap + 1, 2*cap + 2), ": ", #pts, " points");
  if (control,
    my(G = ellrank(E, 1)[4][1], hits = 0);
    foreach (pts, Q, my(P = substvec(M, [x, y], Q)); if (ellisoncurve(E, P) && (P == G || P == ellneg(E, G)), hits++));
    print("   control: hhat(G) = ", ellheight(E, G)/2, " <= 64/9; finite cover points over +-G found: ", hits,
          "; image abscissa of the points at infinity (leading coefficient ratio) = ", pollead(F)/pollead(R), " vs x(G) = ", G[1]));
}
cover(3, 1);
cover(-3, 1);
cover(5, 1);
cover(2739, 0);
cover(2887, 0);
quit;
