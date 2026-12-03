\\ Independent check of the E_4896 family of squares/sector23/PART2.md, sections 5 to 7.
\\ Written from the text; shares no code with squares/sector23/height_profile.gp.
\\
\\ A. the base point; B. exact data for many q (six squares, contents, depths, heights, local
\\ squareness of the reflected row, the mod-4 test of section 7); C. the Gram matrices over
\\ Qbar for small q, with every hypothesis of the duplication series checked exactly;
\\ D. a point with quadratic ordinate, height by PARI on the twist (q = 3); E. the subsequence
\\ q = 1 mod M for a prescribed set of primes, verified p-adically and at the real place;
\\ F. the function J_q and identity (11).
\\
\\ Run:  gp -q part2_family.gp

default(parisizemax, 2000000000);
default(realprecision, 115);
nfail = 0;
fail(msg) = { nfail++; if(nfail < 40, print("FAIL ", msg)); };
EPS = 1e-60;

d = 4896; x0 = 145^2; y0 = 127*145*161;
E = ellinit([-d^2, 0]); P = [x0, y0];
hP = ellheight(E, P)/2;

\\ ---------------------------------------------------------------------------------------------
print("A. base point");
{
  my(a = 127, b = 145, c = 161, U = (a + b)*(b + c), V = U*(a + c), R = [U, V]);
  if(!ellisoncurve(E, P) || b^2 - a^2 != d || c^2 - b^2 != d, fail("progression 127^2,145^2,161^2"));
  if(!ellisoncurve(E, R) || ellmul(E, R, 2)[1] != x0, fail("half point"));
  if(core(d) != 34 || factor(d) != [2, 5; 3, 2; 17, 1], fail("class"));
  if(gcd(x0, d) != 1 || ellorder(E, P) != 0, fail("coprime, nontorsion"));
  print("  P = (145^2, 127*145*161) on E_4896, double of (", U, ", ", V, "), class 34, hhat(P) = ", precision(hP, 19));
  print("  (1/2) log 21025 = ", precision(log(21025)/2, 19), " ; (1/2) log 4896 = ", precision(log(4896)/2, 19),
        " ; f(34) = ", precision(log(1225^2 + 1224^2)/4, 19), " ; 4 L_VY(34) = ", precision(log(34)/2 + 5*log(2)/4, 19));
}

\\ ---------------------------------------------------------------------------------------------
\\ helpers
xi(X0) = { my(X = X0*1., s = 0.); for(l = 0, 190, s += log(1 + 1/X^2)/4^(l + 1); X = (X^2 + 1)^2/(4*X*(X^2 - 1))); s };   \\ X > 1
\\ canonical height of a point with rational normalised abscissa X = A/B > 1, A odd, B even
hser(X) = { if(numerator(X) % 2 == 0 || denominator(X) % 2 == 1 || X <= 1, error("series hypothesis")); log(numerator(X))/2 + xi(X) };
dupX(X) = (X^2 + 1)^2/(4*X*(X^2 - 1));
qpsquare(n, p) = { my(v = valuation(n, p), u); if(n == 0, return(1)); if(v % 2, return(0)); u = n/p^v; if(p == 2, (numerator(u)*denominator(u)) % 8 == 1, kronecker(numerator(u)*denominator(u), p) == 1) };

