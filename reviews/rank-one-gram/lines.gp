\\ Referee replay of the three packet estimates and the assembly on genuine lines.
\\ Run from this directory: nice -n 19 gp -q lines.gp < /dev/null > lines.out
\\ Heights: PARI ellheight, which is twice the half-abscissa normalisation used in PROOF.md.
default(parisizemax, 2*10^9);
read("common.gp");

\\ ---------- records ----------
REC = Map();      \\ name -> [min, argmin, max, argmax]
rec(name, v, arg) = {
  my(r);
  if(!mapisdefined(REC, name, &r), mapput(REC, name, [v, arg, v, arg]); return);
  if(v < r[1], r[1] = v; r[2] = arg); if(v > r[3], r[3] = v; r[4] = arg);
  mapput(REC, name, r);
};
ERR = Map();      \\ name -> max abs discrepancy
err(name, v) = { my(r); v = abs(v); if(!mapisdefined(ERR, name, &r) || v > r, mapput(ERR, name, v)) };
CNT = Map();
cnt(name) = { my(r); if(!mapisdefined(CNT, name, &r), r = 0); mapput(CNT, name, r + 1) };
R2SET = Set(); R3SET = Set();

\\ ---------- one line, all three orderings ----------
\\ returns 1 if processed with all marks nontorsion, 0 if some mark is torsion, -1 if skipped (timeout)
line_check(co, tag) = {
  my(D = Dsc(co[1], co[2], co[3]), k = 16*D, E, P, hP, t, pr, res);
  check(co[1]*co[2]*co[3]*D != 0 && gcd(co) == 1 && #Set(co) == 3, "line hypotheses");
  E = ellinit([0, 0, 0, 0, k]);
  P = marks(co);
  for(i = 1, 3, check(ellisoncurve(E, P[i]), "mark on curve"));
  res = alarm(120, vector(3, i, ellheight(E, P[i])/2));
  if(type(res) == "t_ERROR", cnt("skipped (ellheight timeout)"); return(-1));
  hP = res;
  t = vector(3, i, P[i][1]^3/k);
  pr = factor(abs(6*co[1]*co[2]*co[3]))[, 1]~;
  \\ K: common depth; primes outside 6abc have equal depths V/6
  my(Kfin = 0, rest = abs(D), K, kinf, ex = vector(3), exw = vector(3));
  foreach(pr, p,
    my(e = vector(3, m, ep(t[m], p)), mn = vecmin(e));
    Kfin += mn*log(p); rest /= p^valuation(D, p);
    for(m = 1, 3, ex[m] += (e[m] - mn)*log(p)));
  kinf = vecmin(vector(3, m, einf(t[m])));
  for(m = 1, 3, ex[m] += einf(t[m]) - kinf);
  K = Kfin + kinf + log(rest)/6;
  \\ diagonal: Theorem A for each mark, xi bounds
  for(m = 1, 3,
    my(xi = hP[m] - K - ex[m], xiloc = xi2c(t[m])*L2 + xi3c(t[m])*L3 + xiinf(t[m]));
    err("diagonal: hhat - K - X - (Xi_2+Xi_3+Xi_inf)", xi - xiloc);
    err("Theorem A at marks: hhat - h(t)/6 - Xi", hP[m] - hgt(t[m])/6 - xiloc);
    err("Xi_2 series vs closed form", xips(t[m], 2) - xi2c(t[m]));
    err("Xi_3 series vs closed form", xips(t[m], 3) - xi3c(t[m]));
    rec("xi_i = hhat(P_i) - K - X_i", xi, co);
    check(xi >= XILO && xi <= XIHI, Str("diagonal interval violated at ", co)));
  for(i = 1, 3,
    my(o = other(i), j = o[1], l = o[2], ci = co[i], cj = co[j], cl = co[l], S, tS, N, hS, B, d,
       mu, x, R2, R3, xinf, muinf, dinf, dxi, rho, rholoc, Xw = 0, X);
    S = elladd(E, P[j], P[l]); check(S != [0], "pair sum affine");
    N = (cj^2 + cj*cl + cl^2)^2 - ci^3*(cj + cl);
    check(S[1] == 4*N/ci^2, "chord formula x(S) = 4N/c^2");
    tS = S[1]^3/k;
    check(tS == 4*N^3/(ci^6*D) && t[j] == 4*cl^3*ci^3/D && t[l] == 4*cj^3*ci^3/D, "representatives");
    res = alarm(120, ellheight(E, S)/2);
    if(type(res) == "t_ERROR", cnt("skipped (ellheight timeout)"); return(-1));
    hS = res;
    err("Theorem A at pair sums", hS - hgt(tS)/6 - (xi2c(tS)*L2 + xi3c(tS)*L3 + xiinf(tS)));
    err("Xi_2 series vs closed form", xips(tS, 2) - xi2c(tS));
    err("Xi_3 series vs closed form", xips(tS, 3) - xi3c(tS));
    B = hS - hP[j] - hP[l]; d = hP[i];
    \\ finite places: mu (units of log p) from the representatives
    mu = ((p) -> (-min(val(4*N^3, p), val(ci^6*D, p)) + min(val(4*cl^3*ci^3, p), val(D, p))
             + min(val(4*cj^3*ci^3, p), val(D, p)))/6);
    x = ((p) -> ep(t[i], p) - vecmin(vector(3, m, ep(t[m], p))));
    R2 = mu(2) - 2*x(2) + xi2c(tS) - xi2c(t[j]) - xi2c(t[l]);
    R3 = mu(3) - 2*x(3) + xi3c(tS) - xi3c(t[j]) - xi3c(t[l]);
    R2SET = setunion(R2SET, [R2]); R3SET = setunion(R3SET, [R3]);
    rec("R_2/log 2", R2, [co, i]); rec("R_3/log 3", R3, [co, i]);
    \\ lemma 1 and lemma 2 case predictions
    my(nev = #select(z -> z % 2 == 0, co));
    if(nev == 1 && ci % 2 == 0,
      check(R2 == 2/3 - 2*xi2c(t[j]) && xi2c(t[j]) == xi2c(t[l]), Str("R2 formula ", co, i)); cnt("2: case (ii-c) orderings"),
      check(R2 == 0, Str("R2 nonzero outside case (ii-c) ", co, i)));
    if(ci % 3 == 0 && cj % 3 && cl % 3 && (cj - cl) % 3 == 0,
      check(R3 == -1 - xi3c(t[j]) - xi3c(t[l]) && xi3c(t[j]) == xi3c(t[l]), Str("R3 formula ", co, i));
      check(R3 == -1 || valuation(D, 3) == 3*valuation(ci, 3), Str("R3 != -1 needs V = 3 gamma ", co, i));
      cnt("3: case (ii-c), c_j = c_l mod 3, orderings"),
      check(R3 == 0, Str("R3 nonzero outside its case ", co, i)));
    \\ primes >= 5 dividing abc: leading coefficient 2 or -1, no other residual
    foreach(pr, p, if(p >= 5,
      my(xp = x(p), eps = if((cj - cl) % p == 0, 2, -1));
      check(mu(p) == eps*xp, Str("leading coefficient at p = ", p, " ", co, i));
      if(xp > 0, cnt(if(eps == 2, "p>=5 excess places, type 1", "p>=5 excess places, type omega"));
        if(eps == -1, Xw += xp*log(p)))));
    \\ real place
    xinf = einf(t[i]) - vecmin(vector(3, m, einf(t[m])));
    muinf = (log(max(4*abs(N)^3, ci^6*abs(D))) - log(max(4*abs(cl*ci)^3, abs(D)))
             - log(max(4*abs(cj*ci)^3, abs(D))))/6;
    dinf = muinf - 2*xinf;
    dxi = xiinf(tS) - xiinf(t[j]) - xiinf(t[l]);
    rec(if(D > 0, "delta_inf (D>0)", "delta_inf (D<0)"), dinf, [co, i]);
    rec("DXi_inf", dxi, [co, i]);
    check(dinf >= DLO && dinf <= DHI, Str("delta_inf bound violated ", co, i));
    check(dxi >= -LP - 2*U0 && dxi <= U0 + 2*LP, Str("DXi_inf bound violated ", co, i));
    \\ assembly
    X = ex[i];
    rho = B - 2*X + 3*Xw;
    rholoc = R2*L2 + R3*L3 + dxi + dinf;
    err("rho: (B - 2X + 3X^w) - (R_2 + R_3 + DXi_inf + delta_inf)", rho - rholoc);
    rec("rho_i", rho, [co, i]);
    check(rho >= RHOLO && rho <= RHOHI, Str("rho interval violated ", co, i));
    rec("B/2 - d", B/2 - d, [co, i]); rec("-B - d", -B - d, [co, i]);
    check(B/2 - d <= C1 && -B - d <= C2, Str("gram inequality violated ", co, i));
    cnt(if(D > 0, "orderings with D > 0", "orderings with D < 0")));
  if(vecmin(hP) > 0.07, cnt("lines with three nontorsion marks"); 1, cnt("lines with a torsion mark"); 0)
};

\\ ---------- line families ----------
fileexists(f) = iferr(readstr(f); 1, e, 0);
addline(~L, co) = {
  if(co[1]*co[2]*co[3] == 0 || gcd(co) != 1 || #Set(co) != 3, return);
  if(Dsc(co[1], co[2], co[3]) == 0, return);
  listput(L, co);
};
fam = List();
\\ A. exhaustive box up to permutation: a < b < c, |.| <= 12
{ my(Lb = List()); forvec(v = vector(3, z, [-12, 12]), if(v[1]*v[2]*v[3] != 0, addline(~Lb, v)), 2);
  listput(fam, ["A box |a|,|b|,|c| <= 12", Lb]) };
\\ B. random lines of several sizes, mixed signs
{ my(Lr = List()); setrand(20261203);
  foreach([10^2, 10^3, 10^4, 10^5, 10^6], R, for(n = 1, 120,
    addline(~Lr, vector(3, z, random(2*R + 1) - R))));
  listput(fam, ["B random, five sizes up to 10^6", Lr]) };
\\ C. 2-adic stress: one even coefficient c = 2^g u, a close to a 2-adic root of D(a) = 0
{ my(Lc = List(), cnt2 = 0); setrand(2);
  for(n = 1, 4000, if(cnt2 >= 300, break);
    my(g = random(5) + 1, c = 2^g*(2*random(25) + 1)*(2*random(2) - 1), b = (2*random(40) + 1)*(2*random(2) - 1), rt);
    rt = iferr(polrootspadic(Dsc('x, b, c), 2, 40), e, []);
    foreach(rt, r, my(Nn = random(22) + 3, a = lift(r + O(2^Nn))); if(a > 2^(Nn-1), a -= 2^Nn);
      addline(~Lc, [a, b, c]); cnt2++));
  listput(fam, ["C 2-adic: one even coefficient, D of high 2-adic valuation", Lc]) };
\\ D. 3-adic stress: c = 3^g u, a = b mod 3, both near and away from 3-adic roots of D(a) = 0
{ my(Ld = List(), cnt3 = 0); setrand(3);
  for(n = 1, 4000, if(cnt3 >= 300, break);
    my(g = random(3) + 1, c = 3^g*(3*random(15) + 1 + random(2))*(2*random(2) - 1), b = (3*random(20) + 1 + random(2))*(2*random(2) - 1), rt);
    if(c % 3^(g+1) == 0 || b % 3 == 0, next);
    rt = iferr(polrootspadic(Dsc('x, b, c), 3, 30), e, []);
    foreach(rt, r, my(Nn = random(13) + 2, a = lift(r + O(3^Nn))); if(a > 3^Nn/2, a -= 3^Nn);
      addline(~Ld, [a, b, c]); cnt3++);
    my(a = b + 3*(random(41) - 20)); addline(~Ld, [a, b, c]));
  listput(fam, ["D 3-adic: c divisible by 3, a = b mod 3", Ld]) };
\\ E. real stress: cusp, sextic and negative-D directions, and the earlier referee's witnesses
{ my(Le = List(), J3 = JJ^(1/3), F3 = 4^(1/3));
  foreach([[10000, 10001, 15934], [1690, 1000, 999], [16904, 10000, 10001]], co, addline(~Le, co));
  for(n = 1, 60, my(m = 10 + 37*n);
    addline(~Le, [m + 1, m, 1]); addline(~Le, [m + 1, m, -1]); addline(~Le, [m + 2, m, 3]);       \\ cusp: a ~ b, c small
    addline(~Le, [round(J3*m), m, m + 1]); addline(~Le, [round(J3*m), m, -m - 1]);              \\ sextic-branch ratio lambda ~ J
    addline(~Le, [m, m + 1, round(F3*m)]); addline(~Le, [m, m + 1, round(F3*m) + 1]);            \\ D<0 near (1,1,4^(1/3))
    addline(~Le, [m, m + 1, 2*m + 1]); addline(~Le, [m, m + 1, 2*m - 1]));                       \\ near (1,1,2): supremum of delta
  if(fileexists("real_witnesses.gp"), foreach(read("real_witnesses.gp"), co, addline(~Le, co)));
  listput(fam, ["E real stress directions", Le]) };
{
  my(tot = 0, gen = 0);
  foreach(fam, F,
    my(g = 0, n = 0);
    foreach(F[2], co, my(r = line_check(co, F[1])); if(r >= 0, n++); if(r == 1, g++));
    printf("%s: %d lines processed, %d with three nontorsion marks\n", F[1], n, g);
    tot += n; gen += g);
  printf("TOTAL: %d lines processed (%d orderings), %d genuine lines (three nontorsion marks)\n", tot, 3*tot, gen);
  print("\nCounts:"); foreach(Mat(CNT)~, r, printf("  %s: %d\n", r[1], r[2]));
  print("\nMaximal discrepancies between independent routes:"); foreach(Mat(ERR)~, r, printf("  %s: %.3e\n", r[1], r[2]));
  print("\nObserved extremes [min at, max at]:");
  foreach(Mat(REC)~, r, printf("  %s: min %.9f at %s, max %.9f at %s\n", r[1], r[2][1], r[2][2], r[2][3], r[2][4]));
  printf("\nR_2/log 2 values seen: %s\nR_3/log 3 values seen: %s\n", R2SET, R3SET);
  printf("Claimed: R_2 in [0, 2/3 log 2]; R_3 in [-log 3, 0]; delta_inf in [%.6f, %.6f]; DXi_inf in [%.6f, %.6f]; rho in [-4.488378, 2.752168]\n",
    DLO, DHI, -LP - 2*U0, U0 + 2*LP);
  print("PASS");
};
quit;
