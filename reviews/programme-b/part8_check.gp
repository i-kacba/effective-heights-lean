\\ Referee replay for Programme B, Part VIII (reviews/programme-b/REVIEW-PART8.md).
\\ Written from the definitions; shares no code with the author's part8_*.py scripts.
\\ Run from the repository root:  gp -fq reviews/programme-b/part8_check.gp < /dev/null
default(parisize, 64000000); default(nbthreads, 1); setrand(20261203);
ok_all = 1;
chk(name, c) = { if(!c, ok_all = 0); print(if(c, "PASS ", "FAIL "), name); };

\\ own affine group law on y^2 = x^3 + b over any field (0 denotes O)
addp(P, Q) = {
  my(m, x3);
  if(P === 0, return(Q)); if(Q === 0, return(P));
  if(P[1] == Q[1], if(P[2] + Q[2] == 0, return(0)); m = 3*P[1]^2/(2*P[2]), m = (Q[2]-P[2])/(Q[1]-P[1]));
  x3 = m^2 - P[1] - Q[1]; [x3, m*(P[1] - x3) - P[2]]
};
negp(P) = if(P === 0, 0, [P[1], -P[2]]);
mulp(P, n) = { my(R = 0, S = if(n < 0, negp(P), P)); n = abs(n); while(n, if(n % 2, R = addp(R, S)); S = addp(S, S); n \= 2); R };
zdepth(P, p) = if(P === 0, oo, valuation(-P[1]/P[2], p));       \\ v_p of the formal parameter z = -x/y

