\\ Referee: PART5 needs the direct norm-13 quotient to have rank exactly one over K = Q(i).
\\ Full 2-Selmer group of y^2 = g(x), g monic cubic with no root in K, through L = K[u]/g:
\\   Sel = { a in L(S,2) : N_{L/K}(a) in K*^2, and a lies in the local Kummer image at every v in S },
\\ S = primes of K dividing 2 disc(g). The local images are spanned by sampled local points
\\ (x0, sqrt g(x0)), x0 in K with g(x0) a square in K_v, until the known dimension
\\ dim E(K_v)[2] + [K_v:Q_2] (v | 2) or dim E(K_v)[2] (v odd) is reached.
\\ Local squares are decided by my own tests (residue field for odd primes; for primes over 2, a unit is
\\ a square iff it is a square modulo W^(2e+1), with the squares enumerated); PARI's nfislocalpower is
\\ run beside them only as a cross-check, and every disagreement is counted.
\\ Section 2 validates the whole routine on base changes of curves over Q, where the rank over K is
\\ rank E(Q) + rank E^(-1)(Q) from ellrank over Q.
\\ gp -q -s 1G part5_selmer13.gp < /dev/null
FAILED = 0;
check(name, ok) = print(if(ok, "OK   ", "FAIL "), name); if(!ok, FAILED++);
vars_first = ['T, 'z, 'u];
wv = varlower("w");
K = nfinit(wv^2 + 1);
ii = Mod(wv, wv^2 + 1);
pi13 = 3 - 2*ii;
DISAGREE = 0; NTESTS = 0;

\\ ---------------------------------------------------------------- local squares (own implementation)
\\ canonical residue of an integral element modulo the ideal with HNF matrix H (upper triangular)
hnfred(nf, x, H) = {
  my(a = nfalgtobasis(nf, x), n = #a);
  forstep (j = n, 1, -1, my(q = a[j] \ H[j,j]); if (q, a -= q * H[,j]));
  a };
SQCACHE = Map();
unitsquares(nf, pr) = {             \\ unit squares modulo pr^(2e+1), for pr over 2
  my(key = [nf.pol, pr.p, pr.gen], S);
  if (mapisdefined(SQCACHE, key, &S), return(S));
  my(I = idealhnf(nf, idealpow(nf, pr, 2*(pr.e) + 1)), H = idealhnf(nf, idealpow(nf, pr, (pr.e) + 1)), n = poldegree(nf.pol), L = List());
  forvec (c = vector(n, j, [0, H[j,j] - 1]),
    my(y = c~);
    if (nfeltval(nf, y, pr) == 0, listput(L, hnfred(nf, nfeltmul(nf, y, y), I))));
  S = Set(Vec(L)); mapput(SQCACHE, key, S); S };
mysq(nf, pr, x) = {
  if (x == 0, return(1));
  my(v = nfeltval(nf, x, pr));
  if (v % 2, return(0));
  my(t = pr.gen[2]);
  if (nfeltval(nf, t, pr) != 1, t = pr.p);
  if (nfeltval(nf, t, pr) != 1, error("no uniformizer"));
  my(u = nfeltdiv(nf, x, nfeltpow(nf, t, v)));
  if (pr.p != 2,
    my(modpr = nfmodprinit(nf, pr), r = nfmodpr(nf, u, modpr), q = pr.p^pr.f);
    return(r^((q - 1)/2) == 1));
  my(d = denominator(nfalgtobasis(nf, u)));
  if (d % 2 == 0, return(-1));     \\ several primes over 2 and a denominator at another one: not handled here
  my(w = nfeltmul(nf, u, d^2), I = idealhnf(nf, idealpow(nf, pr, 2*(pr.e) + 1)));
  setsearch(unitsquares(nf, pr), hnfred(nf, w, I)) > 0 };
FALLBACK = 0;
locsquare(nf, pr, x) = {
  my(a = mysq(nf, pr, x), b);
  NTESTS++;
  iferr(b = nfislocalpower(nf, pr, x, 2), e, b = -1);
  if (a < 0, FALLBACK++; if (b < 0, error("no local square test")); return(b));
  if (b >= 0 && b != a, DISAGREE++);
  a };

ksq(n) = #nfroots(K, 'z^2 - lift(n)) > 0;     \\ square in K

\\ returns [#Sel, class of G (index into Sel or 0), Sel]
selmer(name, a2, a4, a6, G, verbose) = {
  my(E = ellinit([0, a2, 0, a4, a6], K), g = 'u^3 + a2*'u^2 + a4*'u + a6);
  check(Str(name, ": point ", G, " is on the curve and of infinite order; torsion trivial"),
        ellisoncurve(E, G) && ellorder(E, G) == 0 && elltors(E)[1] == 1);
  my(rnf = rnfinit(K, lift(g)), Pabs = rnf.polabs, R = rnfequation(K, lift(g), 1));
  if (R[1] != Pabs, error("absolute equations differ"));
  my(theta = Mod('u, Pabs), alpha = Mod(lift(R[2]), Pabs), beta = theta - R[3]*alpha);
  my(toL(c) = my(l = lift(c)); if (type(l) == "t_POL", subst(l, wv, alpha), l * Mod(1, Pabs)));
  if (toL(a6) + beta*(toL(a4) + beta*(toL(a2) + beta)) != 0, error("beta is not a root of g"));
  my(L = bnfinit(Pabs, 1));
  check(Str(name, ": L = K[u]/g has class number ", L.no, " and bnfcertify(L) = 1"), L.no == 1 && bnfcertify(L) == 1);
  my(relnorm(x) = rnfeltnorm(rnf, rnfeltabstorel(rnf, lift(x))));
  my(Kb = bnfinit(wv^2 + 1));
  my(D = poldisc(g), SK = idealfactor(K, lift(2*D))[,1]);
  my(gens = vector(#SK, j, nfbasistoalg(K, bnfisprincipal(Kb, SK[j])[2])));
  my(above = vector(#SK, j, select(W -> idealval(L, toL(gens[j]), W) > 0, idealprimedec(L, SK[j].p))));
  my(SL = concat(above));
  my(basis = concat([L.tu[2]], L.fu));
  foreach (SL, W, basis = concat(basis, [nfbasistoalg(L, bnfisprincipal(L, W)[2])]));
  basis = apply(x -> Mod(lift(x), Pabs), basis);
  if (verbose, print("     S_K = primes over ", apply(x -> lift(x), gens), "; L(S,2) has dimension ", #basis, " (",
        #L.fu, " fundamental units, torsion of order ", L.tu[1], ", ", #SL, " primes in S_L: [e,f] = ",
        apply(W -> [W.e, W.f], SL), ")"));
  my(elt(ex) = prod(j = 1, #basis, basis[j]^ex[j]));
  my(sq = List());
  forvec (ex = vector(#basis, j, [0, 1]), if (ksq(relnorm(elt(ex))), listput(sq, ex)));
  sq = Vec(sq);
  my(locsqL(x, Ws) = for (j = 1, #Ws, if (!locsquare(L, Ws[j], x), return(0))); 1);
  my(images = vector(#SK));
  for (j = 1, #SK,
    my(v = SK[j], Ws = above[j], nroots = 0, want, B = List(), tried = 0);
    foreach (Ws, W, if (W.e * W.f == v.e * v.f, nroots++));
    want = valuation(nroots + 1, 2) + if (v.p == 2, poldegree(K.pol), 0);
    \\ (closures copy captured variables, so the growing basis is passed explicitly)
    my(span(x, BB) = forvec (ex = vector(#BB, t, [0, 1]), if (locsqL(x * prod(t = 1, #BB, BB[t]^ex[t]), Ws), return(1))); 0);
    for (e = -6, 6, if (#B == want, break);
      for (a = -6, 6, if (#B == want, break);
        for (b = -6, 6, if (#B == want, break);
          my(x0 = (a + b*ii) * gens[j]^e, gx = subst(g, 'u, x0));
          if (gx == 0, next);
          tried++;
          if (locsquare(K, v, gx),
            my(img = toL(x0) - beta);
            if (!span(img, Vec(B)), listput(B, img))))));
    images[j] = Vec(B);
    check(Str(name, ": local Kummer image at the prime ", lift(gens[j]), " spanned: dimension ", #B,
              " = dim E(K_v)[2] + [K_v:Q_2]-term = ", want, " (", tried, " abscissae)"), #B == want));
  my(cg0 = toL(G[1]) - beta);
  for (j = 1, #SK, my(Ws = above[j], Bj = images[j], in = 0);
    forvec (e2 = vector(#Bj, t, [0, 1]), if (locsqL(cg0 * prod(t = 1, #Bj, Bj[t]^e2[t]), Ws), in = 1; break));
    check(Str(name, ": the class x(G) - beta of the global point lies in the computed local image at ", lift(gens[j])), in));
  my(cgin = 0); foreach (sq, ex, if (#nfroots(L, 'z^2 - lift(cg0 / elt(ex))) > 0, cgin = 1));
  check(Str(name, ": x(G) - beta is in the enumerated norm-square subspace of L(S,2)"), cgin);
  my(sel = List());
  foreach (sq, ex,
    my(x = elt(ex), ok = 1, row = List());
    for (j = 1, #SK, my(Ws = above[j], Bj = images[j], in = 0);
      forvec (e2 = vector(#Bj, t, [0, 1]), if (locsqL(x * prod(t = 1, #Bj, Bj[t]^e2[t]), Ws), in = 1; break));
      listput(row, in); if (!in, ok = 0));
    if (verbose, print("        norm-square class ", ex, ": in the local image at ", apply(x -> lift(x), gens), ": ", Vec(row)));
    if (ok, listput(sel, ex)));
  sel = Vec(sel);
  my(cg = toL(G[1]) - beta, hit = 0);
  for (j = 1, #sel, if (#nfroots(L, 'z^2 - lift(cg / elt(sel[j]))) > 0, hit = j));
  [#sel, hit, sel] };

\\ ---------------------------------------------------------------- 1. the two norm-13 curves
{
  my(r = selmer("norm 13 direct", pi13*(-11-10*ii), pi13^2*(7+4*ii), pi13^4, [0, pi13^2], 1));
  my(E = ellinit([0, pi13*(-11-10*ii), 0, pi13^2*(7+4*ii), pi13^4], K), H);
  my(dv = ellisdivisible(E, [0, pi13^2], 2, &H));
  check(Str("norm 13 direct: 2-Selmer group has ", r[1], " elements; (0, pi^2) = [2]H with H = ", lift(H),
            ", so the known point has trivial class and H gives the other: Selmer rank 1, Mordell-Weil rank exactly 1"),
        r[1] == 2 && dv && r[2] == 1);
  my(c3 = pi13, c2 = 7+4*ii, c1 = -(11+10*ii), c0 = 1);
  my(r2 = selmer("norm 13 reciprocal", c2, c1*c3, c0*c3^2, [0, c3], 1));
  print("     norm 13 reciprocal: 2-Selmer group has ", r2[1], " elements; ellrootno = ",
        ellrootno(ellinit([0, c2, 0, c1*c3, c0*c3^2], K)), " (reported, not asserted)");
}

\\ ---------------------------------------------------------------- 2. validation on base changes from Q
{
  my(tot = 0, good = 0);
  foreach ([[0,-1,1],[0,0,2],[0,-2,2],[1,-1,1],[0,-7,10],[0,3,-1],[0,-4,5],[1,1,2],[0,-3,3],[0,5,1],
             [0,-1,3],[0,2,3],[1,0,3],[0,-5,7],[0,0,6],[0,-6,9],[1,-2,3],[0,4,-3]], A,
    if (#nfroots(K, 'u^3 + A[1]*'u^2 + A[2]*'u + A[3]), next);
    if (bnfinit(rnfequation(K, 'u^3 + A[1]*'u^2 + A[2]*'u + A[3])).no != 1, next);
    my(E1 = ellinit([0, A[1], 0, A[2], A[3]]), E2 = ellinit([0, -A[1], 0, A[2], -A[3]]));
    my(r1 = ellrank(E1), r2 = ellrank(E2));
    if (r1[1] != r1[2] || r2[1] != r2[2], next);
    my(Gs = 0, c = select(p -> ellorder(E1, p) == 0, ellratpoints(E1, 200)));
    if (#c, Gs = c[1], my(c2 = select(p -> ellorder(E2, p) == 0, ellratpoints(E2, 200))); if (#c2, Gs = [-c2[1][1], ii*c2[1][2]]));
    if (Gs == 0, next);
    my(r = selmer(Str("base change ", A), A[1], A[2], A[3], Gs, 0), dimS = valuation(r[1], 2), rk = r1[1] + r2[1]);
    tot++; if (dimS >= rk && (dimS - rk) % 2 == 0, good++);
    print("     base change of y^2 = x^3 + ", A[1], " x^2 + ", A[2], " x + ", A[3], ": rank over K = ", r1[1], " + ", r2[1],
          " = ", rk, "; my 2-Selmer dimension over K = ", dimS));
  check(Str("validation: on all ", tot, " base-change curves the 2-Selmer dimension is >= the certified rank over K and of the same parity"),
        tot >= 5 && good == tot);
}
{check(Str("own local square tests agree with nfislocalpower wherever both apply (", NTESTS, " tests, ", DISAGREE,
           " disagreements; ", FALLBACK, " dyadic tests in validation fields with several primes over 2 left to nfislocalpower)"),
      DISAGREE == 0);}
print(if(FAILED, Str("part5_selmer13.gp: ", FAILED, " FAILURES"), "part5_selmer13.gp: all checks passed"));
quit;
