\\ Second referee, result 2: the profile (1,0,7).
\\ Everything is recomputed from the definitions in common.gp.
read("common.gp");
P = divpols(8);
n = 7; r2 = (n^2-1)/2;                 \\ degree of psi_7 in x
a0 = apol(P, n, 0);                    \\ monic, x*a0^2 = phi_7
Ad = rev(a0, r2); Bd = rev(P[n], r2);  \\ polynomials in d = 1/x
print("A(0) = ", polcoef(Ad,0), ", B(0) = ", polcoef(Bd,0));
print("A, B even in d: ", Ad == subst(Ad,x,-x) && Bd == subst(Bd,x,-x));
\\ pass to T = d^2
A = sum(k=0, r2/2, polcoef(Ad,2*k)*T^k); B = sum(k=0, r2/2, polcoef(Bd,2*k)*T^k);
print("deg_T A = ", poldegree(A), ", deg_T B = ", poldegree(B));
\\ definition check: d*R_7(1/d) = (A(d^2)/B(d^2))^2 on all residues
{chk = 1; forprime(p = 11, 60, for(d0 = 1, p-1, my(xx = Mod(1/d0, p), ps = subst(P[n], x, xx));
   if(ps != 0, my(R7 = subst(phipol(P,n), x, xx)/ps^2);
     if(d0*R7 != (subst(A,T,Mod(d0,p)^2)/subst(B,T,Mod(d0,p)^2))^2, chk = 0))));}
print("d*R_7(1/d) = (A/B)^2 on all residues, primes 11..59: ", chk);
\\ group-law check on the twist E_d over F_p: R = (1, l*r), l^2 = 1-d, r^2 = 1+d
{cnt = 0; bad = 0; forprime(p = 11, 200, for(d0 = 1, p-1, if(kronecker(1-d0,p)==1 && kronecker(1+d0,p)==1,
   my(E = ellinit([-Mod(d0,p)^2, 0]), y0 = sqrt(Mod(1-d0,p))*sqrt(Mod(1+d0,p)), Q = ellmul(E, [Mod(1,p), y0], 7));
   if(Q != [0], cnt++; my(b = subst(B,T,Mod(d0,p)^2)); if(b == 0 || Q[1] != (subst(A,T,Mod(d0,p)^2)/b)^2, bad++)))));}
print("x([7]R) = (A/B)^2 by ellmul on E_d over F_p, p<200: ", cnt, " cases, mismatches ", bad);

\\ homogeneous resultant of A, B: coprimality of the integer values at odd primes
res = polresultant(A, B, T);
{print("Res_T(A,B) = ", if(res<0,"-",""), "2^", valuation(res,2), " * ", abs(res)/2^valuation(res,2),
      " ; leading coefficients ", pollead(A), ", ", pollead(B), " (both of degree 12: this is the homogeneous resultant)");}

\\ Gaussian factorisation
i = Mod(y, y^2+1);
G = (A + i*B)/(-1 + i);
pi5 = 1 + 2*i; pib = 1 - 2*i;
F1 = T - pi5;
F2 = pib*T - 1;
F3 = pib*(T^5 + (7+6*i)*T^4 - (30+40*i)*T^3 + (38+4*i)*T^2 + (-3+24*i)*T) - 1;
F4 = T^5 + (-45+30*i)*T^4 - (46+72*i)*T^3 + (110+20*i)*T^2 + (-19-8*i)*T - pi5;
print("(A+iB)/(-1+i) == -F1 F2 F3 F4 : ", G == -F1*F2*F3*F4);
print("independent factorisation over Q(i), degrees of the irreducible factors: ", apply(v->poldegree(v), nffactor(nfinit(y^2+1), subst(lift(G),T,x))[,1]~));
print("values at T = pi: F2, F3, F4 = ", lift(subst(F2,T,pi5)), ", ", lift(subst(F3,T,pi5)), ", ", lift(subst(F4,T,pi5)), "   (1024*pi = ", lift(1024*pi5), ")");
print("norms of F_j(pi), j=2,3,4: ", vector(3, j, factor(norm(subst([F2,F3,F4][j],T,pi5)))));

\\ dyadic statements: residues of u^2 - pi v^2 for 8 | u, v odd
{ok = 1; forstep(u = 0, 56, 8, forstep(v = 1, 7, 2, my(z = lift(u^2 - pi5*v^2));
   if(polcoef(z,0) % 8 != 7 || polcoef(z,1) % 8 != 6, ok = 0)));}
print("u^2 - pi v^2 = -1 - 2i mod 8 for 8|u, v odd: ", ok);
{S = Set(); for(a=0,7, for(b=0,7, if((a+b)%2, S = setunion(S, Set([[(a^2-b^2)%8, (2*a*b)%8]])))));}
print("squares of odd-norm Gaussian integers mod 8 (re, im): ", S);
{print("-pi = (7,6) square mod 8: ", setsearch(S,[7,6])>0, "; -pi/i = -2+i = (6,1): ", setsearch(S,[6,1])>0,
      "; -1 = (7,0): ", setsearch(S,[7,0])>0, "; -1/i = i = (0,1): ", setsearch(S,[0,1])>0);}
print("admissible finite residues of d mod 5 (1+d, 1-d both squares mod 5): ", select(d->issquare(Mod(1+d,5)) && issquare(Mod(1-d,5)), [0..4]));

\\ the elliptic curve
E = ellinit([0,-10,0,125,0]);
print("E: Y^2 = X(X^2-10X+125): disc = ", factor(E.disc), ", conductor = ", ellglobalred(E)[1], ", torsion = ", elltors(E));
print("ellrank (2-descent bounds [lower, upper, ...]): ", ellrank(E));
print("analytic rank and leading value: ", ellanalyticrank(E));
print("reduction orders: #E(F_3) = ", ellcard(E,3), ", #E(F_7) = ", ellcard(E,7), ", #E(F_11) = ", ellcard(E,11));
\\ by hand: the 2-isogeny descent on the dual, exhaustive residues
{my(sq = 0, zr = 0); foreach([2,10], b1, for(U=0,15, for(V=0,15, if(U%2 || V%2,
    my(w = (b1*U^4 + 20*U^2*V^2 - (400/b1)*V^4) % 16); if(w == 0, zr++, if(issquare(Mod(w,16)), sq++))))));
 print("b1 = 2, 10: primitive (U,V) mod 16 with value a nonzero square mod 16: ", sq, "; with value 0 mod 16: ", zr);}
{my(c = 0); for(U=0,4, for(V=0,4, if(U || V, if((U^4 + 4*U^2*V^2 - 16*V^4) % 5 == 0, c++)))); print("b1 = 5: nonzero (U,V) mod 5 with U^4+4U^2V^2-16V^4 = 0 mod 5: ", c);}
print("(X,Y) = (5d^2, 25dz), z^2 = (d^4-2d^2+5)/5 lies on E: ", (25*x)^2*(x^4-2*x^2+5)/5 == subst(X*(X^2-10*X+125), X, 5*x^2));
print("N(d^2 - pi) = d^4 - 2 d^2 + 5: ", (x^2 - pi5)*(x^2 - pib) == x^4 - 2*x^2 + 5);
quit;
