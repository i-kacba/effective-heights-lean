\\ Referee replay for classical/gram-cone/PART2.md §§2-3 and PART3.md §§4-5.
\\ Independent of the author's Python: marks are built from the formulas of
\\ classical/gram-spec/SPEC.md §1, group arithmetic and discrete logarithms are
\\ PARI's (ellinit over F_p, ellmul, elllog), and every word is also checked
\\ directly in the curve group without logarithms.
\\ Run from the repository root:
\\   nice -n 19 gp -fq reviews/gram-cone/p23_certificates.gp < /dev/null

default(parisizemax, 2*10^9);
ELL = 1000003;
P1 = 54000161; P2 = 84000251;

\\ ---------- input ----------
readcsv(f) = my(L = readstr(f)); vector(#L, k, my(v = eval(Str("[", L[k], "]"))); v[2..10]);
BOARDS = readcsv("barrier/programme-a/archive.csv");
WL = readstr("classical/gram-cone/word-certificates.jsonl");
WORDS = vector(#WL, k, eval(WL[k]));
if(#BOARDS != 227 || #WORDS != 227, error("input sizes"));

\\ ---------- marks of SPEC §1 over F_p ----------
\\ entry n > 0 encodes the root n, entry n < 0 encodes the cube value -n.
values(g) = vector(9, k, if(g[k] > 0, g[k]^3, -g[k]));
esym(v) = [v[1]+v[2]+v[3], v[1]*v[2]+v[1]*v[3]+v[2]*v[3], v[1]*v[2]*v[3]];
gridD(g) =
{
  my(M = values(g), P, Q, e, f, s);
  P = vector(3, i, M[3*(i-1)+1]);                 \\ P_i = M_{i0}
  Q = vector(3, j, M[1] - M[j]);                  \\ Q_j = M_{00} - M_{0j}
  for(i = 1, 3, for(j = 1, 3, if(M[3*(i-1)+j] != P[i] - Q[j], error("not additive"))));
  e = esym(P); f = esym(Q); s = e - f;
  [s[2]^2 - 4*s[1]*s[3], s[1]];
}
\\ the nine marks reduced mod p, cell order row-major
marksmod(g, p) =
{
  my(M = values(g), Dd = gridD(g), D = Dd[1], s1 = Dd[2], r, Z = vector(9));
  if(p % 3 != 2, error("p not 2 mod 3"));
  if(D % p == 0, return(0));
  for(k = 1, 9, if(M[k] % p == 0, return(0)));
  r = vector(9, k, if(g[k] > 0, Mod(g[k], p), sqrtn(Mod(M[k], p), 3)));
  for(k = 1, 9, if(r[k]^3 != Mod(M[k], p), error("cube root")));
  for(i = 0, 2, for(j = 0, 2,
    my(row = [3*i+k | k <- [0..2], k != j], col = [3*k+j | k <- [0..2], k != i], u, B, C, L);
    u = prod(t = 1, 2, r[row[t]+1]) * prod(t = 1, 2, r[col[t]+1]);
    B = Mod(M[row[1]+1]*M[row[2]+1], p); C = Mod(M[col[1]+1]*M[col[2]+1], p);
    L = B + C - s1*M[3*i+j+1];
    Z[3*i+j+1] = [4*u, 4*L]));
  [ellinit([0, 0, 0, 0, 16*D], p), Z];
}
\\ projected logarithm row at p (normalised so the first nonzero projection is the base)
logrow(g, p, ell) =
{
  my(m = marksmod(g, p), E, Z, c, R, base = 0);
  if(m === 0, return(0));
  E = m[1]; Z = m[2];
  if(ellcard(E) != p + 1, error("not supersingular"));
  if((p+1) % ell || ((p+1)/ell) % ell == 0, error("ell does not exactly divide p+1"));
  c = (p+1)/ell;
  for(k = 1, 9, if(!ellisoncurve(E, Z[k]), error("mark not on curve")));
  R = vector(9, k, ellmul(E, Z[k], c));
  for(k = 1, 9, if(R[k] != [0], base = R[k]; break));
  if(base === 0, return(vector(9)));
  if(ellorder(E, base) != ell, error("base order"));
  vector(9, k, if(R[k] == [0], 0, elllog(E, R[k], base, ell)));
}
\\ direct group check that a word dies in the ell-quotient, no logarithms
worddies(g, p, ell, w) =
{
  my(m = marksmod(g, p), E = m[1], Z = m[2], S = [0]);
  for(k = 1, 9, S = elladd(E, S, ellmul(E, Z[k], w[k])));
  ellmul(E, S, (p+1)/ell) == [0];
}
indep(a, b, ell) = matrank(Mod(matconcat([a; b]), ell)) == 2;
l1(w) = sum(k = 1, #w, abs(w[k]));

\\ ---------- PART2 §2: the 227 short-word certificates ----------
{
  my(mx8 = 0, mn8 = 10^9, mx9 = 0, rowsA = vector(227), rowsB = vector(227), bad = 0);
  for(n = 1, 227,
    my(g = BOARDS[n], a = logrow(g, P1, ELL), b = logrow(g, P2, ELL), W = WORDS[n], L8, L9);
    if(a === 0 || b === 0, error("bad reduction at board ", n));
    if(!indep(a, b, ELL), error("dependent rows at board ", n));
    if(#W != 9, error("word count"));
    for(k = 1, 9,
      if((a*W[k]~) % ELL || (b*W[k]~) % ELL, error("log check fails ", n, " ", k));
      if(!worddies(g, P1, ELL, W[k]) || !worddies(g, P2, ELL, W[k]), error("group check fails ", n, " ", k)));
    if(matrank(Mat(vector(9, k, W[k]~))) != 9, error("words not independent over Q ", n));
    if(matrank(Mat(vector(8, k, W[k]~))) != 8, error("first eight dependent ", n));
    L8 = vecmax(vector(8, k, l1(W[k]))); L9 = vecmax(vector(9, k, l1(W[k])));
    mx8 = max(mx8, L8); mn8 = min(mn8, L8); mx9 = max(mx9, L9);
    rowsA[n] = a; rowsB[n] = b);
  print("PART2 s2: 227 boards, good reductions, independent rows, all 9x227 words vanish (logs and group law)");
  print("  range of max length of first eight words: ", mn8, " .. ", mx8, "; max over all nine: ", mx9);
  print("  board 3 rows: ", rowsA[3], " ", rowsB[3]);
  print("  (ELL/87)^2 = ", ELL^2/87^2 * 1., " > 132118641: ", ELL^2 > 132118641*87^2);
  print("  0.074*(ELL/87)^2 = ", 0.074*ELL^2/87^2, "  > 9776779: ", 74*ELL^2 > 9776779*1000*87^2);
  print("  rank three: (ELL^4/(2*121^6))^(1/3) = ", (ELL^4/(2*121^6))^(1/3)*1., " > 5421: ", ELL^4 > 2*121^6*5421^3);
  ROWSA = rowsA; ROWSB = rowsB;
}

\\ ---------- PART2 §3: two small primes at ell = 509 ----------
cent(x, m) = my(r = lift(Mod(x, m))); if(r > m\2, r - m, r);
{
  my(l = 509, p = 9161, q = 15269, spreads = vector(227), sp, a, b, d, best);
  for(n = 1, 227,
    a = logrow(BOARDS[n], p, l); b = logrow(BOARDS[n], q, l);
    if(a === 0 || b === 0 || !indep(a, b, l), error("small primes ineligible ", n));
    d = concat(vector(9, i, vector(9 - i, j, a[i]*b[i+j] - a[i+j]*b[i])));
    best = 10^9;
    for(k = 1, l - 1, best = min(best, vecmax(vector(#d, t, abs(cent(k*d[t], l))))));
    spreads[n] = best);
  print("PART2 s3: ell=509, all 227 eligible; min over scalars of max |centred minor|: ", vecmin(spreads), " .. ", vecmax(spreads), "; board 3: ", spreads[3]);
}

\\ ---------- PART2 §3 lattice envelope ----------
{
  my(c = 0);
  for(x = -12, 12, for(y = -12, 12, if(x^2 + y^2 + min(0, x*y) < 97, c++)));
  print("envelope x^2+y^2+min(0,xy)<97: ", c, " integral vectors");
}

\\ ---------- PART3 §4: dual short-vector test on all 227 control planes ----------
dualtest(a, b, ell, N) =
{
  my(Bm, G, R2, bound, res);
  Bm = mathnf(concat(Mat([a~, b~]), ell*matid(9)));      \\ basis of {v in Z^9 : v mod ell in <a,b>}
  if(abs(matdet(Bm)) != ell^7, error("index"));
  G = Bm~*Bm;
  R2 = (256*ell/(27*N))^2;
  bound = ceil(R2) - 1;                                  \\ integer norms strictly below R^2
  res = qfminim(G, bound, 0);
  res[1];
}
{
  my(fails = 0);
  for(n = 1, 227, if(dualtest(ROWSA[n], ROWSB[n], ELL, 900) != 0, fails++));
  print("PART3 s4: dual test at N=900: ", 227 - fails, " of 227 planes have no nonzero B-vector below 256*ell/(27N)");
}
\\ union bound of the counting proof, exact up to pi
fracbound(ell, N, pibound) = (16/945)*pibound^4*(256*ell/(27*N) + 3/2)^9*(ell^2-1)/(ell^9-1);
{
  print("  counting bound (pi<22/7):  ell=1000003,N=900: ", fracbound(1000003, 900, 22/7)*1.,
        "   ell=100000007,N=4200: ", fracbound(100000007, 4200, 22/7)*1.);
  print("  same with true pi:          ", fracbound(1000003, 900, Pi), "   ", fracbound(100000007, 4200, Pi));
  print("  thresholds: ell^2 > 97*900^2: ", 1000003^2 > 97*900^2, ", ell^4 > 2*97^3*900^6: ", 1000003^4 > 2*97^3*900^6,
        ", ratio ", (1000003^4/(2*97^3*900^6))*1.);
  print("              ell^2 > 2000*4200^2: ", 100000007^2 > 2000*4200^2, ", ell^4 > 2*2000^3*4200^6: ", 100000007^4 > 2*2000^3*4200^6);
}

\\ ---------- PART2 §3: one prime, p = 90053, ell = 5003, board 3 in the author's orientation ----------
\\ The author's sample grid is archive board 3 transposed; transpose back to row-major cells.
{
  my(l = 5003, p = 90053, g3 = BOARDS[3], gT, row, env = List(), counts = vector(9), rel);
  gT = vector(9, k, my(i = (k-1)\3, j = (k-1)%3); g3[3*j+i+1]);
  row = logrow(gT, p, l);
  for(x = -12, 12, for(y = -12, 12, if(x^2 + y^2 + min(0, x*y) < 97, listput(env, [x, y]))));
  rel = vector(9, k, Mod(row[k], l)/row[1]);
  for(t = 0, l,
    my(mark = vectorsmall(l), cand = List());
    for(k = 1, #env, my(v = if(t < l, env[k][1] + t*env[k][2], env[k][2]) % l); mark[v + 1] = 1);
    for(s = 1, l - 1, if(mark[s + 1], listput(cand, s)));
    for(k = 1, 9,
      my(nc = List());
      for(c = 1, #cand, if(mark[lift(cand[c]*rel[k]) + 1], listput(nc, cand[c])));
      cand = nc; counts[k] += #cand;
      if(!#cand, break)));
  print("PART2 s3 one prime: row ", row, "; surviving (direction, scale) pairs after each cell: ", counts);
}
