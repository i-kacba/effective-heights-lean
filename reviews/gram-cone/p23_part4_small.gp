\\ Referee check for classical/gram-cone/PART4.md §6 (claim q >= 1/2), independent of the
\\ author's small_differences.py: heights are PARI's ellheight (numerical, normalised as
\\ ellheight/2, the convention of SPEC §1), group law is PARI's, the triple search and the
\\ two-prime test are re-implemented here. Ranks are certified by a different method from the
\\ author's 2-descent: exact root number -1 and L'(E,1) clearly nonzero give analytic rank one,
\\ hence rank one by Gross-Zagier-Kolyvagin.
\\ Run from the repository root:
\\   nice -n 19 gp -fq reviews/gram-cone/p23_part4_small.gp < /dev/null

default(parisizemax, 10^9);
NB = 511;          \\ |a|, b <= 511: h_W(t) < 6(1/2 + 0.5216) < 9 log 2 (rational lower correction)
CUT = 1/2;

\\ ---------- normalisation check: ellheight/2 equals lim h(x(2^k P))/(2*4^k) ----------
{
  my(E = ellinit([0,0,0,0,297]), P = [-6, 9], Q = P, k = 6);
  for(i = 1, k, Q = elladd(E, Q, Q));
  my(hx = log(max(abs(numerator(Q[1])), denominator(Q[1]))));
  print("normalisation: ellheight/2 = ", ellheight(E, P)/2, ",  h(x(2^6 P))/(2*4^6) = ", hx/(2*4^k));
}

