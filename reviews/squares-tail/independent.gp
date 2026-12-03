/* Referee's independent checks for squares/tail/REPORT.md (claims (i)-(v)).
   Written from the definitions; shares no code with tail_check.gp.
   - x([q]P) on y^2 = x^3 - x from the classical division-polynomial recursion
     (not ellxn, not chords); validated against PARI's group law over a finite
     field and against composition R_9 = R_3 o R_3, R_15 = R_3 o R_5.
   - genus by Kani-Rosen: the genus of a (Z/2)^5 cover of P^1 is the sum of the
     genera of its 31 quadratic subcovers; each subcover genus is counted from a
     generic square-free (Yun) decomposition of the actual radicands, so the count
     does not assume the distinctness argument it is meant to test.
   - the special-point step of the squarefreeness proof, evaluated exactly.
   - jets used in the automorphism argument; the middle-square quotient; the
     Pell boundary in Q(sqrt 2); the two real gaps on a grid and on genuine
     integral six-square configurations. */
default(parisizemax, 1200000000);
default(realprecision, 80);
FF = x^3 - x;

/* psi_n = c_n(x) * y^(n even), reduced with y^2 = FF.  cc[n+1] = c_n. */
divpol(n) = {
  my(c = vector(max(n+3, 6)));
  c[1] = 0; c[2] = 1; c[3] = 2;
  c[4] = 3*x^4 - 6*x^2 - 1;
  c[5] = 4*(x^6 - 5*x^4 - 5*x^2 + 1);
  for(k = 5, n + 2,
    my(m = k\2);
    if(k % 2,
      if(m % 2 == 0,
        c[k+1] = c[m+3]*c[m+1]^3*FF^2 - c[m]*c[m+2]^3,
        c[k+1] = c[m+3]*c[m+1]^3 - c[m]*c[m+2]^3*FF^2),
      c[k+1] = c[m+1]*(c[m+3]*c[m]^2 - c[m-1]*c[m+2]^2)/2));
  c
};
/* x([q]P) = x - psi_{q-1} psi_{q+1} / psi_q^2 for odd q: returns [N, B] */
mulx(q) = {
  my(c = divpol(q+1), B = c[q+1]^2, N = x*B - c[q]*c[q+2]*FF);
  my(g = gcd(N, B)); [N/g, B/g]
};

ok = 1; nblk = 0;
fail(s) = {ok = 0; print("FAIL: ", s)};

/* group-law validation over F_l */
{
  my(l = 1000003, E = ellinit([-1, 0], l));
  forstep(q = 3, 15, 2,
    my(NB = mulx(q), R = NB[1]/NB[2]);
    for(t = 1, 5,
      my(P = random(E), Q = ellmul(E, P, q));
      if(Q == [0] || subst(NB[2], x, P[1]) == 0, next);
      if(subst(R, x, P[1]) != Q[1], fail(Str("group law q=", q)))));
  my(R3 = mulx(3), R5 = mulx(5), R9 = mulx(9), R15 = mulx(15));
  my(r3 = R3[1]/R3[2], r5 = R5[1]/R5[2]);
  if(subst(r3, x, r3) != R9[1]/R9[2], fail("R9 = R3 o R3"));
  if(subst(r3, x, r5) != R15[1]/R15[2] || subst(r5, x, r3) != R15[1]/R15[2], fail("R15 composition"));
  print("division recursion = group law over F_1000003 (q = 3..15) and composition checks: ", ok);
  nblk++;
}

