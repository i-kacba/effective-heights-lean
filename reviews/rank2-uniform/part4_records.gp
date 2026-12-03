\\ Referee check of PART4.md section 3: two local records at p = 89 by direct 89-adic computation.
\\ Own code: 89-adic cube roots (cubing is bijective on units since 89 = 2 mod 3), SPEC marks
\\ (u = product of the four arm roots, L = row-arm product + column-arm product - s_1 M), the scaled
\\ good model, PARI's p-adic group law and formal logarithm.
\\   (7)  separated 22:  P = (t, b t, 4),       C = (0, -9t, -1),            b(0) = 2197/137, S1 = 13/7 S2
\\   (8)  equal-flex 22: P = (t, b t^2, 4),     C = (0, -9t^2, -1),          b(0) = 72/19,    3 S1 = 2 S2
\\   (R23) refined 23:   P = (0, t^2, 1),       C = (-b t^2, -t^2, -t),      b(0) = 1/15,     S1 = 2 S2
\\ with t = r^3, r = 89^n. For each record and n = 1, 2:
\\   R1  residues, depths of the nine marks, the pole, s_p for a transversal through the pole (Part VI (1));
\\   R2  the two ordinary preferred sums through the pole: depths, log ratio mod p;
\\   R3  exact lift: Newton/secant in b solves alpha*l(S1) = beta*l(S2); the word alpha S1 - beta S2 is then
\\       checked to vanish by the group law (its depth reaches the working precision);
\\   R4  every test of the report: menu depths (marks, doubles, 1-w images, signed two-cell words, nine
\\       rectangle words) below the pole depth, rectangles with four identical reductions, abscissa contact
\\       of the two pairs, [12]-residues, number of poles (whole-pole packets), lambda-formal marks.
\\ Run from the repository root:  nice -n 19 gp -fq reviews/rank2-uniform/part4_records.gp < /dev/null

default(parisizemax, 5*10^8);
p = 89; N = 150;
croot(a) =
{
  my(v = valuation(a, p), u, r);
  if(v % 3, error("not a cube"));
  u = a/p^v; r = lift(Mod(truncate(u), p)^(1/3)) + O(p^N);
  for(i = 1, 300, r = r - (r^3 - u)/(3*r^2));
  p^(v/3)*r;
}
esym(v) = [v[1]+v[2]+v[3], v[1]*v[2]+v[1]*v[3]+v[2]*v[3], v[1]*v[2]*v[3]];
dep(X) = if(X == [0], oo, max(0, -valuation(X[1], p))/2);
lamdep(X, B) = my(t = X[1]^3/B); max(0, -valuation(t, p))/6 + max(0, valuation(t, p))/3;
res(X) = if(dep(X) > 0, "O", [lift(Mod(truncate(X[1]), p)), lift(Mod(truncate(X[2]), p))]);

\\ build the scaled marks for labels (P, C); sx = scale exponent of r for x (2 or 4)
build(P, C, r, sx) =
{
  my(M = matrix(3, 3, i, j, P[i] - C[j]), c, s, D, B, Bs, Z);
  c = matrix(3, 3, i, j, croot(M[i, j]));
  s = esym(P) - esym(C); D = s[2]^2 - 4*s[1]*s[3]; B = 16*D;
  Bs = B/r^(3*sx);
  Z = vector(9, k, my(i = (k-1)\3+1, j = (k-1)%3+1,
        rows = [q | q <- [1..3], q != j], cols = [q | q <- [1..3], q != i],
        u = c[i, rows[1]]*c[i, rows[2]]*c[cols[1], j]*c[cols[2], j],
        L = M[i, rows[1]]*M[i, rows[2]] + M[cols[1], j]*M[cols[2], j] - s[1]*M[i, j]);
        [4*u/r^sx, 4*L/r^(3*sx/2)]);
  [M, Bs, Z];
}

\\ Part VI (1): s_p for transversal tau (permutation), from the cell valuations and v(D)
spfor(M, D, tau) =
{
  my(u = matrix(3, 3, i, j, valuation(M[i, j], p)/3), a, sigma = valuation(D, p)\6, g);
  a = matrix(3, 3, i, j, sum(k = 1, 3, if(k != j, u[i, k], 0)) + sum(k = 1, 3, if(k != i, u[k, j], 0)));
  g = vecmin(vector(3, i, my(jk = [k | k <- [1..3], k != i]); u[jk[1], tau[jk[2]]] + u[jk[2], tau[jk[1]]]));
  min(sigma, vecmax(concat(Vec(a)))/2) - g;
}

