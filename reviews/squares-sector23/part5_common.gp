\\ Review of squares/sector23/PART5.md, claim 1: the common primes of the two odd saturated
\\ evaluations, the comparison with the eight resultant primes of the full-support review, and a
\\ p-adic board on a local arc for every entry of the table.
\\ Polynomials from the referee's part 3 library (group law and polynomial square roots).
\\ Run from the repository root:  gp -fq reviews/squares-sector23/part5_common.gp < /dev/null
read("reviews/squares-sector23/part3_lib.gp");
default(parisizemax, 1000000000);
bad = 0;
ok(c, s) = if (!c, bad++; print("FAIL: ", s));
WW = vector(5); WW[3] = signedroots(3, 1); WW[5] = signedroots(5, 1);
\\ target "O": psi_n; target h: the monic At_{n,h}
form(n, tg) = if (tg === "O", WW[n][1], WW[n][tg + 3]);
EIGHT = Map(); mapput(EIGHT, 3, [13, 59, 349, 1021, 7321, 9349, 190979, 1310999]); mapput(EIGHT, 5, [37, 151, 479, 1021, 1789, 3433, 107339, 521041]);
\\ the table of PART5, section 1: profile (2,a,b), columns O, 0, 1, -1
TABLE = Map();
mapput(TABLE, 3, [[7321, 1310999], [], [517249, 521041], [517249, 521041]]);
mapput(TABLE, 5, [[521041], [517249], [7321, 1310999], [7321, 1310999]]);

