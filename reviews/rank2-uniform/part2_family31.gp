\\ Referee check of PART2.md section 2 (the local family) by direct 31-adic computation. Own code.
\\ p = 31, z = p^n, M_ij = 1 + z(3i + j), cube roots c_ij = 1 mod p (Newton), P_i = 1 + 3iz,
\\ Q_j = -jz. The nine marks are built from SPEC section 1 (u = product of the four arm roots,
\\ L = B_ij + C_ij - s_1 M_ij, Z = (4u, 4L) on y^2 = x^3 + 16D). All group operations use PARI's
\\ elladd on 31-adic points; [w] is (x, y) -> (w x, y) with w a 31-adic primitive cube root of 1
\\ (31 = 1 mod 3), and lambda = 1 - w is computed as P - [w]P for both embeddings of w.
\\ Depth e(X) = -v(x(X))/2 on this good model (16D is a 31-adic unit), Cayley f = (y+K)/(y-K).
\\ Checks for n = 1, 2, 3:
\\   L1  the curve equation, all nine reductions equal (4, -4), 16D = -48 mod 31;
\\   L2  all nine ordinary depths, both lambda-depths and Cayley valuations are 0; no opposites;
\\   L3  every same-axis pair: e(P-Q) = n, e(P+Q) = 0, e(lambda(P +- Q)) as stated,
\\       e(P - [w]Q) = e(P - [w^2]Q) = 0; hence symmetric contrasts -n/4 (ordinary and isogenous)
\\       and sideways contrast -n/3;
\\   L4  all nine rectangle words have depth exactly 2n with leading log -z^2 (a_i-a_k)(b_j-b_l)/18;
\\       U, V, T of the report have depths n, 2n, 3n and T has leading log -z^3/3.
\\   L5  the same tests after moving every label by a random multiple of p^(3n+1).
\\ Run from the repository root:  nice -n 19 gp -fq reviews/rank2-uniform/part2_family31.gp < /dev/null

default(parisizemax, 10^9);
p = 31; N = 70;
cuberoot1(w) = my(r = 1 + O(p^N)); for(i = 1, 300, r = r - (r^3 - w)/(3*r^2)); r;
dep(X) = if(X == [0], oo, max(0, -valuation(X[1], p))/2);
w3 = (-1 + sqrt(-3 + O(p^N)))/2;
rot(X, w) = if(X == [0], X, [w*X[1], X[2]]);
lam(E, X, w) = ellsub(E, X, rot(X, w));
cay(X, K) = valuation((X[2] + K)/(X[2] - K), p);
esym(v) = [v[1]+v[2]+v[3], v[1]*v[2]+v[1]*v[3]+v[2]*v[3], v[1]*v[2]*v[3]];
lgf(Lp, X) = subst(Lp, 'T, -X[1]/X[2]);
Vw(E, Z, i, k, j, l) = elladd(E, ellsub(E, Z[i, j], Z[i, l]), ellsub(E, Z[k, l], Z[k, j]));

run(n, pert = 0) =
{
  my(z = p^n, a = [0, 3, 6], b = [0, 1, 2], P, Q, M, c, s, D, B, E, K, Z, ok = 1, contr = Set(), Lpoly);
  P = vector(3, i, 1 + z*a[i] + pert*p^(3*n+1)*random(10^6)); Q = vector(3, j, -z*b[j] + pert*p^(3*n+1)*random(10^6));
  M = matrix(3, 3, i, j, P[i] - Q[j]);
  c = matrix(3, 3, i, j, cuberoot1(M[i, j] + O(p^N)));
  s = esym(P) - esym(Q);
  D = s[2]^2 - 4*s[1]*s[3]; B = 16*D;
  if((B + 48) % p, error("B mod p"));
  E = ellinit([0,0,0,0,B]); K = sqrt(B + O(p^N));
  Lpoly = truncate(ellformallog(E, 16, 'T));
  Z = matrix(3, 3, i, j,
        my(rows = [k | k <- [1..3], k != j], cols = [k | k <- [1..3], k != i],
           u = c[i, rows[1]]*c[i, rows[2]]*c[cols[1], j]*c[cols[2], j],
           L = M[i, rows[1]]*M[i, rows[2]] + M[cols[1], j]*M[cols[2], j] - s[1]*M[i, j]);
        [4*u, 4*L]);
  \\ L1, L2
  for(i = 1, 3, for(j = 1, 3, my(X = Z[i, j]);
    if(valuation(X[2]^2 - X[1]^3 - B, p) < N - 5, error("off curve"));
    if((X[1] - 4) % p || (X[2] + 4) % p, error("reduction"));
    if(dep(X) != 0 || cay(X, K) != 0, ok = 0);
    foreach([w3, w3^2], w, if(dep(lam(E, X, w)) != 0, ok = 0))));
  for(k1 = 1, 9, for(k2 = 1, 9, my(X = Z[(k1-1)\3+1, (k1-1)%3+1], Y = Z[(k2-1)\3+1, (k2-1)%3+1]);
    if(elladd(E, X, Y) == [0], ok = 0)));
  \\ L3
  for(k1 = 1, 9, for(k2 = k1 + 1, 9,
    my(i1 = (k1-1)\3+1, j1 = (k1-1)%3+1, i2 = (k2-1)\3+1, j2 = (k2-1)%3+1, X, Y, Rp, Rm, sym, symL, side);
    if(i1 != i2 && j1 != j2, next);
    X = Z[i1, j1]; Y = Z[i2, j2];
    Rp = elladd(E, X, Y); Rm = ellsub(E, X, Y);
    if(dep(Rm) != n || dep(Rp) != 0, ok = 0);
    sym = (dep(Rp) - dep(Rm))/4;
    symL = vector(2, k, my(w = [w3, w3^2][k]); (dep(lam(E, Rp, w)) - dep(lam(E, Rm, w)))/4);
    side = (dep(ellsub(E, X, rot(Y, w3))) + dep(ellsub(E, X, rot(Y, w3^2))) - 2*dep(Rm))/6;
    if(cay(Rp, K) != 0 || cay(Rm, K) != 0, ok = 0);
    contr = setunion(contr, [[sym, symL[1], symL[2], side]])));
  \\ L4
  my(r4 = 1);
  for(i = 1, 2, for(k = i + 1, 3, for(j = 1, 2, for(l = j + 1, 3,
    my(W = Vw(E, Z, i, k, j, l), lead = -z^2*(a[i] - a[k])*(b[j] - b[l])/18);
    if(dep(W) != 2*n || valuation(lgf(Lpoly, W) - lead, p) < 2*n + 1, r4 = 0)))));
  my(U = ellsub(E, Z[1,1], Z[1,2]), VV = Vw(E, Z, 1, 2, 1, 2), T = ellsub(E, Vw(E, Z, 1, 2, 1, 2), Vw(E, Z, 2, 3, 1, 2)));
  if(dep(U) != n || dep(VV) != 2*n || dep(T) != 3*n || valuation(lgf(Lpoly, T) + z^3/3, p) < 3*n + 1, r4 = 0);
  printf("n = %d%s: L1-L2 %s; same-axis contrasts [symmetric, isogenous (w), isogenous (w^2), sideways] = %s; L4 %s\n",
         n, if(pert, " (perturbed mod p^(3n+1))", ""), if(ok, "pass", "FAIL"), contr, if(r4, "pass", "FAIL"));
}

for(n = 1, 3, run(n));
\\ L5: the congruence neighbourhood of PART2 section 2 (labels moved by random multiples of p^(3n+1))
setrand(5); for(n = 1, 3, for(r = 1, 3, run(n, 1)));
