\\ Referee: PART4 §4, the elliptic quotients over K = Q(i) at norms 13 and 17.
\\ gp -q -s 1G part4_elliptic.gp < /dev/null
\\ Curves are built from the stated factors via the classical invariants of y^2 = quartic
\\ (Jacobian Y^2 = X^3 - 27 I X - 27 J), not from the report's cubic formula.
FAILED = 0;
check(name, ok) = print(if(ok, "OK   ", "FAIL "), name); if(!ok, FAILED++);
vars_first = ['T, 'x, 'X, 'z];
wv = varlower("w");
K = nfinit(wv^2 + 1);
ii = Mod(wv, wv^2 + 1);
E1 = ellinit([0,0,0,-1,0]);

f13 = 'T^3 - (11+10*ii)*'T^2 + (7+4*ii)*'T + 3 - 2*ii;
f17 = 'T^4 + (12-20*ii)*'T^3 + (-10+28*ii)*'T^2 + (-20-12*ii)*'T + 1 + 4*ii;

\\ 0. the factors divide the reversed division polynomials in the Weber coordinate T = 1/x^2
revpsi(n) = { my(P = substpol(elldivpol(E1, n), 'x^2, 'X)); Polrev(Vec(P), 'T) };
check("f13 divides the reversed psi_13 (in T = 1/x^2) over Q(i)", (revpsi(13) * Mod(1, wv^2+1)) % f13 == 0);
check("f17 divides the reversed psi_17 (in T = 1/x^2) over Q(i)", (revpsi(17) * Mod(1, wv^2+1)) % f17 == 0);

\\ 1. the four genus-one curves and their Jacobians
inv(q) = { my(a = polcoef(q,4,'T), b = polcoef(q,3,'T), c = polcoef(q,2,'T), d = polcoef(q,1,'T), e = polcoef(q,0,'T));
  [12*a*e - 3*b*d + c^2, 72*a*c*e + 9*b*c*d - 27*a*d^2 - 27*e*b^2 - 2*c^3] };
rev(q, deg) = 'T^deg * subst(q, 'T, 1/'T);
curves = [["norm 13 direct", f13 / polcoef(f13,0,'T)], ["norm 13 reciprocal", rev(f13,3)], ["norm 17 direct", f17 / polcoef(f17,0,'T)], ["norm 17 reciprocal", rev(f17,4)]];
J = vector(4, k, my(IJ = inv(curves[k][2])); ellinit([0,0,0,-27*IJ[1],-27*IJ[2]], K));

\\ 2. torsion (PARI elltors over the number field) and independent good-reduction counts
redcount(E, p, r) = {       \\ #E(F_p) at the prime (p, w - r) of Z[i], p = 1 mod 4
  my(a4 = subst(lift(E.a4), wv, r) * Mod(1,p), a6 = subst(lift(E.a6), wv, r) * Mod(1,p), n = 1);
  for (x = 0, p-1, my(v = x^3 + a4*x + a6); n += if(v == 0, 1, if(issquare(v), 2, 0)));
  n };
{
  for (k = 1, 4,
    my(E = J[k], t = elltors(E)[1], orders = []);
    forprime (p = 5, 100, if (p % 4 == 1,
      foreach (polrootsmod(x^2+1, p), r0, my(r = lift(r0));
        my(D = subst(lift(norm(E.disc)), wv, 0));
        if (idealval(K, E.disc, idealprimedec(K, p)[1]) == 0 && idealval(K, E.disc, idealprimedec(K, p)[2]) == 0,
          orders = concat(orders, redcount(E, p, r))))));
    my(g = 0); foreach (orders, n, g = gcd(g, n));
    check(Str(curves[k][1], ": elltors order ", t, "; gcd of #E(F_v) at good split primes v | p <= 100: ", g),
          t == if(k <= 2, 1, 2) && g == t));
}

\\ 3. root numbers (PARI ellrootno over the number field) and points
{
  for (k = 1, 4, print("     ", curves[k][1], ": conductor norm ", idealnorm(K, ellglobalred(J[k])[1]),
                       ", root number ", ellrootno(J[k])));
}
\\ a point of each Jacobian, by search over small Gaussian abscissae (x = a + b i)
findpt(E, B) = {
  for (a = -B, B, for (b = -B, B, my(x = a + b*ii, v = x^3 + E.a4*x + E.a6);
    if (v == 0, next);
    my(r = nfroots(K, 'z^2 - lift(v)));
    if (#r, return([x, Mod(r[1], wv^2+1)]))));
  [] };
{
  \\ norm 13: the cubic W^2 = g(T) is itself a Weierstrass curve; X = c3 T, Y = c3 W gives
  \\ Y^2 = X^3 + c2 X^2 + c1 c3 X + c0 c3^2 with the point (0, c3) above T = 0 (g(0) = 1).
  for (k = 1, 2,
    my(g = curves[k][2], c3 = polcoef(g,3,'T), c2 = polcoef(g,2,'T), c1 = polcoef(g,1,'T), c0 = polcoef(g,0,'T));
    my(M = ellinit([0, c2, 0, c1*c3, c0*c3^2], K), P = [0, c3]);
    check(Str(curves[k][1], ": g(0) = 1, (0, c3) lies on the cubic model, same j as the invariant Jacobian, torsion ",
              elltors(M)[1], ", so (0, c3) has infinite order"),
          c0 == 1 && ellisoncurve(M, P) && M.j == J[k].j && elltors(M)[1] == 1));
}

\\ 4. norm 17: a complete 2-isogeny descent over Z[i], written here
\\ y^2 = x (x^2 + A x + B) after moving a K-rational 2-torsion point to 0.
gauss_sq(z) = #nfroots(K, 'z^2 - lift(z)) > 0;
\\ local solubility of N^2 = b1 M^4 + A M^2 e^2 + b2 e^4 at a split odd prime (p, i -> r), precision p^kk
loc_odd(b1, A, b2, p, r, kk) = {
  my(m = p^kk, c = [subst(lift(b1),wv,r), subst(lift(A),wv,r), subst(lift(b2),wv,r)]);
  my(test(M, e) = my(v = c[1]*M^4 + c[2]*M^2*e^2 + c[3]*e^4, w = v % m);
    if (w == 0, return(1));
    my(t = valuation(w, p)); if (t % 2, return(0)); issquare(Mod(w / p^t, p)));
  for (e = 0, m - 1, if (test(1, e), return(1)));
  for (M = 0, m/p - 1, if (test(p*M, 1), return(1)));
  0 };
\\ at the prime 1 + i: Gaussian residues modulo 2^mm (projective chart), square test via residues mod 8
sq8 = Set(); for (x = 0, 7, for (y = 0, 7, if ((x + y) % 2, sq8 = setunion(sq8, [[(x^2 - y^2) % 8, (2*x*y) % 8]]))));
loc_two(b1, A, b2, mm) = {
  my(m = 2^mm, C = [lift(b1), lift(A), lift(b2)]);
  my(comp(z) = [subst(z, wv, 0), polcoef(z, 1, wv)]);
  my(c = apply(comp, C));
  my(gm(u, v) = [u[1]*v[1] - u[2]*v[2], u[1]*v[2] + u[2]*v[1]]);
  my(test(M, e) =
    my(M2 = gm(M, M), e2 = gm(e, e), M4 = gm(M2, M2), e4 = gm(e2, e2), Me = gm(M2, e2));
    my(v = gm(c[1], M4) + gm(c[2], Me) + gm(c[3], e4));
    v = [v[1] % m, v[2] % m];
    if (v == [0, 0], return(1));
    my(nv = valuation(v[1]^2 + v[2]^2, 2));
    if (nv > mm, return(1));                         \\ precision exhausted: count as soluble
    if (nv % 2, return(0));
    \\ divide by (2i)^(nv/2) = pi^nv
    my(u = v); for (s = 1, nv/2, u = [u[2] / 2, -u[1] / 2]);  \\ u / (2i)
    if (mm - nv/2 < 3, return(1));
    setsearch(sq8, [u[1] % 8, u[2] % 8]) > 0);
  for (x = 0, m - 1, for (y = 0, m - 1, if (test([1, 0], [x, y]), return(1))));
  for (x = 0, m - 1, for (y = 0, m - 1, if ((x + y) % 2 == 0, if (test([x, y], [1, 0]), return(1)))));
  0 };
glob(b1, A, b2, Bd) = {
  for (m1 = -Bd, Bd, for (m2 = -Bd, Bd, for (e1 = -Bd, Bd, for (e2 = 0, Bd,
    my(M = m1 + m2*ii, e = e1 + e2*ii);
    if (M == 0 && e == 0, next);
    my(v = b1*M^4 + A*M^2*e^2 + b2*e^4);
    if (v != 0 && gauss_sq(v), return([M, e]))))));
  [] };
Kb = bnfinit(wv^2 + 1);
emb(pr) = { my(rr = -1); foreach (polrootsmod('z^2+1, pr.p), r0, if (idealval(K, wv - lift(r0), pr) > 0, rr = lift(r0))); rr };
\\ descent on y^2 = x(x^2 + A x + B) with A, B in Z[i]; bad primes are those over 2 B (A^2 - 4B), all split or 2 here
descent2(A, B, name) = {
  my(Bp = A^2 - 4*B);
  my(fa = idealfactor(K, lift(2*B*Bp)), bad = vector(#fa~, j, fa[j,1]));
  foreach (bad, pr, if (pr.p != 2 && emb(pr) < 0, error("inert bad prime: not handled")));
  my(sizes = [], upper = []);
  foreach ([[A, B], [-2*A, Bp]], AB,
    my(a = AB[1], b = AB[2], fb = idealfactor(K, lift(b)), gens = [ii]);
    for (j = 1, #fb~, gens = concat(gens, Mod(nfbasistoalg(K, bnfisprincipal(Kb, fb[j,1])[2]), wv^2+1)));
    my(classes = [], img = 0, sel = 0);
    forvec (ex = vector(#gens, j, [0, 1]),
      my(b1 = prod(j = 1, #gens, gens[j]^ex[j]), b2 = b / b1);
      my(witness = glob(b1, a, b2, 5));
      my(ok = 1);
      foreach (bad, pr, if (!ok, break);
        ok = if (pr.p == 2, loc_two(b1, a, b2, 6), loc_odd(b1, a, b2, pr.p, emb(pr), 3)));
      if (#witness, img++);
      if (ok, sel++);
      if (#witness && !ok, error("witness contradicts local insolubility"));
      classes = concat(classes, [[lift(b1), if(#witness, witness, "-"), ok]]));
    sizes = concat(sizes, img); upper = concat(upper, sel);
    print("     ", name, ", isogeny with (A,B) = ", [lift(a), lift(b)], ":");
    foreach (classes, c, print("        class ", c[1], ": global witness [M,e] = ", c[2], ", locally soluble at 2 and above 17: ", c[3])));
  my(lg(n) = my(t = valuation(n, 2)); if (n != 2^t, error("not a group")); t);
  [lg(sizes[1]) + lg(sizes[2]) - 2, lg(upper[1]) + lg(upper[2]) - 2] };
{
  my(rho = 1 + 4*ii, models = [[ii*rho^2, -ii*rho^3], [ii*rho, -ii*rho]]);
  for (k = 3, 4,
    my(AB = models[k-2], M = ellinit([0, AB[1], 0, AB[2], 0], K));
    my(ratio = (M.c6 * J[k].c4) / (J[k].c6 * M.c4));
    check(Str(curves[k][1], ": the report's model y^2 = x(x^2 + A x + B) is isomorphic over Q(i) to the invariant Jacobian (equal j, untwisted)"),
          M.j == J[k].j && #nfroots(K, 'z^2 - lift(ratio)) > 0);
    my(r = descent2(AB[1], AB[2], curves[k][1]));
    check(Str(curves[k][1], ": 2-isogeny descent over Q(i): rank between ", r[1], " and ", r[2]),
          r[1] == r[2] && r[1] == if(k == 3, 1, 2)));
}
print(if(FAILED, Str("part4_elliptic.gp: ", FAILED, " FAILURES"), "part4_elliptic.gp: all checks passed"));
quit;
