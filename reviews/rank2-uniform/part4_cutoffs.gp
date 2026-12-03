\\ Referee check of PART4.md: constants of (1), (2), the comparison of section 4, and the equal-depth
\\ coherent 22 example at 29 (paid by the contact test (5)). Own code.
\\   K1  additive constants 7.8 and 9.16; the comparison constants 135810 and 231.595 re-derived from
\\       Part VI's conversion Q < 6090 + (48.395 + 10*logs)/.074, i.e. from S <= 602 mu + 2.832 + ...;
\\   K2  right-hand sides at 6.6e6 (ordinary) and 1.6e7 (CM) with actual logarithms, slopes and fixed points;
\\       the small/bad sector at 1.1e6; the isogenous criterion 12.15/alpha;
\\   K3  the coherent 22 example at 29 (rows t, t(1+2*29^n), 1; columns 0, -t 29^n, -1), n = 1, 2:
\\       reductions, incident depths, alternating depth, abscissa contact of the two pairs, pole depth.
\\ Run from the repository root:  nice -n 19 gp -fq reviews/rank2-uniform/part4_cutoffs.gp < /dev/null

default(parisizemax, 5*10^8);
default(realprecision, 50);

{
  my(g = 2/sqrt(3));
  printf("K1 (1) additive constant 2*4*0.354 + 3 log 2 + 2 log 3 + log(7)/3 = %.4f (< 7.8); with the Prior-free 0.677: %.4f\n",
         2*4*0.354 + 3*log(2) + 2*log(3) + log(7)/3, 2*4*0.677 + 3*log(2) + 2*log(3) + log(7)/3);
  printf("K1 (2) constant 7.8 + 2*0.677 = %.3f (< 9.16)\n", 7.8 + 2*0.677);
  \\ Part VI: Q < 6090 + (48.395 + ...)/.074 from S <= 602 mu + 2.832 + ...; so Q < 10*a + 70 + (10*b + 20.075 + ...)/.074
  my(a = 602 + 2*6486, b = 2.832 + 2*9.16);
  printf("K1 comparison: 10*(602 + 2*6486) + 70 = %d (report 135810); 10*(2.832 + 2*9.16) + 20.075 = %.3f (report 231.595)\n",
         10*a + 70, 10*b + 20.075);
  my(MD = Q -> 4*(g*Q)^2, MQ = Q -> 9*(2*g*Q)^6,
     rhs = (Q, w5, w7) -> 135810 + (231.595 + 3240*log(MD(Q)) + 120*log(g*Q) + 180*log(112*Q) + 3240*log(MQ(Q))
                                    + w7*log(8*g*Q) + 20*log(32*g*Q) + w5*log(4*g*Q))/0.074,
     slope = (Q, w5, w7) -> (3240*2 + 120 + 180 + 3240*6 + w7 + 20 + w5)/(0.074*Q));
  printf("K2 ordinary: rhs(6.6e6) = %.0f, slope %.4f, fixed point %.0f\n", rhs(6.6e6, 180, 540), slope(6.6e6, 180, 540),
         solve(Q = 10^6, 10^8, Q - rhs(Q, 180, 540)));
  printf("K2 CM:       rhs(1.6e7) = %.0f, slope %.4f, fixed point %.0f\n", rhs(1.6e7, 3240, 29160), slope(1.6e7, 3240, 29160),
         solve(Q = 10^6, 10^9, Q - rhs(Q, 3240, 29160)));
  my(small = Q -> 129670 + (176.075 + 2160*log(MD(Q)))/0.074);
  printf("K2 small/bad sector: rhs(1.1e6) = %.0f, fixed point %.0f\n", small(1.1e6), solve(Q = 10^5, 10^7, Q - small(Q)));
  printf("K2 isogenous criterion: 3 + 0.677/0.074 = %.4f (< 12.15)\n", 3 + 0.677/0.074);
}

\\ ---------- K3 ----------
p = 29; N = 80;
croot(a) =
{
  my(v = valuation(a, p), u, r);
  u = a/p^v; r = lift(Mod(truncate(u), p)^(1/3)) + O(p^N);
  for(i = 1, 300, r = r - (r^3 - u)/(3*r^2));
  p^(v/3)*r;
}
esym(v) = [v[1]+v[2]+v[3], v[1]*v[2]+v[1]*v[3]+v[2]*v[3], v[1]*v[2]*v[3]];
dep(X) = if(X == [0], oo, max(0, -valuation(X[1], p))/2);
{
  for(n = 1, 2,
    my(t = p^(3*n), r = p^n, P = [t, t*(1 + 2*p^n), 1], C = [0, -t*p^n, -1], M, c, s, D, B, Bs, E, Z);
    M = matrix(3, 3, i, j, P[i] - C[j]);
    c = matrix(3, 3, i, j, croot(M[i, j]));
    s = esym(P) - esym(C); D = s[2]^2 - 4*s[1]*s[3]; B = 16*D; Bs = B/r^6;
    E = ellinit([0,0,0,0,Bs]);
    Z = vector(9, k, my(i = (k-1)\3+1, j = (k-1)%3+1, rows = [q | q <- [1..3], q != j], cols = [q | q <- [1..3], q != i],
          u = c[i, rows[1]]*c[i, rows[2]]*c[cols[1], j]*c[cols[2], j],
          L = M[i, rows[1]]*M[i, rows[2]] + M[cols[1], j]*M[cols[2], j] - s[1]*M[i, j]);
          [4*u/r^2, 4*L/r^3]);
    my(red = vector(4, k, my(q = [1,2,4,5][k]); [lift(Mod(truncate(Z[q][1]), p)), lift(Mod(truncate(Z[q][2]), p))]),
       A = ellsub(E, Z[2], Z[1]), Cc = ellsub(E, Z[4], Z[1]), V = elladd(E, ellsub(E, Z[1], Z[2]), ellsub(E, Z[5], Z[4])),
       S1 = elladd(E, Z[1], Z[5]), S2 = elladd(E, Z[2], Z[4]));
    printf("K3 n = %d: B/r^6 = %d mod 29; inside reductions %s; pole depth of Z22 = %s; e(A), e(C), e(V) = %s, %s, %s\n",
           n, lift(Mod(truncate(Bs), p)), red, dep(Z[9]), dep(A), dep(Cc), dep(V));
    printf("     preferred sums through the pole: depths %s, %s; abscissa contact v(X00 - X01) = %d, v(X00 - X10) = %d\n",
           dep(S1), dep(S2), valuation(Z[1][1] - Z[2][1], p), valuation(Z[1][1] - Z[4][1], p)));
}
