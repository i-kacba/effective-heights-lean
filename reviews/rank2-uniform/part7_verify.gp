\\ Referee's independent verification of PART7.md. Own code; nothing is imported from the author's scripts.
\\   S   the flex coordinate g on y^2 = x^3 + K^2, computed from PARI's group law and formal exponential:
\\       g(t) = t - (K/3) t^4 + O(t^7); expansion (4) checked symbolically from psi(t) = t + (K/3) t^4;
\\   C   the Section 4 construction at p = 5 and 7 with N = 3 (and at 11, 13 with N = 2): the branch of the square
\\       root, integrality of a_ij,p, CRT labels with the M R^j perturbation, label properties (nine distinct
\\       marks, no opposites, no additive or packet rectangle equality, full lattice, determinant growth in R),
\\       actual points U = T+ + exp(x), V = exp(z) on E_16(Q_p) and the six packet traces of the integer label
\\       computed with PARI's p-adic group law; a negative control with one first coefficient changed;
\\   F   footprints at p = 5 and 7 for all 15 pinned labels in every mode (own unit classes, digits, small
\\       images), six homogenised traces mod p; one FP line per footprint with the tests that succeed:
\\       slope (first-slope leading forms of exact packet types), fractional, flexcoef (Theorem 2), flexnext
\\       ((4) comparison), translated (Theorem 3), diagonal and torsion (Theorem 4), thm7, thm8 (Sections 2).
\\ Run from the repository root:  nice -n 19 gp -fq reviews/rank2-uniform/part7_verify.gp < /dev/null

default(parisizemax, 4*10^8);
PK = [[1,2,3],[4,5,6],[7,8,9],[1,4,7],[2,5,8],[3,6,9]];
ev(w, s) = w[1]*s[1] + w[2]*s[2];
dt(u, v) = u[1]*v[2] - u[2]*v[1];
vp(n, p) = if(n == 0, oo, valuation(n, p));

