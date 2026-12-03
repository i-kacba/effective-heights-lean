\\ Independent re-validation of squares/REPORT.md, section 3, on genuine rational points.
\\ Points come from PARI's ellrank on E_n: y^2 = x^3 - n^2 x; marks are doubles (square progressions).
\\ Canonical heights are taken from ellheight on a minimal model obtained with ellminimalmodel from a
\\ scaled model E_D (D = n K^2, K with powers of 2 and odd primes), never from the report's code.
\\ Run: nice -n 19 gp -q -f reviews/squares-gram/revalidate.gp
default(realprecision, 160);
default(parisizemax, 10^9);
setrand(5122026);
check(ok, label) = if(!ok, error(label));
LOG2 = log(2);

\\ ---------------- explicit formulas (own implementation) ----------------
hX(X) = if(X == 0, 0, log(max(abs(numerator(X)), denominator(X))));
depth(X, p) = if(X == 0, 0, max(0, -valuation(X, p))/2);
dinf(X) = log(max(1, abs(X)))/2;
xi_dy(X) = if(X != 0 && valuation(X, 2) == 0, -LOG2/4, 0);
\\ archimedean correction: iterate the abscissa itself and keep the max of both forms
xi_inf(X) = {
  my(x = X*1., s = 0., q = 1/4., z);
  for(j = 0, 130,
    if(x == 0 || abs(abs(x) - 1) < 10^-140, break);
    z = if(abs(x) > 1, 1/abs(x), abs(x));
    s += q*log(max((1 + z^2)^2, abs(4*z*(1 - z^2))))/2;
    x = (x^2 + 1)^2/(4*x*(x^2 - 1));
    q /= 4);
  s;
};
xi(X) = xi_dy(X) + xi_inf(X);
hhat_formula(X) = hX(X)/2 + xi(X);

\\ table of section 3, odd p; Xi, Xj normalised abscissae, yi, yj rational ordinates on E_n
pred_odd(p, n, Xi, Xj, yi, yj) = {
  my(ki = depth(Xi,p), kj = depth(Xj,p), h, w, ratio, vi, vj);
  if(ki > 0 && kj > 0,
    if(ki != kj, return([0,1]));
    h = valuation(Xi - Xj, p); w = h + 2*ki;
    if(w == 0, return([0,2]));
    ratio = (Xi/Xj)*(yj/yi);
    if(valuation(ratio - 1, p) > 0, return([-w,3]));
    if(valuation(ratio + 1, p) > 0, return([w,3]));
    error("pole ratio"));
  if(ki > 0 || kj > 0, return([0,4]));
  h = valuation(Xi - Xj, p);
  if(h <= 0, return([0,5]));
  vi = valuation(yi, p) - 3*valuation(n, p)/2; vj = valuation(yj, p) - 3*valuation(n, p)/2;
  if(vi != vj, return([0,7]));
  w = h - 2*vi;
  if(w == 0, return([0, if(vi, 7, 6)]));
  ratio = yi/yj;
  if(valuation(ratio - 1, p) > 0, return([-w, if(vi, 8, 6)]));
  if(valuation(ratio + 1, p) > 0, return([w, if(vi, 8, 6)]));
  error("ordinate ratio");
};
\\ p = 2 for doubles (all abscissae have a pole at 2)
pred_two(Xi, Xj, yi, yj) = {
  my(k = depth(Xi,2), h, w, ratio);
  check(k > 0 && depth(Xj,2) > 0, "doubles have a pole at 2");
  if(k != depth(Xj,2), return([0,1]));
  h = valuation(Xi - Xj, 2); w = h + 2*k - 2;
  ratio = (Xi/Xj)*(yj/yi);
  if(valuation(ratio - 1, 2) >= 2, [-w,3], [w,3]);
};

\\ factor with a time limit; returns [primes, complete?]
safe_primes(N) = {
  my(F);
  N = abs(N); if(N <= 1, return([[], 1]));
  F = if(N < 10^70, iferr(alarm(10, factor(N)), E, 0), 0);
  if(type(F) != "t_MAT", F = factor(N, 10^6); return([select(q -> ispseudoprime(q), F[,1]~), 0]));
  [F[,1]~, 1];
};

