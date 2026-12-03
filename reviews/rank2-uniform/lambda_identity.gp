\\ Referee check of classical/rank2-uniform/REPORT.md §4 (the 1 - omega coupling), own code.
\\
\\ On E_d : y^2 = x^3 + 16d over Q(w), w^2 + w + 1 = 0, the endomorphism lambda = 1 - w is
\\ computed DIRECTLY as P - [w]P with PARI's elladd over the number field (no use of the report's
\\ chord formula). Then, for rational points P (small combinations of the generators PARI's
\\ ellrank returns), it checks:
\\   A1  t(lambda P) = -(t+4)^3/(27 t^2) exactly, t = x^3/(16d);
\\   A2  e_p(lambda P) = e_p(P) + v_p(t)^+/3 at every p >= 5 dividing the data (valuation units,
\\       e_p(R) = (-v_p(t(R)))^+/6), including p | d; records the failures at p = 2, 3;
\\   A3  |v_P(f)| = v_p(t)^+ at every prime P of Q(sqrt d) above such p, f = (y+4 sqrt d)/(y-4 sqrt d),
\\       valuations normalised by v(p) = 1;
\\   A4  the ramified lower bounds: e_p(lambda P) >= 1/3 if v_p(16d) = 2, 4 mod 6 and >= 1/6 if
\\       v_p(16d) = 1, 5 mod 6 (and prints the minimum actually observed per residue);
\\   A5  heights: hhat(lambda P) = 3 hhat(P) and the floor
\\       hhat(lambda P) >= sum_{p>=5} e_p(lambda P) log p - 0.677, hhat normalised as h(x)/2.
\\ PARI's ellheight over a number field K is not degree-normalised and uses the h(x) scale, so the
\\ SPEC normalisation is ellheight/(2[K:Q]); over Q it is ellheight/2 (checked below by duplication).
\\ Heights are floating point (numerical evidence); A1-A4 are exact.
\\ Run from the repository root:  nice -n 19 gp -fq reviews/rank2-uniform/lambda_identity.gp < /dev/null

default(parisizemax, 10^9);
nfw = nfinit(w^2 + w + 1);
pospart(a) = max(a, 0);
\\ primes below 10^6 dividing n (partial factorisation: large cofactors are not tested)
sp(n) = my(F = factor(n, 10^6)[,1]~); select(p -> p > 1 && p < 10^6, F);

\\ e_p in valuation units from a rational t (oo for t = oo is never needed: points are finite)
ep(t, p) = pospart(-valuation(t, p))/6;

\\ check normalisation of ellheight on one point by duplication
{
  my(E = ellinit([0,0,0,0,16*17]), P = ellrank(E)[4][1], Q = P, k = 6, hx);
  for(i = 1, k, Q = elladd(E, Q, Q));
  hx = log(max(abs(numerator(Q[1])), abs(denominator(Q[1]))))/4^k;
  printf("normalisation: ellheight(P) = %.6f, h(x(2^%d P))/4^%d = %.6f\n", ellheight(E, P), k, k, hx);
}

DLIST = [6250, -12500, 18750, 1029, -1029, 17, -11, 2*5, 3*5^2, 6*5^3, 2*5^4, 3*5^5, -2*5, -5^2*7, 7*11, 7^2*2, -7^4*3, 11^5*2, 13*5^2, 31*2, -43, 5*7^2*11^4, 19*13^5, 37, -26];

