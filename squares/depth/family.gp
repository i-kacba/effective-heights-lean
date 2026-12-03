\\ The depth inequality on the two-support family of squares/sector23/PART2.md, section 5:
\\   P = (145^2, 127*145*161) on E_d, d = 4896,  P_0 = P,  P_+ = [q]P,  X = x([q]P) = a^2/b^2,
\\   m = 145^2 b^2,  D = d b^2,  S = (X - 145^2) b^2,   relation  q P_0 - P_+ = O.
\\ The reflected row is not used: the statements below concern the two rational rows only.
\\
\\ For each odd q it checks, in exact arithmetic,
\\   (i)   every odd prime p of S prime to D with unit central ordinate has a phase eta = +-1 with
\\         y([q]P) = eta y(P) mod p, and [q - eta]P lies at formal depth >= v_p(S)   (section 1.2);
\\         at a prime of the central ordinate with 0 < l < s, p^(s-l) divides q - eta (section 1.3);
\\   (ii)  hence N_eta := prod_{eta_p = eta} p^{v_p(S)} divides the denominator root of x([q - eta]P);
\\   (iii) N_+ N_- times the remaining part (primes of D, of the contents g'_j, nonunit primes) is |S|;
\\ and prints, numerically, the two sides of the depth inequality
\\         log N_eta  <=  (q - eta)^2 hhat(P)        (K_D and the shared primes are bounded here)
\\ together with their difference, which is the archimedean and bad-prime local height of [q - eta]P.
\\
\\ Run from the repository root:   gp -q squares/depth/family.gp < /dev/null

default(parisizemax, 2000000000);
default(realprecision, 38);
nfail = 0; nonunit = 0;
fail(msg) = { nfail++; print("FAIL ", msg); };

{
  my(d = 4896, x0 = 145^2, E = ellinit([-d^2, 0]), P = [x0, 127*145*161], hP = ellheight(E, P)/2);
  if(!ellisoncurve(E, P), fail("point"));
  print("hhat(P) = ", precision(hP, 12), "   (1/2) log 4896 = ", precision(log(d)/2, 12));
  print("  q   log e      K_S/log e   eta   log N_eta    (q-eta)^2 hhat(P)   slack     slack/log e");
  forstep(q = 3, 23, 2,
    my(Q = ellmul(E, P, q), X = Q[1], b = sqrtint(denominator(X)), S = (X - x0)*b^2, D = d*b^2, m = x0*b^2);
    if(denominator(S) != 1 || gcd(b, S) != 1, fail("integrality"));
    my(Sa = abs(S), N = [1, 1], other = 1, f = factor(Sa, 10^7), cof = 1, y0 = P[2]*b^3, yq = Q[2]*b^3);
    \\ only the primes found below the trial bound are classified; the cofactor is treated at the end
    for(k = 1, matsize(f)[1],
      my(p = f[k, 1], s = f[k, 2]);
      if(!isprime(p), cof *= p^s; next);
      if(p == 2 || d % p == 0, other *= p^s; next);
      my(l = vecmax(vector(3, j, valuation(x0 + (j - 2)*d, p))));
      if(l >= s, other *= p^s; next);              \\ absorbed by the contents g'_j: no depth
      if(l > 0,
        \\ nonunit ordinate, 0 < l < s (section 1.3): p^(s-l) divides q - eta
        my(eta = if(valuation(yq - y0, p) > l/2, 1, -1));
        if(valuation(yq - eta*y0, p) != s - l/2, fail(Str("nonunit alignment, q=", q, " p=", p)));
        if(valuation(q - eta, p) < s - l, fail(Str("nonunit: p^(s-l) does not divide q - eta, q=", q, " p=", p)));
        nonunit++; other *= p^s; next);
      my(eta = if((yq - y0) % p == 0, 1, if((yq + y0) % p == 0, -1, 0)));
      if(eta == 0, fail(Str("no phase, q=", q, " p=", p)); next);
      N[if(eta == 1, 1, 2)] *= p^s);
    \\ the cofactor (large primes) is split by gcd with the two denominators
    for(i = 1, 2,
      my(eta = if(i == 1, 1, -1), R = ellmul(E, P, q - eta), B = sqrtint(denominator(R[1])));
      my(g = gcd(cof, B)); N[i] *= g;
      if(B % N[i] != 0, fail(Str("N_eta does not divide the denominator root of [q - eta]P, q=", q)));
      for(k = 1, matsize(f)[1], my(p = f[k, 1]);
        if(isprime(p) && N[i] % p == 0 && valuation(B, p) < valuation(Sa, p), fail("depth below v_p(S)"))));
    if(N[1]*N[2]*other != Sa, fail(Str("phases do not exhaust S, q=", q, " ratio ", Sa/(N[1]*N[2]*other))));
    my(L = log(145*b), gp0 = vector(3, j, gcd(Sa, m + (j - 2)*D)), KS = log(Sa/vecprod(gp0))/2);
    for(i = 1, 2,
      my(eta = if(i == 1, 1, -1), lhs = log(N[i]), rhs = (q - eta)^2*hP);
      if(lhs > rhs, fail("depth inequality"));
      print("  ", q, "  ", precision(L, 9), "  ", precision(KS/L, 6), "   ", eta, "   ", precision(lhs, 9), "   ", precision(rhs, 9), "   ", precision(rhs - lhs, 6), "   ", precision((rhs - lhs)/L, 4))));
  print("nonunit primes with 0 < l < s met: ", nonunit);
  print("failures: ", nfail);
  if(nfail, quit(1));
}
quit
