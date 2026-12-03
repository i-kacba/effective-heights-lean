\\ Referee's independent verification of PART5.md: the 37 determinant-seven labels over Q_5. Own code.
\\ The 37 labels are embedded here (copied from rows of the sieve ledger part6_delta7.txt, packet order:
\\ rows of the packet array are packets 1-3, columns are packets 4-6). For each label:
\\   V0  max |minor| = 7 and gcd of minors = 1 (U, V is a basis of the generated group);
\\   V1  residue footprints: every pair of basis reductions allowed in each model (good B = 1, good B = 2,
\\       bad v_5(B) = 3: {O, T2}, bad v_5(B) = 2,4 with square unit part: {O, T+, T-}; nonsquare unit part
\\       and v_5(B) = 1,5: {O}) is run through the six homogenised traces mod 5 with PARI's group law
\\       over F_5; survivors are listed;
\\   V2  every surviving footprint is excluded by one of the following tests, coded from the written proofs:
\\       all-origin slope cubics; two-torsion linear forms and exactly cancelled cubics; flex slope tests;
\\       the fractional-depth test at v_5(B) = 2,4; the common-flex-coefficient minor (3) at good reduction;
\\       the order-six forced-slope cubic; the translated-depth lemma (structure only here).
\\   V3  5-adic confirmation for row 447: lifted U, V on y^2 = x^3 + 2 in each translated-depth footprint
\\       give v(f(U) f(2G-U) - 1) = d and v(f(-6G) - 1) = 3d with d = depth of 2G;
\\       and the flex asymptotics f(T+ + L) ~ 1/(2L^3), f(T- + L) ~ -2L^3 used in (2).
\\ Run from the repository root:  nice -n 19 gp -fq reviews/rank2-uniform/part5_verify.gp < /dev/null

