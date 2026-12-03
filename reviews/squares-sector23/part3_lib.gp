\\ Referee's own building blocks for the review of squares/sector23/PART3.md.
\\ Nothing here is taken from the authors' code. The multiplication map on the
\\ Kummer line of E: Y^2 = X^3 - X is computed from the group law only (doubling
\\ and differential addition of abscissae); the signed square roots are taken as
\\ polynomial square roots and normalised as in the definitions.
\\
\\   R_n(x) = X([n]P) at X(P) = x,  R_n = N_n / Z_n,  N_n monic of degree n^2,
\\   psi_n   = square root of Z_n with leading coefficient n   (n odd),
\\   At_{n,h} = monic square root of (N_n - h Z_n)/(x - h),    h = -1, 0, 1,
\\   B_n(d)     = d^(2r) psi_n(1/d),   A_{n,h}(d) = d^(2r) At_{n,h}(1/d),   r = (n^2-1)/4.

\\ Doubling and differential addition of abscissae on Y^2 = X^3 - X, projectively.
\\ x(2P) = (x^2+1)^2 / (4x(x^2-1));  x(P+Q) x(P-Q) = (x1 x2 + 1)^2 / (x1 - x2)^2.
kdbl(X, Z) = [(X^2 + Z^2)^2, 4*X*Z*(X^2 - Z^2)];
kadd(Xa, Za, Xb, Zb, x) = [(Xa*Xb + Za*Zb)^2 \ x, (Xa*Zb - Xb*Za)^2];

