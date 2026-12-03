\\ Referee: bounded checks for PART6 §2 (norm-13 reciprocal rank) and PART7 (two factorisations, one rank bound).
\\ gp -q -s 2G part67_checks.gp < /dev/null
FAILED = 0;
check(name, ok) = print(if(ok, "OK   ", "FAIL "), name); if(!ok, FAILED++);
vars_first = ['T, 'd, 'x, 'X, 'z, 'u];
wv = varlower("w");
K = nfinit(wv^2 + 1);
ii = Mod(wv, wv^2 + 1);
pi13 = 3 - 2*ii;

\\ ---------------------------------------------------------------- PART6 §2: rank of the reciprocal norm-13 curve
{
  my(E = ellinit([0, 7+4*ii, 0, pi13*(-11-10*ii), pi13^2], K));
  my(P = [-1-8*ii, 16+24*ii], Q = [7+4*ii, -16-24*ii], S = elladd(E, P, Q));
  my(P2 = ellmul(E, P, 2), Q2 = ellmul(E, Q, 2));
  print("     [2]P = ", lift(P2), ", [2]Q = ", lift(Q2));
  check("P, Q on E13*; [2]P = (0, +-pi) and [2]Q = (pi, +-(2-10i)) (points with T = 0 and T = 1)",
        ellisoncurve(E, P) && ellisoncurve(E, Q) && P2[1] == 0 && P2[2]^2 == pi13^2
        && Q2[1] == pi13 && Q2[2]^2 == (2-10*ii)^2);
  my(dP = ellisdivisible(E, P, 2), dQ = ellisdivisible(E, Q, 2), dS = ellisdivisible(E, S, 2));
  check(Str("none of P, Q, P+Q is divisible by 2 in E(K) (ellisdivisible: ", [dP, dQ, dS], "); E(K)[2] = 0 (elltors ",
            elltors(E)[1], "), so E(K)/2E(K) has dimension >= 2 and rank >= 2"),
        !dP && !dQ && !dS && elltors(E)[1] == 1);
  \\ upper bound: 2-Selmer rank 2 from part5_selmer13.gp (reciprocal curve, same model)
  print("     with Sel_2 of dimension 2 (part5_selmer13.out, reciprocal curve), rank E13*(K) = 2 exactly");
}

\\ ---------------------------------------------------------------- PART7: the endpoint (1,0,41) middle column over Q(i)
E1 = ellinit([0,0,0,-1,0]);
xmul(n) = { my(f = elldivpol(E1,n), fm = elldivpol(E1,n-1), fp = elldivpol(E1,n+1)); 'x - fm*fp/(4*('x^3-'x)*f^2) };
Bn(n) = subst(elldivpol(E1,n), 'x, 1/'d) * 'd^((n^2-1)/2);
An0(n) = { my(B = Bn(n), X = 'd*subst(xmul(n), 'x, 1/'d), F = X*B^2, A);
  if (!issquare(F, &A), error("not a square")); if (subst(A,'d,0) != 1, A = -A); A };
toK(Q) = Pol(apply(c -> real(c) + imag(c)*Mod(wv, wv^2+1), Vec(Q)), 'T);
f29 = 'T^7 + (1-70*ii)*'T^6 + (65+148*ii)*'T^5 + (-183+398*ii)*'T^4 + (459-520*ii)*'T^3 + (-325+246*ii)*'T^2 + (-13-76*ii)*'T - 5 + 2*ii;
{
  my(t0 = getabstime(), a = 1, b = 41);
  my(U = substpol(An0(b)*Bn(a), 'd^2, 'T), V = substpol(An0(a)*Bn(b), 'd^2, 'T));
  my(Fp = toK(U + I*V), Fm = toK(U - I*V));
  print("     (1,0,41): columns built, degree ", poldegree(Fp, 'T), " (", getabstime() - t0, " ms)");
  my(which = if (Fp % f29 == 0, "U + iV", if (Fm % f29 == 0, "U - iV", "neither")));
  check(Str("f29 is monic, Eisenstein at pi = f29(0) = -5+2i (norm 29), and divides ", which),
        which != "neither" && norm(polcoef(f29, 0, 'T)) == 29
        && polcoef(f29, 7, 'T) == 1
        && vecmin(vector(6, j, my(c = polcoef(f29, j, 'T)); if (c == 0, 9, idealval(K, lift(c), idealfactor(K, lift(polcoef(f29,0,'T)))[1,1])))) >= 1);
  my(F = if (which == "U + iV", Fp, Fm), fa = nffactor(K, F), degs = vecsort(apply(f -> poldegree(f, 'T), fa[,1]~)));
  check(Str("(1,0,41): factor degrees of the middle column over Q(i): ", degs, " (PART7: 7, 7, 203, 203) (",
            getabstime() - t0, " ms)"), degs == [7, 7, 203, 203]);
}

\\ ---------------------------------------------------------------- PART7: the adjacent (0,5,7) middle column over Q(i, sqrt 2)
{
  my(t0 = getabstime(), a = 7, b = 5, Z = nfinit('u^4 + 1), zeta = Mod('u, 'u^4 + 1), r2 = zeta - zeta^3);
  my(U = substpol(An0(b)*Bn(a), 'd^2, 'T), V = substpol(An0(a)*Bn(b), 'd^2, 'T));
  my(F = U + r2*V, fa = nffactor(Z, lift(F)));
  check(Str("(0,5,7): U + sqrt2 V has degree ", poldegree(lift(F), 'T), " and ", #fa~,
            " irreducible factor over Q(i, sqrt2) (PART7: 18, irreducible) (", getabstime() - t0, " ms)"),
        poldegree(lift(F), 'T) == 18 && #fa~ == 1 && fa[1,2] == 1 && r2^2 == 2);
}

\\ ---------------------------------------------------------------- PART7 §3: the rank bound for p = 29
{
  my(t0 = getabstime(), R = rnfequation(K, lift(f29), 1), Pabs = R[1], alpha = Mod(lift(R[2]), Pabs));
  my(L = bnfinit(Pabs, 1));
  my(toL(c) = my(l = lift(c)); if (type(l) == "t_POL", subst(l, wv, alpha), l * Mod(1, Pabs)));
  my(sL2 = #select(W -> idealval(L, toL(1 + ii), W) > 0, idealprimedec(L, 2)));
  my(sLp = #select(W -> idealval(L, toL(-5 + 2*ii), W) > 0, idealprimedec(L, 29)));
  my(cert = iferr(alarm(600, bnfcertify(L)), e, -1));
  my(cl = L.cyc, c2 = #select(n -> n % 2 == 0, cl));
  my(bL = 7 + sL2 + sLp + c2);
  print("     L = K[T]/f29: degree ", poldegree(Pabs), ", class group ", cl, " (bnfcertify: ",
        if (cert == 1, "certified", if (cert == -1, "not finished within 600 s, so GRH-conditional here", cert)), "), ",
        sL2, " prime(s) over 1+i, ", sLp, " over pi (", getabstime() - t0, " ms)");
  check(Str("p = 29: b_L = e + s_L + c_L = 7 + ", sL2 + sLp, " + ", c2, " = ", bL, ", so rank <= b_L - 3 = ", bL - 3, " (PART7: 6)"),
        bL - 3 == 6);
}
print(if(FAILED, Str("part67_checks.gp: ", FAILED, " FAILURES"), "part67_checks.gp: all checks passed"));
quit;
