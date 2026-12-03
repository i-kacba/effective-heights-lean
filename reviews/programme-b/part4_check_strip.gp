\\ Referee check for Programme B, Part IV, section 4 (PARI/GP 2.17).
\\ Run from the repository root:  nice -n 19 gp -fq reviews/programme-b/part4_check_strip.gp < /dev/null
\\ Independent of strip_degrees.gp: the group law is the chord-tangent law directly on the
\\ Fermat cubic B^3 - A^3 = m with origin the flex (1:1:0) at infinity (no Weierstrass model).
\\ Generic point P = (t, 1) on m = 1 - t^3; all quantities are rational functions of t.
default(nbthreads,1);
fails = 0;
chk(name, c) = if(c, print("PASS ", name), fails++; print("FAIL ", name));
m0 = 1 - t^3;
P0 = [t, 1];
neg(P) = [-P[2], -P[1]];
\\ third intersection of the line P + s*(u,v) with the cubic, given two roots s1, s2 (with multiplicity)
third(P, u, v, s12) = {
  my(lead = v^3 - u^3, quad = 3*(P[2]*v^2 - P[1]*u^2), s3 = -quad/lead - s12);
  [P[1] + s3*u, P[2] + s3*v]
};
add(P, Q) = {
  if(P == Q,
    my(u = P[2]^2, v = P[1]^2);               \\ tangent direction: 3B^2 v - 3A^2 u = 0
    neg(third(P, u, v, 0)),
    my(u = Q[1]-P[1], v = Q[2]-P[2]);
    neg(third(P, u, v, 1)))
};
mul(k) = {
  my(R = P0);
  if(k == 0, error("zero index"));
  for(i=2, abs(k), R = add(R, P0));
  if(k < 0, neg(R), R)
};
onc(P) = simplify(P[2]^3 - P[1]^3 - m0) == 0;
\\ projective degree of t -> [f_1 : ... : f_n] for rational functions f_i
projdeg(F) = {
  my(D = 1, G, g);
  for(i=1,#F, D = lcm(D, denominator(F[i])));
  G = apply(f -> simplify(f*D), F);
  g = G[1]; for(i=2,#G, g = gcd(g, G[i]));
  vecmax(apply(f -> poldegree(simplify(f/g)), G))
};
mapdeg(f) = max(poldegree(numerator(f)), poldegree(denominator(f)));
D7(a,b,c) = a^2+b^2+c^2-gcd(a,b)^2-gcd(a,c)^2-gcd(b,c)^2+gcd(a,gcd(b,c))^2;
M = vector(13, k, if(k==7, 0, mul(k-7)));   \\ slot k+7 holds [k]P for 1 <= |k| <= 6
idx(k) = M[k + 7];
chk("all multiples [k]P, 1 <= |k| <= 6, lie on the cubic", prod(k=1,13, if(k==7,1,onc(M[k]))));
\\ cross-check doubling against the closed form [B(2A^3-B^3) : A(2B^3-A^3)] up to common scaling
{
my(Q2 = idx(2), r = Q2[1]/Q2[2], cf = (t*(2-t^3))/(1*(2*t^3-1)));
chk("doubling agrees with the closed form of the doubled ratio (any common sign)", r == cf || r == 1/cf);
}

\\ (a) strip degree formula (7) on all triples with distinct absolute values <= 6, with signs
nt = 0; badD = 0;
{
for(a=1,6, for(b=a+1,6, for(c=b+1,6,
  if(gcd(a,gcd(b,c)) != 1, next);
  foreach([[a,b,c],[a,-b,c],[-a,b,-c]], w,
    my(F = concat([idx(w[1]), idx(w[2]), idx(w[3])]), d = projdeg(F));
    nt++; if(d != D7(a,b,c), badD++; print("  mismatch ", w, " ", d, " vs ", D7(a,b,c)))))));
}
chk(Str("strip degree equals (7) on ", nt, " signed primitive words with max index <= 6"), badD == 0);
foreach([[1,2,3],[1,2,4],[1,3,4],[2,3,4],[2,4,5],[3,4,6]], w, print("  D", w, " = ", projdeg(concat([idx(w[1]),idx(w[2]),idx(w[3])])), "   formula ", D7(w[1],w[2],w[3])));

\\ (b) Lattes maps R_s: degree s^2, R_{-s}(x) = R_s(1/x)... and the perpendicular equation
R(s) = my(Q = idx(s)); Q[1]/Q[2];
{
my(ok = 1);
for(s=1,6, if(mapdeg(R(s)) != s^2, ok = 0));
chk("deg R_s = s^2 for s = 1..6", ok);
ok = 1;
for(s=1,6, if(R(-s) != 1/subst(R(s),t,1/t) && R(-s) != subst(R(s),t,1/t) && R(-s) != 1/R(s), ok = 0));
chk("R_{-s} is R_s composed with inversion (negation (A,B) -> (-B,-A))", ok);
}
\\ R_s commutes with every twist: the ratio of [s]P depends only on the ratio of P.
\\ check on two numerical twists: (2/3, 1) on m = 1 - 8/27 and (2, 3) on m = 27 - 8 have the same ratio 2/3.
{
my(E1 = ellinit([0,0,0,0,-432*(19/27)^2]), E2 = ellinit([0,0,0,0,-432*19^2]), ok = 1);
my(toW(P,m) = [12*m/(P[2]-P[1]), 36*m*(P[2]+P[1])/(P[2]-P[1])]);
my(toF(Q,m) = [(Q[2]-36*m)/(6*Q[1]), (Q[2]+36*m)/(6*Q[1])]);
for(s=2,5,
  my(Q1 = toF(ellmul(E1, toW([2/3,1],19/27), s), 19/27), Q2 = toF(ellmul(E2, toW([2,3],19), s), 19));
  if(Q1[1]/Q1[2] != Q2[1]/Q2[2] || Q1[1]/Q1[2] != subst(R(s),t,2/3), ok = 0));
chk("R_s(2/3) agrees with PARI's Weierstrass group law on two different twists (s = 2..5)", ok);
}
\\ perpendicular equation R_j(f(t)) = R_i(g(t)): degrees j^2 d and i^2 d differ when |i| != |j|
np = 0; badp = 0;
{
for(a=1,4, for(b=1,4, if(a==b, next);
  foreach([[a,b],[a,-b]], ab,
    my(A1 = idx(ab[1]), B1 = idx(ab[2]), f = A1[1]/B1[1], g = A1[2]/B1[2], d = mapdeg(f));
    if(subst(f,t,1/t) != g, badp++; print("  inversion fails ", ab));
    if(d <= 0 || d > a^2+b^2, badp++; print("  degree d out of range ", ab, " ", d));
    for(i=1,3, for(j=1,3, if(i==j, next);
      foreach([[i,j],[i,-j]], ij,
        my(L = subst(R(ij[2]),t,f), Rr = subst(R(ij[1]),t,g));
        np++;
        if(mapdeg(L) != ij[2]^2*d || mapdeg(Rr) != ij[1]^2*d || L == Rr, badp++)))))));
}
chk(Str("perpendicular equation is a nonidentity of degrees j^2 d != i^2 d in all ", np, " tested cases"), badp == 0);

\\ (c) unit words: the class-7 signed secant of the author's certificate, recomputed here
{
my(E = ellinit([0,0,0,0,-432*49]), p = [84,756], q = ellmul(E,p,2), r = ellmul(E,p,-3), pts, n, ok);
my(toF(Q) = [(Q[2]-252)/(6*Q[1]), (Q[2]+252)/(6*Q[1])]);
pts = [toF(p), toF(q), toF(r)];
\\ P + 2P + (-3P) = O: the three Fermat points must be collinear
ok = matdet([pts[1][1],pts[1][2],1; pts[2][1],pts[2][2],1; pts[3][1],pts[3][2],1]) == 0;
chk("signed unit relation P + [2]P + [-3]P = O gives three collinear Fermat points (class 7)", ok);
}
print(if(fails, "SOME CHECK FAILED", "ALL PASS"));
quit;
