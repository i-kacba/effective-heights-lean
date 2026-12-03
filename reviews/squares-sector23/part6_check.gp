\\ Review of squares/sector23/PART6.md: the referee's own checks.
\\  A. the valuation identity (2) of the endpoint theorem, from exact polynomials (part3_lib.gp);
\\  B. the same with larger indices, from a ladder on abscissae modulo p^m (to reach v(gamma) = 2);
\\  C. condition (1), the examples, the Pell exponents, the dyadic square class, the rank-zero curve;
\\  D. the two 7-adic exclusions.
\\ Run from the repository root:  gp -fq reviews/squares-sector23/part6_check.gp < /dev/null
read("reviews/squares-sector23/part3_lib.gp");
default(parisizemax, 1000000000);
bad = 0;
ok(c, s) = if (!c, bad++; print("FAIL: ", s));

\\ x([n]R) on y^2 = x^3 - T x with x(R) = 1, modulo N, as a projective pair (ladder on abscissae)
xdbl(P, T) = [(P[1]^2 + T*P[2]^2)^2, 4*P[1]*P[2]*(P[1]^2 - T*P[2]^2)];
xadd(P, R, T) = [(P[1]*R[1] + T*P[2]*R[2])^2, (P[1]*R[2] - R[1]*P[2])^2];
xmul(n, T, N) =
{
  my(o = Mod(1, N), P0 = [o, o], P1, S, bits = binary(n), TT = o*T);
  if (n == 1, return(P0));
  P1 = xdbl(P0, TT);
  for (i = 2, #bits,
    S = xadd(P0, P1, TT);
    if (bits[i], P1 = xdbl(P1, TT); P0 = S, P0 = xdbl(P0, TT); P1 = S));
  P0;
}
\\ valuation of x([a]R) + x([b]R) modulo p^m (both denominators must be units)
vsum(a, b, T, p, m) =
{
  my(A = xmul(a, T, p^m), B = xmul(b, T, p^m), s);
  if (lift(A[2]) % p == 0 || lift(B[2]) % p == 0, error("pole"));
  s = lift(A[1]*B[2] + B[1]*A[2]);
  if (s == 0, m, valuation(s, p));
}

