\\ Referee checks for squares/profiles/PART2.md §3 (the identities behind the descent).
\\ gp -q part2_identities.gp < /dev/null
FAILED = 0;
check(name, ok) = print(if(ok, "OK   ", "FAIL "), name); if(!ok, FAILED++);

E1 = ellinit([0,0,0,-1,0]);
divpsi(n) = elldivpol(E1, n);                       \\ n odd: psi_n(x); n even: psi_n * 2y
xmul(n) = { my(f = divpsi(n), fm = divpsi(n-1), fp = divpsi(n+1));
  'x - fm*fp/(4*('x^3 - 'x)*f^2) };               \\ x([n]P) on y^2 = x^3 - x, n odd
dn(n) = (-1)^((n-1)/2);

\\ the report's polynomials in d (x(P) = 1/d on the fixed model)
Bn(n) = { my(s = (n^2-1)/2); subst(divpsi(n), 'x, 1/'d) * 'd^s };
xn(n) = 'd * subst(xmul(n), 'x, 1/'d);           \\ x([n]R) on E_d: y^2 = x^3 - d^2 x, R = (1, .)
An(n, j) = { my(s = (n^2-1)/2, e = -j);
  (1 - e*'d)^s / subst(divpsi(n), 'x, e) * subst(divpsi(n), 'x, e + (3*e^2-1)*'d/(1 - e*'d)) };

{
  forstep (n = 1, 19, 2,
    my(s = (n^2-1)/2, B = Bn(n), X = xn(n));
    check(Str("n=",n,": B_n in Z[d], degree s, B(0) = n, d^s-coefficient delta_n"),
          (type(B) == "t_POL" || type(B) == "t_INT") && poldegree(B,'d) <= s && denominator(content(B)) == 1 && subst(B,'d,0) == n && polcoef(B, s, 'd) == dn(n));
    check(Str("n=",n,": x_n = F_n/B_n^2 with F_n in Z[d], F(0) = 1"),
          denominator(X*B^2) == 1 && subst(X*B^2,'d,0) == 1);
    for (j = -1, 1,
      my(e = -j, A = An(n, j));
      A = simplify(A);
      check(Str("n=",n," j=",j,": psi_n(e_j) = delta_n (3e_j^2-1)^((n^2-1)/4)"),
            subst(divpsi(n),'x,e) == dn(n)*(3*e^2-1)^((n^2-1)/4));
      check(Str("n=",n," j=",j,": A_{n,j} is an integral polynomial of degree <= s with A(0) = 1"),
            (type(A) == "t_POL" || type(A) == "t_INT") && poldegree(A,'d) <= s && denominator(content(A)) == 1 && subst(A,'d,0) == 1);
      check(Str("n=",n," j=",j,": x_n + j d = (1 + j d) (A/B)^2"),
            X + j*'d == (1 + j*'d) * (A/B)^2);
      check(Str("n=",n," j=",j,": homogeneous value at d = infinity"),
            polcoef(A, s, 'd) == if(j == 0, dn(n)*n, 1));
      if (j != 0,
        check(Str("n=",n," j=",j,": ratio A/B = n at the 2-torsion section d = e_j"),
              subst(A,'d,e)/subst(B,'d,e) == n)));
    \\ at the section d = infinity (x = 0) for the middle column the ratio is also n
    check(Str("n=",n,": middle-column ratio n at d = infinity"), polcoef(An(n,0),s,'d)/polcoef(B,s,'d) == n));
}

\\ Coprimality at odd primes: the four resultants that can make A = A_o B_c and
\\ B = A_c B_o share a prime are +- powers of two (homogeneous forms of exact degree s).
twopower(r) = { r = abs(r); r != 0 && r == 2^valuation(r, 2) };
{
  my(pairs = [[1,5],[5,1],[5,7],[7,5],[7,13],[13,7],[1,7],[7,1],[11,5],[5,11],[13,17],[1,13],[17,7]]);
  my(ok = 1, n = 0);
  for (k = 1, #pairs,
    my(o = pairs[k][1], c = pairs[k][2]);
    for (j = -1, 1,
      my(Ao = simplify(An(o,j)), Ac = simplify(An(c,j)), Bo = Bn(o), Bc = Bn(c));
      ok = ok && twopower(polresultant(Ao, Ac, 'd)) && twopower(polresultant(Ao, Bo, 'd))
              && twopower(polresultant(Bc, Ac, 'd)) && twopower(polresultant(Bc, Bo, 'd));
      n++));
  check(Str("Res(A_o,A_c), Res(A_o,B_o), Res(B_c,A_c), Res(B_c,B_o) are +-2^k for ", n, " (pair, column) cases"), ok);
}
\\ Same-index resultant when the index is shared by a prime: Res(A_{n,j}, B_n) for n = 5, 25, 35
{
  my(ok = 1);
  foreach ([5, 7, 25], n, for (j = -1, 1, ok = ok && twopower(polresultant(simplify(An(n,j)), Bn(n), 'd))));
  check("Res(A_{n,j}, B_n) = +-2^k for n = 5, 7, 25 (good reduction of [n] at every odd prime, also p | n)", ok);
}
print(if(FAILED, Str("part2_identities.gp: ", FAILED, " FAILURES"), "part2_identities.gp: all checks passed"));
quit;
