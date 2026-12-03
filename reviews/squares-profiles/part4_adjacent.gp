\\ Referee: PART4 §5 spot check. For adjacent (0,b,a) (a outside, b centre) the middle-column factor
\\ U + sqrt2 V, U = A_{b,0} B_a, V = A_{a,0} B_b in T = d^2, factored over Q(sqrt 2) directly.
FAILED = 0;
check(name, ok) = print(if(ok, "OK   ", "FAIL "), name); if(!ok, FAILED++);
vars_first = ['T, 'd, 'x];
sv = varlower("s");
Q2 = nfinit(sv^2 - 2);
E1 = ellinit([0,0,0,-1,0]);
xmul(n) = { my(f = elldivpol(E1,n), fm = elldivpol(E1,n-1), fp = elldivpol(E1,n+1)); 'x - fm*fp/(4*('x^3-'x)*f^2) };
Bn(n) = subst(elldivpol(E1,n), 'x, 1/'d) * 'd^((n^2-1)/2);
An0(n) = { my(B = Bn(n), X = 'd*subst(xmul(n), 'x, 1/'d), F = X*B^2, A);
  if (!issquare(F, &A), error("not a square")); if (subst(A,'d,0) != 1, A = -A); A };
{
  foreach ([[1,5], [7,5], [7,13], [1,29]], ab,
    my(a = ab[1], b = ab[2], U = substpol(An0(b)*Bn(a), 'd^2, 'T), V = substpol(An0(a)*Bn(b), 'd^2, 'T));
    my(F = U + Mod(sv, sv^2-2)*V, fa = nffactor(Q2, lift(F)));
    check(Str("adjacent (0,", b, ",", a, "): U + sqrt2 V has degree ", poldegree(lift(F),'T), " and ", #fa~, " irreducible factor(s) over Q(sqrt2)"),
          #fa~ == 1 && fa[1,2] == 1));
}
print(if(FAILED, Str("part4_adjacent.gp: ", FAILED, " FAILURES"), "part4_adjacent.gp: all checks passed"));
quit;
