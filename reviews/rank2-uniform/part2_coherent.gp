\\ Referee check of PART2.md section 1, "exact cross-axis depth on a coherent rectangle". Own code.
\\ On y^2 = x^3 + k (k a p-adic unit and a square, K^2 = k; k = 1 is the normalised model) take a
\\ base point P0 = (x0, y0) in E(Z_p). Build the four corners from the Cayley coordinate alone:
\\   f(P) = (y + K)/(y - K),  f(P00) = f0,  f(P01) = f0 (1+u),  f(P10) = f0 (1+v),
\\   f(P11) = f0 (1+u)(1+v)            (the rectangle Cayley identity f00 f11 = f01 f10),
\\ with y recovered from f and x by the p-adic cube root on the residue disc of x0.
\\ Then A = P01 - P00, C = P10 - P00, V = P00 - P01 - P10 + P11 are computed with PARI's elladd
\\ on p-adic points (direct group law; no logarithm or Taylor expansion is used), and the depth
\\ e(X) = -v_p(x(X))/2 is read off the abscissa. Checks:
\\   C1  unit x0, y0, p >= 11: e(A) = v(u), e(C) = v(v), e(V) = e(A) + e(C) exactly;
\\   C2  the leading coefficient: ell(V)/(u v) = x0 y0/18 mod p on k = 1 (PARI's ellformallog);
\\   C3  y0 = 0 mod p (two-torsion reduction): only e(V) >= e(A) + e(C) is claimed;
\\   C4  x0 = 0 mod p (non-unit abscissa, hypothesis fails): records what happens;
\\   C5  p = 5, 7 (below the stated range) with integral depths.
\\ Run from the repository root:  nice -n 19 gp -fq reviews/rank2-uniform/part2_coherent.gp < /dev/null

default(parisizemax, 10^9);
N = 80;                                     \\ p-adic precision (digits)
dep(X) = if(X == [0], oo, -valuation(X[1], X[1].p)/2);
cuberoot1(w) = my(r = 1 + 0*w); for(i = 1, 200, r = r - (r^3 - w)/(3*r^2)); r;   \\ root = 1 mod p
corner(E, p, k, K, x0, f) = my(y = K*(f + 1)/(f - 1)); [x0*cuberoot1((y^2 - k)/x0^3), y];
mk(p, a) = p^a*(1 + random(p - 1) + O(p^N));   \\ u with v(u) = a

\\ base point with prescribed reduction type; returns [x0, y0] or 0
base(p, k, type) =
{
  my(x0, w, y0, Kp = sqrt(k + O(p^N)));
  for(tries = 1, 500,
    if(type == "unit",
      x0 = 2 + random(p - 3); w = x0^3 + k;
      if(w % p && issquare(Mod(w, p)),
        y0 = sqrt(w + O(p^N));
        if((y0 - Kp) % p && (y0 + Kp) % p, return([x0 + O(p^N), y0]))));
    if(type == "two-torsion",
      my(m = 1 + random(p - 2)); w = -k + p^2*m^2; x0 = 0;
      for(c = 1, p - 1, if((c^3 - w) % p == 0, x0 = c; break));
      if(x0, x0 = x0*cuberoot1(w/x0^3 + O(p^N)); return([x0, sqrt(x0^3 + k)])));
    if(type == "nonunit",
      x0 = p*(1 + random(p - 1)) + O(p^N); return([x0, sqrt(x0^3 + k)])));
  0;
}

test(p, k, type, a, b) =
{
  my(E = ellinit([0,0,0,0,k]), K = sqrt(k + O(p^N)), B = base(p, k, type), x0, y0, f0, u, v, P00, P01, P10, P11, A, C, V);
  if(!B, error("no base point"));
  x0 = B[1]; y0 = B[2]; f0 = (y0 + K)/(y0 - K);
  u = mk(p, a); v = mk(p, b);
  P00 = [x0, y0];
  P01 = corner(E, p, k, K, x0, f0*(1 + u));
  P10 = corner(E, p, k, K, x0, f0*(1 + v));
  P11 = corner(E, p, k, K, x0, f0*(1 + u)*(1 + v));
  foreach([P01, P10, P11], P, if(valuation(P[2]^2 - P[1]^3 - k, p) < N - 10, error("off curve")));
  A = ellsub(E, P01, P00); C = ellsub(E, P10, P00);
  V = elladd(E, ellsub(E, P00, P01), ellsub(E, P11, P10));
  [dep(A), dep(C), dep(V), x0, y0, u, v, V, E];
}

{
  my(c1 = 0, c1f = 0, c2 = 0, c2f = 0, c3 = [], c4 = [], c5 = 0, c5f = 0);
  setrand(31);
  \\ C1 and C2
  foreach([11, 13, 17, 31, 37, 101], p, foreach([1, 4, -48], k,
    if(!issquare(Mod(k, p)), next);
    foreach([[1,1],[1,2],[2,1],[1,3],[2,5],[3,3],[4,1]], ab,
      my(r = test(p, k, "unit", ab[1], ab[2]));
      c1++; if(r[1] != ab[1] || r[2] != ab[2] || r[3] != r[1] + r[2], c1f++;
        printf("C1 FAIL p=%d k=%d a=%d b=%d: depths %s\n", p, k, ab[1], ab[2], r[1..3]));
      if(k == 1,
        my(V = r[8], tV = -V[1]/V[2], L = subst(truncate(ellformallog(r[9], 40, 'T)), 'T, tV),
           ratio = L/(r[6]*r[7]), want = r[4]*r[5]/18);
        c2++; if(valuation(ratio - want, p) < 1, c2f++; printf("C2 FAIL p=%d\n", p))))));
  printf("C1 unit abscissa and ordinate, p in {11,13,17,31,37,101}: %d rectangles, %d failures of e(V) = e(A) + e(C)\n", c1, c1f);
  printf("C2 leading coefficient ell(V) = (x0 y0/18) u v mod p (k = 1): %d checks, %d failures\n", c2, c2f);
  \\ C3: two-torsion reduction
  foreach([11, 13, 31], p, foreach([[1,1],[1,2],[2,3]], ab,
    my(r = test(p, 1, "two-torsion", ab[1], ab[2]));
    c3 = concat(c3, [[p, ab, r[1..3], valuation(r[5], p)]])));
  printf("C3 y0 = 0 mod p: [p, (a,b), (e(A), e(C), e(V)), v(y0)] =\n");
  foreach(c3, r, printf("   %s  %s\n", r, if(r[3][3] >= r[3][1] + r[3][2], "inequality holds", "INEQUALITY FAILS")));
  \\ C4: non-unit abscissa
  foreach([11, 13, 31], p, foreach([[1,1],[1,2],[2,3]], ab,
    my(r = test(p, 1, "nonunit", ab[1], ab[2]));
    c4 = concat(c4, [[p, ab, r[1..3], valuation(r[4], p)]])));
  printf("C4 x0 = 0 mod p (hypothesis fails): [p, (a,b), (e(A), e(C), e(V)), v(x0)] =\n");
  foreach(c4, r, printf("   %s  %s\n", r, if(r[3][3] >= r[3][1] + r[3][2], "inequality holds", "inequality e(V) >= e(A)+e(C) FAILS")));
  \\ C5: p = 5, 7 with integral depths
  foreach([[5, [1, 4]], [7, [1, 2]]], pk, my(p = pk[1]); foreach(pk[2], k, foreach([[1,1],[1,2],[2,1],[2,3]], ab,
    my(r = test(p, k, "unit", ab[1], ab[2]));
    c5++; if(r[3] != r[1] + r[2], c5f++; printf("C5 p=%d k=%d a=%d b=%d depths %s\n", p, k, ab[1], ab[2], r[1..3])))));
  printf("C5 p = 5, 7, unit base, integral depths: %d rectangles, %d failures of equality\n", c5, c5f);
}

\\ C6: the dependent-branch expansion (3) of PART2 section 3, on k = 1:
\\   f(Z_a) f(S - Z_a) - 1 = -6 ell(S)/x_a + O(ell(S)^2)  (f(Z_c)^{-1} with Z_b = [zeta^{-1}](S - Z_a)),
\\ for unit-abscissa Z_a and formal S of depth k; checked as v(lhs + 6 ell(S)/x_a) >= 2 v(ell(S)).
{
  my(cnt = 0, bad = 0, E = ellinit([0,0,0,0,1]), Lp = truncate(ellformallog(E, 60, 'T)));
  setrand(7);
  foreach([11, 13, 31, 37], p, for(k = 1, 4,
    my(B = base(p, 1, "unit"), Za, s, xS, S, lhs, l);
    Za = B; s = 1 + random(p - 1);
    xS = s^2*p^(-2*k) + O(p^N);
    if(!issquare(xS^3 + 1), next);
    S = [xS, sqrt(xS^3 + 1)];
    l = subst(Lp, 'T, -S[1]/S[2]);
    my(F = (Q -> (Q[2] + 1)/(Q[2] - 1)), D = ellsub(E, S, Za));
    lhs = F(Za)*F(D) - 1;
    cnt++; if(valuation(lhs + 6*l/Za[1], p) < 2*valuation(l, p), bad++)));
  printf("C6 expansion (3): %d checks, %d failures\n", cnt, bad);
}