\\ ---------- S: the flex coordinate and expansion (4) ----------
gser(K, n) =
{
  my(E = ellinit([0,0,0,0,K^2]), ex = ellformalexp(E, n, 'T), fp = ellformalpoint(E, n, 'T), X, Y, Q, h);
  X = subst(fp[1], 'T, ex); Y = subst(fp[2], 'T, ex);
  Q = elladd(E, [0, K], [X, Y]);
  h = (Q[2] - K)/(Q[2] + K)/(2*K*'T^3);
  'T*h^(1/3);
}
{
  foreach([1, 2, 4, 7], K, my(g = gser(K, 24), d = g - ('T - K/3*'T^4));
    if(valuation(d, 'T) < 7, error("g for K = ", K));
    printf("S  K = %d: g(t) = t - (K/3) t^4 + O(t^7); next coefficient %s\n", K, polcoef(g, 7, 'T)));
  my(zz = varhigher("zz"), psi = (t -> t + 'K/3*t^4), R, want);
  R = psi('a*zz^2*'q + 'b*zz)*psi('c*zz^2*'q + 'd*zz)/('b*'d*zz^2) + O(zz^4);
  want = 1 + ('a/'b + 'c/'d)*'q*zz + ('a*'c/('b*'d))*'q^2*zz^2 + ('K/3)*('b^3 + 'd^3)*zz^3 + O(zz^4);
  if(R != want, error("(4)"));
  printf("S  (4): psi(az^2q + bz) psi(cz^2q + dz)/(bd z^2) = 1 + (a/b + c/d) qz + (ac/bd) q^2 z^2 + (K/3)(b^3 + d^3) z^3 + O(z^4)\n");
}
G16 = gser(4, 30);

\\ ---------- C: the Section 4 construction ----------
BB = [0,1,4; 1,0,7; 4,7,0];
NN = [4, 7, 28];
localdata(p, prec) =
{
  my(K = 4, z = p + O(p^prec), r = sqrt(1 + p^2 + O(p^prec)), x, gp = truncate(G16), PSI, PI, d, rad, y01, Yv, A = matrix(3,3), ok = 1);
  if(valuation(r - 1, p) < 1, r = -r);
  x = 2*p^2*r;
  PSI = -subst(G16, 'T, -'T); PI = truncate(serreverse(PSI));
  d = vector(3, i, subst(gp, 'T, NN[i]*x)/2);
  rad = d[1]*d[2]/d[3];
  if(valuation(rad/p^2 - 1, p) < 1, ok = 0);
  y01 = sqrt(rad); if(valuation(y01/p - 1, p) < 1, y01 = -y01);
  Yv = Map([[1,2], y01; [1,3], d[1]/y01; [2,3], d[2]/y01]);
  foreach([[1,2],[1,3],[2,3]], ij, my(y = mapget(Yv, ij), L = subst(PI, 'T, y), b = BB[ij[1], ij[2]]);
    if(valuation(y/(b*p) - 1, p) < 1, ok = 0);
    A[ij[1], ij[2]] = A[ij[2], ij[1]] = (L - b*z)/x;
    if(valuation(L - b*z, p) < 2 || valuation(A[ij[1], ij[2]], p) < 0, ok = 0));
  [x, z, A, ok];
}
crtlabel(P, N, Rb) =
{
  my(M = 3*prod(i = 1, #P, P[i]^N), data = vector(#P, i, localdata(P[i], 120)), res = matrix(3,3), board = vector(9), pw = 0);
  for(i = 1, 3, for(j = i+1, 3,
    my(md = vector(#P, k, Mod(truncate(data[k][3][i,j]), P[k]^N)));
    res[i,j] = res[j,i] = lift(chinese(concat(md, [Mod(2,3)])))));
  for(i = 1, 3, for(j = 1, 3, my(s = 3*(i-1) + j);
    if(i == j, board[s] = [NN[i], 0], pw++; board[s] = [res[i,j] + M*Rb^pw, BB[i,j]])));
  [board, data, M];
}
props(v) =
{
  my(mins = List(), pm = concat(v, -v), add, rect = 0, prect = 0);
  if(#Set(pm) != 18, return("REPEAT OR OPPOSITE"));
  for(i = 1, 9, for(j = i+1, 9, listput(mins, abs(dt(v[i], v[j])))));
  if(gcd(Vec(mins)) != 1, return("LATTICE"));
  add = Map(); for(i = 0, 2, for(j = 0, 2, mapput(add, [(i+j)%3, (i-j)%3], v[3*i+j+1])));
  for(i = 0, 2, for(j = i+1, 2, for(k = 0, 2, for(l = k+1, 2,
    if(mapget(add, [i,k]) + mapget(add, [j,l]) == mapget(add, [i,l]) + mapget(add, [j,k]), rect++);
    if(v[3*i+k+1] + v[3*j+l+1] == v[3*i+l+1] + v[3*j+k+1], prect++)))));
  [vecmax(Vec(mins)), rect, prect];
}
ptlog(E, Lv, n) =
{
  my(ex = truncate(ellformalexp(E, n, 'T)), fp = ellformalpoint(E, n, 'T), t = subst(ex, 'T, Lv));
  [subst(truncate(fp[1]), 'T, t), subst(truncate(fp[2]), 'T, t)];
}
checklabel(board, p, x, z, prec) =
{
  my(E = ellinit([0,0,0,0,16]), Tp = [O(p^prec), 4 + O(p^prec)], U = elladd(E, Tp, ptlog(E, x, 160)), V = ptlog(E, z, 160),
     mk, agree = oo, tr, cy);
  mk = vector(9, i, elladd(E, ellmul(E, U, board[i][1]), ellmul(E, V, board[i][2])));
  for(i = 1, 9, my(alt = elladd(E, ellmul(E, Tp, board[i][1] % 3), ptlog(E, board[i][1]*x + board[i][2]*z, 160)));
    agree = min(agree, valuation(mk[i][2] - alt[2], p)));
  tr = vector(6, q, my(y = vector(3, k, mk[PK[q][k]][2])); valuation(y[1]*y[2] + y[1]*y[3] + y[2]*y[3] + 16, p));
  cy = vector(6, q, valuation(prod(k = 1, 3, my(y = mk[PK[q][k]][2]); (y + 4)/(y - 4)) - 1, p));
  [tr, agree, vector(9, i, [valuation(mk[i][1], p), lift(Mod(truncate(mk[i][2]), p))]), cy];
}
{
  foreach([[[5,7], 10], [[11,13], 4]], cs, my(P = cs[1], N = cs[2], out = crtlabel(P, N, 10), board = out[1], pr = props(board));
    for(k = 1, #P, my(p = P[k], dd = out[2][k]);
      printf("C  p = %d: radicand in 1 + pZ_p, y_ij = b_ij p (1 + O(p)), a_ij,p integral: %s; v(a_ij,p) = %s\n", p, if(dd[4], "yes", "NO"),
             [valuation(dd[3][1,2], p), valuation(dd[3][1,3], p), valuation(dd[3][2,3], p)]));
    printf("C  primes %s, N = %d, M = %d, R = 10: label %s\n", P, N, out[3], board);
    printf("C  properties [max |minor|, additive rectangle equalities, packet rectangle equalities]: %s; R = 1000: %s\n",
           pr, props(crtlabel(P, N, 1000)[1]));
    for(k = 1, #P, my(p = P[k], dd = out[2][k], ck = checklabel(board, p, dd[1], dd[2], 200), bad = board);
      printf("C  p = %d: six trace valuations %s (want >= %d; any label in this footprint gets 6); Cayley products minus 1: valuations %s; group-law vs formal-log agreement to valuation %d; marks [v(x), y mod p] %s\n",
             p, ck[1], N, ck[4], ck[2], ck[3]);
      bad[2] = bad[2] + [3, 0];
      my(cb = checklabel(bad, p, dd[1], dd[2], 200)); printf("C  p = %d, control with a_01 + 3: trace valuations %s, Cayley valuations %s\n", p, cb[1], cb[4])));
}

\\ ---------- F: footprints and tests at p = 5, 7 ----------
readinputs(f) =
{
  my(out = List());
  foreach(readstr(f), ln, my(c = Vecsmall(ln), k = 0);
    for(i = 1, #c, if(c[i] == 32, k = i; break));
    my(v = c[k+1..#c]);
    for(i = 1, #v, if(v[i] == 40, v[i] = 91); if(v[i] == 41, v[i] = 93));
    listput(out, [Strchr(c[1..k-1]), eval(Strchr(v))]));
  Vec(out);
}
allpts(p, b) = my(o = List([[0]])); for(x = 0, p-1, for(y = 0, p-1, if(Mod(y,p)^2 == Mod(x,p)^3 + b, listput(o, [Mod(x,p), Mod(y,p)])))); Vec(o);
modes(p) =
{
  my(seen = Set(), reps = List(), out = List([["origin", 1, [[0]]]]));
  for(u = 1, p-1, if(!setsearch(seen, u), my(c = Set(vector(p-1, a, lift(Mod(u,p)*Mod(a,p)^6)))); seen = setunion(seen, c); listput(reps, c[1])));
  foreach(Vec(reps), b, my(pts = allpts(p, b), two = [P | P <- pts, P != [0] && P[2] == 0], fl = [P | P <- pts, P != [0] && P[1] == 0]);
    listput(out, ["good", b, pts]);
    if(#two, listput(out, ["two", b, concat([[0]], two)]));
    if(#fl, listput(out, ["flex", b, concat([[0]], fl)])));
  Vec(out);
}
hom(P) = if(P == [0], [1, 0], [P[2], 1]);
tr(b, M, q) = { my(h = vector(3, k, hom(M[PK[q][k]])));
  h[1][1]*h[2][1]*h[3][2] + h[1][1]*h[2][2]*h[3][1] + h[1][2]*h[2][1]*h[3][1] + b*h[1][2]*h[2][2]*h[3][2]; }
isflex(P) = P != [0] && P[1] == 0;
lead(E, p, L, M, q, s) =
{
  my(id = PK[q], o = [i | i <- id, M[i] == [0]], f = [i | i <- id, M[i] != [0]]);
  if(#o == 3, return(Mod(sum(k = 1, 3, ev(L[id[k]], s)^3), p)));
  if(#o == 1,
    my(P1 = M[f[1]], P2 = M[f[2]]);
    if(P1[2] == 0 && P2[2] == 0, return(P1[1]^2*ev(L[f[1]], s) + P2[1]^2*ev(L[f[2]], s)));
    if(P2 == ellneg(E, P1),
      if(P1[1] == 0, return(Mod(ev(L[f[1]], s)^3 + ev(L[f[2]], s)^3, p)));
      if(ellorder(E, P1) % p, return(Mod(ev(L[f[1]], s) + ev(L[f[2]], s), p))));
    return(Mod(0, p)));
  if(#o == 0 && #select(i -> isflex(M[i]), id) == 3,
    my(m = [i | i <- id, #select(j -> M[j] == M[i], id) == 1]);
    if(#m == 1, return(Mod(ev(L[m[1]], s), p))));
  Mod(0, p);
}
slopetest(E, p, L, M) =
{
  my(SL = concat([[1,0]], vector(p, a, [a-1, 1])));
  foreach(SL, s, if(#select(q -> lead(E, p, L, M, q, s) != 0, [1..6]) == 0, return(0)));
  1;
}
mixedflex(M) = [q | q <- [1..6], #select(i -> isflex(M[i]), PK[q]) == 3 && #Set(vector(3, k, M[PK[q][k]])) == 2];
primdir(w) = my(g = gcd(w[1], w[2]), D = w/g); if(D[1] < 0 || (D[1] == 0 && D[2] < 0), D = -D); D;
comp(D) = my(e = gcdext(D[1], D[2])); [-e[2], e[1]];
flexrows(p, L, M) =
{
  my(G = Map());
  foreach(mixedflex(M), q, my(id = PK[q], m = [i | i <- id, #select(j -> M[j] == M[i], id) == 1][1], ab = [i | i <- id, i != m]);
    my(w = L[m], D = primdir(w), n = if(D[1], w[1]/D[1], w[2]/D[2]), A = comp(D), c = dt(D, L[ab[1]]), d = dt(D, L[ab[2]]));
    if(n % p && (c*d) % p,
      my(old = if(mapisdefined(G, D), mapget(G, D), []));
      mapput(G, D, concat(old, [[q, M[m][2], n, c, d, dt(L[ab[1]], A), dt(L[ab[2]], A)]]))));
  G;
}
flexcoef(p, L, M) =
{
  my(G = Mat(flexrows(p, L, M)));
  if(matsize(G)[1] == 0, return(0));
  for(k = 1, matsize(G)[1], my(rows = G[k, 2], ok = 0);
    for(u = 1, p-1, if(#select(r -> Mod(r[3]*u, p)^3 != 2*r[2]*Mod(r[4]*r[5], p)^3, rows) == 0, ok = 1; break));
    if(!ok, return(1)));
  0;
}
isunit(f, p) = my(r = f); r != 0 && valuation(r, p) == 0;
flexnext(p, L, M) =
{
  my(G = Mat(flexrows(p, L, M)));
  if(matsize(G)[1] == 0, return(0));
  for(k = 1, matsize(G)[1], my(rows = G[k, 2]);
    for(i = 1, #rows, for(j = i+1, #rows, my(r = rows[i], t = rows[j]);
      if(r[2] == t[2] && r[4]*r[5]/r[3] == t[4]*t[5]/t[3],
        my(sr = [r[6]/r[4] + r[7]/r[5], r[6]*r[7]/(r[4]*r[5]), r[4]^3 + r[5]^3],
           st = [t[6]/t[4] + t[7]/t[5], t[6]*t[7]/(t[4]*t[5]), t[4]^3 + t[5]^3], h = 1);
        while(h <= 3 && sr[h] == st[h], h++);
        if(h <= 3 && isunit(sr[h] - st[h], p), return(1))))));
  0;
}
translated(E, p, L, M, good) =
{
  for(q = 1, 6, my(id = PK[q], o = [i | i <- id, M[i] == [0]], f = [i | i <- id, M[i] != [0]]);
    if(#o == 1 && M[f[2]] == ellneg(E, M[f[1]]) && M[f[1]][1] != 0,
      my(wR = L[o[1]], wS = L[f[1]] + L[f[2]]);
      if(wS == [0,0] && wR != [0,0], return(1));
      if(wR != [0,0] && wS != [0,0] && dt(wR, wS) == 0,
        my(c = if(wR[1], wS[1]/wR[1], wS[2]/wR[2])); if(valuation(c, p) <= if(good, 1, 0), return(1)))));
  0;
}
dm(a, b) = [a[1]*b[1], a[1]*b[2] + a[2]*b[1]];
dhom(P, c) = if(P == [0], [[1,0],[0,0]], [[P[2], 3*P[1]^2*c], [1,0]]);
dtr(b, M, L, q, ax) =
{
  my(h = vector(3, k, my(i = PK[q][k]); dhom(M[i], L[i][ax])));
  dm(dm(h[1][1], h[2][1]), h[3][2]) + dm(dm(h[1][1], h[2][2]), h[3][1]) + dm(dm(h[1][2], h[2][1]), h[3][1]) + b*dm(dm(h[1][2], h[2][2]), h[3][2]);
}
diagonal(b, L, M, U, V) =
{
  if(U != V, return(0));
  my(ms = vector(6, q, vecsort(vector(3, k, my(i = PK[q][k]); L[i][1] + L[i][2]))));
  for(i = 1, 6, for(j = i+1, 6, if(ms[i] == ms[j] && dtr(b, M, L, i, 2)[2] - dtr(b, M, L, j, 2)[2] != 0, return(1))));
  0;
}
torsion(E, p, b, L, M, U, V) =
{
  if(ellorder(E, U) % p == 0 || ellorder(E, V) % p == 0, return(0));
  for(q = 1, 6, my(id = PK[q], o = [i | i <- id, M[i] == [0]], f = [i | i <- id, M[i] != [0]]);
    if(!(#o == 3 || (#o == 1 && M[f[2]] == ellneg(E, M[f[1]]))), return(0)));
  my(R = vector(6, q, [dtr(b, M, L, q, 1)[2], dtr(b, M, L, q, 2)[2]]));
  for(i = 1, 6, for(j = i+1, 6, if(dt(R[i], R[j]) != 0, return(1))));
  0;
}
\\ Theorem 7: opposite pair with sum mD and pole transverse unit, then an all-origin packet with sum b^3 = 0, sum a b^2 a unit
thm7(E, p, L, M, good) =
{
  for(q = 1, 6, my(id = PK[q], o = [i | i <- id, M[i] == [0]], f = [i | i <- id, M[i] != [0]]);
    if(#o == 1 && M[f[2]] == ellneg(E, M[f[1]]),
      my(w = L[f[1]] + L[f[2]]);
      if(w != [0,0],
        my(m = gcd(w[1], w[2]), D = primdir(w), r = valuation(m, p), A = comp(D), okp);
        okp = (dt(D, L[o[1]]) % p != 0) && if(isflex(M[f[1]]), r == 0 && dt(D, L[f[1]]) % p && dt(D, L[f[2]]) % p, r <= if(good, 1, 0));
        if(okp, for(k = 1, 6, my(jd = PK[k]);
          if(#select(i -> M[i] == [0], jd) == 3,
            my(bs = vector(3, t, dt(D, L[jd[t]])), as = vector(3, t, dt(L[jd[t]], A)));
            if(sum(t = 1, 3, bs[t]^3) == 0 && sum(t = 1, 3, as[t]*bs[t]^2) % p, return(1))))))));
  0;
}
\\ Theorem 8: pinned all-origin packet with the other two labels divisible by p^k, active pair with sum (a, b) along the free axis
thm8(E, p, L, M) =
{
  foreach([[[0,1], 1, 2], [[1,0], 2, 1]], pin, my(e = pin[1], ax = pin[2], px = pin[3]);
    for(q = 1, 6, my(id = PK[q]);
      if(#select(i -> M[i] == [0], id) == 3 && #select(i -> L[i] == e, id) == 1,
        my(oth = [i | i <- id, L[i] != e], k = vecmin(vector(2, t, vp(gcd(L[oth[t]][1], L[oth[t]][2]), p))));
        if(k >= 1, for(h = 1, 6, my(jd = PK[h]);
          for(z = 1, 3, my(pole = jd[z], pr = [jd[t] | t <- [1..3], t != z]);
            if(M[pole] == [0] && (M[pr[1]] == [0] && M[pr[2]] == [0] || (M[pr[1]] != [0] && M[pr[2]] == ellneg(E, M[pr[1]]))),
              my(a1 = L[pr[1]][ax], a2 = L[pr[2]][ax], sa = a1 + a2, sb = L[pr[1]][px] + L[pr[2]][px], kk = vp(sa, p));
              if(a1 % p && a2 % p && kk >= 1 && kk <= k && vp(sb, p) >= kk && vp(gcd(L[pole][1], L[pole][2]), p) >= kk, return(1)))))))));
  0;
}
alltests(E, p, md, L, M, U, V) =
{
  my(good = (md[1] == "good"), out = List(), b = md[2]);
  if(slopetest(E, p, L, M), listput(out, "slope"));
  if(md[1] == "flex" && #mixedflex(M), listput(out, "fractional"));
  if(good && flexcoef(p, L, M), listput(out, "flexcoef"));
  if(good && flexnext(p, L, M), listput(out, "flexnext"));
  if(translated(E, p, L, M, good), listput(out, "translated"));
  if(good && diagonal(b, L, M, U, V), listput(out, "diagonal"));
  if(torsion(E, p, b, L, M, U, V), listput(out, "torsion"));
  if(p == 5 && thm7(E, p, L, M, good), listput(out, "thm7"));
  if(p == 5 && thm8(E, p, L, M), listput(out, "thm8"));
  Vec(out);
}
pstr(P) = if(P == [0], "O", Str(lift(P[1]), ",", lift(P[2])));
{
  my(INP = readinputs("classical/rank2-uniform/part7_inputs.txt"), summary = Map());
  foreach([5, 7], p, my(MD = modes(p));
    printf("F  p = %d modes: %s\n", p, vector(#MD, k, [MD[k][1], MD[k][2], #MD[k][3]]));
    foreach(INP, lb, my(name = lb[1], L = lb[2], tot = 0, open = 0);
      foreach(MD, md, my(b = Mod(md[2], p), E = ellinit([0,0,0,0,b]));
        foreach(md[3], U, foreach(md[3], V,
          my(M = vector(9, i, elladd(E, ellmul(E, U, L[i][1]), ellmul(E, V, L[i][2]))));
          if(#select(q -> tr(b, M, q) != 0, [1..6]), next);
          tot++;
          my(res = alltests(E, p, md, L, M, U, V));
          if(#res == 0, open++);
          printf("FP %s %d %s %d %s %s %s\n", name, p, md[1], md[2], pstr(U), pstr(V), strjoin(res, ",")))));
      mapput(summary, [name, p], [tot, open])));
  printf("F  [label, p] -> [footprints, excluded by none of my tests]: %s\n", Mat(summary));
}