default(parisizemax, 4*10^8);
IDS = [20,21,25,31,32,173,174,242,243,244,271,274,294,336,371,385,386,387,388,389,390,391,392,393,394,395,396,397,398,399,400,401,402,403,442,446,447];
{
LAB = [
 [[7,0],[0,1],[-6,1],[1,-1],[-5,0],[7,-1],[1,-1],[-3,1],[4,0]],
 [[7,0],[0,1],[-6,1],[1,-1],[-3,1],[4,0],[1,-1],[-2,0],[7,-1]],
 [[7,0],[0,1],[-6,1],[1,-1],[1,-1],[4,0],[4,-1],[-5,0],[7,-1]],
 [[7,0],[0,1],[-6,1],[4,-1],[-3,1],[4,0],[7,-1],[-5,0],[-6,1]],
 [[7,0],[0,1],[-6,1],[4,-1],[1,-1],[4,0],[7,-1],[-5,0],[7,-1]],
 [[7,0],[0,1],[-3,1],[1,-1],[-5,0],[7,-1],[1,-1],[4,-1],[1,0]],
 [[7,0],[0,1],[-3,1],[1,-1],[-6,1],[1,0],[4,-1],[-5,0],[7,-1]],
 [[1,0],[0,7],[-1,-2],[-1,4],[1,-3],[0,4],[0,-5],[1,3],[-1,-2]],
 [[1,0],[0,7],[-1,-2],[0,-5],[1,3],[-1,-2],[1,-3],[-1,4],[0,4]],
 [[1,0],[0,7],[-1,-2],[0,-5],[1,3],[-1,4],[1,-3],[1,-3],[0,4]],
 [[1,0],[0,7],[-1,1],[-1,7],[1,-6],[0,4],[0,-5],[1,-3],[-1,1]],
 [[1,0],[0,7],[-1,1],[0,-5],[-1,-2],[-1,1],[1,6],[-1,-5],[0,4]],
 [[1,0],[0,7],[-1,7],[-1,1],[-1,4],[0,-5],[0,4],[-1,4],[1,-6]],
 [[1,0],[-1,7],[0,-5],[1,-6],[0,1],[1,-3],[0,4],[-1,1],[-1,1]],
 [[1,0],[0,-5],[-1,4],[0,4],[-1,7],[-1,7],[1,-6],[-1,1],[0,1]],
 [[1,0],[-2,7],[-1,1],[-2,6],[-1,2],[1,-5],[-1,4],[1,-3],[2,-5]],
 [[1,0],[-2,7],[-1,3],[-2,4],[-1,4],[1,-1],[-1,2],[1,-5],[2,-5]],
 [[1,0],[-2,7],[-1,3],[2,-5],[-1,4],[1,-5],[-1,6],[1,-2],[-2,6]],
 [[1,0],[-2,7],[-1,4],[-1,1],[1,-6],[-2,5],[2,-6],[-1,5],[1,-3]],
 [[1,0],[-2,7],[-1,4],[-1,1],[1,-6],[-2,5],[2,-6],[-1,5],[1,-2]],
 [[1,0],[-2,7],[-1,6],[-1,1],[1,-3],[2,-6],[-2,5],[-1,2],[1,-5]],
 [[1,0],[-2,7],[-1,6],[-1,1],[1,-4],[-2,6],[2,-5],[-1,5],[1,-2]],
 [[1,0],[-2,7],[-1,6],[-1,1],[1,-3],[2,-6],[2,-5],[-1,2],[1,-4]],
 [[1,0],[-2,7],[-1,6],[-1,1],[1,-2],[-2,6],[2,-5],[-1,3],[1,-4]],
 [[1,0],[-2,7],[-1,6],[-1,1],[1,-2],[2,-6],[2,-5],[-1,3],[1,-4]],
 [[1,0],[-2,7],[-1,6],[-1,3],[1,-4],[-2,6],[2,-5],[-1,1],[1,-2]],
 [[1,0],[-2,7],[-1,6],[-1,5],[1,-3],[2,-6],[2,-5],[-1,2],[1,-1]],
 [[1,0],[-3,7],[-3,5],[2,-5],[0,2],[-1,3],[0,1],[-1,1],[1,-4]],
 [[1,0],[-3,7],[-2,3],[-1,1],[0,2],[-2,5],[3,-5],[1,-3],[1,-4]],
 [[1,0],[-3,7],[-1,1],[-2,3],[0,-2],[-1,3],[3,-5],[2,-5],[1,-4]],
 [[1,0],[-3,7],[-1,1],[0,-1],[0,-2],[2,-3],[-1,3],[-3,5],[-1,4]],
 [[1,0],[-3,7],[0,-1],[2,-5],[-1,4],[-1,3],[2,-3],[-1,1],[0,-2]],
 [[1,0],[-2,3],[-1,3],[0,-1],[-3,7],[-1,4],[3,-5],[0,-2],[-1,1]],
 [[1,0],[-1,1],[2,-3],[0,-1],[-3,7],[1,-4],[-1,3],[0,-2],[2,-5]],
 [[1,0],[0,-1],[5,-6],[1,-2],[-6,7],[-3,4],[-4,5],[-4,4],[2,-3]],
 [[1,0],[0,-1],[-2,3],[6,-6],[-6,7],[4,-5],[3,-4],[-5,6],[-4,4]],
 [[1,0],[-6,6],[1,-2],[-5,6],[-6,7],[-3,4],[0,1],[2,-3],[4,-4]]];
}
PK = [[1,2,3],[4,5,6],[7,8,9],[1,4,7],[2,5,8],[3,6,9]];
SL = [[1,0],[0,1],[1,1],[2,1],[3,1],[4,1]];
dt(u, v) = u[1]*v[2] - u[2]*v[1];
ev(w, s) = w[1]*s[1] + w[2]*s[2];

\\ ---------- V0 ----------
{
  for(r = 1, #LAB, my(L = LAB[r], mins = List());
    for(i = 1, 9, for(j = i+1, 9, listput(mins, abs(dt(L[i], L[j])))));
    if(vecmax(Vec(mins)) != 7 || gcd(Vec(mins)) != 1, error("minors row ", IDS[r])));
  printf("V0 all 37 labels: max |minor| = 7, gcd of minors = 1\n");
}

