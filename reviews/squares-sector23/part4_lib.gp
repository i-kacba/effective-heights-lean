\\ Referee's own pointwise implementation of the three-column residue test for the profile (0,q,1),
\\ for the review of squares/sector23/PART4.md. It shares no code or method with the authors' scripts:
\\ no division recurrence, no projective (phi, psi^2) pairs, no translation formula.
\\
\\ Method (proved in the review, section 1.2). On the physical curve E_d : y^2 = x(x - d)(x + d) the
\\ generator R = (1, sqrt(1 - d^2)) is a double, R = 2R', as soon as 1, 1 - d, 1 + d are nonzero squares.
\\ For e = h d (h = -1, 0, 1) put N_e(S) = (x(S) - e)^2 - (e - e')(e - e''), so that
\\ x(2S) - e = (N_e(S) / 2y(S))^2. With c = psi_q(R')^2 / (2 y(R'))^(2r), r = (q^2 - 1)/4:
\\
\\     A_{q,h}(d) = c^2 N_e(qR') / N_e(R'),      B_q(d) = c^2 y(qR') / y(R').
\\
\\ So, up to one common nonzero square, the three signed pairs (U_h, V) are
\\     ( N_e(qR') / N_e(R') ,  y(qR') / y(R') )        if qR' is not the origin,
\\     ( N_e(R') , 0 )                                 if qR' is the origin.

dl(n) = (-1)^((n-1)/2);

Ne(x, h, d) = if (h == 0, x^2 + d^2, (x - h*d)^2 - 2*d^2);

\\ A half R' of R = (1, y0) on E_d over F_p, or 0 if none (d must be a generic residue).
halfpoint(E, d, p) =
{
  my(y0, R, rts, xs, ys, S);
  if (!issquare(Mod(1 - d^2, p), &y0), return(0));
  R = [Mod(1, p), y0];
  \\ x(2S) = 1  <=>  (x^2 + d^2)^2 = 4 x (x^2 - d^2)
  rts = polrootsmod(('x^2 + d^2)^2 - 4*'x*('x^2 - d^2), p);
  for (i = 1, #rts,
    xs = rts[i];
    if (issquare(xs^3 - d^2*xs, &ys) && ys != 0,
      S = [xs, ys];
      if (ellmul(E, S, 2)[1] == 1, return(S))));
  0;
}

\\ Data of a generic disc d (1 +- d nonzero squares, d not 0): [E, R', [N_{-1}(R'), N_0(R'), N_1(R')], y(R')]
discdata(d, p) =
{
  my(E = ellinit([Mod(-d^2, p), 0]), S = halfpoint(E, d, p));
  if (S === 0, error("no half point at d = ", d, " mod ", p));
  [E, S, vector(3, k, Ne(S[1], k - 2, d)), S[2]];
}

\\ The three pairs (U_h, V), h = -1, 0, 1, up to one common nonzero square.
pairs(q, D, d) =
{
  my(S = ellmul(D[1], D[2], q));
  if (#S < 2, return(vector(3, k, [D[3][k], 0*D[4]])));
  vector(3, k, [Ne(S[1], k - 2, d) / D[3][k], S[2] / D[4]]);
}

\\ Is z a square in F_p? strict = 1 asks for a nonzero square.
sqp(z, strict) = if (z == 0, !strict, issquare(z));

\\ The test on one pair with unit sign sg; tt = the square roots of 2 in F_p (empty at inert primes).
pairpass(U, V, sg, tt, strict) =
{
  if (!sqp(2*V^2 - U^2, strict), return(0));
  for (i = 1, #tt, if (!sqp((U + tt[i]*V)/(sg*(1 + tt[i])), strict), return(0)));
  1;
}

\\ Per-prime data: [p, tt, reverse?, generic discs d in 2..(p-1)/2 with their data]
placedata(p) =
{
  my(o = Mod(1, p), tt = polrootsmod('x^2 - 2, p), L = List());
  for (d = 2, (p - 1)\2, if (issquare(o*(1 + d)) && issquare(o*(1 - d)) && (1 + d) % p && (1 - d) % p, listput(L, [d, discdata(d, p)])));
  [p, tt, (#tt > 0) || (p % 4 == 1), Vec(L)];
}

\\ Witness of q at the place: 0 (the disc d = 0), "rev" (d = +-1 when 2 is a square, else d = oo),
\\ a generic d, or -1 if every admissible disc fails. Search order: 0, reverse boundary, generic.
\\ The residues d and -d give the same three pairs with the outer columns exchanged, so d <= (p-1)/2 suffices.
witness(q, P, strict) =
{
  my(p = P[1], o = Mod(1, p), tt = P[2], G = P[4]);
  if (pairpass(o, o*q, dl(q), tt, strict), return(0));
  if (P[3] && pairpass(o*q, o, 1, tt, strict), return("rev"));
  for (i = 1, #G,
    my(d = G[i][1], pr = pairs(q, G[i][2], d), good = 1);
    for (k = 1, 3, if (!pairpass(pr[k][1], pr[k][2], dl(q), tt, strict), good = 0; break));
    if (good, return(d)));
  -1;
}

\\ only the generic discs
genericpass(q, P) =
{
  my(tt = P[2], G = P[4]);
  for (i = 1, #G,
    my(d = G[i][1], pr = pairs(q, G[i][2], d), good = 1);
    for (k = 1, 3, if (!pairpass(pr[k][1], pr[k][2], dl(q), tt, 0), good = 0; break));
    if (good, return(1)));
  0;
}

\\ only the boundary discs, as a function of the residue q mod p and of the sign
boundarypass(qres, sg, P) =
{
  my(o = Mod(1, P[1]));
  pairpass(o, o*qres, sg, P[2], 0) || (P[3] && pairpass(o*qres, o, 1, P[2], 0));
}
