\\ Referee tests of the local lemmas behind claims (i) and (iv) of squares/full-support, on local data.
\\ (1) Section 3: if E_{D'} : y^2 = x^3 - D'^2 x has good reduction at p, p != l, l = 3 mod 4 prime,
\\     and E_{D'}(F_p) has a point of order l, then (l/p) = 1; more precisely p = -1 mod l at inert
\\     p = 3 mod 4, and full l-torsion with p = 1 mod l at split p.
\\ (2) Section 6: local data for "p divides the content of the coefficient-3 row" in (2,3,5) and (2,5,3):
\\     a 3-torsion double on some E_{D'}(F_p) with three nonzero square cells, plus the residue
\\     conditions forced on the other rows.  Claimed: p = 1 mod 12, resp. p = 1, 23 mod 24.
\\ (3) Section 4: a nonzero vector on u_-^2 + u_+^2 = 2u_0^2 over F_p satisfying a signed linear
\\     relation with magnitudes (a,b,c) exists only if Delta = 2(a^2+c^2) - b^2 is a square or zero.
\\ (4) Section 4 / 6: near T = (e,0) the formal parameter of P - T is a unit times the signed root
\\     u of x(P) - e, and P = T + Q with Q of depth k has one cell of valuation 2k.
default(parisize, "64M");
default(nbthreads, 1);
{
my(cases = 0, bad = 0, L = [3, 7, 11, 19, 23, 31, 43, 47]);
forprime(p = 5, 3000,
  my(g = znprimroot(p));
  for(k = 0, 3,
    my(Dp = lift(g^k), N = ellcard(ellinit([0,0,0,-Dp^2,0], p)));
    foreach(L, l,
      if(p == l || N % l, next);
      cases++;
      if(kronecker(l, p) != 1, bad++; print("  (1) violation (l/p) != 1: ", [l, p, Dp]));
      if(p % 4 == 3 && p % l != l - 1, bad++; print("  (1) inert violation: ", [l, p, Dp]));
      if(p % 4 == 1 && (N % l^2 || p % l != 1), bad++; print("  (1) split violation: ", [l, p, Dp])))));
print("(1) l-torsion lemma, l in ", L, ", 5 <= p <= 3000, four twists each: ", cases,
      " curves with an l-torsion point, ", bad, " violations");
}
{
my(psi3 = 3*x^4 - 6*x^2 - 1);
foreach([[[2,3,5], -1, [1], 12], [[2,5,3], 2, [1,23], 24]], prof,
  my(word = prof[1], other = prof[2], classes = prof[3], modulus = prof[4], local = [], missing = []);
  forprime(p = 5, 3000,
    \\ normalised abscissa X of a 3-torsion point; cells D'(X-1), D'X, D'(X+1) square for some D'
    my(r = polrootsmod(psi3, p), ok3 = 0);
    for(i = 1, #r, my(X = r[i], s = [kronecker(lift(X-1), p), kronecker(lift(X), p), kronecker(lift(X+1), p)]);
      if(s[1] == s[2] && s[2] == s[3] && s[1] != 0, ok3 = 1));
    my(okrows = kronecker(other, p) == 1);
    my(inclass = setsearch(Set(classes), p % modulus) > 0);
    if(ok3 && okrows, local = concat(local, p));
    if(inclass && !(ok3 && okrows), missing = concat(missing, p)));
  my(viol = select(p -> !setsearch(Set(classes), p % modulus), local));
  print("(2) ", word, ": primes p <= 3000 with local data for a content prime of the 3-row: ", #local,
        "; outside the classes ", classes, " mod ", modulus, ": ", #viol, " ", viol);
  print("    primes in the classes without such local data: ", #missing, " (first: ", missing[1..min(8, #missing)], ")");
  \\ sharper criterion: local data <=> the residue condition on the other rows and a root of psi_3 mod p
  my(crit = []);
  forprime(p = 5, 3000, if(kronecker(other, p) == 1 && #polrootsmod(psi3, p) > 0, crit = concat(crit, p)));
  print("    local data <=> ((", other, "/p) = 1 and 3X^4 - 6X^2 - 1 has a root mod p): ", crit == local));
}
{
\\ (5) a point of order 3 is a double, so the three normalised cells of a root of psi_3 have one character
my(roots = 0, bad = 0, psi3 = 3*x^4 - 6*x^2 - 1);
forprime(p = 5, 3000, my(r = polrootsmod(psi3, p));
  for(i = 1, #r, my(X = r[i], s = [kronecker(lift(X-1), p), kronecker(lift(X), p), kronecker(lift(X+1), p)]);
    roots++; if(s[1] != s[2] || s[2] != s[3] || s[1] == 0, bad++)));
print("(5) roots of psi_3 mod p, 5 <= p <= 3000: ", roots, "; with cells of unequal or zero character: ", bad);
}
{
\\ (6) closed form of the sharpened condition: X^2 = (3 +- 2 sqrt3)/3 and 2 + sqrt3 = (1 + sqrt3)^2/2,
\\     so psi_3 has a root iff 2 sqrt3 is a square.  With q4 = 3^((p-1)/4) mod p (the symbol (sqrt3/p)):
\\     (2,3,5): p = 1 mod 12 and (2/p) = q4;   (2,5,3): p = 23 mod 24, or p = 1 mod 24 and q4 = 1.
my(psi3 = 3*x^4 - 6*x^2 - 1, ok235 = 1, ok253 = 1);
forprime(p = 5, 3000,
  my(loc = #polrootsmod(psi3, p) > 0, q4 = if(p % 4 == 1, if(Mod(3, p)^((p-1)/4) == 1, 1, -1), 0));
  my(l235 = loc && kronecker(-1, p) == 1, l253 = loc && kronecker(2, p) == 1);
  if(l235 != (p % 12 == 1 && kronecker(2, p) == q4), ok235 = 0; print("  (6) 235 mismatch at ", p));
  if(l253 != (p % 24 == 23 || (p % 24 == 1 && q4 == 1)), ok253 = 0; print("  (6) 253 mismatch at ", p)));
print("(6) closed forms agree with the local data for all 5 <= p <= 3000: 235 ", ok235, ", 253 ", ok253);
}
{
my(checked = 0, bad = 0, conv = 0);
forprime(p = 5, 53,
  for(a = 1, 9, for(b = 1, 9, for(c = 1, 9,
    if(gcd([a,b,c]) > 1, next);
    my(D = 2*(a^2 + c^2) - b^2, found = 0);
    for(um = 0, p-1, for(up = 0, p-1,
      my(t = Mod(um^2 + up^2, p)/2);
      if(!issquare(t), next);
      my(u0 = lift(sqrt(t)));
      foreach([u0, (p - u0) % p], v0,
        if(um == 0 && up == 0 && v0 == 0, next);
        foreach([[1,1],[1,-1],[-1,1],[-1,-1]], s,
          if((s[1]*a*um + b*v0 + s[2]*c*up) % p == 0, found = 1)))));
    checked++;
    if(found && kronecker(D, p) == -1, bad++; print("  (3) violation: ", [p, a, b, c]));
    if(!found && kronecker(D, p) != -1, conv++)))));
print("(3) conic-line lemma, 5 <= p <= 53, coprime magnitudes <= 9: ", checked, " cases, ", bad,
      " violations; cases with Delta square or zero but no solution: ", conv);
}
{
my(bad = 0, n = 0);
foreach([17, 41, 73, 89], p,
  my(E = ellinit([0,0,0,-1,0]), N = 30);
  foreach([-1, 0, 1], e,
    for(trial = 1, 6,
      my(u = (trial + p*random(p)) * p + O(p^N), X = e + u^2, Y = sqrt(X^3 - X));
      my(Q = elladd(E, [X, Y], [e + O(p^N), 0]), t = -Q[1]/Q[2], k = valuation(t, p));
      n++;
      if(k != valuation(u, p), bad++);
      my(cells = [valuation(X - 1, p), valuation(X, p), valuation(X + 1, p)]);
      if(vecmax(cells) != 2*k, bad++))));
print("(4) translate by 2-torsion: ", n, " p-adic points, ", bad, " failures of depth(P - T) = v(u) and max cell valuation = 2 depth");
}
quit