PR = primes(15);            \\ 2..47
data(q) =
{
  my(Q = ellmul(E, P, q), X = Q[1], a, b);
  if(!issquare(numerator(X), &a) || !issquare(denominator(X), &b), fail("X = a^2/b^2"));
  my(m = x0*b^2, D = d*b^2, S = a^2 - m, t = abs(S), Tx = 2*x0 - X, Mm = Tx*b^2);
  \\ six genuine squares; the reflected row
  for(j = -1, 1, if(!issquare(m + j*D) || !issquare(a^2 + j*D), fail("six squares")));
  my(refl = vector(3, j, Mm + (j - 2)*D), nonsq = vector(3, j, !issquare(refl[j])));
  my(g = [gcd(D, Mm), gcd(D, m), gcd(D, a^2)], gg = vector(3, j, gcd(t, m + (j - 2)*D)));
  my(prim = gcd(m, gcd(D, t)), pos = (Mm - D > 0), dist = (t != D && 2*t != D && t != 2*D));
  my(KD = log(D/vecprod(g))/2, KS = log(t/vecprod(gg))/2, L = log(145*b));
  for(i = 1, 3, for(j = 1, 3, my(cellv = [Mm, m, a^2][i] + (j - 2)*D); if(cellv % (g[i]*gg[j]) != 0 || gcd(g[i], gg[j]) != 1, fail("crossing"))));
  for(j = 1, 3, if(!issquare(gg[j]) || (x0 + (j - 2)*d) % gg[j] != 0, fail("column contents")));
  if(abs(ellheight(E, Q)/2 - q^2*hP) > EPS, fail("hhat(qP) = q^2 hhat(P)"));
  [X, a, b, S, Tx, g, gg, prim, pos && dist, KD, KS, L, refl, nonsq]
};

