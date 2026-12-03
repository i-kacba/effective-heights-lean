\\ Referee replay for Programme B, Part IX (reviews/programme-b/REVIEW-PART9.md).
\\ Written from the text of PART9.md; shares no code with part9_local.py / part9_sectors.py.
\\ Run from the repository root:  gp -fq reviews/programme-b/part9_check.gp < /dev/null
default(parisize, 64000000); default(nbthreads, 1); setrand(20261203);
ok_all = 1;
chk(name, c) = { if(!c, ok_all = 0); print(if(c, "PASS ", "FAIL "), name); };

BB = 17;
A = [-2, 3]; B1 = [4, 9];
addq(E, P, Q) = elladd(E, P, Q);
\\ formal point with parameter z: x = v/z^2, y = -v/z^3, v^3 - v^2 + B z^6 = 0, v(0) = 1
formalpt(z) = { my(v = 1 + 0*z); for(k = 1, 12, v -= (v^3 - v^2 + BB*z^6)/(3*v^2 - 2*v)); [v/z^2, -v/z^3] };
zpar(P) = if(#P == 1, 0, -P[1]/P[2]);
dep(P, p) = if(#P == 1, oo, valuation(zpar(P), p));
\\ the point with Cayley reading f(R) f(C), branch based at R (formula (2) of Part IX)
PR(R, C) = {
  my(u, Y, X);
  if(#C == 1, return(R));
  u = 1/C[2]; Y = (R[2] + BB*u)/(1 + R[2]*u);
  X = R[1]*sqrtn((1 - BB*u^2)/(1 + R[2]*u)^2, 3);
  [X, Y]
};
trace0(P, Q, C) = P[2]*Q[2] + P[2]*C[2] + Q[2]*C[2] + BB;

\\ build the 3x3 grid (rows C, P, Q; columns 0..2) for given C0, C1, C2 and base R0
buildgrid(E, R0, Cs) = {
  my(P = vector(3, i, PR(R0, Cs[i])), Q = vector(3), alt);
  for(j = 1, 3, my(ik = setminus([1,2,3], [j]));
    Q[j] = ellneg(E, PR(P[ik[1]], Cs[ik[2]]));
    alt = ellneg(E, PR(P[ik[2]], Cs[ik[1]]));
    if(valuation(Q[j][1] - alt[1], E.p) < 20 || valuation(Q[j][2] - alt[2], E.p) < 20, error("Q not symmetric")));
  [Cs, P, Q]
};

\\ one certificate: word b(C0 + P1) = a(C1 + P0), rows C (zero), P (R0), Q (-R0)
certificate(p, a, b, R0rat, e, z1, z2, prec, expect) = {
  my(O0 = O(p^prec), E = ellinit([0, BB + O0]), R0 = [R0rat[1] + O0, R0rat[2] + O0],  \\ R0rat may already be p-adic
     C1 = formalpt(z1 + O0), C2 = formalpt(z2 + O0),
     resid, z0a, z0b, ra, rb, z0c, G, ok = 1, msg = List());
  resid = (z0 -> my(G = buildgrid(E, R0, [formalpt(z0), C1, C2]), P = G[2], Cs = G[1]);
           zpar(elladd(E, ellmul(E, elladd(E, Cs[1], P[2]), b), ellneg(E, ellmul(E, elladd(E, Cs[2], P[1]), a)))));
  \\ the residual is a formal point for every C0 in E_e (the lemma's contraction); secant from two arbitrary starts
  z0a = p^e + O0; z0b = 2*p^e + p^(e+1) + O0; ra = resid(z0a); rb = resid(z0b);
  my(randomtrace = buildgrid(E, R0, [formalpt(z0a), C1, C2]));
  for(it = 1, 60, if(rb == 0 || rb - ra == 0, break); z0c = z0b - rb*(z0b - z0a)/(rb - ra); z0a = z0b; ra = rb; z0b = z0c; rb = resid(z0b));
  G = buildgrid(E, R0, [formalpt(z0b), C1, C2]);
  my(Cs = G[1], P = G[2], Q = G[3], grid = [Cs, P, Q], W, traces = [], tr0 = []);
  W = elladd(E, ellmul(E, elladd(E, Cs[1], P[2]), b), ellneg(E, ellmul(E, elladd(E, Cs[2], P[1]), a)));
  \\ a trace is certified zero when PARI's p-adic value is O(p^k): record [is zero, remaining absolute precision]
  forperm([1,2,3], s, my(t1 = trace0(P[s[1]], Q[s[2]], Cs[s[3]]), t2 = trace0(randomtrace[2][s[1]], randomtrace[3][s[2]], randomtrace[1][s[3]]));
                       traces = concat(traces, [[t1 == 0, valuation(t1, p)]]); tr0 = concat(tr0, [[t2 == 0, valuation(t2, p)]]));
  [z0b, W, traces, tr0, grid, E]
};

\\ reconstruct the cube grid from the readings and check it by the forward four-arm formulas
reconstruct(grid, p, prec) = {
  my(K = if(p == 2, sqrt(BB + O(p^prec)), Mod('w, 'w^2 - BB)), f = (P -> (P[2] + K)/(P[2] - K)), r, lhs, rhs, t, nd, raw, vals,
     Pl, Cl, D, k, wsc, roots, okf = 1, sgn = 0);
  r = matrix(3, 3, i, j, f(grid[i][j]));
  lhs = vector(3, i, r[i,1]); rhs = vector(3, j, r[1,1]/r[1,j]);
  t = (vecsum(lhs) - vecsum(rhs))/((lhs[1]*lhs[2] + lhs[1]*lhs[3] + lhs[2]*lhs[3]) - (rhs[1]*rhs[2] + rhs[1]*rhs[3] + rhs[2]*rhs[3]));
  nd = (s -> t*s/(t*s - 1));
  raw = matrix(3, 3, i, j, nd(lhs[i]) - nd(rhs[j]));
  vals = matrix(3, 3, i, j, raw[i,j]/raw[1,1]);
  if(p == 3, vals = matrix(3, 3, i, j, my(l = lift(vals[i,j])); if(polcoef(l, 1, 'w) != 0, error(Str("not in Q_3: ", polcoef(l, 1, 'w)))); polcoef(l, 0, 'w)));
  \\ cube cells, distinct, discriminant class, forward marks
  Pl = vector(3, i, vals[i,1]); Cl = vector(3, j, Pl[1] - vals[1,j]);
  my(e1 = (v -> vecsum(v)), e2 = (v -> v[1]*v[2] + v[1]*v[3] + v[2]*v[3]), e3 = (v -> v[1]*v[2]*v[3]));
  D = (e2(Pl) - e2(Cl))^2 - 4*(e1(Pl) - e1(Cl))*(e3(Pl) - e3(Cl));
  k = 16*D/BB;
  my(iscube = vecmin(vector(9, m, my(v = vals[(m-1)\3+1, (m-1)%3+1]); ispower(v, 3))),
     distinct = vecmin(concat(vector(9, a, vector(9, c, if(a < c, vals[(a-1)\3+1,(a-1)%3+1] - vals[(c-1)\3+1,(c-1)%3+1] != 0, 1))))),
     sixth = ispower(k, 6));
  if(!(iscube && sixth), return([0, iscube, distinct, sixth, 0, 0]));
  wsc = sqrtn(k, 6); roots = matrix(3, 3, i, j, sqrtn(vals[i,j], 3));
  my(s1 = e1(Pl) - e1(Cl), maxdiff = 0);
  for(i = 1, 3, for(j = 1, 3,
    my(rb = prod(c = 1, 3, if(c == j, 1, vals[i,c])), cb = prod(c = 1, 3, if(c == i, 1, vals[c,j])),
       ar = prod(c = 1, 3, if(c == j, 1, roots[i,c]))*prod(c = 1, 3, if(c == i, 1, roots[c,j])),
       x = 4*ar/wsc^2, y = 4*(rb + cb - s1*vals[i,j])/wsc^3);
    if(valuation(x - grid[i][j][1], p) < valuation(grid[i][j][1], p) + 10, okf = 0);
    my(sy = if(valuation(y - grid[i][j][2], p) >= valuation(grid[i][j][2], p) + 10, 1, valuation(y + grid[i][j][2], p) >= valuation(grid[i][j][2], p) + 10, -1, 0));
    if(sy == 0 || (sgn && sy != sgn), okf = 0); sgn = sy));
  [okf, iscube, distinct, sixth, sgn, matrix(3, 3, i, j, valuation(vals[i,j], p))]
};

print("== (A) two local certificates of section 1, rebuilt from the lemma");
{
  my(Eq = ellinit([0, BB]), R = elladd(Eq, ellmul(Eq, A, 16), ellmul(Eq, B1, 8)), Rp = elladd(Eq, R, ellmul(Eq, A, 72)));
  my(cases = [[3, 10, 1, R, 2, 3^3, 3^4, 300, 6201, "R"], [2, 10, 1, Rp, 5, 2^7, 2^8, 600, 320, "R' = R + 72A"]]);
  foreach(cases, cs,
    my(p = cs[1], a = cs[2], b = cs[3], res, z0, W, rec, grid);
    res = certificate(p, a, b, cs[4], cs[5], cs[6], cs[7], cs[8], cs[9]);
    z0 = res[1]; W = res[2]; grid = res[5];
    print("   p = ", p, ", word (", a, ",", b, "), R0 = ", cs[10], ": z(C0) mod p^9 = ", lift(Mod(truncate(z0), p^9)),
          ", depth of the word residual ", if(#W == 1, "oo", dep(W, p)), "; trace valuations at the root ", res[3], ", at a random C0 ", res[4]);
    chk(Str("p = ", p, ": the root z(C0) agrees with the table (", cs[9], " mod p^9); the word holds to working precision"),
        lift(Mod(truncate(z0), p^9)) == cs[9] && (#W == 1 || dep(W, p) >= cs[8]/2));
    chk(Str("p = ", p, ": all six packet traces are p-adic zero (to absolute precision >= ", vecmin(apply(x -> x[2], res[3])), "), also at an arbitrary C0 (they hold by construction)"),
        vecmin(apply(x -> x[1], res[3])) == 1 && vecmin(apply(x -> x[1], res[4])) == 1);
    chk(Str("p = ", p, ": rows in their cosets: C in E_e, P - R0 and Q + R0 in E_e; z(C0) has depth ", valuation(z0, p), ", z(C1) depth ", valuation(cs[6], p)),
        vecmin(vector(3, i, dep(grid[1][i], p))) >= cs[5]
        && vecmin(vector(3, i, dep(elladd(res[6], grid[2][i], ellneg(res[6], [cs[4][1] + O(p^cs[8]), cs[4][2] + O(p^cs[8])])), p))) >= cs[5]
        && vecmin(vector(3, i, dep(elladd(res[6], grid[3][i], [cs[4][1] + O(p^cs[8]), cs[4][2] + O(p^cs[8])]), p))) >= cs[5]);
    rec = reconstruct(grid, p, cs[8]);
    print("   reconstruction: forward marks match ", rec[1], ", cubes ", rec[2], ", distinct ", rec[3], ", sixth-power class ", rec[4],
          ", sign ", rec[5], ", cell valuations ", rec[6]);
    chk(Str("p = ", p, ": the readings reconstruct nine distinct cubes whose forward marks are the grid (up to the global sign of the isomorphism)"),
        rec[1] && rec[2] && rec[3] && rec[4]);
    \\ the uniform theorem of section 3 on this grid: complementary zero row C, outer rows P, Q
    my(Cs = grid[1], P = grid[2], Q = grid[3], E = res[6], u = vector(3, i, valuation(P[i][1], p)), ok3 = 1, e = vecmin(vector(3, i, dep(Cs[i], p))), Dd = 3*e - (p == 3));
    for(i = 1, 3, for(j = 1, 3, if(i != j, my(kk = setminus([1,2,3], Set([i, j]))[1], S = elladd(E, P[i], Q[j]));
      if(dep(S, p) != u[i] + 3*dep(Cs[kk], p) - (p == 3), ok3 = 0))));
    for(i = 1, 3, for(j = i+1, 3, if(valuation(P[i][1]/P[j][1] - 1, p) < Dd, ok3 = 0)));
    \\ log ratio of S_ij and S_ji through the same complementary C_k is 1 mod p^D
    for(i = 1, 3, for(j = i+1, 3, my(S1 = elladd(E, P[i], Q[j]), S2 = elladd(E, P[j], Q[i]));
      if(valuation(zpar(S1)/zpar(S2) - 1, p) < Dd, ok3 = 0)));
    print("   section 3 data: u = ", u, ", depth(C) = ", vector(3, i, dep(Cs[i], p)),
          ", m_ij (i != j) = ", concat(vector(3, i, concat(vector(3, j, if(i != j, [dep(elladd(E, P[i], Q[j]), p)], []))))),
          ", v(x_i/x_j - 1) = ", [valuation(P[1][1]/P[2][1] - 1, p), valuation(P[1][1]/P[3][1] - 1, p), valuation(P[2][1]/P[3][1] - 1, p)],
          ", v(z(S_ij)/z(S_ji) - 1) = ", [valuation(zpar(elladd(E, P[1], Q[2]))/zpar(elladd(E, P[2], Q[1])) - 1, p),
                                         valuation(zpar(elladd(E, P[1], Q[3]))/zpar(elladd(E, P[3], Q[1])) - 1, p),
                                         valuation(zpar(elladd(E, P[2], Q[3]))/zpar(elladd(E, P[3], Q[2])) - 1, p)]);
    chk(Str("p = ", p, ": section 3 on this grid: m_ij = u_i + 3 depth(C_k) - v_p(3), x(P_i)/x(P_j) = 1 and z(S_ij)/z(S_ji) = 1 mod p^", Dd, " (e = ", e, ")"), ok3));
}

print("== (B) section 2: the step G = 144A and the new rows at the second sieve prime");
{
  my(Eq = ellinit([0, BB]), R = elladd(Eq, ellmul(Eq, A, 16), ellmul(Eq, B1, 8)), Rp = elladd(Eq, R, ellmul(Eq, A, 72)),
     G2 = ellmul(ellinit([0, BB + O(2^60)]), [A[1] + O(2^60), A[2] + O(2^60)], 144),
     G3 = ellmul(ellinit([0, BB + O(3^40)]), [A[1] + O(3^40), A[2] + O(3^40)], 144),
     X401 = ellmul(ellinit([0, BB + O(401^8)]), [A[1] + O(401^8), A[2] + O(401^8)], 24*402));
  chk("G = 144A has depth 5 at 2 and 2 at 3 (generating E_5 and E_2); 67G = 24[402]A has depth one at 401",
      dep(G2, 2) == 5 && dep(G3, 3) == 2 && dep(X401, 401) == 1 && 67*144 == 24*402);
  my(p1 = 1152921504606848023, h1 = 128102389311343951, p2 = 2305843009213695023, h2 = 96076792050570626,
     E1 = ellinit([0, BB], p1), E2 = ellinit([0, BB], p2), X = [1854888895136651493, 849058652658234657],
     Y = [407179467614913079, 972498897973659296], Z = [132687154561890247, 1430754879010569133], Gp);
  Gp = ellmul(E2, Mod(A, p2), 144);
  my(Xm = Mod(X, p2), Ym = Mod(Y, p2), Zm = Mod(Z, p2), Rm = Mod(Rp, p2));
  chk("second sieve prime: X, Y, Z on the curve, nonflex; packet trace vanishes; X + Y has order 3",
      ellisoncurve(E2, Xm) && ellisoncurve(E2, Ym) && ellisoncurve(E2, Zm) && Xm[1] != 0 && Ym[1] != 0 && Zm[1] != 0
      && Xm[2]*Ym[2] + Xm[2]*Zm[2] + Ym[2]*Zm[2] + 17 == 0 && ellorder(E2, elladd(E2, Xm, Ym)) == 3);
  chk("second sieve prime: ord(144A) = h2/2, and X, Y + R', Z - R' are killed by h2/2 (the group is cyclic, so they lie in <144A>)",
      ellorder(E2, Gp) == h2/2 && #ellgroup(E2) == 1 && ellmul(E2, Xm, h2/2) == [0] && ellmul(E2, elladd(E2, Ym, Rm), h2/2) == [0]
      && ellmul(E2, elladd(E2, Zm, ellneg(E2, Rm)), h2/2) == [0]);
  chk("first sieve prime: 144A still has the odd order h1; h1, h2/2, 67*401 pairwise coprime and prime to 6",
      ellorder(E1, ellmul(E1, Mod(A, p1), 144)) == h1 && h1 % 2 && (h2/2) % 2 && gcd(h1, h2/2) == 1 && gcd(h1*(h2/2), 67*401) == 1
      && gcd(h1*(h2/2)*67*401, 6) == 1);
}
print("== (C) section 3 counterpart: an exact 5:1 grid on y^2 = x^3 + 17 over Q_3 with R0 = T2 + C*, z(C*) = 9");
{
  my(prec = 300, O0 = O(3^prec), E = ellinit([0, BB + O0]), T2 = [sqrtn(-BB + O0, 3), 0*O0], Cs = formalpt(9 + O0), R0, res, rec);
  R0 = elladd(E, T2, Cs);
  chk("T2 = (cbrt(-17), 0) exists over Q_3 and [4]R0 lies in E_2", ellisoncurve(E, T2) && dep(ellmul(E, R0, 4), 3) >= 2);
  res = certificate(3, 5, 1, R0, 2, 3^3, 3^4, prec, 11592);
  rec = reconstruct(res[5], 3, prec);
  print("   z(C0) mod 3^9 = ", lift(Mod(truncate(res[1]), 3^9)), "; reconstruction ", rec[1..5]);
  chk("the 5:1 root agrees with the author's 11592 mod 3^9; traces zero; nine distinct cubes with matching forward marks",
      lift(Mod(truncate(res[1]), 3^9)) == 11592 && vecmin(apply(x -> x[1], res[3])) == 1 && rec[1] && rec[2] && rec[3] && rec[4]);
}
print(if(ok_all, "ALL PASS", "SOME CHECK FAILED"));
