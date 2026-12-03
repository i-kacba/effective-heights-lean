\\ Second referee, result 1, part 3: the 3-adic abelian logarithms of the four classes
\\ D_t = [P_t - iota P_t], t = 0, 1, 4, -1, on H: Y^2 = f(T), by a route that shares nothing
\\ with the authors' two computations (they multiply by n = #J(F_3) = 1564 with 3-adic linear
\\ algebra, or work on an odd-degree model over an unramified sextic extension).
\\
\\ Route used here.  (A) Over F_3, find integer vectors a with sum_t a_t D_t = 0 in J(F_3):
\\ the class of sum a_t D_t is 2 D^+ - s D_oo (D^+ effective of degree s), and it is trivial
\\ exactly when a nonzero function alpha(T) + Y beta(T) in L(s D_oo) vanishes on 2 D^+.
\\ (B) For such a, over Q in exact arithmetic, take the function phi in L((s+5) D_oo) vanishing
\\ on 2 D^+ + 5 P_0.  Its residual divisor R has degree 5 and sum a_t D_t = [iota R - 5 P_0].
\\ As 5 P_0 is non-special modulo 3, iota R reduces to 5 P_0, so the logarithm is a sum of five
\\ tiny integrals from P_0, computed from the power sums of the abscissae of R.
\\ (C) Four such vectors with determinant prime to 3 give the logarithms of the D_t.
\\ Run from this directory:  gp -fq -s 1G result1_logs.gp < /dev/null
T = 'T;
A = 5*T^6 - 62*T^5 - 105*T^4 + 300*T^3 - 125*T^2 + 50*T + 1;
B = T^6 + 50*T^5 - 125*T^4 + 300*T^3 - 105*T^2 - 62*T + 5;
f = 2*B^2 - A^2;
tt = [0, 1, 4, -1]; yy = [7, 64, 23183, 512];
for(i = 1, 4, if(subst(f, T, tt[i]) != yy[i]^2, error("not a point")));
NS = 90;                                     \\ series length
\\ Y around T = t on the branch Y(t) = y:  Y = y * sqrt(f(t+x)/y^2)
YS = vector(4, i, yy[i]*sqrt(subst(f, T, tt[i] + x)/yy[i]^2 + O(x^NS)));
{for(i = 1, 4, if(truncate(YS[i]^2 - subst(f, T, tt[i] + x) + O(x^(NS-1))) != 0, error("series")));}

\\ rows of the linear conditions "alpha(t+x) + sg*Y(x)*beta(t+x) = O(x^ord)" on the unknowns
\\ (alpha_0..alpha_da, beta_0..beta_db); i = index of the point, sg = +1 (P_t) or -1 (iota P_t)
{condrows(i, sg, ord, da, db) =
  my(t = tt[i], M = matrix(ord, da + db + 2), Ys = sg*(YS[i] + O(x^ord)));
  for(j = 0, da, my(pw = (t + x)^j); for(k = 0, ord - 1, M[k+1, j+1] = polcoef(pw, k)));
  for(j = 0, db, my(pw = Ys*(t + x)^j + O(x^ord)); for(k = 0, ord - 1, M[k+1, da+2+j] = polcoef(pw, k)));
  M;
}

