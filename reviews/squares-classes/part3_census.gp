\\ Referee re-certification of the PART3 rank census (squares/classes/PART3.md, section 1) on a sample,
\\ with the referee's own PARI script.  Run from the repository root after part3_make_input.py.
\\ Rigorous parts: 2-Selmer dimension (PARI's ell2cover, not ellrank), points on the curve,
\\ F_2-independence of the Kummer images of the points together with E[2], the Hermite index bound
\\ from the Voutier-Yabuta lattice minimum, saturation by ellsaturation below that bound, Tunnell
\\ counts.  Numerical only: L'(E,1) > 0 (the author's intervals are Arb-certified).
default(parisize, "256M");
default(parisizemax, "1G");
default(nbthreads, 1);
read("reviews/squares-classes/part3_input.gp");

E_(n) = ellinit([0,0,0,-n^2,0]);
sel2rank(E) = #ell2cover(E) - 2;      \\ dimension of Sel^2 minus the image of E[2] (checked below)

\\ Kummer image of P on y^2 = x(x-n)(x+n) in (Q*/Q*^2)^2, as an F_2-vector over -1 and the primes of 2n
kummer(n, P, ps) = {
  my(a, b);
  if(P == [0], return(vector(2*(#ps+1))));
  if(P[1] == 0, a = -n^2; b = -n,
     P[1] == n, a = n; b = 2*n^2,
     a = P[1]; b = P[1] - n);
  my(v = vector(2*(#ps+1)));
  v[1] = (sign(a) < 0); v[#ps+2] = (sign(b) < 0);
  for(i = 1, #ps, v[1+i] = valuation(a, ps[i]) % 2; v[#ps+2+i] = valuation(b, ps[i]) % 2);
  v;
}
mod2rank(n, V) = {
  my(ps = factor(2*n)[,1]~, pts = concat(V, [[0,0],[n,0]]));
  my(M = matrix(#pts, 2*(#ps+1), i, j, kummer(n, pts[i], ps)[j]));
  matrank(Mod(M, 2)) - 2;
}
\\ height normalisation: PARI versus the report's hat h ~ h(x)/2
hnorm() = {
  my(E = E_(1254), P = [-912, 25992], k = 6, Q = ellmul(E, P, 2^k));
  my(naive = log(max(abs(numerator(Q[1])), abs(denominator(Q[1]))))/2/4^k);
  ellheight(E, P)/naive;
}

{
\\ 0. calibration of ell2cover against known ranks (n = 1, 5, 34, 1254: ranks 0, 1, 2, 3, Sha[2] trivial)
print("0. ell2cover calibration: ", apply(n -> sel2rank(E_(n)), [1, 5, 34, 1254]), " (expected [0, 1, 2, 3])");
print("   PARI ellheight / (h(x)/2 limit) = ", hnorm());
}
{
\\ 1. the 33 rank-three classes
my(bad = 0, maxidx = 0, f = round(hnorm()));
for(k = 1, #RANK3,
  my(n = RANK3[k][1], V = RANK3[k][2], E = E_(n), s = sel2rank(E), r2 = mod2rank(n, V));
  if(!vecmin(apply(P -> ellisoncurve(E, P), V)), bad++; print("  not on curve ", n));
  my(G = ellheightmatrix(E, V)/f, mu = log(n)/8 + 5*log(2)/16, idx2 = 2*matdet(G)/mu^3);
  maxidx = max(maxidx, idx2);
  my(B = floor(sqrt(idx2)) + 1, W = ellsaturation(E, V, max(B, 2)));
  my(same = abs(matdet(ellheightmatrix(E, W)) - matdet(ellheightmatrix(E, V))) < 1e-20 * matdet(ellheightmatrix(E, V)));
  if(s != 3 || r2 != 3 || ellrootno(E) != -1 || !same, bad++;
     print("  problem at ", n, ": sel2 rank ", s, ", mod-2 rank ", r2, ", root ", ellrootno(E), ", saturated ", same)));
print("1. rank-three classes: ", #RANK3, " checked; Sel^2 rank 3, three independent points (mod 2 with E[2]), root number -1,",
      " saturated below the Hermite/Voutier-Yabuta index bound (largest squared index bound ", round(maxidx*10)/10., "): ", #RANK3 - bad, " pass");
}
{
\\ 2. fifty random rank-two classes above 5000
\\ independence: F_2-independence of the Kummer images (rigorous, sufficient but not necessary),
\\ else a regulator bounded away from zero (numerical, 38 digits)
my(plain = 0, cassels = [], bad = 0, bymod2 = 0, byreg = 0, effort = []);
for(k = 1, #RANK2SAMPLE,
  my(n = RANK2SAMPLE[k], E = E_(n), R = ellrank(E), s = sel2rank(E), e = 0);
  while(#R[4] < 2 && e < 6, e++; R = ellrank(E, e, R[4]));
  if(e, effort = concat(effort, [[n, e]]));
  my(V = R[4], ok = 0);
  if(#V >= 2,
    if(mod2rank(n, V) >= 2, bymod2++; ok = 1,
       my(reg = matdet(ellheightmatrix(E, V)));
       if(reg > 1e-6, byreg++; ok = 1)));
  if(!ok, bad++; print("  no two independent points found at ", n));
  if(s == 2, plain++, cassels = concat(cassels, [[n, s, R[2]]]));
  if(R[2] != 2, bad++; print("  PARI upper bound ", R[2], " at ", n)));
print("2. rank-two sample (", #RANK2SAMPLE, " classes > 5000): two independent points in ", #RANK2SAMPLE - bad,
      " (", bymod2, " by Kummer images mod 2, ", byreg, " by a nonzero regulator; higher ellrank effort needed at ", effort, ")");
print("   upper bound 2 by plain 2-descent (Sel^2 rank 2) in ", plain, "; by PARI's Cassels pairing in ", #cassels,
      " [n, Sel^2 rank, PARI bound] = ", cassels);
}
{
\\ 3. the five intervals [0,2]
for(k = 1, #INTERVALS,
  my(n = INTERVALS[k], E = E_(n), s = sel2rank(E), A = 0, B = 0, m = if(n % 2, n, n/2), c = if(n % 2, 2, 4));
  for(x = -sqrtint(m), sqrtint(m), for(y = -sqrtint(m\c), sqrtint(m\c),
    my(t = m - x^2 - c*y^2); if(t < 0, next);
    if(t % 8 == 0 && issquare(t/8), A += if(t, 2, 1));
    if(t % 32 == 0 && issquare(t/32), B += if(t, 2, 1))));
  print("3. n = ", n, ": Sel^2 rank ", s, ", root number ", ellrootno(E), ", Tunnell counts ", [A, B],
        if(A == 2*B, " (A = 2B: L(E,1) = 0, rank 0 not provable)", " (A != 2B: rank 0)")));
}
{
\\ 4. rows settled by L'(E,1) > 0 (numerical check of the author's certified intervals)
my(rows = concat(LPRIME_ROWS, LPRIME_CASSELS_SAMPLE), bad = 0, minv = oo);
for(k = 1, #rows,
  my(n = rows[k], E = E_(n), d = ellL1(E, 1));
  minv = min(minv, d);
  if(ellrootno(E) != -1 || d < 1e-3, bad++; print("  problem at ", n, ": root ", ellrootno(E), ", L' = ", d)));
print("4. L'(E,1) > 0 with root number -1: ", #rows - bad, " of ", #rows, " (", #LPRIME_ROWS, " uncorrected [1,3] rows and a sample of 20 of the 104 Cassels rows); smallest value ", minv);
}
{
\\ 5. census-wide: Sel^2 rank from ell2cover against the author's Monsky nullity, all squarefree n <= 20000
my(count = 0, bad = []);
forsquarefree(n = 1, 20000,
  my(s = sel2rank(E_(n[1])));
  count++;
  if(s != mapget(MONSKY, n[1]), bad = concat(bad, n[1])));
print("5. Sel^2 rank (ell2cover) equals the census Monsky column for ", count - #bad, " of ", count, " squarefree n <= 20000; mismatches ", bad);
}
quit
