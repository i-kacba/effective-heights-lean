\\ Real-place estimate: delta_inf = mu_c(inf) - 2 x_{inf,c} on real triples (a,b,c), normalised max|.| = 1.
\\ Tests every step of the written proof (REVIEW.md, Lemma 3) on random and adversarial real triples,
\\ searches for the true infimum and supremum, and writes rational witnesses for lines.gp.
\\ Run from this directory: nice -n 19 gp -q real.gp < /dev/null > real.out
default(parisizemax, 2*10^9);
read("common.gp");
default(realprecision, 38);

\\ delta for the pair {a,b} opposite c, plus the proof's intermediate quantities
dl(a, b, c) = {
  my(D = (a^3 - b^3 - c^3)^2 - 4*b^3*c^3, N = (a^2 + a*b + b^2)^2 - c^3*(a + b),
     Ba = max(abs(D), 4*abs(b*c)^3), Bb = max(abs(D), 4*abs(a*c)^3), Bc = max(abs(D), 4*abs(a*b)^3),
     M = max(4*abs(N)^3, c^6*abs(D)), Bs = min(Ba, min(Bb, Bc)));
  [(log(M) + 2*log(Bs) - log(Ba) - log(Bb) - 2*log(Bc))/6, D, N, [Ba, Bb, Bc], M]
};
\\ the three orderings of a triple
dl3(v) = vector(3, i, my(o = other(i)); dl(v[o[1]], v[o[2]], v[i])[1]);

\\ proof steps (normalised H = 1, pair {a,b} with |a| >= |b|, c opposite)
STEPS = vector(8);
steps(a, b, c) = {
  my(r = dl(a, b, c), D = r[2], N = r[3], B = r[4], M = r[5], s = vecsort(B), bb);
  if(abs(a) < abs(b), my(z = a); a = b; b = z; B = [B[2], B[1], B[3]]);
  check(D >= -3 - 1e-30 && D <= 5 + 1e-30, "-3 <= D <= 5");
  check(vecmax(B) >= 1/2 - 1e-30, "max B >= 1/2");
  check(abs(N) <= 11 + 1e-30 && M <= 5324 + 1e-27, "|N| <= 11");
  check(s[2] <= JJ*s[1]*(1 + 1e-30), "B_mid <= J B_min");
  if(abs(c) <= abs(b),
    STEPS[1]++;                                                     \\ case I: c smallest, B_c largest
    check(B[3] == vecmax(B), "case I: B_c largest");
    if(abs(c) < 1/2, check(M >= 4*(5/16)^3*(1 - 1e-30), "case I, |c| < 1/2: M >= 4(5/16)^3"); STEPS[2]++,
      check(M >= 2^-13*(1 - 1e-30), "case I, |c| >= 1/2: M >= 2^-13"); STEPS[3]++),
    STEPS[4]++;                                                     \\ case II: b smallest, B_b largest
    check(B[2] == vecmax(B), "case II: B_b largest");
    if(abs(a) < 1/2 || abs(c) < 1/2,
      check(abs(D) >= 1/2 - 1e-30 && M >= (1/128)*(1 - 1e-30), "case II.1: |D| >= 1/2, M >= 1/128"); STEPS[5]++,
      bb = max(abs(D), abs(b)^3);
      check(B[1] >= bb/2*(1 - 1e-30) && B[1] <= 4*bb*(1 + 1e-30) && B[3] >= bb/2*(1 - 1e-30), "case II.2: B/2 <= B_a <= 4B, B_c >= B/2");
      check(M <= 5324*bb*(1 + 1e-30) && M >= bb/65536*(1 - 1e-30), "case II.2: B/65536 <= M <= 5324 B");
      STEPS[6]++));
  r[1]
};

