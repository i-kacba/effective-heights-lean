\\ Section 7 of squares/sector23/PART2.md: the curves (12), derived independently.
\\
\\ Base: t, with step d(t) = 4t(1-t^2)/(1+t^2)^2 and the double R = (1, l r) on E_d over Q(t),
\\ l^2 = 1 - d, r^2 = 1 + d.  x_s = x([s]R).  For a pair (a,b) and a placement the third row has
\\ middle Z, and (12) is the (Z/2)^3 cover  z_-^2 = Z - d, z_0^2 = Z, z_+^2 = Z + d  of the t-line.
\\
\\ Checks:
\\  1. l, r are rational functions of t; R is on the curve; x_s and x_s +- d are squares in Q(t)
\\     for s = 1..7 (so the six known cells need no further square roots);
\\  2. specialisation t = 1/17 gives x(qP)/x(P) for the point P = (145^2, .) of section 5;
\\  3. the genus of (12) from its seven quadratic subcovers, for (1,b), b = 2..7, and for (3,5),
\\     in the three placements; comparison with the genus of the root components computed for the
\\     same rows by a different method in the review of part 1 (89, 185, 377, 569, 857, 1145);
\\  4. the residue test: at an odd prime where x_b has a pole and x_a does not, Z/x_b is 1/2, -1 or 2.
\\
\\ Run:  gp -q part2_curves.gp

default(parisizemax, 2000000000);
nfail = 0;
fail(msg) = { nfail++; if(nfail < 40, print("FAIL ", msg)); };

dd = 4*t*(1 - t^2)/(1 + t^2)^2;
ll = (t^2 + 2*t - 1)/(1 + t^2);          \\ sign conventions are irrelevant: only squares are used
rr = (t^2 - 2*t - 1)/(1 + t^2);
if(ll^2 != 1 - dd || rr^2 != 1 + dd, fail("l^2 = 1 - d, r^2 = 1 + d"));
if(((rr + ll)/2)^2 + ((rr - ll)/2)^2 != 1 || 2*((rr + ll)/2)*((rr - ll)/2) != dd, fail("unit circle"));

\\ group law on y^2 = x^3 - d^2 x, written out (no library call on a function field)
dbl(A) = { my(l = (3*A[1]^2 - dd^2)/(2*A[2]), x3 = l^2 - 2*A[1]); [x3, l*(A[1] - x3) - A[2]] };
add(A, B) = { if(A == B, return(dbl(A))); my(l = (B[2] - A[2])/(B[1] - A[1]), x3 = l^2 - A[1] - B[1]); [x3, l*(A[1] - x3) - A[2]] };
R = [1, ll*rr];
if(R[2]^2 != R[1]^3 - dd^2*R[1], fail("R on the curve"));
SMAX = 7;
mult = vector(SMAX); mult[1] = R; for(s = 2, SMAX, mult[s] = add(mult[s - 1], R));
xs(s) = mult[s][1];
{
  for(s = 1, SMAX,
    my(X = xs(s));
    if(mult[s][2]^2 != X^3 - dd^2*X, fail("multiple on the curve"));
    if(!issquare(X) || !issquare(X - dd) || !issquare(X + dd), fail(Str("x_s, x_s +- d squares in Q(t), s=", s))));
  print("1. x_s and x_s +- d are squares in Q(t) for s = 1..", SMAX, " ; degrees of x_s in t: ", vector(SMAX, s, max(poldegree(numerator(xs(s))), poldegree(denominator(xs(s))))));
  print("   x_2 = ", xs(2));
}

\\ 2. the family of section 5
{
  my(d0 = 4896, x0 = 145^2, E0 = ellinit([-d0^2, 0]), P0 = [x0, 127*145*161], ok = 1);
  if(subst(dd, t, 1/17) != d0/x0, fail("d(1/17) = 4896/145^2"));
  for(q = 2, SMAX, if(subst(xs(q), t, 1/17) != ellmul(E0, P0, q)[1]/x0, ok = 0));
  if(!ok, fail("specialisation"));
  print("2. t = 1/17: d = 4896/145^2 and x_q(1/17) = x(qP)/145^2 for q = 2..", SMAX);
}

