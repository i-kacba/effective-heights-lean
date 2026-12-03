\\ Referee: PART5 §§1-2, elliptic Chabauty at the split prime 5 for the two rank-one curves over K = Q(i).
\\ Written independently of elliptic_chabauty*.py. Method:
\\  * exact formal group of each model over K (w(z), x = z/w, y = -1/w, invariant differential, log, exp),
\\  * for every residue class P0 + Z_5 [M]G (all j mod M and all torsion choices), the parameter T on
\\    P0 + Q as an exact Laurent/power series in z(Q) over K, embedded in both completions at 5,
\\  * z([k][M]G) = exp(k log z([M]G)) as a power series in k, composed, and the difference F(k) of the
\\    two embeddings expanded to k^(NS-1); Strassmann bound read from all computed coefficients,
\\  * every series checked against exact K-arithmetic at k = 1, 2, -1.
\\ gp -q -s 1G part5_chabauty.gp < /dev/null
FAILED = 0;
check(name, ok) = print(if(ok, "OK   ", "FAIL "), name); if(!ok, FAILED++);
vars_first = ['T, 'W, 'X, 'Y, 'q, 's, 'z, 'k];
wv = varlower("w");
K = nfinit(wv^2 + 1);
ii = Mod(wv, wv^2 + 1);
pi13 = 3 - 2*ii; rho = 1 + 4*ii;
f13 = 'T^3 - (11+10*ii)*'T^2 + (7+4*ii)*'T + 3 - 2*ii;
f17 = 'T^4 + (12-20*ii)*'T^3 + (-10+28*ii)*'T^2 + (-20-12*ii)*'T + 1 + 4*ii;
PREC = 40;      \\ 5-adic precision
NS = 24;        \\ series length in z and in k

