\\ Referee check of PART3.md sections 1-2 (constants and the local 22 record at p = 29). Own code.
\\   K1  the cutoff in the sector sum r_p log p >= h/10: largest Q with 0.0074 Q <= 18 log(8 gamma Q),
\\       gamma = 2/sqrt 3 (so 8 gamma = 16/sqrt 3); and the bound of (3) at Q = 5.3e6 with its slope;
\\   K2  the 29-adic record for n = 1, 2: labels (t, t(1+p^n), 1), (0, -t p^(2n), -1), t = p^(3n);
\\       marks from SPEC (29-adic cube roots: cubing is bijective on units since 29 = 2 mod 3),
\\       scaled by p^(-2n), p^(-3n); reductions on y^2 = x^3 - 64; depths of A = Z01 - Z00,
\\       C = Z10 - Z00 and V = Z00 - Z01 - Z10 + Z11 by the group law; the reduction of Z02 and its order;
\\       which cells are poles; s_p from Part VI (1) for every transversal through the corner 22.
\\ Run from the repository root:  nice -n 19 gp -fq reviews/rank2-uniform/part3_credit.gp < /dev/null

default(parisizemax, 10^9);
default(realprecision, 60);

\\ ---------- K1 ----------
{
  my(g = 2/sqrt(3), f = Q -> 0.0074*Q - 18*log(8*g*Q), r);
  r = solve(Q = 1000, 10^6, f(Q));
  printf("K1 (1): 8*gamma = %.6f = 16/sqrt(3); crossing of 0.0074 Q = 18 log(8 gamma Q) at Q = %.2f (< 31000); f(31000) = %.3f\n",
         8*g, r, f(31000));
  my(M = Q -> 9*(2*g*Q)^6,
     rhs = Q -> 6090 + (48.395 + 1080*log(4*(g*Q)^2) + 120*log(g*Q) + 180*log(112*Q) + 3240*log(M(Q))
                         + 360*log(8*g*Q) + 20*log(32*g*Q))/0.074,
     slope = Q -> (2160 + 120 + 180 + 3240*6 + 360 + 20)/(0.074*Q));
  printf("K1 (3): rhs(5.3e6) = %.1f (must be < 5300000); slope at 5.3e6 = %.4f (< 1); fixed point of Q = rhs(Q) at %.1f\n",
         rhs(5.3*10^6), slope(5.3*10^6), solve(Q = 10^6, 10^7, Q - rhs(Q)));
  printf("K1 (3) without the new terms (Part VI): rhs0(5e5) = %.1f\n",
         6090 + (48.395 + 1080*log(4*(g*5*10^5)^2) + 120*log(g*5*10^5) + 180*log(112*5*10^5))/0.074);
}

\\ ---------- K2 ----------
p = 29; N = 60;
croot(a) = my(v = valuation(a, p), u = a/p^v, r);   \\ cube root, v divisible by 3
croot(a) =
{
  my(v = valuation(a, p), u = a/p^v + O(p^N), r);
  if(v % 3, error("not a cube"));
  r = Mod(lift(Mod(u, p)), p); r = lift(r^(1/3)) + O(p^N);   \\ unique cube root mod p (29 = 2 mod 3)
  for(i = 1, 200, r = r - (r^3 - u)/(3*r^2));
  p^(v/3)*r;
}
dep(X) = if(X == [0], oo, max(0, -valuation(X[1], p))/2);
esym(v) = [v[1]+v[2]+v[3], v[1]*v[2]+v[1]*v[3]+v[2]*v[3], v[1]*v[2]*v[3]];
run22(n) =
{
  my(t = p^(3*n), P = [t, t*(1 + p^n), 1], C = [0, -t*p^(2*n), -1], M, c, s, D, B, Bs, E, Z, red, poles, depth, sp);
  M = matrix(3, 3, i, j, P[i] - C[j]);
  if(#Set(concat(Vec(M))) != 9 || vecmin(concat(Vec(M))) <= 0, error("not positive distinct"));
  c = matrix(3, 3, i, j, croot(M[i, j]));
  s = esym(P) - esym(C); D = s[2]^2 - 4*s[1]*s[3]; B = 16*D;
  if(valuation(B, p) != 6*n, error("v(B)"));
  Bs = B/p^(6*n);
  if((Bs + 64) % p, error("B/p^6n != -64 mod p"));
  E = ellinit([0,0,0,0,Bs]);
  Z = matrix(3, 3, i, j,
        my(rows = [k | k <- [1..3], k != j], cols = [k | k <- [1..3], k != i],
           u = c[i, rows[1]]*c[i, rows[2]]*c[cols[1], j]*c[cols[2], j],
           L = M[i, rows[1]]*M[i, rows[2]] + M[cols[1], j]*M[cols[2], j] - s[1]*M[i, j]);
        [4*u/p^(2*n) + O(p^N), 4*L/p^(3*n) + O(p^N)]);
  for(i = 1, 3, for(j = 1, 3, if(valuation(Z[i,j][2]^2 - Z[i,j][1]^3 - Bs, p) < N - 12, error("off curve"))));
  depth = matrix(3, 3, i, j, dep(Z[i, j]));
  red = matrix(3, 3, i, j, if(depth[i, j] > 0, "O", [lift(Mod(Z[i,j][1], p)), lift(Mod(Z[i,j][2], p))]));
  my(A = ellsub(E, Z[1,2], Z[1,1]), Cc = ellsub(E, Z[2,1], Z[1,1]),
     V = elladd(E, ellsub(E, Z[1,1], Z[1,2]), ellsub(E, Z[2,2], Z[2,1])));
  \\ order of the reduction of Z02 on y^2 = x^3 - 64 over F_29
  my(Ef = ellinit([0,0,0,0,Mod(-64, p)]), R02 = [Mod(Z[1,3][1], p), Mod(Z[1,3][2], p)], ord = ellorder(Ef, R02));
  \\ Part VI (1): s_p = min(sigma, eps + max a /2) - g_tau, for transversals through the corner (3,3)
  my(u = matrix(3, 3, i, j, valuation(M[i, j], p)/3), a = matrix(3, 3, i, j,
       sum(k = 1, 3, if(k != j, u[i, k], 0)) + sum(k = 1, 3, if(k != i, u[k, j], 0))),
     sigma = valuation(D, p)\6, amax = vecmax(concat(Vec(a))), sps = List());
  forperm(3, tau, if(tau[3] == 3,
    my(g = vecmin(vector(3, i, my(jk = [k | k <- [1..3], k != i]); u[jk[1], tau[jk[2]]] + u[jk[2], tau[jk[1]]])));
    listput(sps, min(sigma, amax/2) - g)));
  printf("K2 n = %d: reductions of the first block %s %s / %s %s; depths of the nine marks %s\n",
         n, red[1,1], red[1,2], red[2,1], red[2,2], depth);
  printf("     e(A) = %s (row, claimed 2n), e(C) = %s (column, claimed n), e(V) = %s (claimed >= 3n); v(y) of the corner on the scaled model = %d\n",
         dep(A), dep(Cc), dep(V), valuation(Z[1,1][2], p));
  printf("     Z02 reduces to %s of order %d; s_p for the two transversals through the corner 22: %s\n",
         red[1,3], ord, Vec(sps));
}
for(n = 1, 2, run22(n));
