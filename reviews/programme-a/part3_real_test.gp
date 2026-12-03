\\ Exact test of PART3 §2 "the residual has no real points on the nonzero chart".
\\ Input: the primitive residual Cayley polynomial f(x,d) of PART2 (x = u_0, d = Cayley ratio),
\\ produced by  python3 cayley_resultant.py 0 --emit-polynomial  and saved as  f = ...;  in
\\ the file named by the variable FILE below.
\\ A real board with D > 0 has real Cayley readings and real d; a real board with D < 0 has
\\ readings and d on the unit circle.  For each sampled d this script counts EXACTLY (Sturm)
\\ the real roots x of f(x,d) (d real), or the unit-circle roots (d = (1+i tau)/(1-i tau)),
\\ via x = (1+is)/(1-is) and the gcd of real and imaginary parts.  A real arc of the residual
\\ would show up as nonzero counts on an interval of d.  The diagonal (Latin) factor serves as
\\ a positive control: real Latin boards exist, so its counts must be nonzero somewhere.
\\ Run: gp -q -s 2G part3_real_test.gp   (after setting FILE)
read(FILE);
TERMS = [[1,5,2],[3,4,3],[-2,4,1],[3,3,4],[-27,3,3],[21,3,2],[1,3,0],[1,2,5],[21,2,3],[-27,2,2],[3,2,1],[-2,1,4],[3,1,2],[1,0,3]];
diag = sum(k = 1, #TERMS, TERMS[k][1] * x^(TERMS[k][2] + TERMS[k][3] - 3) * d^(5 - TERMS[k][3]));
\\ inversion symmetry of the residual: f(1/x,1/d) x^120 d^210 = +- f
{
  my(g = subst(subst(f, x, 1/x), d, 1/d) * x^120 * d^210);
  print("inversion symmetry: ", if (g == f, "+f", if (g == -f, "-f", "FAILS")));
}
realcount(P) = if (poldegree(P) <= 0, 0, polsturm(P));
unitcount(P) = {
  \\ by the inversion symmetry the transformed polynomial is a constant times a real one
  my(Q, c, R, n = 0, k);
  if (P == 0, return(-1));
  Q = subst(P, x, (1 + I*s) / (1 - I*s)) * (1 - I*s)^poldegree(P, x);
  Q = simplify(Q);
  k = poldegree(Q, s); while (k >= 0 && polcoef(Q, k, s) == 0, k--);
  c = polcoef(Q, k, s);
  R = simplify(Q / c);
  if (imag(R) != 0, R = gcd(real(Q), imag(Q)); nonreal++);
  if (poldegree(R, s) > 0, n = polsturm(R));
  if (subst(P, x, -1) == 0, n++);           \\ the point x = -1 (s = infinity)
  n;
}
nonreal = 0;
{
  my(ds = List(), res, lat, bad = 0, latpos = 0, N = 0);
  for (k = 1, 60, listput(ds, k/13); listput(ds, -k/13));
  for (k = 1, 30, listput(ds, 13/k); listput(ds, -13/k));
  for (k = 1, 40, listput(ds, (k^2 + 1)/(3*k + 2)); listput(ds, -(k^2 + 3)/(2*k + 1)));
  foreach(ds, d0,
    if (abs(d0) == 1, next);
    N++;
    res = realcount(subst(f, d, d0));
    lat = realcount(subst(diag, d, d0));
    if (res, bad++; print("  real roots of the residual at d = ", d0, ": ", res));
    if (lat, latpos++));
  print("D > 0 test: ", N, " real values of d; fibres with real residual roots: ", bad,
        "; fibres with real Latin roots (control): ", latpos);
}
{
  my(taus = List(), dd, res, lat, bad = 0, latpos = 0, N = 0);
  for (k = 1, 60, listput(taus, k/11); listput(taus, -k/11));
  for (k = 1, 20, listput(taus, 11/k); listput(taus, -11/k));
  foreach(taus, t0,
    dd = (1 + I*t0) / (1 - I*t0);
    N++;
    res = unitcount(subst(f, d, dd));
    lat = unitcount(subst(diag, d, dd));
    if (res, bad++; print("  unit-circle roots of the residual at tau = ", t0, ": ", res));
    if (lat, latpos++));
  print("D < 0 test: ", N, " values of d on the unit circle; fibres with unit-circle residual roots: ",
        bad, "; fibres with unit-circle Latin roots (control): ", latpos,
        "; fibres needing the gcd fallback: ", nonreal);
}
quit;
