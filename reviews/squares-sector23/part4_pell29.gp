\\ Review of squares/sector23/PART4.md, claim (ii): the certificates at the Pell index 29, recomputed
\\ from the referee's own polynomials (part3_lib.gp: group law on abscissae and polynomial square roots).
\\ Run from the repository root:  gp -fq reviews/squares-sector23/part4_pell29.gp < /dev/null
read("reviews/squares-sector23/part3_lib.gp");
default(parisizemax, 1000000000);
bad = 0;
ok(c, s) = if (!c, bad++; print("FAIL: ", s));
Q = 29;
\\ forms in d over F_p: [B, A_{-1}, A_0, A_1], from the signed roots in x = 1/d
forms(p) = my(w = signedroots(Q, Mod(1, p))); vector(4, k, polrecip(w[k]) * 'x^(420 - poldegree(polrecip(w[k]))));
subsetsums(v) = my(s = [0]); for (i = 1, #v, s = Set(concat(s, apply(z -> z + v[i], s)))); s;
degs(f) = my(F = factormod(lift(f), component(pollead(f), 1))); if (vecmax(F[, 2]) > 1, error("not squarefree")); vecsort(apply(z -> poldegree(z), F[, 1]~));

print("== 1. Exact forms and the boundary ==");
{
my(w = signedroots(Q, 1), B = polrecip(w[1]), A0 = polrecip(w[3]), A1 = polrecip(w[4]), AT, BT, F3, f17);
ok(poldegree(B) == 420 && poldegree(A0) == 420 && poldegree(A1) == 420, "degrees in d");
ok(subst(B, 'x, -'x) == B && subst(A0, 'x, -'x) == A0, "even");
AT = sum(k = 0, 210, polcoeff(A0, 2*k)*'x^k); BT = sum(k = 0, 210, polcoeff(B, 2*k)*'x^k);
ok(subst(AT, 'x, 0) == 1 && subst(BT, 'x, 0) == 29 && 2*29^2 - 1 == 41^2, "boundary values");
ok((7 - 2*'y)^2 * (1 + 'y) % ('y^2 - 2) == 1 + 29*'y, "(1 + 29 pi)/(1 + pi) = (7 - 2 pi)^2");
print("   A(T), B(T) of degree 210, A(0) = 1, B(0) = 29, 2 B(0)^2 - A(0)^2 = 41^2, (1+29 pi)/(1+pi) = (7-2 pi)^2");
print("   leading coefficients of A, B in T: ", pollead(AT), ", ", pollead(BT), "; norm of lead(A) + pi lead(B): ", pollead(AT)^2 - 2*pollead(BT)^2, "; of lead(A_1) + pi lead(B): ", pollead(A1)^2 - 2*pollead(B)^2);
\\ good reduction of H : Y^2 = 2B(T)^2 - A(T)^2 at 3
F3 = (2*BT^2 - AT^2) * Mod(1, 3);
ok(poldegree(F3) == 420 && poldegree(gcd(F3, deriv(F3))) == 0, "H modulo 3");
print("   2B^2 - A^2 modulo 3: degree ", poldegree(F3), ", squarefree: genus 209 with good reduction at 3");
\\ the exact forms reduce to the modular ones
f17 = forms(17);
ok(f17 == [B, polrecip(w[2]), A0, A1] * Mod(1, 17), "exact against modular forms at 17");
}

print("== 2. Factor degrees: irreducibility over Q(sqrt 2) and over Q(zeta_8) ==");
{
my(mid = [[17, 6, [7, 203]], [17, -6, [1, 12, 22, 75, 100]]],
   sh = [[17, 6, [5, 6, 11, 16, 18, 364]], [17, -6, [6, 7, 10, 19, 41, 61, 84, 192]], [41, 17, [11, 17, 33, 359]], [41, -17, [1, 1, 7, 18, 22, 38, 115, 218]]],
   common, f, fT);
common = 0;
for (i = 1, #mid, my(p = mid[i][1], t = mid[i][2], F = forms(p), dg);
  ok(p % 8 == 1 && (t^2 - 2) % p == 0, "split completely");
  f = F[3] + t*F[1]; fT = sum(k = 0, 210, polcoeff(f, 2*k)*'x^k);
  ok(poldegree(fT) == 210, "degree kept");
  dg = degs(fT);
  ok(dg == mid[i][3], Str("middle factor degrees at ", [p, t], ": ", dg));
  common = if (common === 0, subsetsums(dg), setintersect(common, subsetsums(dg))));
ok(common == [0, 210], "middle polynomial irreducible");
print("   A(T) + pi B(T): factor degrees as printed in PART4; common subset sums ", common);
common = 0;
for (i = 1, #sh, my(p = sh[i][1], t = sh[i][2], F = forms(p), dg);
  ok(p % 8 == 1 && (t^2 - 2) % p == 0, "split completely");
  f = F[4] + t*F[1];
  ok(poldegree(f) == 420, "degree kept");
  dg = degs(f);
  ok(dg == sh[i][3], Str("shifted factor degrees at ", [p, t], ": ", dg));
  common = if (common === 0, subsetsums(dg), setintersect(common, subsetsums(dg))));
ok(common == [0, 420], "shifted polynomial irreducible");
print("   A_1(d) + pi B(d): factor degrees as printed in PART4; common subset sums ", common);
\\ T is not a square in the root field of the middle polynomial: the simple root T = 3 at (17, -6)
my(F = forms(17)); f = F[3] - 6*F[1]; fT = sum(k = 0, 210, polcoeff(f, 2*k)*'x^k);
ok(subst(fT, 'x, 3) == 0 && subst(deriv(fT), 'x, 3) != 0 && kronecker(3, 17) == -1, "simple root T = 3, a nonsquare");
print("   at (17, -6): T = 3 is a simple root of the middle polynomial and a nonsquare, so A(d^2) + pi B(d^2) is irreducible of degree 420");
}

print("== 3. The eight radicands at (17, 6): full degree, squarefree, pairwise coprime ==");
{
my(F = forms(17), d = Mod(1, 17)*'x, L = [1 - d, 1 + d], t = 6);
for (j = -1, 1, forstep (s = 1, -1, -2, L = concat(L, [(F[j + 3] + s*t*F[1]) / (1 + s*t)])));
ok(apply(poldegree, L) == [1, 1, 420, 420, 420, 420, 420, 420], "degrees");
for (i = 1, 8, ok(poldegree(gcd(L[i], deriv(L[i]))) == 0, "squarefree"); for (k = 1, i - 1, ok(poldegree(gcd(L[i], L[k])) == 0, "coprime")));
print("   degrees ", apply(poldegree, L), ", all squarefree and pairwise coprime");
}

print("== 4. Characters at simple roots: masks and kernels ==");
\\ radicands in the order 1-d, 1+d, g_{-1,+}, g_{-1,-}, g_{0,+}, g_{0,-}, g_{1,+}, g_{1,-}, without g_{h,+}
mask(p, t, d, h) =
{
  my(F = forms(p), o = Mod(1, p), f = F[h + 3] + t*F[1], vals = [o*(1 - d), o*(1 + d)], m = 0);
  if (subst(f, 'x, o*d) != 0 || subst(deriv(f), 'x, o*d) == 0, error("not a simple root"));
  for (j = -1, 1, forstep (s = 1, -1, -2,
    if (j != h || s != 1, vals = concat(vals, [(subst(F[j + 3], 'x, o*d) + s*t*subst(F[1], 'x, o*d)) / (1 + s*t)]))));
  for (i = 1, #vals, if (vals[i] == 0, error("zero value")); if (!issquare(vals[i]), m += 2^(i - 1)));
  [m, vals];
}
kernel(rows) = select(v -> vecmin(apply(m -> (hammingweight(bitand(v, m)) + 1) % 2, rows)) == 1, vector(128, i, i - 1));
{
my(midrows = [[41,17,8,81],[41,17,33,26],[41,-17,11,66],[73,32,12,91],[137,-31,22,87],[137,-31,115,59],[31,8,3,37]],
   shrows = [[41,-17,4,125],[73,32,69,61],[73,-32,56,84],[89,25,86,24],[113,51,104,77]], got, k6, k7, ks);
got = vector(#midrows, i, my(r = midrows[i], mv = mask(r[1], r[2], r[3], 0));
  ok((r[2]^2 - 2) % r[1] == 0 && mv[1] == r[4], Str("middle mask at ", r, ": ", mv[1]));
  \\ the product of mask 111 is -(B^2 d)^2: its character is that of -1
  my(v = mv[2], prd = v[1]*v[2]*v[3]*v[4]*v[6]*v[7]); ok(issquare(-prd), Str("mask 111 is -1 times a square at ", r));
  mv[1]);
k6 = kernel(got[1..6]); k7 = kernel(got);
ok(k6 == [0, 111] && k7 == [0], "middle kernels");
print("   middle branch: masks ", got, "; kernel of the six rows at primes 1 mod 8: ", k6, "; with the row at 31: ", k7);
got = vector(#shrows, i, my(r = shrows[i], mv = mask(r[1], r[2], r[3], 1));
  ok((r[2]^2 - 2) % r[1] == 0 && mv[1] == r[4], Str("shifted mask at ", r, ": ", mv[1]));
  my(v = mv[2]); ok(issquare(v[2]) && issquare(v[3]*v[4]*v[5]*v[6]), Str("masks 2 and 60 are squares at ", r));
  mv[1]);
ks = kernel(got);
ok(ks == [0, 2, 60, 62], "shifted kernel");
print("   shifted branch: masks ", got, "; kernel: ", ks);
print("   ranks: middle 7 over Q(sqrt 2), 6 over Q(zeta_8) (mask 111 = -1 times a square); shifted 5 over both");
\\ the base conic: 1 +- d at the roots used in PART4
my(o = Mod(1, 41));
ok(mask(41, -17, 4, 1)[1] % 4 == 1, "shifted root d = 4 at (41,-17): 1 - d nonsquare, 1 + d square");
ok(mask(41, 17, 8, 0)[1] % 4 != 0 && mask(41, 17, 33, 0)[1] % 4 != 0 && mask(41, 17, 8, 0)[1] % 4 != mask(41, 17, 33, 0)[1] % 4 && (mask(41, 17, 8, 0)[1] % 4) + (mask(41, 17, 33, 0)[1] % 4) == 3, "middle roots d = 8, 33 at (41,17): independent characters on 1 - d, 1 + d");
print("   base conic: at (41,-17), d = 4: (1-d, 1+d) = (nonsquare, square); at (41,17), d = 8 and 33: characters ", [mask(41,17,8,0)[1] % 4, mask(41,17,33,0)[1] % 4], " (bits: 1-d, 1+d), independent");
}
print(if (bad, Str(bad, " FAILURES"), "ALL PASS"));
