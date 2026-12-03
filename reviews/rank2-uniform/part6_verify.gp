\\ Referee's independent verification of PART6.md over Q_11. Own code; nothing is imported from the author's scripts.
\\ The 66 labels are read from the two parent ledgers (rows marked SURVIVOR), not from part6_inputs.txt:
\\   classical/coupled-packets/part6_delta8_q5.txt     (free, Delta = 8)
\\   classical/coupled-packets/part6_delta5_C2_q5.txt  (actual C_2, Delta = 5; label (a, b, t) = [a]U + [b]V + [t]T)
\\ Packet order: slots 1..9 row by row; packets 1-3 are the rows, 4-6 the columns.
\\   V0  label structure: max |minor| of the free parts (8 resp. 5), gcd of minors 1, tags in {0, 1}, a tag present;
\\   R   the residue models at 11: #E = 12, cyclic, the generators (7,5) on B = 1 and (1,5) on B = 2, the order-two
\\       point at index 6, the flexes at indices 4 and 8 on B = 1, units modulo sixth powers = {squares, nonsquares};
\\       random Q_11-points on y^2 = x^3 + 11^j u reduce (after normalisation) only as in the reduction table;
\\   V1  residue footprints in every mode (free: good-square B = 1, good-nonsquare B = 2, bad-two {O, T2},
\\       bad-origin {O}, bad-flex {O, T+, T-}; C_2: good-square, good-nonsquare, bad-two with T at the order-two
\\       residue), six homogenised traces mod 11 with PARI's group law over F_11;
\\   V2  every footprint is tested with all of the following, coded from the written proofs:
\\       slope       first-slope leading forms of exact packet types (all-origin cubic, (T2,T2,O) linear,
\\                   (F,-F,O) cubic, mixed flex triple minority linear, (P,-P,O) linear);
\\       fractional  a fully finite mixed flex packet at bad flex reduction;
\\       flexcoef    the common coefficient u = L_D/L_H^2 of (2) on one primitive direction, two incompatible values;
\\       flexsum     (3): opposite flexes and a pole whose free sum is kD with v_11(k) <= 1;
\\       translated  a pole R and an opposite unit-abscissa pair with sum S, w_S = q w_R, v_11(q) <= 1;
\\       diagonal    U = V residue, two packets with equal multisets of (a+b, t), unit V-derivative difference
\\                   (computed with dual numbers over F_11);
\\       torsion     every packet (O,O,O) or (P,-P,O) at the centres, two independent derivative rows mod 11;
\\   V3  11-adic lifts: the diagonal identity v(F_i - F_j) = depth(V - U) on every diagonal footprint;
\\       row 822 translated depths; the flex-pair identity behind (3) and the flex asymptotics behind (2).
\\ Run from the repository root:  nice -n 19 gp -fq reviews/rank2-uniform/part6_verify.gp < /dev/null

default(parisizemax, 4*10^8);
p = 11;
PK = [[1,2,3],[4,5,6],[7,8,9],[1,4,7],[2,5,8],[3,6,9]];
SL = concat([[1,0]], vector(11, a, [a-1,1]));
dt(u, v) = u[1]*v[2] - u[2]*v[1];
ev(w, s) = w[1]*s[1] + w[2]*s[2];
fr(w) = [w[1], w[2]];

