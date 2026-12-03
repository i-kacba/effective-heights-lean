\\ Direct check of the moduli in Proposition 1 of squares/depth/REPORT.md (no relation involved).
\\ Boards over Z_p with m = 1: d prime to p or divisible by p, s = v_p(S) = 1, 2, 3, unit central ordinate.
\\   (a)  v(z(T_i)) = s,   z(T_i) = i S/(y_i' + y_0)  mod p^(3s)
\\   (b)  z(T_+) - z(T_-) = S/y_0  mod p^(3s),   z(T_+) + z(T_-) = -f'(m) S^2/(4 y_0^3)  mod p^(4s)
\\   (c)  z([c_-]T_- + [c_+]T_+) = (S/(2 y_0)) (Delta - Sigma f'(m) S/(4 y_0^2))  mod p^(3s + min(s, v(Delta)))
\\        for all integers |c_-|, |c_+| <= 7.
\\ Run from the repository root:   gp -q squares/depth/secant.gp < /dev/null

default(parisizemax, 1000000000);
nfail = 0; cnt = vector(4);
fail(msg) = { nfail++; if(nfail < 30, print("FAIL ", msg)); };

padd(P, Q, D2) =
{
  my(dx, l, x3);
  if(#P == 1, return(Q)); if(#Q == 1, return(P));
  dx = P[1] - Q[1];
  if(dx == 0,
    if(P[2] + Q[2] == 0, return([0]));
    l = (3*P[1]^2 - D2)/(2*P[2]),
    l = (P[2] - Q[2])/dx);
  x3 = l^2 - P[1] - Q[1];
  [x3, l*(P[1] - x3) - P[2]]
};
pneg(P) = if(#P == 1, P, [P[1], -P[2]]);
pmul(P, k, D2) =
{
  my(R = [0], Q = if(k < 0, pneg(P), P)); k = abs(k);
  while(k, if(k % 2, R = padd(R, Q, D2)); Q = padd(Q, Q, D2); k \= 2);
  R
};
pz(R) = if(#R == 1, 0, -R[1]/R[2]);
geq(x, p, n) = (x == 0) || (valuation(x, p) >= n);

board(p, d, S) =
{
  my(PREC = 120, D2 = d^2, P = vector(3), s = valuation(S, p));
  for(i = -1, 1, for(j = -1, 1,
    my(c = 1 + i*S + j*d + O(p^PREC));
    if(valuation(c, p) > 0 || !issquare(c), return)));
  for(i = 1, 3, my(x = 1 + (i - 2)*S + O(p^PREC)); P[i] = [x, sqrt(x*(x^2 - D2))]);
  my(y0 = P[2][2], fp = 3 - D2);
  for(i = 1, 3, if(valuation(P[i][2] - y0, p) < 1, P[i] = pneg(P[i])));
  my(T = vector(3, i, padd(P[i], pneg(P[2]), D2)), zm = pz(T[1]), zp = pz(T[3]));
  cnt[1]++;
  forstep(i = 1, 3, 2,
    my(z = pz(T[i]));
    if(valuation(z, p) != s || !geq(z - (i - 2)*S/(P[i][2] + y0), p, 3*s), fail(Str("(a) p=", p, " d=", d, " S=", S))));
  if(!geq(zp - zm - S/y0, p, 3*s), fail(Str("(b) difference, p=", p, " d=", d, " S=", S)));
  if(!geq(zp + zm + fp*S^2/(4*y0^3), p, 4*s), fail(Str("(b) sum, p=", p, " d=", d, " S=", S)));
  cnt[2]++;
  my(Mm = vector(15, k, pmul(T[1], k - 8, D2)), Mp = vector(15, k, pmul(T[3], k - 8, D2)));
  for(a = -7, 7, for(b = -7, 7,
    if(a == 0 && b == 0, next);
    my(R = padd(Mm[a + 8], Mp[b + 8], D2), De = b - a, Su = a + b);
    my(want = (S/(2*y0))*(De - Su*fp*S/(4*y0^2)), md = 3*s + if(De == 0, s, min(s, valuation(De, p))));
    cnt[3]++;
    if(!geq(pz(R) - want, p, md), fail(Str("(c) p=", p, " d=", d, " S=", S, " c=", [a, b], " got ", valuation(pz(R) - want, p), " need ", md)))));
};

{
  forprime(p = 3, 47,
    for(k = 1, 3, for(u = 1, 2,
      \\ good reduction (d prime to p, p >= 5) and the cusp (p | d)
      for(d = 1, p + 2, if(p > 3 || d % 3 == 0, board(p, d, u*p^k)));
      board(p, p, u*p^k); board(p, 2*p^2, u*p^k))));
  print("boards over Z_p with unit central ordinate: ", cnt[1], " (primes 3..47, s = 1, 2, 3, good and cusp reduction)");
  print("(a), (b) checked on all of them; (c) on ", cnt[3], " pairs of coefficients");
  print("failures: ", nfail);
  if(nfail, quit(1));
}
quit
