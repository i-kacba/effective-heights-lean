\\ Referee checks for the "(2,2)" argument of squares/effective/PART2.md.
\\ PARI/GP 2.17.  Run:  nice -n 19 gp -q -f reviews/squares-22/check_links.gp < /dev/null
\\
\\ Every inequality of the argument is tested in exactly the form in which it is used, on genuine
\\ rational configurations that satisfy its hypotheses without being magic squares:
\\   A. crosses of five squares (one row and one column of the additive array)  -> (1), (2)
\\   B. pairs of doubles on one twist, read as two marks of one axis            -> (4), (5), real term, (6)
\\   C. the board with seven squares (Bremner / Sallows)                        -> (2), (5), (6) on a near-board
\\   D. all central progressions with middle root <= 20000                      -> step > e^(3/2)
\\   E. normalisation of the canonical height against exact duplication         -> (1)
\\   F. the Schur step (7) on random and extremal matrices
\\ Nothing here uses code of the report under review.

default(realprecision, 57);
default(parisizemax, 1500000000);
setrand(20261203);

LOG2 = log(2);
EPS = 1e-40;
fails = 0;
chk(ok, label) = if(!ok, fails++; if(fails <= 40, print("FAIL: ", label)));

\\ ---------- curves and heights.  hhat ~ h(x)/2 and <P,P> = hhat(P).
CURV = Map();
getcurve(n) = {
  my(C, E, Em, v);
  if(mapisdefined(CURV, n, &C), return(C));
  E = ellinit([-n^2, 0]); Em = ellminimalmodel(E, &v);
  C = [E, Em, v]; mapput(CURV, n, C); C
};
hhat(C, P) = ellheight(C[2], ellchangepoint(P, C[3]))/2;
pair2(C, P, Q) = ellheight(C[2], ellchangepoint(P, C[3]), ellchangepoint(Q, C[3]));  \\ = 2<P,Q>

\\ the mark of the progression (M-D, M, M+D) of squares, as a point of E_n, D = n k^2
mark(D, M) = {
  my(c = core(D, 1), n = c[1], k = c[2], y);
  if(!issquare(M*(M-D)*(M+D), &y), error("mark: not a point"));
  [n, [M/k^2, y/k^3]]
};

\\ exact enclosure of hhat for X = x/D > 1 from J reduced duplications (integers only)
dupint(X, J) = {
  my(A = numerator(X), B = denominator(X), A2, B2, g);
  for(j = 1, J,
    A2 = (A^2+B^2)^2; B2 = 4*A*B*(A^2-B^2); g = gcd(A2, B2); A = A2/g; B = abs(B2/g));
  [log(A)/(2*4^J), log(A+B)/(2*4^J)]
};

\\ ---------- progressions of three squares
first = Map(); middle = Map(); last = Map();
addto(~Mp, key, val) = {
  my(L);
  if(mapisdefined(Mp, key, &L), mapput(~Mp, key, concat(L, [val])), mapput(~Mp, key, [val]))
};
genprog(U, RMAX) = {
  my(a, c, b, cnt = 0);
  for(u = 2, U, for(v = 1, u-1,
    if(gcd(u, v) == 1 && (u+v) % 2 == 1,
      a = abs(u^2-2*u*v-v^2); c = u^2+v^2; b = u^2+2*u*v-v^2;
      for(k = 1, RMAX\b,
        addto(~first, (k*a)^2, k^2*(c^2-a^2));
        addto(~middle, (k*c)^2, k^2*(c^2-a^2));
        addto(~last, (k*b)^2, k^2*(c^2-a^2));
        cnt++))));
  cnt
};