print();
print("B. exact data, q odd and prime to 3*17");
print("   columns: q | sign S | positive distinct frame | window of the text | K_D=(1/2)log 4896 | K_S/L | L - q^2 hhat(P) | S mod 24 | primes p<=47 where all three reflected cells are p-adic squares | prime 3 mod 4 in b");
cntq = 0; cntnonsq = 0; cntmod4 = 0; cntexc = 0; minKS = 1.; rngdiff = [1e9, -1e9]; passcount = vector(#PR);
{
  forstep(q = 3, 61, 2,
    if(gcd(q, 51) != 1, next);
    my(r = data(q), X = r[1], b = r[3], S = r[4], Tx = r[5], g = r[6], L = r[12], refl = r[13]);
    cntq++;
    if(r[8] != 1, fail(Str("primitive q=", q)));
    \\ On the cusp at 17 the abscissa of qP is x0/q^2, so 17 | 2 x0 - X exactly when q = +-3 mod 17.
    \\ The text excludes this by taking qP close to P at 17; for other q the reflected middle shares 17 with D.
    my(exc = (q % 17 == 3 || q % 17 == 14));
    if((g == [1, b^2, 1]) == exc, fail(Str("contents (1,b^2,1) iff q != +-3 mod 17, q=", q)));
    if(!exc && abs(r[10] - log(4896)/2) > EPS, fail("K_D"));
    if(exc, cntexc++);
    if(S % 24 != 0, fail("24 | S"));
    if(vecmin(r[14]) == 0, fail(Str("a reflected cell is a square at q=", q)));
    if(issquare(Tx*(Tx^2 - d^2)), fail("reflected product square"), cntnonsq++);
    my(loc = select(p -> vecmin(vector(3, j, qpsquare(refl[j], p))) == 1, PR));
    for(k = 1, #PR, if(setsearch(Set(loc), PR[k]), passcount[k]++));
    my(fb = factor(b, 10^6)[, 1]~, bad = select(p -> p % 4 == 3, fb));
    if(#bad > 0, cntmod4++);
    my(win = (X - x0 > 0 && X - x0 < min(d/3, x0 - d)), df = L - q^2*hP);
    minKS = min(minKS, r[11]/L); rngdiff = [min(rngdiff[1], df), max(rngdiff[2], df)];
    print("   ", q, " | ", sign(S), " | ", r[9], " | ", win, " | ", !exc, " | ", precision(r[11]/L, 6), " | ", precision(df, 6), " | 0 | ", loc, " | ", if(#bad, bad[1], "none below 10^6")));
  print("   indices tested: ", cntq, " ; reflected product nonsquare in all: ", cntnonsq == cntq, " ; discarded by a prime 3 mod 4 in b (found below 10^6): ", cntmod4);
  print("   indices with q = +-3 mod 17 (reflected middle divisible by 17, so K_D smaller): ", cntexc);
  print("   L - q^2 hhat(P) stays in [", precision(rngdiff[1], 6), ", ", precision(rngdiff[2], 6), "] ; min K_S/L = ", precision(minKS, 6));
  print("   number of indices passing at p = ", PR, " : ", passcount);
}

\\ ---------------------------------------------------------------------------------------------
print();
print("C. Gram matrices over Qbar (q = 7, 13, 29, 55), hypotheses of the series checked exactly");
topminor(G) = { my(o = vecsort([G[1, 1], G[2, 2], G[3, 3]], , 5), i = o[1], j = o[2]); G[i, i]*G[j, j] - G[i, j]^2 };
gramcheck(q) =
{
  my(r = data(q), X = r[1], a = r[2], b = r[3], S = r[4], Tx = r[5], L = r[12], t = abs(S), D = d*b^2, m = x0*b^2);
  \\ deficient axis: T, P, qP.  T has rational abscissa and quadratic ordinate.
  my(XT = Tx/d, hT = hser(XT));
  \\ definition-level check of the series for T: two exact duplications, no cancellation, limit
  my(X1 = dupX(XT), X2 = dupX(X1));
  if(numerator(X1) != (numerator(XT)^2 + denominator(XT)^2)^2 || numerator(X2) != (numerator(X1)^2 + denominator(X1)^2)^2, fail("cancellation in duplication of T"));
  if(abs(log(numerator(X2))/32 - hT) > log(2)/3/16 + EPS, fail("duplication limit for T"));
  my(GD = matdiagonal([hT, hP, q^2*hP])); GD[2, 3] = GD[3, 2] = q*hP;
  if(abs(ellheight(E, P, ellmul(E, P, q))/2 - q*hP) > EPS, fail("pairing of P and qP"));
  \\ opposite axis: Q_j with abscissa N_j on E_t, radicand N_j (N_j^2 - S^2)
  my(N = vector(3, j, m + (j - 2)*D), rad = vector(3, j, N[j]*(N[j]^2 - S^2)), k = vector(3, j, hser(N[j]/t)));
  my(GS = matdiagonal(k), same = 0);
  for(i = 1, 3, for(j = i + 1, 3,
    my(w); if(issquare(rad[i]*rad[j], &w),
      same++;
      my(u = N[i]/t, v = N[j]/t, z = w/t^3, Xs = ((u + v)*(u*v - 1) - 2*z)/(u - v)^2, Xm = ((u + v)*(u*v - 1) + 2*z)/(u - v)^2);
      GS[i, j] = GS[j, i] = (hser(Xs) - hser(Xm))/4)));
  my(lam = vecmin(qfjacobi(GS)[1]), KS = r[11], KD = r[10]);
  \\ claims of sections 1 and 3 on these data
  if(!r[9], error("frame not positive"));
  my(topD = topminor(GD), topS = topminor(GS));
  if(norml2(GD*[0, q, -1]~) > EPS, fail("relation (0,q,-1)"));
  if(topD <= 5*L^2/48 || topS <= 5*L^2/48, fail(Str("top minors q=", q)));
  if(lam <= L/200, fail("opposite eigenvalue"));
  if(KS <= 0.23*L || KD >= 2*(L + log(2)/2)/(5*sqrt(3)), fail("depth window (5)"));
  for(i = 1, 3, for(j = 1, 3, if(GD[i, i] + k[j] < L - log(2)/2, fail("crossing (4)"))));
  if(q^2*log(1201)/4 >= L + log(2)/2, fail("two-support bound (3)"));
  print("   q=", q, ": L=", precision(L, 9), " K_S/L=", precision(KS/L, 8), " hhat(T)/L=", precision(hT/L, 8),
        " diag(G_S)/L=", precision(k/L, 6), " same-class opposite pairs: ", same, " lambda_min(G_S)/L=", precision(lam/L, 8),
        " top minors/(5L^2/48): ", precision(topD/(5*L^2/48), 5), ", ", precision(topS/(5*L^2/48), 5),
        " q^2 f/H=", precision(q^2*log(1201)/4/(L + log(2)/2), 5));
};
gramcheck(7); gramcheck(13); gramcheck(29); gramcheck(55);

\\ ---------------------------------------------------------------------------------------------
print();
print("D. quadratic ordinate: height by PARI on the quadratic twist against the series (q = 3)");
{
  my(r = data(3), Tx = r[5], b = r[3], n1 = Tx*b^2, facs = List(), del = 1);
  \\ squarefree part of A(Tx) = Tx (Tx^2 - d^2), through the three coprime-ish integer factors
  my(v = [n1 - d*b^2, n1, n1 + d*b^2], A = vecprod(v));
  my(fa = factor(A)); for(i = 1, #fa~, if(fa[i, 2] % 2, del *= fa[i, 1]));
  addprimes(fa[, 1]);
  \\ T' = (del*Tx, del^2*sqrt(A(Tx)/del)) on E_{d*del}
  my(w); if(!issquare(Tx*(Tx^2 - d^2)/del, &w), fail("twist class"));
  my(Et = ellinit([-(d*del)^2, 0]), Tp = [del*Tx, del^2*w]);
  if(!ellisoncurve(Et, Tp), fail("twisted point"));
  my(h1 = ellheight(Et, Tp)/2, h2 = hser(Tx/d));
  if(abs(h1 - h2) > EPS, fail("twist height vs series"));
  print("   squarefree twist has ", sizedigit(del), " digits ; hhat(T) by PARI on the twist = ", precision(h1, 25), " ; by the series = ", precision(h2, 25));
}

\\ ---------------------------------------------------------------------------------------------
print();
print("E. the subsequence q = 1 mod M for the primes 2,3,5,7,11,13,17 (p-adic and real verification)");
NP = 260;      \\ 2-adic multiplication loses about 60 digits at q near 10^6; the guard below checks what is left
xq(p, q) = ellmul(E, [x0 + O(p^NP), y0 + O(p^NP)], q)[1];
\\ all three reflected cells are squares in Q_p; at 2, 3, 17 also X (hence b) a unit; 24 | S
good(p, q) = { my(X = xq(p, q), ok = 1);
  if(padicprec(X, p) < 40, error("p-adic precision exhausted"));
  for(j = -1, 1, my(c = 2*x0 - X + j*d); if(valuation(c, p) % 2 || !issquare(c), ok = 0));
  if(d % p == 0 && valuation(X, p) != 0, ok = 0);      \\ units are required only at the primes 2, 3, 17 of d
  if(p == 2 && valuation(X - x0, 2) < 3, ok = 0);
  if(p == 3 && valuation(X - x0, 3) < 1, ok = 0);
  ok };
\\ least k with kP in the r-th formal subgroup at p
ordlevel(p, r) = { my(k = 1, P1 = [x0 + O(p^NP), y0 + O(p^NP)], R = P1);
  while(valuation(R[1], p) > -2*r, R = elladd(E, R, P1); k++; if(k > 300000, return(0))); k };
{
  my(PP = [2, 3, 5, 7, 11, 13, 17], M = 2, ords = List());
  for(i = 1, #PP,
    my(p = PP[i], found = 0);
    for(r = 1, 4,
      my(k = ordlevel(p, r));
      if(k == 0, next);
      if(vecmin(vector(12, s, good(p, 1 + s*k))) == 1, listput(ords, [p, r, k]); M = lcm(M, k); found = 1; break));
    if(!found, fail(Str("no level found at p=", p))));
  print("   [p, level r, order of P modulo the r-th formal subgroup]: ", Vec(ords), " ; M = ", M);
  \\ real place: X(qP) through the elliptic logarithm, validated against exact multiples
  my(z = real(ellpointtoz(E, P)), om = real(E.omega[1]), hits = List());
  my(xr(q) = real(ellztopoint(E, frac(q*z/om)*om)));
  forstep(q = 7, 55, 12, my(T = xr(q), Q = ellmul(E, P, q)); if(abs(T[1]/Q[1] - 1) > 1e-40 || abs(T[2]/Q[2] - 1) > 1e-40, fail("elliptic logarithm")));
  for(s = 1, 200000,
    my(q = 1 + s*M, T = xr(q), X = T[1]);
    if(X - x0 > 0.5 && X - x0 < 1632 && T[2] > 0,
      if(vecmin(vector(#PP, i, good(PP[i], q))) != 1, fail(Str("local squares at q=", q)));
      listput(hits, [q, round(X - x0)]);
      if(#hits >= 8, break)));
  if(#hits == 0, fail("no index found"),
    print("   first indices q = 1 mod M in the real window 0 < X - x0 < 1632 with positive ordinate, [q, round(X - x0)]: ", Vec(hits));
    print("   at each of them all nine cells are squares in Q_p for p in ", PP, " and positive and distinct; b has about ", round(hits[1][1]^2*hP/log(10)), " digits at the first"));
  \\ a control that the p-adic test can fail: indices not congruent to 1 mod M
  my(bad = 0, tot = 0); forstep(q = 5, 2001, 2, if(gcd(q, 51) == 1, tot++; if(vecmin(vector(#PP, i, good(PP[i], q))) != 1, bad++)));
  print("   control: of ", tot, " odd q < 2002 prime to 51, the local test fails for ", bad);
}

\\ ---------------------------------------------------------------------------------------------
print();
print("F. J_q(T) = f_q(T)/f_q(-T) and identity (11)");
\\ Miller's algorithm by double-and-add, with the vertical lines kept.  Points are [x,y] or [0].
linev(A, B, T) = {   \\ value at T of (line through A,B)/(vertical through A+B); A, B finite rational points, A+B may be O
  my(C = elladd(E, A, B), l, num);
  if(A[1] == B[1] && A[2] != B[2], return(T[1] - A[1]));           \\ vertical chord, A + B = O
  l = if(A == B, (3*A[1]^2 - d^2)/(2*A[2]), (B[2] - A[2])/(B[1] - A[1]));
  num = T[2] - A[2] - l*(T[1] - A[1]);
  if(C == [0], num, num/(T[1] - C[1]))
};
fq(q, T) = { my(f = 1, R = P, bits = binary(q));
  for(i = 2, #bits, f = f^2*linev(R, R, T); R = elladd(E, R, R); if(bits[i], f = f*linev(R, P, T); R = elladd(E, R, P))); f };
ell(Xr) = log(Xr)/2 + xi(Xr);
Jcheck(q) =
{
  my(r = data(q), X = r[1], Tx = r[5], fy = Tx*(Tx^2 - d^2), Q = ellmul(E, P, q));
  if(!r[9], error("frame not positive"));   \\ T real with T_x > d is needed in (11)
  \\ exact, in Q(sqrt(fy))
  my(yy = Mod('y, 'y^2 - fy), J = fq(q, [Tx, yy])/fq(q, [Tx, -yy]));
  if(norm(J) != 1, fail("norm one"));
  if(lift(J) == 1 || lift(J) == -1, fail("J = +-1"));
  \\ real evaluation and the right-hand side of (11) from the duplication series
  my(yr = sqrt(fy*1.), Jr = polcoef(lift(J), 0) + polcoef(lift(J), 1)*yr);
  my(xs(u, v, yu, yv) = (((u + v)*(u*v - d^2) - 2*yu*yv)/(u - v)^2)/d);   \\ X(U+V), normalised
  my(lhs = -(ell(xs(Tx*1., X*1., yr, Q[2]*1.)) - ell(xs(Tx*1., X*1., yr, -Q[2]*1.)))
           + q*(ell(xs(Tx*1., x0*1., yr, y0*1.)) - ell(xs(Tx*1., x0*1., yr, -y0*1.))));
  if(abs(lhs - log(abs(Jr))) > 1e-50, fail(Str("identity (11) at q=", q, " diff ", precision(lhs - log(abs(Jr)), 9))));
  print("   q=", q, ": norm(J)=1, J != +-1, log|J_q(T)| = ", precision(log(abs(Jr)), 12), " ; -2(R_{-+} - q R_{-0}) from the series = ", precision(lhs, 12));
};
Jcheck(7); Jcheck(13); Jcheck(19); Jcheck(23);

print();
print(if(nfail == 0, "ALL PASS", Str("FAILURES: ", nfail)));
quit
