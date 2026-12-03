\\ Second referee, result 5: the family (a,0,b), a^2 + b^2 = 2*5^(2k), k >= 1.
\\ (A) k = 1, 2: the polynomials U, V in T = d^2 from the definitions, exact division of the
\\     first-descent factor by T - pi (pi = 1 + 2i), the cofactor value G(pi), its norm.
\\ (B) k = 1..KMAX: the same values H(pi), F'(pi) = G(pi), H'(pi) computed pointwise, with exact
\\     Gaussian dual numbers and a memoised division-polynomial recurrence (no polynomials).
\\ (C) the identities that locate the root: x(2P) = -x(P) <=> T^2 - 2T + 5 = 0, and the local
\\     statements at 5 and 2 that do not depend on k.
\\ Run from this directory:  gp -fq -s 2G result5.gp < /dev/null
read("common.gp");
KMAX = 4;
pi5 = 1 + 2*I;
{pairof(k) = my(z = (1 + I)*pi5^(2*k), v = vecsort([abs(real(z)), abs(imag(z))]));
  if(v[1]^2 + v[2]^2 != 2*5^(2*k) || gcd(v[1], v[2]) != 1 || v[1] % 2 == 0 || v[2] % 2 == 0, error("pair"));
  v;}
print("pairs (a,b), k = 1..", KMAX, ": ", vector(KMAX, k, pairof(k)));
dl(n) = (-1)^((n - 1)/2);
toT(p) = sum(k = 0, poldegree(p)\2, polcoef(p, 2*k)*T^k);
supp25(z) = my(n = abs(z), e2 = valuation(n, 2), e5); n /= 2^e2; e5 = valuation(n, 5); n /= 5^e5; [e2, e5, n];

\\ ---------------------------------------------------------------------------------------
\\ (C) the root T = 1 +- 2i
{my(x2 = (x^2 + 1)^2/(4*(x^3 - x)));     \\ x(2P) on Y^2 = X^3 - X
 print("(C) numerator of x(2P) + x(P): ", numerator(x2 + x), "  [= 5x^4 - 2x^2 + 1, i.e. T^2 - 2T + 5 with T = 1/x^2]");}
{my(P = divpols(6), B5 = toT(rev(P[5], 12)));
 print("(C) B_5 = ", factor(B5), ";  over Q(i) the degrees are ", apply(poldegree, nffactor(nfinit(y^2 + 1), subst(B5, T, x))[,1]~));}
\\ at 5: u^2 - pi v^2 modulo pibar = 1 - 2i (residue field F_5, i -> 3) and modulo pi (i -> 2)
{my(zb = 0, zp = List());
 for(u = 0, 4, for(v = 0, 4, if(u || v,
   if((u^2 - (1 + 2*3)*v^2) % 5 == 0, zb++);
   if((u^2 - (1 + 2*2)*v^2) % 5 == 0, listput(zp, [u, v])))));
 print("(C) nonzero (u,v) mod 5 with u^2 - pi v^2 = 0 mod pibar: ", zb, ";  mod pi: ", Vec(zp), "  (only u = 0)");}

\\ ---------------------------------------------------------------------------------------
\\ (A) exact polynomials for k = 1, 2
{exact(k) =
  my(ab = pairof(k), a = ab[1], b = ab[2], P = divpols(b + 1), AB = Map(), U, V, H, F, G, eps, t0 = getabstime());
  foreach([a, b], n,
    my(r2 = (n^2 - 1)/2, Bd = rev(P[n], r2), Ad, q);
    if(n == 1, Ad = 1 + 0*x,
      q = phipol(P, n) \ x;                               \\ (phi_n - 0*psi_n^2)/(x - 0)
      if(phipol(P, n) % x != 0, error("phi_n not divisible by x"));
      Ad = truncate(sqrt(rev(q, 2*r2) + O(x^(r2 + 1))));   \\ A_{n,0}(d), from the definition
      if(polcoef(Ad, 0) != 1, Ad = -Ad);
      if(Ad^2 != rev(q, 2*r2), error("square root")));
    if(Ad != dl(n)*P[n], error("A_{n,0}(d) differs from delta_n psi_n(d)"));
    mapput(AB, n, [toT(Ad), toT(Bd)]));
  U = mapget(AB, a)[1]*mapget(AB, b)[2]; V = mapget(AB, b)[1]*mapget(AB, a)[2];
  H = U^2 + V^2;
  print("(A) k = ", k, ", (a,b) = ", ab, ": A_{n,0}(d) = delta_n psi_n(d) for n = a, b;  deg_T U = ", poldegree(U), ", deg_T V = ", poldegree(V),
        ", deg_T H = ", poldegree(H), " = c^2 - 1: ", poldegree(H) == 5^(2*k) - 1, ", lc(H) = a^2 + b^2: ", pollead(H) == a^2 + b^2,
        ", (U(0), V(0)) = ", [subst(U, T, 0), subst(V, T, 0)]);
  print("    T^2 - 2T + 5 divides H: ", H % (T^2 - 2*T + 5) == 0, ";  (T^2 - 2T + 5)^2 divides H: ", H % (T^2 - 2*T + 5)^2 == 0,
        ";  gcd(U, V) = ", gcd(U, V), ";  H squarefree: ", poldegree(gcd(H, deriv(H, T))) == 0);
  eps = 0;
  foreach([1, -1], e, if(subst(U + e*I*V, T, pi5) == 0, if(eps, error("both conjugates vanish")); eps = e));
  if(!eps, error("T - pi divides neither conjugate"));
  F = U + eps*I*V;
  if(F % (T - pi5) != 0, error("not divisible"));
  G = F \ (T - pi5);
  print("    T - pi divides U ", if(eps > 0, "+", "-"), " iV exactly; cofactor G of degree ", poldegree(G), " in Z[i][T]: ", denominator(content(G)) == 1,
        ";  lc(F) = ", pollead(F), " of norm ", norm(pollead(F)));
  my(g = subst(G, T, pi5), fb = subst(U - eps*I*V, T, pi5), hp = subst(deriv(H, T), T, pi5));
  print("    norm G(pi) = 2^e2 * 5^e5 * rest, [e2, e5, rest] = ", supp25(norm(g)), ";  norm of the other conjugate at pi: ", supp25(norm(fb)),
        ";  norm H'(pi): ", supp25(norm(hp)), ";  G(pi)*Fbar(pi) = H'(pi): ", g*fb == hp);
  print("    [", (getabstime() - t0)\1000, " s]");
  [U, V, eps, g, hp];
}
EX = vector(2, k, exact(k));
\\ k = 1: the complete factorisation over Q(i), and the value found in result 2
{my(U = EX[1][1], V = EX[1][2], eps = EX[1][3], Fy = subst(lift(Mod(1, y^2 + 1)*(subst(U, T, x) + eps*y*subst(V, T, x))), x, x));
 print("(A) k = 1: degrees of the irreducible factors of U + eps*iV over Q(i): ", apply(poldegree, nffactor(nfinit(y^2 + 1), Fy)[,1]~),
       ";  G(pi) = ", EX[1][4], "  [result 2: -(1-i)*4*1024*1024*pi up to the unit normalisation; norm 2^45*5]");}
