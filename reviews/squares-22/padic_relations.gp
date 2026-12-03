\\ Soundness test for the local predicates of squares/effective/sieve.py, part 1 (data).
\\ PARI/GP 2.17.  Run:  nice -n 19 gp -q -f reviews/squares-22/padic_relations.gp < /dev/null > reviews/squares-22/padic_relations.txt
\\
\\ For a prime p take a board over Z_p: m = 1 and integers d, s such that all nine cells 1 + i s + j d are
\\ p-adic squares.  The three marks P_i = (1 + i s, y_i) are then points of y^2 = x^3 - d^2 x over Q_p.
\\ All integer vectors (a, b, c), |.| <= 24, with
\\        a P_- + b P_0 + c P_+  in  Ehat(p^K)      (formal group of this Weierstrass model, level K)
\\ are listed.  A genuine relation satisfies this for every K, and every necessary condition used by the
\\ sieve at p is a consequence of this congruence once K is large enough (K is chosen per board below:
\\ level 1 for a reduced relation, level v_p(S)+1 for the first secant digit, more at 2 and 3).
\\ Part 2 (sieve_soundness.py) feeds each listed vector to the sieve's own predicate; a rejection would
\\ be a false exclusion.  The arithmetic here is plain chord-and-tangent addition over Q_p and shares
\\ nothing with the sieve.

default(parisizemax, 1500000000);
BOUND = 24;

