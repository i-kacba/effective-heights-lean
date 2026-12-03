\\ Referee checks for stage0/gap-index/PART3.md, section 2 (and the index bounds (3), (4) on real data).
\\ Class 7: F_7: b^3 - a^3 = 7, P = (1,2) = (84,756) on E^-_7: Y^2 = X^3 - 432*49.
\\ A read (X,Y) on E^- is positive (0 < a < b) iff X > 0 and Y > 36m (exact test).
\\ Run:  nice -n 19 gp -q part3_packets.gp > part3_packets.out

default(realprecision, 80); default(parisizemax, 2^31);
m = 7; E = ellinit([0, -432*m^2]); P = [84, 756];
fromE(Q) = [(Q[2]-36*m)/(6*Q[1]), (Q[2]+36*m)/(6*Q[1])];
ispos(Q) = Q != [0] && Q[1] > 0 && Q[2] > 36*m;
hO(Q) = ellheight(E, Q) / 2;
frac1(x) = x - floor(x);
\\ circle coordinate, oriented so that P lies in (0,1/3)
w1 = E.omega[1];
th0 = frac1(real(ellpointtoz(E, P)) / w1);
sgn = if (th0 < 1/3, 1, -1);
thetac(Q) = frac1(sgn * real(ellpointtoz(E, Q)) / w1);
inarc(t) = t > 0 && t < 1/3;
printf("thetac(P) = %.12f\n", thetac(P));