\\ ================================================================ (A) the 3-adic argument on y^2 = x^3 + 17
print("== (A) class 68 at 3: model y^2 = x^3 + 17, basis A = (-2,3), B = (4,9)");
A = [-2, 3]; B = [4, 9]; AmB = addp(A, negp(B));
{
  chk("A, B on y^2 = x^3 + 17; they are (-8,24), (16,72) on y^2 = x^3 + 1088 after (x,y) -> (4x, 8y); A - B = (2,5)",
      A[2]^2 == A[1]^3 + 17 && B[2]^2 == B[1]^3 + 17 && [4*A[1], 8*A[2]] == [-8,24] && [4*B[1], 8*B[2]] == [16,72] && AmB == [2,5]);
  my(d = [zdepth(mulp(A,6),3), zdepth(mulp(B,6),3), zdepth(mulp(AmB,6),3)]);
  chk(Str("depths at 3 of 6A, 6B, 6(A-B) are 1, 2, 1  ", d), d == [1,2,1]);
  chk("18A, 18B, 18(A-B) have depth >= 2 (so 18 Lambda and 72 Lambda lie in E_2)",
      zdepth(mulp(A,18),3) >= 2 && zdepth(mulp(B,18),3) >= 2 && zdepth(mulp(AmB,18),3) >= 2);
  chk("no integral point of y^2 = x^3 + 17 over Z_3 has 3 | x (17 = 2 is a non-square mod 3)", !issquare(Mod(17, 3)));
  \\ residue orders in Lambda/72Lambda
  my(ordv = (v -> 72/gcd(72, gcd(v[1], v[2]))), allR = 1);
  for(i = 0, 71, for(j = 0, 71, if([i%3, j%3] == [1,2], allR = allR && ordv([i,j]) % 9 == 0)));
  chk("every R = iA + jB with (i,j) = (1,2) mod 3 has order divisible by 9 in Lambda/72Lambda", allR);
  chk("no-zero-axis pair residues (-2,-2), (-1,-3), (-3,-1) have orders 36, 72, 72",
      [ordv([-2,-2]), ordv([-1,-3]), ordv([-3,-1])] == [36,72,72]);
  chk("R = 16A + 8B has (16,8) = (1,2) mod 3 and order 9 mod 72 Lambda", [16%3, 8%3] == [1,2] && ordv([16,8]) == 9);
  my(R = addp(mulp(A,16), mulp(B,8)));
  chk(Str("R = 16A + 8B: v_2(x(R)) = 5, v_2(y(R)) = 0  ", [valuation(R[1],2), valuation(R[2],2)]),
      [valuation(R[1],2), valuation(R[2],2)] == [5,0]);
}
\\ identity (2): -H(P,S)/(3 z(S)) = 1/x(P) mod 3^m for integral P with unit abscissa and S in E_m
Hfun(P, S) = { my(Q = addp(negp(P), S)); (P[2] + Q[2])/(P[2]*Q[2] + 17) };
{
  my(cnt = 0, bad = 0, minexcess = oo);
  \\ exact rational points: P in the outer rows (P = +-R + 72 lambda) and S in 72 Lambda (and deeper)
  my(R = addp(mulp(A,16), mulp(B,8)), Ps = List(), Ss = List());
  foreach([[1,0],[0,1],[1,1],[2,-1]], lam, listput(Ps, addp(R, addp(mulp(A,72*lam[1]), mulp(B,72*lam[2])))));
  listput(Ps, negp(R)); listput(Ps, AmB); listput(Ps, addp(AmB, mulp(A, 3)));
  foreach([[1,0],[0,1],[1,-1],[3,0],[0,9],[2,5]], mu, listput(Ss, addp(mulp(A, 72*mu[1]), mulp(B, 72*mu[2]))));
  foreach(Vec(Ps), P, foreach(Vec(Ss), S,
    my(m = zdepth(S, 3), H = Hfun(P, S), e = -H/(3*(-S[1]/S[2])) - 1/P[1]);
    if(valuation(P[1], 3) != 0, next);
    cnt++; my(v = if(e == 0, oo, valuation(e, 3)));
    if(v < m, bad++); minexcess = min(minexcess, v - m)));
  \\ 3-adic points, including points reducing to the cusp (x = 1, y = 0 mod 3)
  my(PR = 40, tested3 = 0);
  for(k = 1, 400,
    my(x = random(3^12) + O(3^PR), y2, P, S, m);
    if(valuation(x, 3) != 0, next);
    y2 = x^3 + 17; if(!issquare(y2), next);
    P = [x, sqrt(y2)];
    \\ a formal point of depth m: multiply a rational point into E_m and convert
    m = 1 + random(4);
    S = mulp([A[1] + O(3^PR), A[2] + O(3^PR)], 6*3^(m-1)*(1 + 3*random(5)));
    if(zdepth(S, 3) != m, S = mulp([B[1] + O(3^PR), B[2] + O(3^PR)], 2*3^(m-1)));
    m = zdepth(S, 3);
    my(H = Hfun(P, S), e = -H/(3*(-S[1]/S[2])) - 1/P[1], v = valuation(e, 3));
    cnt++; tested3 += (Mod(truncate(P[1]), 3) == 1);
    if(v < m, bad++); minexcess = min(minexcess, v - m));
  chk(Str("identity (2) holds on ", cnt, " pairs (exact rational and 3-adic, ", tested3, " with P reducing to the cusp); min v(error) - m = ", minexcess),
      bad == 0 && tested3 > 0);
}