\\ ---------------------------------------------------------------------------------------
\\ (A) relation test over F_3.  Points of H(F_3) above T = 0, 1, 2 are represented by the
\\ rational points P_0, P_1, P_{-1} and their conjugates; P_4 reduces to iota P_1.
print("reductions modulo 3 of the four points (T, Y): ", vector(4, i, [tt[i] % 3, yy[i] % 3]));
BND = 9; W1 = 26;                            \\ first search: entries and weight
A0LIST = [17, 34]; B2 = 6;                   \\ second search: a_0 in A0LIST, the other entries of size at most B2
WMAX = vecmax(A0LIST) + 3*B2;
ORDMAX = max(4*BND, 2*vecmax(A0LIST)) + 2; DAMAX = WMAX; DBMAX = WMAX - 6;
PRE = Map();                                 \\ conditions at the six points of H(F_3) above T = 0, 1, 2, once
{foreach([1, 2, 4], rep, foreach([1, -1], sg, mapput(PRE, [rep, sg], Mod(condrows(rep, sg, ORDMAX, DAMAX, DBMAX), 3))));}
{trivial_mod3(a) =
  my(s = vecsum(abs(a)), da = s, db = s - 6, mult = Map(), rows = List(), cols, key);
  if(s == 0, return(1));
  if(s > WMAX, error("weight too large"));
  \\ multiplicities at the F_3-points, key = [index of representative, sign]
  for(i = 1, 4, if(a[i] != 0,
    my(sg = sign(a[i]), rep = i);
    if(i == 3, rep = 2; sg = -sg);            \\ P_4 = iota P_1 modulo 3
    key = [rep, sg];
    mapput(mult, key, if(mapisdefined(mult, key), mapget(mult, key), 0) + 2*abs(a[i]))));
  cols = if(db >= 0, concat([1..da+1], [DAMAX+2..DAMAX+2+db]), [1..da+1]);
  foreach(Vec(mult), key, listput(rows, vecextract(mapget(PRE, key), [1..mapget(mult, key)], cols)));
  #matker(matconcat(Col(Vec(rows)))) > 0;
}
\\ sanity: the trivial combination, and D_1 + D_4 (P_4 and iota P_1 share a residue disc)
print("sanity over F_3: [0,1,1,0] is a relation: ", trivial_mod3([0,1,1,0]), "; [1,0,0,0] is one: ", trivial_mod3([1,0,0,0]), "; [0,1,0,0]: ", trivial_mod3([0,1,0,0]));
rel = List();
{forvec(a = vector(4, i, [-BND, BND]),
  \\ up to sign: first nonzero entry positive
  my(fz = 0); for(i = 1, 4, if(a[i] != 0, fz = a[i]; break));
  if(fz > 0 && vecsum(abs(a)) <= W1 && trivial_mod3(a), listput(rel, a)));}
