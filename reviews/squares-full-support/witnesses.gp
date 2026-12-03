\\ Referee check of the two denominator witnesses of squares/full-support, section 1 (claim iii).
\\ Part 1: the residue witnesses, verified directly over F_p with PARI's own group law (orders,
\\         halves found from the 2-division quartic, not from the cell-root formula).
\\ Part 2: an explicit p-adic point on the local curve {2P_- + aP_0 + bP_+ = O, X_- + X_+ = 2X_0}
\\         on E_1 lifting each witness, with all nine cells nonzero p-adic squares, exact relation
\\         to the working precision, and both odd division denominators of valuation exactly one.
default(parisize, "64M");
default(nbthreads, 1);

E1 = ellinit([0,0,0,-1,0]);

\\ ---------------------------------------------------------------- Part 1
residue_check(p, ords, P) = {
  my(E = ellinit([0,0,0,-1,0], p), pts = vector(3, i, [Mod(P[i][1],p), Mod(P[i][2],p)]));
  if(!isprime(p), error("p not prime"));
  for(i = 1, 3, if(!ellisoncurve(E, pts[i]), error("point not on the curve")));
  if(pts[1][1] + pts[3][1] != 2*pts[2][1], error("abscissae not in progression"));
  if(#Set([lift(pts[1][1]), lift(pts[2][1]), lift(pts[3][1])]) != 3, error("abscissae not distinct"));
  for(i = 1, 3, if(ellorder(E, pts[i]) != ords[i], error("wrong order")));
  \\ halves: roots of phi_2(x) - x_P psi_2(x)^2 = (x^2+1)^2 - 4 x_P (x^3 - x)
  for(i = 1, 3,
    my(xP = lift(pts[i][1]), r = polrootsmod((x^2+1)^2 - 4*xP*(x^3-x), p), ok = 0);
    for(k = 1, #r,
      my(xh = r[k], f = xh^3 - xh);
      if(issquare(f), my(yh = sqrt(f)); if(ellmul(E, [xh, yh], 2) == pts[i] || ellmul(E, [xh, -yh], 2) == pts[i], ok = 1)));
    if(!ok, error("not a double")));
  \\ all nine cells x, x-1, x+1 are squares (zero allowed) -- equivalent to being doubles here
  for(i = 1, 3, for(j = -1, 1, if(!issquare(pts[i][1] + j), error("cell not a square"))));
  \\ the two odd rows: division polynomial vanishes, simply, off the branch values
  for(i = 2, 3,
    my(psi = elldivpol(E1, ords[i]), xi = pts[i][1]);
    if(subst(psi, x, xi) != 0 || subst(psi', x, xi) == 0, error("not a simple zero of psi"));
    if(xi == 0 || xi == 1 || xi == -1, error("branch value")));
  print("residue witness ", ords, " at p = ", p, ": on E_1, progression, exact orders ", ords,
        ", three doubles, nine square cells, simple zeros of psi_", ords[2], " and psi_", ords[3]);
}

\\ ---------------------------------------------------------------- Part 2
padic_sqrt_near(f, r, p) = {          \\ the square root of f congruent to r mod p (r a unit)
  my(s = sqrt(f)); if(Mod(lift(s) - r, p) == 0, s, -s);
}

tpar(Q) = if(Q == [0], 0, -Q[1]/Q[2]);

\\ formal parameter of 2P_- + aP_0 + bP_+ when X_0 = xi0 + z and X_+ = 2X_0 - X_-
relation_t(z, xi0, Pm, a, b, P, p) = {
  my(X0 = xi0 + z, Xp = 2*X0 - Pm[1]);
  my(P0 = [X0, padic_sqrt_near(X0^3 - X0, P[2][2], p)], Pp = [Xp, padic_sqrt_near(Xp^3 - Xp, P[3][2], p)]);
  [tpar(elladd(E1, elladd(E1, ellmul(E1, Pm, 2), ellmul(E1, P0, a)), ellmul(E1, Pp, b))), P0, Pp];
}

arc_point(p, ords, P, N, wres) = {
  my(a = ords[2], b = ords[3], O1 = O(p^N));
  my(r0 = polrootspadic(elldivpol(E1, a), p, N), rp = polrootspadic(elldivpol(E1, b), p, N));
  my(xi0 = 0, xip = 0);
  for(k = 1, #r0, if(Mod(truncate(r0[k]) - P[2][1], p) == 0, xi0 = r0[k]));
  for(k = 1, #rp, if(Mod(truncate(rp[k]) - P[3][1], p) == 0, xip = rp[k]));
  if(xi0 == 0 || xip == 0, error("torsion abscissa not lifted"));
  \\ the order-two row: P_- = T + C, C = (w^-2, w^-3 sqrt(1 - w^4)) in the formal group, v(w) = 1
  my(e = centerlift(Mod(P[1][1], p)));
  if(abs(e) != 1, error("order-two row not at a finite 2-torsion point with nonzero abscissa"));
  my(w = wres*p + O1, C = [w^-2, w^-3*padic_sqrt_near(1 - w^4, 1, p)]);
  my(Pm = elladd(E1, [e + O1, 0], C));
  \\ secant iteration in z = X_0 - xi_0 on the residue disc
  my(z0 = O1, z1 = p + O1, f0 = relation_t(z0, xi0, Pm, a, b, P, p)[1], f1 = relation_t(z1, xi0, Pm, a, b, P, p)[1], it = 0);
  while(valuation(f1, p) < N - 6 && it < 60,
    my(z2 = z1 - f1*(z1 - z0)/(f1 - f0)); z0 = z1; f0 = f1; z1 = z2; f1 = relation_t(z1, xi0, Pm, a, b, P, p)[1]; it++);
  my(res = relation_t(z1, xi0, Pm, a, b, P, p), P0 = res[2], Pp = res[3], pts = [Pm, P0, Pp]);
  my(rel = elladd(E1, elladd(E1, ellmul(E1, Pm, 2), ellmul(E1, P0, a)), ellmul(E1, Pp, b)));
  \\ checks
  if(valuation(Pm[1] + Pp[1] - 2*P0[1], p) < N - 8, error("progression lost"));
  for(i = 1, 3, for(j = -1, 1,
    my(c = pts[i][1] + j);
    if(c == 0 || !issquare(c), error(Str("cell not a nonzero p-adic square: row ", i, " col ", j)))));
  my(vrel = if(rel == [0], N, -valuation(rel[1], p)/2));
  my(v_a = valuation(subst(elldivpol(E1, a), x, P0[1]), p), v_b = valuation(subst(elldivpol(E1, b), x, Pp[1]), p));
  my(d2 = -valuation(ellmul(E1, Pm, 2)[1], p)/2, da = -valuation(ellmul(E1, P0, a)[1], p)/2,
     db = -valuation(ellmul(E1, Pp, b)[1], p)/2);
  print("  p-adic point (w = ", wres, "*p, precision p^", N, ", ", it, " secant steps): relation depth >= ", vrel,
        "; residues of X_i: ", [lift(Mod(truncate(pts[1][1]), p)), lift(Mod(truncate(pts[2][1]), p)), lift(Mod(truncate(pts[3][1]), p))]);
  print("    v_p(psi_", a, "(X_0)) = ", v_a, ", v_p(psi_", b, "(X_+)) = ", v_b,
        "; formal depths of [2]P_-, [", a, "]P_0, [", b, "]P_+ = ", [d2, da, db],
        "; v_p of the three left cells = ", vector(3, j, valuation(Pm[1] + j - 2, p)));
  [v_a, v_b];
}

{
W = [[7321, [2,3,5], [[7320,0],[571,325],[1143,2400]]],
     [521041, [2,5,3], [[1,0],[23842,251376],[47683,115727]]]];
for(k = 1, #W, residue_check(W[k][1], W[k][2], W[k][3]));
for(k = 1, #W,
  print("p-adic lifts for ", W[k][2], " at p = ", W[k][1], ":");
  my(count = 0);
  for(wres = 1, 5, my(v = arc_point(W[k][1], W[k][2], W[k][3], 40, wres)); if(v == [1,1], count++));
  print("  lifts with both odd denominators of valuation exactly one: ", count, " of 5"));
}
quit