\\ k = 2: the complete factorisation over Q(i), bounded in time
{my(U = EX[2][1], V = EX[2][2], eps = EX[2][3], Fy = lift(Mod(1, y^2 + 1)*(subst(U, T, x) + eps*y*subst(V, T, x))), t0 = getabstime(), fa);
 fa = alarm(240, nffactor(nfinit(y^2 + 1), Fy));
 if(type(fa) == "t_ERROR", print("(A) k = 2: complete factorisation over Q(i) not finished in 240 s"),
   print("(A) k = 2: degrees of the irreducible factors of U + eps*iV over Q(i): ", vecsort(apply(poldegree, fa[,1]~)),
         "   [CM prediction 1, 5, 25, 125 twice]   [", (getabstime() - t0)\1000, " s]"));}

\\ ---------------------------------------------------------------------------------------
\\ (B) pointwise, exact Gaussian dual numbers: T0 = pi + e, e^2 = 0
\\ psi-values as functions of T = x^2: for odd n psi_n, for even n psi_n/y; y^4 = T (T - 1)^2.
MEMO = Map();
{pv(n, T0) =
  my(key = [n, T0], r, k);
  if(mapisdefined(MEMO, key), return(mapget(MEMO, key)));
  if(n == 0, r = 0*T0,
  if(n == 1, r = 1 + 0*T0,
  if(n == 2, r = 2 + 0*T0,
  if(n == 3, r = 3*T0^2 - 6*T0 - 1,
  if(n == 4, r = 4*(T0^3 - 5*T0^2 - 5*T0 + 1),
    k = n \ 2;
    if(n % 2,
      if(k % 2 == 0,
        r = T0*(T0 - 1)^2*pv(k + 2, T0)*pv(k, T0)^3 - pv(k - 1, T0)*pv(k + 1, T0)^3,
        r = pv(k + 2, T0)*pv(k, T0)^3 - T0*(T0 - 1)^2*pv(k - 1, T0)*pv(k + 1, T0)^3),
      r = pv(k, T0)*(pv(k + 2, T0)*pv(k - 1, T0)^2 - pv(k - 2, T0)*pv(k + 1, T0)^2)/2))))));
  mapput(MEMO, key, r);
  r;
}
{pointwise(k) =
  my(ab = pairof(k), a = ab[1], b = ab[2], T0 = pi5 + e + O(e^2), T1 = 1/T0, t0 = getabstime(), Aa, Ab, Ba, Bb, U, V, H, Fp, Fm, eps, g, hp, sz);
  MEMO = Map();
  Aa = dl(a)*pv(a, T0); Ab = dl(b)*pv(b, T0);
  Ba = T0^((a^2 - 1)/4)*pv(a, T1); Bb = T0^((b^2 - 1)/4)*pv(b, T1);
  U = Aa*Bb; V = Ab*Ba; H = U^2 + V^2;
  Fp = U + I*V; Fm = U - I*V;
  if(polcoef(H, 0) != 0, error("H(pi) != 0 at k = ", k));
  eps = if(polcoef(Fp, 0) == 0, 1, if(polcoef(Fm, 0) == 0, -1, error("no conjugate vanishes")));
  if(polcoef(Fp, 0) == 0 && polcoef(Fm, 0) == 0, error("both vanish"));
  g = polcoef(if(eps > 0, Fp, Fm), 1); hp = polcoef(H, 1);
  sz = #digits(numerator(norm(hp)));
  print("(B) k = ", k, ", (a,b) = ", ab, ": H(pi) = 0;  T - pi divides U ", if(eps > 0, "+", "-"), " iV;  norm G(pi) = F'(pi): [e2, e5, rest] = ", supp25(norm(g)),
        ";  norm H'(pi): ", supp25(norm(hp)), ";  size of norm H'(pi): ", sz, " digits   [", (getabstime() - t0)\1000, " s]");
  [eps, g, hp];
}
PW = vector(KMAX, k, pointwise(k));
print("(B) pointwise values equal the exact polynomial values for k = 1, 2: ", vector(2, k, PW[k][2] == EX[k][4] && PW[k][3] == EX[k][5] && PW[k][1] == EX[k][3]));
quit;
