\\ Referee: PART2 §4, the second-order coefficient at a rational square boundary d = 0.
\\ x_n(d) = x([n]R) on E_d is computed from division polynomials; the missing-mark
\\ logarithm divided by sqrt(d) is Z^(-1/2) + d^2 Z^(-5/2)/10 + O(d^4), that of R is 1 + d^2/10.
\\ Check: coefficient of d^2 in their ratio = -alpha beta (U-V)^2 / (10 U V Z0^(5/2)).
default(seriesprecision, 8);
E1 = ellinit([0,0,0,-1,0]);
xmul(n) = { my(f = elldivpol(E1,n), fm = elldivpol(E1,n-1), fp = elldivpol(E1,n+1)); 'x - fm*fp/(4*('x^3-'x)*f^2) };
xn(n) = 'd * subst(xmul(n), 'x, 1/'d) + O('d^8);
FAILED = 0;
test(name, n1, n2, al, be) = {
  my(Z = al*xn(n1) + be*xn(n2), Z0 = polcoef(Z, 0, 'd), U = 1/n1^2, V = 1/n2^2, r = sqrtint(numerator(Z0)), s = sqrtint(denominator(Z0)));
  if (r^2 != numerator(Z0) || s^2 != denominator(Z0), print("skip ", name, ": Z(0) not a square"); return);
  my(z0h = r/s, e = Z/Z0 - 1);                      \\ Z = Z0 (1 + e)
  my(lamZ = (1+e)^(-1/2)/z0h + ('d^2/10)*(1+e)^(-5/2)/z0h^5, ratio = lamZ/(1 + 'd^2/10));
  my(c2 = polcoef(ratio, 2, 'd), want = -al*be*(U-V)^2/(10*U*V*z0h^5));
  my(ok = c2 == want && c2 != 0 && polcoef(ratio,1,'d) == 0);
  print(if(ok, "OK   ", "FAIL "), name, ": d^2 coefficient ", c2, " = formula, nonzero");
  if (!ok, FAILED++);
};
test("(0,5,1): Z = 2x_1 - x_5", 1, 5, 2, -1);
test("(0,5,7): Z = 2x_7 - x_5", 7, 5, 2, -1);
test("(1,0,7): Z = (x_7 + x_1)/2", 7, 1, 1/2, 1/2);
test("(0,13,7): Z = 2x_7 - x_13", 7, 13, 2, -1);
test("(0,29,1): Z = 2x_1 - x_29", 1, 29, 2, -1);
test("(7,0,17): Z = (x_17 + x_7)/2", 17, 7, 1/2, 1/2);
print(if(FAILED, "part2_boundary.gp: FAILURES", "part2_boundary.gp: all checks passed"));
quit;