/* Yun square-free decomposition: number of distinct roots of odd multiplicity */
oddroots(p) = {
  my(s = 0, a, b, c, d, i = 1);
  if(poldegree(p) <= 0, return(0));
  a = gcd(p, p'); b = p/a; c = p'/a; d = c - b';
  while(poldegree(b) > 0,
    a = gcd(b, d); if(i % 2, s += poldegree(a));
    b = b/a; c = d/a; d = c - b'; i++);
  s
};
oddplaces(f, v) = {   /* places of P^1_v where the rational function f has odd order */
  my(a = numerator(f), b = denominator(f));
  oddroots(a) + oddroots(b) + ((poldegree(a, v) - poldegree(b, v)) % 2 != 0)
};
/* genus of the (Z/2)^n cover defined by radicands rad[], by Kani-Rosen */
krgenus(rad, v) = {
  my(n = #rad, g = 0, gs = List());
  for(S = 1, 2^n - 1,
    my(f = 1, o);
    for(i = 1, n, if(bittest(S, i-1), f *= rad[i]));
    o = oddplaces(f, v);
    if(o == 0, return([-1, "square class relation"]));
    g += o/2 - 1; listput(gs, o/2 - 1));
  [g, Vec(gs)]
};

print("\n[q, deg P_j, squarefree & disjoint, branch places, Kani-Rosen genus (x-line), 24q^2-31]");
{
  forstep(q = 3, 15, 2,
    my(NB = mulx(q), N = NB[1], B = NB[2], R = N/B, r = q^2, Pj = vector(3), good = 1, br, kr);
    if(poldegree(N) != r || pollead(N) != 1 || poldegree(B) != r - 1 || pollead(B) != r, fail("degrees"));
    for(j = -1, 1,
      my(num = (2*x + j)*B - N, P);
      if(subst(num, x, -j) != 0, fail("x = -j not a root"));
      P = num/(x + j); Pj[j+2] = P;
      if(poldegree(P) != r - 1 || pollead(P) != 2*r - 1, good = 0);
      if(poldegree(gcd(P, P')) > 0, good = 0);
      if(poldegree(gcd(P, x^3 - x)) > 0 || poldegree(gcd(P, B)) > 0, good = 0));
    for(a = 1, 3, for(b = a + 1, 3, if(poldegree(gcd(Pj[a], Pj[b])) > 0, good = 0)));
    br = sum(j = 1, 3, poldegree(Pj[j])) + 3;
    kr = if(q <= 15, krgenus([(x-1)/x, (x+1)/x, (2*x-1-R)/x, (2*x-R)/x, (2*x+1-R)/x], x)[1], "skipped");
    if(!good || br != 3*r || (q <= 15 && kr != 24*r - 31), fail(Str("claim (i) at q=", q)));
    print([q, r - 1, good, br, kr, 24*r - 31]));
  nblk++;
}

/* the same curve as PART2 (12) for (a,b) = (1,q), adjacent rows, over the t-line */
print("\n[q, genus over the t-line from (12) by Kani-Rosen, the seven quadratic subcover genera]");
{
  forstep(q = 3, 5, 2,
    my(NB = mulx(q), R = NB[1]/NB[2], d = 4*t*(1 - t^2)/(1 + t^2)^2, Z, res);
    Z = 2 - d*subst(R, x, 1/d);
    res = krgenus([Z - d, Z, Z + d], t);
    if(res[1] != 24*q^2 - 31, fail("t-line genus"));
    /* every intermediate cover of degree h over t has genus >= 1 + h(q^2-2) */
    my(gs = res[2], sub2 = vector(7, S, gs[S]), sub4 = List());
    /* degree-4 intermediate covers: character groups {0,S1,S2,S1+S2} */
    for(S1 = 1, 7, for(S2 = S1 + 1, 7, my(S3 = bitxor(S1, S2)); if(S3 > S2, listput(sub4, gs[S1] + gs[S2] + gs[S3]))));
    if(vecmin(sub2) < 1 + 2*(q^2 - 2) || vecmin(Vec(sub4)) < 1 + 4*(q^2 - 2), fail("intermediate genus bound"));
    print([q, res[1], res[2], "min deg-4 intermediate genus", vecmin(Vec(sub4)), ">=", 1 + 4*(q^2 - 2)]));
  nblk++;
}

/* the key step of the squarefreeness proof, exactly, for q with one or several prime factors */
print("\n[q, j, special abscissa x*, F_j(x*) != 0, residue test at every odd p | q]");
{
  foreach([3, 5, 9, 15, 21, 25, 27], q,
    my(NB = mulx(q), N = NB[1], B = NB[2], R = N/B, r = q^2, dR = deriv(R));
    if(q <= 15 && dR^2*(x^3 - x) != r*(R^3 - R), fail("invariant differential identity"));
    foreach([-1, 1], j,
      my(xs = j*(1 + r)/(1 - 2*r), Fv = 2*xs + j - subst(R, x, xs), res = 1);
      foreach(factor(q)[,1], p, if(p > 2,
        if(valuation(subst(R, x, xs) - j, p) <= 0 || valuation(2*xs, p) != 0, res = 0)));
      if(Fv == 0 || !res, fail(Str("special point q=", q, " j=", j)));
      print([q, j, xs, Fv != 0, res]));
    /* j = 0: x*^2 = s; R/x is a rational function of x^2 */
    my(s = (r - 2)/(4*r - 2), Gs, res = 1);
    my(Nx = N/x, Neven = substpol(Nx, x^2, y), Beven = substpol(B, x^2, y));
    Gs = subst(Neven, y, s)/subst(Beven, y, s);   /* = R(x*)/x* */
    foreach(factor(q)[,1], p, if(p > 2, if(valuation(Gs - 1, p) <= 0, res = 0)));
    if(Gs == 2 || !res, fail(Str("special point q=", q, " j=0")));
    print([q, 0, Str("x*^2 = ", s), Gs != 2, res]));
  nblk++;
}

/* modular certificate for larger odd q: P_j squarefree, pairwise coprime and off
   {0,1,-1} modulo a prime l not dividing q(2q^2-1) implies the same over Q */
print("\n[q, prime l, all P_j squarefree of full degree, pairwise coprime, off 0,+-1 mod l]");
{
  my(l = 1000003);
  forstep(q = 17, 41, 2,
    my(c = divpol(q + 1) * Mod(1, l), B = c[q+1]^2, N = x*B - c[q]*c[q+2]*FF, r = q^2, Pj = vector(3), good = 1);
    if((q*(2*r - 1)) % l == 0, error("bad prime"));
    for(j = -1, 1, my(P = ((2*x + j)*B - N)/(x + j)); Pj[j+2] = P;
      if(poldegree(P) != r - 1 || poldegree(gcd(P, P')) > 0 || poldegree(gcd(P, x^3 - x)) > 0, good = 0));
    for(a = 1, 3, for(b = a + 1, 3, if(poldegree(gcd(Pj[a], Pj[b])) > 0, good = 0)));
    if(!good, fail(Str("modular certificate q=", q)));
    print([q, l, good]));
  nblk++;
}

/* the coordinate u = (t-i)/(t+i): x(t) = (1+t^2)^2/(4t(1-t^2)) becomes 2u^2/(i(1-u^4)) */
{
  my(xt = (1 + t^2)^2/(4*t*(1 - t^2)), tu = I*(1 + u)/(1 - u));
  if(subst(xt, t, tu) != 2*u^2/(I*(1 - u^4)), fail("u-coordinate"));
  if(subst(xt, t, -1/t) != xt, fail("t -> -1/t over x"));
  print("\nu-coordinate formula for x checked");
  nblk++;
}

/* jets and the two evaluations behind the automorphism argument */
print("\n[q, beta ok, B-jet ok, u^4 coefficient of (1-u^4)^N0 P(x(u))/P(0) from the actual polynomial, = formula, P(1)/P(0) = 2^(N0/2), B(1)/B(0)]");
{
  forstep(q = 3, 15, 2,
    my(NB = mulx(q), N = NB[1], B = NB[2], R = N/B, r = q^2, N0 = 3*(r - 1), P, Pe, Qu, c4, form);
    P = prod(j = -1, 1, ((2*x + j)*B - N)/(x + j));
    if(subst(P, x, -x) != P, fail("P even"));
    Pe = substpol(P, x^2, y);                      /* P(x) = Pe(x^2) */
    /* x(u) = 2u^2/(i(1-u^4)), x^2 = -4u^4/(1-u^4)^2 */
    if(q <= 7,
      Qu = sum(k = 0, poldegree(Pe), polcoeff(Pe, k)*(-4*u^4)^k*(1 - u^4)^(N0 - 2*k));
      if(poldegree(Qu) != 4*N0 || poldegree(gcd(Qu, Qu')) > 0, fail("branch polynomial in u"));
      for(k = 0, poldegree(Qu), if(k % 4 && polcoeff(Qu, k), fail("not a polynomial in u^4")));
      c4 = polcoeff(Qu, 4)/polcoeff(Qu, 0),
      c4 = -N0 - 4*polcoeff(Pe, 1)/polcoeff(Pe, 0));
    form = 4*r*(r^2 - 1)/(5*(r - 2)) + (r - 1)*(2*r - 15);
    if(c4 != form || c4 <= 0, fail("rotation coefficient"));
    if(polcoeff(R + O(x^5), 3) != (r - r^3)/5, fail("beta"));
    if(polcoeff(B, 2)/polcoeff(B, 0) != r*(r - 1)/6, fail("B jet"));
    if(subst(P, x, 1)/subst(P, x, 0) != 2^(N0/2), fail("P(1)/P(0)"));
    if(subst(B, x, 1)/subst(B, x, 0) != 2^((r - 1)/2), fail("B(1)/B(0)"));
    print([q, 1, 1, c4, c4 == form, 1, Str("2^", (r - 1)/2)]));
  nblk++;
}

/* middle-square quotient and the Q(sqrt 2) descent */
print("\n[q, deg A = deg B, A(0), B(0), deg(2B^2-A^2), squarefree, genus, (q^2-5)/4, descent genus (deg/2 - 1)]");
{
  forstep(q = 3, 15, 2,
    my(NB = mulx(q), N = NB[1], c = divpol(q + 1)[q+1], r = q^2, phi, h = (r - 1)/2, A, Bt, M);
    if(!issquare(N/x, &phi), fail("R/x not a square"));
    if(pollead(phi) < 0, phi = -phi);
    if(c^2 != NB[2], fail("B = psi^2"));
    /* phi, c even of degree h in x; in T = 1/x^2 take x^-h * (.) */
    A = substpol(polrecip(phi), x^2, T); Bt = substpol(polrecip(c), x^2, T);
    A = A*sign(polcoeff(A, 0)); Bt = Bt*sign(polcoeff(Bt, 0));
    M = 2*Bt^2 - A^2;
    my(sf = poldegree(gcd(M, M')) == 0, gm = poldegree(M)/2 - 1);
    if(poldegree(A) != (r - 1)/4 || poldegree(Bt) != (r - 1)/4 || polcoeff(A, 0) != 1 || polcoeff(Bt, 0) != q
       || poldegree(M) != (r - 1)/2 || !sf || gm != (r - 5)/4, fail(Str("middle square q=", q)));
    if(q == 3,
      my(Ej = ellinit(ellfromeqn(y^2 - subst(M, T, x))));
      print("q = 3: middle-square quotient Y^2 = ", M, ", genus 1, j-invariant ", Ej.j, ", conductor ", ellglobalred(Ej)[1], "; the CM curve y^2 = x^3 - x has j = ", ellinit([-1,0]).j));
    print([q, poldegree(A), polcoeff(A, 0), polcoeff(Bt, 0), poldegree(M), sf, gm, (r - 5)/4, poldegree(A)/2 - 1]));
  nblk++;
}

/* Pell boundary: 2q^2-1 square <=> boundary fibre split; (1+q sqrt2)/(1+sqrt2) square in K */
print("\n[q, 2q^2-1 square, (1+q*sqrt2)/(1+sqrt2) square in Q(sqrt2)]");
{
  my(K = nfinit(w^2 - 2), pell = 0);
  for(q = 2, 6000, if(q % 2 == 0, next);
    my(sq = issquare(2*q^2 - 1), al = Mod((1 + q*w)*(w - 1), w^2 - 2), isK = #nfroots(K, x^2 - lift(al)) > 0);
    if(sq && !isK, fail(Str("Pell lift q=", q)));
    if(sq, pell++; print([q, sq, isK])));
  /* the converse is not claimed; record whether non-Pell q can also give a K-square */
  my(other = 0); for(q = 3, 301, if(q % 2 && !issquare(2*q^2 - 1),
    if(#nfroots(K, x^2 - lift(Mod((1 + q*w)*(w - 1), w^2 - 2))) > 0, other++)));
  print("odd non-Pell q <= 301 with a K-square boundary value: ", other);
  nblk++;
}

/* real gaps: R_q evaluated through the analytic parametrisation x = wp(z) */
Ereal = ellinit([-1, 0]);
Rnum(q, X) = ellztopoint(Ereal, q*ellpointtoz(Ereal, [X, sqrt(X^3 - X)]))[1];
gap1(q, d) = { my(Rv = Rnum(q, 1/d)); (sqrt(d*Rv + d) - sqrt(d*Rv - d)) - q*(sqrt(1 + d) - sqrt(1 - d)) };
gap2(q, k, d) = { my(Rv = Rnum(q, 1/d)); k*(sqrt(2 - d*Rv + d) - sqrt(2 - d*Rv - d)) - q*(sqrt(1 + d) - sqrt(1 - d)) };
print("\n[q, min and max of gap1/(q^5 d^3) over d in (0,1/(5q^2)] (claim: in (0, 1/10)), min/max eta/(q^2 d^2) (claim: in (1/6,1/3))]");
{
  /* analytic R agrees with the exact polynomial */
  my(NB = mulx(7), R7 = NB[1]/NB[2]);
  if(abs(subst(R7, x, 1001/3.) - Rnum(7, 1001/3.)) > 1e-50*abs(subst(R7, x, 1001/3.)), fail("analytic R"));
  foreach([3, 5, 7, 9, 15, 29, 169], q,
    my(lo = 1., hi = 0., elo = 1., ehi = 0., r = q^2);
    for(i = 0, 400, my(d = (1/(5*r))*(i == 0) + (i > 0)*(1/(5*r))*exp(-i/20.)*(1 + random(1.)/1000));
      if(d > 1/(5*r), d = 1/(5*r));
      my(g = gap1(q, d)/(q^5*d^3), eta = (d*Rnum(q, 1/d) - 1/r)/(r*d^2));
      lo = min(lo, g); hi = max(hi, g); elo = min(elo, eta); ehi = max(ehi, eta));
    if(lo <= 0 || hi >= 1/10 || elo <= 1/6 || ehi >= 1/3, fail(Str("real gap q=", q)));
    print([q, lo, hi, elo, ehi]));
  nblk++;
}
print("\n[Pell q, min and max of gap2/(q^3 d^3) over d in (0,1/(5q^2)] (claim: in (0, 1/6))]");
{
  foreach([[7, 5], [41, 29], [239, 169]], kq, my(k = kq[1], q = kq[2], r = q^2, lo = 1., hi = 0.);
    for(i = 0, 400, my(d = (1/(5*r))*exp(-i/20.)); my(g = gap2(q, k, d)/(q^3*d^3)); lo = min(lo, g); hi = max(hi, g));
    if(lo <= 0 || hi >= 1/6, fail("Pell gap"));
    print([q, lo, hi]));
  nblk++;
}

/* genuine integral six-square configurations (rows 0 and +; the reflected row is not
   needed by the first gap): t = a/b, d(t), multiplied row from the exact R_q */
print("\n[q, t, d*5q^2, minimal integral scale e (digits), integer gap I, 0 < I < e q^5 d^3/10, log10(e q^5 d^3)]");
{
  forstep(q = 3, 7, 2,
    my(NB = mulx(q), R = NB[1]/NB[2], r = q^2, cnt = 0);
    foreach([1/(25*r), 1/(30*r), 2/(61*r), 1/(41*r), 3/(200*r)], t,
      my(d = 4*t*(1 - t^2)/(1 + t^2)^2, X = 1/d, mid = d*subst(R, x, X), roots, e, I, sA, sB);
      if(d > 1/(5*r), next);
      roots = [1 - d, 1, 1 + d, mid - d, mid, mid + d];
      for(i = 1, 6, if(!issquare(roots[i]), fail(Str("six squares q=", q, " t=", t))));
      roots = apply(v -> sqrtint(numerator(v))/sqrtint(denominator(v)), roots);
      e = lcm(apply(denominator, roots));
      I = e*((roots[6] - roots[4]) - q*(roots[3] - roots[1]));
      if(denominator(I) != 1 || I <= 0 || I >= e*q^5*d^3/10, fail(Str("integral gap q=", q, " t=", t)));
      print([q, t, d*5*r*1., #digits(e), I, 1, log(e*q^5*d^3*1.)/log(10)])));
  nblk++;
}

print("\nALL ", if(ok && nblk == 12, "PASS", Str("FAILED (", nblk, " of 12 blocks completed)")));
quit;
