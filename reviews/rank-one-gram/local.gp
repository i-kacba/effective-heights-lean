\\ Lemmas 1 and 2 (the residuals R_2, R_3) on a large box and on lines of high 2- and 3-adic valuation.
\\ No heights are needed: R_p is a function of the line's p-adic data, computed from the definitions.
\\ Run from this directory: nice -n 19 gp -q local.gp < /dev/null > local.out
default(parisizemax, 2*10^9);
read("common.gp");

R2SET = Set(); R3SET = Set(); NORD = 0; NSER = 0; VMAX = [0, 0];
\\ R_2, R_3 (units of log 2, log 3) for the ordering opposite i, with the lemma's case predictions
resid(co, i) = {
  my(o = other(i), j = o[1], l = o[2], ci = co[i], cj = co[j], cl = co[l], D = Dsc(co[1], co[2], co[3]),
     N = (cj^2 + cj*cl + cl^2)^2 - ci^3*(cj + cl), t = vector(3, m, my(q = other(m)); 4*co[q[1]]^3*co[q[2]]^3/D),
     tS = 4*N^3/(ci^6*D), out = vector(2));
  foreach([2, 3], p,
    my(mu = (-min(val(4*N^3, p), val(ci^6*D, p)) + min(val(4*cl^3*ci^3, p), val(D, p)) + min(val(4*cj^3*ci^3, p), val(D, p)))/6,
       x = ep(t[i], p) - vecmin(vector(3, m, ep(t[m], p))),
       xi = if(p == 2, xi2c, xi3c));
    out[p - 1] = mu - 2*x + xi(tS) - xi(t[j]) - xi(t[l]);
    VMAX[p - 1] = max(VMAX[p - 1], valuation(D, p)));
  \\ Lemma 1: R_2 = 0 unless exactly one coefficient is even and it is c_i; then R_2 = 2/3 - 2 Xi_2(P_j)/log 2
  if(#select(z -> z % 2 == 0, co) == 1 && ci % 2 == 0,
    check(out[1] == 2/3 - 2*xi2c(t[j]) && xi2c(t[j]) == xi2c(t[l]), Str("lemma 1 formula ", co, i)),
    check(out[1] == 0, Str("lemma 1 vanishing ", co, i)));
  \\ Lemma 2: R_3 = 0 unless 3 | c_i, 3 does not divide c_j c_l and c_j = c_l mod 3; then R_3 = -1 - 2 Xi_3(P_j)/log 3
  if(ci % 3 == 0 && cj % 3 && cl % 3 && (cj - cl) % 3 == 0,
    check(out[2] == -1 - 2*xi3c(t[j]) && xi3c(t[j]) == xi3c(t[l]), Str("lemma 2 formula ", co, i));
    check(out[2] == -1 || valuation(D, 3) == 3*valuation(ci, 3), Str("lemma 2: R_3 > -1 needs V = 3 gamma ", co, i)),
    check(out[2] == 0, Str("lemma 2 vanishing ", co, i)));
  check(out[1] >= 0 && out[1] <= 2/3 && out[2] >= -1 && out[2] <= 0, Str("claimed bounds ", co, i));
  R2SET = setunion(R2SET, [out[1]]); R3SET = setunion(R3SET, [out[2]]); NORD++;
  \\ on a sample, compare the closed forms with the defining series
  if(random(50) == 0, NSER++;
    foreach(concat(t, [tS]), u, if(abs(xips(u, 2) - xi2c(u)) > 1e-20 || abs(xips(u, 3) - xi3c(u)) > 1e-20,
      error(Str("closed form vs series at t = ", u)))));
  out
};
line(co) = if(co[1]*co[2]*co[3] && gcd(co) == 1 && #Set(co) == 3 && Dsc(co[1], co[2], co[3]), for(i = 1, 3, resid(co, i)); 1, 0);

{
  my(nl = 0);
  setrand(5);
  \\ 1. every line with |a|,|b|,|c| <= 40 up to permutation (all residues mod 64 and mod 81 occur)
  forvec(v = vector(3, z, [-40, 40]), nl += line(v), 2);
  printf("box |a|,|b|,|c| <= 40: %d lines, %d orderings\n", nl, NORD);
  \\ 2. 2-adic: one even coefficient 2^g u (g <= 8) and a near a 2-adic root of D, or the even coefficient in the pair
  my(n2 = 0);
  for(n = 1, 20000, if(n2 >= 3000, break);
    my(g = random(8) + 1, c = 2^g*(2*random(200) + 1)*(2*random(2) - 1), b = (2*random(500) + 1)*(2*random(2) - 1), rt);
    rt = iferr(polrootspadic(Dsc('x, b, c), 2, 120), e, []);
    foreach(rt, r, my(Nn = random(100) + 3, a = lift(r + O(2^Nn))); if(a > 2^(Nn-1), a -= 2^Nn);
      if(line([a, b, c]), n2++); if(line([b, a + 2^Nn*2*random(5), c]), n2++)));
  printf("2-adic family: %d lines; largest v_2(D) seen so far %d\n", n2, VMAX[1]);
  \\ 3. 3-adic: c = 3^g u (g <= 6), a = b mod 3, near a 3-adic root of D; plus the case with 3 in the pair
  my(n3 = 0);
  for(n = 1, 20000, if(n3 >= 3000, break);
    my(g = random(6) + 1, c = 3^g*(3*random(200) + 1 + random(2))*(2*random(2) - 1), b = (3*random(300) + 1 + random(2))*(2*random(2) - 1), rt);
    rt = iferr(polrootspadic(Dsc('x, b, c), 3, 80), e, []);
    foreach(rt, r, my(Nn = random(70) + 2, a = lift(r + O(3^Nn))); if(a > 3^Nn/2, a -= 3^Nn);
      if(line([a, b, c]), n3++); if(line([a + 3^Nn*(random(9) - 4), b, c]), n3++)));
  printf("3-adic family: %d lines; largest v_3(D) seen %d\n", n3, VMAX[2]);
  printf("total orderings %d (closed forms compared with the series on %d of them)\n", NORD, NSER);
  printf("R_2/log 2 values: %s   (claimed range [0, 2/3])\n", R2SET);
  printf("R_3/log 3 values: %s   (claimed range [-1, 0])\n", R3SET);
  print("PASS");
};
quit;