\\ ---- p-adic boards -----------------------------------------------------------------------------
PREC = 14;
zpar(S) = if (#S < 2, 0, -S[1]/S[2]);
\\ square root in Q_p with prescribed residue of the unit part (valuation must be even)
psqrt(z, r) = my(s = sqrt(z)); if (r != 0 && (lift(s / (z.p)^valuation(s, z.p)) - r) % z.p != 0, s = -s); s;
\\ formal parameter of 2 P_- + ka P_0 + kb P_+ for the central abscissa uu (ka, kb signed coefficients)
gsum(uu, w, D, E, Pm, ka, kb, y0r, ypr) =
{
  my(vv = 2*uu - w, P0 = [D*uu, psqrt(D^3*(uu^3 - uu), y0r)], Pp = [D*vv, psqrt(D^3*(vv^3 - vv), ypr)]);
  zpar(elladd(E, elladd(E, ellmul(E, Pm, 2), ellmul(E, P0, ka)), ellmul(E, Pp, kb)));
}
\\ A board near the residue point: P_- = T_H + C with C of depth one; solve for u.
\\ n = [2,a,b]; fa, fb the two forms whose common zero is (u0, 2u0 - H). Returns [u, v, w, cells ok, relation depth].
arcboard(a, b, tg, H, p, u0, c) =
{
  my(o = 1 + O(p^PREC), v0 = (2*u0 - H) % p, chi, D, E, T, C, xC, Pm, w, y0r, ypr, best = 0);
  \\ the common quadratic character of the nonzero cells decides the class of D
  chi = 0;
  for (j = -1, 1, my(L = [H + j, u0 + j, v0 + j]); for (i = 1, 3, if (L[i] % p, my(k = kronecker(L[i], p)); if (chi == 0, chi = k); if (k != chi, error("characters")))));
  D = if (chi == 1, 1, my(t = 2); while (kronecker(t, p) == 1, t++); t);
  E = ellinit([-D^2, 0]);
  T = [H*D, 0];
  xC = (c^2 / p^2) * o;
  C = [xC, psqrt(xC^3 - D^2*xC, 0)];
  Pm = elladd(E, T, C);
  w = Pm[1] / D;
  y0r = lift(sqrt(Mod(D^3 * (u0^3 - u0), p))); ypr = lift(sqrt(Mod(D^3 * (v0^3 - v0), p)));
  forstep (e0 = 1, -1, -2, forstep (ep = 1, -1, -2,
    \\ solvable when the derivative a e0/(2 y0) + b ep / y+ is a unit
    if ((a*e0*ypr + 2*b*ep*y0r) % p == 0, next);
    my(u, un, gu, gun, du);
    u = u0 * o; un = (u0 + p) * o;
    gu = gsum(u, w, D, E, Pm, a*e0, b*ep, y0r, ypr); gun = gsum(un, w, D, E, Pm, a*e0, b*ep, y0r, ypr);
    for (it = 1, 40,
      if (gun == 0 || valuation(gun, p) >= PREC - 4, break);
      du = gun * (un - u) / (gun - gu);
      u = un; gu = gun; un = un - du; gun = gsum(un, w, D, E, Pm, a*e0, b*ep, y0r, ypr));
    if (gun == 0 || valuation(gun, p) >= PREC - 4,
      my(uu = un, vv = 2*uu - w, cells = [], sq = 1);
      for (j = -1, 1, cells = concat(cells, [D*(w + j), D*(uu + j), D*(vv + j)]));
      for (i = 1, 9, if (cells[i] == 0 || !issquare(cells[i]), sq = 0));
      for (i = 1, 9, for (k = 1, i - 1, if (cells[i] == cells[k], sq = 0)));
      best = [uu, vv, w, sq, valuation(subst(form(a, tg), 'x, uu), p), valuation(subst(form(b, tg), 'x, vv), p), D, e0, ep];
      break(2))));
  best;
}

{
my(names = ["O", 0, 1, -1]);
forstep (a = 3, 5, 2, my(b = 8 - a, allO = [], tab = mapget(TABLE, a), narc = 0);
  print("== profile (2,", a, ",", b, ") ==");
  for (t = 1, 4, my(tg = names[t], adm = [], unf = []);
    for (H = -1, 1,
      my(fa = form(a, tg), fb = subst(form(b, tg), 'x, 2*'x - H), R = polresultant(fa, fb), F);
      ok(R != 0, "resultant zero");
      F = factor(abs(R));
      for (i = 1, #F~, my(p = F[i, 1], g, rts);
        if (p <= 5, next);
        unf = setunion(unf, [p]);
        g = gcd(fa * Mod(1, p), fb * Mod(1, p));
        rts = polrootsmod(lift(g), p);
        for (k = 1, #rts, my(u0 = lift(rts[k]), v0 = (2*u0 - H) % p, chi = [], uh, val, brd);
          for (j = -1, 1, my(L = [H + j, u0 + j, v0 + j]); for (m = 1, 3, if (L[m] % p, chi = setunion(chi, [kronecker(L[m], p)]))));
          if (#chi != 1, next);
          adm = setunion(adm, [p]);
          \\ exponent one: the unique lift of the simple root of f_a is not a root of f_b(2x - H) modulo p^2
          ok(subst(deriv(fa), 'x, Mod(u0, p)) != 0, Str("simple root ", [a, tg, H, p]));
          uh = padicappr(fa, u0 + O(p^6));
          uh = select(z -> (lift(z) - u0) % p == 0, uh)[1];
          val = valuation(subst(fb, 'x, uh), p);
          ok(val == 1, Str("exponent ", [a, tg, H, p, val]));
          \\ a board on the arc with valuation exactly one in both odd slots
          brd = 0;
          for (c = 1, 6, brd = arcboard(a, b, tg, H, p, u0, c); if (brd != 0 && brd[4] && brd[5] == 1 && brd[6] == 1, break));
          ok(brd != 0 && brd[4] && brd[5] == 1 && brd[6] == 1, Str("arc ", [a, tg, H, p, u0]));
          narc++;
          print("   target ", tg, ", H = ", H, ", p = ", p, ": root u = ", u0, ", v_p(f_b at the lift) = ", val,
                "; ", p, "-adic board: D = ", brd[7], ", nine distinct nonzero square cells, valuations (", brd[5], ",", brd[6], ")"))));
    ok(adm == vecsort(tab[t]), Str("table column ", [a, tg, adm]));
    print("   column ", tg, ": primes above 5 dividing a resultant: ", unf, "; with one cell character: ", adm, " (PART5: ", tab[t], ")");
    if (tg === "O", allO = unf));
  ok(allO == mapget(EIGHT, a), "the eight primes of the full-support review");
  print("   column O before the cell condition = the eight primes of the full-support review: ", allO == mapget(EIGHT, a));
  print("   ", narc, " admissible residue points, a p-adic board built on each"));
\\ the primes 3 and 5
my(u5 = 0);
forstep (n = 3, 5, 2, for (h = -1, 1, for (x0 = 0, 5,
  my(A, B);
  if (x0 == 5, A = Mod(1, 5); B = Mod(n, 5), A = subst(WW[n][h + 3], 'x, Mod(x0, 5)); B = subst(WW[n][1], 'x, Mod(x0, 5)));
  ok(A != 0 || B != 0, "common zero at 5");
  if (n == 3, ok(A != 0 && B != 0, "three-index forms at 5"); u5++))));
print("== at 5: psi_3 and the three A_{3,h} are units at all six points of P^1(F_5) (", u5, " values); A_{5,h}, psi_5 have no common zero ==");
}
print(if (bad, Str(bad, " FAILURES"), "ALL PASS"));