padd(P, Q, D2) = {
  my(dx, sy, l, x3);
  if(#P == 1, return(Q)); if(#Q == 1, return(P));
  dx = P[1] - Q[1];
  if(dx == 0,
    sy = P[2] + Q[2];
    if(sy == 0, return([0]));
    l = (3*P[1]^2 - D2)/(2*P[2]),
    l = (P[2] - Q[2])/dx);
  x3 = l^2 - P[1] - Q[1];
  [x3, l*(P[1] - x3) - P[2]]
};
pneg(P) = if(#P == 1, P, [P[1], -P[2]]);

\\ returns 0 if (1, d, s) is not a p-adic board, else 1 + the number of vectors printed
relations(p, K, d, s, ty) = {
  my(PREC = if(p < 5, 400, if(p < 50, 120, 60)), D2 = d^2, P = vector(3), mult = vector(3), U, R, x, c, cnt = 0);
  if(d == 0 || s == 0 || d == s || d == -s || d == 2*s || s == 2*d || d == -2*s || s == -2*d, return(0));
  for(i = -1, 1, for(j = -1, 1,
    c = 1 + i*s + j*d;
    if(c == 0 || !issquare(c + O(p^PREC)), return(0))));
  for(i = 1, 3,
    x = 1 + (i-2)*s;
    P[i] = [x + O(p^PREC), sqrt(x*(x^2 - D2) + O(p^PREC))]);
  for(i = 1, 3,
    \\ binary method: at most six doublings per multiple, so little p-adic precision is lost
    mult[i] = vector(BOUND+1); mult[i][1] = [0]; mult[i][2] = P[i];
    for(n = 2, BOUND,
      mult[i][n+1] = padd(mult[i][n\2+1], mult[i][n\2+1], D2);
      if(n % 2, mult[i][n+1] = padd(mult[i][n+1], P[i], D2))));
  print("B ", p, " ", K, " ", d, " ", s, " ", ty);
  for(b = 0, BOUND, for(a = if(b == 0, 0, -BOUND), BOUND,
    U = padd(if(a >= 0, mult[1][a+1], pneg(mult[1][-a+1])), mult[2][b+1], D2);
    for(c = if(a == 0 && b == 0, 1, -BOUND), BOUND,
      R = padd(U, if(c >= 0, mult[3][c+1], pneg(mult[3][-c+1])), D2);
      \\ guard against loss of p-adic precision (an exact zero abscissa is a point of order two, not a loss)
      if(#R > 1 && R[1] != 0 && padicprec(R[1], p) - valuation(R[1], p) < 12, error("p-adic precision exhausted"));
      if(#R == 1 || valuation(R[1], p) <= -2*K,
        print("R ", a, " ", b, " ", c); cnt++))));
  cnt + 1
};

nzsq(x, p) = (x % p != 0) && issquare(Mod(x, p));

oddprime(p) = {
  my(offs = List(), n, w, dd, found);
  for(a = 1, p-1, if(nzsq(1+a, p) && nzsq(1-a, p), listput(offs, a)));
  \\ T1: generic residues, p divides neither step
  n = 0;
  for(u = 1, #offs, for(v = 1, #offs,
    if(n < 2 && nzsq(1+offs[u]+offs[v], p) && nzsq(1-offs[u]-offs[v], p)
             && nzsq(1+offs[u]-offs[v], p) && nzsq(1-offs[u]+offs[v], p),
      if(relations(p, 2, offs[u], offs[v], "generic"), n++))));
  \\ T2: p | S, p does not divide D, unit ordinate
  for(u = 1, min(2, #offs),
    relations(p, 2, offs[u], p, "pS");
    relations(p, 2, offs[u], 2*p, "pS");
    relations(p, 3, offs[u], p^2, "ppS"));
  \\ T3: p | D, p does not divide S, no vanishing middle
  for(u = 1, min(2, #offs),
    relations(p, 2, p, offs[u], "pD");
    relations(p, 2, p^2, offs[u], "ppD"));
  \\ T4: p | D and p | S
  relations(p, 2, p, 3*p, "pD-pS");
  relations(p, 2, 3*p, p, "pD-pS");
  relations(p, 2, p^2, p, "ppD-pS");
  relations(p, 3, p, p^2, "pD-ppS");
  relations(p, 3, p^2, 3*p^2, "ppD-ppS");
  if(nzsq(2, p),
    \\ T5: p | D and a middle vanishes: M_1 = 1 + s = p^2 w
    found = 0;
    for(w = 1, p-1, for(dd = 1, p-1,
      if(found < 2 && nzsq(w, p) && nzsq(w+dd, p) && nzsq(w-dd, p),
        if(relations(p, 2, p^2*dd, p^2*w - 1, "sing-good"), found++))));
    found = 0;
    for(w = 1, p-1,
      if(found < 2 && nzsq(w, p),
        if(relations(p, 2, p^3, p^2*w - 1, "sing-cusp"), found++)));
    if(p % 4 == 1,
      found = 0;
      for(w = 1, p-1, for(dd = 1, p-1,
        if(found < 2 && nzsq(w, p) && nzsq(dd, p),
          if(relations(p, 2, p^2*dd, p^4*w - 1, "sing-2tors"), found++)))));
    \\ T2b: p | S and the common reduction is a point of order two: 1 - d = p^2 w, s = p^2 s'
    found = 0;
    for(w = 1, p-1, for(dd = 1, p-1,
      if(found < 2 && nzsq(w, p) && nzsq(w+dd, p) && nzsq(w-dd, p),
        if(relations(p, 3, 1 - p^2*w, p^2*dd, "ppS-2tors"), found++)))));
};

{
  my(PL = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 67, 73, 83, 107]);
  \\ p = 2: m = 1, 8 | d, 8 | s.  The weights are read modulo 64 (level 6) and the secant congruence
  \\ for v_2(S) = sig lives at level 2 sig - 3; K = max(7, 2 sig - 2) covers both.
  for(sig = 3, 8, for(sp = 0, 1, for(dv = 3, 5,
    relations(2, max(7, 2*sig-2), 2^dv*(1 + 2*((sig + dv) % 2)), 2^sig*(1 + 2*sp), Str("dyadic-", dv, "-", sig)))));
  relations(2, 7, 24, 40, "dyadic-3-3");
  relations(2, 7, 56, 8, "dyadic-3-3");
  \\ p = 3: 3 | d, 3 | s; weights modulo 9, secant congruence at level at most v_3(S) + 2
  for(a = 1, 3, for(b = 1, 3,
    relations(3, max(3, b+2), 3^a, 2*3^b, Str("triadic-", a, "-", b));
    relations(3, max(3, b+2), 2*3^a, 3^b*5, Str("triadic-", a, "-", b))));
  for(t = 1, #PL, oddprime(PL[t]));
  print("END");
}
quit;
