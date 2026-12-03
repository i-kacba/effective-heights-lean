\\ Review of squares/sector23/PART5.md, section 3: for each of the 18 functions (nine raw conics, nine
\\ chord functions) a point of the chord curve K = 0 over a small prime field at which that function
\\ has a transversal zero and the other 17 are units. The referee's own search, with R_n from the
\\ group law (part3_lib.gp) and exact derivatives.
\\ Run from the repository root:  gp -fq reviews/squares-sector23/part5_zeros.gp < /dev/null
read("reviews/squares-sector23/part3_lib.gp");
bad = 0;
ok(c, s) = if (!c, bad++; print("FAIL: ", s));
\\ tables of R_n(t) and R_n'(t) for t in F_p (0 where R_n has a pole)
rtab(n, p) =
{
  my(K = kummer(n, Mod(1, p)), N = K[1], Z = K[2], dN = deriv(N), dZ = deriv(Z));
  vector(p, i, my(t = Mod(i - 1, p), z = subst(Z, 'x, t));
    if (z == 0, 0, [subst(N, 'x, t)/z, (subst(dN, 'x, t)*z - subst(N, 'x, t)*subst(dZ, 'x, t))/z^2]));
}
{
forstep (a = 3, 5, 2, my(b = 8 - a, found = Map(), nf = 0, pmax = 0);
  forprime (p = 7, 400,
    if (nf == 18, break);
    my(T2 = rtab(2, p), Ta = rtab(a, p), Tb = rtab(b, p));
    for (u = 0, p - 1, if (Ta[u + 1] === 0, next);
      for (v = 0, p - 1, my(w = (2*u - v) % p, cells, x, y, z, dx, dy, dz, s1, s2, s3, vals, zs, key, Kx, Ky, Kz, Ku, Kv, fu, fv, h, kind);
        if (Tb[v + 1] === 0 || T2[w + 1] === 0, next);
        cells = Set(concat([[w - 1, w, w + 1] % p, [u - 1, u, u + 1] % p, [v - 1, v, v + 1] % p]));
        if (#cells != 9 || cells[1] == 0, next);
        [x, dx] = T2[w + 1]; [y, dy] = Ta[u + 1]; [z, dz] = Tb[v + 1];
        s1 = x + y + z; s2 = x*y + y*z + z*x + 1; s3 = x*y*z;
        if (s2^2 != 4*s1*s3, next);
        \\ unit qualifications: the three multiplied abscissae distinct, none equal to 0, 1, -1, nonzero slope
        if (x == y || y == z || x == z || s1 == 0, next);
        if (x^3 == x || y^3 == y || z^3 == z, next);
        vals = [];
        for (hh = -1, 1, my(A = (y - hh)/(u - hh), B = (z - hh)/(v - hh));
          vals = concat(vals, [A - 2*B, B - 2*A, A + B, y + z + hh, x + z + hh, x + y + hh]));
        zs = select(t -> t == 0, vals, 1);
        if (#zs != 1, next);
        key = zs[1];
        if (mapisdefined(found, key), next);
        h = (key - 1) \ 6 - 1; kind = (key - 1) % 6;
        Kx = 2*s2*(y + z) - 4*(s3 + s1*y*z); Ky = 2*s2*(x + z) - 4*(s3 + s1*x*z); Kz = 2*s2*(x + y) - 4*(s3 + s1*x*y);
        Ku = 2*dx*Kx + dy*Ky; Kv = -dx*Kx + dz*Kz;
        if (kind < 3,
          my(cf = [[1, -2], [-2, 1], [1, 1]][kind + 1], Au = (dy*(u - h) - (y - h))/(Mod(u, p) - h)^2, Bv = (dz*(v - h) - (z - h))/(Mod(v, p) - h)^2);
          fu = cf[1]*Au; fv = cf[2]*Bv,
          fu = if (kind != 3, 2*dx, 0) + if (kind != 4, dy, 0); fv = if (kind != 3, -dx, 0) + if (kind != 5, dz, 0));
        if (Ku*fv - Kv*fu == 0, next);
        mapput(found, key, [p, u, v]); nf++; pmax = max(pmax, p))));
  ok(nf == 18, Str("18 private zeros for ", a));
  print("== (2,", a, ",", b, "): private transversal zeros found for ", nf, " of 18 functions, largest prime ", pmax, " ==");
  for (key = 1, 18, my(h = (key - 1) \ 6 - 1, kind = (key - 1) % 6, r = 0);
    mapisdefined(found, key, &r);
    print("   h = ", h, ", ", ["A - 2B", "B - 2A", "A + B", "y + z + h", "x + z + h", "x + y + h"][kind + 1], ": (p, u, v) = ", r)));
}
print(if (bad, Str(bad, " FAILURES"), "ALL PASS"));
