\\ Review of squares/sector23/PART4.md, claim (i): the finite rule (1) at every odd prime up to 151,
\\ recomputed with the referee's pointwise method. Writes one line per prime to the file named by
\\ the environment variable PART4_RULES:   [p, M_p, [G_p], [B_p^+], [B_p^-]]
\\ Run from the repository root:  PART4_RULES=... gp -fq reviews/squares-sector23/part4_rules.gp < /dev/null
read("reviews/squares-sector23/part4_lib.gp");
bad = 0;
ok(c, s) = if (!c, bad++; print("FAIL: ", s));
{
my(out = getenv("PART4_RULES"), want = Map(), nper = 0, ngen = 0);
\\ the four rows printed in PART4.md, section 1
mapput(want, 11, [12, [1,5,7,11], [1,4,5,6,7,10], [1,4,5,6,7,10]]);
mapput(want, 13, [20, [1,5,9,11,15,19], [0,1,3,4,5,8,9,10,12], [0,1,3,4,5,8,9,10,12]]);
mapput(want, 17, [20, [1,9,11,19], [0,1,5,6,11,12,16], [0,1,5,6,11,12,16]]);
mapput(want, 31, [16, [1,7,9,15], [0,1,4,5,6,8,11,12,14,20,23,24,25,29,30], [0,1,2,6,7,8,11,17,19,20,23,25,26,27,30]]);
forprime (p = 3, 151,
  my(P = placedata(p), G = P[4], M = 4, good = List(), bp = List(), bm = List(), row, w);
  for (i = 1, #G,
    my(D = G[i][2], R = ellmul(D[1], D[2], 2), r = ellorder(D[1], R));
    if (R[1] != 1, error("generator"));
    \\ the three pairs depend on q only through qR', and the order of R' divides 2r
    ok(#ellmul(D[1], D[2], 2*r) < 2, Str("order of the half point, p=", p, " d=", G[i][1]));
    M = lcm(M, 2*r));
  ngen += #G;
  forstep (q = 1, M - 1, 2, if (genericpass(q, P), listput(good, q)));
  good = Vec(good);
  \\ periodicity, checked directly on two further periods
  forstep (q = M + 1, 3*M - 1, 2, ok(genericpass(q, P) == (setsearch(good, q % M) > 0), Str("period p=", p, " q=", q)); nper++);
  for (u = 0, p - 1, if (boundarypass(u, 1, P), listput(bp, u)); if (boundarypass(u, -1, P), listput(bm, u)));
  row = [p, M, good, Vec(bp), Vec(bm)];
  write(out, row);
  if (mapisdefined(want, p, &w), ok(w == [M, good, Vec(bp), Vec(bm)], Str("table row of PART4 at p=", p)); print("   p = ", p, ": M = ", M, ", G = ", good, ", B+ = ", Vec(bp), ", B- = ", Vec(bm), "  (as printed in PART4)"));
  if (p == 3 || p == 5 || p == 7, print("   p = ", p, ": M = ", M, ", G = ", good, ", B+ = ", Vec(bp), ", B- = ", Vec(bm))));
print("   35 odd primes up to 151, ", ngen, " generic discs; periodicity modulo M_p checked on ", nper, " further indices");
}
print(if (bad, Str(bad, " FAILURES"), "ALL PASS"));
