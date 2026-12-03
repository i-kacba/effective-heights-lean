\\ Referee checks for squares/profiles/REPORT.md section 5 (local families and the Pell family).
\\ PARI/GP 2.17; run with:  gp -q -f jets.gp < /dev/null
default(seriesprecision, 12);

check(name, ok) = print(if(ok, "OK   ", "FAIL "), name); if(!ok, error(name));

\\ ---------------------------------------------------------------------------
\\ 1. Elliptic logarithm on y^2 = x^3 - x:  x = l^-2 + l^2/5 + O(l^6), where
\\    dl = dx/(2y). (Weierstrass p-function with g2 = 4, g3 = 0.)
E1 = ellinit([0,0,0,-1,0]);
wp = subst(ellwp(E1), 'x, 'z);  \\ Laurent series of p for E1: x = p(z), y = p'(z)/2, dz = dx/(2y)
check("p(z) = z^-2 + z^2/5 + O(z^6)", polcoef(wp,-2,'z) == 1 && polcoef(wp,0,'z) == 0 && polcoef(wp,2,'z) == 1/5 && polcoef(wp,4,'z) == 0);
\\ sanity: p'^2 = 4 p^3 - 4 p, i.e. (2y)^2 = 4(x^3 - x)
check("p'^2 = 4p^3 - 4p", valuation(deriv(wp,'z)^2 - 4*wp^3 + 4*wp, 'z) >= 4);

\\ Inverse: with u = 1/x, l^2 = w(u). Series of l/sqrt(u) = sqrt(w/u).
\\ 1/p(z) = z^2/(1 + z^4/5 + ...) is even; write it in w = z^2
pinv = 1/wp;  \\ series in z, starts z^2
hw = sum(k=0, 5, polcoef(pinv, 2*k, 'z) * 'w^k) + O('w^6);
wu = serreverse(hw);                      \\ w as a series in u (variable w)
ratio = sqrt(subst(wu, 'w, 'u) / 'u);       \\ l/sqrt(u)
check("l = u^(1/2) (1 + u^2/10 + O(u^4)), u = 1/x", polcoef(ratio,0,'u)==1 && polcoef(ratio,1,'u)==0 && polcoef(ratio,2,'u)==1/10 && polcoef(ratio,3,'u)==0);

\\ Opposite axis (REPORT §5): on E_S the mark of abscissa M has logarithm
\\ sqrt(S) * (M^-1/2 + S^2 M^-5/2/10 + O(S^4)) because u = S/M.  Same series.

\\ ---------------------------------------------------------------------------
\\ 2. The opposite-axis jet determinant, as an exact polynomial identity.
\\ phi_j(S) = M_j^-1/2 + (S^2/10) M_j^-5/2,  M_j = 1 + j D(S),
\\ D(S) = d0 + d1 S + d2 S^2/2.  Column j multiplied by r_j^5, r_j^2 = 1 + j d0.
col(j) = { my(r2 = 1 + j*'d0);
  [r2^2, -j*'d1*r2/2, -j*'d2*r2/2 + 3*j^2*'d1^2/4 + 1/5]~ };
\\ (value, first and second S-derivative at 0, each times r_j^5)
Mj = matconcat([col(-1), col(0), col(1)]);
dt = matdet(Mj);
check("det = -d1 (d0^2/5 + 3 d1^2/4) (author's displayed value)", dt == -'d1*('d0^2/5 + 3*'d1^2/4));

\\ the jets themselves, from series, at symbolic d0 with r_j treated through r_j^2:
\\ check phi_j'' formula: d^2/dS^2 of M^-1/2 = (3/4) M^-5/2 M'^2 - (1/2) M^-3/2 M''
{
  my(ok = 1);
  for (trial = 1, 20,
    my(d0 = random(200)/97 - 1, d1 = random(200)/89 - 1, d2 = random(200)/83 - 1, j = trial % 3 - 1);
    if (1 + j*d0 <= 0, next);
    my(D = d0 + d1*'S + d2*'S^2/2 + O('S^3), M = 1 + j*D);
    \\ use exact real square roots via a formal variable: compare after multiplying by r^5
    my(r2 = 1 + j*d0, e = (M - r2)/r2);   \\ M = r2 (1 + e)
    my(phi_scaled = r2^2 * (1+e)^(-1/2) + ('S^2/10) * (1+e)^(-5/2));  \\ = r^5 phi
    my(v0 = polcoef(phi_scaled,0,'S), v1 = polcoef(phi_scaled,1,'S), v2 = 2*polcoef(phi_scaled,2,'S));
    my(c = subst(subst(subst(col(j), 'd0, d0), 'd1, d1), 'd2, d2));
    \\ col(j) has entries r2^2, ..., i.e. r^4 * phi(0) * r ... compare:
    ok = ok && v0 == c[1] && v1 == c[2] && v2 == c[3]);
  check("jets of phi_j agree with the displayed rows (20 random rational points)", ok);
}

\\ ---------------------------------------------------------------------------
\\ 3. Pell family (REPORT §5, last part).  R_n(x) = x([n]P) on y^2 = x^3 - x.
Rn(n) = { my(f = elldivpol(E1, n), fm = elldivpol(E1, n-1), fp = elldivpol(E1, n+1));
  \\ n odd: psi_n = f_n; psi_{n+-1} = f_{n+-1}/(2y), (2y)^2 = 4(x^3 - x)
  'x - fm*fp/(4*('x^3 - 'x)*f^2) };
pell(n, k) = {
  my(R = Rn(n), Sx, S0, s2, l, lam0, lamm, rat);
  check(Str("Pell pair (k,n)=(",k,",",n,"): k^2 - 2n^2 = -1"), k^2 - 2*n^2 == -1);
  Sx = subst(R, 'x, 1/'D) * 'D - 1;          \\ S(D) = D R_n(1/D) - 1
  Sx = Sx + O('D^8);
  S0 = polcoef(Sx, 0, 'D); s2 = polcoef(Sx, 2, 'D);
  check(Str("n=",n,": S(0) = n^-2 - 1"), S0 == 1/n^2 - 1);
  check(Str("n=",n,": S even in D to order 7"), polcoef(Sx,1,'D)==0 && polcoef(Sx,3,'D)==0 && polcoef(Sx,5,'D)==0 && polcoef(Sx,7,'D)==0);
  check(Str("n=",n,": D^2 coefficient (n^2 - n^-2)/5"), s2 == (n^2 - n^-2)/5);
  check(Str("n=",n,": boundary rows k^2, n^2, 1 after scaling by n^2"), n^2*(1 - S0) == k^2 && n^2*(1 + S0) == 1);
  \\ D-axis logs divided by sqrt(D):  M^-1/2 + D^2 M^-5/2/10 with M = 1 + i S(D), i = -1, 0.
  l = 1 - S0;                                  \\ = k^2/n^2, so l^-1/2 = n/k
  my(e = (1 - Sx - l)/l);                      \\ 1 - S(D) = l (1 + e)
  lamm = (n/k) * ((1+e)^(-1/2) + ('D^2/10) * (1+e)^(-5/2) / l^2);
  lam0 = 1 + 'D^2/10;
  rat = lamm / lam0;
  check(Str("n=",n,": ratio constant n/k = l^-1/2"), polcoef(rat,0,'D) == n/k);
  check(Str("n=",n,": D^2 coefficient of the ratio l^-5/2 (n^2+n^-2-2)/5 != 0"),
        polcoef(rat,2,'D) == (n/k)^5 * (n^2 + n^-2 - 2)/5 && polcoef(rat,2,'D) != 0);
  check(Str("n=",n,": 3 - S0^2 != 0 (opposite second derivative)"), 3 - S0^2 != 0);
};
pell(5, 7);
pell(29, 41);

\\ ---------------------------------------------------------------------------
\\ 4. A direct check that the boundary arc is a genuine curve point: at D -> 0 the
\\ two marks P_0 = (1, .) and P_+ = (1 + S, .) on E_D satisfy x(P_+) = x([n]P_0) exactly,
\\ at a small rational D (n = 5): the identity is the definition of S(D); verify the
\\ nine cells are positive and distinct and print them.
{
  my(n = 5, R = Rn(5), D = 1/1000, S = subst(R,'x,1/D)*D - 1);
  my(cells = vector(9, t, my(i = (t-1)\3 - 1, j = (t-1)%3 - 1); 1 + i*S + j*D));
  check("n=5, D=1/1000: nine cells positive and distinct", vecmin(cells) > 0 && #Set(cells) == 9);
}
\\ ---------------------------------------------------------------------------
\\ 5. REPORT §6: three points of y^2 = x^3 - x with P1 + P2 + P3 = O have
\\    (uv + uw + vw + 1)^2 = 4 uvw (u + v + w) for their abscissae u, v, w.
\\    Tested on random points over several prime fields (incl. tangent cases).
{
  my(ok = 1, n = 0);
  forprime(p = 1009, 1200,
    my(E = ellinit([0,0,0,-1,0], p));
    for (t = 1, 20,
      my(P = random(E), Q = if(t % 5 == 0, P, random(E)), R = ellneg(E, elladd(E, P, Q)));
      if (P == [0] || Q == [0] || R == [0], next);
      my(u = P[1], v = Q[1], w = R[1]);
      ok = ok && (u*v + u*w + v*w + 1)^2 == 4*u*v*w*(u + v + w);
      n++));
  check(Str("REPORT §6 abscissa relation on ", n, " point triples over F_p, 1009 <= p <= 1200"), ok);
}
print("jets.gp: all checks passed");
quit;
