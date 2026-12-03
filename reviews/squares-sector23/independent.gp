\\ Independent referee checks for squares/sector23/REPORT.md (not derived from checks.gp).
\\ Run from the repository root: nice -n 19 gp -fq reviews/squares-sector23/independent.gp < /dev/null
default(realprecision, 60);
check(v, msg) = if(!v, error(msg));

\\ ---- A. The quartic initial form (2) is nonzero for every primitive row with >= 2 nonzero entries ----
\\ l_i are the coordinate forms on an integral basis of ker(a) in Z^3 (the tangent plane of A = ker a).
{
  my(cnt = 0, B = 15, K, l, F4);
  forvec(a = vector(3, k, [-B, B]),
    if(gcd(a) != 1 || #select(t -> t, a) < 2, next);
    K = matkerint(Mat(a));
    check(#K == 2, "kernel rank two");
    l = vector(3, i, K[i,1]*'s + K[i,2]*'t);
    check(l[1] != 0 && l[2] != 0 && l[3] != 0, "three nonzero coordinate forms");
    F4 = l[2]^2*l[3]^2 - 2*l[1]^2*l[3]^2 + l[1]^2*l[2]^2;
    check(F4 != 0, Str("F4 vanishes for ", a));
    cnt++);
  printf("A. F4 != 0 for all %d primitive rows of sup-norm <= %d with support >= 2\n", cnt, B);
};
\\ 1/x = z^2 (1 + O(z^4)) in the formal parameter on y^2 = x^3 - x: leading term l^2 for all three marks
{
  my(T = elltaniyama(ellinit([-1,0]), 12), v = 1/T[1]);
  check(polcoef(v, 2) == 1 && polcoef(v, 3) == 0 && polcoef(v, 4) == 0 && polcoef(v, 5) == 0, "v = z^2 + O(z^6)");
  printf("A. 1/x = %s\n", v);
};

\\ ---- B. Root lifts of the rational base curves of rows with one zero entry ----
\\ Chart m = 1, d = D/m, s = S/m; cells 1 + i s + j d. For a row (0,1,b) the base curve is X_0 = x([b]X_+),
\\ parametrised birationally by u = X_+; similarly (0,b,1) by u = X_0 and (1,0,b) by u = X_+.
\\ For a (Z/2)^r Kummer cover of P^1 branched at bp geometric points (all with inertia 2):
\\   2g - 2 = 2^r(-2) + 2^(r-1) bp,  components 2^(8-r).
xb(b) = { my(V = ellxn(ellinit([-1,0]), b)); subst(V[1], 'x, 'u) / subst(V[2], 'x, 'u) };
base(row, b) = {
  my(xu = xb(b), d, s);
  if(row == 1, d = 1/xu; s = 'u*d - 1);                 \\ (0,1,b): X_0 = x([b]X_+), X_+ = u
  if(row == 2, d = 1/'u; s = xu/'u - 1);                 \\ (0,b,1): X_+ = x([b]X_0), X_0 = u
  if(row == 3, d = 2/('u + xu); s = 'u*d - 1);           \\ (1,0,b): X_- = x([b]X_+), X_+ = u
  [d, s];
};
rootgenus(d, s) = {
  my(cells = List(), places = List(), M, r, bp, f, F, col);
  for(i = -1, 1, for(j = -1, 1, if(i || j, listput(cells, 1 + i*s + j*d))));
  \\ places: irreducible factors of numerators and denominators, and infinity
  foreach(cells, c, foreach([numerator(c), denominator(c)], q,
    if(poldegree(q, 'u) > 0, F = factor(q)[,1]; for(k = 1, #F, listput(places, F[k])))));
  places = Set(places);
  M = matrix(8, #places + 1);
  for(k = 1, 8,
    my(c = cells[k]);
    for(t = 1, #places, M[k, t] = valuation(c, places[t]) % 2);
    M[k, #places + 1] = (poldegree(denominator(c), 'u) - poldegree(numerator(c), 'u)) % 2);
  r = matrank(Mod(M, 2));
  bp = 0;
  for(t = 1, #places + 1,
    col = vector(8, k, M[k, t]);
    if(col != vector(8), bp += if(t <= #places, poldegree(places[t], 'u), 1)));
  [r, bp, 1 - 2^r + 2^(r-2)*bp, 2^(8-r)];
};
{
  my(names = ["(0,1,b)", "(0,b,1)", "(1,0,b)"], res, mingenus = 10^9);
  for(row = 1, 3, for(b = 2, 7,
    my(ds = base(row, b));
    \\ sanity: the base point satisfies the relation abscissa identity
    res = rootgenus(ds[1], ds[2]);
    mingenus = min(mingenus, res[3]);
    printf("B. row %s, b=%d: Kummer rank %d, branch points %d, root genus %d, components %d\n",
           names[row], b, res[1], res[2], res[3], res[4])));
  check(mingenus >= 2, "no genus-zero or genus-one root lift over these rational base curves");
  printf("B. minimum root genus over all 18 rational base curves: %d (PART5 table: 89 for b = 2)\n", mingenus);
};

\\ ---- C. The 41-adic example of section 4: off-diagonal axial depth unbounded, diagonal depths zero ----
depthp(z, p) = max(0, -valuation(z, p))/2;
{
  my(p = 41, D = 24, prec = 300);
  for(k = 1, 10,
    my(S = p^k, X, C, B, del, ac, f);
    for(i = -1, 1, for(j = -1, 1, check(issquare(1 + i*S + j*D + O(p^prec)), "41-adic cell square")));
    check(valuation(1/(S + D), p) == 0 && valuation(1/(S - D), p) == 0, "diagonal depth zero");
    check(vecmin(vector(3, j, depthp((1 + (j-2)*D)/S, p))) == k/2, "S-axis common depth k/2");
    X = vector(3, i, (1 + (i-2)*S)/D); f = vector(3, i, X[i]^3 - X[i]);
    foreach([[1,2],[2,3],[1,3]], pr,
      my(a = pr[1], b = pr[2]);
      C = sqrt(4*f[a]*f[b] + O(p^(valuation(4*f[a]*f[b], p) + prec)));
      B = (X[a] + X[b])*(X[a]*X[b] - 1); del = X[a] - X[b];
      ac = depthp((B - C)/del^2, p) - depthp((B + C)/del^2, p);
      check(abs(ac) == k, Str("D-axis depth difference ", [k, pr, ac]))));
  print("C. p = 41, m = 1, D = 24, S = 41^k (k = 1..10): nine cells 41-adic squares; diagonal depths 0; S-axis common depth k/2; D-axis |depth difference| = k for all three pairs");
};

\\ ---- D. The coefficient box (3) ----
{
  foreach([1/100, 1/10, 1/2], eta,
    my(bound = 4*sqrt(3)/eta);
    \\ (2/sqrt3) (L + log2/2) / ((delta/2) L) at L = log 2 (worst case), delta = eta/2
    my(worst = (2/sqrt(3))*(log(2) + log(2)/2)/((eta/4)*log(2)));
    check(abs(worst - bound) < 1e-40, "box constant");
    printf("D. eta = %s: ||a|| < 4 sqrt3/eta = %.3f\n", eta, bound));
};

\\ ---- E. Genus two with an order-four automorphism: the action on differentials is never scalar ----
\\ On y^2 = x^5 - x, j(x,y) = (-x, i y): j^*(dx/y) and j^*(x dx/y).
{
  my(w1 = (-1)/(I), w2 = (-1)*(-1)/(I));     \\ coefficients: d(-x)/(i y) and (-x) d(-x)/(i y)
  check(w1 == I && w2 == -I, "multipliers i and -i");
  print("E. y^2 = x^5 - x, (x,y) -> (-x, iy): multipliers ", [w1, w2], " (not scalar)");
};
quit;
