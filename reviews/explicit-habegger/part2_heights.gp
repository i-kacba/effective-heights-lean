\\ Numerical test of PART2 (6):  h(r(P)) - c_-  <=  3 hhat_O(P)  <=  h(r(P)) + c_+,
\\ c_- = log 3 + (log 2)/3, c_+ = log 3, r = (y+4)/(y-4) on E_0: y^2 = x^3 + 16, hhat_O = ellheight/(2 [K:Q]).
\\ Points n*P (n <= 8) for P = (x0, sqrt(x0^3+16)) over quadratic fields, and n*P over Q(cbrt) for P = (cbrt(y0^2-16), y0).
\\ Run: gp -fq part2_heights.gp
default(realprecision, 60);
habs(nf, a) = {  \\ absolute logarithmic Weil height of a nonzero element of nf (or 0)
  my(d = poldegree(nf.pol), I, fin, arch = 0., e);
  if(a == 0, return(0.));
  I = idealadd(nf, 1, a); fin = -log(idealnorm(nf, I));
  e = nfeltembed(nf, a);
  for(j = 1, #e, arch += (if(j <= nf.r1, 1, 2))*log(max(1, abs(e[j]))));
  (fin + arch)/d;
}
{
  my(cm = log(3) + log(2)/3, cp = log(3), lo = 100., hi = -100., cnt = 0, fields = List());
  foreach([1, 2, 3, 5, 7, 10, -2], x0, my(d = x0^3 + 16); if(!issquare(d), listput(fields, [t^2 - d, [x0, t]])));
  foreach([1, 3, 5, 6], y0, my(d = y0^2 - 16); if(d && !ispower(d, 3), listput(fields, [t^3 - d, [t, y0]])));
  foreach(fields, F,
    my(nf = nfinit(F[1]), E = ellinit([0, 16], nf), P = [Mod(F[2][1], nf.pol), Mod(F[2][2], nf.pol)]);
    for(n = 1, 8,
      my(Q = ellmul(E, P, n), r, diff);
      if(Q == [0] || Q[2] == 4, next);
      r = lift((Q[2] + 4)/(Q[2] - 4));
      diff = 3*ellheight(E, Q)/2/poldegree(nf.pol) - habs(nf, r);
      lo = min(lo, diff); hi = max(hi, diff); cnt++));
  print("points: ", cnt, ";  3 hhat_O - h(r) ranges over [", lo, ", ", hi, "]");
  print("claimed window [-c_-, c_+] = [", -cm, ", ", cp, "]");
  if(lo < -cm || hi > cp, error("comparison (6) violated"));
}