\\ ---------- enumeration of all rational points with t = x^3/B of naive height < 9 log 2 ----------
sixthfree(n) =
{
  my(f = factor(abs(n)), b = sign(n), l = 1);
  for(i = 1, #f~, b *= f[i,1]^(f[i,2] % 6); l *= f[i,1]^(f[i,2] \ 6));
  [b, l];
}
CURVES = Map();    \\ B0 -> [ell, list of [point, height]]
XIMIN = 1.; XIMAX = -1.; NPTS = 0; NEAR = List();
{
  for(b = 1, NB, for(a = -NB, NB,
    if(a == 0 || a == -b || gcd(a, b) != 1, next);
    my(B = a^2*b*(a+b)^3, sf = sixthfree(B), B0 = sf[1], l = sf[2], P, E, h, xi, ent);
    P = [a*(a+b)/l^2, a*(a+b)^2/l^3];
    if(!mapisdefined(CURVES, B0, &ent), ent = [ellinit([0,0,0,0,B0]), List()]; mapput(CURVES, B0, ent));
    E = ent[1];
    if(!ellisoncurve(E, P), error("point off curve ", a, "/", b));
    h = ellheight(E, P)/2; NPTS++;
    xi = h - log(max(abs(a), b))/6;
    XIMIN = min(XIMIN, xi); XIMAX = max(XIMAX, xi);
    if(abs(h - CUT) < 0.01, listput(NEAR, [B0, P, h]));
    if(h < CUT, listput(ent[2], [P, h]); listput(ent[2], [ellneg(E, P), h]); mapput(CURVES, B0, ent))));
  print("enumerated ", NPTS, " points; range of hhat - h_W(t)/6: [", XIMIN, ", ", XIMAX, "]  (SPEC interval [-0.5216, 0.36621])");
  print("points with |hhat - 1/2| < 0.01: ", #NEAR, "; closest: ",
        if(#NEAR, vecmin(apply(v -> abs(v[3] - CUT), Vec(NEAR))), "none"));
}

\\ ---------- triples O, U, V with U, V, U - V nonzero, small, not all torsion ----------
istors(E, P) = P == [0] || ellorder(E, P) > 0;
SURV = List(); TYPES297 = List();
{
  my(keys = Mat(CURVES)[,1]);
  for(k = 1, #keys,
    my(B0 = keys[k], ent = mapget(CURVES, B0), E = ent[1], S = List(), best = oo);
    \\ small points, plus rational torsion points (height zero)
    foreach(Vec(ent[2]), v, listput(S, v));
    foreach(elltors(E)[3], g, for(m = 1, ellorder(E, g) - 1, listput(S, [ellmul(E, g, m), 0.])));
    if(#S == 0, next);
    my(find = Map());   \\ dedupe by point
    foreach(Vec(S), v, mapput(find, v[1], v[2]));
    my(L = Mat(find)[,1], H = Mat(find)[,2]);
    for(i = 1, #L, for(j = 1, #L, if(i == j, next);
      my(U = L[i], V = L[j], W = elladd(E, U, ellneg(E, V)), hw);
      if(W == [0] || !mapisdefined(find, W, &hw), next);
      if(istors(E, U) && istors(E, V) && istors(E, W), next);
      best = min(best, vecmax([H[i], H[j], hw]));
      if(B0 == 297, listput(TYPES297, [U, V]))));
    if(best < oo, listput(SURV, [B0, best])));
  SURV = vecsort(Vec(SURV), 1);
  print("curves admitting a small triple: ", apply(v -> v[1], SURV));
  print("least diameter per curve: ", apply(v -> [v[1], round(v[2]*10^4)/10^4], SURV));
  print("ordered offset types on B0 = 297: ", #TYPES297);
}

\\ ---------- ranks of the ten curves by root number and L-derivative ----------
{
  foreach(apply(v -> v[1], SURV), B0,
    my(E = ellinit([0,0,0,0,B0]), w = ellrootno(E), ar = ellanalyticrank(E));
    print("B0 = ", B0, ": root number ", w, ", analytic rank ", ar[1], ", L^(r)(E,1)/r! = ", ar[2]));
}

\\ ---------- two-prime test on y^2 = x^3 + 297, re-implemented ----------
\\ rows (P, P+U, P+V); log f of the three marks is (x, x+a, x+b) with (a,b) common to all rows
\\ and x1 + x2 + x3 + a + b = 0 (transversal product one). Returns the set of sorted type triples.
twoprime(p, types, distinct) =
{
  my(E = ellinit([0,0,0,0,297], p), s = ffgen(Mod(1, p)*('X^2 - 297), 's), pts = List([[0]]),
     gen, fv, logf, red, rows = Map(), out = Map(), n = p + 1);
  if(kronecker(297, p) != -1 || p % 3 != 2, error("prime conditions"));
  for(x = 0, p - 1, my(r = Mod(x^3 + 297, p)); if(issquare(r),
    my(y = sqrt(r)); listput(pts, [Mod(x, p), y]); if(y != 0, listput(pts, [Mod(x, p), -y]))));
  if(#pts != n, error("group order"));
  fv = (P -> if(P == [0], s^0, (lift(P[2]) + s)/(lift(P[2]) - s)));
  \\ generator of the norm-one group
  gen = 0; for(i = 2, #pts, my(z = fv(pts[i])); if(fforder(z) == n, gen = z; break));
  if(gen === 0, error("no generator"));
  logf = (P -> my(z = fv(P)); if(z == s^0, 0, fflog(z, gen, n)));
  if(#Set(apply(logf, Vec(pts))) != n, error("f is not a bijection onto the norm-one group"));
  red = (P -> if(denominator(P[1]) % p == 0, [0], [Mod(P[1], p), Mod(P[2], p)]));
  for(k = 1, #types,
    my(U = red(types[k][1]), V = red(types[k][2]));
    if(U == [0] || V == [0] || U == V, error("type ", k, " degenerates mod ", p));
    foreach(pts, P,
      my(x = logf(P), a = (logf(elladd(E, P, U)) - x) % n, b = (logf(elladd(E, P, V)) - x) % n, l);
      if(!mapisdefined(rows, [a, b], &l), l = List());
      listput(l, [x, k]); mapput(rows, [a, b], l)));
  my(keys = Mat(rows)[,1]);
  for(i = 1, #keys,
    my(ab = keys[i], R = Vec(mapget(rows, ab)), m = #R);
    for(i1 = 1, m, for(i2 = i1, m, for(i3 = i2, m,
      if(distinct && (i1 == i2 || i2 == i3), next);
      if((R[i1][1] + R[i2][1] + R[i3][1] + ab[1] + ab[2]) % n, next);
      mapput(out, vecsort([R[i1][2], R[i2][2], R[i3][2]]), 1)))));
  if(#out, Mat(out)[,1], []);
}
{
  my(T = Vec(TYPES297), s5, s23, r5, r23, inter, rinter);
  s5 = Set(twoprime(5, T, 1)); s23 = Set(twoprime(23, T, 1));
  r5 = Set(twoprime(5, T, 0)); r23 = Set(twoprime(23, T, 0));
  inter = setintersect(s5, s23); rinter = setintersect(r5, r23);
  print("two-prime test: admissible type triples at 5: ", #s5, ", at 23: ", #s23, ", common: ", #inter);
  print("  without the residue-disc rule (rows may repeat): at 5: ", #r5, ", at 23: ", #r23, ", common: ", #rinter);
}