\\ ---------- V1 ----------
pts5(B) = my(o = List([[0]])); for(x = 0, 4, for(y = 0, 4, if(Mod(y,5)^2 == Mod(x,5)^3 + B, listput(o, [Mod(x,5), Mod(y,5)])))); Vec(o);
marks(E, L, U, V) = vector(9, i, elladd(E, ellmul(E, U, L[i][1]), ellmul(E, V, L[i][2])));
tr(E, B, M, q) =
{
  my(h = vector(3, k, my(P = M[PK[q][k]]); if(P == [0], [1, 0], [P[2], 1])));
  h[1][1]*h[2][1]*h[3][2] + h[1][1]*h[2][2]*h[3][1] + h[1][2]*h[2][1]*h[3][1] + B*h[1][2]*h[2][2]*h[3][2];
}
survivors(L, B, dom) =
{
  my(E = ellinit([0,0,0,0,Mod(B,5)]), out = List());
  foreach(dom, U, foreach(dom, V, my(M = marks(E, L, U, V));
    if(#select(q -> tr(E, Mod(B,5), M, q) != 0, [1..6]) == 0, listput(out, [U, V, M]))));
  Vec(out);
}

\\ ---------- V2 tests ----------
\\ type of a mark: "O", "T2" (y = 0), "F+" (0,1), "F-" (0,-1), "U" (unit abscissa, y != 0)
ty(P) = if(P == [0], "O", if(P[2] == 0, "T2", if(P[1] == 0, if(P[2] == 1, "F+", "F-"), "U")));
originslopes(L) = vector(6, k, my(s = SL[k], q = 1); while(q <= 6 && sum(t = 1, 3, ev(L[PK[q][t]], s)^3) % 5 == 0, q++); if(q > 6, 0, q));
twotest(L, M) =
{
  my(J = vector(6), C = vector(6));
  for(q = 1, 6, my(f = [i | i <- PK[q], ty(M[i]) == "T2"], o = [i | i <- PK[q], ty(M[i]) == "O"]);
    if(#f != 0 && #f != 2, return("bad packet"));
    J[q] = if(#f, L[f[1]] + L[f[2]], [0,0]);
    C[q] = [f, o]);
  for(i = 1, 6, for(j = i+1, 6, if(dt(J[i], J[j]) % 5, return(Str("two-linear ", i, ",", j)))));
  my(ss = [s | s <- SL, #select(q -> ev(J[q], s) % 5, [1..6]) == 0]);
  if(#ss != 1, return("slope count"));
  my(s = ss[1], cv = vector(6, q, -6*sum(t = 1, #C[q][1], ev(L[C[q][1][t]], s)^3) - sum(t = 1, #C[q][2], ev(L[C[q][2][t]], s)^3)));
  for(i = 1, 6, for(j = 1, 6, for(ax = 1, 2, my(a = J[i][ax], b = J[j][ax]);
    if(a % 5 && dt(J[i], J[j]) == 0 && (a*cv[j] - b*cv[i]) % 5, return(Str("two-cubic ", i, ",", j))))));
  "NOT EXCLUDED";
}
flextest(L, M, bad) =
{
  my(cond = vector(6), mixed = List(), sgn = (P -> if(ty(P) == "F+", 1, -1)));
  for(q = 1, 6, my(T = vector(3, k, ty(M[PK[q][k]])), fl = [i | i <- PK[q], ty(M[i]) != "O"]);
    if(#fl == 3,
      my(sg = vector(3, k, sgn(M[fl[k]])), m = 0);
      for(k = 1, 3, if(#select(t -> sg[t] == sg[k], [1..3]) == 1, m = k));
      if(!m, return("same-sign triple"));
      listput(mixed, [q, fl[m], [fl[t] | t <- [1..3], t != m], sg[m]]);
      cond[q] = ["min", fl[m]],
      if(#fl == 2, cond[q] = ["pair", fl], if(#fl == 0, cond[q] = ["orig", PK[q]], return("one flex")))));
  if(bad && #mixed, return(Str("fractional ", mixed[1][1])));
  my(ok = [s | s <- SL, #select(q -> my(c = cond[q]);
          if(c[1] == "min", ev(L[c[2]], s) % 5, sum(t = 1, #c[2], ev(L[c[2][t]], s)^3) % 5), [1..6]) == 0]);
  if(#ok == 0, return("flex-slopes"));
  if(bad, return("NOT EXCLUDED (bad, no mixed triple)"));
  if(#mixed < 6, return("NOT EXCLUDED (slope passes, fewer than six mixed triples)"));
  \\ common flex coefficient: the passing slope must make one basis log strictly deeper
  if(#ok != 1 || (ok[1] != [1,0] && ok[1] != [0,1]), return(Str("NOT EXCLUDED (slopes ", ok, ")")));
  my(T = if(ok[1] == [1,0], 1, 2), D = 3 - T, rowsv = List());
  foreach(mixed, mx, my(m = mx[2], a = mx[3][1], b = mx[3][2]);
    if(L[m][T] != 0, return("minority has a component along the dominant log"));
    if(L[a][T] % 5 == 0 || L[b][T] % 5 == 0, return("majority not unit along the dominant log"));
    listput(rowsv, [L[m][D], mx[4]*L[a][T]*L[b][T]]));
  rowsv = Vec(rowsv);
  for(i = 1, 6, for(j = i+1, 6, if(dt(rowsv[i], rowsv[j]) % 5, return(Str("flex-minor ", i, ",", j, " ", rowsv[i], rowsv[j])))));
  "NOT EXCLUDED (minors)";
}
sixtest(L, M) =
{
  \\ a packet with two opposite unit-abscissa centres and an origin forces the slope; then a packet with two
  \\ opposite flexes and a unit-abscissa centre has cubic 4((y-e)(w_a.s)^3 + (y+e)(w_b.s)^3)
  for(q = 1, 6, my(f = [i | i <- PK[q], ty(M[i]) == "U"], o = [i | i <- PK[q], ty(M[i]) == "O"]);
    if(#f == 2 && #o == 1 && M[f[1]][1] == M[f[2]][1] && M[f[1]][2] == -M[f[2]][2],
      my(u = L[f[1]] + L[f[2]], ss = [s | s <- SL, ev(u, s) % 5 == 0]);
      if(#ss == 1, my(s = ss[1]);
        for(k = 1, 6, my(fl = [i | i <- PK[k], ty(M[i]) == "F+" || ty(M[i]) == "F-"], c = [i | i <- PK[k], ty(M[i]) == "U"]);
          if(#fl == 2 && #c == 1 && ty(M[fl[1]]) != ty(M[fl[2]]),
            my(e = lift(M[fl[1]][2]), y = M[c[1]][2], val = 4*((y - e)*ev(L[fl[1]], s)^3 + (y + e)*ev(L[fl[2]], s)^3));
            if(val != 0, return(Str("six-cubic ", q, ",", k, " slope ", s))))))));
  "NOT EXCLUDED";
}
transtest(L, M, U, V, E) =
{
  \\ packet 1 = (A, pole, C) with the pole formal, outer marks of unit abscissa, pole = r W and outer sum = t W
  for(q = 1, 6, for(k = 1, 3, my(p = PK[q][k], o = [PK[q][t] | t <- [1..3], t != k]);
    if(ty(M[p]) == "O" && ty(M[o[1]]) != "O" && M[o[1]][1] != 0 && ty(M[o[2]]) != "O" && M[o[2]][1] != 0,
      my(r = gcd(L[p][1], L[p][2]), w = L[p]/r, u = L[o[1]] + L[o[2]]);
      if(dt(u, w) == 0, my(t = if(w[1], u[1]/w[1], u[2]/w[2]), g = gcd(r, t));
        if(t && (r/g) % 5 && (t/g) % 5 && elladd(E, ellmul(E, U, g*w[1]), ellmul(E, V, g*w[2])) == [0],
          return(Str("translated-depth packet ", q, " pole slot ", k, " W = ", w, " r = ", r, " t = ", t)))))));
  "NOT EXCLUDED";
}

{
  my(models = [["good B=1", 1, pts5(1), 0], ["good B=2", 2, pts5(2), 0], ["bad v=3", 1, [[0], [Mod(4,5), Mod(0,5)]], 1],
               ["bad v=2,4 sq", 1, [[0], [Mod(0,5), Mod(1,5)], [Mod(0,5), Mod(4,5)]], 1], ["bad v=1,5 / nonsq", 1, [[0]], 1]],
     uncovered = 0, counts = Map(), surv = List());
  for(r = 1, #LAB, my(L = LAB[r], os = originslopes(L));
    if(vecmin(os) == 0, uncovered++; printf("row %d: all-origin slope passes\n", IDS[r]));
    foreach(models, md, my(B = md[2], E = ellinit([0,0,0,0,Mod(B,5)]), S = survivors(L, B, md[3]));
      foreach(S, sv, my(U = sv[1], V = sv[2], M = sv[3], tys = Set(apply(ty, M)), res);
        if(U == [0] && V == [0], next);
        res = if(setminus(tys, Set(["O","T2"])) == [], twotest(L, M),
              if(setminus(tys, Set(["O","F+","F-"])) == [], flextest(L, M, md[4]),
              if(B == 1, sixtest(L, M), transtest(L, M, U, V, E))));
        listput(surv, [IDS[r], md[1], [lift(U), lift(V)], res]);
        my(key = Str(md[1], ": ", strsplit(res, " ")[1]));
        mapput(counts, key, if(mapisdefined(counts, key), mapget(counts, key), 0) + 1);
        if(strsplit(res, " ")[1] == "NOT", uncovered++; printf("row %d %s %s: %s\n", IDS[r], md[1], [lift(U), lift(V)], res)))));
  my(tab1 = [[0], [2,2], [0,4], [4,0], [0,1], [2,3]], tab2 = [[0], [4,1], [3,3], [2,0], [3,2], [4,4]],
     nm = Map(["good B=1", "good-square"; "good B=2", "good-nonsquare"; "bad v=3", "bad-two"; "bad v=2,4 sq", "bad-flex"]));
  foreach(surv, x, my(t = if(x[2] == "good B=2", tab2, tab1), iu = 0, iv = 0);
    for(k = 1, 6, if(t[k] == x[3][1], iu = k - 1); if(t[k] == x[3][2], iv = k - 1));
    printf("SURV %d %s %d %d\n", x[1], mapget(nm, x[2]), iu, iv));
  printf("V1/V2 nonzero surviving footprints: %d; by model and test: %s\n", #surv, Mat(counts));
  printf("V2 footprints not excluded by the coded tests: %d\n", uncovered);
  printf("V2 row 174: %s\n", [x | x <- Vec(surv), x[1] == 174]);
  printf("V2 row 447: %s\n", [x | x <- Vec(surv), x[1] == 447]);
}

\\ ---------- V3 ----------
p = 5; N = 80;
dep5(P) = if(P == [0], oo, max(0, -valuation(P[1], p))/2);
fval(B, Ps) =
{
  if(issquare(B), my(K = sqrt(B), F = prod(i = 1, #Ps, (Ps[i][2] + K)/(Ps[i][2] - K))); valuation(F - 1, p),
    my(F = prod(i = 1, #Ps, Mod((Ps[i][2] + 'K)/(Ps[i][2] - 'K), 'K^2 - B))); valuation(norm(F - 1), p)/2);
}
liftpt(B, xr, yr) =
{
  my(x, y);
  if(yr == "O", my(s = 1 + random(4)); x = s^2*p^(-2*(1 + random(2))) + O(p^N); return([x, sqrt(x^3 + B)]));
  if(yr == 0, y = p*(1 + random(4)) + O(p^N); x = xr + O(p^N); for(i = 1, 80, x = x - (x^3 + B - y^2)/(3*x^2)); return([x, y]));
  x = xr + p*random(10^5) + O(p^N); y = sqrt(x^3 + B); if((y - yr) % p, y = -y); [x, y];
}
{
  my(B = 2 + O(p^N), E = ellinit([0,0,0,0,2]), Ef = ellinit([0,0,0,0,Mod(2,5)]), g = [4,1], cyc = vector(6, k, ellmul(Ef, [Mod(4,5),Mod(1,5)], k-1)),
     cnt = 0, bad = 0);
  setrand(447);
  foreach([[1,1],[2,5],[4,1],[5,5]], ix, for(trial = 1, 3,
    my(Ur = cyc[ix[1]+1], Vr = cyc[ix[2]+1], U, V, G, W, S6, d, l, r);
    U = liftpt(B, lift(Ur[1]), lift(Ur[2]));
    V = if(Vr == [0], liftpt(B, 0, "O"), liftpt(B, lift(Vr[1]), lift(Vr[2])));
    G = ellsub(E, U, V);
    d = dep5(ellmul(E, G, 2));
    W = elladd(E, ellneg(E, U), ellmul(E, G, 2));        \\ 2G - U, the third mark of packet 1
    S6 = ellmul(E, G, -6);
    l = fval(B, [U, W]); r = fval(B, [S6]);
    cnt++; if(l != d || r != 3*d, bad++; printf("V3 FAIL %s: d=%s l=%s r=%s\n", ix, d, l, r))));
  printf("V3 row 447, good B = 2, four translated-depth footprints, %d lifts: v(f(U)f(2G-U) - 1) = d and v(f(-6G) - 1) = 3d in all but %d\n", cnt, bad);
  \\ flex asymptotics on y^2 = x^3 + 1
  my(E1 = ellinit([0,0,0,0,1]), Lp = truncate(ellformallog(E1, 30, 'T)), worst = oo, cnt2 = 0);
  foreach([[0, 1], [0, -1]], Tf, for(k = 1, 4, for(trial = 1, 3,
    my(xs = (1 + random(4))^2*p^(-2*k) + O(p^N), Fp = [xs, sqrt(xs^3 + 1)], P = elladd(E1, [Tf[1] + O(p^N), Tf[2] + O(p^N)], Fp),
       L = subst(Lp, 'T, -Fp[1]/Fp[2]), f = (P[2] + 1)/(P[2] - 1), pred = if(Tf[2] == 1, 1/(2*L^3), -2*L^3));
    cnt2++; worst = min(worst, valuation(f/pred - 1, p)))));
  printf("V3 flex asymptotics: %d points, f/(predicted leading term) - 1 has valuation >= %d (> 0)\n", cnt2, worst);
}
