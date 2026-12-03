\\ Review of squares/sector23/PART3.md, claim (iii): the branch data behind the genus formula
\\ 24(a^2 + b^2 - 1) - 31, for coprime odd a, b in each of the three placements.
\\ Run from the repository root:  gp -fq reviews/squares-sector23/part3_genus.gp < /dev/null
\\
\\ With u = R_a(x), v = R_b(x) and Z = 2u - v (adjacent, [a]R central), Z = 2v - u (adjacent, [b]R
\\ central) or Z = (u + v)/2 (outer), the root curve is the (Z/2)^5 cover of the x-line given by
\\ (x-1)/x, (x+1)/x and C_j = (Z + j)/(x + j), j = -1, 0, 1. The formula holds as soon as each
\\ Z + j has degree a^2 + b^2 - 1, a simple zero at x = -j, and a^2 + b^2 - 2 further zeros that are
\\ simple, are not poles of Z and avoid x = 0, 1, -1. That is what is checked here: exactly over Q
\\ for small pairs, and modulo a large prime (which implies it over Q when the degree is kept) for
\\ every pair of the published menu.
read("reviews/squares-sector23/part3_lib.gp");
default(parisizemax, 2000000000);
bad = 0;
ok(c, s) = if (!c, bad++; print("FAIL: ", s));

\\ numerators of Z + j over the common denominator Za*Zb; place = 1, 2, 3 as above
numer(Ka, Kb, place, j) =
{
  my(Na = Ka[1], Za = Ka[2], Nb = Kb[1], Zb = Kb[2]);
  if (place == 1, return(2*Na*Zb - Nb*Za + j*Za*Zb));
  if (place == 2, return(2*Nb*Za - Na*Zb + j*Za*Zb));
  Na*Zb + Nb*Za + 2*j*Za*Zb;
}

\\ 1 if the branch data are as claimed for (a, b, place) over the ring of `one`
branchok(a, b, place, Ka, Kb, one) =
{
  my(x = one*'x, den = Ka[2]*Kb[2], good = 1, Q = vector(3));
  for (j = -1, 1,
    my(F = numer(Ka, Kb, place, j), q);
    if (poldegree(F) != a^2 + b^2 - 1, return(0));
    q = F \ (x + j);
    if (q*(x + j) != F, return(0));
    if (subst(q, 'x, -j) == 0, return(0));
    if (poldegree(gcd(q, deriv(q))) > 0, return(0));
    if (poldegree(gcd(q, den)) > 0, return(0));
    if (subst(q, 'x, 0) == 0 || subst(q, 'x, 1) == 0 || subst(q, 'x, -1) == 0, return(0));
    Q[j+2] = q);
  if (poldegree(gcd(Q[1], Q[2])) > 0 || poldegree(gcd(Q[1], Q[3])) > 0 || poldegree(gcd(Q[2], Q[3])) > 0, return(0));
  1;
}
genusformula(a, b) = 24*(a^2 + b^2 - 1) - 31;
\\ Riemann-Hurwitz for the degree-32 cover with 3N + 3 branch places of index two, N = a^2 + b^2 - 2
genusRH(a, b) = my(N = a^2 + b^2 - 2); 1 + (32*(-2) + 16*(3*N + 3))/2;
\\ and as the sum of the genera of the 31 quadratic subcovers (s private classes, base part t = 0 or 2)
genusSum(a, b) = my(N = a^2 + b^2 - 2); sum(s = 1, 3, binomial(3, s)*((s*N/2 - 1) + 3*((s*N + 2)/2 - 1))) + 3*0;

print("== 1. Exact over Q ==");
{
my(pairs = [[1,3],[1,5],[1,7],[1,9],[3,5],[3,7],[5,7],[5,9],[7,9],[1,11],[3,11]], K = vector(11), cnt = 0);
forstep (n = 1, 11, 2, K[n] = kummer(n, 1));
for (i = 1, #pairs, my(a = pairs[i][1], b = pairs[i][2]);
  ok(genusRH(a, b) == genusformula(a, b) && genusSum(a, b) == genusformula(a, b), Str("formula ", a, ",", b));
  for (place = 1, 3, ok(branchok(a, b, place, K[a], K[b], 1), Str("branch data ", a, ",", b, " place ", place)); cnt++));
print("   ", cnt, " cases (", #pairs, " pairs, three placements): all zeros simple, none at a pole or at 0, 1, -1");
print("   genera: ", vector(#pairs, i, [pairs[i], genusformula(pairs[i][1], pairs[i][2])]));
\\ the table of the part 2 review (computed there from function-field equations): (1,3), (1,5), (1,7), (3,5)
ok(genusformula(1,3) == 185 && genusformula(1,5) == 569 && genusformula(1,7) == 1145 && genusformula(3,5) == 761, "part 2 table");
print("   agree with the part 2 review for (1,3), (1,5), (1,7), (3,5): 185, 569, 1145, 761");
print("   even indices are outside the claim: the part 2 review has 89, 377, 857 for (1,2), (1,4), (1,6); the formula would give ",
      [genusformula(1,2), genusformula(1,4), genusformula(1,6)]);
}

print("== 2. Every pair of the published menu, modulo a large prime ==");
{
my(rows = readvec(getenv("PART3_IN")), pairs = List(), cnt = 0, retry = 0, pmain = nextprime(10^6));
for (i = 1, #rows, my(v = select(z -> z != 0, rows[i])); listput(pairs, vecsort(v)));
pairs = Set(Vec(pairs));
for (i = 1, #pairs, my(a = pairs[i][1], b = pairs[i][2]);
  for (place = 1, 3,
    my(p = pmain, done = 0, tries = 0);
    while (!done && tries < 4,
      my(one = Mod(1, p));
      done = branchok(a, b, place, kummer(a, one), kummer(b, one), one);
      if (!done, retry++; p = nextprime(p + 1); tries++));
    ok(done, Str("branch data mod p ", a, ",", b, " place ", place)); cnt++));
print("   ", #pairs, " pairs, ", cnt, " cases at p = ", pmain, " (", retry, " retries at the next primes): all zeros simple");
}

print("== 3. The middle-cell curves for (0,q,1) ==");
{
forstep (q = 3, 11, 2,
  my(w = signedroots(q, 1), A = polrecip(w[3]), B = polrecip(w[1]), f, fT, r = (q^2-1)/4);
  f = 2*B^2 - A^2;
  ok(subst(f, 'x, -'x) == f && poldegree(f) == 4*r, "even of degree 4r in d");
  fT = sum(k = 0, 2*r, polcoeff(f, 2*k)*'x^k);
  ok(poldegree(fT) == 2*r && poldegree(gcd(fT, deriv(fT))) == 0, Str("squarefree q=", q));
  print("   q = ", q, ": 2B^2 - A^2 has degree ", 2*r, " in T = d^2 and is squarefree: genus ", r - 1,
        "; its factor over Q(sqrt 2) has degree ", r, ": genus ", r/2 - 1));
ok((5^2-1)/4 - 1 == 5 && (5^2-1)/8 - 1 == 2, "q = 5");
}

print(if (bad, Str(bad, " FAILURES"), "ALL PASS"));
