\\ Small squarefree classes still below the Gram height-floor threshold.
default(nbthreads, 1);
{
for(n = 1, 137,
  if(issquarefree(n) && 4*n*(6/gcd(6,n))^2 < 552,
    v = ellrank(ellinit([0, 0, 0, -n^2, 0]));
    print(n, " ", v[1], " ", v[2]);
    if(v[2] > 1, error("rank upper bound inconclusive"))
  )
);
}
quit;