{
  my(cntA1 = 0, cntA2 = 0, failA2 = 0, cntA3 = 0, failA3 = 0, bad23 = [0, 0], cnt23 = [0, 0],
     minram = vector(5, i, oo), cntA4 = 0, failA4 = 0, worstfloor = oo, worstratio = 0,
     npts = 0, ncurves = 0, positiveCayley = 0);
  foreach(DLIST, d,
    my(E = ellinit([0,0,0,0,16*d]), Enf = ellinit([0,0,0,0,16*d], nfw), G = ellrank(E)[4], pts = List(),
       K2, sq = issquare(d), PR);
    if(#G == 0, printf("d = %d: no points from ellrank, skipped\n", d); next);
    printf("d = %d: %d generator(s) used\n", d, min(#G, 2));
    ncurves++;
    G = G[1..min(#G, 2)];
    if(#G == 1,
      for(a = 1, 6, listput(pts, ellmul(E, G[1], a))),
      for(a = -2, 2, for(b = 0, 2, if(a || b,
        my(P = elladd(E, ellmul(E, G[1], a), ellmul(E, G[2], b))); if(P != [0], listput(pts, P))))));
    if(!sq, K2 = nfinit(y^2 - d));
    foreach(pts, P,
      if(P[1] == 0, next);   \\ x = 0 is torsion
      npts++;
      my(t = P[1]^3/(16*d), wP = [w*P[1], P[2]], L, tL, tLq, plist, hP, hL, floorsum = 0);
      L = elladd(Enf, [P[1], P[2]], ellneg(Enf, wP));
      if(L == [0], error("lambda P = O for nonzero abscissa"));
      tL = nfalgtobasis(nfw, L[1]^3/(16*d));
      if(tL[2] != 0, error("t(lambda P) not rational"));
      tLq = tL[1];
      if(tLq != -(t+4)^3/(27*t^2), error("A1 fails at d = ", d)); cntA1++;
      plist = setunion(setunion(sp(numerator(t)), sp(denominator(t))), setunion(sp(16*d), sp(numerator(t+4) + (t+4 == 0))));
      plist = select(p -> p > 1, setunion(plist, [2, 3]));
      foreach(plist, p,
        my(lhs = ep(tLq, p), rhs = ep(t, p) + pospart(valuation(t, p))/3);
        if(p >= 5, cntA2++; if(lhs != rhs, failA2++; printf("A2 FAIL d=%d p=%d\n", d, p)));
        if(p == 2 || p == 3, my(k = if(p == 2, 1, 2)); cnt23[k]++; if(lhs != rhs, bad23[k]++));
        \\ A3: Cayley valuations at the primes of Q(sqrt d) above p
        if(p >= 5,
          my(vt = pospart(valuation(t, p)));
          if(sq,
            my(r = sqrtint(abs(d))*sign(d), fv = (P[2] + 4*r)/(P[2] - 4*r));
            cntA3++; if(abs(valuation(fv, p)) != vt, failA3++),
            my(dec = idealprimedec(K2, p));
            foreach(dec, pr, cntA3++;
              if(abs(nfeltval(K2, P[2] + 4*y, pr) - nfeltval(K2, P[2] - 4*y, pr))/pr.e != vt, failA3++; printf("A3 FAIL d=%d p=%d\n", d, p))));
          if(vt > 0, positiveCayley++));
        \\ A4: ramified places
        if(p >= 5, my(r6 = valuation(16*d, p) % 6);
          if(r6 != 0, minram[r6] = min(minram[r6], lhs));
          if(r6 == 2 || r6 == 4, cntA4++; if(lhs < 1/3, failA4++));
          if(r6 == 1 || r6 == 5, cntA4++; if(lhs < 1/6, failA4++)));
        if(p >= 5, floorsum += lhs*log(p)));
      \\ A5: heights
      hP = ellheight(E, P)/2;
      hL = ellheight(Enf, L)/(2*2);
      worstratio = max(worstratio, abs(hL - 3*hP));
      worstfloor = min(worstfloor, hL - (floorsum - 0.677))));
  printf("curves used %d, rational points %d\n", ncurves, npts);
  printf("A1 exact isogeny invariant: %d checks, 0 failures\n", cntA1);
  printf("A2 depth identity at p>=5: %d place checks, %d failures\n", cntA2, failA2);
  printf("   (p = 2: %d of %d records violate the p>=5 formula; p = 3: %d of %d)\n",
         bad23[1], cnt23[1], bad23[2], cnt23[2]);
  printf("A3 |v(f)| = v(t)^+ at primes of Q(sqrt d): %d checks, %d failures (%d with positive Cayley depth)\n",
         cntA3, failA3, positiveCayley);
  printf("A4 ramified bounds: %d checks, %d failures; minimum observed e_p(lambda P) by v_p(16d) mod 6 = 1..5: %s\n",
         cntA4, failA4, minram);
  printf("A5 max |hhat(lambda P) - 3 hhat(P)| = %.3g; min of hhat(lambda P) - (F - 0.677) = %.4f (must be >= 0)\n",
         worstratio, worstfloor);
}

\\ A6: the failure at 2 and 3, shown explicitly on one curve
{
  my(E = ellinit([0,0,0,0,16*17]), Enf = ellinit([0,0,0,0,16*17], nfw), G = ellrank(E)[4][1], shown = [0,0]);
  for(a = 1, 12, my(P = ellmul(E, G, a), t, L, tL);
    if(P == [0] || P[1] == 0, next);
    t = P[1]^3/(16*17); L = elladd(Enf, P, ellneg(Enf, [w*P[1], P[2]]));
    tL = nfalgtobasis(nfw, L[1]^3/(16*17))[1];
    for(k = 1, 2, my(p = [2,3][k], l = ep(tL, p), r = ep(t, p) + pospart(valuation(t, p))/3);
      if(!shown[k] && l != r, shown[k] = 1;
        printf("A6 p=%d, P=%d*G on d=17: v_p(t)=%d, e_p(lambda P)=%s but e_p(P)+v_p(t)^+/3=%s\n",
               p, a, valuation(t, p), l, r))));
}
