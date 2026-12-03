\\ Independent checks for the referee report on general/theorem/THEOREM.md.
\\ PARI/GP 2.17.4.  Run from this folder:  nice -n 19 gp -q < verify.gp > verify.out
\\ Normalisation: PARI's ellheight is twice the report's canonical height
\\ (the report uses hhat ~ h(x)/2); every PARI height is divided by 2 below.
default(parisize, 256*10^6); default(parisizemax, 10^9);
\p 60
ok = 1;
fail(s) = ok = 0; print("FAIL: ", s);
hq(q) = log(max(abs(numerator(q)), denominator(q)));   \\ naive log height on P^1(Q)
fx(u) = u^3 - u;

print("== A. Thresholds of Corollaries 6 and 7 ==");
A1 = (log(12) + log(9))/6; A2 = log(72)/6 + log(2)/12;
Lc = log(8)/6; Uc = log(4)/6;
print("A1 = ", A1*1., "  A2 = ", A2*1.);
print("Cor 6, h>=192, log|d|>=3h/2 : 9M-H >= h/24-9A2-A1 = ", (192/24 - 9*A2 - A1)*1., "  (positive from h > ", 24*(9*A2 + A1)*1., ")");
print("Cor 6, h>=40,  log|d|>=4h   : 4M-H >= h/9-4A2-A1  = ", (40/9 - 4*A2 - A1)*1., "  (positive from h > ", 9*(4*A2 + A1)*1., ")");
print("Cor 7, h>=32,  log|d|>=h/2  : 9M-H >= h/8-9L-U    = ", (32/8 - 9*Lc - Uc)*1., "  (positive from h > ", 8*(9*Lc + Uc)*1., ")");
print("Cor 7, h>=16,  log|d|>=h    : 4M-H >= h/8-4L-U    = ", (16/8 - 4*Lc - Uc)*1., "  (positive from h > ", 8*(4*Lc + Uc)*1., ")");
if (192/24 - 9*A2 - A1 <= 0 || 40/9 - 4*A2 - A1 <= 0 || 32/8 - 9*Lc - Uc <= 0 || 16/8 - 4*Lc - Uc <= 0, fail("threshold"));
\\ the 9M-H expressions: Cor 6 uses H <= h/3 + A1, M >= log|d|/36 - A2;
\\ Cor 7 uses H <= h/2 - log|d|/8 + U, M >= log|d|/8 - L; recheck the algebra
\\ symbolically in the variable h at the boundary of each sector:
if (9*((3*'h/2)/36) - 'h/3 != 'h/24, fail("cor6 algebra 1"));
if (4*((4*'h)/36) - 'h/3 != 'h/9, fail("cor6 algebra 2"));
if (9*(('h/2)/8) - ('h/2 - ('h/2)/8) != 'h/8, fail("cor7 algebra 1"));
if (4*('h/8) - ('h/2 - 'h/8) != 'h/8, fail("cor7 algebra 2"));

print("\n== B. Congruent pair of Section 6 (ellheight, exact curve) ==");
{
  my(t0 = 10000, x = (t0^2+2)/(t0^2-1), z = x + 1, w = x*(x+1)*t0*(x-1), F, d, s, Ed, P1, Q1, G, reg, hP, hQ, hb);
  if (w^2 != fx(x)*fx(z), fail("pair not on surface"));
  F = fx(x); d = core(numerator(F)*denominator(F));
  print("d = ", d, "   H_B = ", max(abs(numerator(x)),denominator(x))*max(abs(numerator(z)),denominator(z)));
  if (d != 74074075185185174074074, fail("class"));
  if (!issquare(F/d, &s), fail("F/d not a square"));
  Ed = ellinit([0,0,0,-d^2,0]);
  P1 = [d*x, d^2*s]; Q1 = [d*z, d^2*s*w/F];          \\ (X,y) -> (dX, d^2 s y) from F y^2 = X^3 - X
  if (!ellisoncurve(Ed,P1) || !ellisoncurve(Ed,Q1), fail("points not on E_d"));
  print("torsion of E_d: ", elltors(Ed)[2]);
  G = ellheightmatrix(Ed, [P1,Q1])/2;                  \\ report normalisation
  reg = matdet(G);
  print("hhat(P) = ", G[1,1]*1., "  hhat(Q) = ", G[2,2]*1., "  <P,Q> = ", G[1,2]*1., "  regulator = ", reg*1.);
  if (reg < 1, fail("regulator"));
  \\ the sharper constants (11): hhat - h(X)/2 in [-log8/6, log4/6], X = fixed abscissa
  hb = hq(x) + hq(z);
  print("hhat(P)-h(x)/2 = ", (G[1,1]-hq(x)/2)*1., "  hhat(Q)-h(z)/2 = ", (G[2,2]-hq(z)/2)*1., "  allowed [", -Lc*1., ", ", Uc*1., "]");
  if (G[1,1]-hq(x)/2 < -Lc || G[1,1]-hq(x)/2 > Uc || G[2,2]-hq(z)/2 < -Lc || G[2,2]-hq(z)/2 > Uc, fail("(1) on congruent twist"));
  print("(11): M bound ", (log(d)/8 - Lc)*1., " <= min hhat ", min(G[1,1],G[2,2])*1., ";  H bound ", (hb/2 - log(d)/8 + Uc)*1., " >= max hhat ", max(G[1,1],G[2,2])*1.);
  if (log(d)/8 - Lc > min(G[1,1],G[2,2]) || hb/2 - log(d)/8 + Uc < max(G[1,1],G[2,2]), fail("(11)"));
  print("sector: h = ", hb*1., " >= 16 and log|d| = ", log(d)*1., " >= h");
}

print("\n== C. Taxicab pair of Section 6 (rigorous height intervals) ==");
\\ Fixed curve Y^2 = X^3 + 1, t = X^3 = x^3/F, doubling t -> t(t-8)^3/(64(t+1)^3).
\\ From the refereed bound (1): -log72/6 <= hhat - h(t)/6 <= log9/6, so
\\ hhat(R) lies in [h(t(2^n R))/(6*4^n) - (log72/6)/4^n, h(t(2^n R))/(6*4^n) + (log9/6)/4^n].
tdbl(t) = t*(t-8)^3/(64*(t+1)^3);
hint(R, F, n) =
{
  my(t = R[1]^3/F, ht);
  for (i = 1, n, t = tdbl(t));
  ht = hq(t)/(6*4^n);
  [ht - (log(72)/6)/4^n, ht + (log(9)/6)/4^n];
}
{
  my(p0 = 2^521-1, p1 = p0 + 888, R = 6/5, kk = R^2, K = (kk^3-1)/3, tt = p1/p0,
     l1, l2, v, den, aa, a, b, c, e, D, F, E3, P, Q, n = 5, IP, IQ, IS, ID, pair, regmin, H, vp0, vp1);
  l1 = (tt + K/tt)/2; l2 = (tt - K/tt)/(2*R);
  v = [(1+l1)/2, (1-l1)/2, (kk+l2)/2, (kk-l2)/2];
  den = lcm(apply(denominator, v)); aa = den*v; aa = aa/content(aa);
  a = aa[1]; b = aa[2]; c = aa[3]; e = aa[4];
  if (a^3 + b^3 != c^3 + e^3 || vecmin(aa) <= 0, fail("taxicab identity/positivity"));
  H = vecmax(aa);
  D = (a^3 + b^3)/e^3; F = -432*D^2;
  vp0 = valuation(F, p0); vp1 = valuation(F, p1);
  print("h = log H = ", log(H)*1., " (H has ", #digits(H), " digits);  v_p(F) = ", vp0, ", v_p'(F) = ", vp1,
        "  =>  log|d| >= 2 log(p p') = ", 2*log(p0*p1)*1., " >= 3h/2 = ", 1.5*log(H)*1.);
  if (vp0 % 6 != 2 || vp1 % 6 != 2 || 2*log(p0*p1) < 1.5*log(H) || log(H) < 192, fail("taxicab sector"));
  E3 = ellinit([0,0,0,0,F]);
  P = [12*D/(a/e + b/e), 36*D*(a/e - b/e)/(a/e + b/e)];
  Q = [12*D/(c/e + 1), 36*D*(c/e - 1)/(c/e + 1)];
  if (!ellisoncurve(E3,P) || !ellisoncurve(E3,Q), fail("taxicab marks"));
  IP = hint(P, F, n); IQ = hint(Q, F, n);
  IS = hint(elladd(E3,P,Q), F, n); ID = hint(ellsub(E3,P,Q), F, n);
  pair = [(IS[1]-ID[2])/4, (IS[2]-ID[1])/4];
  regmin = IP[1]*IQ[1] - max(pair[1]^2, pair[2]^2);
  print("hhat(P) in [", IP[1]*1., ", ", IP[2]*1., "]");
  print("hhat(Q) in [", IQ[1]*1., ", ", IQ[2]*1., "]");
  print("<P,Q>   in [", pair[1]*1., ", ", pair[2]*1., "]");
  print("regulator >= ", regmin*1., "   (doubling depth n = ", n, ")");
  print("Cor 6 bounds: H = h/3 + A1 = ", (log(H)/3 + A1)*1., " >= hhat;  M >= 2log(pp')/36 - A2 = ", (2*log(p0*p1)/36 - A2)*1.);
  if (IP[2] > log(H)/3 + A1 || IQ[2] > log(H)/3 + A1, fail("Cor 6 H bound"));
  if (regmin <= 0, fail("taxicab regulator"));
  \\ direct exclusion of the eight short words (torsion is trivial in this sector, Cor. 6 proof)
  if (P == Q || P == ellneg(E3,Q) || Q == ellmul(E3,P,2) || Q == ellmul(E3,P,-2)
      || P == ellmul(E3,Q,2) || P == ellmul(E3,Q,-2), fail("short word"));
}

print("\n== D. Counterexample of Section 3 (class 5 on the congruent surface) ==");
{
  my(E5 = ellinit([0,0,0,-25,0]), G = [-4,6], cnt = 0);
  print("hhat(G) = ", ellheight(E5,G)/2*1., ";  x(2G) = ", ellmul(E5,G,2)[1]);
  if (ellmul(E5,G,2)[1] != 1681/144, fail("2G"));
  foreach([[1,2],[2,3],[1,-3],[3,5],[-2,7]], ij,
    my(A = ellmul(E5,G,ij[1]), B = ellmul(E5,G,ij[2]), x, z, w, s, Pm, Qm);
    x = A[1]/5; z = B[1]/5; w = 5*(A[2]/25)*(B[2]/25); s = A[2]/25;
    if (w^2 != fx(x)*fx(z), fail("not on S"));
    if (core(numerator(fx(x))*denominator(fx(x))) != 5, fail("class not 5"));
    Pm = [5*x, 25*s*1]; Qm = [5*z, 25*s*w/fx(x)];      \\ marks (x,1), (z,w/f(x)) moved to E_5
    if (Pm != A || Qm != B, fail("marks"));
    if (ellsub(E5, ellmul(E5,Pm,ij[2]), ellmul(E5,Qm,ij[1])) != [0], fail("relation"));
    cnt++);
  print(cnt, " sample pairs ([i]G,[j]G): on S, class 5, marks satisfy j*P - i*Q = O");
}

print("\n== E. Quantifier check: relation curve Q = kP on the congruent surface ==");
\\ On F y^2 = X^3 - X with F = f(x), P = (x,1).  Via (X,y) -> (F X, F^2 y) this is
\\ Y^2 = X^3 - F^2 X with P -> (F x, F^2).  Then Q = [k]P gives z and w = F*y(Q).
{
  foreach([3,4], k,
    foreach([2, 3/2, 5/3, 7/2], x,
      my(F = fx(x), Ek = ellinit([0,0,0,-F^2,0]), R = ellmul(Ek, [F*x, F^2], k), z, w, HB);
      z = R[1]/F; w = F*(R[2]/F^2);
      if (w^2 != fx(x)*fx(z), fail("relation curve point not on S"));
      HB = hq(x) + hq(z);
      print("k=", k, " x=", x, ":  log H_B / log H(x) = ", (HB/hq(x))*1., "   (k^2+1 = ", k^2+1, ")")));
}

print("\n== F. Constants of the uniform rank estimate (9b), k = Q ==");
{
  foreach([["sextic Y^2=X^3+1", 6, 2, 2], ["quartic Y^2=X^3+X", 4, 2, 1]], fam,
    my(m = fam[2], K0deg = fam[3], S0 = fam[4], DD = m*K0deg, C0 = log(2*DD^2), aD, bD, Ap, Bp);
    aD = DD*(DD-1)*(log(2) + 2*C0); bD = 2*DD*(DD-1)*(DD+1)/m;
    Ap = 2*(DD*(S0+3) + aD/log(2)); Bp = 2*bD/log(2);
    print(fam[1], ": D = ", DD, ", a_D = ", aD*1., ", b_D = ", bD, ", A' = ", Ap*1., ", B' = ", Bp*1.));
  \\ torsion count N and floor mu_0 = N^-2 of Theorem 2 for the sextic family over Q
  my(DD = 6, L = log(72)/6, A0 = ceil(2^DD*exp(2*DD*(1+L))), N);
  N = 1 + 2*sum(j=1, DD, j*(2*A0+1)^(j+1));
  print("sextic over Q: A_0 = ", A0, ", N ~ 10^", round(log(N)/log(10)), ", mu_0 = N^-2 ~ 10^", -2*round(log(N)/log(10)));
}

print("\n== G. Height constants (11) on congruent twists: random sample ==");
{
  my(lo = 1, hi = -1, cnt = 0);
  forsquarefree(n = 5, 120,
    my(nn = n[1], En, pts);
    if (nn % 8 != 5 && nn % 8 != 6 && nn % 8 != 7, next);
    En = ellinit([0,0,0,-nn^2,0]);
    pts = ellratpoints(En, 2000);
    foreach(pts, Pt,
      if (#Pt < 2 || Pt[2] == 0, next);
      foreach([1,2,3], j,
        my(R = ellmul(En, Pt, j), X, dif);
        if (#R < 2 || R[2] == 0, next);
        X = R[1]/nn;                                     \\ fixed-curve abscissa
        dif = ellheight(En, R)/2 - hq(X)/2;
        lo = min(lo, dif); hi = max(hi, dif); cnt++;
        if (dif < -Lc || dif > Uc, fail(Str("(11) constant at n=", nn)))
      )));
  print(cnt, " points: hhat - h(X)/2 in [", lo*1., ", ", hi*1., "] inside [", -Lc*1., ", ", Uc*1., "]");
}

print("\n== H. Group-law curves of Corollary 6 on small examples ==");
dblF(s,t) = [-t*(2*s^3+t^3)/(s^3-t^3), s*(s^3+2*t^3)/(s^3-t^3)];
regS(r1, r2) =
{
  my(D = r1[1]^3 + r1[2]^3, Ec = ellinit([0,0,0,0,-432*D^2]), mk);
  mk = ((r) -> [12*D/(r[1]+r[2]), 36*D*(r[1]-r[2])/(r[1]+r[2])]);
  matdet(ellheightmatrix(Ec, [mk(r1), mk(r2)]))/4;
}
{
  my(r = [2,1], q = dblF(2,1));
  if (q[1]^3 + q[2]^3 != 9, fail("doubling map"));
  print("(2,1) and dblF(2,1) = ", q, ": regulator = ", regS(r, q)*1., " (dependent, expected 0)");
  print("1729 = 1^3+12^3 = 9^3+10^3: regulator = ", regS([1,12],[9,10])*1., " (below the height cutoff)");
}

print("\n== I. Elementary rank bounds of Sections 4-5 against ellrank upper bounds ==");
{
  my(bad = 0, cnt = 0);
  for (d = 2, 150,
    my(E1 = ellinit([0,0,0,0,d]), r = ellrank(E1)[2]);   \\ upper bound for rank y^2 = x^3 + d
    cnt++; if (r > 6 + 4*omega(d), bad++));
  forsquarefree(n = 1, 150,
    my(nn = n[1], r = ellrank(ellinit([0,0,0,-nn^2,0]))[2]);
    cnt++; if (r > 2*omega(2*nn), bad++));
  print(cnt, " curves, rank bound exceeded by the ellrank upper bound in ", bad, " cases");
  if (bad, fail("rank bound"));
}

print("\n", if (ok, "PASS", "FAIL"));
