\\ Review of squares/sector23/PART3.md, claim (i): the polynomial facts and the classes modulo 28.
\\ Run from the repository root:  gp -fq reviews/squares-sector23/part3_poly.gp < /dev/null
read("reviews/squares-sector23/part3_lib.gp");
default(parisizemax, 2000000000);
bad = 0;
ok(c, s) = if (!c, bad++; print("FAIL: ", s));
ispow2(z) = (z != 0 && abs(z) == 2^valuation(z, 2));

print("== 1. Exact polynomials over Q from the group law, odd n <= 27 ==");
NMAX = 27;
W = vector(NMAX);
{
forstep (n = 1, NMAX, 2,
  my(w = signedroots(n, 1), r = (n^2-1)/4, psi, x = 'x);
  W[n] = w; psi = w[1];
  ok(denominator(content(w)) == 1, Str("integral n=", n));
  if (n > 1, ok(pollead(psi) == n && poldegree(psi) == 2*r, Str("lead psi n=", n)));
  ok(subst(psi, x, 0) == dl(n), Str("psi(0) n=", n));
  ok(subst(psi, x, 1) == dl(n)*2^r && subst(psi, x, -1) == dl(n)*2^r, Str("psi(+-1) n=", n));
  ok(subst(psi, x, -x) == psi && subst(w[3], x, -x) == w[3], Str("even n=", n));
  ok(subst(w[2], x, -x) == w[4], Str("reflection n=", n));
  \\ translation formula: At_{n,h}(x) = (x-h)^(2r) psi_n(h + k/(x-h)) / psi_n(h), k = 3h^2 - 1
  for (k = 1, 3, my(h = k - 2, kk = 3*h^2 - 1, tr);
    tr = (x - h)^(2*r) * subst(psi, x, h + kk/(x - h)) / subst(psi, x, h);
    ok(tr == w[k+1], Str("translation n=", n, " h=", h));
    \\ values at the three finite 2-torsion abscissae: ratio A/B = n in the vanishing column, delta_n otherwise
    for (hp = -1, 1,
      my(ratio = subst(w[k+1], x, hp) / subst(psi, x, hp), want);
      want = if (hp == h, n, if (hp == 0, if (h == 0, n, 1) * dl(n), dl(n)));
      \\ at x = 0 (d = oo): psi = delta_n, At_{n,0} = delta_n n, At_{n,+-1} = 1
      ok(ratio == want, Str("2-torsion value n=", n, " h=", h, " x=", hp)))));
print("   integrality, lead n, psi_n(0) = delta_n, psi_n(+-1) = delta_n 2^r, parity, translation formula,");
print("   values at x = -1, 0, 1: checked for odd n <= ", NMAX);
}

print("== 2. Coprimality: resultants are powers of two ==");
{
forstep (n = 3, 15, 2,
  my(w = if (n <= NMAX, W[n], signedroots(n, 1)), NZ = kummer(n, 1));
  ok(ispow2(polresultant(NZ[1], NZ[2])), Str("Res(N,Z) n=", n));
  for (k = 2, 4, my(R = polresultant(w[k], w[1]));
    ok(ispow2(R), Str("Res(At,psi) n=", n, " h=", k-3))));
print("   Res(N_n, Z_n) and Res(At_{n,h}, psi_n) are +-2^k for odd n <= 15, h = -1, 0, 1");
my(pairs = [[1,3],[1,5],[1,7],[1,9],[1,11],[1,13],[3,5],[3,7],[5,7],[3,11],[5,9],[7,9],[5,11],[3,13],[7,11],[9,11]], cnt = 0);
for (i = 1, #pairs, my(a = pairs[i][1], b = pairs[i][2]);
  for (k = 2, 4,
    my(U = W[b][k]*W[a][1], V = W[a][k]*W[b][1], R = polresultant(U, V));
    ok(ispow2(R), Str("pair resultant ", a, ",", b, " h=", k-3));
    ok(pollead(U) == a && pollead(V) == b, Str("values at d=0 ", a, ",", b));
    cnt++));
print("   Res_x(At_{b,h} psi_a, At_{a,h} psi_b) = +-2^k and leading coefficients (a, b): ", cnt, " cases, ", #pairs, " pairs");
}

print("== 3. The classes modulo 28 for (0,q,1): hand criterion, exact polynomials, arithmetic modulo 7 ==");
\\ Hand criterion (review section 1.5): with t = +-3 the two square roots of 2 modulo 7,
\\   d = 0   passes iff (1 + t q)/(delta_q (1 + t)) is a square modulo 7 for both t,
\\   d = +-1 passes iff (q + t)/(1 + t)             is a square modulo 7 for both t.
hand(q) =
{
  my(o = Mod(1, 7), f0 = 1, f1 = 1);
  forstep (t = -3, 3, 6,
    if (!issquare(o*(1 + t*q)/(dl(q)*(1 + t))), f0 = 0);
    if (!issquare(o*(q + t)/(1 + t)), f1 = 0));
  concat(if (f0, [0], []), if (f1, [1, 6], []));
}
{
my(excl = List(), tab = vector(28), periods = 0);
forstep (q = 1, 139, 2,
  my(w = signedroots(q, Mod(1,7)), w1 = signedroots(1, Mod(1,7)), dy = dyadic(1, q, 1), res, got);
  ok(dy != 0 && dy[2] == dl(q), Str("dyadic unit q=", q));
  res = discs(1, q, 1, dy[2], 7, w1, w);
  got = vecsort(apply(z -> lift(z), res[1]));
  ok(got == hand(q), Str("classes q=", q, " ", got, " ", hand(q)));
  if (q <= NMAX,
    \\ the same from the exact integer polynomials reduced modulo 7
    my(wx = W[q] * Mod(1,7), res2 = discs(1, q, 1, dy[2], 7, w1, wx));
    ok(res2 == res, Str("exact vs modular q=", q)));
  if (q < 28, tab[q] = got; if (#got == 0, listput(excl, q)), ok(tab[q % 28] == got, Str("period q=", q)); periods++));
print("   q mod 28 : surviving d mod 7");
forstep (q = 1, 27, 2, print("   ", q, " : ", tab[q]));
print("   excluded classes: ", Vec(excl));
ok(Vec(excl) == [3,7,9,11,17,19,21,25], "the eight classes");
print("   three sources agree for q <= ", NMAX, "; hand criterion = modular computation for odd q <= 139; period 28 on ", periods, " further indices");
}

print("== 4. The same for (0,1,q) (the central mark is q times the outer one) ==");
{
my(excl2 = List(), excl7 = List());
forstep (q = 3, 111, 2,
  my(dy = dyadic(q, 1, 1));
  if (dy == 0, if (q < 16, listput(excl2, q)); ok(q % 8 != 1 && q % 8 != 7, Str("dyadic (0,1,q) q=", q)); next);
  ok(q % 8 == 1 || q % 8 == 7, Str("dyadic (0,1,q) pass q=", q));
  my(w = signedroots(q, Mod(1,7)), w1 = signedroots(1, Mod(1,7)), res = discs(q, 1, 1, dy[2], 7, w, w1));
  ok((#res[1] == 0) == (#hand(q) == 0), Str("(0,1,q) classes q=", q));
  if (#res[1] == 0 && q < 56, listput(excl7, q)));
print("   dyadic failures among q < 16: ", Vec(excl2), " (exactly q = +-3 mod 8)");
print("   q = +-1 mod 8 excluded at 7, q < 56: ", Vec(excl7), " (the same eight classes modulo 28)");
}

print("== 5. Every adjacent pair at 7: residues found against the criterion B(a,b) or B(b,a) ==");
\\ B(a,b): 2b^2 - a^2 and (a + t b)/(delta_b (1 + t)), t = +-3, are squares modulo 7 (zero allowed).
Bcrit(a, b) = my(o = Mod(1, 7)); issquare(o*(2*b^2 - a^2)) && issquare(o*(a + 3*b)/(dl(b)*4)) && issquare(o*(a - 3*b)/(dl(b)*(-2)));
{
my(cnt = 0, W7 = vector(55));
forstep (n = 1, 55, 2, W7[n] = signedroots(n, Mod(1,7)));
forstep (a = 1, 55, 2, forstep (b = 1, 27, 2,
  if (gcd(a, b) > 1, next);
  my(dy = dyadic(a, b, 1), res, want);
  ok((dy != 0) == (a % 8 == 1 || a % 8 == 7), Str("dyadic admissibility ", a, ",", b));
  if (dy == 0, next);
  ok(dy[2] == dl(b), Str("unit delta_b ", a, ",", b));
  res = vecsort(apply(z -> lift(z), discs(a, b, 1, dy[2], 7, W7[a], W7[b])[1]));
  want = concat(if (Bcrit(a, b), [0], []), if (Bcrit(b, a), [1, 6], []));
  ok(res == want, Str("criterion at 7 ", a, ",", b, " ", res, " ", want));
  cnt++));
print("   ", cnt, " dyadically admissible coprime pairs (a < 56, b < 28): the residue test at 7 equals the criterion");
}

print("== 6. Boundary values: Pell indices and the three reversed-only profiles ==");
{
\\ at d = 0 the pair is (1, q): for a Pell index (2q^2 - 1 a square) the unit twist is a square in Q(sqrt 2)
my(pell = List());
forstep (q = 1, 6000, 2, if (issquare(2*q^2 - 1),
  listput(pell, q);
  ok(q % 4 == 1 && issqK(2*q - 1, 1 - q), Str("Pell unit q=", q));
  ok(q % 28 == 1 || q % 28 == 5, Str("Pell class q=", q))));
print("   Pell indices below 6000: ", Vec(pell), ": (1 + q sqrt2)/(1 + sqrt2) is a square in Q(sqrt 2), q = 1 mod 4, q = 1 or 5 mod 28");
\\ reversed-only profiles (0,7,17), (0,23,65), (0,49,41): a = right entry (central multiple), b = middle entry
my(rev = [[17, 7], [65, 23], [41, 49]], cnt = 0);
for (i = 1, #rev, my(a = rev[i][1], b = rev[i][2], dy = dyadic(a, b, 1));
  ok(issquare(2*a^2 - b^2) && !issquare(2*b^2 - a^2) && dy != 0, "reversed boundary");
  forprime (p = 5, 100, if (p % 8 == 1 || p % 8 == 7,
    my(res = discs(a, b, 1, dy[2], p, signedroots(a, Mod(1,p)), signedroots(b, Mod(1,p)))[1]);
    ok(#select(z -> z == 1 || z == -1, res) == 2, Str("d = +-1 at the split prime ", p, " for ", rev[i])); cnt++)));
print("   reversed-only profiles: d = 1 and d = -1 pass all three columns at every split prime below 100 (", cnt, " cases)");
}

print(if (bad, Str(bad, " FAILURES"), "ALL PASS"));