\\ ---------- reading the ledgers ----------
parseboard(s) =
{
  my(v = Vecsmall(s));
  for(i = 1, #v, if(v[i] == 40, v[i] = 91); if(v[i] == 41, v[i] = 93));
  eval(Strchr(v));
}
readledger(f, kind) =
{
  my(out = List(), key = " SURVIVOR ");
  foreach(readstr(f), ln,
    my(c = Vecsmall(ln), k = 0);
    for(i = 1, #c - 9, if(Strchr(c[i..i+9]) == key, k = i; break));
    if(k, my(row = eval(Strchr(c[1..k-1])), L = parseboard(Strchr(c[k+10..#c])));
      if(kind == "free", L = vector(9, i, [L[i][1], L[i][2], 0]), L = vector(9, i, [L[i][1], L[i][2], L[i][3]]));
      listput(out, [kind, row, L])));
  Vec(out);
}
{
LABS = concat(readledger("classical/coupled-packets/part6_delta8_q5.txt", "free"),
              readledger("classical/coupled-packets/part6_delta5_C2_q5.txt", "C2"));
}

\\ ---------- V0 ----------
{
  my(nf = 0, nt = 0);
  foreach(LABS, lb, my(L = lb[3], mins = List(), want = if(lb[1] == "free", 8, 5));
    for(i = 1, 9, for(j = i+1, 9, listput(mins, abs(dt(L[i], L[j])))));
    if(vecmax(Vec(mins)) != want || gcd(Vec(mins)) != 1, error("minors ", lb[1], " ", lb[2]));
    if(lb[1] == "C2", if(#select(x -> x[3] != 0 && x[3] != 1, L) || #select(x -> x[3] == 1, L) == 0, error("tags ", lb[2])); nt++, nf++));
  printf("V0 %d free labels (max |minor| 8) and %d C2 labels (max |minor| 5, tags 0/1, a tag present); gcd of minors 1\n", nf, nt);
}

\\ ---------- R: residue models ----------
E1 = ellinit([0,0,0,0,Mod(1,p)]); E2 = ellinit([0,0,0,0,Mod(2,p)]);
GEN1 = [Mod(7,p), Mod(5,p)]; GEN2 = [Mod(1,p), Mod(5,p)];
allpts(B) = my(o = List([[0]])); for(x = 0, p-1, for(y = 0, p-1, if(Mod(y,p)^2 == Mod(x,p)^3 + B, listput(o, [Mod(x,p), Mod(y,p)])))); Vec(o);
{
  my(sq = Set(vector(p-1, x, Mod(x,p)^6)), squares = Set(vector(p-1, x, Mod(x,p)^2)));
  if(sq != squares || setsearch(squares, Mod(2,p)), error("sixth powers"));
  if(#allpts(1) != 12 || #allpts(2) != 12 || ellgroup(E1) != [12] || ellgroup(E2) != [12], error("groups"));
  if(ellorder(E1, GEN1) != 12 || ellorder(E2, GEN2) != 12, error("generators"));
  if(ellmul(E1, GEN1, 6)[2] != 0 || ellmul(E2, GEN2, 6)[2] != 0, error("index 6"));
  if(ellmul(E1, GEN1, 4) != [Mod(0,p), Mod(-1,p)] || ellmul(E1, GEN1, 8) != [Mod(0,p), Mod(1,p)], error("flexes"));
  if(#select(P -> P != [0] && P[1] == 0, allpts(2)), error("flex on B = 2"));
  printf("R  units mod sixth powers = squares (2 a nonsquare); #E = 12 cyclic for B = 1, 2; generators (7,5), (1,5) of order 12;\n");
  printf("R  index 6 is the order-two point on both; on B = 1 indices 4 and 8 are (0,-1) and (0,1); no point with x = 0 on B = 2\n");
}
\\ reduction table on random Q_11 points: classify the normalised reduction of (x, y) on y^2 = x^3 + 11^j u
redclass(x, y, B, j) =
{
  my(r = valuation(y^2, p) - valuation(B, p));
  if(r < 0, return("O"));
  if(r > 0, if(j % 3, return("T2?"), my(c = sqrtn(B, 3)); return(if(valuation(x/c + 1, p) > 0, "T2", "T2bad"))));
  if(valuation(x^3, p) > valuation(B, p), return(if(issquare(B), "F", "Fbad")));
  "G";
}
{
  my(N = 40, seen = Map(), badc = 0);
  setrand(11);
  for(j = 0, 5, foreach([1, 2, 3, 7], u, my(B = 11^j*u + O(11^N), cl = Set());
    for(t = 1, 3000, my(k = random(9) - 4, x = 11^k*(1 + random(10) + 11*random(10^6)) + O(11^N), z = x^3 + B);
      if(issquare(z), my(y = sqrt(z)); cl = setunion(cl, [redclass(x, y, B, j)])));
    mapput(seen, [j, u], cl);
    my(ok = if(j == 0, 1, if(j % 6 == 1 || j % 6 == 5, cl == ["O"], if(j == 3, setminus(cl, Set(["O","T2"])) == [],
              setminus(cl, Set(["O", if(issquare(Mod(u,p)), "F", "O")])) == []))));
    if(!ok, badc++; printf("R  reduction table violated: j = %d u = %d classes %s\n", j, u, cl))));
  printf("R  random Q_11-points, j = 0..5, u in {1,2,3,7}: reduction classes %s; violations %d\n", Mat(seen), badc);
}

\\ ---------- V1: footprints ----------
mk(E, L, U, V, T) = vector(9, i, elladd(E, elladd(E, ellmul(E, U, L[i][1]), ellmul(E, V, L[i][2])), ellmul(E, T, L[i][3])));
hom(P) = if(P == [0], [1, 0], [P[2], 1]);
tr(B, M, q) =
{
  my(h = vector(3, k, hom(M[PK[q][k]])));
  h[1][1]*h[2][1]*h[3][2] + h[1][1]*h[2][2]*h[3][1] + h[1][2]*h[2][1]*h[3][1] + B*h[1][2]*h[2][2]*h[3][2];
}
ty(P) = if(P == [0], "O", if(P[2] == 0, "T2", if(P[1] == 0, if(P[2] == 1, "F+", "F-"), "G")));
isflex(P) = P != [0] && P[1] == 0;

\\ ---------- V2: tests ----------
\\ dual numbers [c0, c1] over F_11 for first derivatives
dm(a, b) = [a[1]*b[1], a[1]*b[2] + a[2]*b[1]];
dhom(P, c) = if(P == [0], [[1,0],[0,0]], [[P[2], 3*P[1]^2*c], [1,0]]);
dtr(B, M, L, q, ax) =
{
  my(h = vector(3, k, my(i = PK[q][k]); dhom(M[i], L[i][ax])));
  dm(dm(h[1][1], h[2][1]), h[3][2]) + dm(dm(h[1][1], h[2][2]), h[3][1]) + dm(dm(h[1][2], h[2][1]), h[3][1]) + B*dm(dm(h[1][2], h[2][2]), h[3][2]);
}
\\ leading form of a packet at slope s (0 = cannot fail there); exact centre types only
lead(L, M, q, s, E) =
{
  my(id = PK[q], T = vector(3, k, ty(M[id[k]])), o = [id[k] | k <- [1..3], T[k] == "O"], f = [id[k] | k <- [1..3], T[k] != "O"]);
  if(#o == 3, return(sum(k = 1, 3, ev(L[id[k]], s)^3)));
  if(#o == 1 && #f == 2 && M[f[2]] == ellneg(E, M[f[1]]),
    if(isflex(M[f[1]]), return(ev(L[f[1]], s)^3 + ev(L[f[2]], s)^3));
    return(ev(L[f[1]], s) + ev(L[f[2]], s)));           \\ 3x^2 (L_a + L_b), x a unit (includes T2)
  if(#o == 0 && #select(i -> isflex(M[i]), id) == 3,
    my(m = [i | i <- id, #select(j -> M[j] == M[i], id) == 1]);
    if(#m == 1, return(ev(L[m[1]], s))));
  0;
}
slopetest(L, M, E) = for(k = 1, #SL, if(#select(q -> lead(L, M, q, SL[k], E) % p, [1..6]) == 0, return(0))); 1;
mixedflex(M) = [q | q <- [1..6], #select(i -> isflex(M[i]), PK[q]) == 3 && #Set(vector(3, k, M[PK[q][k]])) == 2];
cr(z) = z^7;                                              \\ cube root in F_11
prim(w) = my(g = gcd(w[1], w[2]), D = w/g); if(D[1] < 0 || (D[1] == 0 && D[2] < 0), D = -D); D;
flexgroups(L, M) =
{
  my(G = Map());
  foreach(mixedflex(M), q, my(id = PK[q], m = [i | i <- id, #select(j -> M[j] == M[i], id) == 1][1], ab = [i | i <- id, i != m]);
    my(w = fr(L[m]), D = prim(w), n = if(D[1], w[1]/D[1], w[2]/D[2]), c = dt(D, fr(L[ab[1]])), d = dt(D, fr(L[ab[2]])));
    if(n % p && (c*d) % p,
      my(u = cr(2*M[m][2]*Mod(c*d, p)^3)/Mod(n, p), old = if(mapisdefined(G, D), mapget(G, D), []));
      mapput(G, D, concat(old, [[q, u]]))));
  G;
}
flexcoef(L, M) = my(G = Mat(flexgroups(L, M))); if(matsize(G)[1] == 0, return(0)); foreach(G[,2], v, if(#Set(vector(#v, k, v[k][2])) > 1, return(1))); 0;
flexsum(L, M) =
{
  my(G = Mat(flexgroups(L, M)), dirs);
  if(matsize(G)[1] == 0, return(0)); dirs = G[,1];
  for(q = 1, 6, my(id = PK[q], o = [i | i <- id, M[i] == [0]], f = [i | i <- id, M[i] != [0]]);
    if(#o == 1 && #f == 2 && isflex(M[f[1]]) && isflex(M[f[2]]) && M[f[1]] != M[f[2]],
      my(w = fr(L[f[1]]) + fr(L[f[2]]));
      if(w != [0,0], foreach(dirs, D, if(dt(D, w) == 0 && valuation(gcd(w[1], w[2]), p) <= 1, return(1))))));
  0;
}
translated(L, M, E) =
{
  for(q = 1, 6, my(id = PK[q], o = [i | i <- id, M[i] == [0]], f = [i | i <- id, M[i] != [0]]);
    if(#o == 1 && #f == 2 && M[f[2]] == ellneg(E, M[f[1]]) && M[f[1]][1] != 0,
      my(wR = fr(L[o[1]]), wS = fr(L[f[1]]) + fr(L[f[2]]));
      if(wR != [0,0] && wS != [0,0] && dt(wR, wS) == 0,
        my(qq = if(wR[1], wS[1]/wR[1], wS[2]/wR[2])); if(valuation(qq, p) <= 1, return(1)))));
  0;
}
diagonal(L, M, B, U, V) =
{
  if(U != V, return(0));
  my(ms = vector(6, q, vecsort(vector(3, k, my(i = PK[q][k]); [L[i][1] + L[i][2], L[i][3]]))));
  for(i = 1, 6, for(j = i+1, 6, if(ms[i] == ms[j],
    if((dtr(B, M, L, i, 2)[2] - dtr(B, M, L, j, 2)[2]) != 0, return([i, j])))));
  0;
}
torsioncentre(L, M, B, E) =
{
  for(q = 1, 6, my(id = PK[q], o = [i | i <- id, M[i] == [0]], f = [i | i <- id, M[i] != [0]]);
    if(!(#o == 3 || (#o == 1 && M[f[2]] == ellneg(E, M[f[1]]))), return(0)));
  my(R = vector(6, q, [dtr(B, M, L, q, 1)[2], dtr(B, M, L, q, 2)[2]]));
  for(i = 1, 6, for(j = i+1, 6, if(dt(R[i], R[j]) != 0, return(1))));
  0;
}
alltests(L, M, md, E, U, V) =
{
  my(B = md[2], good = (md[1] == "good-square" || md[1] == "good-nonsquare"), out = List());
  if(slopetest(L, M, E), listput(out, "slope"));
  if(md[1] == "bad-flex" && #mixedflex(M), listput(out, "fractional"));
  if(good,
    if(md[1] == "good-square" && flexcoef(L, M), listput(out, "flexcoef"));
    if(md[1] == "good-square" && flexsum(L, M), listput(out, "flexsum"));
    if(translated(L, M, E), listput(out, "translated"));
    if(diagonal(L, M, B, U, V), listput(out, "diagonal"));
    if(torsioncentre(L, M, B, E), listput(out, "torsion")));
  Vec(out);
}

{
MODES = [["good-square", 1, allpts(1), GEN1], ["good-nonsquare", 2, allpts(2), GEN2],
         ["bad-two", 1, [[0], [Mod(-1,p), Mod(0,p)]], GEN1], ["bad-origin", 1, [[0]], GEN1],
         ["bad-flex", 1, [[0], [Mod(0,p), Mod(1,p)], [Mod(0,p), Mod(-1,p)]], GEN1]];
}
cyc(E, g, P) = for(k = 0, 11, if(ellmul(E, g, k) == P, return(k))); error("not in cycle");
DIAG = List(); TRANS = List();
{
  my(total = 0, uncovered = 0, counts = Map(), first = ["slope","fractional","flexcoef","flexsum","translated","diagonal","torsion"]);
  foreach(LABS, lb, my(L = lb[3]);
    foreach(MODES, md, if(lb[1] == "C2" && (md[1] == "bad-origin" || md[1] == "bad-flex"), next);
      my(B = Mod(md[2], p), E = ellinit([0,0,0,0,B]), T = if(lb[1] == "free", [0], if(md[2] == 1, [Mod(-1,p), Mod(0,p)], [Mod(4,p), Mod(0,p)])));
      if(T != [0] && ellmul(E, T, 2) != [0], error("tag"));
      foreach(md[3], U, foreach(md[3], V,
        my(M = mk(E, L, U, V, T));
        if(#select(q -> tr(B, M, q) != 0, [1..6]), next);
        total++;
        my(res = alltests(L, M, md, E, U, V), iu = cyc(E, md[4], U), iv = cyc(E, md[4], V), it = if(T == [0], 0, cyc(E, md[4], T)));
        if(#res == 0, uncovered++);
        my(dec = if(#res, res[1], "NONE"));
        mapput(counts, [md[1], dec], if(mapisdefined(counts, [md[1], dec]), mapget(counts, [md[1], dec]), 0) + 1);
        if(setsearch(Set(res), "diagonal"), listput(DIAG, [Str(lb[1], " ", lb[2]), md[2], U, L, diagonal(L, M, B, U, V)]));
        if(lb[1] == "free" && lb[2] == 822 && md[1] == "good-nonsquare" && setsearch(Set(res), "translated"), listput(TRANS, [U, V]));
        printf("FP %s %d %s %d %d %d %s\n", lb[1], lb[2], md[1], iu, iv, it, strjoin(res, ","))))));
  printf("V1 footprints passing the six residue traces (all modes, all 66 labels): %d\n", total);
  printf("V2 by mode and first successful test: %s\n", Mat(counts));
  printf("V2 footprints excluded by none of the coded tests: %d\n", uncovered);
}

\\ ---------- V3: 11-adic lifts ----------
N = 60;
dep(P) = if(P == [0], oo, max(0, -valuation(P[1], p))/2);
liftpt(B, xr, yr) =
{
  my(x, y);
  if(yr == "O", my(s = 1 + random(10)); x = s^2*p^(-2*(1 + random(2))) + O(p^N); return([x, sqrt(x^3 + B)]));
  if(yr == 0, y = p*(1 + random(10)) + O(p^N); x = xr + O(p^N); for(i = 1, 100, x = x - (x^3 + B - y^2)/(3*x^2)); return([x, y]));
  x = xr + p*random(10^6) + O(p^N); y = sqrt(x^3 + B); if((y - yr) % p, y = -y); [x, y];
}
htr(B, Ps) = { my(h = vector(3, k, if(Ps[k] == [0], [1, 0], if(valuation(Ps[k][1], p) < 0, [1, 1/Ps[k][2]], [Ps[k][2], 1]))));
  h[1][1]*h[2][1]*h[3][2] + h[1][1]*h[2][2]*h[3][1] + h[1][2]*h[2][1]*h[3][1] + B*h[1][2]*h[2][2]*h[3][2]; }
{
  \\ (a) diagonal identity on every diagonal footprint: F_i - F_j has valuation depth(V - U) for V = U + S
  my(cnt = 0, bad = 0);
  setrand(797);
  foreach(DIAG, dg, my(Bq = dg[2] + O(p^N), E = ellinit([0,0,0,0,dg[2]]), U0 = dg[3], L = dg[4], pr = dg[5]);
    my(T = if(dg[2] == 1, [-1 + O(p^N), 0], [-sqrtn(2 + O(p^N), 3), 0]));
    for(trial = 1, 4,
      my(U = if(U0 == [0], liftpt(Bq, 0, "O"), liftpt(Bq, lift(U0[1]), lift(U0[2]))), S = liftpt(Bq, 0, "O"), V = elladd(E, U, S),
         P = vector(9, k, elladd(E, elladd(E, ellmul(E, U, L[k][1]), ellmul(E, V, L[k][2])), if(L[k][3], T, [0]))),
         F = vector(2, r, htr(Bq, vector(3, k, P[PK[pr[r]][k]]))));
      cnt++; if(valuation(F[1] - F[2], p) != dep(S), bad++; printf("V3a FAIL %s: v = %d, depth %d\n", dg[1], valuation(F[1]-F[2], p), dep(S)))));
  printf("V3a diagonal footprints: %d (rows %s); %d lifts of the pair with unit derivative difference, v(F_i - F_j) = depth(V - U) in all but %d\n",
         #DIAG, Set(vector(#DIAG, k, DIAG[k][1])), cnt, bad);
}
fval(B, Ps) =
{
  if(issquare(B), my(K = sqrt(B), F = prod(i = 1, #Ps, (Ps[i][2] + K)/(Ps[i][2] - K))); valuation(F - 1, p),
    my(F = prod(i = 1, #Ps, Mod((Ps[i][2] + 'K)/(Ps[i][2] - 'K), 'K^2 - B))); valuation(norm(F - 1), p)/2);
}
{
  \\ (b) row 822, good nonsquare translated footprints: packet 1 = (U, 8V, -U - 6V); v(f(U)f(-U-6V) - 1) = depth(-6V),
  \\     v(f(8V) - 1) = 3 depth(8V)
  my(Bq = 2 + O(p^N), E = ellinit([0,0,0,0,2]), cnt = 0, bad = 0);
  setrand(822);
  foreach(TRANS, uv, for(trial = 1, 3,
    my(U = liftpt(Bq, lift(uv[1][1]), lift(uv[1][2])), V = if(uv[2] == [0], liftpt(Bq, 0, "O"), liftpt(Bq, lift(uv[2][1]), lift(uv[2][2]))),
       C = elladd(E, ellneg(E, U), ellmul(E, V, -6)), R = ellmul(E, V, 8), S = ellmul(E, V, -6));
    cnt++; if(fval(Bq, [U, C]) != dep(S) || fval(Bq, [R]) != 3*dep(R) || dep(S) != dep(R), bad++; printf("V3b FAIL %s\n", uv))));
  printf("V3b row 822: %d translated footprints, %d lifts; v(f(U)f(C) - 1) = depth(S), v(f(R) - 1) = 3 depth(R), depth(S) = depth(R) in all but %d\n",
         #TRANS, cnt, bad);
  \\ (c) on y^2 = x^3 + 1: the flex-pair identity behind (3), v(f(A)f(B') - 1) = v(L_A + L_B') - v(L_A), for A = T+ + S_A,
  \\     B' = T- + S_B, and the asymptotics f(T+ + L) ~ 1/(2L^3), f(T- + L) ~ -2L^3 behind (2)
  my(E1q = ellinit([0,0,0,0,1]), Lp = truncate(ellformallog(E1q, 40, 'T)), Tp = [O(p^N), 1 + O(p^N)], Tm = [O(p^N), -1 + O(p^N)],
     lg = (P -> subst(Lp, 'T, -P[1]/P[2])), f = (P -> (P[2] + 1)/(P[2] - 1)), cnt2 = 0, bad2 = 0, worst = oo);
  setrand(21);
  for(trial = 1, 40,
    my(SA = liftpt(1 + O(p^N), 0, "O"), SB = if(trial % 2, liftpt(1 + O(p^N), 0, "O"), ellneg(E1q, elladd(E1q, SA, liftpt(1 + O(p^N), 0, "O")))),
       A = elladd(E1q, Tp, SA), Bp = elladd(E1q, Tm, SB), lhs = valuation(f(A)*f(Bp) - 1, p), vA = valuation(lg(SA), p), dl = valuation(lg(SB), p) - vA,
       rhs = if(dl == 0, valuation(lg(SA) + lg(SB), p) - vA, if(dl > 0, 0, 3*dl)));
    cnt2++; if(lhs != rhs, bad2++; printf("V3c FAIL trial %d: %d vs %d\n", trial, lhs, rhs));
    worst = min(worst, min(valuation(f(A)*2*lg(SA)^3 - 1, p), valuation(f(Bp)/(-2*lg(SB)^3) - 1, p))));
  printf("V3c flex pairs on y^2 = x^3 + 1: %d lifts, v(f(A)f(B') - 1) = v(L_A + L_B') - v(L_A) (equal depths; 3(v(L_B') - v(L_A)) or 0 otherwise) in all but %d; flex asymptotics: quotient - 1 has valuation >= %d\n",
         cnt2, bad2, worst);
}
