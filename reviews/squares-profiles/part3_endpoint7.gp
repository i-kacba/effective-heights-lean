\\ Referee: squares/profiles/PART3.md §4, the second descent for the endpoint profile (1,0,7).
\\ gp -q part3_endpoint7.gp < /dev/null
FAILED = 0;
check(name, ok) = print(if(ok, "OK   ", "FAIL "), name); if(!ok, FAILED++);

\\ ---------------------------------------------------------------- 1. the middle column
\\ (1,0,7): outer rows x(R) = 1 and x([7]R) = x_7(d); middle column cells x_7, Z, 1 with
\\ Z = (1 + x_7)/2. Column ratio A/B = sqrt(x_7) normalised by A(0) = 1, B(0) = 7.
E1 = ellinit([0,0,0,-1,0]);
xmul(n) = { my(f = elldivpol(E1,n), fm = elldivpol(E1,n-1), fp = elldivpol(E1,n+1)); 'x - fm*fp/(4*('x^3-'x)*f^2) };
x7 = 'd * subst(xmul(7), 'x, 1/'d);                 \\ x([7]R) on E_d: y^2 = x^3 - d^2 x
B = subst(elldivpol(E1,7), 'x, 1/'d) * 'd^24;       \\ B_7(d) = d^24 psi_7(1/d)
check("B_7 is an integral polynomial with B(0) = 7", type(B) == "t_POL" && denominator(content(B)) == 1 && subst(B,'d,0) == 7);
F7 = x7 * B^2;
check("F_7 = x_7 B_7^2 is an integral polynomial with F(0) = 1", denominator(F7) == 1 && subst(F7,'d,0) == 1);
check("F_7 is a square in Q[d]", issquare(F7, &A0));
A = if(subst(A0,'d,0) == 1, A0, -A0);
check("A(0) = 1, A^2 = F_7, A in Z[d]", subst(A,'d,0) == 1 && A^2 == F7 && denominator(content(A)) == 1);
check("A and B are even in d", subst(A,'d,-'d) == A && subst(B,'d,-'d) == B);
AT = substpol(A, 'd^2, 'T); BT = substpol(B, 'd^2, 'T);
check("degrees in T: A <= 12, B = 12", poldegree(AT,'T) <= 12 && poldegree(BT,'T) == 12);

\\ ---------------------------------------------------------------- 2. the dyadic unit
\\ U + iV = (A + iB)/(1+i) at d = 0; the class i^eps making it a square mod 8 in Z[i].
sq8(U, V) = { for (x = 0, 7, for (y = 0, 7, if ((x^2 - y^2 - U) % 8 == 0 && (2*x*y - V) % 8 == 0, return(1)))); 0 };
{
  my(a0 = 1, b0 = 7, U = (a0 + b0)/2, V = (b0 - a0)/2, ok0 = sq8(U, V), ok1 = sq8(V, -U));
  check("dyadic class: (A+iB)/(1+i) is i times a square mod 8, not a square: eps = 1", !ok0 && ok1);
}

\\ ---------------------------------------------------------------- 3. the factorisation over Q(i)
wv = varlower("w");
K = nfinit(wv^2 + 1);
toK(Q) = Pol(apply(c -> real(c) + imag(c)*Mod(wv, wv^2+1), Vec(Q)), 'T);
G = (AT + I*BT) / (-1 + I);                          \\ = (A + iB)/((1+i) i)
pi1 = 1 + 2*I; pib = 1 - 2*I;
F1 = 'T - pi1;
F2 = pib*'T - 1;
F3 = pib*('T^5 + (7+6*I)*'T^4 - (30+40*I)*'T^3 + (38+4*I)*'T^2 + (-3+24*I)*'T) - 1;
F4 = 'T^5 + (-45+30*I)*'T^4 - (46+72*I)*'T^3 + (110+20*I)*'T^2 + (-19-8*I)*'T - pi1;
check("(A + iB)/(-1 + i) = -F1 F2 F3 F4 exactly", G == -F1*F2*F3*F4);
{
  my(fa = nffactor(K, toK(G)), degs = vecsort(apply(f -> poldegree(f,'T), fa[,1]~)));
  check(Str("nffactor over Q(i): irreducible factors of degrees ", degs, " (so F3, F4 are irreducible)"), degs == [1,1,5,5] && vecsum(fa[,2]~) == 4);
}
\\ resultants of F1 with the other factors are the values at T = pi
{
  my(v = [subst(F2,'T,pi1), subst(F3,'T,pi1), subst(F4,'T,pi1)]);
  check(Str("F2(pi), F3(pi), F4(pi) = ", v), v == [4, 1024, 1024*pi1]);
  my(sup = Set(concat(apply(z -> factor(norm(z))[,1]~, v))));
  check(Str("their norms are supported on ", sup), sup == [2, 5]);
}
\\ all pairwise resultants, for the record (norms factored)
{
  my(L = [F1, F2, F3, F4], out = List());
  for (i = 1, 4, for (j = i+1, 4,
    my(r = polresultant(L[i], L[j], 'T)); listput(out, [i, j, factor(norm(r))[,1]~])));
  print("     pairwise resultant norms, prime supports: ", Vec(out));
}

\\ ---------------------------------------------------------------- 4. the local analysis at 5 and 2
\\ d = u/v: 1 +- d squares force d = 0 or infinity mod 5 (no other residue works):
{
  my(ok = 1);
  for (r = 1, 4, if (issquare(Mod(1 + r, 5)) && issquare(Mod(1 - r, 5)) , ok = 0));
  check("mod 5 the only finite residue with 1 +- d both squares (or zero with the other square) is 0", ok);
}
\\ residues mod 8 of F1 = u^2 - pi v^2 with 8 | u, v odd: -pi; of F1/pi: -1
{
  my(sqodd = Set(), isq = Set());
  for (x = 0, 7, for (y = 0, 7, if ((x + y) % 2,
    sqodd = setunion(sqodd, [[(x^2 - y^2) % 8, (2*x*y) % 8]]);
    isq = setunion(isq, [[(-2*x*y) % 8, (x^2 - y^2) % 8]]))));
  my(mp = [(-1) % 8, (-2) % 8], m1 = [7, 0]);
  check("-pi mod 8 is neither an odd-norm square nor i times one (rules out j = 0)", !setsearch(sqodd, mp) && !setsearch(isq, mp));
  check("-1 mod 8 is an odd-norm square and not i times one (forces eps = 0)", setsearch(sqodd, m1) && !setsearch(isq, m1));
}
\\ the norm map: N((T - pi)/pi) = (T^2 - 2T + 5)/5, and X = 5T gives Y^2 = X(X^2 - 10X + 125)
{
  check("N(d^2 - pi) = d^4 - 2d^2 + 5 and 125 d^2 (d^4 - 2d^2 + 5) = X(X^2-10X+125) at X = 5d^2",
      ('d^2 - pi1)*('d^2 - pib) == 'd^4 - 2*'d^2 + 5 && 125*'d^2*('d^4 - 2*'d^2 + 5) == subst('X*('X^2 - 10*'X + 125), 'X, 5*'d^2));
}
check("boundary d = 0: (d^2 - pi)/pi = -1 = i^2 is a Gaussian square", (0 - pi1)/pi1 == -1);

\\ ---------------------------------------------------------------- 5. the curve Y^2 = X(X^2 - 10X + 125)
E = ellinit([0,-10,0,125,0]);
print("     conductor ", ellglobalred(E)[1], ", discriminant ", factor(E.disc));
check("torsion subgroup has order 2 (PARI elltors)", elltors(E)[1] == 2);
check("#E(F_3) = 2 and #E(F_7) = 10 (good reduction), so |E(Q)_tors| divides 2", ellcard(E, 3) == 2 && ellcard(E, 7) == 10 && E.disc % 3 && E.disc % 7);
{
  my(r = ellrank(E));
  check(Str("ellrank (2-descent) bounds: ", r[1..2]), r[1] == 0 && r[2] == 0);
  my(an = ellanalyticrank(E));
  check(Str("analytic rank ", an[1], ", L(E,1) = ", an[2]), an[1] == 0 && an[2] > 0.1);
}

\\ my own 2-isogeny descent: images by local solubility (search of primitive residues mod 2^7, 5^3)
\\ curve y^2 = x(x^2 + a x + b); classes b1 | b, quartic N^2 = b1 M^4 + a M^2 e^2 + (b/b1) e^4.
locsol(a, b, b1) = {
  my(b2 = b/b1);
  \\ real place
  my(real = (b1 > 0) || (b2 > 0) || (a^2 - 4*b1*b2 > 0 && a > 0));
  if (!real, return(0));
  foreach ([[2, 9], [5, 4]], pk,
    my(p = pk[1], k = pk[2], m = p^k, found = 0);
    for (M = 0, m - 1, for (e = 0, m - 1,
      if (M % p == 0 && e % p == 0, next);
      my(rhs = b1*M^4 + a*M^2*e^2 + b2*e^4);
      \\ N^2 = rhs needs rhs to be a p-adic square: test the valuation and unit part mod p^k
      if (rhs % m == 0, found = 1; break(2));
      my(v = valuation(rhs, p), u = rhs / p^v);
      if (v % 2 == 0 && k - v >= if(p == 2, 3, 1) && issquare(Mod(u, p^(k - v))), found = 1; break(2))));
    if (!found, return(0)));
  1;
}
{
  my(a = -10, b = 125, ap = 20, bp = -400, img = [], imgp = []);
  foreach ([1, -1, 5, -5], b1, if (locsol(a, b, b1), img = concat(img, b1)));
  foreach ([1, -1, 2, -2, 5, -5, 10, -10], b1, if (locsol(ap, bp, b1), imgp = concat(imgp, b1)));
  check(Str("locally soluble classes for E: ", img, " (contain the images 1 and 5 of O and (0,0))"), img == [1, 5]);
  check(Str("locally soluble classes for E': ", imgp, " (contain 1 and -1 = class of (0,0))"), imgp == [1, -1]);
  print("     2^rank = |S(phi)| |S(phi')| / 4 = ", #img * #imgp / 4, " with both Selmer groups attained: rank 0, unconditional");
}
print(if(FAILED, Str("part3_endpoint7.gp: ", FAILED, " FAILURES"), "part3_endpoint7.gp: all checks passed"));
quit;