\\ 3. genus of (12).  For F in Q(t)^*, the branch set of y^2 = F: the irreducible factors of odd
\\ multiplicity, and the point at infinity when the degree of F is odd.
odd(F) = { my(fa = factor(numerator(F)*denominator(F)), s = 1); for(i = 1, #fa~, if(fa[i, 2] % 2 && poldegree(fa[i, 1]) > 0, s *= fa[i, 1]));
  [s, (poldegree(numerator(F)) - poldegree(denominator(F))) % 2] };
comb(u, v) = { my(g = gcd(u[1], v[1])); [u[1]*v[1]/g^2, (u[2] + v[2]) % 2] };
nb(u) = poldegree(u[1]) + u[2];
genus12(Z) = {
  my(o = [odd(Z - dd), odd(Z), odd(Z + dd)], g = 0, allb = 1, rk = 3);
  forvec(e = vector(3, i, [0, 1]),
    if(e == [0, 0, 0], next);
    my(u = [1, 0]); for(i = 1, 3, if(e[i], u = comb(u, o[i])));
    my(r = nb(u));
    if(r % 2, error("odd number of branch points"));
    if(r == 0, rk = -1, g += (r - 2)/2));
  \\ total number of distinct branch points of the cover
  my(tot = lcm([o[1][1], o[2][1], o[3][1]]));
  [g, poldegree(tot) + max(o[1][2], max(o[2][2], o[3][2])), rk]
};
tab = [89, 185, 377, 569, 857, 1145];     \\ review of part 1, rows (0,1,b), (0,b,1), (1,0,b), b = 2..7
{
  print("3. genus of the cover (12), three placements; last column: genus of a root component in the review of part 1");
  for(b = 2, SMAX,
    my(Zs = [(1 + xs(b))/2, 2 - xs(b), 2*xs(b) - 1], res = vector(3, i, genus12(Zs[i])));
    for(i = 1, 3, if(res[i][3] != 3, fail(Str("cover reducible, b=", b))); if(res[i][1] != tab[b - 1], fail(Str("genus differs from the earlier table, b=", b, " placement ", i))));
    print("   (1,", b, "): Z = (1+x_b)/2, 2-x_b, 2x_b-1 : genus ", vector(3, i, res[i][1]), ", branch points ", vector(3, i, res[i][2]), " | ", tab[b - 1]));
  my(Zs = [(xs(3) + xs(5))/2, 2*xs(3) - xs(5), 2*xs(5) - xs(3)], res = vector(3, i, genus12(Zs[i])));
  for(i = 1, 3, if(res[i][3] != 3, fail("cover reducible (3,5)")));
  print("   (3,5): Z = (x_3+x_5)/2, 2x_3-x_5, 2x_5-x_3 : genus ", vector(3, i, res[i][1]), ", branch points ", vector(3, i, res[i][2]));
}

\\ 4. the residue test of section 7 on rational specialisations
{
  my(cntp = 0, ok = 1);
  foreach([1/17, 2/3, 3/7, 5/8, 1/4], t0,
    forstep(b = 3, 7, 2,
      my(xa = 1, xb = subst(xs(b), t, t0), den = denominator(xb), fa = factor(den, 10^5)[, 1]~);
      for(k = 1, #fa, my(p = fa[k]);
        if(p == 2 || valuation(xb, p) >= 0 || !isprime(p), next);
        cntp++;
        \\ Z/x_b for the three placements: (x_a+x_b)/(2 x_b) -> 1/2, (2x_a-x_b)/x_b -> -1, (2x_b-x_a)/x_b -> 2
        my(v = [(xa + xb)/(2*xb), (2*xa - xb)/xb, (2*xb - xa)/xb], w = [1/2, -1, 2]);
        for(i = 1, 3, if(valuation(v[i] - w[i], p) < 1, ok = 0)))));
  if(!ok, fail("residue test"));
  print("4. residues of Z/x_b at ", cntp, " odd primes in the denominator of x_b: 1/2, -1, 2 as stated (so 2, -1, 2 must be squares there)");
}
print(if(nfail == 0, "ALL PASS", Str("FAILURES: ", nfail)));
quit
