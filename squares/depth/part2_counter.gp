\\ The referee's counter-family to the unrestricted common-divisor hypothesis (squares/depth/PART2.md, section 1).
\\
\\ On E_6: y^2 = x^3 - 36 x over Q(t), with F = (t^2+8)(t^2+2)(t^2-4):
\\      R_1 = (t^2 + 2, sqrt F),      R_2 = (-2 - 16/t^2, 8 sqrt F / t^3)
\\ are points of the quadratic twist by F.  For t = a/b with a^2 + 8 b^2 = u^2 and a^2 + 2 b^2 = 3 v^2,
\\ F = 3 u^2 v^2 (a^2 - 4 b^2)/b^6, so the twist is E_n with n = sf(2 (a^2 - 4 b^2)), and at every good
\\ prime of u v both R_1 and R_2 reduce to points of order two: the doubles U_i = 2 R_i have a common
\\ denominator of size about |u v|.
\\
\\ For each member found the script prints log H(t), log n, hhat(U_1) + hhat(U_2), log g_n(U_1, U_2),
\\ the height regulator of (U_1, U_2), and the defect  log g - eps (hhat + hhat) - kappa log n  for
\\ (eps, kappa) = (1/160, 1/2) and (1/160, 0.99).  It then tests the board conditions:
\\   B1  U_1, U_2 as two marks: is any of the three completions of the abscissae to a progression
\\       the abscissa of a rational point (then of a rational double) of E_n ?
\\   B2  U_1, +-U_2 as the two aligned differences: all rational P with
\\       x(P + U_1) + x(P +- U_2) = 2 x(P)  (exact eliminant of degree 10, rational roots), and whether
\\       P, P + U_1, P +- U_2 are rational doubles.
\\
\\
\\ The scale-invariant abscissa xi = x/n on E_n (= x/D on E_D, D = n k^2) separates the family from boards
\\ at the prime 2.  Family: a, b are odd and
\\     |xi(U_1)| = (t^4 + 4 t^2 + 40)^2 / (24 |F|),     |xi(U_2)| = (5 t^4 + 8 t^2 + 32)^2 / (24 t^2 |F|),
\\ so v_2(xi(U_i)) = -3.  Board (8 | D, 8 | S, odd roots): every difference T = +-P_(+-) - P_0 has
\\ v_2(x(T)) in {-2, 2 - 2 v_2(S)}, and v_2(x([M]P_i)) = -2 v_2(M) for even M, so v_2(xi) <= -5 for
\\ every pair used in Theorem C.  Part 2 checks the board side on boards over Z_2.
\\
\\ Run from the repository root:   gp -q squares/depth/part2_counter.gp < /dev/null

default(parisizemax, 3000000000);
default(realprecision, 38);
nfail = 0;
fail(msg) = { nfail++; print("FAIL ", msg); };

strip(g, m) = { my(d); while((d = gcd(g, m)) > 1, g \= d); g };
isdouble(x, n) = issquare(x) && issquare(x - n) && issquare(x + n);

