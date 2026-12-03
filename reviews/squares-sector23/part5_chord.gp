\\ Review of squares/sector23/PART5.md, claim 4: the chord condition.
\\ For three collinear rational doubles W_i on y^2 = x^3 - D^2 x, with b the lcm of the denominators
\\ of the sqrt(x_i), u_i = b sqrt(x_i - h_i D) and L = b |slope|:  L^2 = sum u_i^2, the six numbers
\\ L +- u_i are sums of two squares, and for one even multiple and two odd multiples of marks with
\\ odd abscissa and 8 | D:  L = 3 mod 4.  Tested on exact rational chords (the diagonal S = 0), on a
\\ rank-two curve, and at the two primes of the depth report.
\\ Run from the repository root:  gp -fq reviews/squares-sector23/part5_chord.gp < /dev/null
default(parisizemax, 1000000000);
bad = 0;
ok(c, s) = if (!c, bad++; print("FAIL: ", s));
\\ is the positive integer N a sum of two squares (complete factorisation)
twosq(N) = my(F = factor(N)); for (i = 1, #F~, if (F[i, 1] % 4 == 3 && F[i, 2] % 2, return(0))); 1;
SHIFTS = [[0,0,0], [-1,0,1], [-1,1,0], [0,-1,1], [0,1,-1], [1,-1,0], [1,0,-1]];
\\ chord data of three collinear points: [b, L, sign of the slope, list of the u-triples]
chord(E, D, Wl) =
{
  my(x = apply(P -> P[1], Wl), lam, b, L, out = []);
  if (#elladd(E, elladd(E, Wl[1], Wl[2]), Wl[3]) > 1, error("not collinear"));
  lam = (Wl[2][2] - Wl[1][2])/(Wl[2][1] - Wl[1][1]);
  if (lam^2 != x[1] + x[2] + x[3], error("Vieta"));
  b = lcm(apply(t -> my(r); if (!issquare(t, &r), error("abscissa not a square")); denominator(r), x));
  L = b*abs(lam);
  for (k = 1, #SHIFTS, my(u = vector(3, i, my(r); if (!issquare(x[i] - SHIFTS[k][i]*D, &r), error("shift not a square")); b*abs(r)));
    out = concat(out, [u]));
  [b, L, sign(lam), out];
}
check(tag, D, C, mod4, lim) =
{
  my(b = C[1], L = C[2], n2 = 0, skipped = 0);
  ok(denominator(L) == 1, Str("L integer ", tag));
  if (mod4, ok(L % 4 == 3 && valuation(b, 2) == 1, Str("L = 3 mod 4 ", tag)));
  for (k = 1, #C[4], my(u = C[4][k]);
    ok(vecmax(apply(denominator, u)) == 1 && u[1]^2 + u[2]^2 + u[3]^2 == L^2, Str("sum of squares ", tag));
    for (i = 1, 3, forstep (s = -1, 1, 2, my(N = L + s*u[i]);
      ok(N > 0, "positive");
      if (#digits(N) <= lim, ok(twosq(N), Str("Gaussian norm ", tag, " ", N)); n2++, skipped++))));
  print("   ", tag, ": b has ", #digits(b), " digits, L = ", if (#digits(L) < 40, L, Str(#digits(L), " digits")), ", L mod 4 = ", L % 4, "; sums of two squares verified: ", n2, if (skipped, Str(" (", skipped, " too large to factor)"), ""));
}

print("== 1. Rational chords on the diagonal S = 0: W = [2]P, [a]P, [-(a+2)]P ==");
{
my(prog = [[1,5,7], [7,13,17], [7,17,23], [17,25,31], [23,37,47], [1,29,41]]);
for (i = 1, #prog, my(r = prog[i], D = r[2]^2 - r[1]^2, E = ellinit([-D^2, 0]), P = [r[2]^2, r[1]*r[2]*r[3]]);
  ok(r[3]^2 - r[2]^2 == D && D % 8 == 0 && ellisoncurve(E, P), "progression");
  foreach ([[2, 1, -3], [2, 3, -5], [2, -5, 3], [2, 5, -7]], n, my(Wl = apply(k -> ellmul(E, P, k), n), C = chord(E, D, Wl), yy = P[2]);
    check(Str("D = ", D, ", multiples ", n), D, C, 1, 62);
    \\ the 2-adic form of the mod 4 condition (review, section 4): sign(slope) chi_4(b/2) chi_4(y) = -1
    ok(C[3] * if ((C[1]/2) % 4 == 1, 1, -1) * if (yy % 4 == 1, 1, -1) == -1, Str("2-adic form ", D, n));
    if (D == 24 && n == [2, 3, -5], ok(C[1] == 204793056203082720475172070 && C[2] == 4086668951888522643716161699, "the report's b and L"))));
print("   the values b, L of the report at D = 24, (2,3,-5) are reproduced; in every case sign(slope) chi_4(b/2) chi_4(y(P)) = -1");
}

print("== 2. Chords of independent doubles on the rank-two curve E_34 (Gaussian norms only) ==");
{
my(D = 34, E = ellinit([-D^2, 0]), A = ellmul(E, [-16, 120], 2), B = ellmul(E, [-2, 48], 2));
foreach ([[1, 1], [1, -1], [2, 1], [1, 2], [3, -1]], n, my(W1 = ellmul(E, A, n[1]), W2 = ellmul(E, B, n[2]), W3 = ellneg(E, elladd(E, W1, W2)));
  check(Str("E_34, ", n[1], "A, ", n[2], "B, and minus their sum"), D, chord(E, D, [W1, W2, W3]), 0, 62));
}

print("== 3. The primes of the depth report ==");
{
\\ (2,3,5) at 43: D = 0, S/m = 3 on the cusp y^2 = x^3; the multiples have abscissae M_i / n_i^2
my(p = 43, o = Mod(1, p), M = [o*(1 - 3), o, o*(1 + 3)], n = [2, 3, 5], x = vector(3, i, M[i]/n[i]^2), t, rel = 0);
ok(vecmin(apply(issquare, M)) == 1, "row middles are squares mod 43");
t = vector(3, i, 1/sqrt(M[i]));
forstep (s = -1, 1, 2, forstep (r = -1, 1, 2, if (2*t[1] + 3*s*t[2] + 5*r*t[3] == 0, rel = 1)));
ok(rel, "cusp relation at S/m = 3");
ok(issquare(x[1] + x[2] + x[3]), "slope exists");
ok(x[1] + x[2] != 0 && x[1] + x[3] != 0 && x[2] + x[3] != 0, "units");
print("   (2,3,5) at 43 (43 | D, S/m = 3): multiplied abscissae ", lift(x), " (in units of m), their sum a square;");
print("      L^2 - u_i^2 = u_j^2 + u_k^2 = b^2 m ", lift([x[2] + x[3], x[1] + x[3], x[1] + x[2]]), " are units: 43 divides none of the six L +- u_i");
\\ (2,5,3) at 11: S = 0, D/m = +-3; the three marks reduce to +-Pbar on E_D(F_11)
p = 11; o = Mod(1, p);
forstep (d = 3, 8, 5, my(D = 1, E, Pb, ord, W, st);
  if (!issquare(o*d*(1 - d^2)), D = 2);     \\ twist making the central mark rational: x = 1/d on E_1 scaled by D
  E = ellinit([o*(-D^2), 0]);
  Pb = [o*D/d, sqrt((o*D/d)^3 - D^2*(o*D/d))];
  ord = ellorder(E, Pb);
  W = [ellmul(E, Pb, 2), ellmul(E, Pb, 5), ellmul(E, Pb, 3)];
  st = apply(Q -> if (#Q < 2, "O", if (Q[2] == 0, "2-torsion", "finite")), W);
  ok(ord == 3 || ord == 6, "order 3 or 6");
  print("   (2,5,3) at 11 (11 | S, D/m = ", d, "): the common reduction has order ", ord, "; [2], [5], [3] of it: ", st));
print("      order 3: the last multiple is O, so 11 | b, u_+ is a unit and 11 | u_-, u_0: v_11(L^2 - u_+^2) is even by itself;");
print("      order 6: the last multiple is 2-torsion, 11 divides one shifted u_+ only. No condition arises in either case.");
}
print(if (bad, Str(bad, " FAILURES"), "ALL PASS"));