\\ ---------------------------------------------------------------- 1. models, maps, points
A13 = [pi13*(-11-10*ii), pi13^2*(7+4*ii), pi13^4];       \\ [a2, a4, a6], a1 = a3 = 0
A17 = [ii*rho^2, -ii*rho^3, 0];
E13 = ellinit([0, A13[1], 0, A13[2], A13[3]], K);
E17 = ellinit([0, A17[1], 0, A17[2], A17[3]], K);
G13 = [0, pi13^2]; G17 = [4*ii, -2+8*ii]; tau = [0, 0];
cub(A, x) = x^3 + A[1]*x^2 + A[2]*x + A[3];
{check("E13 is W^2 = f13(T)/pi under X = pi T, Y = pi^2 W: X^3 + a2 X^2 + a4 X + a6 = pi^3 f13(X/pi)",
      cub(A13, 'X) == pi13^3 * subst(f13, 'T, 'X/pi13));}
check("f13 has constant term pi = 3-2i and f17 has constant term rho = 1+4i", polcoef(f13,0,'T) == pi13 && polcoef(f17,0,'T) == rho);
\\ quartic W^2 = f17(T)/rho = c4 T^4 + c3 T^3 + c2 T^2 + c1 T + 1
c4 = 1/rho; c3 = (12-20*ii)/rho; c2 = (-10+28*ii)/rho; c1 = (-20-12*ii)/rho;
quart(t) = c4*t^4 + c3*t^3 + c2*t^2 + c1*t + 1;
check("quartic coefficients are f17/rho", quart('T) == f17/rho);
cubic17(x) = x^3 + c2*x^2 + (c1*c3 - 4*c4)*x + c3^2 + c1^2*c4 - 4*c2*c4;
\\ (a) the substitution s = -2+4i + 16X/rho^2, q = 64Y/rho^3 maps E17 onto q^2 = cubic17(s)
{
  my(sX = -2+4*ii + 16*'X/rho^2, qY = 64*'Y/rho^3);
  check("s = -2+4i+16X/rho^2, q = 64Y/rho^3: q^2 - cubic17(s) = (64/rho^3)^2 (Y^2 - X(X^2 + i rho^2 X - i rho^3))",
        qY^2 - cubic17(sX) == (64/rho^3)^2 * ('Y^2 - cub(A17, 'X)));
}
\\ (b) T = (2q + c1 s + 2c3)/(s^2 - 4c4) with W = (s T^2 - c1 T - 2)/2 lands on the quartic, and the
\\     inverse s = (2(W+1) + c1 T)/T^2, q = (T(s^2-4c4) - c1 s - 2c3)/2 lands on the cubic: birational over K
{
  my(Tsq = (2*'q + c1*'s + 2*c3)/('s^2 - 4*c4), Wsq = ('s*Tsq^2 - c1*Tsq - 2)/2);
  my(num = numerator(Wsq^2 - quart(Tsq)));
  check("cubic -> quartic: W^2 - f17(T)/rho vanishes modulo q^2 - cubic17(s)",
        num % ('q^2 - cubic17('s)) == 0);
  my(sTW = (2*('W+1) + c1*'T)/'T^2, qTW = ('T*(sTW^2 - 4*c4) - c1*sTW - 2*c3)/2);
  my(num2 = numerator(qTW^2 - cubic17(sTW)), ev = 0, od = 0);
  \\ reduce in W by W^2 -> f17(T)/rho (T is gp's main variable, so % would divide in T)
  for (j = 0, poldegree(num2, 'W), my(c = polcoef(num2, j, 'W));
    if (j % 2, od += c * quart('T)^((j-1)/2), ev += c * quart('T)^(j/2)));
  check("quartic -> cubic: q^2 - cubic17(s) vanishes modulo W^2 - f17(T)/rho, and the T-formula returns T",
        ev == 0 && od == 0 && poldegree(num2, 'W) >= 1
        && simplify((2*qTW + c1*sTW + 2*c3)/(sTW^2 - 4*c4) - 'T) == 0);
}
T13(P) = if (#P == 1, "inf", P[1]/pi13);
T17(P) = {
  if (#P == 1, return(0));
  my(s = -2+4*ii + 16*P[1]/rho^2, q = 64*P[2]/rho^3, N = 2*q + c1*s + 2*c3, D = s^2 - 4*c4);
  if (D == 0, error("T17: pole on a K-point (impossible: 4c4 is not a square)"));
  N/D };
Q17 = elladd(E17, tau, ellneg(E17, G17));
{check("G13, G17, tau are on their curves; G13 and G17 have infinite order; torsion orders 1 and 2",
      ellisoncurve(E13, G13) && ellisoncurve(E17, G17) && ellisoncurve(E17, tau)
      && ellorder(E13, G13) == 0 && ellorder(E17, G17) == 0
      && elltors(E13)[1] == 1 && elltors(E17)[1] == 2);}
{check("T13(+-G13) = 0; T17(O) = T17(Q) = 0 with Q = tau - G17; Q has (s,q) = (-6-12i, -32-8i)",
      T13(G13) == 0 && T13(ellneg(E13, G13)) == 0 && T17([0]) == 0 && T17(Q17) == 0
      && -2+4*ii + 16*Q17[1]/rho^2 == -6-12*ii && 64*Q17[2]/rho^3 == -32-8*ii);}
{
  my(ok = 1);
  foreach ([G17, ellmul(E17, G17, 2), elladd(E17, G17, tau), ellmul(E17, G17, -3)], P,
    if (T17(elladd(E17, Q17, ellneg(E17, P))) != T17(P), ok = 0));
  check("T17(Q - P) = T17(P) on four sample points (the involution of the degree-two map)", ok);
}

\\ ---------------------------------------------------------------- 2. the two completions at 5
r1 = sqrt(-1 + O(5^PREC)); if (truncate(r1) % 5 != 2, r1 = -r1);
r2 = -r1;
RS = [r1, r2];
emb(c, r) = my(l = lift(c)); if (type(l) == "t_POL", subst(l, wv, r) + O(5^PREC), l + O(5^PREC));
red5(x) = Mod(truncate(x), 5);
v5(x) = valuation(x, 5);
\\ #E~(F_5) by direct count of the embedded model
redcount(A, r) = {
  my(a = apply(c -> red5(emb(c, r)), A), n = 1);
  for (x = 0, 4, my(v = cub(a, Mod(x, 5))); n += if (v == 0, 1, if (issquare(v), 2, 0)));
  n };
isformal(P, r) = #P == 1 || v5(emb(P[1], r)) < 0;
redorder(E, P, r) = { for (n = 1, 64, if (isformal(ellmul(E, P, n), r), return(n))); oo };
zz(P) = -P[1]/P[2];
{
  foreach ([[13, E13, A13, G13, 5], [17, E17, A17, G17, 4]], c,
    my(nm = c[1], E = c[2], A = c[3], G = c[4], M = c[5]);
    my(dv = apply(r -> v5(emb(E.disc, r)), RS), sz = apply(r -> redcount(A, r), RS), od = apply(r -> redorder(E, G, r), RS));
    my(H = ellmul(E, G, M), zH = apply(r -> emb(zz(H), r), RS));
    print("     E", nm, ": v_5(disc) = ", dv, ", #E~(F_5) = ", sz, ", order of G~ = ", od,
          ", z([", M, "]G) mod 25 = ", apply(t -> truncate(t) % 25, zH), ", h = z/5 mod 5 = ", apply(t -> (truncate(t)/5) % 5, zH));
    check(Str("E", nm, ": good reduction at both places, sizes and orders as in PART5, v(z([M]G)) = 1 at both places"),
          dv == [0, 0] && sz == if (nm == 13, [5, 5], [8, 4]) && od == [M, M] && apply(v5, zH) == [1, 1]
          && apply(t -> truncate(t) % 25, zH) == if (nm == 13, [20, 10], [5, 10])));
  my(o1 = redorder(E17, tau, r2), o2 = redorder(E17, elladd(E17, G17, tau), r2), o3 = redorder(E17, tau, r1), o4 = redorder(E17, elladd(E17, G17, tau), r1));
  check(Str("E17 at the place of size 4 (i = 3 mod 5): tau~ has order ", o1, ", G~ + tau~ has order ", o2,
            " (so neither G~ nor G~ + tau~ is a double there); at the size-8 place: ", o3, ", ", o4),
        o1 == 2 && o2 == 4);
}

\\ ---------------------------------------------------------------- 3. formal groups over K
formal(A, N) = {
  my(w = 'z^3 + O('z^(N+6)));
  for (j = 1, N + 4, w = 'z^3 + A[1]*'z^2*w + A[2]*'z*w^2 + A[3]*w^3 + O('z^(N+6)));
  my(x = 'z/w, y = -1/w, om = deriv(x, 'z)/(2*y));
  my(lg = intformal(om, 'z));
  [x, y, om, lg, serreverse(lg)] };
FG13 = formal(A13, NS + 4);
FG17 = formal(A17, NS + 4);
{check("invariant differentials start 1 + 0 z + a2 z^2 (a1 = a3 = 0) and are even",
      polcoef(FG13[3], 0, 'z) == 1 && polcoef(FG13[3], 2, 'z) == A13[1] && polcoef(FG13[3], 1, 'z) == 0
      && polcoef(FG17[3], 0, 'z) == 1 && polcoef(FG17[3], 2, 'z) == A17[1] && polcoef(FG13[3], 3, 'z) == 0);}
\\ point P0 + Q(z) as series in z, exact over K
translate(A, FG, P0) = {
  my(x = FG[1], y = FG[2]);
  if (#P0 == 1, return([x, y]));
  my(x0 = P0[1], y0 = P0[2], lam = (y - y0)/(x - x0), x3 = lam^2 - A[1] - x0 - x, y3 = -(lam*(x3 - x0) + y0));
  [x3, y3] };
embser(S, r) = { my(v = valuation(S, 'z), V = Vec(S)); 'z^v * Ser(apply(c -> emb(c, r), V), 'z) };
serval(S) = { my(m = oo); for (n = valuation(S,'z), valuation(S,'z) + #Vec(S) - 1, m = min(m, v5(polcoef(S, n, 'z)))); m };
\\ the chart function as a series in z: 'T' or 'inv' (1/T)
chartser(nm, XY, chart) = {
  my(Tz = if (nm == 13, XY[1]/pi13,
              my(s = -2+4*ii + 16*XY[1]/rho^2, q = 64*XY[2]/rho^3); (2*q + c1*s + 2*c3)/(s^2 - 4*c4)));
  if (chart == "T", Tz, 1/Tz) };
chartval(nm, P, chart) = {
  my(t = if (nm == 13, T13(P), T17(P)));
  if (chart == "T", t, if (t == "inf", 0, 1/t)) };

run(nm, E, A, FG, G, M, tors) = {
  my(H = ellmul(E, G, M), zH = zz(H), res = List());
  my(lam = apply(r -> subst(truncate(embser(FG[4], r)), 'z, emb(zH, r)), RS));
  my(zk = vector(2, j, subst(embser(FG[5], RS[j]), 'z, lam[j]*'k + O('k^NS))));
  print("     E", nm, ": log z([M]G) at the two places has valuations ", apply(v5, lam),
        "; lambda/5 mod 5 = ", apply(t -> (truncate(t)/5) % 5, lam));
  my(js = if (M == 5, [0, 1, -1, 2, -2], [0, 1, 2, -1]));
  foreach (tors, t, foreach (js, j,
    my(P0 = elladd(E, ellmul(E, G, j), t), tex = if (nm == 13, T13(P0), T17(P0)));
    my(charts = apply(r -> if (tex == "inf" || v5(emb(tex, r)) < 0, "inv", "T"), RS));
    my(XY = translate(A, FG, P0));
    my(ser = vector(2, s, embser(chartser(nm, XY, charts[s]), RS[s])));
    my(integral = serval(ser[1]) >= 0 && serval(ser[2]) >= 0 && valuation(ser[1],'z) >= 0 && valuation(ser[2],'z) >= 0);
    my(resid = vector(2, s, my(c0 = red5(polcoef(ser[s], 0, 'z))); if (charts[s] == "T", lift(c0), if (c0 == 0, "inf", lift(1/c0)))));
    my(lbl = Str(if (t == [0], "", "tau + "), "[", j, "]G"));
    if (!integral, check(Str("E", nm, " class ", lbl, ": chart series integral at both places"), 0); next);
    if (resid[1] != resid[2],
      listput(res, [lbl, resid, 0, -1, [], -1, "residues differ: no K-point with rational T in this class"]); next);
    \\ equal residues: F(k) = chart_1 - chart_2 along P0 + [k]H, and its Strassmann data
    my(F = subst(ser[1], 'z, zk[1]) - subst(ser[2], 'z, zk[2]));
    my(vals = vector(NS, n, v5(polcoef(F, n-1, 'k))), mv = vecmin(vals), Nst = 0);
    for (n = 1, NS, if (vals[n] == mv, Nst = n - 1));
    my(lead = vector(Nst + 1, n, (truncate(polcoef(F, n-1, 'k) / 5^mv)) % 5));
    \\ exact cross-check at k = 1, 2, -1
    my(agree = oo);
    foreach ([1, 2, -1], kk,
      my(P = elladd(E, P0, ellmul(E, H, kk)), cv = chartval(nm, P, charts[1]));
      my(ex = emb(cv, RS[1]) - emb(chartval(nm, P, charts[2]), RS[2]), sv = subst(truncate(F), 'k, kk));
      agree = min(agree, v5(ex - sv)));
    listput(res, [lbl, resid, 1, Nst, lead, mv, Str("chart ", charts, "; v_5 of the k-coefficients 0..", NS-1, ": ", vals,
                  "; min ", mv, ", attained last at k^", Nst, "; F/5^", mv, " mod 5 up to k^", Nst, ": ", lead,
                  "; series agrees with exact values at k = 1,2,-1 to 5^", agree)])));
  foreach (res, r, print("        ", r[1], ": residues ", r[2], ": ", r[7]));
  Vec(res) };

R13 = run(13, E13, A13, FG13, G13, 5, [[0]]);
R17 = run(17, E17, A17, FG17, G17, 4, [[0], tau]);
\\ summary checks against PART5's tables
{
  my(eq13 = select(r -> r[3], R13), eq17 = select(r -> r[3], R17));
  my(sum13 = apply(r -> [r[1], r[6], r[4], r[5][#r[5]]], eq13), sum17 = apply(r -> [r[1], r[6], r[4], r[5][#r[5]]], eq17));
  print("     equal-residue classes [class, e, Strassmann N, leading residue]: E13 ", sum13, "; E17 ", sum17);
  check("E13: exactly the classes O, G, -G have equal residues; e = 2, 1, 1; Strassmann N = 2, 1, 1; F/5^e = k^2, 4k, k mod 5",
        sum13 == [["[0]G", 2, 2, 1], ["[1]G", 1, 1, 4], ["[-1]G", 1, 1, 1]]);
  check("E17: exactly the classes O and Q = tau - G have equal residues; e = 1, 1; Strassmann N = 1, 1; F/5 = k, 4k mod 5",
        sum17 == [["[0]G", 1, 1, 1], ["tau + [-1]G", 1, 1, 4]]);
  my(ok = 1); foreach (concat(eq13, eq17), r, if (r[5][1..#r[5]-1] != vector(#r[5]-1), ok = 0));
  check("in every equal-residue class the coefficients below the Strassmann index are 0 mod 5 after division by 5^e", ok);
}
print(if(FAILED, Str("part5_chabauty.gp: ", FAILED, " FAILURES"), "part5_chabauty.gp: all checks passed"));
quit;
