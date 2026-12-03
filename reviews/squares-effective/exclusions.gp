\\ Referee checks of the three preliminary exclusions and of the corollary constants
\\ in squares/effective/REPORT.md.  Run: nice -n 19 gp -q -f reviews/squares-effective/exclusions.gp < /dev/null
default(realprecision, 40);
check(ok, label) = if(!ok, error(label));

\\ ---- (1,1,2): group progression P-Q, P, P+Q; u = x(P), v = x(Q), z = v/u, k = D/u ----
\\ sum and product of x(P+Q), x(P-Q) on y^2 = x^3 - D^2 x
sig(u,v,D) = 2*(u+v)*(u*v - D^2)/(u-v)^2;
pro(u,v,D) = (u*v + D^2)^2/(u-v)^2;
{
  my(E = ellinit([0,0,0,-6^2,0]), P = [-3,9], Q = [12, 36], A, B);
  check(ellisoncurve(E,P) && ellisoncurve(E,Q), "test points");
  A = elladd(E,P,Q)[1]; B = ellsub(E,P,Q)[1];
  check(A + B == sig(P[1],Q[1],6) && A*B == pro(P[1],Q[1],6), "sum/product formulas");
  \\ case A (group midpoint P is the abscissa midpoint): sigma = 2u  <=>  z(3 - k^2) = 1 + k^2
  my(sA = numerator(sig(1,z,k) - 2), lhsA = z*(3-k^2) - (1+k^2));
  check(sA/lhsA == -2 || sA/lhsA == 2 || sA == -2*lhsA || sA == 2*lhsA || simplify(sA/lhsA) == -2, Str("case A ", sA));
  \\ case B (an endpoint of the group progression is the abscissa midpoint):
  \\ (u + X2 - 2 X1)(u + X1 - 2 X2) = u^2 - u sigma - 2 sigma^2 + 9 pi = 0
  my(F = numerator(1 - sig(1,z,k) - 2*sig(1,z,k)^2 + 9*pro(1,z,k)),
     G = (z*(3-k^2) - (1+k^2))^2 - 36*z*(1-k^2)*(z^2-k^2), q = F/G);
  check(type(q) != "t_RFRAC" && poldegree(q, z) <= 0 && poldegree(q, k) <= 0, Str("case B ", q));
  print("(1,1,2): sum/product formulas, case A and case B equations verified; ratio case B = ", q);
};
\\ 3-adic valuations: z a nonzero square, v_3(k) >= 1 => LHS and RHS of case B have different valuations
{
  my(cnt = 0, z, k, L, Rr, h);
  setrand(7);
  for(t = 1, 20000,
    h = 2*(random(9) - 6);                    \\ even valuation of z, from -12 to 4
    z = 3^h * ((1 + random(500))/(1 + random(500)))^2 * if(random(2), 1, 4);
    if(valuation(z,3) != h, next);
    k = 3^(1 + random(4)) * (1 + random(1000))/(1 + 3*random(300) + 1);
    if(valuation(k,3) < 1 || k^2 == 1 || z^2 == k^2, next);
    L = (z*(3-k^2) - (1+k^2))^2; Rr = 36*z*(1-k^2)*(z^2-k^2);
    check(valuation(L,3) != valuation(Rr,3), "case B valuations");
    \\ case A: z(3-k^2) = 1+k^2 forces v_3(z) = -1
    check(valuation((1+k^2)/(3-k^2), 3) == -1, "case A valuation");
    cnt++);
  print("(1,1,2): 3-adic valuation mismatch confirmed on ", cnt, " random samples");
  \\ 1 +- k both rational squares => v_3(k) >= 1 (residues mod 3 of units)
  forstep(kk = -200, 200, 1, for(den = 1, 30,
    my(kq = kk/den); if(kq == 0 || kq == 1 || kq == -1, next);
    if(issquare(1+kq) && issquare(1-kq), check(valuation(kq,3) >= 1, "1 +- k squares"))));
};

