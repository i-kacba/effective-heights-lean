\\ Second referee, result 1 (profile (0,5,1)), part 1: the curve H from the definitions,
\\ its basic invariants, its rational points, and the point counts over F_3^j.
\\ Run from this directory:  gp -fq -s 400M result1_curve.gp < /dev/null
read("common.gp");
P = divpols(6);
n = 5; r2 = (n^2-1)/2;
a0 = apol(P, n, 0);
Ad = rev(a0, r2); Bd = rev(P[n], r2);
print("A(0) = ", polcoef(Ad,0), ", B(0) = ", polcoef(Bd,0), "; even in d: ", Ad == subst(Ad,x,-x) && Bd == subst(Bd,x,-x));
A = sum(k=0, r2/2, polcoef(Ad,2*k)*T^k); B = sum(k=0, r2/2, polcoef(Bd,2*k)*T^k);
print("A = ", A); print("B = ", B);
{print("authors' factored forms agree: ", A == (5*T^2-2*T+1)*(T^4-12*T^3-26*T^2+52*T+1) &&
                                         B == (T^2-2*T+5)*(T^4+52*T^3-26*T^2-12*T+1));}
\\ definition check by the group law on E_d over F_p: R = (1, l r), x([5]R) = (A/B)^2
{cnt = 0; bad = 0; forprime(p = 7, 200, for(d0 = 1, p-1, if(kronecker(1-d0,p)==1 && kronecker(1+d0,p)==1,
   my(E = ellinit([-Mod(d0,p)^2, 0]), y0 = sqrt(Mod(1-d0,p))*sqrt(Mod(1+d0,p)), Q = ellmul(E, [Mod(1,p), y0], 5));
   if(Q != [0], cnt++; my(b = subst(B,T,Mod(d0,p)^2)); if(b == 0 || Q[1] != (subst(A,T,Mod(d0,p)^2)/b)^2, bad++)))));}
print("x([5]R) = (A/B)^2 by ellmul on E_d over F_p, p < 200: ", cnt, " cases, mismatches ", bad);
print("Res_T(A,B) = ", factor(polresultant(A, B, T)), "  (deg A = deg B = 6)");

f = 2*B^2 - A^2;
print("f = 2B^2 - A^2 = ", f);
print("deg f = ", poldegree(f), ", leading coefficient ", pollead(f), ", f(0) = ", subst(f,T,0));
print("irreducible over Q: ", polisirreducible(f));
print("disc f = ", factor(poldisc(f)));
print("number of real roots: ", polsturm(f));
print("factorisation of f modulo 3 (degrees): ", factormod(f, 3)[,1]~ , "  degrees ", apply(poldegree, factormod(f,3)[,1]~));
print("f mod 3 squarefree of degree 12: ", poldegree(gcd(Mod(1,3)*f, Mod(1,3)*deriv(f,T))) == 0 && poldegree(Mod(1,3)*f) == 12);
\\ sqrt2 in L and the two conjugate sextics
print("-(A + sqrt2 B)(A - sqrt2 B) = f: ", -(A + Mod(y, y^2-2)*B)*(A - Mod(y,y^2-2)*B) == f);
print("factorisation of f over Q(sqrt2), degrees: ", apply(poldegree, nffactor(nfinit(y^2-2), subst(f,T,x))[,1]~));
\\ rational points
pts = [[0,7],[1,64],[4,23183],[-1,512]];
foreach(pts, pt, print("f(", pt[1], ") = ", subst(f,T,pt[1]), " = ", pt[2], "^2 : ", subst(f,T,pt[1]) == pt[2]^2, ";  (T,Y) mod 3 = ", [pt[1] % 3, pt[2] % 3]));
print("hyperellratpoints(f, 5000) abscissae: ", Set(apply(v -> v[1], hyperellratpoints(subst(f,T,x), 5000))));

\\ point counts over F_{3^j}, j = 1..5, by enumeration; two points at infinity when the leading
\\ coefficient (-23 = 1 mod 3) is a square.
{Nj = vector(5);
 for(j = 1, 5,
   my(q = 3^j, g = ffgen([3, j], 'w), cntp = 0, fq = f*g^0, ord = (q-1)/2, el);
   \\ enumerate the field: 0 and the powers of a primitive element
   my(pr = ffprimroot(g));
   el = pr^0;
   my(v0 = subst(fq, T, 0*g)); cntp += if(v0 == 0, 1, if(v0^ord == 1, 2, 0));
   for(k = 1, q-1, my(v = subst(fq, T, el)); cntp += if(v == 0, 1, if(v^ord == 1, 2, 0)); el *= pr);
   Nj[j] = cntp + 2);
 print("#H(F_3^j), j = 1..5: ", Nj);}
\\ Newton identities: s_j = 3^j + 1 - N_j = sum of the j-th powers of the ten Frobenius eigenvalues
{s = vector(5, j, 3^j + 1 - Nj[j]); a = vector(11); a[1] = 1;
 for(k = 1, 5, a[k+1] = -sum(i = 1, k, s[i]*a[k-i+1])/k);
 for(k = 0, 4, a[10-k+1] = 3^(5-k)*a[k+1]);
 Lpol = sum(k = 0, 10, a[k+1]*x^k);
 print("L-polynomial at 3: ", Lpol);
 print("#J(F_3) = L(1) = ", subst(Lpol, x, 1), " = ", factor(subst(Lpol, x, 1)));}
print("library cross-check hyperellcharpoly(f mod 3), reversed: ", polrecip(hyperellcharpoly(Mod(1,3)*subst(f,T,x))) == Lpol);
quit;
