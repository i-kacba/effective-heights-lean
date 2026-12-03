\\ Referee check for exotic/fibrations, Section 4 "A completely empty list".
\\ Independent of check_plane.py: works over Q, not modulo primes. Finds the unique cubic through the
\\ nine dual points, computes the period eta = O_E(3H - p_1 - ... - p_9) as a point of the group
\\ (E, p_1) by the chord-tangent law on the plane cubic itself, and shows n*period != 0 for n <= 12
\\ (Mazur), so eta has infinite order. Point counts at 13, 17, 19 are recomputed from the Jacobian.
\\ Run: nice -n 19 gp -fq plane_eta.gp
default(parisize, 4*10^8);
check(c, msg) = if (!c, error(msg));

rows = [[5,1,2], [17,-3,4], [40,2,-1]];
cols = [[1,0,0], [3,4,1], [8,-2,5]];
pts = vector(9, k, rows[(k-1)\3 + 1] + cols[(k-1)%3 + 1]);
{
  for (i = 1, 9, for (j = i+1, 9, for (k = j+1, 9,
    check(matdet(Mat([pts[i]~, pts[j]~, pts[k]~])) != 0, "three collinear dual points"))));
  print("first coordinates (values at the first coordinate vector): ", vector(9, k, pts[k][1]));
}

mons = [x^3, x^2*y, x^2*z, x*y^2, x*y*z, x*z^2, y^3, y^2*z, y*z^2, z^3];
ev(m, P) = substvec(m, [x,y,z], P);
M = matrix(9, 10, i, j, ev(mons[j], pts[i]));
Kr = matker(M);
check(#Kr == 1, "cubic through the nine points is not unique");
c = Kr[,1]; c = c / content(c);
F = sum(j = 1, 10, c[j] * mons[j]);
print("unique cubic through the nine points: ", F);

\\ smoothness over Q: the Jacobian (Weierstrass model from the invariants of F) has nonzero discriminant
J = ellinit(ellfromeqn(subst(F, z, 1)));
check(J.disc != 0, "cubic is singular");
print("Jacobian: conductor ", factor(ellglobalred(J)[1]), ", torsion ", elltors(J)[1]);
for (i = 1, 3, my(p = [13,17,19][i]); check(ellglobalred(J)[1] % p != 0, "bad prime"); print("  #E(F_", p, ") = ", p + 1 - ellap(J, p)));

\\ ---- chord-tangent law on the plane cubic ----
prim(P) = my(v = P / content(P)); v;
grad(P) = [subst(subst(subst(deriv(F, x), x, P[1]), y, P[2]), z, P[3]), subst(subst(subst(deriv(F, y), x, P[1]), y, P[2]), z, P[3]), subst(subst(subst(deriv(F, z), x, P[1]), y, P[2]), z, P[3])];
onC(P) = ev(F, P) == 0;
\\ third intersection of the line PQ (tangent if P == Q up to scaling) with the cubic
third(P, Q) = {
  my(R, G, c21, c12, c03);
  if (matrank(Mat([P~, Q~])) == 1,
    my(g = grad(P), e);
    e = [[1,0,0],[0,1,0],[0,0,1]];
    for (k = 1, 3, R = [g[2]*e[k][3]-g[3]*e[k][2], g[3]*e[k][1]-g[1]*e[k][3], g[1]*e[k][2]-g[2]*e[k][1]];
      if (matrank(Mat([P~, R~])) == 2, break));
    G = ev(F, 'la*P + 'mu*R);
    c12 = polcoef(polcoef(G, 1, 'la), 2, 'mu); c03 = polcoef(polcoef(G, 0, 'la), 3, 'mu);
    return(prim(c03*P - c12*R)));
  G = ev(F, 'la*P + 'mu*Q);
  c21 = polcoef(polcoef(G, 2, 'la), 1, 'mu); c12 = polcoef(polcoef(G, 1, 'la), 2, 'mu);
  prim(c12*P - c21*Q);
}
O0 = pts[1];
Op = third(O0, O0);
add(P, Q) = third(O0, third(P, Q));
neg(P) = third(P, Op);
same(P, Q) = matrank(Mat([P~, Q~])) == 1;
mul(n, P) = { my(R = O0); if (n < 0, P = neg(P); n = -n); for (i = 1, n, R = add(R, P)); R; }

\\ sanity: associativity on three marked points, and all intermediate points on the cubic
{
  my(a = add(add(pts[2], pts[3]), pts[4]), b = add(pts[2], add(pts[3], pts[4])));
  check(same(a, b) && onC(a), "group law sanity check failed");
}

\\ H|_E = p_1 + p_2 + r, r the third point of the line p_1 p_2
r = third(pts[1], pts[2]);
check(onC(r), "third point not on cubic");
lineclass = add(add(pts[1], pts[2]), r);
S9 = O0; for (k = 1, 9, S9 = add(S9, pts[k]));
per = add(mul(3, lineclass), neg(S9));
print("per = ", per, ", on cubic: ", onC(per));
{
  my(T = O0);
  for (n = 1, 12, T = add(T, per); check(onC(T), "off curve"); check(!same(T, O0), Str("n*period = 0 for n = ", n)));
  print("n*period != 0 for n = 1..12, hence the period has infinite order (Mazur)");
}