\\ ---- (1,2,3): order-3 reduction, chi_12 of ordinates, sign exhaustion ----
{
  my(E = ellinit([0,0,0,-dd^2,0]), psi3 = elldivpol(E, 3));
  check(psi3 == 3*x^4 - 6*dd^2*x^2 - dd^4, Str("3-division polynomial ", psi3));
  check((dd^2 + 3*x^2)^2 - 12*x^4 == -(3*x^4 - 6*dd^2*x^2 - dd^4), "identity");
  \\ primitive progressions a^2, b^2, c^2: |abc| = +-1 mod 12 (chi_12 = 1)
  my(cnt = 0, a, b, c);
  for(r = 1, 300, for(s = 1, 300,
    if(gcd(r,s) != 1 || (r+s) % 2 == 0, next);
    a = r^2 - s^2 - 2*r*s; c = r^2 - s^2 + 2*r*s; b = r^2 + s^2;
    if(a == 0 || c == 0, next);
    check(a^2 + c^2 == 2*b^2 && gcd(gcd(a,b),c) == 1, "primitive progression");
    check(abs(a*b*c) % 12 == 1 || abs(a*b*c) % 12 == 11, "chi_12 = 1");
    check(Mod(a*b*c, 12) == 1 || Mod(r,2) == 0, "signed product 1 mod 12 for r odd");
    cnt++));
  print("(1,2,3): psi_3 identity; chi_12(abc) = 1 on ", cnt, " primitive progressions");
  \\ sign exhaustion: at 3 the aligned pattern must have C = 0 mod 3 and (C = 0 => 3 | Delta);
  \\ at 2 the aligned pattern must have C = 0 mod 4; the relative orientation of the lines with
  \\ coefficients 1 and 3 is the same at 2 and at 3.
  my(perms = [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]], bad = 0, c3, c2, i1, i3);
  foreach(perms, q,
    i1 = select(t -> t == 1, q, 1)[1]; i3 = select(t -> t == 3, q, 1)[1];
    forvec(e = vector(3, t, [0,1]),
      c3 = vector(3, t, (-1)^e[t]*q[t]);
      my(C3 = vecsum(c3)); if(C3 % 3 || (C3 == 0 && (c3[3]-c3[1]) % 3), next);
      forvec(f = vector(3, t, [0,1]),
        c2 = vector(3, t, (-1)^f[t]*q[t]);
        if(sign(c2[i1]*c2[i3]) != sign(c3[i1]*c3[i3]), next);
        if(vecsum(c2) % 4 == 0, bad++))));
  check(bad == 0, "(1,2,3) sign exhaustion");
  print("(1,2,3): sign exhaustion over all 6 orderings and all sign patterns: no admissible pattern");
};

\\ ---- corollary constants and table ----
{
  my(c19 = 2/sqrt(3)*(1 + log(2)/(2*log(19))), c7 = 2/sqrt(3)*(1 + log(2)/(7*log(sqrt(1201)) - log(2))), cc = 2/sqrt(3));
  printf("constants: e>=19: %.6f (report 1.291); seventh power: %.6f (report 1.188); class only: %.6f\n", c19, c7, cc);
  check(c19 < 1.291 && c7 < 1.188, "constants");
  \\ e >= 19: nine distinct odd roots prime to 3 => largest >= 25, cells < 2e^2
  my(r = select(t -> t % 2 && t % 3, [1..25])); check(#r == 9 && r[9] == 25 && 25^2 < 2*18^2 && 25^2 >= 2*17^2, "e >= 18, hence e >= 19 (odd, prime to 3)");
  my(dl = [1/50,1/40,1/35,1/34,1/32,1/31,1/30,1/24,1/20,1/16,1/12,1/10,1/8,1/5,1/4],
     rep = [[64,59,57],[51,47,46],[45,41,40],[43,40,39],[41,38,36],[40,36,35],[38,35,34],[30,28,27],[25,23,23],[20,19,18],[15,14,13],[12,11,11],[10,9,9],[6,5,5],[5,4,4]]);
  for(t = 1, #dl,
    my(row = [ceil(1.291/dl[t]) - 1, ceil(1.188/dl[t]) - 1, ceil(2/(sqrt(3)*dl[t])) - 1]);
    check(row == rep[t], Str("table row ", dl[t], " ", row, " vs ", rep[t])));
  print("corollary table: all 15 rows reproduced");
  printf("thresholds: 1.291/41 = %.5f, 1.188/41 = %.5f, 2/(41 sqrt 3) = %.5f\n", 1.291/41, 1.188/41, 2/(41*sqrt(3)));
  \\ remark: lower bound on e for a (2,2) board from the sieve + Programme B + L_old + Heard's list
  my(Lold(n) = my(b = 4*n*(6/gcd(6,n))^2); log((b+1)^2 + b^2)/16, mu = 100.);
  foreach([34,41,65,137,138,145], n, mu = min(mu, 4*Lold(n)));
  forsquarefree(N = 151, 200000, mu = min(mu, 4*Lold(N[1])));
  my(mu0 = 100.); forsquarefree(N = 1, 200000, mu0 = min(mu0, 4*Lold(N[1])));
  foreach([40, 74], B,
    my(le = (B+1)*mu*sqrt(3)/2 - log(2)/2, le0 = (B+1)*mu0*sqrt(3)/2 - log(2)/2);
    printf("sieve bound %d: min 4 L_old over admissible classes = %.4f; a (2,2) board forces log e > %.3f, e > 10^%.2f; without Heard's list (min 4 L_old = %.4f): e > 10^%.2f\n",
           B, mu, le, le/log(10), mu0, le0/log(10)));
};
quit;
