\\ Review of squares/sector23/PART3.md, claim (i): the individual assertions of the unit descent
\\ tested on genuine rational data.
\\ Run from the repository root:  gp -fq reviews/squares-sector23/part3_rational.gp < /dev/null
read("reviews/squares-sector23/part3_lib.gp");
default(parisizemax, 2000000000);
bad = 0;
ok(c, s) = if (!c, bad++; print("FAIL: ", s));
QMAX = 13;
W = vector(QMAX);
forstep (n = 1, QMAX, 2, W[n] = signedroots(n, 1));

\\ homogeneous integer values [B, A_{-1}, A_0, A_1] of index n at d = u/v (lowest terms)
homvals(n, u, v) = my(r = (n^2-1)/4); if (u == 0, [n, 1, 1, 1] * v^(2*r), vector(4, k, u^(2*r) * subst(W[n][k], 'x, v/u)));

print("== A. Rational doubles P and their multiples qP on congruent-number curves ==");
\\ P = (b^2, abc) on E_D for a three-term progression of squares a^2, b^2, c^2 with difference D.
{
my(prog = [[1,5,7],[7,13,17],[17,25,31],[23,37,47],[127,145,161],[1,29,41],[7,17,23],[31,41,49],[47,65,79]],
   idn = 0, cop = 0, res8 = 0, fac = 0, sq = 0, unit = 0);
for (i = 1, #prog,
  my(a = prog[i][1], b = prog[i][2], c = prog[i][3], D = b^2 - a^2, E, P, d, u, v);
  if (c^2 - b^2 != D, error("not a progression"));
  E = ellinit([-D^2, 0]); P = [b^2, a*b*c];
  if (!ellisoncurve(E, P), error("not on the curve"));
  d = D / b^2; u = numerator(d); v = denominator(d);
  ok(u % 8 == 0 && v % 2 == 1, Str("dyadic shape of d, row ", i));
  forstep (q = 3, QMAX, 2,
    my(Q = ellmul(E, P, q), hv = homvals(q, u, v), V = hv[1]);
    ok(V % 8 == q % 8, Str("V mod 8, ", prog[i], " q=", q));
    for (j = -1, 1,
      my(h = -j, U = hv[h + 3], M = 2*V^2 - U^2, F, cell);
      \\ (x(qP) + jD) / (x(P) + jD) = (A_{q,h}/B_q)^2 at h = -j
      ok((Q[1] + j*D) / (P[1] + j*D) == (U/V)^2, Str("square ratio ", prog[i], " q=", q, " j=", j)); idn++;
      \\ the reflected cell 2x(P) - x(qP) + jD
      cell = 2*P[1] - Q[1] + j*D;
      ok(cell / (P[1] + j*D) == M / V^2, Str("reflected cell ", prog[i], " q=", q, " j=", j)); idn++;
      ok(gcd(U, V) == 1, Str("coprime ", prog[i], " q=", q, " j=", j)); cop++;
      ok(U % 8 == 1, Str("U mod 8 ", prog[i], " q=", q, " j=", j)); res8++;
      \\ coprimality and oddness force every prime of 2V^2 - U^2 to be +-1 modulo 8
      F = factor(abs(M), 10^5)[, 1];
      for (k = 1, #F, if (F[k] < 10^5, ok(F[k] % 8 == 1 || F[k] % 8 == 7, Str("prime ", F[k], " of 2V^2-U^2")); fac++));
      if (M > 0 && issquare(M),
        sq++;
        \\ hypotheses of the descent hold in this column: the unit twist must be a square
        ok(issqK((2*V - U)*dl(q), (U - V)*dl(q)), Str("unit twist ", prog[i], " q=", q, " j=", j)); unit++))));
print("   ", #prog, " base points, q = 3..", QMAX, ": ", idn, " exact identities, ", cop, " coprimality checks, ",
      res8, " residues modulo 8, ", fac, " small prime factors of 2V^2-U^2 all +-1 mod 8");
print("   columns in which the reflected cell is a rational square: ", sq, " (unit twist tested there: ", unit, ")");
}

print("== B. Index 3, middle column: the rank-one curve  W^2 = 2 B_3(T)^2 - A_3(T)^2,  T = d^2 ==");
\\ A_3 = 1 + 6T - 3T^2, B_3 = 3 - 6T - T^2 (from the group law, checked here against the general routine).
A3 = 1 + 6*'T - 3*'T^2; B3 = 3 - 6*'T - 'T^2;
ok(subst(polrecip(W[3][3]), 'x, 'y) == subst(A3, 'T, 'y^2) && subst(polrecip(W[3][1]), 'x, 'y) == subst(B3, 'T, 'y^2), "A_3, B_3");
f3 = 2*B3^2 - A3^2;
\\ Weierstrass model through the rational point (T, W) = (1, 4):  T = 1 + 1/s,  y = W s^2,
\\ y^2 = g(s) = 16 s^4 + b s^3 + c s^2 + d s + e;  u = y - (4 s^2 + (b/8) s);  X = 8u - c',  Y = X s.
\\ The cubic is  Y^2 + Y (b (X + c')/(2a^2) - d) + X ((X + c')^2/(4a^2) - e) = 0  with a = 4;
\\ X = -4a^2 xx, Y = 4a^2 et puts it in Weierstrass form.
g3 = numerator(subst(f3, 'T, 1 + 1/'s) * 's^4);
qa = 4; qb = polcoeff(g3, 3); qc = polcoeff(g3, 2); qd = polcoeff(g3, 1); qe = polcoeff(g3, 0);
ok(polcoeff(g3, 4) == qa^2, "leading coefficient");
qcp = qc - qb^2/(4*qa^2);
G3 = ('Y^2 + 'Y*(qb*('X + qcp)/(2*qa^2) - qd) + 'X*(('X + qcp)^2/(4*qa^2) - qe));
G3 = subst(subst(G3, 'X, -4*qa^2*'xx), 'Y, 4*qa^2*'et) / (16*qa^4);
ok(polcoeff(polcoeff(G3, 0, 'et), 3, 'xx) == -1 && polcoeff(G3, 2, 'et) == 1, "Weierstrass shape");
E3 = ellinit([polcoeff(polcoeff(G3, 1, 'et), 1, 'xx), -polcoeff(polcoeff(G3, 0, 'et), 2, 'xx), polcoeff(polcoeff(G3, 1, 'et), 0, 'xx), -polcoeff(polcoeff(G3, 0, 'et), 1, 'xx), -polcoeff(polcoeff(G3, 0, 'et), 0, 'xx)]);
\\ back to T; 0 for the points where the chart is undefined
back3(Pt) =
{
  my(X, Y, s, u, y, T);
  if (#Pt < 2, return(0));
  X = -4*qa^2*Pt[1]; Y = 4*qa^2*Pt[2];
  if (X == 0 || Y == 0, return(0));
  s = Y / X; u = (X + qcp)/(2*qa); y = u + qa*s^2 + qb*s/(2*qa);
  T = 1 + 1/s;
  if (subst(f3, 'T, T) != (y/s^2)^2, error("back-substitution"));
  T;
}
KMAX = 150;
{
my(rk = ellrank(E3), gen, tor = elltors(E3), pts = List(), seen = Map(), tp, direct, miss = 0);
ok(rk[1] == 1 && rk[2] == 1, "rank one");
gen = ellsaturation(E3, rk[4], 100)[1];
print("   Weierstrass model ", E3[1..5], ", rank ", rk[1], ", torsion ", tor[2], ", generator of height ", precision(ellheight(E3, gen), 9));
tp = concat([[0]], if (#tor[3], vector(tor[2][1] - 1, k, ellmul(E3, tor[3][1], k)), []));
for (k = -KMAX, KMAX, for (j = 1, #tp,
  my(T = back3(elladd(E3, ellmul(E3, gen, k), tp[j])));
  if (T != 0 && !mapisdefined(seen, T), mapput(seen, T, 1); listput(pts, T))));
\\ the small points found by a direct search must all be among them
direct = Set(apply(z -> z[1], hyperellratpoints(f3, 20000)));
for (i = 1, #direct, if (!mapisdefined(seen, direct[i]) && direct[i] != 1, miss++));
print("   ", #pts, " distinct rational values of T from multiples |k| <= ", KMAX, " and torsion; direct search to height 20000: ", #direct, " values, ", miss, " not in the list");
ok(miss == 0, "direct search inside the generated list");
my(n1 = 0, nd0 = 0, ndinf = 0, n7 = 0, comp0 = 0, maxdig = 0, vals = Map(), ks, npos = 0, pos4 = 0, n4 = 0);
for (i = 1, #pts,
  my(T = pts[i], up = numerator(T), vp = denominator(T), U = vp^2*subst(A3, 'T, T), V = vp^2*subst(B3, 'T, T), gg = gcd(U, V), sg);
  maxdig = max(maxdig, #digits(max(abs(up), vp)));
  ok(gg == 2^valuation(gg, 2), Str("odd common factor at T=", T));
  U /= gg; V /= gg;
  ok(issquare(2*V^2 - U^2), "on the curve");
  \\ general form of the unit statement: U odd, U = +-1 mod 8, |V| = 1 mod 4, and
  \\ (U + sqrt2 V)/(delta (1 + sqrt2)) is a square exactly for delta = sign V.
  sg = sign(V);
  ok(U % 2 == 1 && (U % 8 == 1 || U % 8 == 7) && (sg*V) % 4 == 1, Str("residues at T=", T));
  ok(issqK(sg*(2*V - U), sg*(U - V)) && !issqK(-sg*(2*V - U), -sg*(U - V)), Str("unit class at T=", T));
  n1++;
  if (sg > 0, npos++);
  if (up % 4 == 0, n4++; if (sg > 0, pos4++));
  if (up % 8 == 0 && vp % 2,
    \\ hypotheses of PART3 (T = d^2 with d in 8 Z_2; T in 8 Z_2 suffices): U = 1, V = 3 mod 8, unit delta_3 = -1
    nd0++;
    ok(gg == 1 && U % 8 == 1 && V % 8 == 3, Str("residues modulo 8 at T=", T));
    ok(sg == dl(3), Str("sign of V at T=", T));
    ok(issqK(dl(3)*(2*V - U), dl(3)*(U - V)), Str("unit twist with delta_3 at T=", T));
    if (T < 46/100, comp0++);
    if (vp % 7,
      forstep (t = -3, 3, 6, ok(issquare(Mod(1,7)*(U + t*V)/(dl(3)*(1 + t))), Str("residue at 7, T=", T)));
      ok(up % 7 != 0, Str("T = 0 mod 7 at T=", T)); n7++));
  \\ the reciprocal chart is the profile (0,1,3) (central mark = 3 times the outer one): there U = B_3 = 3 mod 8
  \\ fails the dyadic test, so no rational point may have 1/T in 8 Z_2.
  if (vp % 8 == 0 && up % 2, ndinf++));
print("   unit class = sign(V), U = +-1 mod 8, |V| = 1 mod 4, no odd common factor: ", n1, " points (up to ", maxdig, " digits)");
print("   points with T in 8 Z_2 (the hypotheses of the descent): ", nd0, "; unit delta_3 = -1 and V < 0 at each; residue test at 7 on ", n7);
print("   of these, on the real component through T = 0 (where B_3 > 0): ", comp0, " (predicted 0);  that component carries ", npos, " of the ", n1, " points");
print("   points with T in 4 Z_2: ", n4, ", of which with V > 0: ", pos4, " (predicted 0: |V| = 1 mod 4 and V = 3 mod 4)");
ok(pos4 == 0 && npos > 0, "sign of V on 4 Z_2");
print("   points with 1/T in 8 Z_2 (profile (0,1,3), dyadic test fails): ", ndinf, " (predicted 0)");
ok(comp0 == 0 && ndinf == 0, "predicted empty sets");
ok(nd0 > 0, "no point satisfied the hypotheses");
\\ 2-adic valuations seen, to show what the sample covers
for (i = 1, #pts, my(vv = valuation(pts[i], 2), cc = 0); mapisdefined(vals, vv, &cc); mapput(vals, vv, cc + 1));
ks = vecsort(Vec(vals));
print("   [v_2(T), count]: ", vector(#ks, i, [ks[i], mapget(vals, ks[i])]));
}

print("== C. Small rational points on further columns (direct search) ==");
{
my(tot = 0, list = List());
\\ index q, column h, as a curve in d: W^2 = 2 B_q(d)^2 - A_{q,h}(d)^2
forstep (q = 3, 7, 2, for (h = -1, 1,
  my(Bq = polrecip(W[q][1]), Aq = polrecip(W[q][h+3]), f = 2*Bq^2 - Aq^2, H = if (q == 3, 100000, if (q == 5, 20000, 5000)), pts);
  if (poldegree(Bq) != (q^2-1)/2 || poldegree(Aq) != (q^2-1)/2, error("degree"));
  pts = Set(apply(z -> z[1], hyperellratpoints(f, H)));
  for (i = 1, #pts,
    my(d = pts[i], u = numerator(d), v = denominator(d), r = (q^2-1)/4, U = v^(2*r)*subst(Aq, 'x, d), V = v^(2*r)*subst(Bq, 'x, d), gg = gcd(U, V), sg);
    ok(gg == 2^valuation(gg, 2), Str("odd common factor q=", q, " h=", h, " d=", d));
    U /= gg; V /= gg; sg = sign(V);
    if (2*V^2 - U^2 == 0, next);
    ok(U % 2 == 1 && (sg*V) % 4 == 1 && (U % 8 == 1 || U % 8 == 7), Str("residues q=", q, " h=", h, " d=", d));
    ok(issqK(sg*(2*V - U), sg*(U - V)) && !issqK(-sg*(2*V - U), -sg*(U - V)), Str("unit class q=", q, " h=", h, " d=", d));
    if (u % 8 == 0 && v % 2, ok(sg == dl(q), Str("delta_q q=", q, " h=", h, " d=", d)); listput(list, [q, h, d]));
    tot++)));
print("   q = 3, 5, 7, all three columns: ", tot, " point-column pairs, unit class = sign(V) at each");
print("   among them with d in 8 Z_2 (unit delta_q required and found): ", Vec(list));
}

print(if (bad, Str(bad, " FAILURES"), "ALL PASS"));