\\ ---------------- data: points from ellrank ----------------
NCAND = [5,6,7,13,14,15,21,22,23,29,30,31,34,37,38,39,41,46,47,53,55,61,62,65,69,70,71,78,79,85,86,87,94,95,101,102,103,109,110,111,137,138,141,145,154,210,330,390,429,546,1155];
data = List();
{
  foreach(NCAND, n,
    my(E = ellinit([0,0,0,-n^2,0]), R);
    R = iferr(alarm(60, ellrank(E)), err, 0);
    if(R == 0 || #R[4] == 0, next);
    listput(data, [n, E, R[4]]));
  printf("curves with points: %d; n with two independent points found: %s\n", #data,
         [d[1] | d <- Vec(data), #d[3] >= 2 && matdet(ellheightmatrix(d[2], d[3][1..2])) > 10^-20]);
};

\\ ---------------- Part A: exact one-point height on minimal models ----------------
stA = [10., -10., 0., 0];   \\ min/max of hhat - h(X)/2, max |hhat - formula|, count
minimal_ref(n, P, K) = {   \\ ellheight/2 computed on ellminimalmodel of the scaled model E_D
  my(ED = ellinit([0,0,0,-(n*K^2)^2,0]), v, Em, Pm);
  Em = ellminimalmodel(ED, &v); Pm = ellchangepoint([P[1]*K^2, P[2]*K^3], v);
  check(ellisoncurve(Em, Pm), "minimal model point");
  [Em, Pm];
};
randK() = [1, 2^(1+random(12)), 3^random(5)*5^random(3), 2^random(9)*7^random(4)*11, 2^20*3^11][1+random(5)];
{
  my(n, E, G, P, T, K, mm, ref, X, hf, ainv);
  for(it = 1, 1500,
    my(d = data[1 + random(#data)]); n = d[1]; E = d[2]; G = d[3];
    P = [0];
    while(P == [0], P = ellmul(E, G[1 + random(#G)], random(7) - 3);
      if(#G >= 2 && random(2), P = elladd(E, P, ellmul(E, G[2], random(5) - 2))));
    T = [[0], [0,0], [n,0], [-n,0]][1 + random(4)];
    P = elladd(E, P, T); if(P == [0] || P[2] == 0, next);
    K = randK();
    mm = minimal_ref(n, P, K);
    ainv = ellminimalmodel(E).a4;
    check(mm[1].a4 == ainv && mm[1].a1 == ellminimalmodel(E).a1, "same minimal model for every scaling");
    ref = ellheight(mm[1], mm[2])/2;
    X = P[1]/n; hf = hhat_formula(X);
    stA[1] = min(stA[1], ref - hX(X)/2); stA[2] = max(stA[2], ref - hX(X)/2);
    stA[3] = max(stA[3], abs(ref - hf)); stA[4]++;
  );
  printf("Part A: %d points (doubles and non-doubles, both real components, scaled models): hhat - h(X)/2 in [%.9f, %.9f]; max |hhat - exact formula| = %.3g\n",
         stA[4], stA[1], stA[2], stA[3]);
  check(stA[3] < 10^-60, "exact one-point formula");
  check(stA[1] >= -LOG2/4 - 10^-60 && stA[2] <= LOG2/3 + 10^-60, "proved one-point range");
};

\\ ---------------- Part B: Gram entries of doubles; Part C: coupling on pairs ----------------
rnd_double(d) = {
  my(E = d[2], G = d[3], R = [0]);
  while(R == [0] || ellmul(E, R, 2) == [0],
    R = ellmul(E, G[1], if(#G >= 2, random(3) - 1, random(7) - 3));
    if(#G >= 2, R = elladd(E, R, ellmul(E, G[2], random(3) - 1)));
    R = elladd(E, R, [[0],[0,0],[d[1],0],[-d[1],0]][1 + random(4)]));
  ellmul(E, R, 2);
};
stB = [10., -10., 0., 0., 0, 0, 0];  \\ resid min/max, max corrected dev, max completeness dev, pairs, complete, per-prime tests
cases = vector(8); cases2 = vector(3);
stC = [0, 0, 0, 0, 0, 0];  \\ configurations tested, primitive, odd-prime checks, dyadic checks, mass checks, nonzero odd terms
coupling(n, P, Q, Xp, Xm, primes, complete) = {
  my(xs = [P[1], Q[1]], K, M, D, roles = [[-1,0],[0,1],[-1,1]], S, m, i, j, g, s, wexp, ac, mass, Kfin, okdy);
  K = lcm(sqrtint(denominator(xs[1])), sqrtint(denominator(xs[2])));
  M = [xs[1]*K^2, xs[2]*K^2]; D = n*K^2;
  check(type(M[1]) == "t_INT" && type(M[2]) == "t_INT", "integral rows");
  foreach(roles, ro, for(sw = 0, 1,
    i = ro[1 + sw]; j = ro[2 - sw];            \\ P has index i, Q has index j
    if((M[2] - M[1]) % (j - i), next);
    S = (M[2] - M[1])/(j - i); m = M[1] - i*S;
    stC[1]++;
    g = gcd(m, gcd(D, S)); if(g != 1, next);
    stC[2]++;
    okdy = (m % 2 == 1 && D % 8 == 0 && S % 8 == 0);
    mass = 0.;
    foreach(primes, p,
      ac = depth(Xp, p) - depth(Xm, p);
      s = valuation(S, p);
      if(p == 2,
        if(!okdy, next);
        wexp = s - 2 + valuation(i - j, 2); stC[4]++,
        wexp = max(0, s - vecmax(vector(3, t, valuation(m + (t-2)*D, p)))); stC[3]++;
        if(wexp, stC[6]++));
      check(abs(ac) == wexp, Str("coupling ", [n, P, Q, i, j, p, ac, wexp]));
      mass += abs(ac)/2*log(p));
    \\ unsigned finite mass = K_S^fin - (1 - v_2(i-j)/2) log 2, with K_S^fin from line contents
    if(complete && okdy,
      Kfin = log(abs(S)/lcm(vector(3, t, gcd(S, m + (t-2)*D))))/2;
      check(abs(mass - (Kfin - (1 - valuation(i-j,2)/2)*LOG2)) < 10^-100, "finite mass");
      stC[5]++)));
};
{
  my(d, n, E, P, Q, Xi, Xj, A, Bm, Xp, Xm, pr, primes, complete, predfin, ainf, naive, corr, ref,
     K, ED, v, Em, Pm, Qm, B, C, del, u, w, tl);
  for(it = 1, 2600,
    d = data[1 + random(#data)]; n = d[1]; E = d[2];
    P = rnd_double(d); Q = rnd_double(d);
    if(random(2), Q = ellneg(E, Q));
    if(P[1] == Q[1], next);
    Xi = P[1]/n; Xj = Q[1]/n;
    check(Xi > 1 && Xj > 1, "doubles lie on the identity component");
    A = elladd(E, P, Q); Bm = ellsub(E, P, Q);
    Xp = A[1]/n; Xm = Bm[1]/n;
    \\ primes that can carry a nonzero term: 2, gcd of denominators, numerator of Xi - Xj
    tl = safe_primes(numerator(Xi - Xj)); primes = Set(concat([2], tl[1])); complete = tl[2];
    tl = safe_primes(gcd(denominator(Xi), denominator(Xj))); primes = setunion(primes, Set(tl[1])); complete = complete && tl[2];
    predfin = 0.;
    foreach(primes, p,
      pr = if(p == 2, pred_two(Xi, Xj, P[2], Q[2]), pred_odd(p, n, Xi, Xj, P[2], Q[2]));
      check(pr[1] == depth(Xp,p) - depth(Xm,p), Str("table vs actual ", [n, P, Q, p, pr]));
      if(p == 2, cases2[pr[2]]++, cases[pr[2]]++); stB[7]++;
      predfin += pr[1]/2*log(p));
    \\ real place, closed form (positive abscissae > 1)
    u = Xi; w = Xj; B = (u+w)*(u*w-1); C = 2*P[2]*Q[2]/n^3; del = u - w;
    ainf = sign(C)*log(abs(del)*(u*w+1)/(B + abs(C)))/2;
    check(abs(ainf - (dinf(Xp) - dinf(Xm))/2) < 10^-120, "real closed form");
    check(ainf*sign(C) <= 0, "real term sign");
    naive = (hX(Xp) - hX(Xm))/4;
    if(complete, check(abs(naive - predfin - ainf) < 10^-120, "no other prime contributes"); stB[6]++);
    corr = (xi(Xp) - xi(Xm))/2;
    \\ reference pairing on the minimal model of a scaled model
    K = randK(); ED = ellinit([0,0,0,-(n*K^2)^2,0]); Em = ellminimalmodel(ED, &v);
    Pm = ellchangepoint([P[1]*K^2, P[2]*K^3], v); Qm = ellchangepoint([Q[1]*K^2, Q[2]*K^3], v);
    ref = ellheight(Em, Pm, Qm);
    if(it % 50 == 0, check(abs(ref - (ellheight(Em, elladd(Em,Pm,Qm)) - ellheight(Em, ellsub(Em,Pm,Qm)))/4) < 10^-100, "two-point normalisation"));
    if(complete, stB[1] = min(stB[1], ref - predfin - ainf); stB[2] = max(stB[2], ref - predfin - ainf));
    stB[3] = max(stB[3], abs(ref - naive - corr));
    stB[4] = max(stB[4], if(complete, abs(naive - predfin - ainf), 0));
    stB[5]++;
    coupling(n, P, Q, Xp, Xm, primes, complete);
  );
  printf("Part B: %d pairs of doubles (%d with complete factorisation); per-prime table tests %d\n", stB[5], stB[6], stB[7]);
  print("  odd cases [unequal poles, eq.poles w=0, eq.poles w>0, one pole, h=0, nonbranch, branch w=0, branch w>0]: ", cases);
  print("  dyadic cases [unequal, -, equal depth]: ", cases2);
  printf("  complete pairs: 2<P,Q> - (table finite terms + closed real term) in [%.9f, %.9f]  (proved bound +-%.9f, log(2)/8 = %.9f)\n", stB[1], stB[2], LOG2/6, LOG2/8);
  printf("  max |2<P,Q> - naive - (xi(P+Q)-xi(P-Q))/2| = %.3g\n", stB[3]);
  check(stB[3] < 10^-60 && max(-stB[1], stB[2]) <= LOG2/6, "pairing identity and bound");
  printf("Part C: coupling configurations %d, primitive %d; odd-prime checks %d (%d nonzero), dyadic checks %d, finite-mass identities %d\n",
         stC[1], stC[2], stC[3], stC[6], stC[4], stC[5]);
};

\\ ---------------- Part D: one-axis floors and the Programme B ingredients ----------------
LVY(n) = log(n)/8 + if(n%2, 9/16, 5/16)*LOG2;
Lold(n) = { my(b = 4*n*(6/gcd(6,n))^2); log((b+1)^2 + b^2)/16 };
{
  my(E, G, Gs, M, mu, worst = 100., worstn, cnt = 0, ub = 0, Pd, X, R, Kf, c, H, hh, lat = 0);
  foreach(Vec(data), d,
    E = d[2]; G = d[3];
    Gs = iferr(alarm(60, ellsaturation(E, G, 100)), err, G);
    M = ellheightmatrix(E, Gs)/2;                         \\ Silverman normalisation
    if(matdet(M) < 10^-30, Gs = [Gs[1]]; M = ellheightmatrix(E, Gs)/2);
    mu = if(#Gs == 1, M[1,1], qfminim(M, , , 2)[2]);
    worst = min(worst, mu - max(LVY(d[1]), Lold(d[1]))); if(worst == mu - max(LVY(d[1]), Lold(d[1])), worstn = d[1]);
    cnt++);
  printf("Part D1: %d curves; min over curves of (minimal height of the found lattice - max(L_VY, L_old)) = %.6f (at n=%d)\n", cnt, worst, worstn);
  check(worst > 0, "height floors");
  \\ upper bound hhat(P) < (1/2) log(A+B) for X = A/B > 1, and depth closure for combinations
  for(it = 1, 600,
    my(d = data[1 + random(#data)], n = d[1], E = d[2], P3, cf, R, depthok);
    Pd = rnd_double(d); X = Pd[1]/n;
    check(ellheight(E, Pd)/2 < log(numerator(X) + denominator(X))/2, Str("upper bound ", [n, Pd, ellheight(E,Pd)/2, log(numerator(X) + denominator(X))/2])); ub++;
    \\ three doubles and a random nonzero combination: depth at each prime >= minimum depth
    P3 = [Pd, rnd_double(d), rnd_double(d)];
    cf = vector(3, t, random(7) - 3); if(cf == [0,0,0], next);
    R = [0]; for(t = 1, 3, R = elladd(E, R, ellmul(E, P3[t], cf[t])));
    if(R == [0], next);
    Kf = 0.;
    foreach(Set(concat([2], factor(gcd(gcd(denominator(P3[1][1]), denominator(P3[2][1])), denominator(P3[3][1])))[,1]~)), p,
      my(kmin = vecmin(vector(3, t, depth(P3[t][1]/n, p))));
      check(depth(R[1]/n, p) >= kmin, "depth filtration"); Kf += kmin*log(p));
    check(ellheight(E, R)/2 >= Kf - 10^-100, "hhat >= K^fin"); lat++;
  );
  printf("Part D2: upper bound checked on %d doubles; depth closure and hhat(R) >= K^fin on %d combinations\n", ub, lat);
};
\\ lattice lemma on genuine rank-two triples 2G1, 2G2, 2(a G1 + b G2)
{
  my(cnt = 0, worst = 0.);
  foreach(Vec(data), d,
    my(E = d[2], G = d[3], P, M, H, mu, a, b, c, bound);
    if(#G < 2 || matdet(ellheightmatrix(E, G[1..2])) < 10^-20, next);
    for(t = 1, 40,
      a = random(9) - 4; b = random(9) - 4; if(gcd(a,b) == 0, next);
      P = [ellmul(E, G[1], 2), ellmul(E, G[2], 2), ellmul(E, elladd(E, ellmul(E,G[1],a), ellmul(E,G[2],b)), 2)];
      c = [a, b, -1];
      H = vecmax(vector(3, k, ellheight(E, P[k])/2));
      M = ellheightmatrix(E, P[1..2])/2; mu = qfminim(M, , , 2)[2];
      bound = 2/sqrt(3)*H/mu;
      check(vecmax(abs(c)) <= bound, "lattice lemma"); worst = max(worst, vecmax(abs(c))/bound); cnt++));
  printf("Part D3: lattice lemma on %d rank-two triples; max ||c||/bound = %.4f\n", cnt, worst);
};

quit;