print("== A. v(H) = v(T - pi) + v(gamma), exact polynomials, middle column ==");
{
my(cnt = 0, emax = 0, W = vector(27), pairs = List());
forstep (n = 1, 27, 2, W[n] = signedroots(n, 1));
forstep (a = 1, 9, 2, forstep (b = a + 2, 27, 2, if (gcd(a, b) == 1 && (a^2 + b^2) % 10 == 0, listput(pairs, [a, b]))));
for (i = 1, #pairs, my(a = pairs[i][1], b = pairs[i][2], sg, H, Ad, Bd, Cd, Dd);
  \\ H(d) = U^2 + V^2 with U = A_{b,0} B_a, V = A_{a,0} B_b as polynomials in d (even: functions of T = d^2)
  Ad = polrecip(W[a][3]); Bd = polrecip(W[a][1]); Cd = polrecip(W[b][3]); Dd = polrecip(W[b][1]);
  H = (Cd*Bd)^2 + (Ad*Dd)^2;
  H = sum(k = 0, poldegree(H)\2, polcoeff(H, 2*k)*'x^k);
  ok(poldegree(H) == (a^2 + b^2)/2 - 1, "degree of H in T");
  sg = if ((b - 2*a) % 5 == 0, 1, -1); ok((b - 2*sg*a) % 5 == 0, "sigma");
  forprime (p = 13, 100, if (p % 4 != 1, next);
    my(rts = polrootsmod('x^2 + 1, p));
    for (r = 1, 2, my(ip = padicappr('x^2 + 1, lift(rts[r]) + O(p^12))[1], pip = 1 + 2*ip, ga = b - sg*ip*a, e = valuation(ga, p));
      emax = max(emax, e);
      for (k = 1, 3, for (c = 1, 2, my(T = pip + c*p^k);
        ok(valuation(subst(H, 'x, T), p) == k + e, Str("identity ", [a, b, p, r, k, c]));
        cnt++)))));
print("   ", #pairs, " pairs (a, b) with a <= 9, b <= 27, 5 | N; split primes 13..97, both embeddings, v(T - pi) = 1, 2, 3: ", cnt, " cases, v(gamma) up to ", emax);
}

print("== B. the same through the ladder, v(gamma) = 0, 1, 2 ==");
{
my(cnt = 0);
foreach ([13, 17, 29, 37], p, my(rts = polrootsmod('x^2 + 1, p), m = 9);
  for (r = 1, 2, my(ip = lift(padicappr('x^2 + 1, lift(rts[r]) + O(p^m))[1]), pip = 1 + 2*ip);
    foreach ([1, 3], a, forstep (sg = -1, 1, 2, for (e = 0, 2, my(b = 0);
      \\ smallest odd b prime to a with b = 2 sg a mod 5 and v_p(b - sg i a) = e exactly
      for (t = 1, 400000, if (t % 2 && gcd(t, a) == 1 && t != a && (t - 2*sg*a) % 5 == 0 && valuation((t - sg*ip*a) % p^m, p) == e, b = t; break));
      if (b == 0, next);
      for (k = 1, 2, my(T = (pip + p^k) % p^m);
        if (b % p == 0 || a % p == 0, next);
        ok(vsum(a, b, T, p, m) == k + e, Str("ladder ", [p, r, a, b, e, k]));
        cnt++))))));
print("   primes 13, 17, 29, 37, both embeddings, a = 1, 3, both orientations, v(gamma) = 0, 1, 2, v(T - pi) = 1, 2: ", cnt, " cases");
}

print("== C. condition (1), examples, Pell exponents, the class at 2, the last curve ==");
{
foreach ([13, 17, 409], p, my(o = Mod(1, p), n = 0, adm = 0);
  for (d = 0, p - 1, if ((o*d^2 - 1)^2 + 4 == 0, n++; if (issquare(o*d) && issquare(o*(1 + d)) && issquare(o*(1 - d)), adm++)));
  ok(adm == 0, Str("condition (1) at ", p));
  print("   p = ", p, ": roots of (d^2-1)^2 + 4: ", n, ", with d, 1+d, 1-d all squares: ", adm));
ok((143^2 + 1)/2 == 409*25 && (47^2 + 1)/2 == 5*13*17 && 143^2 - 818*25 == -1, "examples");
\\ (1,0,q): q + c sqrt2 = (1 + sqrt2)^n, n odd: 5 | c iff 3 | n; q = +-1 mod 8
my(q = 1, c = 1, lst = List());
forstep (n = 1, 61, 2,
  ok((c % 5 == 0) == (n % 3 == 0) && q^2 - 2*c^2 == -1 && (q % 8 == 1 || q % 8 == 7), Str("Pell n=", n));
  if (c % 5 == 0 && n < 20, listput(lst, [n, q, c]));
  [q, c] = [3*q + 4*c, 2*q + 3*c]);
print("   Pell: 5 | c exactly for 3 | n (odd n <= 61); first cases [n, q, c]: ", Vec(lst));
\\ square class of u^2 - pi v^2 = -pi mod 8 among i^eps pi^j w^2, w of odd norm (w modulo 8)
my(found = Set());
for (ee = 0, 1, for (j = 0, 1, for (s = 0, 7, for (t = 0, 7, if ((s + t) % 2,
  my(z = I^ee * (1 + 2*I)^j * (s + t*I)^2 + (1 + 2*I));
  if (real(z) % 8 == 0 && imag(z) % 8 == 0, found = setunion(found, [[ee, j]])))))));
ok(found == [[0, 1]], "dyadic class");
print("   classes i^eps pi^j w^2 congruent to -pi modulo 8: ", found, " (eps, j)");
my(E = ellinit([0, -10, 0, 125, 0]), rk = ellrank(E), tor = elltors(E));
ok(rk[1] == 0 && rk[2] == 0 && tor[1] == 2, "rank zero, torsion of order two");
print("   Y^2 = X(X^2 - 10X + 125): rank bounds ", rk[1..2], ", torsion ", tor[2], " (PARI, independent of the refereed descent)");
}

print("== D. the two 7-adic exclusions ==");
sq7(a, k) = my(z = lift(a) % 7^k, v); if (z == 0, return(1)); v = valuation(z, 7); (v % 2 == 0) && (kronecker(z / 7^v, 7) == 1);
{
\\ residue discs at 7 from the polynomial test of the part 3 review (central mark [a]R, outer mark [b]R)
foreach ([[289, 319], [359, 449]], pr, my(a = pr[1], b = pr[2], dy = dyadic(a, b, 1), res);
  ok(dy != 0, "dyadic");
  res = discs(a, b, 1, dy[2], 7, signedroots(a, Mod(1, 7)), signedroots(b, Mod(1, 7)));
  print("   (", a, ",", b, "): residue discs passing the three-column test at 7: ", apply(z -> if (z === "oo", z, lift(z)), res[1]),
        "; D0 = 2b^2 - a^2 = ", factor(2*b^2 - a^2)~, ", D1 = 2a^2 - b^2 = ", factor(2*a^2 - b^2)~);
  if (a == 289, ok(apply(lift, res[1]) == [0], "only the zero disc"), ok(apply(lift, res[1]) == [1, 6], "only the reverse discs")));
\\ (289,319), zero disc: the missing row Z - d, Z, Z + d, Z = 2x_a - x_b, is never three squares modulo 7^3
my(a = 289, b = 319, N = 7^3, n0 = 0);
forstep (d = 0, N - 1, 7, my(A = xmul(a, d^2, N), B = xmul(b, d^2, N), Z = 2*A[1]/A[2] - B[1]/B[2]);
  if (sq7(Z - d, 3) && sq7(Z, 3) && sq7(Z + d, 3), n0++));
ok(n0 == 0, "(289,319) zero disc modulo 343");
print("   (289,319): d in 7Z/343: residues with Z - d, Z, Z + d all squares modulo 343: ", n0, " of 49");
\\ reverse discs: Y = (Z - d)/(1 - d) at d = 1 - 49 s (and by reflection at d = -1): class of D1
foreach ([[289, 319, 0, 6], [359, 449, 1, 0]], cs, my(aa = cs[1], bb = cs[2], M = 7^8, nn = 0);
  for (s = 1, 20, if (s % 7, foreach ([2, 4], w, my(d = 1 - 7^w * s^2, A = xmul(aa, d^2, M), B = xmul(bb, d^2, M), Z, Y);
    Z = lift(2*A[1]/A[2] - B[1]/B[2]);
    Y = (Z - d) % M;
    ok(Y % 7^w == 0, "divisible");
    Y = lift(Mod(Y / 7^w, 7^(8 - w)) / s^2);
    ok(valuation(Y, 7) == cs[3], Str("valuation of Y ", [aa, bb, s, w]));
    if (cs[3] == 0, ok(kronecker(Y, 7) == -1 && Y % 7 == cs[4], "nonsquare unit"));
    nn++)));
  print("   (", aa, ",", bb, "): reverse disc, 1 - d = 7^2 s^2 and 7^4 s^2: ", nn, " values of Y = (Z - d)/(1 - d): valuation ", cs[3],
        if (cs[3] == 0, ", unit 6 (nonsquare)", " (odd): not a square")));
\\ (359,449), zero disc: Z = D0/(ab)^2 modulo 7 is a nonsquare unit
my(D0 = 2*449^2 - 359^2); ok(kronecker(D0, 7) == -1, "(359,449) zero disc");
print("   (359,449): zero disc, Z = D0/(ab)^2 = ", lift(Mod(D0, 7)/(359*449)^2), " modulo 7, a nonsquare");
}

print("== E. the constants of section 6 ==");
{
foreach ([3401, 6161, 8399], q, print("   q = ", q, ": 2q^2 - 1 = ", factor(2*q^2 - 1)~, ", q^2 - 2 = ", factor(q^2 - 2)~, ", q mod 28 = ", q % 28, ", q mod 8 = ", q % 8));
ok(factor(2*3401^2 - 1)[, 1]~ == [359, 64439] && factor(3401^2 - 2)[, 1]~ == [257, 45007], "3401");
ok(factor(2*6161^2 - 1)[, 1]~ == [103, 737047] && factor(6161^2 - 2)[, 1]~ == [31, 761, 1609], "6161");
ok(factor(2*8399^2 - 1)[, 1]~ == [141086401] && factor(8399^2 - 2)[, 1]~ == [337, 209327], "8399");
\\ the genus bound and the cutoff of section 5
my(J = 3401^2 - 1); print("   J = a^2 + b^2 - 2 = ", J, " for (1,3401): (384 J)^2 = ", precision(1.*(384*J)^2, 4), ", 192 J - 63 = ", 192*J - 63);
}
print(if (bad, Str(bad, " FAILURES"), "ALL PASS"));
