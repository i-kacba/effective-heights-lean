\\ Referee check: the 53 rank-two bases of table.jsonl are saturated (index one in E_n(Q)/tors).
\\ ellsaturation at all primes <= 200 must leave the regulator unchanged, and the
\\ Voutier-Yabuta index bound 4 hA hB / (3 mu^2) must be < 211^2.
default(nbthreads, 1); default(realprecision, 38);
read("rank2_bases.gp");
{
my(bad = 0, worst = 0);
for (k = 1, #B2,
  my(n = B2[k][1], E = ellinit([0,0,0,-n^2,0]), W = [B2[k][2], B2[k][3]], S, r0, r1, mu, ib);
  r0 = matdet(ellheightmatrix(E, W))/4;
  S = ellsaturation(E, W, 200); r1 = matdet(ellheightmatrix(E, S))/4;
  mu = log(n)/8 + 5*log(2)/16;
  ib = 4*ellheight(E, W[1])/2*ellheight(E, W[2])/2/(3*mu^2);
  worst = max(worst, ib);
  if (abs(r0/r1 - 1) > 1e-20 || ib >= 211^2, bad++; print("PROBLEM ", n)));
printf("table rank-two bases: %d classes, regulator unchanged by saturation at p <= 200 and index bound < 211^2 in all but %d; worst index^2 bound %.3f\n", #B2, bad, worst);
}
quit;