\\ rational P on E_n with x(P + A) + x(P + B) = 2 x(P)
progression_points(E, n, A, B) =
{
  my(x = 'x, xa = A[1], ya = A[2], xb = B[1], yb = B[2], f = x^3 - n^2*x);
  my(L = (x + xa)*(x*xa - n^2)*(x - xb)^2 + (x + xb)*(x*xb - n^2)*(x - xa)^2 - 2*x*(x - xa)^2*(x - xb)^2);
  my(R = 2*(ya*(x - xb)^2 + yb*(x - xa)^2), pol = L^2 - f*R^2, out = List());
  pol = pol * denominator(content(pol));
  my(rts = nfroots(, pol));
  for(i = 1, #rts,
    my(x0 = rts[i], r = subst(R, x, x0), l = subst(L, x, x0));
    if(x0 == xa || x0 == xb, next);
    if(r == 0, if(l == 0 && issquare(subst(f, x, x0)), listput(out, [x0, sqrtint(numerator(subst(f, x, x0)))/sqrtint(denominator(subst(f, x, x0)))])); next);
    my(P = [x0, l/r]);
    if(ellisoncurve(E, P), listput(out, P)));
  [Vec(out), poldegree(pol)]
};

\\ all rational P with P, P + A, P + B finite and x(P + A) + x(P + B) = 2 x(P); [number, number with three doubles, degree]
aligned(E, n, A, B) =
{
  my(r = progression_points(E, n, A, B), L = concat(r[1], [A, B]), sols = 0, boards = 0);
  for(i = 1, #L, my(P = L[i], Pa = elladd(E, P, A), Pb = elladd(E, P, B));
    if(Pa == [0] || Pb == [0], next);
    if(Pa[1] + Pb[1] != 2*P[1], if(i <= #r[1], fail("progression solver")); next);
    sols++;
    if(isdouble(P[1], n) && isdouble(Pa[1], n) && isdouble(Pb[1], n), boards++));
  [sols, boards, r[2]]
};

member(a, b) =
{
  my(t = a/b, F = (t^2 + 8)*(t^2 + 2)*(t^2 - 4), u, v);
  if(!issquare(a^2 + 8*b^2, &u) || !issquare((a^2 + 2*b^2)/3, &v), fail("not on the curve"); return);
  \\ twist: (F x, F^2 y') on y^2 = x^3 - (6F)^2 x, then scale to n squarefree
  my(n = core(numerator(6*F)*denominator(6*F)), k2 = 6*F/n, k);
  if(n < 0, n = -n; k2 = -k2);
  if(!issquare(abs(k2), &k), fail("twist scaling"); return);
  if(n != core(abs(2*(a^2 - 4*b^2))), fail("n is not sf(2(a^2-4b^2))"));
  my(E = ellinit([-n^2, 0]), x1 = t^2 + 2, x2 = -2 - 16/t^2, R1, R2);
  \\ (x, sqrt F) on E_6 gives (F x, .) on y^2 = x^3 - (6F)^2 x, also for F < 0, and then (F x/k^2, .) on E_n
  my(X1 = F*x1/k^2, X2 = F*x2/k^2);
  my(f1 = X1^3 - n^2*X1, f2 = X2^3 - n^2*X2, Y1, Y2);
  if(!issquare(f1, &Y1) || !issquare(f2, &Y2), fail(Str("sections are not rational points on E_n, t=", t)); return);
  R1 = [X1, Y1]; R2 = [X2, Y2];
  my(U1 = ellmul(E, R1, 2), U2 = ellmul(E, R2, 2));
  my(B1 = sqrtint(denominator(U1[1])), B2 = sqrtint(denominator(U2[1])), g = strip(gcd(B1, B2), 2*n));
  my(h1 = ellheight(E, U1)/2, h2 = ellheight(E, U2)/2, reg = matdet(ellheightmatrix(E, [U1, U2])/2));
  my(Ht = log(max(abs(a), abs(b))), lg = log(g), ln = log(n));
  if(g % strip(abs(u*v), 6*n*b) != 0, fail("u v does not divide the common denominator"));
  print("t = ", a, "/", b, "   log H(t) = ", precision(Ht, 9), "   n = ", n, "   log n = ", precision(ln, 9));
  print("   hhat(U1) + hhat(U2) = ", precision(h1 + h2, 9), "   log g = ", precision(lg, 9), "   log|uv| = ", precision(log(abs(u*v)), 9),
        "   regulator = ", precision(reg, 9));
  print("   log g / (hhat+hhat) = ", precision(lg/(h1 + h2), 6), "   log g / log n = ", precision(lg/ln, 6),
        "   defect(1/160, 1/2) = ", precision(lg - (h1 + h2)/160 - ln/2, 9), "   defect(1/160, 0.99) = ", precision(lg - (h1 + h2)/160 - 0.99*ln, 9));
  if(reg < 1e-10, print("   dependent pair (rank one): not a member of the counter-family"); return);
  \\ ---- the 2-adic invariant
  if(a % 2 == 0 || b % 2 == 0, fail("a, b not both odd"));
  if(abs(U1[1]/n) != (t^4 + 4*t^2 + 40)^2/(24*abs(F)) || abs(U2[1]/n) != (5*t^4 + 8*t^2 + 32)^2/(24*t^2*abs(F)), fail("closed form of xi(U_i)"));
  if(valuation(U1[1]/n, 2) != -3 || valuation(U2[1]/n, 2) != -3, fail("v_2(xi(U_i)) is not -3"));
  print("   v_2(x(U_1)/n) = ", valuation(U1[1]/n, 2), "   v_2(x(U_2)/n) = ", valuation(U2[1]/n, 2), "   (a board pair has at most -5)");
  \\ ---- B1: third mark completing U_1, U_2 to a progression of abscissae
  my(cand = [2*U1[1] - U2[1], 2*U2[1] - U1[1], (U1[1] + U2[1])/2], onc = 0, dbl = 0);
  for(i = 1, 3, my(x3 = cand[i]);
    if(issquare(x3^3 - n^2*x3), onc++; if(isdouble(x3, n), dbl++)));
  \\ ---- B2: U_1, +-U_2 as aligned differences; for the smaller members also the doubled pair
  my(sols = 0, boards = 0, deg = 0, sols2 = -1, boards2 = 0);
  forstep(e = 1, -1, -2, my(r = aligned(E, n, U1, [U2[1], e*U2[2]])); sols += r[1]; boards += r[2]; deg = r[3]);
  if(Ht < 15,
    my(V1 = ellmul(E, U1, 2), V2 = ellmul(E, U2, 2)); sols2 = 0;
    forstep(e = 1, -1, -2, my(r = aligned(E, n, V1, [V2[1], e*V2[2]])); sols2 += r[1]; boards2 += r[2]));
  print("   B1: completions that are abscissae of rational points: ", onc, " (doubles: ", dbl, ")",
        "    B2: rational P with x(P+U1) + x(P+-U2) = 2x(P) (eliminant degree ", deg, "): ", sols, ", of which three doubles: ", boards,
        if(sols2 >= 0, Str(";  the same for (2U1, 2U2): ", sols2, ", three doubles: ", boards2), ""));
  if(dbl || boards || boards2, print("   *** a board-like configuration occurs ***"));
  [lg, h1 + h2, ln]
};

\\ ---- boards over Z_2: m = 1 mod 8, 8 | D, 8 | S (all nine cells are then 2-adic squares)
padd(P, Q, D2) =
{
  my(dx, l, x3);
  if(#P == 1, return(Q)); if(#Q == 1, return(P));
  dx = P[1] - Q[1];
  if(dx == 0, if(P[2] + Q[2] == 0, return([0])); l = (3*P[1]^2 - D2)/(2*P[2]), l = (P[2] - Q[2])/dx);
  x3 = l^2 - P[1] - Q[1];
  [x3, l*(P[1] - x3) - P[2]]
};
pneg(P) = if(#P == 1, P, [P[1], -P[2]]);
pmul(P, k, D2) = { my(R = [0], Q = P); while(k, if(k % 2, R = padd(R, Q, D2)); Q = padd(Q, Q, D2); k \= 2); R };
dyadic_boards() =
{
  my(PREC = 120, cnt = 0, diffs = 0, mults = 0);
  for(vd = 3, 5, for(vs = 3, 6, forstep(du = 1, 7, 2, forstep(su = 1, 5, 2, forstep(m0 = 1, 33, 8,
    my(D = du*2^vd, S = su*2^vs, D2 = D^2, P = vector(3));
    for(i = 1, 3, my(x = m0 + (i - 2)*S + O(2^PREC)); P[i] = [x, sqrt(x*(x^2 - D2))]);
    cnt++;
    \\ the four differences +-P_(+-) - P_0
    forstep(i = 1, 3, 2, forstep(e = 1, -1, -2,
      my(T = padd(if(e == 1, P[i], pneg(P[i])), pneg(P[2]), D2), w = valuation(T[1], 2));
      diffs++;
      if(w != -2 && w != 2 - 2*vs, fail(Str("dyadic difference: v_2(x(T)) = ", w, " at ", [m0, D, S])));
      if(w - vd > -5, fail("dyadic difference: v_2(xi) > -5"))));
    \\ even multiples of a mark
    for(i = 1, 3, forstep(M = 2, 12, 2,
      my(R = pmul(P[i], M, D2));
      mults++;
      if(valuation(R[1], 2) != -2*valuation(M, 2), fail(Str("dyadic multiple: M = ", M, " at ", [m0, D, S]))))))))));
  print("boards over Z_2: ", cnt, ";  ", diffs, " differences with v_2(x(T)) in {-2, 2 - 2 v_2(S)};  ", mults,
        " even multiples with v_2(x([M]P_i)) = -2 v_2(M);  hence v_2(xi) <= -5 for every pair used in Theorem C");
};

{
  \\ members: t with 3 t^2 = X([k]G), G = (3, 27) on Y^2 = X (X + 24)(X + 6), k odd  (then X = 3 a^2/b^2,
  \\ X + 6 = 9 v^2/b^2, X + 24 = 3 u^2/b^2)
  my(Ep = ellinit([0, 30, 0, 144, 0]), G = [3, 27], cnt = 0, rows = List());
  if(!ellisoncurve(Ep, G) || ellorder(Ep, G) != 0, fail("generator"));
  forstep(k = 1, 9, 2,
    my(Q = ellmul(Ep, G, k), tt);
    if(!issquare(Q[1]/3, &tt), fail(Str("X([", k, "]G)/3 is not a square")); next);
    my(a = numerator(tt), b = denominator(tt));
    print("k = ", k, ":");
    my(r = member(a, b));
    if(type(r) == "t_VEC", cnt++; listput(rows, r)));
  print("independent members: ", cnt);
  \\ the trend that refutes G(kappa): log g against eps (hhat + hhat) + kappa log n along the family
  for(i = 1, #rows, my(r = rows[i]);
    print("   log g = ", precision(r[1], 6), "   (hhat+hhat)/4 = ", precision(r[2]/4, 6), "   log n = ", precision(r[3], 6),
          "   log g / log n = ", precision(r[1]/r[3], 5)));
  dyadic_boards();
  print("failures: ", nfail);
  if(nfail, quit(1));
}
quit
