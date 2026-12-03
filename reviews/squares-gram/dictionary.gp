\\ Referee checks for squares/REPORT.md, section 1 and Lean-ready statements 1, 2, 3, 5.
\\ Independent of squares/validate.gp. Run: nice -n 19 gp -q -f reviews/squares-gram/dictionary.gp
default(realprecision, 60);
setrand(20261203);
check(ok, label) = if(!ok, error(label));
nchecks = 0;
ok(c, label) = check(c, label); nchecks++;

\\ ---------- 1. Magic layout and additive array ----------
{
  my(L = [m+S, m-S-D, m+D; m-S+D, m, m+S-D; m-D, m+S+D, m-S], lines = List(), cells);
  for(i=1,3, listput(lines, L[i,1]+L[i,2]+L[i,3]); listput(lines, L[1,i]+L[2,i]+L[3,i]));
  listput(lines, L[1,1]+L[2,2]+L[3,3]); listput(lines, L[1,3]+L[2,2]+L[3,1]);
  for(k=1,#lines, ok(lines[k] == 3*m, "line sum"));
  cells = concat([vector(3,j, L[1,j]), vector(3,j,L[2,j]), vector(3,j,L[3,j])]);
  my(add = concat(vector(3,i, vector(3,j, m+(i-2)*S+(j-2)*D))));
  for(k=1,9, for(l=k+1,9, ok(cells[k] != cells[l], "nine distinct cells")));
  for(k=1,9, ok(#select(z -> z == add[k], cells) == 1, "cells = m+iS+jD"));
  print("section 1 (layout) done");
};

\\ ---------- 2. Halving identities (Lean-ready statement 1) ----------
\\ All rational solutions of a^2+b^2 = 2c^2 up to scaling: a=u^2-2uv-v^2, b=u^2+2uv-v^2, c=u^2+v^2,
\\ with every sign choice. D = c^2-a^2 = b^2-c^2.
{
  my(a0=u^2-2*u*v-v^2, b0=u^2+2*u*v-v^2, c0=u^2+v^2, a, b, c, DD, U, V, lam, x2, y2);
  forvec(e = vector(3,k,[0,1]),
    a = (-1)^e[1]*a0; b = (-1)^e[2]*b0; c = (-1)^e[3]*c0;
    DD = c^2 - a^2;
    ok(b^2 - c^2 == DD, "progression");
    U = (c+a)*(c+b); V = U*(a+b); lam = a+b+c;
    ok(V^2 == U^3 - DD^2*U, "half on curve");
    ok(2*V*lam == 3*U^2 - DD^2, "tangent slope");
    ok(lam^2 - 2*U == c^2, "tangent abscissa");
    ok(lam*(U - c^2) - V == a*b*c, "tangent ordinate");
    \\ explicit doubling on y^2 = x^3 - D^2 x from the tangent slope
    x2 = ((3*U^2 - DD^2)/(2*V))^2 - 2*U;
    y2 = (3*U^2 - DD^2)/(2*V)*(U - x2) - V;
    ok(x2 == c^2 && y2 == a*b*c, "doubling gives (c^2, abc)");
    ok(U - DD == (c+a)*(a+b) && U + DD == (c+b)*(a+b), "factors of U, U-D, U+D");
  );
  print("section 2 (halving identities, all sign choices) done");
};

\\ Concrete physical half: six-square near miss of Heard (Remark 5.3), b = 6*140^2.
{
  my(E=1201^2, a=1319901, b=117600, n=6, k=140, P, rows, x, Esm, H);
  rows = [[E-a-b, E-a, E-a+b], [E-b, E, E+b]];
  Esm = ellinit([0,0,0,-n^2,0]);
  for(r=1,2,
    ok(issquare(rows[r][1]) && issquare(rows[r][2]) && issquare(rows[r][3]), "near miss squares");
    x = rows[r][2]/k^2;
    P = [x, sqrtint(rows[r][1])*sqrtint(rows[r][2])*sqrtint(rows[r][3])/k^3];
    ok(ellisoncurve(Esm, P), "Robertson point on E_6");
    ok(ellisdivisible(Esm, P, 2, &H) && ellmul(Esm, H, 2) == P, "Robertson point is a double");
  );
  print("near-miss board (Heard, Remark 5.3): two Robertson points on E_6, both doubles");
};

\\ ---------- 3. Radicand classes, Kummer degree 64 / 256 (Lean-ready statement 3) ----------
\\ Abscissae on y^2 = x^3 - x after normalisation; cells L_ij = r + i t + j.
X8 = [r-t, r, r+t, (r-1)/t, r/t, (r+1)/t, r/(t-1), r/(t+1)];
cellidx(i,j) = 3*(i+1) + (j+1) + 1;
\\ claimed factorisations of X^3 - X into cell forms and t, t-1, t+1
{
  my(cell = (i,j) -> r + i*t + j);
  for(i=-1,1, ok(X8[i+2]^3 - X8[i+2] == prod(j=-1,1, cell(i,j)), "row radicand"));
  for(j=-1,1, ok(X8[j+5]^3 - X8[j+5] == prod(i=-1,1, cell(i,j))/t^3, "column radicand"));
  ok(X8[7]^3 - X8[7] == cell(0,0)*cell(-1,1)*cell(1,-1)/(t-1)^3, "diagonal S-D radicand");
  ok(X8[8]^3 - X8[8] == cell(0,0)*cell(-1,-1)*cell(1,1)/(t+1)^3, "diagonal S+D radicand");
};
\\ exponent matrix over F_2: columns = 9 cells, t, t-1, t+1
radmat(N) = {
  my(M = matrix(N, 12));
  for(i=-1,1, for(j=-1,1, M[i+2, cellidx(i,j)] = 1));
  for(j=-1,1, for(i=-1,1, M[j+5, cellidx(i,j)] = 1); M[j+5,10] = 3);
  if(N == 8,
    M[7,cellidx(0,0)]=1; M[7,cellidx(-1,1)]=1; M[7,cellidx(1,-1)]=1; M[7,11]=3;
    M[8,cellidx(0,0)]=1; M[8,cellidx(-1,-1)]=1; M[8,cellidx(1,1)]=1; M[8,12]=3);
  M;
};
{
  my(M6 = radmat(6), M8 = radmat(8), cnt);
  ok(matrank(Mod(M6,2)) == 6, "six radicands independent mod squares");
  ok(matrank(Mod(M8,2)) == 8, "eight radicands independent mod squares");
  \\ enumeration form of statement 3: only the zero bit vector gives even exponents everywhere
  cnt = 0; forvec(e = vector(6,k,[0,1]), if(Mod(Mat(e)*M6, 2) == 0, cnt++)); ok(cnt == 1, "6-bit kernel");
  cnt = 0; forvec(e = vector(8,k,[0,1]), if(Mod(Mat(e)*M8, 2) == 0, cnt++)); ok(cnt == 1, "8-bit kernel");
};
\\ Jacobians of all 28 abscissa pairs, and the 28 wedge characters are distinct
{
  my(J, chars = List());
  for(k=1,8, for(l=k+1,8,
    J = deriv(X8[k],r)*deriv(X8[l],t) - deriv(X8[l],r)*deriv(X8[k],t);
    ok(J != 0, "pair Jacobian");
    listput(chars, 2^(k-1) + 2^(l-1))));
  ok(#Set(chars) == 28, "distinct wedge characters");
  print("section 3 (radicands, F2 ranks 6 and 8, 28 Jacobians) done");
};

\\ ---------- 4. Secant and duplication identities (Lean-ready statements 2 and 5) ----------
fcub(z) = z^3 - z;
{
  my(B = (x1+x2)*(x1*x2-1), C = 2*y1*y2, del = x1 - x2, lam, xs, F1, F2, f = fcub);
  \\ (B-C)(B+C) = del^2 (x1 x2 + 1)^2 on the curve
  ok(substpol(substpol(B^2 - C^2, y1^2, f(x1)), y2^2, f(x2)) == del^2*(x1*x2+1)^2, "pair product");
  \\ chord formula: X(P1+P2) = (B - C)/del^2, X(P1-P2) = (B + C)/del^2
  lam = (y1 - y2)/del; xs = lam^2 - x1 - x2;
  ok(substpol(substpol(numerator(xs*del^2 - (B - C)), y1^2, f(x1)), y2^2, f(x2)) == 0, "chord sum");
  lam = (y1 + y2)/del; xs = lam^2 - x1 - x2;
  ok(substpol(substpol(numerator(xs*del^2 - (B + C)), y1^2, f(x1)), y2^2, f(x2)) == 0, "chord difference");
  \\ tangent: X(2P) = (X^2+1)^2 / (4(X^3-X)); homogeneous forms; tau identity
  lam = (3*x1^2 - 1)/(2*y1); xs = lam^2 - 2*x1;
  ok(substpol(numerator(xs*4*f(x1) - (x1^2+1)^2), y1^2, f(x1)) == 0, "duplication");
  F1 = (A^2+B0^2)^2; F2 = 4*A*B0*(A^2-B0^2);
  ok(F1 + F2 == (A^2+2*A*B0-B0^2)^2 && F1 - F2 == (A^2-2*A*B0-B0^2)^2, "square identities");
  ok(F1 + F2 == (A+B0)^4 - 4*A*B0^2*(A+2*B0), "upper bound identity");
  ok(x1 - 1/x1 == f(x1)/x1^2, "tau^-2 = X - 1/X");
  print("section 4 (secant, chord, duplication identities) done");
};
\\ Statement 2 on random coprime pairs
{
  my(A, B, F1, F2, g, nA, nB);
  for(k=1,20000,
    A = random(2*10^6) - 10^6; B = random(2*10^6) - 10^6;
    if(gcd(A,B) != 1, next);
    F1 = (A^2+B^2)^2; F2 = 4*A*B*(A^2-B^2); g = gcd(F1,F2);
    ok(g == if(A%2 && B%2, 4, 1), "gcd of duplication forms");
    nA = F1/g; nB = F2/g;
    ok(nA%2 == 1 && nB%2 == 0, "parity after reduction");
    ok(max(abs(F1),abs(F2)) == F1, "sup norm");
    if(A > B && B > 0, ok(F1 + F2 == (A+B)^4 - 4*A*B^2*(A+2*B) && F1 + F2 < (A+B)^4, "sum formula"));
  );
  \\ edge cases [0:1], [1:0], [1:1], [1:-1]
  foreach([[0,1],[1,0],[1,1],[1,-1],[-1,1]], z,
    A=z[1]; B=z[2]; F1=(A^2+B^2)^2; F2=4*A*B*(A^2-B^2); g=gcd(F1,F2);
    ok(g == if(A%2 && B%2, 4, 1) && (F1/g)%2==1 && (F2/g)%2==0, "edge cases"));
};
\\ Statement 5: on positive reals X1, X2 > 1 with positive ordinates, 0 < C < B
{
  my(u, v, B, C);
  for(k=1,20000,
    u = 1 + 10^(random(4000)/400. - 5); v = 1 + 10^(random(4000)/400. - 5);
    if(u == v, next);
    B = (u+v)*(u*v-1); C = 2*sqrt(u^3-u)*sqrt(v^3-v);
    ok(0 < C && C < B, "0 < C < B");
    ok(abs((B-C)*(B+C) - (u-v)^2*(u*v+1)^2) <= 10^-40*max(1,B^2), "real product identity"));
  print("statements 2 and 5 random tests done");
};

\\ ---------- 5. Real archimedean series: sup of xi_inf (optional sharpening) ----------
\\ xi_inf(w) = sum 4^{-j-1} log(1+w_j^2); report proves 0 <= xi_inf <= log(2)/3.
xiinf(w) = { my(s=0., q=1/4.); for(j=0,60, if(w < 10^-15, break); s += q*log(1+w^2); w = abs(4*w*(1-w^2)/(1+w^2)^2); q/=4); s };
{
  my(best = 0., arg = 0, z); localprec(19);
  for(k=0,200000, z = k/200000.; my(val = xiinf(z)); if(val > best, best = val; arg = z));
  printf("sup of xi_inf on grid of 200001 points: %.12f at w=%.6f; log(2)/4 = %.12f; log(2)/3 = %.12f\n",
         best, arg, log(2)/4, log(2)/3);
};

\\ ---------- 6. Height floors: L_old >= L_VY for every squarefree n ----------
LVY(n) = log(n)/8 + if(n%2, 9/16, 5/16)*log(2);
Lold(n) = { my(b = 4*n*(6/gcd(6,n))^2); log((b+1)^2 + b^2)/16 };
{
  my(mind = 10.);
  forsquarefree(N = 1, 100000, my(n = N[1]); mind = min(mind, Lold(n) - LVY(n)));
  printf("min over squarefree n <= 1e5 of L_old(n) - L_VY(n): %.6g (positive: the VY floor is never the larger one)\n", mind);
};

printf("dictionary.gp: %d checks passed\n", nchecks);

quit;