\\ ====================== D. central progressions: step > e^(3/2)
partD() = {
  my(keys = Vec(middle), cnt = 0, mn = oo, c, L);
  for(t = 1, #keys,
    c = sqrtint(keys[t]); L = mapget(middle, keys[t]);
    for(s = 1, #L, cnt++; chk(L[s]^2 > c^3, "step <= e^(3/2)"); mn = min(mn, 1.*L[s]^2/c^3)));
  print("D. central progressions tested: ", cnt, "; min of step^2/e^3 = ", precision(mn, 9),
        " (the argument needs > 1; the proof gives > 1, the prior Lean statement > 2)");
};

\\ ====================== A. crosses of five squares: (1) and (2)
partA(CAP) = {
  my(roles = [first, middle, last], cnt = 0, bycase = matrix(3, 3), mnslack = oo, mnrel = oo, worst,
     keys, Cc, LD, LS, D, S, m, Mi, Nj, g, gp, P, Q, CP, CQ, hP, hQ, lo, slack, L, seen = 0, total = 0);
  for(pass = 1, 2,
    \\ pass 1 counts, pass 2 samples about CAP crosses uniformly
    seen = 0;
    for(jj = 1, 3, for(ii = 1, 3,
      keys = Vec(roles[jj]);
      for(t = 1, #keys,
        Cc = keys[t];
        if(mapisdefined(roles[ii], Cc, &LS),
          LD = mapget(roles[jj], Cc);
          for(a = 1, #LD, for(b = 1, #LS,
            D = LD[a]; S = LS[b];
            m = Cc - (ii-2)*S - (jj-2)*D;
            if(D != S && m > D + S && gcd(m, gcd(D, S)) == 1,
              seen++;
              if(pass == 2 && (total <= CAP || random(total) < CAP),
                Mi = Cc - (jj-2)*D; Nj = Cc - (ii-2)*S;      \\ M_i = m + iS, N_j = m + jD
                g = gcd(Mi, D); gp = gcd(Nj, S);
                P = mark(D, Mi); Q = mark(S, Nj);
                CP = getcurve(P[1]); CQ = getcurve(Q[1]);
                hP = hhat(CP, P[2]); hQ = hhat(CQ, Q[2]);
                chk(Cc % (g*gp) == 0, "g g' does not divide the cell");
                chk(gcd(g, gp) == 1, "g, g' not coprime");
                lo = log(Mi/g)/2;
                chk(hP >= lo - EPS && hP <= lo + LOG2/3 + EPS, "(1) fails for P");
                lo = log(Nj/gp)/2;
                chk(hQ >= lo - EPS && hQ <= lo + LOG2/3 + EPS, "(1) fails for Q");
                chk(2*Mi*Nj > m*Cc, "ratio M N / C <= m/2");
                L = log(m)/2;
                slack = hP + hQ - (L - LOG2/2);
                chk(slack > 0, "(2) fails");
                if(slack < mnslack, mnslack = slack; worst = [m, D, S, ii-2, jj-2]);
                mnrel = min(mnrel, (hP + hQ)/(L - LOG2/2));
                bycase[ii, jj]++; cnt++)))))));
    );
    if(pass == 1, total = seen));
  print("A. crosses available: ", total, "; tested: ", cnt, "; by (i,j): ", bycase);
  print("   min of hhat(P_i)+hhat(Q_j) - (L - log(2)/2) = ", precision(mnslack, 12), " at [m,D,S,i,j] = ", worst);
  print("   min of (hhat(P_i)+hhat(Q_j)) / (L - log(2)/2) = ", precision(mnrel, 12));
};

\\ ====================== B. pairs of doubles on one twist: (4), (5), real term, (6)
\\ one pair, one reading.  vij = v_2(i-j): 0 for adjacent marks, 1 for the two end marks.
statB = vector(12);    \\ 1 pairs*readings, 2 equality in (5), 3.. see below
mxR = 0; mxratio = 0; mnslackB = oo; mxreal = -oo;
oneReading(n, k, m, S, vij, Xp, Xm, G2) = {
  my(D = n*k^2, lc = 1, KS, b5, Fsum, Ainf, R, realb, rhs, fa, p, s, dp, ex, Mlo, Mhi);
  \\ hypotheses of (5) at the prime 2: the nine cells m + iS + jD are odd and 8 | S, 8 | D, as on a primitive board.
  \\ (Two doubles of different 2-adic pole depth give an even middle after clearing denominators: not board-like.)
  if(denominator(m) != 1 || denominator(S) != 1 || m % 2 == 0 || S % 8 || D % 8, statB[5]++; return);
  if(gcd(m, gcd(D, S)) != 1, statB[6]++);
  for(j = -1, 1, lc = lcm(lc, gcd(S, m + j*D)));
  KS = log(S/lc)/2;
  b5 = KS - (1 - vij/2)*LOG2;
  Fsum = log(denominator(Xp)/denominator(Xm))/4;
  Ainf = log(max(1, abs(Xp))/max(1, abs(Xm)))/4;
  R = G2 - Fsum - Ainf;
  chk(abs(R) <= LOG2/6 + EPS, "pairing remainder > log(2)/6");
  mxR = max(mxR, abs(R));
  chk(abs(Fsum) <= b5 + EPS, Str("(5) fails: n=", n, " m=", m, " S=", S));
  if(abs(abs(Fsum) - b5) < EPS, statB[2]++);
  \\ real term: 2(u+v)/|u-v| with u+v = (M+M')/D, |u-v| = |M-M'|/D
  Mlo = if(vij, m - S, m); Mhi = m + S;
  realb = log(2*(Mlo + Mhi)/(Mhi - Mlo))/2;
  chk(abs(Ainf) <= realb + EPS, "real term bound fails");
  mxreal = max(mxreal, abs(Ainf) - realb);
  if(m > S, chk(realb < log(6*m/S)/2 + EPS, "6m/S form fails"));
  rhs = b5 + realb + LOG2/6;
  chk(abs(G2) <= rhs + EPS, "(6) in exact form fails");
  mxratio = max(mxratio, abs(G2)/rhs);
  mnslackB = min(mnslackB, rhs - abs(G2));
  statB[1]++; if(vij, statB[8]++, statB[7]++);
  \\ prime by prime, on the primes below 10^6 of S D
  fa = factor(S*D, 10^6)[, 1];
  for(t = 1, #fa,
    p = fa[t];
    if(isprime(p),
      s = valuation(S, p);
      dp = abs(max(0, -valuation(Xp, p)) - max(0, -valuation(Xm, p)));
      if(p == 2,
        ex = 2*(s - 2 + vij),
        ex = 2*(s - max(max(min(s, valuation(m-D, p)), min(s, valuation(m, p))), min(s, valuation(m+D, p)))));
      chk(dp == ex, Str("local term at p=", p));
      statB[3]++; if(ex, statB[4]++)));
};

partB(NLIST, CMAX) = {
  my(E, r, G, C, pts, R, P, x, k, M1, M2, Xp, Xm, G2, np = 0, ncurves = 0, r1 = 0, r2 = 0, co);
  for(t = 1, #NLIST,
    my(n = NLIST[t]);
    E = ellinit([-n^2, 0]);
    r = ellrank(E);
    G = r[4];
    if(#G == 0, next);
    if(#G > 2, G = G[1..2]);
    ncurves++; if(#G == 1, r1++, r2++);
    C = getcurve(n);
    \\ doubles 2(a G1 + b G2)
    pts = List();
    co = if(#G == 1, CMAX + 5, CMAX + 1);
    for(a = 0, co, for(b = if(#G == 2, if(a == 0, 1, -co), 0), if(#G == 2, co, 0),
      if(a == 0 && b == 0, next);
      R = ellmul(E, G[1], a);
      if(#G == 2, R = elladd(E, R, ellmul(E, G[2], b)));
      P = ellmul(E, R, 2);
      if(P != [0] && sizedigit(numerator(P[1])) < 1500, listput(pts, P))));
    for(a = 1, #pts, for(b = a+1, #pts,
      my(P1 = pts[a], P2 = pts[b]);
      if(P1[1] == P2[1], next);
      if(random(100) < 40 || #pts < 12,
        k = lcm(sqrtint(denominator(P1[1])), sqrtint(denominator(P2[1])));
        M1 = P1[1]*k^2; M2 = P2[1]*k^2;
        if(M1 > M2, my(tmp = M1); M1 = M2; M2 = tmp);
        Xp = elladd(E, P1, P2)[1]/n; Xm = ellsub(E, P1, P2)[1]/n;
        G2 = pair2(C, P1, P2);
        np++;
        \\ adjacent reading: M_0 = M1, M_1 = M2
        oneReading(n, k, M1, M2 - M1, 0, Xp, Xm, G2);
        \\ end reading: M_{-1} = M1, M_1 = M2
        oneReading(n, k, (M1+M2)/2, (M2-M1)/2, 1, Xp, Xm, G2)))));
  print("B. curves with points: ", ncurves, " (", r1, " with one generator found, ", r2, " with two); pairs of doubles: ", np,
        "; board-like readings tested: ", statB[1], " (", statB[7], " as neighbours, ", statB[8], " as end marks)",
        "; readings skipped (even middle or 8 not dividing S): ", statB[5],
        "; tested readings with gcd(m,D,S) > 1: ", statB[6]);
  print("   (5): |sum_p A_p| <= K_S - (1 - v_2(i-j)/2) log 2 in every reading; equality in ", statB[2], " readings");
  print("   prime-by-prime checks: ", statB[3], " (", statB[4], " with nonzero mass)");
  print("   max pairing remainder |R| = ", precision(mxR, 12), "   (bound used: log(2)/6 = ", precision(LOG2/6, 12), ")");
  print("   max of |A_inf| - (1/2)log(2(u+v)/|u-v|) = ", precision(mxreal, 12), " (must be <= 0)");
  print("   max of |2G_ij| / (right side of (6), exact form) = ", precision(mxratio, 12),
        "; min slack = ", precision(mnslackB, 12));
};

\\ ====================== C. the board with seven squares
partC() = {
  my(e = 425, m = e^2, D = 138600, S = 41496, L = log(e), sq, P = vector(3), Q = vector(3), okP = vector(3), okQ = vector(3),
     hP = vector(3), hQ = vector(3), n, k, C, lc, KS, KD, c0 = log(6)/4 - LOG2/6, G2, lhs, cnt = 0);
  sq = 0; for(i = -1, 1, for(j = -1, 1, if(issquare(m + i*S + j*D), sq++)));
  print("C. seven-square board: m = 425^2, D = ", D, ", S = ", S, "; square cells: ", sq,
        "; gcd(m,D,S) = ", gcd(m, gcd(D, S)), "; D > e^(3/2): ", D^2 > e^3, ", S > e^(3/2): ", S^2 > e^3);
  for(i = -1, 1,
    okP[i+2] = issquare((m+i*S-D)*(m+i*S)*(m+i*S+D)) && issquare(m+i*S) && issquare(m+i*S-D);
    if(okP[i+2], P[i+2] = mark(D, m+i*S); hP[i+2] = hhat(getcurve(P[i+2][1]), P[i+2][2])));
  for(j = -1, 1,
    okQ[j+2] = issquare((m+j*D-S)*(m+j*D)*(m+j*D+S)) && issquare(m+j*D) && issquare(m+j*D-S);
    if(okQ[j+2], Q[j+2] = mark(S, m+j*D); hQ[j+2] = hhat(getcurve(Q[j+2][1]), Q[j+2][2])));
  print("   genuine D-axis marks (i=-1,0,1): ", okP, "; genuine S-axis marks (j=-1,0,1): ", okQ);
  for(i = 1, 3, for(j = 1, 3, if(okP[i] && okQ[j],
    cnt++;
    chk(hP[i] + hQ[j] > L - LOG2/2, "(2) on the seven-square board");
    print("   (2) for (i,j) = (", i-2, ",", j-2, "): hhat(P)+hhat(Q) = ", precision(hP[i]+hQ[j], 9),
          " > L - log(2)/2 = ", precision(L - LOG2/2, 9)))));
  lc = 1; for(j = -1, 1, lc = lcm(lc, gcd(S, m + j*D))); KS = log(S/lc)/2;
  lc = 1; for(i = -1, 1, lc = lcm(lc, gcd(D, m + i*S))); KD = log(D/lc)/2;
  print("   K_S = ", precision(KS, 9), " = ", precision(KS/L, 6), " L;  K_D = ", precision(KD, 9), " = ", precision(KD/L, 6), " L");
  for(i = 1, 3, for(j = i+1, 3, if(okP[i] && okP[j],
    C = getcurve(P[i][1]);
    G2 = pair2(C, P[i][2], P[j][2]);
    lhs = abs(G2)/2;
    chk(lhs <= L/8 + KS/2 + c0, "(6) on the seven-square board");
    print("   (6) for D-axis marks ", i-2, ",", j-2, ": |G_ij| = ", precision(lhs, 9), " <= L/8 + K_S/2 + c = ",
          precision(L/8 + KS/2 + c0, 9));
    print("        heights: ", precision(hP[i], 9), ", ", precision(hP[j], 9), "; (3) threshold 3L/8 = ", precision(3*L/8, 9)))));
  for(i = 1, 3, if(okP[i], chk(hP[i] >= KD - EPS, "hhat(P_i) >= K_D")));
  for(j = 1, 3, if(okQ[j], chk(hQ[j] >= KS - EPS, "hhat(Q_j) >= K_S")));
};

\\ ====================== E. normalisation of hhat
partE() = {
  my(tests = [[138600, 425^2], [138600, 373^2], [41496, 205^2], [24, 25], [120, 169], [3000, 65^2], [2016, 65^2]],
     P, C, h, I, mx = 0);
  for(t = 1, #tests,
    P = mark(tests[t][1], tests[t][2]); C = getcurve(P[1]);
    h = hhat(C, P[2]);
    I = dupint(tests[t][2]/tests[t][1], 6);
    chk(h > I[1] - 1e-30 && h < I[2] + 1e-30, "PARI height outside the exact duplication enclosure");
    mx = max(mx, I[2] - I[1]));
  print("E. PARI ellheight/2 lies in the exact duplication enclosure for ", #tests,
        " marks (largest enclosure width ", precision(mx, 6), "): normalisation hhat ~ h(x)/2 confirmed");
};

\\ ====================== F. Schur step (7)
partF(NT) = {
  my(a, b, u0, v0, w0, u1, v1, h, mx = 0, d);
  for(t = 1, NT,
    a = 1.; b = random(1.)*0.999;
    u0 = a*(1 + if(random(4), random(1.)*3, 0)); v0 = a*(1 + if(random(4), random(1.)*3, 0));
    w0 = b*if(random(3), 2*random(1.)-1, (-1)^random(2));
    u1 = b*if(random(3), 2*random(1.)-1, (-1)^random(2));
    v1 = b*if(random(3), 2*random(1.)-1, (-1)^random(2));
    d = u0*v0 - w0^2;
    h = (v0*u1^2 + u0*v1^2 - 2*w0*u1*v1)/d;
    chk(d > 0 && h <= 2*b^2/(a-b)*(1 + 1e-30), "Schur bound fails");
    mx = max(mx, h*(a-b)/(2*b^2)));
  print("F. Schur step on ", NT, " random matrices: max of h / (2b^2/(a-b)) = ", precision(mx, 9), " (sharp value 1)");
};

\\ ====================== run
{
  my(nprog = genprog(160, 60000));
  print("progressions of three squares generated: ", nprog);
  partE();
  partD();
  partA(6000);
  partB([5, 6, 7, 13, 14, 15, 21, 22, 23, 29, 30, 31, 34, 37, 38, 39, 41, 46, 47, 53, 55, 61, 62, 65, 69, 70, 77, 78, 85, 86,
         93, 94, 101, 102, 109, 110, 111, 118, 119, 133, 134, 137, 138, 141, 142, 145, 149, 154, 157, 158, 161, 165, 166,
         173, 174, 181, 182, 190, 194, 205, 210, 219, 221, 226, 330, 546, 1155], 2);
  partC();
  partF(200000);
  print(if(fails, Str("FAILURES: ", fails), "ALL CHECKS PASSED"));
}
quit;
