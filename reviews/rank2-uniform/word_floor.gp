\\ Referee check of inequality (1) of classical/rank2-uniform/REPORT.md section 2, own code:
\\   hhat(Z_a + Z_b - 2 Z_c) >= X^1_{T,c} - (5 + log 2 + log(3)/2 + 0.522)   and   > C_ab - 8.2,
\\ on primitive positive packets (a,b,c), with the cyclic marks of SPEC section 2 on
\\ y^2 = x^3 + 16 D_T, D_T = (a^3-b^3-c^3)^2 - 4 b^3 c^3. Depths e_v = (1/6) log^+|t|_v,
\\ t = x^3/(16 D_T); excess of c over the packet minimum at every place; type 1 at p >= 5 iff
\\ a = b mod p, and type 1 at 2, 3 and infinity (SPEC). hhat = ellheight/2 (h(x)/2 scale).
\\ Numerical evidence (floating heights); the triples include families with large type-1 excess
\\ at a good prime, at 2, at 3 and at the real place.
\\ Run from the repository root:  nice -n 19 gp -fq reviews/rank2-uniform/word_floor.gp < /dev/null

default(parisizemax, 10^9);
CONST = 5 + log(2) + log(3)/2 + 0.522;

\\ local depth in log units of rational t at prime p, and at infinity
dep(t, p) = if(p, max(0, -valuation(t, p))*log(p)/6, log(max(1, abs(t)))/6);

test(a, b, c) =
{
  my(DT = (a^3-b^3-c^3)^2 - 4*b^3*c^3, E, Za, Zb, Zc, ts, places, X1 = 0, Q, hQ, S, Cab);
  if(DT == 0 || gcd([a,b,c]) != 1, return(0));
  E = ellinit([0,0,0,0,16*DT]);
  Za = [4*b*c, 4*(a^3-b^3-c^3)]; Zb = [4*c*a, 4*(b^3-c^3-a^3)]; Zc = [4*a*b, 4*(c^3-a^3-b^3)];
  if(!ellisoncurve(E, Za) || !ellisoncurve(E, Zb) || !ellisoncurve(E, Zc), error("marks"));
  ts = [Za[1]^3, Zb[1]^3, Zc[1]^3]/(16*DT);
  places = setunion(factor(numerator(abs(ts[1]*ts[2]*ts[3])))[,1]~, factor(denominator(ts[1]*ts[2]*ts[3]))[,1]~);
  places = setunion(select(p -> p > 1, places), [2, 3]);
  places = concat(places, [0]);   \\ 0 = the real place
  foreach(places, p,
    my(e = vector(3, k, dep(ts[k], p)), x = e[3] - vecmin(e));
    if(x > 0 && (p == 0 || p == 2 || p == 3 || (a - b) % p == 0), X1 += x));
  Q = elladd(E, elladd(E, Za, Zb), ellmul(E, Zc, -2));
  hQ = if(Q == [0], 0, ellheight(E, Q)/2);
  S = elladd(E, Za, Zb);
  Cab = ((if(S == [0], 0, ellheight(E, S)) - ellheight(E, Za) - ellheight(E, Zb))/2)/2;
  [hQ - (X1 - CONST), hQ - (Cab - 8.2), X1];
}

{
  my(worst1 = oo, worst2 = oo, n = 0, big = 0, maxX1 = 0, r);
  \\ random small primitive positive triples
  setrand(20261203);
  for(k = 1, 400, my(a = 1 + random(60), b = 1 + random(60), c = 1 + random(60));
    r = test(a, b, c); if(r, n++; worst1 = min(worst1, r[1]); worst2 = min(worst2, r[2]); maxX1 = max(maxX1, r[3])));
  \\ large type-1 excess at a good prime p: c = p^k, a = b mod p^k
  foreach([5, 7, 11, 13], p, for(k = 1, 4, for(b = 1, 4, my(c = p^k, a = b + p^k*(1 + random(3)));
    r = test(a, b, c); if(r, n++; big++; worst1 = min(worst1, r[1]); worst2 = min(worst2, r[2]); maxX1 = max(maxX1, r[3])))));
  \\ type-omega controls (a != b mod p, p = 1 mod 3): excess not counted in X^1
  foreach([7, 13, 19], p, for(k = 1, 3, my(c = p^k, b = 1, a = b*lift(Mod(znprimroot(p)^((p-1)/3), p^k)));
    r = test(a, b, c); if(r, n++; worst1 = min(worst1, r[1]); worst2 = min(worst2, r[2]))));
  \\ excess at 2 and at 3, and a large real excess (a >= b >> c)
  for(k = 1, 8, my(c = 2^k, b = 1, a = 1 + 2^k); r = test(a, b, c);
    if(r, n++; big++; worst1 = min(worst1, r[1]); worst2 = min(worst2, r[2]); maxX1 = max(maxX1, r[3])));
  for(k = 1, 6, my(c = 3^k, b = 1, a = 1 + 3^k); r = test(a, b, c);
    if(r, n++; big++; worst1 = min(worst1, r[1]); worst2 = min(worst2, r[2]); maxX1 = max(maxX1, r[3])));
  for(k = 1, 8, my(c = 1, b = 10^k, a = 10^k + 1); r = test(a, b, c);
    if(r, n++; big++; worst1 = min(worst1, r[1]); worst2 = min(worst2, r[2]); maxX1 = max(maxX1, r[3])));
  \\ very large excess: a good prime to depth k/3 log p with k up to 30, and a huge real excess
  foreach([5, 7], p, forstep(k = 10, 30, 10, for(b = 1, 2, my(c = p^k, a = b + p^k);
    r = test(a, b, c); if(r, n++; big++; worst1 = min(worst1, r[1]); worst2 = min(worst2, r[2]); maxX1 = max(maxX1, r[3])))));
  foreach([20, 40], k, my(c = 1, b = 10^k, a = 10^k + 1); r = test(a, b, c);
    if(r, n++; big++; worst1 = min(worst1, r[1]); worst2 = min(worst2, r[2]); maxX1 = max(maxX1, r[3])));
  my(c = 5^12, b = 10^20, a = b + 5^12); r = test(a, b, c);
  if(r, n++; big++; worst1 = min(worst1, r[1]); worst2 = min(worst2, r[2]); maxX1 = max(maxX1, r[3]));
  printf("inequality (1): %d packets (%d with designed large excess); max X^1 = %.2f\n", n, big, maxX1);
  printf("  min of hhat(Q) - (X^1 - %.4f) = %.4f   (must be >= 0)\n", CONST, worst1);
  printf("  min of hhat(Q) - (C_ab - 8.2)    = %.4f   (must be > 0)\n", worst2);
}