\\ ================================================================ (B) the ratio menu
print("== (B) the ratio menu in the mass sector");
{
  my(pairs = List(), keep = List());
  for(a = 1, 15, for(b = -a, a, if(b != 0 && a != b && gcd(a, b) == 1, listput(pairs, [a,b]))));
  foreach(Vec(pairs), ab, if((ab[1] - ab[2]) % 9 == 0, listput(keep, ab)));
  chk(Str("143 normalized coprime ratios with max(a^2,b^2) < 240; exactly ten have a = b mod 9: ", Vec(keep)),
      #pairs == 143 && #keep == 10 && 15^2 < 240 && 16^2 > 240);
  my(bound = (h, c) -> 4*h/(h/40 - c));
  my(eight = select(ab -> ab[1]^2 < bound(120, 0.354), Vec(keep)));
  chk(Str("with the floor 0.354 (Prior): at h = 120 the bound is ", bound(120, .354), " < 196, leaving eight: ", eight),
      bound(120, .354) < 196 && #eight == 8);
  chk(Str("with the Prior-free floor 0.677: at h = 120 the bound is ", bound(120, .677), " > 196, so (14,5) and (14,-13) stay"),
      bound(120, .677) > 196);
  my(h1 = 120, h2 = 120);
  while(bound(h1, .677) >= 196, h1++); while(bound(h2, .677) >= 169, h2++);
  chk(Str("with 0.677: eight for h >= ", h1, "; the two entries of size 13 drop for h >= ", h2, " (0.354 gives 267)"),
      h1 == 148 && h2 == 509 && bound(267, .354) < 169);
}

\\ ================================================================ (D) the 10:1 local model at 401 and at the real place
print("== (D) the 10:1 model: P = (t, b t, 22), C = (0, -1124 t, -1), b(0) = 8992");
sym(v) = [v[1]+v[2]+v[3], v[1]*v[2]+v[1]*v[3]+v[2]*v[3], v[1]*v[2]*v[3]];
grid(P, C) = {
  my(M = matrix(3,3,i,j, P[i]-C[j]), sp = sym(P), sc = sym(C), s1 = sp[1]-sc[1],
     s2 = sp[2]-sc[2], s3 = sp[3]-sc[3], X3 = matrix(3,3), Y = matrix(3,3));
  for(i=1,3, for(j=1,3,
    my(rb = prod(k=1,3, if(k==j,1,M[i,k])), cb = prod(k=1,3, if(k==i,1,M[k,j])));
    X3[i,j] = 64*rb*cb; Y[i,j] = 4*(rb + cb - s1*M[i,j])));
  [M, X3, Y, s2^2 - 4*s1*s3, s1, s2, s3]
};
\\ formal log of y^2 = x^3 + c in the parameter 'z, as a polynomial
formallog() = { my(w = 'z^3 + O('z^75)); for(k=1, 70, w = 'z^3 + 'c*w^3 + O('z^75)); truncate(intformal(deriv('z/w,'z)/(2*(-1/w))) + O('z^73)) };
FLOG = formallog();
chk("formal logarithm of y^2 = x^3 + c starts z + (3/7)c z^7", polcoef(FLOG, 1, 'z) == 1 && polcoef(FLOG, 7, 'z) == 3/7*'c);
flog(cc, zz) = subst(subst(FLOG, 'c, cc), 'z, zz);
EE = -1124; CC = 22; B0 = 8992; PP = 401;
{
  my(g = grid(['t, 'b*'t, CC], [0, EE*'t, -1]), M = g[1], X3 = g[2], Y = g[3], D = g[4], H, D0);
  chk("y^2 = x^3 + 16 Delta for all nine marks, identically", vecmin(vector(9, m, my(i=(m-1)\3+1, j=(m-1)%3+1); Y[i,j]^2 == X3[i,j] + 16*D)) == 1);
  chk("block values t(1, 1125; b, b + 1124); limiting abscissa ratio cubed (1-e)b/(b-e) = 1000 at b0 = 8992",
      [M[1,1], M[1,2], M[2,1], M[2,2]] == ['t, 1125*'t, 'b*'t, ('b+1124)*'t] && 1125*B0/(B0 + 1124) == 1000);
  my(der = deriv(1125*'b/('b + 1124), 'b));
  chk("its derivative in b is nonzero at b0, over the reals and modulo 401", subst(der,'b,B0) != 0 && valuation(subst(der,'b,B0), PP) == 0);
  H = CC*(1 + B0) + EE; D0 = H^2 - 4*CC*(CC+1)*B0;
  chk("D0 = H^2 - 4c(c+1)b = 38681345476 > 0 equals Delta/t^2 at t = 0", D0 == 38681345476 && subst(subst(D/'t^2,'t,0),'b,B0) == D0);
  my(lams = select(l -> Mod(16*D0, PP) == 17*Mod(l, PP)^6, vector(PP-1, i, i)));
  chk(Str("16 D0 = 17 lambda^6 mod 401 exactly for lambda = +-2: ", lams), Set(lams) == Set([2, 399]));
  my(CX3 = matrix(3,3), CY = matrix(3,3), ok = 1);
  for(i=1,3, for(j=1,3, if(i==3 && j==3, next);
    my(a = X3[i,j]/'t^2, c = Y[i,j]/'t);
    if(valuation(numerator(a),'t) != valuation(denominator(a),'t), ok = 0);
    CX3[i,j] = subst(subst(a,'t,0),'b,B0); CY[i,j] = subst(subst(c,'t,0),'b,B0)));
  my(pole = X3[3,3]/'t^2);
  chk("only Z_22 is a pole; the pairs (00,11) and (01,10) are exact opposites at t = 0",
      ok && valuation(numerator(pole),'t) - valuation(denominator(pole),'t) == -2
      && CX3[1,1] == CX3[2,2] && CY[1,1] == -CY[2,2] && CX3[1,2] == CX3[2,1] && CY[1,2] == -CY[2,1]);
  \\ reduction mod 401 to y^2 = x^3 + 17 and logs base G = 72A
  my(E = ellinit([0,17], PP), G = ellmul(E, Mod(A, PP), 72), Lt = vector(2));
  chk("E_17(F_401) has order 402; G = 72A = (78,97) has order 67; 72B and R reduce into <G>; [402]A has depth 1 at 401",
      ellcard(E) == 402 && G == [Mod(78,PP), Mod(97,PP)] && ellorder(E, G) == 67
      && ellorder(E, ellmul(E, Mod(B,PP), 72)) == 67 && ellorder(E, ellmul(E, Mod(addp(mulp(A,16), mulp(B,8)), PP), 1)) == 67
      && zdepth(mulp([A[1] + O(PP^6), A[2] + O(PP^6)], 402), PP) == 1 && 67*72 == 12*402);
  for(s = 1, 2, my(l = Mod([2, -2][s], PP));
    Lt[s] = matrix(3,3,i,j, if(i==3 && j==3, 0,
      my(Xr = sqrtn(Mod(CX3[i,j], PP), 3), Yr = Mod(CY[i,j], PP), Pt = [Xr/l^2, Yr/l^3]);
      if(ellorder(E, Pt) != 67, error("not in the order-67 subgroup"));
      elllog(E, Pt, G, 67))));
  print("   401 logs base 72A, lambda = 2: ", Lt[1], "   lambda = -2: ", Lt[2]);
  chk("the log matrix [48,53,5; 14,19,42; 30,66,0] mod 67 is reproduced (one of the two scalings); all eight in <G>, distinct",
      (Lt[1] == [48,53,5;14,19,42;30,66,0] || Lt[2] == [48,53,5;14,19,42;30,66,0])
      && #Set(vector(8, m, Lt[1][(m-1)\3+1,(m-1)%3+1])) == 8);
}
\\ the analytic branch S1 = 10 S2 at 401 and at the real place
localboard(r, b) = {
  my(t = r^3, g = grid([t, b*t, CC], [0, EE*t, -1]), M = g[1], cr, Z = matrix(3,3), cN);
  cr = matrix(3,3,i,j, sqrtn(M[i,j] + (r - r), 3));
  for(i=1,3, for(j=1,3,
    my(x = 4*prod(k=1,3, if(k==j,1,cr[i,k]))*prod(k=1,3, if(k==i,1,cr[k,j])));
    Z[i,j] = [x/r^2, g[3][i,j]/r^3]));
  cN = 16*g[4]/r^6;
  [ellinit([0, cN]), Z, cN, M]
};
Fword(r, b) = { my(L = localboard(r, b), E = L[1], Z = L[2], S1, S2);
  S1 = elladd(E, Z[1,1], Z[2,2]); S2 = elladd(E, Z[1,2], Z[2,1]);
  flog(L[3], -S1[1]/S1[2]) - 10*flog(L[3], -S2[1]/S2[2]) };
{
  my(PR = 60);
  for(n = 1, 2,
    my(r = PP^n*(3 + O(PP^PR)), b1 = B0 + O(PP^PR), b2 = B0 + PP + O(PP^PR), f1, f2, b3, L, E, Z, S1, S2, W);
    f1 = Fword(r, b1); f2 = Fword(r, b2);
    for(it = 1, 20, if(f2 == 0 || f2 - f1 == 0, break); b3 = b2 - f2*(b2 - b1)/(f2 - f1); b1 = b2; f1 = f2; b2 = b3; f2 = Fword(r, b2));
    L = localboard(r, b2); E = L[1]; Z = L[2];
    S1 = elladd(E, Z[1,1], Z[2,2]); S2 = elladd(E, Z[1,2], Z[2,1]);
    W = elladd(E, S1, ellneg(E, ellmul(E, S2, 10)));
    print("   401-adic n = ", n, ": v(b - b0) = ", valuation(b2 - B0, PP), ", depth(S1 - 10 S2) = ", if(#W == 1, "oo", valuation(-W[1]/W[2], PP)),
          ", depths Z22, S1, S2 = ", [valuation(-Z[3,3][1]/Z[3,3][2], PP), valuation(-S1[1]/S1[2], PP), valuation(-S2[1]/S2[2], PP)]);
    chk(Str("401-adic, n = ", n, ": exact word S1 = 10 S2 to working precision; only Z22 a pole (depth n); sums of depth 3n; nine distinct cubes"),
        (#W == 1 || valuation(-W[1]/W[2], PP) >= PR - 12*n) && valuation(-Z[3,3][1]/Z[3,3][2], PP) == n
        && valuation(-S1[1]/S1[2], PP) == 3*n && valuation(-S2[1]/S2[2], PP) == 3*n
        && vecmin(vector(8, m, my(i=(m-1)\3+1, j=(m-1)%3+1); valuation(Z[i,j][1], PP) == 0)) == 1
        && #Set(vector(9, m, L[4][(m-1)\3+1,(m-1)%3+1])) == 9));
}
{
  my(prev = 1.);
  localprec(60);
  for(k = 1, 3,
    my(r = [0.02, 0.01, 0.005][k], Fr, b, L, E, Z, S1, S2, W, ok);   \\ inside entries ~ 10^4 t must be small
    Fr = (bb -> my(L = localboard(r, bb), E = L[1], Z = L[2], per = E.omega[1],
            z1 = real(ellpointtoz(E, elladd(E, Z[1,1], Z[2,2]))), z2 = real(ellpointtoz(E, elladd(E, Z[1,2], Z[2,1]))));
            z1 -= per*round(z1/per); z2 -= per*round(z2/per); z1 - 10*z2);
    \\ bracket the root by scanning outward from b0 (the elliptic logs are reduced modulo the real period)
    my(lo = 0, hi = 0, f0 = Fr(B0), stp = 0.01);
    for(k = 1, 4000, my(a = Fr(B0 - k*stp), c = Fr(B0 + k*stp));
      if(sign(a) != sign(f0), lo = B0 - k*stp; hi = B0 - (k-1)*stp; break);
      if(sign(c) != sign(f0), lo = B0 + (k-1)*stp; hi = B0 + k*stp; break));
    if(lo == 0, error("no bracket"));
    b = solve(bb = lo, hi, Fr(bb));
    L = localboard(r, b); E = L[1]; Z = L[2];
    S1 = elladd(E, Z[1,1], Z[2,2]); S2 = elladd(E, Z[1,2], Z[2,1]);
    W = elladd(E, S1, ellneg(E, ellmul(E, S2, 10)));
    ok = (W == [0] || abs(W[1]) > 10^30) && vecmin(vector(9, m, L[4][(m-1)\3+1,(m-1)%3+1])) > 0
         && #Set(vector(9, m, L[4][(m-1)\3+1,(m-1)%3+1])) == 9 && L[3] > 0;
    print("   real r = ", r, ": b(t) - b0 = ", b - B0, ", |x(S1 - 10 S2)| = ", if(W == [0], "O", abs(W[1])));
    chk(Str("real, r = ", r, ": a solution with S1 = 10 S2, nine distinct positive entries, positive twist"), ok && abs(b - B0) < prev);
    prev = abs(b - B0));
}
\\ the two published sieve primes
{
  my(data = [[1152921504606848023, 128102389311343951, [976696259336554402, 163071829732381094, 772457617056444830]],
             [2305843009213695023, 96076792050570626, [822049414293186840, 1516917785278169995, 1970105456427034265]]], hs = []);
  foreach(data, dd,
    my(p = dd[1], h = dd[2], ys = dd[3], E = ellinit([0,17], p), G, R, card, grp, cands, found = 0, Zp);
    G = ellmul(E, Mod(A, p), 72); R = ellmul(E, Mod(addp(mulp(A,16), mulp(B,8)), p), 1); card = ellcard(E); grp = ellgroup(E);
    hs = concat(hs, h);
    \\ abscissae: all cube roots of y^2 - 17
    cands = vector(3, i, my(y = Mod(ys[i], p)); [[x, y] | x <- polrootsmod('X^3 - (y^2 - 17), p)]);
    forvec(ix = vector(3, i, [1, #cands[i]]),
      my(X = cands[1][ix[1]], Y = cands[2][ix[2]], Z = cands[3][ix[3]]);
      if(ellmul(E, X, h) == [0] && ellmul(E, elladd(E, Y, R), h) == [0] && ellmul(E, elladd(E, Z, ellneg(E, R)), h) == [0]
         && ellorder(E, elladd(E, X, Y)) == 3, found = 1));
    my(trace = (Mod(ys[1],p)*ys[2] + Mod(ys[1],p)*ys[3] + Mod(ys[2],p)*ys[3] + 17 == 0));
    my(struct = if(dd == data[1], card == 9*h && gcd(h, 9) == 1, card == 24*h && #grp == 1 && ellorder(E, Mod(A,p)) == card));
    chk(Str("sieve prime ", p, ": prime; ord(72A) = h = ", h, "; group order ", if(dd == data[1], "9h, gcd(h,9) = 1", "24h, cyclic, generated by A"),
            "; packet trace of the rows; rows X, Y, Z in the cosets 0, -R, R of <72A> with X + Y of order 3"),
        isprime(p) && ellorder(E, G) == h && struct && trace && found && ellorder(E, R) != 0));
  chk("h1, h2 coprime, and coprime to 67*401", gcd(hs[1], hs[2]) == 1 && gcd(hs[1]*hs[2], 67*401) == 1);
}

\\ ================================================================ (E) two of the fourteen Cayley eliminants (rows 20 and 336)
print("== (E) quadratic norm eliminants, rebuilt from the ledger labels");
\\ readings of the distinct labels as monomials in z = f(R) and the direction readings u_n = f(nV)
monomials(board) = {
  my(labels = List(), R, J, m, V, on, M, K, gens, res = Map());
  foreach(board, v, if(!setsearch(Set(Vec(labels)), v), listput(labels, v)));
  labels = Vec(labels);
  R = select(v -> #select(w -> w == v, board) == 2, labels)[1];
  my(pk = [[1,2,3],[4,5,6],[7,8,9],[1,4,7],[2,5,8],[3,6,9]], line);
  line = select(L -> #select(i -> board[i] == R, L) == 2, pk)[1];
  J = board[select(i -> board[i] != R, line)[1]];
  m = gcd(J[1], J[2]); V = J/m;
  on = select(v -> v[1]*V[2] - v[2]*V[1] == 0, labels);
  M = matrix(6, #labels, t, l, #select(i -> board[i] == labels[l], pk[t]));
  K = matker(M);                                  \\ columns: log-coordinates of the incidence torus
  gens = concat(on, [R]);
  my(G = matrix(#gens, matsize(K)[2], g, a, K[select(l -> labels[l] == gens[g], [1..#labels])[1], a]));
  my(nullg = matker(G~));
  foreach(labels, v,
    my(row = K[select(l -> labels[l] == v, [1..#labels])[1], ], s = matinverseimage(G~, row~), best = 0);
    if(#s == 0, error("label not generated"));
    \\ fix the ambiguity 2[R] + [J] (kernel of G~) to get integral exponents
    if(#nullg, for(k = -8, 8, my(c = s + k/2*nullg[,1]); if(denominator(c) == 1, best = c; break)), if(denominator(s) == 1, best = s));
    if(best === 0, error(Str("no integral exponents for ", v)));
    mapput(res, v, best));
  [labels, R, J, m, V, on, res]
};
\\ normalized ordinate on the parameter curve y^2 = x^3 + k^2, k = Y^2 - 1, V = (k, kY), K = k
dirpoint(n) = mulp(['Y^2 - 1, ('Y^2 - 1)*'Y], n);
dirreading(n) = { my(P = dirpoint(n), k = 'Y^2 - 1); (P[2] + k)/(P[2] - k) };
eliminant(board, triples) = {
  my(d = monomials(board), labels = d[1], m = d[4], V = d[5], on = d[6], res = d[7], zz, read, polys = []);
  zz = Mod('x, 'x^2 - 1/dirreading(m));
  my(ns = vector(#on, i, if(V[1], on[i][1]/V[1], on[i][2]/V[2])), ur = vector(#ns, i, dirreading(ns[i])));
  read = (v -> my(sgn = 1, w = v, s, val = 1);
    if(!mapisdefined(res, w), w = -v; sgn = -1);
    if(!mapisdefined(res, w),
      \\ a further multiple of V
      my(n = if(V[1], v[1]/V[1], v[2]/V[2])); return(dirreading(n)));
    s = mapget(res, w);
    for(i = 1, #ns, val *= ur[i]^s[i]); val *= zz^s[#s];
    if(sgn == 1, val, 1/val));
  foreach(triples, tr,
    my(Yo = vector(3, i, my(w = read(tr[i])); (w + 1)/(w - 1)), e1, e2, e3, val, nm);
    if(tr[1] + tr[2] + tr[3] != [0,0], error("not a zero-sum triple"));
    e1 = Yo[1] + Yo[2] + Yo[3]; e2 = Yo[1]*Yo[2] + Yo[1]*Yo[3] + Yo[2]*Yo[3]; e3 = Yo[1]*Yo[2]*Yo[3];
    val = 27*(e3 + e1)^2 - e2*(e2 + 9)^2;                \\ identity (11) of Part VII with B = 1
    nm = numerator(norm(val));
    polys = concat(polys, [nm]));
  polys
};
ledger = readstr("classical/coupled-packets/part6_delta7.txt");
\\ ledger rows are Python tuples: turn parentheses into brackets before evaluating
row(n) = { my(s = Str(strsplit(ledger[n], ")) ")[1], "))")); eval(strjoin(strsplit(strjoin(strsplit(s, "("), "["), ")"), "]")) };
{
  foreach([[20, [[[-7,0],[0,1],[7,-1]], [[-7,1],[3,-1],[4,0]]], [962, 590]],
           [336, [[[-1,0],[0,1],[1,-1]], [[-1,3],[0,4],[1,-7]]], [240, 292]]], cs,
    my(n = cs[1], bd = row(n), b = vector(9, i, bd[i]), polys, gg, deg);
    b = vector(9, i, [b[i][1], b[i][2]]);
    polys = eliminant(b, cs[2]);
    deg = [poldegree(polys[1]), poldegree(polys[2])];
    gg = gcd(polys[1], polys[2]);
    print("   row ", n, ": labels ", b, "; norm numerator degrees ", deg, "; gcd ", factor(gg));
    chk(Str("row ", n, ": degrees ", cs[3], " and gcd = constant * (Y^2 - 1)^3"),
        deg == cs[3] && gg / pollead(gg) == ('Y^2 - 1)^3));
}
print(if(ok_all, "ALL PASS", "SOME CHECK FAILED"));
