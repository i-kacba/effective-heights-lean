\\ Review of squares/sector23/PART5.md, claim 2: the two simultaneous witnesses and the twelve
\\ valuation-one certificates, by the referee's own elliptic arithmetic (PARI's group law on E_D over
\\ F_p and over Q_p), with smoothness and an explicit lift to a strict p-adic board.
\\ Run from the repository root:  gp -fq reviews/squares-sector23/part5_witness.gp < /dev/null
read("reviews/squares-sector23/part3_lib.gp");
default(parisizemax, 1000000000);
bad = 0;
ok(c, s) = if (!c, bad++; print("FAIL: ", s));
WW = vector(5); WW[3] = signedroots(3, 1); WW[5] = signedroots(5, 1);
EIGHT = Map(); mapput(EIGHT, 3, [13, 59, 349, 1021, 7321, 9349, 190979, 1310999]); mapput(EIGHT, 5, [37, 151, 479, 1021, 1789, 3433, 107339, 521041]);
SHARP = [7321, 517249, 521041, 1310999];
PREC = 12;
zpar(S) = if (#S < 2, 0, -S[1]/S[2]);
psqrt(z, r) = my(s = sqrt(z)); if ((lift(s) - r) % z.p != 0, s = -s); s;

\\ residue data of a point (u0, v0) on the twist D over F_p: [E, marks, multiples, signs (s,t), number of sign pairs]
residue(a, b, p, u0, v0, D) =
{
  my(o = Mod(1, p), E = ellinit([o*(-D^2), 0]), X = [2*u0 - v0, u0, v0], n = [2, a, b], P = vector(3), W = vector(3), sg = 0, ns = 0);
  for (i = 1, 3, my(x = o*D*X[i]); P[i] = [x, sqrt(x^3 - D^2*x)]; W[i] = ellmul(E, P[i], n[i]));
  forstep (s = 1, -1, -2, forstep (t = 1, -1, -2,
    if (#elladd(E, elladd(E, W[1], ellmul(E, W[2], s)), ellmul(E, W[3], t)) < 2, sg = [s, t]; ns++)));
  [E, P, W, sg, ns];
}
\\ the nine cells of the residue point are nonzero squares and distinct
cellsok(p, u0, v0, D) =
{
  my(L = []);
  for (j = -1, 1, L = concat(L, [D*(2*u0 - v0 + j), D*(u0 + j), D*(v0 + j)] % p));
  (#Set(L) == 9) && (vecmin(apply(z -> kronecker(z, p), L)) == 1);
}
\\ the nine values F_k in column h: A - 2B, B - 2A, A + B with A = (X([a]P_0) - h)/(u - h), B likewise
nine(R, p, u0, v0, D) =
{
  my(W = R[3], o = Mod(1, p), out = []);
  for (h = -1, 1, my(A = (W[2][1]/D - h)/(o*u0 - h), B = (W[3][1]/D - h)/(o*v0 - h));
    out = concat(out, [A - 2*B, B - 2*A, A + B]));
  out;
}
\\ gradient of the relation 2P_- + s a P_0 + t b P_+ in (u, v), up to the factor D (invariant differential)
grad(R, a, b) = my(P = R[2], s = R[4][1], t = R[4][2]); [2/P[1][2] + s*a/(2*P[2][2]), -1/P[1][2] + t*b/(2*P[3][2])];

\\ formal parameter of 2 P_- + ka P_0 + kb P_+ at the abscissae (2uu - vv, uu, vv), ordinates with residues yr
gsum(uu, vv, D, E, ka, kb, yr) =
{
  my(ww = 2*uu - vv);
  zpar(elladd(E, elladd(E, ellmul(E, [D*ww, psqrt(D^3*(ww^3 - ww), yr[1])], 2), ellmul(E, [D*uu, psqrt(D^3*(uu^3 - uu), yr[2])], ka)),
              ellmul(E, [D*vv, psqrt(D^3*(vv^3 - vv), yr[3])], kb)));
}
\\ a p-adic point of the relation curve above the residue point, with central abscissa uu (p-adic): secant in v
padicpoint(a, b, p, uu, v0, D, R) =
{
  my(E = ellinit([-D^2, 0]), ka = R[4][1]*a, kb = R[4][2]*b, yr = vector(3, i, lift(R[2][i][2])), v, vn, gv, gvn);
  v = v0 + O(p^PREC); vn = v0 + p + O(p^PREC);
  gv = gsum(uu, v, D, E, ka, kb, yr); gvn = gsum(uu, vn, D, E, ka, kb, yr);
  for (it = 1, 40,
    if (gvn == 0 || valuation(gvn, p) >= PREC - 3, break);
    my(dv = gvn * (vn - v) / (gvn - gv));
    v = vn; gv = gvn; vn = vn - dv; gvn = gsum(uu, vn, D, E, ka, kb, yr));
  if (!(gvn == 0 || valuation(gvn, p) >= PREC - 3), error("no convergence"));
  vn;
}
\\ p-adic values of the nine cells and of A, B at a p-adic point
padiccells(uu, vv, D) = my(L = []); for (j = -1, 1, L = concat(L, [D*(2*uu - vv + j), D*(uu + j), D*(vv + j)])); L;
padicAB(a, b, uu, vv, h) =
{
  my(A = (subst(WW[a][h + 3], 'x, uu) / subst(WW[a][1], 'x, uu))^2, B = (subst(WW[b][h + 3], 'x, vv) / subst(WW[b][1], 'x, vv))^2);
  [A, B];
}

print("== 1. The two simultaneous witnesses ==");
{
my(wit = [[3, 5, 122201, 23764, 63094, 3], [5, 3, 339841, 7777, 92000, 1]]);
for (i = 1, #wit, my(a = wit[i][1], b = wit[i][2], p = wit[i][3], u0 = wit[i][4], v0 = wit[i][5], D = wit[i][6], R, F, G, vv, uu, cells, pn, menu);
  menu = setunion(mapget(EIGHT, a), SHARP);
  ok(isprime(p) && p % 8 == 1, "prime 1 mod 8");
  ok(vecmin(apply(q -> kronecker(q, p), menu)) == 1, "menu primes are squares");
  ok(cellsok(p, u0, v0, D), "cells");
  R = residue(a, b, p, u0, v0, D);
  ok(R[4] != 0 && R[5] == 1, "relation for exactly one pair of signs: one branch of the chord curve");
  ok(#Set(apply(z -> lift(z[1]), R[3])) == 3 && vecmin(apply(z -> #z, R[3])) == 2, "three finite multiples with distinct abscissae");
  F = nine(R, p, u0, v0, D);
  ok(vecmax(apply(z -> kronecker(lift(z), p), F)) == -1, "all nine nonsquare");
  \\ the same nine values from the polynomial forms (two routes for A, B)
  for (h = -1, 1, my(AB = padicAB(a, b, Mod(u0, p), Mod(v0, p), h));
    ok(AB[1] == (R[3][2][1]/D - h)/(Mod(u0, p) - h) && AB[2] == (R[3][3][1]/D - h)/(Mod(v0, p) - h), "forms against the group law");
    ok(AB[1] != 0 && AB[2] != 0, "saturated entries are units"));
  G = grad(R, a, b);
  ok(G[2] != 0, "smooth, transversal to the slice u = const");
  \\ lift: keep u, solve for v, to precision p^PREC
  uu = u0 + O(p^PREC);
  vv = padicpoint(a, b, p, uu, v0, D, R);
  cells = padiccells(uu, vv, D);
  ok(vecmin(apply(z -> issquare(z) && z != 0, cells)) == 1, "p-adic cells are nonzero squares");
  ok(#Set(apply(z -> lift(z), cells)) == 9, "p-adic cells distinct");
  pn = 0;
  for (h = -1, 1, my(AB = padicAB(a, b, uu, vv, h), T = [AB[1] - 2*AB[2], AB[2] - 2*AB[1], AB[1] + AB[2]]);
    for (k = 1, 3, if (valuation(T[k], p) == 0 && !issquare(T[k]), pn++)));
  ok(pn == 9, "nine nonsquare units at the p-adic point");
  print("   (2,", a, ",", b, "), p = ", p, " = 1 mod 8, (u, v, D) = ", [u0, v0, D], ": nine distinct nonzero square cells; signs ", R[4],
        "; gradient ", lift(G), "; all nine F nonsquare; all ", #menu, " menu primes squares mod p");
  print("      lift: v = ", lift(vv) % p^3, " mod p^3 with u = ", u0, "; relation to depth ", PREC - 3, "; nine nonzero square cells and nine nonsquare units F in Q_p"));
}

print("== 2. The twelve certificates with v_p(F_k) = 1 ==");
{
my(cert = [[3, 5, -1, [[577,192,70], [449,188,85], [1193,504,1117]]], [3, 5, 0, [[1361,41,720], [281,83,178], [337,168,329]]],
           [5, 3, -1, [[449,404,350], [313,156,310], [373,126,19]]], [5, 3, 0, [[271,78,17], [449,171,234], [373,29,88]]]], done = 0);
for (i = 1, #cert, my(a = cert[i][1], b = cert[i][2], h = cert[i][3]);
  for (k = 1, 3, my(p = cert[i][4][k][1], u0 = cert[i][4][k][2], v0 = cert[i][4][k][3], D, R, F, G, AB, dA, dB, cf, det, found = 0);
    ok(isprime(p) && !setsearch(setunion(mapget(EIGHT, a), SHARP), p), "prime outside the lists");
    D = 1; if (!cellsok(p, u0, v0, D), D = 2; while (kronecker(D, p) == 1, D++));
    ok(cellsok(p, u0, v0, D), Str("cells ", [a, h, k]));
    R = residue(a, b, p, u0, v0, D);
    ok(R[4] != 0, Str("relation ", [a, h, k]));
    F = nine(R, p, u0, v0, D);
    ok(F[3*(h + 1) + k] == 0, Str("F_k vanishes ", [a, h, k]));
    AB = padicAB(a, b, Mod(u0, p), Mod(v0, p), h);
    ok(AB[1] != 0 && AB[2] != 0, "saturated entries are units");
    \\ transversality of (relation, F_k): F_k = c A(u) + e B(v)
    cf = [[1, -2], [-2, 1], [1, 1]][k];
    dA = subst(deriv((WW[a][h + 3]/WW[a][1])^2, 'x), 'x, Mod(u0, p)); dB = subst(deriv((WW[b][h + 3]/WW[b][1])^2, 'x), 'x, Mod(v0, p));
    G = grad(R, a, b);
    det = G[1]*cf[2]*dB - G[2]*cf[1]*dA;
    ok(det != 0, Str("transversal ", [a, h, k]));
    \\ a p-adic point of the relation curve in the disc with v_p(F_k) exactly one, and strict cells
    for (tau = 0, 5,
      my(uu = u0 + tau*p + O(p^PREC), vv, ab, T, cells);
      if (G[2] == 0, break);
      vv = padicpoint(a, b, p, uu, v0, D, R);
      ab = padicAB(a, b, uu, vv, h); T = cf[1]*ab[1] + cf[2]*ab[2];
      cells = padiccells(uu, vv, D);
      if (valuation(T, p) == 1 && vecmin(apply(z -> issquare(z) && z != 0, cells)) == 1 && #Set(apply(z -> lift(z), cells)) == 9, found = 1; break));
    ok(found, Str("p-adic point with valuation one ", [a, h, k]));
    done++));
print("   12 residue points (h = -1, 0; three conics; two profiles): relation, nine distinct nonzero square cells, F_k = 0,");
print("   unit saturated entries, transversality, prime outside the eight and the sharp lists: ", done, " checked;");
print("   on each, a strict p-adic point of the relation curve with v_p(F_k) = 1 was built");
}

print("== 3. The twist lists of section 3 ==");
{
forstep (a = 3, 5, 2, my(S = mapget(EIGHT, a), re = select(q -> kronecker(2, q) == 1, S), ga = select(q -> q % 4 == 1, S), cr = 0, cg = 0);
  forsubset(#S, I, my(t0 = prod(i = 1, #I, S[I[i]]));
    forstep (sg = 1, -1, -2, for (e = 0, 1, my(t = sg * 2^e * t0, lr = 1, lg = 1);
      \\ 2V^2 - U^2 = t Z^2 : norm -t from Q(sqrt 2);   U^2 + V^2 = 2 t Z^2 : norm 2t from Q(i)
      foreach (concat([0, 2], S), q, if (hilbert(-t, 2, q) == -1, lr = 0); if (hilbert(2*t, -1, q) == -1, lg = 0));
      ok(lr == (vecmin(apply(q -> setsearch(re, q) > 0, concat([re[1]], vecextract(S, I)))) == 1), "real criterion");
      ok(lg == ((t > 0) && (vecmin(apply(q -> setsearch(ga, q) > 0, concat([ga[1]], vecextract(S, I)))) == 1)), "Gaussian criterion");
      cr += lr; cg += lg)));
  print("   (2,", a, ",", 8 - a, "): split in Q(sqrt 2): ", re, ", soluble real conics ", cr, " of 1024; split in Q(i): ", ga, ", soluble Gaussian conics ", cg, " of 1024");
  my(ir = #S - #re, ig = #S - #ga);
  print("      square classes in the quadratic rings: ", 4 * 2 * 2^(2*#re + ir), " real, ", 2 * 2 * 2^(2*#ga + ig), " Gaussian"));
}
print(if (bad, Str(bad, " FAILURES"), "ALL PASS"));