print("relation vectors found with entries of size at most ", BND, " and weight at most ", W1, ": ", #rel, "; of these with a_0 != 0: ", #select(v -> v[1] != 0, Vec(rel)));
rel0 = List();
{foreach(A0LIST, a0, forvec(b = vector(3, i, [-B2, B2]), my(a = concat([a0], b)); if(trivial_mod3(a), listput(rel0, a))));}
rel0 = vecsort(Vec(rel0), v -> vecsum(abs(v)));
print("relation vectors with a_0 in ", A0LIST, " and the other entries of size at most ", B2, ": ", #rel0, "; smallest: ", rel0[1..min(4, #rel0)]);
rel = vecsort(Vec(rel), v -> vecsum(abs(v)));
print("the 16 of smallest weight: ", rel[1..min(16, #rel)]);
\\ lattice generated, and its index
{my(Mr = Mat(apply(v -> v~, concat(rel, rel0))), H);
 if(matrank(Mr) < 4, error("the relations found have rank ", matrank(Mr), " < 4: enlarge the search"));
 H = mathnf(Mr);
 print("lattice generated by them (HNF): ", H, ", index ", matdet(H), " = ", factor(matdet(H)));
 LAT = H;}
\\ consistency: the index must divide #J(F_3) = 1564, and membership must agree with the test
{my(bad = 0, tested = 0); forvec(a = vector(4, i, [-3, 3]), tested++;
   my(inlat = (denominator(matsolve(LAT, a~)) == 1));
   if(inlat != trivial_mod3(a), bad++));
 print("membership in the lattice versus the direct test on ", tested, " vectors: disagreements ", bad);
 print("index divides 1564: ", 1564 % matdet(LAT) == 0);}

\\ choose three found vectors with a_0 = 0 and one with a_0 != 0, of small weight, determinant prime to 3
{chosen = 0; my(nr = min(#rel, 14));
 for(i0 = 1, #rel0, for(i3 = 3, nr, for(i2 = 2, i3 - 1, for(i1 = 1, i2 - 1,
   my(dt = matdet(Mat([rel[i1]~, rel[i2]~, rel[i3]~, rel0[i0]~])));
   if(dt != 0 && dt % 3 != 0, chosen = [rel[i1], rel[i2], rel[i3], rel0[i0]]; break(4))))));
 if(chosen == 0, error("no basis with determinant prime to 3"));
 print("chosen relation vectors (a_0, a_1, a_4, a_{-1}): ", chosen, ", determinant ", matdet(Mat(apply(v -> v~, chosen))));}

\\ ---------------------------------------------------------------------------------------
\\ (B) exact computation over Q of the residual divisor and of the five tiny integrals
PREC = 8;                                   \\ 3-adic digits kept
MMAX = 160;                                 \\ power sums used
\\ 1/Y on the disc of P_0 = (0,7):  sum v_k T^k, coefficients in Z[1/14]
IY = 1/(yy[1]*sqrt(subst(f, T, x)/yy[1]^2 + O(x^(MMAX+2))));
{logvec(a) =
  my(s = vecsum(abs(a)), da = s + 5, db = s - 1, rows = List(), M, K, al, be, nrm, den, uR, lc, uE, ps, e, res);
  for(i = 1, 4,
    my(ord = 2*abs(a[i]), sg = if(a[i] >= 0, 1, -1));
    if(i == 1,
      \\ at T = 0: 5 P_0 always, plus 2|a_0| at P_0 (a_0 > 0) or at iota P_0 (a_0 < 0)
      if(a[1] >= 0, listput(rows, condrows(1, 1, 5 + ord, da, db)),
                    listput(rows, condrows(1, 1, 5, da, db)); listput(rows, condrows(1, -1, ord, da, db))),
      if(ord > 0, listput(rows, condrows(i, sg, ord, da, db)))));
  M = matconcat(Col(Vec(rows)));
  K = matker(M);
  if(#K != 1, error("kernel of dimension ", #K, " for a = ", a));
  K = K[,1]; K = K/content(K);
  al = sum(j = 0, da, K[j+1]*T^j); be = sum(j = 0, db, K[da+2+j]*T^j);
  nrm = al^2 - f*be^2;
  den = T^(5 + 2*abs(a[1]))*prod(i = 2, 4, (T - tt[i])^(2*abs(a[i])));
  if(nrm % den != 0, error("norm not divisible"));
  uR = nrm \ den;
  if(poldegree(uR) != 5, error("residual divisor not of degree 5 for a = ", a));
  lc = pollead(uR); uE = uR/lc;
  \\ integrality at 3 and reduction T^5
  for(j = 0, 4, if(valuation(polcoef(uE, j), 3) < 1, error("residual divisor does not reduce to 5 P_0 for a = ", a)));
  \\ power sums of the roots of uE (Newton), exact rationals
  e = vector(5, k, (-1)^k*polcoef(uE, 5 - k));         \\ elementary symmetric functions
  ps = vector(MMAX + 6);
  for(m = 1, MMAX + 6, ps[m] = sum(k = 1, min(m - 1, 5), (-1)^(k-1)*e[k]*ps[m-k]) + if(m <= 5, (-1)^(m-1)*m*e[m], 0));
  \\ check the valuation bound v_3(p_m) >= ceil(m/5) used for the truncation
  for(m = 1, MMAX + 6, if(ps[m] != 0 && valuation(ps[m], 3) < ceil(m/5), error("valuation bound fails")));
  res = vector(5, j, sum(k = 0, MMAX, polcoef(IY, k)*ps[k + j]/(k + j)));      \\ j-1 = exponent of T
  [res, uE, lc];
}
LG = vector(4);
{for(r = 1, 4, my(z = logvec(chosen[r]));
  LG[r] = z[1];
  print("a = ", chosen[r], ": residual abscissa polynomial mod 9: ", lift(Mod(z[2], 9)), ";  integrals mod 3^5: ", apply(v -> lift(Mod(v, 3^5)), z[1])));}
\\ the truncation: terms with index m > MMAX have valuation >= ceil(m/5) - log_3(m) > PREC
print("truncation safe: ceil(", MMAX, "/5) - floor(log_3) = ", ceil(MMAX/5) - logint(MMAX + 6, 3), " > ", PREC);

\\ independent check of one relation by two tiny integrals between rational points:
\\ D_1 + D_4 = (P_4 - iota P_1) + (P_1 - iota P_4), and the two integrals are equal by iota^* omega = -omega
{my(IY1 = 1/(-YS[2]), v);     \\ 1/Y on the disc of iota P_1 = (1,-64), parameter x = T - 1; P_4 has x = 3
 v = vector(5, j, 2*sum(k = 0, NS - 8, polcoef(IY1*(1 + x)^(j-1) + O(x^(NS-6)), k)*3^(k+1)/(k+1)));
 DIRECT = apply(z -> lift(Mod(z, 3^5)), v);
 print("log(D_1 + D_4) by two tiny integrals between rational points, mod 3^5: ", DIRECT);
 my(viaRR = apply(z -> lift(Mod(z, 3^5)), logvec([0,1,1,0])[1]));
 print("the same by the Riemann-Roch route, mod 3^5:                         ", viaRR, "   agree: ", viaRR == DIRECT);}

\\ ---------------------------------------------------------------------------------------
\\ (C) logarithms of the D_t and the annihilating differential
LAM = Mat(apply(v -> v~, chosen))~;                 \\ rows = chosen vectors
LOGD = LAM^(-1)*matconcat(Col(LG));                 \\ rows: t = 0, 1, 4, -1; columns: T^j dT/Y, j = 0..4
print("valuations of the logarithms: ", matrix(4, 5, i, j, valuation(LOGD[i,j], 3)));
MM = matrix(4, 5, i, j, lift(Mod(1564*LOGD[i,j]/3, 9)));
print("1564 * log(D_t) / 3 modulo 9 (rows t = 0, 1, 4, -1):");
for(i = 1, 4, print("   ", MM[i,]));
MAUTH = [5,8,3,6,2; 7,3,8,2,2; 0,1,5,5,2; 6,0,4,7,3];
print("equal to the authors' matrix M: ", MM == MAUTH);
\\ maximal minors with alternating signs: a vector orthogonal to all four rows
{my(Lp = 1564*LOGD/3, mn = vector(5, j, (-1)^(j-1)*matdet(vecextract(Lp, [1, 2, 3, 4], select(c -> c != j, [1..5])))), vmin);
 print("valuations of the five maximal minors of 1564*log/3: ", apply(z -> valuation(z, 3), mn));
 print("alternating maximal minors modulo 9: ", apply(z -> lift(Mod(z, 9)), mn));
 vmin = vecmin(apply(z -> valuation(z, 3), mn));
 ANN = apply(z -> lift(Mod(z/3^vmin, 3)), mn);
 print("primitive annihilating vector (c_0, ..., c_4) modulo 3: ", ANN, "   [authors: (2,2,2,1,2)]");
 print("rows independent over Q_3 (some maximal minor is nonzero): ", vmin < PREC - 2);
 print("constant coefficient c_0 is a 3-adic unit: ", ANN[1] != 0);
 \\ direct orthogonality check modulo 3 against the rows of log/3
 print("orthogonality modulo 3 of this vector to the rows of M: ", vector(4, i, sum(j = 1, 5, MM[i,j]*ANN[j]) % 3));}
quit;
