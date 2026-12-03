\\ Review of squares/sector23/PART4.md, claim (i): controls for the full 7-adic rule in the classes
\\ q = 5, 23 modulo 28 (q = +-2 modulo 7), where the only residue disc is d = 0 modulo 7.
\\ Rule: a board needs 2q^2 - 1 to be a square in Q_7.
\\ Run from the repository root:  gp -fq reviews/squares-sector23/part4_local7.gp < /dev/null
bad = 0;
ok(c, s) = if (!c, bad++; print("FAIL: ", s));
\\ x([q]R)/x(R) on y^2 = x^3 - d^2 x, x(R) = 1, modulo N, by a ladder on abscissae (projective):
\\ x(2P) = (x^2 + d^2)^2 / (4x(x^2 - d^2)),   x(P+Q) x(P-Q) = (x1 x2 + d^2)^2 / (x1 - x2)^2,  x(P-Q) = 1.
xdbl(P, dd) = [(P[1]^2 + dd*P[2]^2)^2, 4*P[1]*P[2]*(P[1]^2 - dd*P[2]^2)];
xadd(P, R, dd) = [(P[1]*R[1] + dd*P[2]*R[2])^2, (P[1]*R[2] - R[1]*P[2])^2];
xq(q, d, N) =
{
  my(o = Mod(1, N), P0 = [o, o], P1, T, bits = binary(q), dd = o*d^2);
  P1 = xdbl(P0, dd);
  for (i = 2, #bits,
    T = xadd(P0, P1, dd);
    if (bits[i], P1 = xdbl(P1, dd); P0 = T, P0 = xdbl(P0, dd); P1 = T));
  P0[1] / P0[2];
}
\\ is a square in the ring Z/7^k ?
sqmod(a, k) = my(z = lift(a) % 7^k, v); if (z == 0, return(1)); v = valuation(z, 7); (v % 2 == 0) && (kronecker(z / 7^v, 7) == 1);
{
my(k = 4, N = 7^4, cnt = 0, yes = 0);
forstep (q = 1, 4*N - 1, 2,
  if (q % 28 != 5 && q % 28 != 23, next);
  my(found = 0, D0 = 2*q^2 - 1);
  forstep (d = 0, N - 1, 7,
    my(Z = 2 - xq(q, d, N));
    if (sqmod(Z, k) && sqmod(Z - d, k) && sqmod(Z + d, k), found = 1; break));
  ok(found == sqmod(Mod(D0, N), k), Str("q=", q));
  cnt++; yes += found);
print("   modulo 7^4: for the ", cnt, " indices q = 5, 23 mod 28 below 4*7^4, some d in 7Z/7^4 makes Z, Z - d, Z + d squares");
print("   exactly when 2q^2 - 1 is a square modulo 7^4 (", yes, " indices)");
\\ the proportion 1/16
my(tot = 0, sq7 = 0, lim = 4000000);
forstep (q = 5, lim, 2, if (q % 28 == 5 || q % 28 == 23,
  my(D0 = 2*q^2 - 1, v = valuation(D0, 7));
  ok(v >= 1, "7 divides 2q^2 - 1");
  tot++; if (v % 2 == 0 && kronecker(D0 / 7^v, 7) == 1, sq7++)));
print("   q = 5, 23 mod 28 below ", lim, ": ", tot, " indices, 2q^2 - 1 a square in Q_7 for ", sq7, ": proportion ", precision(1.*sq7/tot, 6), " (1/16 = 0.0625)");
ok(abs(1.*sq7/tot - 1/16) < 0.001, "proportion");
print("   7-adic survival among odd q: 4/14 + (2/14)/16 = ", 4/14 + (2/14)/16);
}
print(if (bad, Str(bad, " FAILURES"), "ALL PASS"));