record(name, Pf, Cf, b0, sx, al, be, n) =
{
  my(r = p^n, b = b0 + O(p^N), data, M, Bs, Z, E, S1, S2, L, g, logs, pole, iter);
  \\ R3: secant iteration in b for al*l(S1) - be*l(S2) = 0
  my(gfun = (bb -> my(dd = build(Pf(r^3, bb), Cf(r^3, bb), r, sx), EE = ellinit([0,0,0,0,dd[2]]),
                       ZZ = dd[3], s1 = elladd(EE, ZZ[1], ZZ[5]), s2 = elladd(EE, ZZ[2], ZZ[4]),
                       Lp = truncate(ellformallog(EE, 25, 'T)),
                       l1 = subst(Lp, 'T, -s1[1]/s1[2]), l2 = subst(Lp, 'T, -s2[1]/s2[2]));
                     (al*l1 - be*l2)/l2));
  my(g0 = gfun(b), v0 = valuation(g0, p), slope = (gfun(b + p^12) - g0)/p^12);
  if(valuation(slope, p) != 0, error("derivative in b is not a unit"));
  for(it = 1, 8, b = b - gfun(b)/slope);
  data = build(Pf(r^3, b), Cf(r^3, b), r, sx); M = data[1]; Bs = data[2]; Z = data[3];
  E = ellinit([0,0,0,0,Bs]);
  for(k = 1, 9, if(valuation(Z[k][2]^2 - Z[k][1]^3 - Bs, p) < N/2, error(Str("off curve: ", valuation(Z[k][2]^2 - Z[k][1]^3 - Bs, p), " precision of b ", precision(b)))));
  my(deps = vector(9, k, dep(Z[k])), poles = select(k -> deps[k] > 0, [1..9]));
  S1 = elladd(E, Z[1], Z[5]); S2 = elladd(E, Z[2], Z[4]);
  L = truncate(ellformallog(E, 25, 'T));
  my(l1 = subst(L, 'T, -S1[1]/S1[2]), l2 = subst(L, 'T, -S2[1]/S2[2]),
     W = ellsub(E, ellmul(E, S1, al), ellmul(E, S2, be)));
  printf("%s, n = %d: scaled coefficient = %d mod 89; residues %s\n", name, n, lift(Mod(truncate(Bs), p)), apply(res, Z));
  printf("   depths of the nine marks %s; poles at %s; s_p through the pole: %s\n", deps, poles,
         Set(vector(6, q, my(tau = numtoperm(3, q)); if(tau[3] == 3, spfor(M, (Bs*r^(3*sx))/16, tau), -1))));
  printf("   preferred sums: depths %s, %s; word %d S1 = %d S2 holds at b(0) to valuation %d of (al l1 - be l2)/l2\n",
         dep(S1), dep(S2), al, be, v0);
  printf("   exact word %d S1 - %d S2 after the lift: depth %s (precision %d)\n", al, be, dep(W), N);
  \\ R4 menu
  my(menu = List(), pd = deps[poles[1]]);
  for(k = 1, 9, listput(menu, [Str("Z", k), dep(Z[k])]); listput(menu, [Str("2Z", k), dep(ellmul(E, Z[k], 2))]);
                listput(menu, [Str("lZ", k), lamdep(Z[k], Bs)]));
  for(i = 1, 9, for(j = i+1, 9, listput(menu, [Str("Z", i, "+Z", j), dep(elladd(E, Z[i], Z[j]))]);
                               listput(menu, [Str("Z", i, "-Z", j), dep(ellsub(E, Z[i], Z[j]))])));
  my(rects = List());
  for(i = 1, 2, for(k = i+1, 3, for(j = 1, 2, for(l = j+1, 3,
    my(a = 3*(i-1)+j, bq = 3*(i-1)+l, cq = 3*(k-1)+j, dq = 3*(k-1)+l,
       Vw = elladd(E, ellsub(E, Z[a], Z[bq]), ellsub(E, Z[dq], Z[cq])));
    listput(menu, [Str("V", i, k, j, l), dep(Vw)]);
    if(res(Z[a]) == res(Z[bq]) && res(Z[a]) == res(Z[cq]) && res(Z[a]) == res(Z[dq]), listput(rects, [i,k,j,l]))))));
  my(pos = select(x -> x[2] > 0 && x[2] < oo, Vec(menu)), below = select(x -> x[2] < pd, pos));
  printf("   menu: %d words with positive finite depth, minimum %s; below the pole depth %d: %s\n",
         #pos, vecmin(apply(x -> x[2], pos)), pd, if(#below, below, "none"));
  printf("   rectangles with four identical reductions: %s; lambda-formal marks: %d of 9; formal marks: %d\n",
         Vec(rects), #select(k -> lamdep(Z[k], Bs) > 0, [1..9]), #poles);
  foreach(rects, q, my(i = q[1], k = q[2], j = q[3], l = q[4], a = 3*(i-1)+j, bq = 3*(i-1)+l, cq = 3*(k-1)+j, dq = 3*(k-1)+l);
    printf("   coherent rectangle rows %d,%d cols %d,%d: depths of A, C, V = %s, %s, %s (tie if all equal)\n", i-1, k-1, j-1, l-1,
           dep(ellsub(E, Z[bq], Z[a])), dep(ellsub(E, Z[cq], Z[a])), dep(elladd(E, ellsub(E, Z[a], Z[bq]), ellsub(E, Z[dq], Z[cq])))));
  my(Ef = ellinit([0,0,0,0,Mod(truncate(Bs), p)]), un12 = select(k -> deps[k] == 0 &&
       ellmul(Ef, [Mod(truncate(Z[k][1]), p), Mod(truncate(Z[k][2]), p)], 12) != [0], [1..9]));
  printf("   marks whose residue is not killed by [12]: %s; abscissa residues of the pair endpoints: %s %s / %s %s\n",
         un12, res(Z[1])[1], res(Z[5])[1], res(Z[2])[1], res(Z[4])[1]);
}

{
  for(n = 1, 2,
    record("(7) separated 22", (t, b) -> [t, b*t, 4], (t, b) -> [0, -9*t, -1], 2197/137, 2, 7, 13, n));
  for(n = 1, 2,
    record("(8) equal-flex 22", (t, b) -> [t, b*t^2, 4], (t, b) -> [0, -9*t^2, -1], 72/19, 2, 3, 2, n));
  for(n = 1, 2,
    record("(R23) refined 23", (t, b) -> [0, t^2, 1], (t, b) -> [-b*t^2, -t^2, -t], 1/15, 4, 1, 2, n));
}
