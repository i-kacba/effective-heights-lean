\\ Independent referee checks for squares/covers/REPORT.md, section 2 (local points on the odd division covers).
\\ Run from the repository root: nice -n 19 gp -q reviews/squares-covers/independent.gp < /dev/null
default(realprecision, 120);
default(parisizemax, 2*10^9);
check(v, msg) = if(!v, error(msg));

\\ ---------- base: the repeated row from [2l]H on E_6, scaled to a primitive integral progression ----------
base(l) = {
  my(E = ellinit([0,0,0,-36,0]), P = ellmul(E, [12,36], 2*l), m = P[1], g, k, G, c);
  g = vector(3, j, my(t = m + (j-2)*6); check(issquare(t), "square progression"); sqrtint(numerator(t))/sqrtint(denominator(t)));
  k = lcm(vector(3, j, denominator(g[j]))); G = g*k; c = gcd(G); G /= c;
  [G[2]^2, G[3]^2 - G[2]^2, G];       \\ [m, D, roots]
};
classes(l) = {
  my(out = List());
  forvec(t = vector(3, k, [0, l-1]), my(i = select(z -> z, Vec(t), 1)); if(#i && t[i[1]] == 1, listput(out, t)));
  Vec(out);
};
\\ a p-adic square root close to the given rational root (fixes the sign of each cell root)
proot(c, r, p, prec) = { my(z = sqrt(c + O(p^prec))); if(valuation(z - r, p) > valuation(z + r, p), z, -z) };

\\ ---------- A. local points over Q_p, searched among ALL p-adic roots of the l-division equation ----------
\\ Board: cells m + iS + jD with S = p^N. Returns [number of division points found, v_p(D)].
localpoint(l, a, p, N, prec) = {
  my(B = base(l), m = B[1], D = B[2], G = B[3], S = p^N, cells, E, y, Pt, A, XN, f, roots, found = 0);
  cells = concat(vector(3, i, vector(3, j, m + (i-2)*S + (j-2)*D)));
  check(#Set(cells) == 9 && vecmin(apply(abs, cells)) > 0, "nine distinct nonzero cells");
  for(k = 1, 9, check(issquare(cells[k] + O(p^prec)), "p-adic square cell"));
  if(p == 2, check(valuation(D,2) >= 3 && valuation(S,2) >= 3 && vecmin(apply(t -> t % 2, cells)) == 1, "dyadic chart"));
  if(p == 3, check(D % 3 == 0 && S % 3 == 0 && vecmin(apply(t -> t % 3 != 0, cells)) == 1, "3-adic chart"));
  E = ellinit([0,0,0,-D^2,0]);
  y = vector(3, i, prod(j = 1, 3, proot(m + (i-2)*S + (j-2)*D, G[j], p, prec)));
  Pt = vector(3, i, [m + (i-2)*S + O(p^prec), y[i]]);
  A = [0]; for(i = 1, 3, A = elladd(E, A, ellmul(E, Pt[i], a[i])));
  check(A != [0], "A_a nonzero");
  XN = ellxn(E, l, 'w);
  my(v = valuation(A[1], p), axr = truncate(A[1]));
  f = XN[1] - axr*XN[2];
  \\ roots of nonnegative valuation, and (through w = 1/u) roots of negative valuation
  my(F = f*denominator(content(f)), r1 = polrootspadic(F, p, prec - 40), Frev, r2);
  Frev = polrecip(F); Frev *= denominator(content(Frev));
  r2 = apply(u -> 1/u, select(u -> valuation(u, p) > 0, polrootspadic(Frev, p, prec - 40)));
  foreach(concat(r1, r2), w,
    my(rhs = w^3 - D^2*w);
    if(rhs == 0 || !issquare(rhs), next);
    my(vv = sqrt(rhs));
    foreach([vv, -vv], ys,
      my(T = ellmul(E, [w, ys], l));
      if(T != [0] && valuation(T[1] - A[1], p) >= 12 + v && valuation(T[2] - A[2], p) >= 12 + valuation(A[2], p),
        found++)));
  [found, valuation(D, p)];
};
{
  my(tests = 0, cusp = 0, P = concat(primes([2, 50]), [53, 59, 61, 67, 71]));
  foreach([3, 5, 7], l,
    foreach(P, p,
      foreach(classes(l), a,
        my(res = localpoint(l, a, p, if(p == 2, 30, 24), 160));
        check(res[1] > 0, Str("no local division point for l=", l, " a=", a, " p=", p));
        tests++; if(res[2] > 0 && p > 3, cusp++))));
  printf("A. %d (l, class, prime) tests, l = 3,5,7, all classes, every prime <= 71: each has a Q_p-point on the division cover over a board of nine distinct nonzero p-adic squares (%d of them with p | D, the cusp case)\n", tests, cusp);
};

\\ ---------- B. my own search at good primes: smooth F_p-points on the cover, then Hensel ----------
\\ For each odd l in {3,5,7}, each prime 5 <= p <= 113 with p != l, and each class a in P^2(F_l):
\\ look for a residue board (1, d, s) mod p, d != 0, with all nine cells nonzero squares, and root signs,
\\ such that A_a lies in [l]E_d(F_p). Such a point is smooth on the cover ([l] is etale mod p != l);
\\ Hensel lifts it, and nearby Q_p boards in the residue disc can be taken with distinct cells.
\\ Failures are recorded and then re-tested with the construction of part A.
{
  my(total = 0, fails = List());
  foreach([3, 5, 7], l,
    my(cl = classes(l));
    forprime(p = 5, 113, if(p == l, next);
      my(sq = Set(vector(p-1, u, Mod(u,p)^2)), configs = List(), done = vector(#cl));
      for(d = 1, p-1, for(s = 0, p-1,
        if(#select(c -> !setsearch(sq, Mod(c, p)), concat(vector(3, i, vector(3, j, 1 + (i-2)*s + (j-2)*d)))) == 0,
          listput(configs, [d, s]))));
      if(#configs == 0, next);
      foreach(configs, ds,
        if(vecmin(done), break);
        my(d = ds[1], s = ds[2], E = ellinit([0,0,0,-d^2,0], p), allp = List([[0]]), lE, xs, ys);
        for(x = 0, p-1, my(r = Mod(x^3 - d^2*x, p)); if(r == 0, listput(allp, [Mod(x,p), Mod(0,p)]),
          if(issquare(r), my(yy = sqrt(r)); listput(allp, [Mod(x,p), yy]); listput(allp, [Mod(x,p), -yy]))));
        lE = Set(apply(R -> ellmul(E, R, l), Vec(allp)));
        xs = vector(3, i, Mod(1 + (i-2)*s, p)); ys = vector(3, i, sqrt(xs[i]^3 - d^2*xs[i]));
        forvec(sg = vector(3, k, [0,1]),
          my(Pt = vector(3, i, [xs[i], (-1)^sg[i]*ys[i]]));
          for(c = 1, #cl, if(done[c], next);
            my(A = [0]); for(i = 1, 3, A = elladd(E, A, ellmul(E, Pt[i], cl[c][i])));
            if(setsearch(lE, A), done[c] = 1))));
      total += #cl;
      for(c = 1, #cl, if(!done[c], listput(fails, [l, p, cl[c]])))));
  printf("B. good primes 5..113 (p != l): %d (l, p, class) cases with a unit-cell residue board; %d have no smooth F_p-point there\n", total, #fails);
  my(single = 0);
  foreach(Vec(fails), f, if(#select(z -> z, f[3]) == 1, single++));
  printf("B. of these, %d are single-support classes; list of all: %s\n", single, Vec(fails));
  foreach(Vec(fails), f,
    my(res = localpoint(f[1], f[3], f[2], 24, 160));
    check(res[1] > 0, Str("no point by construction A either: ", f)));
  print("B. every such case has a Q_p-point by construction A (over a board with p | D when the base reduces to O)");
};

\\ ---------- C. the real place: small positive S, positive roots, [l] surjective on E(R) ----------
\\ normalised curve Y^2 = X^3 - X, X = x/D, Y = y/D^(3/2)
{
  my(E = ellinit([-1, 0]));
  foreach([3, 5, 7], l,
    my(B = base(l), m = B[1], D = B[2], S = 1, P, A, z, R, T);
    check(m > D + S, "positive chamber");
    P = vector(3, i, [(m + (i-2)*S)/D, prod(j = -1, 1, sqrt((m + (i-2)*S + j*D)*1.))/D^(3/2)]);
    foreach([[1,1,1], [1,2,0], [0,1,l-1], [1,0,0]], a,
      A = [0]; for(i = 1, 3, A = elladd(E, A, ellmul(E, P[i], a[i])));
      z = ellpointtoz(E, A); R = ellztopoint(E, z/l); T = ellmul(E, R, l);
      check(abs(T[1] - A[1]) < 1e-40*max(1, abs(A[1])) && abs(T[2] - A[2]) < 1e-40*max(1, abs(A[2])), "division point");
      check(abs(imag(R[1])) + abs(imag(R[2])) < 1e-40, "real division point")));
  print("C. real place: real division points of A_a for l = 3, 5, 7 (four classes each, including a single-support class)");
};
quit;
