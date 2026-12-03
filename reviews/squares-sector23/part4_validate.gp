\\ Review of squares/sector23/PART4.md: validation of the referee's pointwise method (part4_lib.gp)
\\ against the referee's polynomial method of the part 3 review (part3_lib.gp), which reproduced the
\\ published certificate of part 3 on all 103 profiles.
\\ Run from the repository root:  gp -fq reviews/squares-sector23/part4_validate.gp < /dev/null
read("reviews/squares-sector23/part3_lib.gp");
read("reviews/squares-sector23/part4_lib.gp");
bad = 0;
ok(c, s) = if (!c, bad++; print("FAIL: ", s));
{
my(cnt = 0, npole = 0, ntor = 0, nzero = 0, ndisc = 0);
forprime (p = 5, 101,
  my(P = placedata(p), G = P[4], w1 = signedroots(1, Mod(1, p)));
  forstep (q = 1, if (p <= 61, 41, 21), 2,
    my(w = signedroots(q, Mod(1, p)), full, pass3);
    \\ (a) the three pairs equal the exact values [A_{q,h}(d), B_q(d)] up to ONE common nonzero square
    for (i = 1, #G,
      my(d = G[i][1], D = G[i][2], pr = pairs(q, D, d), v = valsat(q, w, Mod(d, p)), S = ellmul(D[1], D[2], q), lam);
      cnt++;
      if (#S < 2,
        npole++;
        lam = v[2] * pr[1][1];
        ok(v[1] == 0 && lam != 0 && issquare(lam), Str("pole ", [p, q, d]));
        for (k = 1, 3, ok(v[k+1] * pr[k][1] == lam, Str("pole, common factor ", [p, q, d, k]))),
        if (pr[1][2] == 0,
          ntor++;
          lam = v[2] / pr[1][1];
          ok(v[1] == 0 && lam != 0 && issquare(lam), Str("2-torsion ", [p, q, d]));
          for (k = 1, 3, ok(v[k+1] == lam * pr[k][1], Str("2-torsion, common factor ", [p, q, d, k]))),
          lam = v[1] / pr[1][2];
          ok(lam != 0 && issquare(lam), Str("class of B ", [p, q, d]));
          for (k = 1, 3, ok(v[k+1] == lam * pr[k][1], Str("A_h ", [p, q, d, k])); if (pr[k][1] == 0, nzero++))));
      \\ the answer does not depend on the half point chosen
      my(E = D[1], S2 = elladd(E, D[2], [Mod(0, p), Mod(0, p)]), D2 = [E, S2, vector(3, k, Ne(S2[1], k - 2, d)), S2[2]], pr2 = pairs(q, D2, d));
      for (k = 1, 3, if (pr[k][2] != 0 && pr2[k][2] != 0,
        my(l2 = pr[k][2] / pr2[k][2]); ok(issquare(l2) && pr[k][1] == l2 * pr2[k][1], Str("half point ", [p, q, d, k])))));
    \\ (b) disc by disc: the residue test of part4_lib against the polynomial test of part3_lib on all of P^1(F_p)
    full = discs(1, q, 1, dl(q), p, w1, w)[1];
    pass3 = Set(apply(z -> if (z === "oo", -1, lift(z)), full));
    my(o = Mod(1, p), tt = P[2], mine = List());
    if (pairpass(o, o*q, dl(q), tt, 0), listput(mine, 0));
    if (pairpass(o*q, o, 1, tt, 0), if (#tt, listput(mine, 1); listput(mine, p - 1)); if (p % 4 == 1, listput(mine, -1)));
    for (i = 1, #G,
      my(d = G[i][1], pr = pairs(q, G[i][2], d), good = 1);
      for (k = 1, 3, if (!pairpass(pr[k][1], pr[k][2], dl(q), tt, 0), good = 0));
      if (good, listput(mine, d); listput(mine, p - d)));
    ok(Set(Vec(mine)) == pass3, Str("passing discs ", [p, q], " ", Set(Vec(mine)), " ", pass3));
    ndisc++));
print("   pairs against exact polynomial values: ", cnt, " (q, p, d), with ", npole, " poles, ", ntor, " multiples of order two, ", nzero, " vanishing numerators");
print("   sets of passing discs on all of P^1(F_p), boundary discs included: ", ndisc, " pairs (q, p), primes 5..101");
}
print(if (bad, Str(bad, " FAILURES"), "ALL PASS"));
