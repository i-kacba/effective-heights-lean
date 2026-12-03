\\ Referee check (rank-two classes): generators, rank bounds, torsion, heights, saturation.
\\ Own script; PARI/GP 2.17.  Canonical height convention: hhat = ellheight/2 (as in the report).
default(nbthreads, 1); default(realprecision, 60);
data = [[68, [-8,24], [16,72]], [181, [12,68], [220/9,3572/27]], [199, [249/4,3955/8], [2041/225,211589/3375]]];
{
for (k = 1, #data,
  my(d = data[k][1], A = data[k][2], B = data[k][3], E, r, K, cert, hA, hB, pr, reg, S, regS, U);
  E = ellinit([0,0,0,0,16*d]);
  if (!ellisoncurve(E, A) || !ellisoncurve(E, B), error("not on curve"));
  r = ellrank(E);
  K = bnfinit(x^3 + 16*d, 1);
  cert = bnfcertify(K);
  hA = ellheight(E, A)/2; hB = ellheight(E, B)/2;
  pr = (ellheight(E, elladd(E, A, B)) - ellheight(E, A) - ellheight(E, B))/4;
  reg = hA*hB - pr^2;
  S = ellsaturation(E, [A, B], 1000);
  regS = matdet(ellheightmatrix(E, S))/4;
  U = (hA + hB)/4 + abs(pr)/2;
  printf("d=%d: generators on curve; torsion order %d; ellrank [lower, upper] = [%d, %d]; cubic field x^3+%d class number %d, bnfcertify %d\n", d, elltors(E)[1], r[1], r[2], 16*d, K.no, cert);
  printf("   hhat(A)=%.10f hhat(B)=%.10f <A,B>=%.10f regulator=%.10f; Gauss-reduced: %d\n", hA, hB, pr, reg, hA <= hB && 2*abs(pr) <= hA);
  printf("   ellsaturation at primes <= 1000: regulator ratio %.6f (1 = no index at those primes)\n", reg/regS);
  \\ Every coset of ZA+ZB in E(Q) has a representative sA+tB with |s|,|t|<=1/2, height <= U.
  \\ Silverman (Math. Comp. 1990, Thm 1.1; j = 0, b2 = 0): 1/2 h(x) <= hhat + log|Disc|/12 + 0.973.
  \\ So all points with hhat <= U have naive x-height <= exp(2(U + C)); list them and test membership.
  C = log(abs(E.disc))/12 + 0.973; Hn = ceil(exp(2*(U + C)));
  my(P = ellratpoints(E, Hn), small = 0, bad = 0);
  for (i = 1, #P, my(Q = P[i]); if (ellheight(E, Q)/2 <= U + 1e-20, small++;
      my(ok = 0); for (s = -3, 3, for (t = -3, 3, if (elladd(E, ellmul(E, A, s), ellmul(E, B, t)) == Q, ok = 1)));
      if (!ok, bad++)));
  \\ Second route, robust to a factor 2 in Silverman's constant: p-saturation for p <= 1000 means a
  \\ nontrivial index n is >= 1009, so E(Q) would have a nonzero point with hhat <= sqrt(4 reg/3)/1009.
  my(l0 = sqrt(4*reg/3)/1009, H2 = ceil(exp(2*(l0 + 2*C))), P2 = ellratpoints(E, H2), tiny = 0);
  for (i = 1, #P2, if (ellheight(E, P2[i])/2 <= l0, tiny++));
  printf("   second route: lambda0=%.6f, naive bound with doubled constant %d, %d listed, %d with hhat<=lambda0\n", l0, H2, #P2, tiny);
  printf("   saturation: rounding bound U=%.6f, Silverman C=%.4f, naive bound %d, %d listed points, %d with hhat<=U, %d outside ZA+ZB\n", U, C, Hn, #P, small, bad);
);
}
quit;
