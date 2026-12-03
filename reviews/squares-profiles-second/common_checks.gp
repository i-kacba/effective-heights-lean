\\ Second referee: checks of the division-polynomial code in common.gp and of the facts (M1), (M2)
\\ of REVIEW.md, section 1.3, on the fixed model Y^2 = X^3 - X.
\\ Run from this directory:  gp -fq -s 400M common_checks.gp < /dev/null    (about 3 minutes)
read("common.gp");
P = divpols(14);
E = ellinit([-1, 0]);
{my(ok = 1); forstep(n = 1, 13, 2, if(P[n] != elldivpol(E, n), ok = 0));
 print("odd psi_n equal the library division polynomials, n <= 13: ", ok);}
\\ (M1): x([n]P) = phi_n/psi_n^2, against the group law over F_10007
{my(p = 10007, Ep = ellinit([-1, 0], p), cnt = 0, bad = 0);
 for(x0 = 2, 400, my(y2 = (x0^3 - x0) % p);
   if(kronecker(y2, p) == 1, my(y0 = lift(sqrt(Mod(y2, p))));
     forstep(n = 3, 13, 2, my(Q = ellmul(Ep, [x0, y0], n));
       if(Q != [0], cnt++; if(subst(phipol(P, n), x, Mod(x0, p))/subst(P[n], x, Mod(x0, p))^2 != Q[1], bad++)))));
 print("(M1) x([n]P) = phi_n/psi_n^2 on ", cnt, " (point, n) pairs modulo 10007, mismatches: ", bad);}
\\ (M2): Res(phi_n, psi_n^2) is a power of 2 (the discriminant of the model is 64)
{forstep(n = 3, 11, 2, my(r = polresultant(phipol(P, n), P[n]^2));
   print("(M2) n = ", n, ": Res(phi_n, psi_n^2) = 2^", valuation(r, 2), " * ", r/2^valuation(r, 2), "   [n^2 (n^2 - 1) = ", n^2*(n^2 - 1), "]"));}
\\ duplication identities on y^2 = x^3 - D^2 x used in section 1.2
{my(X = 'X, D = 'D, y2 = X^3 - D^2*X, x2 = (X^2 + D^2)^2/(4*y2));
 print("x(2Q) - e = (((x - e)^2 - (3 e^2 - D^2))/(2y))^2 for e = 0, D, -D: ",
   vector(3, k, my(e = [0, D, -D][k]); x2 - e == ((X - e)^2 - (3*e^2 - D^2))^2/(4*y2)));}
\\ the dyadic step applied to the two other placements of the pair (1,5)
read("descent.gp");
{my(D1 = decode([0, 1, 5]), D2 = decode([1, 0, 5]));
 print("unit classes compatible modulo 8: (0,1,5): ", dyadic_adj(D1[4], D1[5]), ";  (1,0,5): ", dyadic_end(D2[4], D2[5]), ";  (0,5,1): ", dyadic_adj(1, 5));}
quit;