\\ ---- 1. positive arc = (0,1/3): exact positivity of nP and -nP versus the circle coordinate
{
  my(Q = [0], bad = 0, npos = 0, prevb = oo, nmax = 400, th = thetac(P), sorted = List());
  for (n = 1, nmax,
    Q = elladd(E, Q, P);
    my(t = frac1(n * th), tneg = frac1(-n * th));
    if (ispos(Q) != inarc(t), bad++);
    if (ispos(ellneg(E, Q)) != inarc(tneg), bad++);
    if (ispos(Q), npos++; listput(sorted, [t, fromE(Q)])));
  \\ along the arc both endpoints decrease with theta
  my(S = vecsort(Vec(sorted), 1), mono = 1);
  for (i = 2, #S, if (!(S[i][2][1] < S[i-1][2][1] && S[i][2][2] < S[i-1][2][2]), mono = 0));
  printf("1. n=1..%d: exact positivity of nP and -nP agrees with theta in (0,1/3) in all cases: %s (%d positive multiples); endpoints strictly decrease along theta: %s\n",
         nmax, bad == 0, npos, mono);
  if (bad || !mono, error("arc"));
}

\\ ---- 2. explicit packets for given signed words: find t with all {k_j t theta} in (eps, 1/3-eps),
\\         then verify everything exactly
packet(word, eps) =
{
  my(th = thetac(P), t = 0, N = vecmax(abs(word)));
  if (gcd(word) != 1, error("word not primitive"));
  for (s = 1, 10^6, if (vecmin(vector(3, j, min(frac1(word[j]*s*th) - eps, 1/3 - eps - frac1(word[j]*s*th)))) > 0, t = s; break));
  if (!t, error("no multiple found"));
  my(G = ellmul(E, P, t), R = vector(3, j, ellmul(E, G, word[j])));
  if (!vecmin(vector(3, j, ispos(R[j]))), error("not positive"));
  my(ab = vector(3, j, fromE(R[j])));
  for (j = 1, 3, if (ab[j][2]^3 - ab[j][1]^3 != m, error("not on F_7")));
  my(ends = concat(vector(3, j, ab[j])));
  if (#Set(ends) != 6, error("endpoints not distinct"));
  \\ integral packet: common denominator n; gap g = m n^3; largest root z
  my(n = lcm(vector(6, i, denominator(ends[i]))), z = n * vecmax(ends), g = m * n^3);
  my(q = vector(3, j, 3 * hO(R[j])), qG = 3 * hO(G), ell = log(4/3)/3);
  my(HG = max(abs(numerator(fromE(G)[1]/fromE(G)[2])), abs(denominator(fromE(G)[1]/fromE(G)[2]))));
  my(lhs = N^2 * qG, rhs = min(log(z), log(g)/2) + log(3)/3);
  my(ok3 = N^2*ell <= lhs && abs(lhs - vecmax(q)) < 1e-30 && lhs <= rhs);
  my(ok4 = log(HG) < log(2) + log(z)/N^2);
  printf("   word %s: G = %d*P, digits of n = %d, log z = %.2f; (3) N^2 q(G) = %.3f <= %.3f: %s; (4) log H(G) = %.3f < log 2 + log z/N^2 = %.3f: %s\n",
         word, t, #digits(n), log(z), lhs, rhs, ok3, log(HG), log(2) + log(z)/N^2, ok4);
  if (!ok3 || !ok4, error("index bounds"));
  [t, ab];
}
{
  print("2. explicit isolated positive rank-one packets on class 7 (exact arithmetic):");
  my(A = packet([1, -3, 5], 1e-6));
  my(B = packet([5, 7, 12], 1e-6));
  my(C = packet([11, 13, 17], 1e-6));
  my(D = packet([9, -14, 19], 1e-6));
  \\ two different multiples for one word give projectively different packets
  my(th = thetac(P), word = [5, 7, 12], found = List());
  for (s = 1, 5000, if (#found == 2, break);
    if (vecmin(vector(3, j, min(frac1(word[j]*s*th) - 1e-6, 1/3 - 1e-6 - frac1(word[j]*s*th)))) > 0, listput(found, s)));
  my(G1 = ellmul(E, P, found[1]), G2 = ellmul(E, P, found[2]));
  my(S1 = Set(vector(3, j, fromE(ellmul(E, G1, word[j])))), S2 = Set(vector(3, j, fromE(ellmul(E, G2, word[j])))));
  printf("   word [5,7,12] at G = %d*P and %d*P: normalized read sets differ: %s\n", found[1], found[2], S1 != S2);
}

\\ ---- 3. width-limited packets with unbounded primitive index: reads P, [k1]P, [k2]P with theta near thetac(P)
{
  my(th = thetac(P), ks = List(), tol = 0.004);
  for (k = 2, 3000, if (#ks == 2, break);
    if (abs(frac1(k*th) - th) < tol, listput(ks, k)));
  my(word = [1, ks[1], ks[2]], R = vector(3, j, ellmul(E, P, word[j])));
  my(ab = vector(3, j, fromE(R[j])), lows = vector(3, j, ab[j][1]^3));
  my(width = vecmax(lows) - vecmin(lows));
  printf("3. word %s (primitive since it contains 1): all positive: %s; lower-cube width = %.4f < gap 7: %s\n",
         word, vecmin(vector(3, j, ispos(R[j]))) == 1, width, width < 7);
  if (!(width < 7), error("width"));
}

\\ ---- 4. every primitive triple of distinct positive indices <= 12 occurs on class 7 (float search of the multiple;
\\         exact verification for all triples with largest index <= 7)
{
  my(th = thetac(P), cnt = 0, ex = 0);
  forvec(v = [[1, 12], [1, 12], [1, 12]], if (gcd(v) != 1, next);
    my(N = v[3], t = 0);
    for (s = 1, 10^5, if (frac1(s*th) > 1e-9 && frac1(s*th) < 1/(3*N) - 1e-9, t = s; break));
    if (!t, error("no multiple"));
    cnt++;
    if (N <= 7,
      my(G = ellmul(E, P, t));
      if (!vecmin(vector(3, j, ispos(ellmul(E, G, v[j])))), error("exact positivity"));
      ex++), 2);
  printf("4. %d primitive triples 1<=k1<k2<k3<=12 realised (multiple found with theta < 1/(3N)); %d verified exactly\n", cnt, ex);
}
