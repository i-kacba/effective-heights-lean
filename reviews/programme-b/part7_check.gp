\\ Referee replay for Programme B, Part VII (reviews/programme-b/REVIEW-PART7.md).
\\ Independent of the author's scripts: the cube-grid dictionary is rebuilt from the
\\ definitions (cells M_ij = P_i - C_j, marks x^3 = 64 * four arms, y = 4(row + column - s1 M)),
\\ the group law is PARI's, the formal logarithm is integrated here from w = z^3 + c w^3.
\\ Run from the repository root:  gp -fq reviews/programme-b/part7_check.gp < /dev/null
default(parisize, 64000000); default(nbthreads, 1); setrand(20261203);
ok_all = 1;
chk(name, c) = { if(!c, ok_all = 0); print(if(c, "PASS ", "FAIL "), name); };

\\ ---------------------------------------------------------------- dictionary
sym(v) = [v[1]+v[2]+v[3], v[1]*v[2]+v[1]*v[3]+v[2]*v[3], v[1]*v[2]*v[3]];
\\ cube grid data: M, x^3, y, Delta, s1   (indices 1..3 = additive 0..2)
grid(P, C) = {
  my(M = matrix(3,3,i,j, P[i]-C[j]), sp = sym(P), sc = sym(C), s1 = sp[1]-sc[1],
     s2 = sp[2]-sc[2], s3 = sp[3]-sc[3], X3 = matrix(3,3), Y = matrix(3,3));
  for(i=1,3, for(j=1,3,
    my(rb = prod(k=1,3, if(k==j,1,M[i,k])), cb = prod(k=1,3, if(k==i,1,M[k,j])));
    X3[i,j] = 64*rb*cb; Y[i,j] = 4*(rb + cb - s1*M[i,j])));
  [M, X3, Y, s2^2 - 4*s1*s3, s1, s2, s3]
};
\\ formal logarithm of y^2 = x^3 + c (variable 'c), as a series in 'z
formallog(N) = {
  my(w = 'z^3 + O('z^(N+3)), x, y);
  for(k=1, N, w = 'z^3 + 'c*w^3 + O('z^(N+3)));
  x = 'z/w; y = -1/w; intformal(deriv(x,'z)/(2*y)) + O('z^(N+3))
};
FLOG = truncate(formallog(70));   \\ polynomial in 'c, 'z (terms of z-degree <= 72 suffice at depth >= 1)
flog(cc, zz) = subst(subst(FLOG, 'c, cc), 'z, zz);

\\ ================================================================ (A) the class-68 branch
print("== (A) class-68 branch: labels P = (t, b t, 4), C = (0, -9 t, -1)");
{
  my(g = grid(['t, 'b*'t, 4], [0, -9*'t, -1]), M = g[1], X3 = g[2], Y = g[3], D = g[4], H, D0, b0 = 2197/137);
  chk("y^2 = x^3 + 16 Delta for all nine marks, identically in (t, b)",
      vecmin(vector(9, m, my(i=(m-1)\3+1, j=(m-1)%3+1); Y[i,j]^2 == X3[i,j] + 16*D)) == 1);
  chk("block entries are t*(1, 10; b, b+9); outside entries t+1, bt+1, 4, 4+9t, 5",
      M[1,1]=='t && M[1,2]==10*'t && M[2,1]=='b*'t && M[2,2]==('b+9)*'t && M[1,3]=='t+1 && M[2,3]=='b*'t+1
      && M[3,1]==4 && M[3,2]==4+9*'t && M[3,3]==5);
  chk("s1 = 5 + (b+10)t, s2 = H t + b t^2, s3 = 4 b t^2 with H = 4(1+b) - 9",
      g[5] == 5 + ('b+10)*'t && g[6] == (4*(1+'b)-9)*'t + 'b*'t^2 && g[7] == 4*'b*'t^2);
  H = 4*(1+b0) - 9; D0 = H^2 - 80*b0;
  chk("Delta / t^2 at t = 0 is D0(b) = H^2 - 80 b", subst(D/'t^2, 't, 0) == (4*(1+'b)-9)^2 - 80*'b);
  chk("D0(b0) = 41579489/18769 > 0, a 29-adic unit", D0 == 41579489/18769 && valuation(D0, 29) == 0 && D0 > 0);
  chk("10 b0/(b0+9) = (13/7)^3, so x00/x01 -> 13/7 at t = 0 (ratio (7))", 10*b0/(b0+9) == (13/7)^3);
  \\ central (t -> 0) normalized marks: X^3 = x^3/t^2, Y = y/t for the eight nonpole cells
  my(CX3 = matrix(3,3), CY = matrix(3,3), ok = 1, pole);
  for(i=1,3, for(j=1,3, if(i==3 && j==3, next);
    my(a = X3[i,j]/'t^2, c = Y[i,j]/'t);
    \\ both must have a finite nonzero limit at t = 0 (unit normalized abscissa, depth 0)
    if(valuation(numerator(a),'t) != valuation(denominator(a),'t), ok = 0);
    CX3[i,j] = subst(subst(a,'t,0),'b,b0); CY[i,j] = subst(subst(c,'t,0),'b,b0)));
  pole = X3[3,3]/'t^2;
  chk("the eight nonpole cells have finite nonzero normalized abscissa at t = 0; only Z_22 is a pole",
      ok && valuation(numerator(pole),'t) - valuation(denominator(pole),'t) == -2);
  chk("central marks lie on Y^2 = X^3 + 16 D0", vecmin(vector(8, m, my(i=(m-1)\3+1, j=(m-1)%3+1); CY[i,j]^2 == CX3[i,j] + 16*D0)) == 1);
  chk("the two ordinary pairs through the corner, (00,11) and (01,10), are exact opposites at t = 0",
      CX3[1,1]==CX3[2,2] && CX3[1,2]==CX3[2,1] && CY[1,1]==-CY[2,2] && CY[1,2]==-CY[2,1] && CY[1,1]*CY[1,2] != 0);
  chk("the pairs (02,12), (20,21) are NOT opposite in characteristic 0: ordinate sums 8(-10-b0), 32(-10-b0)",
      CY[1,3]+CY[2,3] == 8*(-10-b0) && CY[3,1]+CY[3,2] == 32*(-10-b0) && CX3[1,3] != CX3[2,3]);
  \\ outside ordinates: after negating row 2 they are 4(H - 10 s) at s = 1, b0, 0, -9
  chk("outside ordinates 4(H-10s) at s = 1, b0, 0, -9 (row 2 negated), pairwise distinct",
      [CY[1,3], CY[2,3], -CY[3,1], -CY[3,2]] == vector(4, m, 4*(H - 10*[1, b0, 0, -9][m])) && #Set([CY[1,3], CY[2,3], -CY[3,1], -CY[3,2]]) == 4);
  \\ (C) nontorsion of the central outside marks: (X^3, X^3 Y) on y^2 = x^3 + 16 D0 X^6
  my(nt = vector(4, m, my(i = [1,2,3,3][m], j = [3,3,1,2][m], a = CX3[i,j], E = ellinit([0, 16*D0*a^2]));
       ellorder(E, [a, a*CY[i,j]]) == 0));
  chk("(C) all four central outside marks are nontorsion (fixed-kernel argument needs one)", vecmin(nt) == 1);
  chk("(C) the torsion ordinate test: y^2/B never in {0, -3, 9} for these four",
      vecmin(vector(4, m, my(i = [1,2,3,3][m], j = [3,3,1,2][m], q = CY[i,j]^2/(16*D0)); q != 0 && q != -3 && q != 9)) == 1);
  \\ reduction mod 29 and discrete logs on E_68
  my(p = 29, E68 = ellinit([0, 1088], p), G0 = [Mod(25,p), Mod(3,p)], lam, sols = List(), L, Ltab);
  for(l = 1, p-1, if(Mod(16*D0, p) == 1088*Mod(l,p)^6, listput(sols, l)));
  chk("16 D0 = 1088 lambda^6 mod 29 has the two solutions lambda = +-25 (D0/68 is a 29-adic sixth power)",
      Set(Vec(sols)) == Set([4, 25]));
  chk("E_68 mod 29 is cyclic of order 30 with generator (25,3)", ellcard(E68) == 30 && ellorder(E68, G0) == 30);
  Ltab = vector(2, s, my(l = Mod([25, -25][s], p));
    matrix(3,3,i,j, if(i==3 && j==3, 0,
      my(Xr = sqrtn(Mod(CX3[i,j], p), 3), Yr = Mod(CY[i,j], p));
      if(Yr^2 != Xr^3 + Mod(16*D0, p), error("off curve"));
      elllog(E68, [Xr/l^2, Yr/l^3], G0, 30))));
  print("   discrete logs, lambda = 25: ", Ltab[1], "   lambda = -25: ", Ltab[2]);
  chk("matrix (9) is reproduced (lambda = 25); lambda = -25 gives its negative mod 30",
      Ltab[1] == [14,26,2;4,16,28;18,12,0] && Ltab[2] == -Ltab[1] % 30);
  chk("eight nonpole residues distinct, all orders divide 15, exponent exactly 15, so [12] does not kill them",
      #Set(vector(8,m, Ltab[1][(m-1)\3+1,(m-1)%3+1])) == 8 && vecmax(vector(8,m, 30/gcd(30, Ltab[1][(m-1)\3+1,(m-1)%3+1]))) == 15
      && vecmin(vector(8,m, (15*Ltab[1][(m-1)\3+1,(m-1)%3+1]) % 30 == 0)) == 1 && (12*Ltab[1][1,1]) % 30 != 0);
  chk("rows mod 6 are constant 2, 4, 0", Ltab[1] % 6 == [2,2,2;4,4,4;0,0,0]);
  my(A = [-8,24], B1 = [16,72], la, lb);
  la = elllog(E68, Mod(A,p), G0, 30); lb = elllog(E68, Mod(B1,p), G0, 30);
  chk("logs of A = (-8,24), B1 = (16,72) are (5, 24); G = A + B1 has log 29 (a generator)", [la, lb] == [5, 24] && (la+lb) % 30 == 29);
  chk("R = 4A + 5B1 has log 20 = 2 mod 6, matching row 0; (4,5) = (1,2) mod 3 (class-68 zero-axis form)",
      (4*la + 5*lb) % 30 == 20 && (4*la+5*lb) % 6 == 2 && [4%3, 5%3] == [1,2]);
  \\ formal parameters of 30A, 30B1 over Q
  my(E = ellinit([0,1088]), zA, zB);
  zA = ellmul(E, A, 30); zB = ellmul(E, B1, 30);
  zA = -zA[1]/zA[2]; zB = -zB[1]/zB[2];
  chk("30A, 30B1 have formal parameters of 29-adic valuation 1 with units 16, 19 mod 29; 16 + 19 != 0",
      valuation(zA,29) == 1 && valuation(zB,29) == 1 && Mod(zA/29,29) == 16 && Mod(zB/29,29) == 19);
  \\ the two sieve primes and annihilators
  my(l1 = 1152921504606848023, l2 = 2305843009213695023, N1 = 1152921503802095559, N2 = 2305843009213695024);
  chk("sieve primes are prime; N_k is #E_68(F_l_k); N_k kills A and B1 mod l_k; gcd(N1 N2, 145) = 1",
      isprime(l1) && isprime(l2) && ellcard(ellinit([0,1088],l1)) == N1 && ellcard(ellinit([0,1088],l2)) == N2
      && ellmul(ellinit([0,1088],l1), Mod(A,l1), N1) == [0] && ellmul(ellinit([0,1088],l1), Mod(B1,l1), N1) == [0]
      && ellmul(ellinit([0,1088],l2), Mod(A,l2), N2) == [0] && ellmul(ellinit([0,1088],l2), Mod(B1,l2), N2) == [0]
      && gcd(N1*N2, 145) == 1);
  chk("gcd(72 N1 N2, 30) = 6, so 72N Z G has index 6 in the procyclic group E(Q_29)", gcd(72*N1*N2, 30) == 6);
}

\\ ================================================================ (B) the analytic branch b(t) with 7 S1 = 13 S2
print("== (B) the branch 7(Z00+Z11) = 13(Z01+Z10) at 29 and at the real place");
\\ marks of the normalized local board at (r, b), r^3 = t; returns [E, Z (3x3 points), cN]
localboard(r, b) = {
  my(t = r^3, P = [t, b*t, 4], C = [0, -9*t, -1], g = grid(P, C), M = g[1], cr, Z = matrix(3,3), cN);
  cr = matrix(3,3,i,j, sqrtn(M[i,j] + (r - r), 3));   \\ r - r is an inexact zero: exact entries become p-adic (or real)
  for(i=1,3, for(j=1,3,
    my(x = 4*prod(k=1,3, if(k==j,1,cr[i,k]))*prod(k=1,3, if(k==i,1,cr[k,j])));
    Z[i,j] = [x/r^2, g[3][i,j]/r^3]));
  cN = 16*g[4]/r^6;
  [ellinit([0, cN]), Z, cN, M]
};
depth(Q) = { if(#Q == 1, return(oo)); valuation(-Q[1]/Q[2], 29) };
padiclog(cN, Q) = flog(cN, -Q[1]/Q[2]);
F29(r, b) = { my(L = localboard(r, b), E = L[1], Z = L[2], S1, S2);
  S1 = elladd(E, Z[1,1], Z[2,2]); S2 = elladd(E, Z[1,2], Z[2,1]);
  7*padiclog(L[3], S1) - 13*padiclog(L[3], S2) };
{
  my(PR = 80, b0 = 2197/137);
  for(n = 1, 2,
    my(r = 29^n*(2 + O(29^PR)), b1 = b0 + O(29^PR), b2 = b0 + 29 + O(29^PR), f1, f2, b3, L, E, Z, S1, S2, W, okd);
    f1 = F29(r, b1); f2 = F29(r, b2);
    for(it = 1, 20, if(f2 == 0 || f2 - f1 == 0, break); b3 = b2 - f2*(b2 - b1)/(f2 - f1); b1 = b2; f1 = f2; b2 = b3; f2 = F29(r, b2));
    L = localboard(r, b2); E = L[1]; Z = L[2];
    S1 = elladd(E, Z[1,1], Z[2,2]); S2 = elladd(E, Z[1,2], Z[2,1]);
    W = elladd(E, ellmul(E, S1, 7), ellneg(E, ellmul(E, S2, 13)));
    okd = depth(Z[3,3]) == n && depth(S1) == 3*n && depth(S2) == 3*n
          && vecmin(vector(8, m, my(i=(m-1)\3+1, j=(m-1)%3+1); valuation(Z[i,j][1],29) == 0 && valuation(Z[i,j][2],29) == 0)) == 1;
    print("   n = ", n, ": v(b - b0) = ", valuation(b2 - b0, 29), ", depth(7S1 - 13S2) = ", depth(W),
          " (working precision 29^", PR, "), depth Z22, S1, S2 = ", [depth(Z[3,3]), depth(S1), depth(S2)]);
    chk(Str("29-adic, n = ", n, ": secant solution b(t) = b0 + O(t), exact word to working precision"),
        valuation(b2 - b0, 29) >= 3*n && depth(W) >= PR - 12*n);
    chk(Str("29-adic, n = ", n, ": only Z22 is a pole (depth n); S1, S2 have depth exactly 3n; other marks have unit coordinates"), okd);
    chk(Str("29-adic, n = ", n, ": congruence (5): 7 x(Z00) - 13 x(Z01) = 0 mod 29^(3n)"),
        valuation(7*Z[1,1][1] - 13*Z[1,2][1], 29) >= 3*n);
    chk(Str("29-adic, n = ", n, ": nine distinct nonzero entries; block entries of valuation 3n, others units"),
        #Set(vector(9, m, L[4][(m-1)\3+1,(m-1)%3+1])) == 9
        && vector(9, m, valuation(L[4][(m-1)\3+1,(m-1)%3+1], 29)) == [3*n,3*n,0,3*n,3*n,0,0,0,0]));
}
\\ real place: small r > 0
{
  my(b0 = 2197/137, prev = 1.);
  localprec(60);
  for(k = 1, 3,
    my(r = [0.2, 0.1, 0.05][k], Fr, b, L, E, Z, S1, S2, W, per, z, ok);
    Fr = (bb -> my(L = localboard(r, bb), E = L[1], Z = L[2], per = E.omega[1],
            z1 = real(ellpointtoz(E, elladd(E, Z[1,1], Z[2,2]))), z2 = real(ellpointtoz(E, elladd(E, Z[1,2], Z[2,1]))));
            z1 -= per*round(z1/per); z2 -= per*round(z2/per); 7*z1 - 13*z2);
    b = solve(bb = b0 - 1, b0 + 1, Fr(bb));
    L = localboard(r, b); E = L[1]; Z = L[2];
    S1 = elladd(E, Z[1,1], Z[2,2]); S2 = elladd(E, Z[1,2], Z[2,1]);
    W = elladd(E, ellmul(E, S1, 7), ellneg(E, ellmul(E, S2, 13)));
    ok = (W == [0] || abs(W[1]) > 10^30) && vecmin(vector(9, m, L[4][(m-1)\3+1,(m-1)%3+1])) > 0
         && #Set(vector(9, m, L[4][(m-1)\3+1,(m-1)%3+1])) == 9 && L[3] > 0;
    print("   real r = ", r, ": b(t) - b0 = ", b - b0, ", |x(7S1 - 13S2)| = ", if(W == [0], "O", abs(W[1])));
    chk(Str("real, r = ", r, ": solution with 7S1 = 13S2, nine distinct positive entries, positive twist"), ok && abs(b - b0) < prev);
    prev = abs(b - b0));
}

\\ ================================================================ (D) the eliminants of section 4 and equation (2)
print("== (D) one-parameter eliminants, derived here from the label arrays");
\\ own affine group law on y^2 = x^3 + b over any field (0 denotes O)
addp(P, Q) = {
  my(m, x3);
  if(P === 0, return(Q)); if(Q === 0, return(P));
  if(P[1] == Q[1], if(P[2] + Q[2] == 0, return(0)); m = 3*P[1]^2/(2*P[2]), m = (Q[2]-P[2])/(Q[1]-P[1]));
  x3 = m^2 - P[1] - Q[1]; [x3, m*(P[1] - x3) - P[2]]
};
negp(P) = if(P === 0, 0, [P[1], -P[2]]);
mulp(P, n) = { my(R = 0, S = if(n < 0, negp(P), P)); n = abs(n); while(n, if(n % 2, R = addp(R, S)); S = addp(S, S); n \= 2); R };
\\ tripling ordinate in terms of y and b, checked against the generic group law
trip(y, b) = y*(y^2-9*b)*(y^6+225*b*y^4-405*b^2*y^2+243*b^3)/(27*(y^2-b)*(y^2+3*b)^3);
{
  chk("tripling ordinate formula of section 1 agrees with the group law on a generic point",
      numerator(mulp(['X,'Y], 3)[2] - trip('Y, 'Y^2 - 'X^3)) == 0);
  \\ duplication in the Cayley coordinate, on y^2 = x^3 + k^2 with x^3 eliminated
  my(K = 'k, P = ['X, 'Y], Q = addp(P, P), f = (pt -> (pt[2]+K)/(pt[2]-K)), w, d);
  w = f(P); d = numerator(f(Q) - (2*w-1)^3/(w*(2-w)^3));
  d = substpol(d, 'X^3, 'Y^2 - K^2);
  chk("duplication of the Cayley coordinate: f(2P) = (2w-1)^3/(w(2-w)^3), w = f(P)", d == 0);
}
\\ label arrays in packet order (rows of the 3x3 are packet rows, columns packet columns)
lab(v, i, j) = v[3*i + j + 1];
arr1 = [[1,0],[0,6],[-1,-4], [-1,-2],[-1,1],[-1,-2], [0,-4],[1,1],[-1,-5]];
arr2 = [[1,0],[0,6],[-1,-3], [-1,-4],[1,5],[1,1], [0,-1],[-1,-2],[0,-5]];
arr3 = [[1,0],[0,6],[-1,2], [-1,-2],[-1,1],[-1,3], [0,-4],[1,3],[-1,3]];
{
  my(Av = [1,0], Vv = [0,1], R, J);
  \\ array 1: packet row 1 is (R, J, R), J = R + 3V; packet column 1 is (6V, J, -(R+V))
  R = lab(arr1,1,0); J = lab(arr1,1,1);
  chk("array 1: repeated R = -A-2V in packet row 1 with J = R + 3V; middle column is (6V, J, -(R+V))",
      lab(arr1,1,2) == R && R == -Av - 2*Vv && J == R + 3*Vv
      && [lab(arr1,0,1), lab(arr1,1,1), lab(arr1,2,1)] == [6*Vv, J, -(R + Vv)]);
  \\ array 2: last packet row (-V, -(A+2V), -5V); middle column (6V, A+5V, -(A+2V))
  chk("array 2: last row (-V, -(A+2V), -5V), middle column (6V, A+5V, -(A+2V))",
      [lab(arr2,2,0), lab(arr2,2,1), lab(arr2,2,2)] == [-Vv, -(Av+2*Vv), -5*Vv]
      && [lab(arr2,0,1), lab(arr2,1,1), lab(arr2,2,1)] == [6*Vv, Av+5*Vv, -(Av+2*Vv)]);
  \\ array 3: last column (J, R, R), R = -A+3V, J = R - V; first row (A, 6V, 2V - A)
  R = lab(arr3,1,2); J = lab(arr3,0,2);
  chk("array 3: last column (J, R, R) with R = -A+3V, J = R - V; first row (A, 6V, 2V-A)",
      lab(arr3,2,2) == R && R == -Av + 3*Vv && J == R - Vv
      && [lab(arr3,0,0), lab(arr3,0,1), lab(arr3,0,2)] == [Av, 6*Vv, 2*Vv - Av]);
}
\\ the repeated-packet curve (10): B = 1/4 - z^3, R = (z, 1/2), J = (z^2, z^3 - 1/2)
{
  my(B = 1/4 - 'z^3, R = ['z, 1/2], J = ['z^2, 'z^3 - 1/2], H, L, Y, e1, f1, V, A6, A, S6, T, e3, f3, hashp = 2^61 - 1);
  chk("(10): R and J lie on y^2 = x^3 + B and (R, R, J) satisfies the packet trace 2 y_R y_J + y_R^2 + B = 0",
      R[2]^2 == R[1]^3 + B && J[2]^2 == J[1]^3 + B && 2*R[2]*J[2] + R[2]^2 + B == 0);
  \\ array 1: H = 6V = 2(J - R), L = 3(R+V) = 2R + J, Y = y(R+V) from the middle packet, then y(3(R+V)) = y(L)
  H = mulp(addp(J, negp(R)), 2); L = addp(mulp(R, 2), J);
  Y = (H[2]*J[2] + B)/(H[2] + J[2]);
  e1 = numerator(trip(Y, B) - L[2]); e1 /= content(e1);
  f1 = factor(e1);
  print("   array 1: degree ", poldegree(e1), ", factor degrees ", vecsort(apply(poldegree, f1[,1]~)), ", multiplicities ", Set(f1[,2]~),
        ", rational roots ", nfroots(, e1), ", hash ", Mod(subst(e1/pollead(e1), 'z, 2), hashp));
  chk("array 1: eliminant of degree 195 with irreducible factors of degrees 1, 1, 3, 62, 128; rational roots 1, 1/2",
      poldegree(e1) == 195 && vecsort(apply(poldegree, f1[,1]~)) == [1,1,3,62,128] && Set(f1[,2]~) == [1]
      && Set(nfroots(, e1)) == Set([1, 1/2]));
  my(E8 = ellinit([0,8]), D8 = elladd(E8, [1,-3], ellneg(E8, [2,4])));
  chk("array 1, z = 1: J = R;  z = 1/2: on y^2 = x^3 + 8, J - R = (1,-3) - (2,4) = (-2,0) has order 2",
      subst(J,'z,1) == subst(R,'z,1) && subst(B,'z,1/2)*64 == 8 && D8 == [-2,0] && ellorder(E8, D8) == 2
      && [4*subst(R[1],'z,1/2), 8*subst(R[2],'z,1/2)] == [2,4] && [4*subst(J[1],'z,1/2), 8*subst(J[2],'z,1/2)] == [1,-3]);
  \\ array 3: V = R - J, A = 3V - R; trace of the first row (A, 6V, 2V - A)
  V = addp(R, negp(J)); A = addp(mulp(V, 3), negp(R)); S6 = mulp(V, 6); T = addp(mulp(V, 2), negp(A));
  e3 = numerator(A[2]*S6[2] + A[2]*T[2] + S6[2]*T[2] + B); e3 /= content(e3);
  f3 = factor(e3);
  print("   array 3: degree ", poldegree(e3), ", factor degrees ", vecsort(apply(poldegree, f3[,1]~)), ", rational roots ", nfroots(, e3),
        ", hash ", Mod(subst(e3/pollead(e3), 'z, 2), hashp));
  chk("array 3: eliminant of degree 190, irreducible factors of degrees 62 and 128, no rational root",
      poldegree(e3) == 190 && vecsort(apply(poldegree, f3[,1]~)) == [62,128] && Set(f3[,2]~) == [1] && #nfroots(, e3) == 0);
}
\\ array 2 and equation (2): curve y^2 = x^3 + (t^2-1)^2, V = (t^2-1, t(t^2-1)), K = t^2 - 1, so t = y(V)/K
{
  my(K = 't^2 - 1, V = ['t^2 - 1, 't*('t^2 - 1)], f, mV, u, w2, w5, Yn, e1, e2, e3, eq, f2, eq48, hashp = 2^61 - 1);
  f = (pt -> (pt[2] + K)/(pt[2] - K));
  mV = vector(6); mV[1] = V; mV[2] = addp(V, V); mV[3] = addp(mV[2], V); mV[4] = addp(mV[3], V);
  mV[5] = addp(mV[3], mV[2]); mV[6] = addp(mV[5], V);
  chk("V lies on y^2 = x^3 + K^2 and the chain gives 6V = 2(3V)", V[2]^2 == V[1]^3 + K^2 && mV[6] == addp(mV[3], mV[3]));
  u = vector(6, j, f(mV[j]));
  \\ equation (2): f(5V) f(4V)^2 f(2V)^2 = 1
  eq48 = numerator(u[5]*u[4]^2*u[2]^2 - 1); eq48 /= content(eq48); if(pollead(eq48) < 0, eq48 = -eq48);
  print("   equation (2): degree ", poldegree(eq48), ", leading coefficient ", pollead(eq48), ", factor degrees ", vecsort(apply(poldegree, factor(eq48)[,1]~)));
  chk("(2): degree 48, leading coefficient 269, irreducible; mod 5 coprime to t^25 - t",
      poldegree(eq48) == 48 && pollead(eq48) == 269 && polisirreducible(eq48)
      && poldegree(gcd(Mod(1,5)*eq48, Mod(1,5)*('t^25 - 't))) == 0);
  \\ array 2: w2 = f(A+2V) = 1/(u1 u5), w5 = f(A+5V) = w2/u6; normalized ordinates Y = (w+1)/(w-1)
  w2 = 1/(u[1]*u[5]); w5 = w2/u[6];
  Yn = [(w2 + 1)/(w2 - 1), mV[3][2]/K, -(w5 + 1)/(w5 - 1)];       \\ A+2V, 3V, -(A+5V); they sum to O
  e1 = Yn[1] + Yn[2] + Yn[3]; e2 = Yn[1]*Yn[2] + Yn[1]*Yn[3] + Yn[2]*Yn[3]; e3 = Yn[1]*Yn[2]*Yn[3];
  eq = numerator(27*(e3 + e1)^2 - e2*(e2 + 9)^2); eq /= content(eq);
  f2 = factor(eq);
  print("   array 2: degree ", poldegree(eq), ", factor degrees ", vecsort(apply(poldegree, f2[,1]~)), ", multiplicities ", Set(f2[,2]~),
        ", hash ", Mod(subst(eq/pollead(eq), 't, 2), hashp));
  chk("array 2: eliminant of degree 264 with irreducible factors of degrees 78 and 186 (no root of degree <= 2)",
      poldegree(eq) == 264 && vecsort(apply(poldegree, f2[,1]~)) == [78,186] && Set(f2[,2]~) == [1]);
}
\\ identity (11): three finite points on a line y = m x + b
{
  my(B = 'B, m = 'm, b = 'b, pol = ('y - b)^3 - m^3*('y^2 - B), e1, e2, e3);
  e1 = -polcoef(pol,2,'y)/polcoef(pol,3,'y); e2 = polcoef(pol,1,'y)/polcoef(pol,3,'y); e3 = -polcoef(pol,0,'y)/polcoef(pol,3,'y);
  \\ the ordinates of the intersections of y = mx + b with y^2 = x^3 + B are the roots of pol: (y-b)^3 = m^3 x^3 = m^3 (y^2 - B)
  chk("(11): 27(e3 + B e1)^2 = e2 (e2 + 9B)^2 for the ordinates of the three intersections of y = mx + b",
      27*(e3 + B*e1)^2 - e2*(e2 + 9*B)^2 == 0);
}

\\ ================================================================ (E) local tests of the Fermat projection (3) and of b_p = s_p
print("== (E) local boards: complete pole packet, crossing depth, b_p = s_p, and the Eisenstein norm");
PRE = 60;
\\ normalized local board at p from exact labels (v(Delta) = 6n): marks on Y^2 = X^3 + cN
pboard(p, P, C, n) = {
  my(g = grid(P, C), M = g[1], z0 = O(p^PRE), cr, Z = matrix(3,3), cN);
  cr = matrix(3,3,i,j, sqrtn(M[i,j] + z0, 3));
  for(i=1,3, for(j=1,3,
    my(x = 4*prod(k=1,3, if(k==j,1,cr[i,k]))*prod(k=1,3, if(k==i,1,cr[k,j])));
    Z[i,j] = [x/p^(2*n), (g[3][i,j] + z0)/p^(3*n)]));
  cN = (16*g[4] + z0)/p^(6*n);
  [ellinit([0, cN]), Z, cN, M, g[4]]
};
\\ pole depth: -v(X)/2 when the abscissa is not integral (points near a flex have v(X) > 0 and depth 0)
pdepth(p, Q) = if(#Q == 1, oo, max(0, -valuation(Q[1], p)/2));
\\ p-adic elliptic log on the good model: multiply into the formal group first
plog(p, E, cN, Q) = {
  my(N = ellcard(ellinit([0, Mod(truncate(cN), p)])), R = ellmul(E, Q, N));
  if(#R == 1, return(O(p^PRE)));
  flog(cN, -R[1]/R[2])/N
};
\\ Part VI (1): s_p for transversal tau (perm of 1..3), p >= 5
sp61(M, D, p, tau) = {
  my(u = matrix(3,3,i,j, valuation(M[i,j], p)/3), a = matrix(3,3), sig = valuation(D, p)\6, g = oo);
  for(i=1,3, for(j=1,3, a[i,j] = sum(k=1,3, if(k==j,0,u[i,k])) + sum(k=1,3, if(k==i,0,u[k,j]))));
  for(i=1,3, my(jk = setminus([1,2,3],[i])); g = min(g, u[jk[1],tau[jk[2]]] + u[jk[2],tau[jk[1]]]));
  min(sig, vecmax(a)/2) - g
};
iscuberes(p, a) = (valuation(a, p) % 3 == 0) && ispower(Mod(a/p^valuation(a,p), p), 3);
\\ build a single-divisible-cell board: M_00 = p^(3U) * unit, v(Delta) = 6n exactly.
\\ If 6n < 3U, solve s2 = p^(3n) * unit (linear in P_2); then v(Delta) = v(s2^2) = 6n.
\\ If 6n >= 3U, U must be even (Delta(P_2) is then a quadratic with a square discriminant class);
\\ take a p-adic root and move off it by the right power of p.
single(p, n, U) = {
  my(unit = (() -> my(a); until(a % p, a = random(p^3) + 1); a));
  for(tries = 1, 100000,
    my(C = [0, unit(), unit()], P01 = [p^(3*U)*unit()^3, unit()], Dl, S2, cand = List(), P, g, ok);
    if(#Set([0, C[2] % p, C[3] % p, P01[2] % p]) < 4, next);
    if(!(iscuberes(p, -C[2]) && iscuberes(p, -C[3]) && iscuberes(p, P01[2]) && iscuberes(p, P01[2] - C[2])
         && iscuberes(p, P01[2] - C[3])), next);
    Dl = grid([P01[1], P01[2], 'X], C);
    if(6*n < 3*U,
      S2 = sym([P01[1], P01[2], 'X])[2] - sym(C)[2];
      listput(cand, polcoef(S2, 0, 'X)*0 + (p^(3*n)*unit() - polcoef(S2, 0, 'X))/polcoef(S2, 1, 'X)),
      my(rts = polrootspadic(Dl[4], p, PRE));
      for(k = 1, #rts, my(e = 6*n - valuation(subst(deriv(Dl[4],'X), 'X, rts[k]), p));
        if(e >= 1, listput(cand, truncate(rts[k]) + p^e*(1 + p*random(p))))));
    foreach(Vec(cand), x,
      P = [P01[1], P01[2], x]; g = grid(P, C);
      if(valuation(g[4], p) != 6*n, next);
      ok = 1;
      for(i=1,3, for(j=1,3, my(v = valuation(g[1][i,j], p));
        if(v != if(i==1 && j==1, 3*U, 0) || !iscuberes(p, g[1][i,j]), ok = 0)));
      if(#Set(concat(P, C)) < 6, ok = 0);
      if(ok, return([P, C]))));
  error(Str("no board found for ", [p, n, U]))
};
\\ three separated pairs on the diagonal: M_ii = p^(3U_i) * unit
separated(p, Us) = {
  my(unit = (() -> my(a); until(a % p, a = random(p^3) + 1); a));
  for(tries = 1, 100000,
    my(C = vector(3, i, random(p^3)+1), P, g, ok = 1, v);
    P = vector(3, i, C[i] + p^(3*Us[i])*unit()^3);
    g = grid(P, C);
    for(i=1,3, for(j=1,3, v = valuation(g[1][i,j], p);
      if(v != if(i==j, 3*Us[i], 0) || !iscuberes(p, g[1][i,j]), ok = 0)));
    if(ok && valuation(g[4], p) % 6 == 0 && valuation(g[4], p) >= 6, return([P, C])));
  error("no separated board")
};
\\ Eisenstein integers as polmods; norm
eis(a, b) = Mod(a + b*'w, 'w^2 + 'w + 1);
enorm(x) = norm(x);
{
  my(cases = List(), total = 0, failures = 0);
  \\ (no residue pattern of a single divisible cell on a cube board exists at p = 7 or 13, by a direct count;
  \\  split primes are therefore tested at 19 and 31)
  foreach([[5,1,3],[5,1,2],[5,2,2],[5,3,4],[11,1,4],[11,2,2],[11,3,2],[17,2,2],[19,1,3],[19,2,2],[19,2,4],[31,1,2],[31,3,2]], cs,
    listput(cases, ["single", cs]));
  foreach([[5,[1,2,3]],[11,[2,3,3]],[19,[1,2,2]],[31,[2,2,3]]], cs, listput(cases, ["separated", cs]));
  foreach(Vec(cases), cs,
    my(p, n, U, PC, B, E, Z, cN, M, D, L, crossing, k, u, phases, best = -1, bestW, lw, lZ, logs, sp, spall,
       ok = 1, sigma3, wp, theta, NN, coef, dvec, I, ch, plast);
    p = cs[2][1];
    if(cs[1] == "single",
      n = cs[2][2]; U = cs[2][3]; PC = single(p, n, U);
      L = [[1,1],[2,2],[3,3]]; crossing = [[1,2],[2,1],[3,3]];          \\ pole packet through the corner; crossing (01,10,22)
      k = max(0, n - U/2); u = n - k,
      \\ separated: n = v(Delta)/6; crossing swaps the pair with the largest U_i + U_j
      PC = separated(p, cs[2][2]); n = valuation(grid(PC[1], PC[2])[4], p)/6;
      my(Us = cs[2][2], pr = [1,2]); for(i=1,3, for(j=i+1,3, if(Us[i]+Us[j] > Us[pr[1]]+Us[pr[2]], pr = [i,j])));
      L = [[1,1],[2,2],[3,3]]; plast = setminus([1,2,3], pr)[1];
      crossing = [[pr[1],pr[2]],[pr[2],pr[1]],[plast,plast]];
      k = max(0, n - (Us[pr[1]] + Us[pr[2]])/2); u = n - k);
    B = pboard(p, PC[1], PC[2], n); E = B[1]; Z = B[2]; cN = B[3]; M = B[4]; D = B[5];
    \\ depths along the pole packet and the crossing
    if([pdepth(p, Z[L[1][1],L[1][2]]), pdepth(p, Z[L[2][1],L[2][2]]), pdepth(p, Z[L[3][1],L[3][2]])] != [n,n,n], ok = 0);
    if([pdepth(p, Z[crossing[1][1],crossing[1][2]]), pdepth(p, Z[crossing[2][1],crossing[2][2]])] != [k,k], ok = 0);
    \\ (b) sum of cubed logs on the complete pole packet
    lZ = vector(3, m, plog(p, E, cN, Z[L[m][1], L[m][2]]));
    sigma3 = valuation(lZ[1]^3 + lZ[2]^3 + lZ[3]^3, p);
    if(sigma3 < 5*n, ok = 0);
    \\ (c) preferred sums W = Z_a + [zeta] Z_b over the six phases available in Q_p
    wp = if(p % 3 == 1, polrootspadic('w^2 + 'w + 1, p, PRE)[1], 0);
    phases = if(p % 3 == 1, [[1,0],[-1,0],[0,1],[0,-1],[-1,-1],[1,1]], [[1,0],[-1,0]]);   \\ zeta = a + b w
    my(Pa = Z[crossing[1][1], crossing[1][2]], Pb = Z[crossing[2][1], crossing[2][2]]);
    foreach(phases, ph,
      my(zeta = ph[1] + ph[2]*wp, Qb, W, dW);
      \\ [w] acts by (x, y) -> (w x, y); [-1] by negation; zeta in {+-1, +-w, +-w^2}
      Qb = if(ph == [1,0], Pb, ph == [-1,0], ellneg(E, Pb),
              ph == [0,1], [wp*Pb[1], Pb[2]], ph == [0,-1], ellneg(E, [wp*Pb[1], Pb[2]]),
              ph == [-1,-1], [wp^2*Pb[1], Pb[2]], ellneg(E, [wp^2*Pb[1], Pb[2]]));
      W = elladd(E, Pa, Qb); dW = pdepth(p, W);
      if(dW > best, best = dW; bestW = [W, ph, zeta, Qb]));
    if(best < n + 2*u, ok = 0);
    \\ CM convention: log(W) = log(Z_a) + zeta * log(Z_b), with zeta the coordinate action on x
    lw = plog(p, E, cN, bestW[1]);
    if(valuation(lw - (plog(p, E, cN, Pa) + bestW[3]*plog(p, E, cN, Pb)), p) < PRE - 20, ok = 0);
    \\ (d) Part VI (1): s_p for the transversal through the pole packet equals u; no transversal exceeds it
    spall = vector(6, m, sp61(M, D, p, Vec(numtoperm(3, m-1))));
    sp = sp61(M, D, p, [1,2,3]);
    if(sp != u || vecmax(spall) > u, ok = 0);
    \\ (e) Eisenstein norm in a model rank-two lattice: logs written as a + b*theta mod p^NN
    NN = 3*n + 2*u + 6; theta = 1 + p*random(p^NN);
    coef = vector(9, m, my(i = (m-1)\3+1, j = (m-1)%3+1, lg = plog(p, E, cN, Z[i,j]), bb = random(11) - 5);
                  [lift(Mod(truncate(lg - bb*theta), p^NN)), bb]);
    my(c = (ij -> coef[3*(ij[1]-1) + ij[2]]), ca = c(crossing[1]), cb = c(crossing[2]), zw, wv);
    zw = eis(bestW[2][1], bestW[2][2]);
    wv = [ca[1] + zw*cb[1], ca[2] + zw*cb[2]];                 \\ W in Z[w]^2
    dvec = vector(3, m, my(cc = c(L[m])); wv[1]*cc[2] - wv[2]*cc[1]);
    if(vecmin(vector(3, m, dvec[m] != 0)),
      I = enorm(dvec[1]^3 + dvec[2]^3 + dvec[3]^3),
      my(i0 = vecmin(vector(3, m, if(dvec[m] == 0, m, 9))), J = c([3,1])); I = enorm(wv[1]*J[2] - wv[2]*J[1]));
    if(I == 0 || valuation(I, p) < if(p % 3 == 2, 4*u, 2*u), ok = 0);
    total++; if(!ok, failures++);
    print("   ", cs[1], " p = ", p, ", n = ", n, ", ", if(cs[1] == "single", Str("U = ", U), Str("U_i = ", cs[2][2])),
          ": k = ", k, ", u = ", u, ", s_p = ", sp, ", v(sum l^3) = ", sigma3, " (>= 5n = ", 5*n, ")",
          ", best depth(W) = ", best, " (>= n+2u = ", n + 2*u, "), v_p(N(sum d^3)) = ", valuation(I, p),
          if(ok, "  ok", "  FAILED")));
  chk(Str("claim (i), local data: all ", total, " boards satisfy the depth pattern, v(sum l^3) >= 5n, depth(W) >= n + 2u, b_p = s_p, and the norm divisibility"),
      failures == 0);
}
print(if(ok_all, "ALL PASS", "SOME CHECK FAILED"));
