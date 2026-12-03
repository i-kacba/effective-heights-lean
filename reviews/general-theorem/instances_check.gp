\\ Independent checks for the referee report on general/theorem/INSTANCES.md.
\\ PARI/GP 2.17.4.  Run from this folder:  nice -n 19 gp -q < instances_check.gp > instances_check.out
\\ Normalisation: PARI's ellheight is twice the report's canonical height; heights are divided by 2.
default(parisize, 128*10^6); default(parisizemax, 10^9);
\p 50
ok = 1;
fail(s) = ok = 0; print("FAIL: ", s);
hq(q) = log(max(abs(numerator(q)), denominator(q)));
sixfree(d) = my(f = factor(abs(d))); for (i = 1, matsize(f)[1], if (f[i,2] >= 6, return(0))); 1;
jeta(eta) = my(j = 0); while (2^-j*(129 + 12*j) > 9*eta/10, j++); j;
\\ valuation of a rational function in r,t along a linear form L = a*r + b*t + c (a or b nonzero):
\\ substitute a point of the line plus 'x (the highest-priority variable) and take the 'x-adic valuation.
lval(f, L) = my(a = polcoef(L, 1, 'r), b = polcoef(polcoef(L, 0, 'r), 1, 't), c = polcoef(polcoef(L, 0, 'r), 0, 't)); if (a != 0, valuation(subst(f, 'r, (-b*'t - c + 'x)/a), 'x), valuation(subst(f, 't, (-c + 'x)/b), 'x));
rval(f, L) = lval(f, L);

print("== 1. Cube model: common D, marks on y^2 = x^3 + 16D, fibre identity (C1), four-point completion ==");
\\ Real additive grids M_ij = P_i - Q_j > 0 with real cube roots c_ij.  Then u_ij = R_i C_j / c_ij^2,
\\ L_ij = (row-arm product + column-arm product of values) - M_ij * (magic sum), D = L^2 - 4u^3.
{
  my(worst = 0., cnt = 0);
  for (trial = 1, 200,
    my(Pv = vector(3, i, 10 + random(10^6)/10^4), Qv = vector(3, j, random(10^6)/10^5),
       M, c, u, Lc, Dv, s, t, A, mx, ys);
    M = matrix(3, 3, i, j, Pv[i] - Qv[j]);
    c = matrix(3, 3, i, j, M[i,j]^(1/3));
    s = sum(i = 1, 3, Pv[i] - Qv[i]);
    u = matrix(3, 3, i, j, prod(l = 1, 3, if (l == j, 1, c[i,l])) * prod(k = 1, 3, if (k == i, 1, c[k,j])));
    Lc = matrix(3, 3, i, j, prod(l = 1, 3, if (l == j, 1, M[i,l])) + prod(k = 1, 3, if (k == i, 1, M[k,j])) - M[i,j]*s);
    Dv = matrix(3, 3, i, j, Lc[i,j]^2 - 4*u[i,j]^3);
    for (i = 1, 3, for (j = 1, 3, worst = max(worst, abs(Dv[i,j] - Dv[1,1])/abs(Dv[1,1]))));
    \\ (C1): A_ij(t)/A_11(t) = (c_ij/c_11)^6 with t = 4u^3/D
    t = matrix(3, 3, i, j, 4*u[i,j]^3/Dv[1,1]);
    A = matrix(3, 3, i, j, prod(l = 1, 3, t[i,l]) * prod(k = 1, 3, t[k,j]) / t[i,j]);
    for (i = 1, 3, for (j = 1, 3, worst = max(worst, abs(A[i,j]/A[1,1]/(c[i,j]/c[1,1])^6 - 1))));
    cnt++);
  print(cnt, " real grids: common D and (C1) hold to relative error ", worst);
  if (worst > 1e-30, fail("cube model / (C1)"));
}
\\ (C1) as an exact identity for an arbitrary array of nonzero rationals and arbitrary D
{
  for (trial = 1, 50,
    my(c = matrix(3, 3, i, j, (1 + random(50))/(1 + random(50))), Dq = (random(200) - 100) || 7,
       u, t, A, R, C);
    R = vector(3, i, prod(l = 1, 3, c[i,l])); C = vector(3, j, prod(k = 1, 3, c[k,j]));
    u = matrix(3, 3, i, j, R[i]*C[j]/c[i,j]^2);
    t = matrix(3, 3, i, j, 4*u[i,j]^3/Dq);
    A = matrix(3, 3, i, j, prod(l = 1, 3, t[i,l]) * prod(k = 1, 3, t[k,j]) / t[i,j]);
    for (i = 1, 3, for (j = 1, 3, if (A[i,j]/A[1,1] != (c[i,j]/c[1,1])^6, fail("(C1) exact")))));
  print("(C1) exact on 50 random rational arrays");
}
\\ Packet completion y_c = (-16d - y_a y_b)/(y_a + y_b) and y_a + y_b = -8c^3 for a line (a,b,c)
{
  my(cnt = 0);
  for (trial = 1, 200,
    my(a = random(100) + 1, b = random(100) + 1, cc = random(100) + 1, Dd, ya, yb, yc);
    Dd = (a^3 - b^3 - cc^3)^2 - 4*b^3*cc^3;
    if (Dd == 0, next);
    ya = 4*(a^3 - b^3 - cc^3); yb = 4*(b^3 - cc^3 - a^3); yc = 4*(cc^3 - a^3 - b^3);
    if (ya + yb != -8*cc^3 || yc != (-16*Dd - ya*yb)/(ya + yb), fail("packet completion"));
    if ((4*b*cc)^3 + 16*Dd != ya^2, fail("packet mark"));
    cnt++);
  print(cnt, " lines: packet completion formula and y_a + y_b = -8c^3 hold exactly");
}

