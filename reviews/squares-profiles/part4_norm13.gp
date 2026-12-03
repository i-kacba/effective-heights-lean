\\ Referee: PART4 §4, the coarse 2-descent bound (rank <= 2) for the two norm-13 cubics over K = Q(i).
\\ L = K(theta), theta a root of f13; the same field serves the reciprocal cubic (roots 1/theta).
\\ gp -q -s 1G part4_norm13.gp < /dev/null
FAILED = 0;
check(name, ok) = print(if(ok, "OK   ", "FAIL "), name); if(!ok, FAILED++);
vars_first = ['T, 'z];
wv = varlower("w");
K = nfinit(wv^2 + 1);
ii = Mod(wv, wv^2 + 1);
f13 = 'T^3 - (11+10*ii)*'T^2 + (7+4*ii)*'T + 3 - 2*ii;
check("f13 is irreducible over Q(i) (no root in K)", #nfroots(K, lift(f13)) == 0);
R = rnfequation(K, lift(f13), 1);          \\ absolute equation of L, and the embedding of i
Labs = R[1];
L = bnfinit(Labs, 1);
print("     L: degree ", poldegree(Labs), ", signature ", L.sign, ", |disc| support ", factor(abs(L.disc))[,1]~);
check(Str("class number of L is ", L.no), L.no == 1);
check("bnfcertify(L) = 1 (class group and units unconditional)", bnfcertify(L) == 1);
\\ the element i of K inside L, and the relative norm map (via the relative extension)
rnf = rnfinit(K, lift(f13));
\\ primes of K over 2 and 13 and their decomposition in L (relative residue degrees)
{
  foreach ([2, 13], p,
    foreach (idealprimedec(K, p), pr,
      my(dec = rnfidealprimedec(rnf, pr));
      print("     prime of K over ", p, " (f = ", pr.f, "): primes of L above it with [e, f_rel] = ",
            apply(P -> [P.e / pr.e, P.f / pr.f], dec));
      check(Str("  exactly one prime of L above it, with odd relative residue degree"),
            #dec == 1 && (dec[1].f / pr.f) % 2 == 1)));
}
\\ units of L modulo squares and their relative norms to K modulo squares of K
{
  my(fu = L.fu, tu = L.tu, gens = concat([tu[2]], fu));
  print("     unit rank ", #fu, ", torsion of order ", tu[1]);
  \\ relative norm of an element of L given in absolute form: use rnfeltabstorel then rnfeltnorm
  my(normcls = vector(#gens, j, my(n = rnfeltnorm(rnf, rnfeltabstorel(rnf, gens[j]))); n));
  \\ square classes in K: test each product of norms
  my(cnt = 0);
  forvec (ex = vector(#gens, j, [0, 1]),
    my(n = prod(j = 1, #gens, normcls[j]^ex[j]));
    if (#nfroots(K, 'z^2 - lift(Mod(lift(n), wv^2+1))) > 0, cnt++));
  my(dim = valuation(cnt, 2));
  check(Str("units of L modulo squares: dimension ", #gens, "; the subspace with square norm in K has dimension ", dim,
            " (hence 2-Selmer dimension, and the rank of each norm-13 curve, at most ", dim, ")"), dim == 2);
}
print(if(FAILED, Str("part4_norm13.gp: ", FAILED, " FAILURES"), "part4_norm13.gp: all checks passed"));
quit;
