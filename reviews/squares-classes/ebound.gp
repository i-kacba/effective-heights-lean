\\ Referee check: lower bound for log e from the excluded box (REVIEW.md section 6).
\\ For each rank-two class: Gram matrix of the table basis (hhat = ellheight/2), its smallest
\\ eigenvalue lam, and the bound  log e > 4 lam 513^2 - (1/2) log 2  (a mark outside the box
\\ has half-label sup-norm >= 513; hhat(2R) = 4 hhat(R) >= 4 lam (a^2+b^2)).
default(nbthreads, 1); default(realprecision, 50);
read("rank2_bases.gp");
{
my(worst = [10^9, 0]);
for (k = 1, #B2,
  my(n = B2[k][1], E = ellinit([0,0,0,-n^2,0]), A = B2[k][2], B = B2[k][3], G, tr, dt, lam, bnd);
  if (!ellisoncurve(E, A) || !ellisoncurve(E, B), error("not on curve ", n));
  G = ellheightmatrix(E, [A, B])/2;
  tr = G[1,1] + G[2,2]; dt = matdet(G);
  lam = (tr - sqrt(tr^2 - 4*dt))/2 * (1 - 10^-20);
  bnd = 4*lam*513^2 - log(2)/2;
  if (bnd < worst[1], worst = [bnd, n]);
  printf("n=%d hhat(A)=%.6f hhat(B)=%.6f <A,B>=%.6f lambda_min=%.6f  log e > %.1f  (e > 10^%d)\n",
         n, G[1,1], G[2,2], G[1,2], lam, bnd, floor(bnd/log(10))));
printf("SUMMARY smallest bound: log e > %.1f at n=%d, i.e. e > 10^%d\n", worst[1], worst[2], floor(worst[1]/log(10)));
}
quit;
