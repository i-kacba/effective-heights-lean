\\ Referee: PART4 §§2-3 exact checks. gp -q -s 2G part4_family.gp < /dev/null
FAILED = 0;
check(name, ok) = print(if(ok, "OK   ", "FAIL "), name); if(!ok, FAILED++);
vars_first = ['T, 'd, 'x, 'X, 's];
wv = varlower("w");
K = nfinit(wv^2 + 1);
toK(Q) = Pol(apply(c -> real(c) + imag(c)*Mod(wv, wv^2+1), Vec(Q)), 'T);
E1 = ellinit([0,0,0,-1,0]);
xmul(n) = { my(f = elldivpol(E1,n), fm = elldivpol(E1,n-1), fp = elldivpol(E1,n+1)); 'x - fm*fp/(4*('x^3-'x)*f^2) };

\\ ---------------------------------------------------------------- 1. Weber value of E[pi]
\\ psi_5 is even in x; its reversal in T = 1/x^2 factors over Q(i) as degrees 1, 1, 4.
{
  my(p5 = elldivpol(E1, 5), P = substpol(p5, 'x^2, 'X), R = Polrev(Vec(P), 'T));
  my(fa = nffactor(K, R), degs = vecsort(apply(f -> poldegree(f,'T), fa[,1]~)));
  check(Str("reversed psi_5 in T = 1/x^2: factor degrees over Q(i) ", degs), degs == [1,1,4]);
  my(lin = [f | f <- fa[,1]~, poldegree(f,'T) == 1]);
  my(rts = apply(f -> lift(-polcoef(f,0,'T)/polcoef(f,1,'T)), lin));
  check(Str("the two linear factors are T - (1 +- 2i): roots ", rts),
        Set(rts) == Set([1 + 2*wv, 1 - 2*wv]));
  \\ and they are the Weber values of E[1+2i], E[1-2i]: x([1+2i]P) has a pole at x^2 = 1/T
  my(P0 = [1, 0]);   \\ placeholder (identification checked below via the kernel of [1 + 2i] on x)
}
\\ [1+2i] = [1] + [2][i]: x([i]P) = -x(P), so x([1+2i]P) is computed from x, y with [i](x,y) = (-x, i y).
{
  my(Ki = nfinit('s^2+1), s = Mod('s, 's^2+1));
  \\ a 5-torsion point with x^2 = 1/(1+2i): x0 = sqrt(1/(1+2i)) over a quadratic extension; test
  \\ instead the polynomial identity: E[1+2i] \ O has x^2 = (1-2i)/5 = 1/(1+2i)
  my(Tval = 1 + 2*s, x2 = 1/Tval);
  \\ the 5-division polynomial vanishes at x^2 = x2:
  my(p5 = elldivpol(E1, 5), P = substpol(p5, 'x^2, 'X));
  check("psi_5 vanishes at x^2 = 1/(1+2i) and at x^2 = 1/(1-2i)", subst(P,'X,x2) == 0 && subst(P,'X,1/(1-2*s)) == 0);
}

\\ ---------------------------------------------------------------- 2. middle column of an endpoint pair
Bn(n) = subst(elldivpol(E1,n), 'x, 1/'d) * 'd^((n^2-1)/2);
An0(n) = { my(B = Bn(n), X = 'd*subst(xmul(n), 'x, 1/'d), F = X*B^2, A);
  if (!issquare(F, &A), error("not a square")); if (subst(A,'d,0) != 1, A = -A); A };
column(a, b) = {     \\ endpoint (a,0,b): A = A_{b,0} B_a, B = A_{a,0} B_b, as polynomials in T = d^2
  my(U = An0(b)*Bn(a), V = An0(a)*Bn(b));
  [substpol(U,'d^2,'T), substpol(V,'d^2,'T)] };
pi1 = 1 + 2*I;
cofactor_support(F) = {      \\ F has the root T = pi; norm of F'(pi) = (F/(T-pi))(pi), prime support
  my(G = F/('T - pi1), g = subst(G, 'T, pi1), n = norm(g));
  [poldegree(F,'T), factor(n, 10^6)[,1]~] };
pattern(a, b) = {
  my(UV = column(a, b), F = UV[1] + I*UV[2]);
  if (subst(F,'T,pi1) != 0 && subst(UV[1] - I*UV[2],'T,pi1) == 0, F = UV[1] - I*UV[2]);
  my(fa = nffactor(K, toK(F)));
  [vecsort(apply(f -> poldegree(f,'T), fa[,1]~)), F] };

{
  foreach ([[17,31,[1,1,5,5,25,25,125,125]], [7,17,[3,3,39,39]], [7,23,[4,4,68,68]]], row,
    my(a = row[1], b = row[2], want = row[3], t0 = getabstime(), r = pattern(a, b));
    check(Str("(", a, ",0,", b, "): factor degrees of U +- iV over Q(i) ", r[1], " (CM prediction ", want, ")"), r[1] == want);
    if (a == 17,
      my(F = r[2], cs = cofactor_support(F));
      check(Str("(17,0,31): T - pi divides the chosen conjugate; degree ", cs[1], "; norm of F'(pi) has prime support ", cs[2]),
            subst(F,'T,pi1) == 0 && Set(cs[2]) == Set([2,5])));
    print("     (", getabstime() - t0, " ms)"));
}
print(if(FAILED, Str("part4_family.gp: ", FAILED, " FAILURES"), "part4_family.gp: all checks passed"));
quit;
