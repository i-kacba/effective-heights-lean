\\ Referee recomputation of the PART3 centre exponents X_n (squares/classes/PART3.md, section 3) for all 33
\\ rank-three classes, from PARI heights (floating point, 60 digits) rather than the author's intervals.
\\ X_n = floor((4 (R+1)^2 lambda - log(2)/2) / log(10)), lambda = det G / max_i C_ii, hat h ~ h(x)/2.
default(parisize, "256M");
default(nbthreads, 1);
default(realprecision, 60);
read("reviews/squares-classes/part3_input.gp");
E_(n) = ellinit([0,0,0,-n^2,0]);
{
my(E = E_(1254), P = [-912, 25992], Q = ellmul(E, P, 2^6));
my(f = round(ellheight(E, P) / (log(max(abs(numerator(Q[1])), abs(denominator(Q[1]))))/2/4^6)));
print("PARI height / (h(x)/2) = ", f);
my(worst = [0, oo], worst5000 = [0, oo], diffs = []);
for(k = 1, #RANK3,
  my(n = RANK3[k][1], V = RANK3[k][2], R = RANK3[k][3], Xt = RANK3[k][4], E = E_(n), G = ellheightmatrix(E, V)/f);
  my(C = [G[2,2]*G[3,3]-G[2,3]^2, G[1,1]*G[3,3]-G[1,3]^2, G[1,1]*G[2,2]-G[1,2]^2], lam = matdet(G)/vecmax(C));
  my(X = floor((4*(R+1)^2*lam - log(2)/2)/log(10)));
  diffs = concat(diffs, X - Xt);
  if(X < worst[2], worst = [n, X]);
  if(n <= 5000 && X < worst5000[2], worst5000 = [n, X]);
  printf("%6d R=%3d lambda=%.9f  X(referee)=%6d  X(table)=%6d  diff=%d\n", n, R, lam, X, Xt, X - Xt));
print("smallest exponent over the 33: ", worst, "; over the classes <= 5000: ", worst5000);
print("referee minus table, range: ", [vecmin(diffs), vecmax(diffs)]);
}
quit