print("\n== 2. Height floor M(x) and the ratio 339 ==");
{
  my(xs = 36*(0.074 + 0.265), Mx = (x) -> max(0.074, x/36 - 0.265), worst1 = 1e9, worst2 = 0.);
  forstep (x = 0, 400, 1/64, worst1 = min(worst1, Mx(x) - (1 + x)/200); worst2 = max(worst2, (2*x + 0.635)/Mx(x)));
  print("x_* = ", xs, ";  min_x [M(x) - (1+x)/200] = ", worst1, " (>= 0 required)");
  print("max_x (2x + 0.635)/M(x) = ", worst2, " (attained at x_*, < 339 required)");
  if (worst1 < 0 || worst2 >= 339, fail("floor/ratio"));
}

print("\n== 3. Rank bound R_d <= 16 + 8x: arithmetic and the descent inequality on small d ==");
{
  my(c0 = 12 + log(48)/log(3), c1 = 4/log(2) + 2/log(3));
  print("12 + log_3 48 = ", c0, ";  4/log 2 + 2/log 3 = ", c1);
  if (c0 >= 16 || c1 >= 8, fail("rank constants"));
}
\\ dim K(S,3) for a quadratic (or trivial) field: S-units mod cubes plus 3-rank of the S-class group.
dimS3(D, S) =
{
  my(bnf, su, r = 0, cl);
  if (issquare(D), \\ field Q: S-units {+-1} x primes of S, mod cubes
    return(#S));
  bnf = bnfinit(x^2 - D, 1);
  su = bnfsunit(bnf, concat(apply(p -> idealprimedec(bnf, p), S)));
  r = #su[1] + #bnf.fu + (bnf.tu[1] % 3 == 0);
  cl = su[5][2];
  r + #select(e -> e % 3 == 0, cl);
}
{
  my(cnt = 0, viol = 0, tight = 0);
  for (d = -120, 120,
    if (d == 0 || !sixfree(d), next);
    my(S = Set(concat([2, 3], if (abs(d) > 1, factor(abs(d))[,1]~, []))), rk, bnd);
    bnd = dimS3(core(-3*d), S) + dimS3(core(d), S);
    rk = ellrank(ellinit([0,0,0,0,16*d]))[2];
    cnt++; if (rk > bnd, viol++); if (rk == bnd, tight++);
    if (bnd > 16 + 8*log(abs(d)), fail(Str("16+8x at d=", d))));
  print(cnt, " sixth-power-free d in [-120,120]: ellrank upper bound exceeds dim K1(S,3)+dim K2(S,3) in ", viol, " cases (equality in ", tight, ")");
  if (viol, fail("3-isogeny descent bound"));
}

print("\n== 4. Packing constants, (C2) exponent, choice of delta, boxes ==");
{
  my(g = [1, 4/3, 2, 4, 8, 64/3, 64, 256], bad = 0);
  print("2*sqrt(600) = ", 2*sqrt(600), " < 49");
  if (2*sqrt(600) >= 49, fail("49"));
  \\ monotonicity of f(x) = x log(1 + c/sqrt x): f'(x) = log(1+y) - y/(2(1+y)), y = c/sqrt x
  my(y = 1e-3); while (y < 1e6, if (log(1 + y) - y/(2*(1 + y)) <= 0, bad++); y *= 1.01);
  print("f' > 0 on a geometric grid of y in [1e-3, 1e6]: ", if (bad, "FAIL", "yes"));
  if (bad, fail("monotone"));
  for (j = 0, 60, my(del = 2^-j, ex = del*(1 + 32*log(1 + 49/sqrt(del))));
    if (ex > del*(129 + 12*j), fail(Str("exponent bound j=", j))));
  print("delta[1+32 log(1+49/sqrt(delta))] <= 2^-j (129+12j) for j = 0..60");
  print("eta = 1/10 -> j = ", jeta(1/10), ", delta = 1/", 2^jeta(1/10));
  my(B4 = sqrtint(floor(g[4]*(339*2^jeta(1/10))^4)));
  print("B_4(1/10) = floor((gamma_4 * 339 * 4096)^2) = ", B4);
  if (B4 != 3856108879872, fail("B4"));
  print("degree constant 81*6^2*12/(2*3) = ", 81*36*12/6);
  if (81*36*12/6 != 5832, fail("5832"));
}

print("\n== 5. Squares: recovery (S1) as rational-function identities; geometric integrality of W ==");
{
  my(R = vector(3, i, 'r + (i-2)*'t), C = vector(3, j, ('r + (j-2))/'t), U = [ 'r/('t - 1), 'r/('t + 1) ], sg = [-1, 1], n = 0);
  for (i = 1, 3, for (k = i+1, 3, if ((R[k] - R[i])/(k - i) != 't, fail("rows")); n++));
  for (j = 1, 3, for (k = j+1, 3, if ((k - j)/(C[k] - C[j]) != 't, fail("cols")); n++));
  for (i = 1, 3, for (j = 1, 3, if ((R[i] + (j-2))/(C[j] + (i-2)) != 't, fail("mixed")); n++));
  for (s = 1, 2, for (i = 1, 3, if ((R[i] - sg[s]*U[s])/(U[s] + (i-2)) != 't, fail("diag-row")); n++);
                 for (j = 1, 3, if ((sg[s]*U[s] + (j-2))/(C[j] - U[s]) != 't, fail("diag-col")); n++));
  if ((U[1] + U[2])/(U[1] - U[2]) != 't, fail("diag-diag")); n++;
  print(n, " pair formulas recover t as exact rational functions (r follows linearly)");
  \\ radicands X^3 - X: exponent vectors over F_2 on the irreducible factors
  my(rad = concat(concat(apply(X -> X^3 - X, R), apply(X -> X^3 - X, C)), apply(X -> X^3 - X, U)),
     irr = concat(concat(vector(9, k, 'r + ((k-1)\3 - 1)*'t + ((k-1)%3 - 1)), ['t, 't - 1, 't + 1]), []), Mx);
  for (k = 1, 8, my(g = rad[k]); for (a = 1, #irr, g = g / irr[a]^rval(rad[k], irr[a])); if (poldegree(numerator(g), 'r) + poldegree(numerator(g), 't) + poldegree(denominator(g), 'r) + poldegree(denominator(g), 't) > 0, fail("unexpected factor")));
  Mx = matrix(#irr, 8, a, k, rval(rad[k], irr[a]) % 2);
  print("F_2-rank of the radicand exponent vectors: six marks ", matrank(Mod(Mx[,1..6],2)), "/6, eight marks ", matrank(Mod(Mx,2)), "/8");
  if (matrank(Mod(Mx[,1..6],2)) != 6 || matrank(Mod(Mx,2)) != 8, fail("W integrality"));
}

print("\n== 6. Squares: height inputs on actual square progressions ==");
\\ Lines u^2, v^2, w^2 with step a: point (v^2, uvw) on y^2 = x^3 - a^2 x, a double; X = v^2/a = A/B on E.
{
  my(cnt = 0, worstU = -1e9, worstL = 1e9);
  for (p = 1, 40, for (q = 1, 40,
    if (gcd(p, q) != 1 || p == q, next);
    \\ parametrize u = p^2 - 2pq - q^2, v = p^2 + q^2, w = p^2 + 2pq - q^2 (a three-term AP of squares)
    my(uu = abs(p^2 - 2*p*q - q^2), vv = p^2 + q^2, ww = abs(p^2 + 2*p*q - q^2), a, n, Ea, Pt, hh, X);
    a = vv^2 - uu^2; if (a <= 0 || ww^2 - vv^2 != a || uu*vv*ww == 0, next);
    Ea = ellinit([0,0,0,-a^2,0]); Pt = [vv^2, uu*vv*ww];
    if (!ellisoncurve(Ea, Pt), fail("AP point"));
    hh = ellheight(Ea, Pt)/2; X = vv^2/a; n = core(a);
    worstU = max(worstU, hh - log(numerator(X) + denominator(X))/2);
    worstL = min(worstL, hh - (log(n)/2 + 5/4*log(2)));
    cnt++));
  print(cnt, " square progressions: max [hhat - log(A+B)/2] = ", worstU, " (< 0 required)");
  print("                       min [hhat - (log n /2 + 5/4 log 2)] = ", worstL, " (>= 0 required for doubles)");
  if (worstU >= 0 || worstL < 0, fail("square heights"));
  if (((X) -> (X^2 + 1)^2 - 4*X*(X^2 - 1) - (X^2 - 2*X - 1)^2)('X) != 0, fail("duplication identity"));
  print("(X^2+1)^2 - 4X(X^2-1) = (X^2-2X-1)^2 identically, so doubles of X > 1 stay > 1");
}
{
  my(dstar = 4/(41*sqrt(3)), g2 = 2/sqrt(3));
  print("\ndelta_* = 4/(41 sqrt 3) = ", dstar, ";  2*gamma_2/delta_* = ", 2*g2/dstar, " -> strict box 40");
  print("eta = 1/10 square box: ceil(4/(sqrt 3 * (1/20))) - 1 = ", ceil(4/(sqrt(3)/20)) - 1);
  if (ceil(4/(sqrt(3)/20)) - 1 != 46, fail("46"));
}

print("\n", if (ok, "PASS", "FAIL"));