\\ random normalised triples: one coordinate +-1, the others uniform, or log-uniform, or nearly equal
rnd() = random(2^64)/2^64*1.;
rtriple(mode) = {
  my(v = vector(3, k, 2*rnd() - 1), s = random(3) + 1);
  if(mode == 1, v = vector(3, k, (2*random(2) - 1)*10^(-8*rnd())));               \\ log-uniform magnitudes
  if(mode == 2, v[2] = v[1]*(1 + (2*rnd() - 1)*10^(-6*rnd())));                    \\ a ~ b (cusp direction)
  if(mode == 3, v = [JJ^(1/3)*(1 + (2*rnd()-1)*10^(-5*rnd())), 1, (2*random(2)-1)*10^(-4*rnd())],  \\ lambda ~ J
    v[s] = 2*random(2) - 1);
  v/vecmax(abs(v))
};
{
  my(lo = [1e9, 0], hi = [-1e9, 0], n = 0);
  setrand(1);
  for(k = 1, 200000, my(v = rtriple(k % 4));
    if(vecmin(abs(v)) == 0, next);
    for(i = 1, 3, my(o = other(i), d);
      if(dl(v[o[1]], v[o[2]], v[i])[2] == 0, next);
      d = steps(v[o[1]], v[o[2]], v[i]); n++;
      check(d >= DLO && d <= DHI, Str("delta bound violated at ", v));
      if(d < lo[1], lo = [d, [v, i]]); if(d > hi[1], hi = [d, [v, i]])));
  printf("random search: %d (triple, ordering) evaluations; every proof step held\n", n);
  printf("  proof-case counts: I (c smallest) %d [|c|<1/2: %d, |c|>=1/2: %d]; II (b smallest) %d [II.1: %d, II.2: %d]\n",
    STEPS[1], STEPS[2], STEPS[3], STEPS[4], STEPS[5], STEPS[6]);
  printf("  observed delta range [%.6f, %.6f]\n", lo[1], hi[1]);
  \\ local refinement by shrinking random perturbations (minimise and maximise separately)
  my(best = vector(2), W = List());
  for(sg = 1, 2,
    my(cur = if(sg == 1, lo, hi), f = ((v, i) -> my(o = other(i), r = dl(v[o[1]], v[o[2]], v[i])); if(r[2] == 0, if(sg == 1, 1e9, -1e9), r[1])));
    for(rep = 1, 4,
      my(v = cur[2][1], i = cur[2][2], val = f(v, i), step = 0.1);
      while(step > 1e-25,
        my(ok = 0);
        for(t = 1, 200,
          my(w = v + vector(3, k, (2*rnd() - 1)*step), fw);
          w = w/vecmax(abs(w)); if(vecmin(abs(w)) == 0, next);
          fw = f(w, i);
          if((sg == 1 && fw < val) || (sg == 2 && fw > val), v = w; val = fw; ok = 1));
        if(!ok, step /= 3));
      cur = [val, [v, i]]);
    best[sg] = cur;
    printf("  refined %s: %.12f at %s (ordering %d)\n", if(sg == 1, "infimum candidate", "supremum candidate"), cur[1], cur[2][1], cur[2][2]);
    \\ rational lines near the refined point
    foreach([10^3, 10^4, 10^5, 10^6], s,
      my(co = round(cur[2][1]*s), g = gcd(co)); if(g, co /= g);
      if(co[1]*co[2]*co[3] && #Set(co) == 3 && Dsc(co[1], co[2], co[3]), listput(W, co))));
  \\ the earlier referee's sextic and cusp witnesses, normalised
  foreach([[10000, 10001, 15934], [1690, 1000, 999], [16904, 10000, 10001]], co,
    printf("  witness %s: delta over the three orderings %s\n", co, dl3(co*1.)));
  \\ sharp sub-bound: the real defect B_mid/B_min approaches J
  my(sup = 0); for(e = 1, 12, my(a = (JJ*(1 + 10^-e))^(1/3), r = dl(a, 1, 1), s = vecsort(r[4])); sup = max(sup, s[2]/s[1]));
  printf("  defect ratio B_mid/B_min along a^3 -> J+, b = c = 1: %.12f (J = %.12f)\n", sup, JJ);
  printf("  claimed delta interval [%.6f, %.6f]; observed [%.6f, %.6f]\n", DLO, DHI, best[1][1], best[2][1]);
  system("rm -f real_witnesses.gp"); write("real_witnesses.gp", Vec(W));
  printf("  %d rational witnesses written to real_witnesses.gp\n", #W);
  print("PASS");
};
quit;