\\ Abscissa of [n]P as a pair of polynomials [N, Z] in x; one = 1 or Mod(1,p).
\\ Montgomery ladder on (kP, (k+1)P), whose difference is always P, of abscissa x.
kummer(n, one) =
{
  my(x = one*'x, P0, P1, T, bits);
  P0 = [x, one + 0*x];
  if (n == 1, return(P0));
  P1 = kdbl(P0[1], P0[2]);
  bits = binary(n);
  for (i = 2, #bits,
    T = kadd(P0[1], P0[2], P1[1], P1[2], x);
    if (bits[i],
      P1 = kdbl(P1[1], P1[2]); P0 = T,
      P0 = kdbl(P0[1], P0[2]); P1 = T));
  P0;
}

\\ Square root of a polynomial F whose constant term is c0^2, with root(0) = c0.
\\ Works over Q and over F_p (p odd). Fails loudly if F is not a square.
polsqrt0(F, c0) =
{
  my(m = poldegree(F), s, G);
  if (m < 0, error("zero polynomial"));
  s = sqrt(F / c0^2 + O('x^(m\2 + 2)));
  G = c0 * Pol(truncate(s), 'x);
  if (G^2 != F, error("not a square"));
  G;
}

\\ Monic square root of a monic polynomial of even degree (via the reversed polynomial).
polsqrtmonic(F) =
{
  my(m = poldegree(F), G);
  if (m % 2, error("odd degree"));
  G = polsqrt0(polrecip(F), pollead(F)^0);
  G = polrecip(G) * 'x^(m/2 - poldegree(polrecip(G)));
  if (G^2 != F, error("not a square (monic)"));
  G;
}

dl(n) = (-1)^((n-1)/2);

\\ [psi_n, At_{n,-1}, At_{n,0}, At_{n,1}] over Q (one = 1) or over F_p (one = Mod(1,p)).
\\ The sign of psi_n is fixed by psi_n(0) = dl(n); the review proves that this is the
\\ polynomial with leading coefficient n, and the function checks it whenever n is a
\\ unit of the coefficient ring.
signedroots(n, one) =
{
  my(NZ = kummer(n, one), N = NZ[1], Z = NZ[2], x = one*'x, psi, v, F, r = (n^2-1)/4);
  if (poldegree(N) != n^2 || pollead(N) != one, error("numerator not monic of degree n^2"));
  if (n == 1, return([one + 0*x, one + 0*x, one + 0*x, one + 0*x]));
  psi = polsqrt0(Z, one * dl(n));
  if (one * n != 0 && (poldegree(psi) != 2*r || pollead(psi) != one * n), error("leading coefficient of psi_n is not n"));
  v = vector(3, k, my(h = k - 2);
    F = (N - h*Z) \ (x - h);
    if (F * (x - h) != N - h*Z, error("x - h does not divide"));
    polsqrtmonic(F));
  [psi, v[1], v[2], v[3]];
}

\\ Homogeneous values at d in P^1: [B_n, A_{n,-1}, A_{n,0}, A_{n,1}] at d (d = oo coded as "oo").
\\ w = signedroots(n, one).
valsat(n, w, d) =
{
  my(r = (n^2-1)/4, one = pollead(w[2])^0, x);
  if (d === "oo", return(vector(4, k, polcoeff(w[k], 0))));
  if (d == 0, return([one * n, one, one, one]));
  x = 1/d;
  vector(4, k, d^(2*r) * subst(w[k], 'x, x));
}

\\ Is alpha = A + B*sqrt(2) (A, B rational) a square in Q(sqrt 2)?
\\ (s + t sqrt2)^2 = (s^2 + 2t^2) + 2st sqrt2 has norm (s^2 - 2t^2)^2. So alpha is a square iff
\\ its norm is n^2 and, for one sign of n, (A + n)/2 = s^2 and (A - n)/4 = t^2 are rational squares
\\ (then B^2 = 4 s^2 t^2, and the sign of B is the free relative sign of s and t).
issqK(A, B) =
{
  my(nn = A^2 - 2*B^2, n);
  if (A == 0 && B == 0, return(1));
  if (!issquare(nn, &n), return(0));
  (issquare((A + n)/2) && issquare((A - n)/4)) || (issquare((A - n)/2) && issquare((A + n)/4));
}

\\ ---------------------------------------------------------------------------
\\ The descent tests, written from the definitions in the review (section 1).
\\ kind = 1: adjacent rows; the central mark is [a]R and the outer mark is [b]R;
\\           the missing row needs 2 V^2 - U^2 = square in each column.
\\ kind = 0: the two outer rows carry [a]R and [b]R; the central row needs
\\           U^2 + V^2 = 2 square in each column.
\\ In column h:  U = A_{b,h} B_a,  V = A_{a,h} B_b  (homogeneous values at d).

\\ Dyadic test: 0 if no unit class fits, otherwise [1, c] with
\\ c = delta (adjacent: (U + sqrt2 V)/(delta (1+sqrt2)) is a square) or
\\ c = l     (outer:    (U + i V)/((1+i) i^l)        is a square).
\\ Found by brute force over the residues of squares, not from a closed formula.
dyadic(a, b, kind) =
{
  my(found = List());
  if (kind,
    \\ delta*eps*(s + t*sqrt2)^2 = delta*((s^2+2t^2+4st) + (s^2+2t^2+2st) sqrt2), s odd
    forstep (delta = -1, 1, 2, for (s = 0, 15, for (t = 0, 15,
      if (s % 2 && (delta*(s^2 + 2*t^2 + 4*s*t) - a) % 8 == 0 && (delta*(s^2 + 2*t^2 + 2*s*t) - b) % 8 == 0,
        listput(found, delta))))),
    \\ (1+i) i^l (s + t i)^2, s + t odd
    for (l = 0, 1, for (s = 0, 15, for (t = 0, 15,
      if ((s + t) % 2,
        my(re = s^2 - t^2, im = 2*s*t, u, v);
        [u, v] = [re - im, re + im];
        if (l, [u, v] = [-v, u]);
        if ((u - a) % 8 == 0 && (v - b) % 8 == 0, listput(found, l)))))));
  found = Set(Vec(found));
  if (#found == 0, return(0));
  if (#found > 1, error("unit class not unique"));
  [1, found[1]];
}

\\ One column at one residue. tt = the roots of t^2 = 2 (adjacent) or t^2 = -1 (outer) in F_p.
colpass(U, V, kind, c, tt, withunit) =
{
  if (U == 0 && V == 0, error("U and V vanish together"));
  if (!issquare(if (kind, 2*V^2 - U^2, 2*(U^2 + V^2))), return(0));
  if (withunit,
    for (i = 1, #tt,
      my(t = tt[i], un = if (kind, c*(1 + t), (1 + t)*t^c));
      if (!issquare((U + t*V)/un), return(0))));
  1;
}

\\ All residues d in P^1(F_p) that pass. The base point needs 1 + d and 1 - d squares
\\ (at d = oo: -1 a square). Returns [three, middle, raw]: the residues at which the three raw
\\ squares hold (raw), and in addition the unit test holds in the middle column (middle) or in
\\ all three columns (three).
discs(a, b, kind, c, p, wa, wb) =
{
  my(one = Mod(1, p), tt, three = List(), middle = List(), rawl = List(), cand = List());
  tt = polrootsmod(if (kind, 'x^2 - 2, 'x^2 + 1), p);
  if (issquare(-one), listput(cand, "oo"));
  for (d = 0, p - 1, if (issquare(one + d) && issquare(one - d), listput(cand, one*d)));
  for (i = 1, #cand,
    my(d = cand[i], va = valsat(a, wa, d), vb = valsat(b, wb, d), raw = 1, all3 = 1);
    for (k = 2, 4, if (!colpass(vb[k]*va[1], va[k]*vb[1], kind, c, tt, 0), raw = 0));
    if (raw,
      listput(rawl, d);
      for (k = 2, 4, if (!colpass(vb[k]*va[1], va[k]*vb[1], kind, c, tt, 1), all3 = 0));
      if (colpass(vb[3]*va[1], va[3]*vb[1], kind, c, tt, 1), listput(middle, d));
      if (all3, listput(three, d))));
  [Vec(three), Vec(middle), Vec(rawl)];
}
