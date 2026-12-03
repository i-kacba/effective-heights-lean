\\ Referee check (PART2 section 3): recompute lambda = det G / max(G11, G22) and
\\ X = floor((4*513^2*lambda - log(2)/2)/log(10)) for the 53 rank-two classes from PARI heights
\\ (hhat = ellheight/2), for comparison with the author's rigorous interval lower bounds.
default(nbthreads, 1); default(realprecision, 50);
read("rank2_bases.gp");
{
for (k = 1, #B2,
  my(n = B2[k][1], E = ellinit([0,0,0,-n^2,0]), G = ellheightmatrix(E, [B2[k][2], B2[k][3]])/2, lam, X);
  lam = matdet(G)/max(G[1,1], G[2,2]);
  X = floor((4*513^2*lam - log(2)/2)/log(10));
  print(n, " ", lam, " ", X));
}
quit;
