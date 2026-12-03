\\ Referee replay for Programme B, Part VI (PARI/GP 2.17). Independent of part6_local.py.
\\ Run from the repository root:  nice -n 19 gp -fq reviews/programme-b/part6_check.gp < /dev/null
\\ Marks from the definitions: for cell (i,j) of M_ij = P_i - C_j,
\\   x^3 = 64 * prod(four arm values),  y = 4*(row-arm product + column-arm product - s1*M_ij),
\\   on y^2 = x^3 + 16*Delta, Delta = s2^2 - 4 s1 s3, s_k = e_k(P) - e_k(C).
default(nbthreads,1); default(realprecision,80); setrand(20261203);
fails = 0;
chk(name, c) = if(c, print("PASS ", name), fails++; print("FAIL ", name));
sym(v) = [v[1]+v[2]+v[3], v[1]*v[2]+v[1]*v[3]+v[2]*v[3], v[1]*v[2]*v[3]];
data(P,C) = {
  my(M = matrix(3,3,i,j,P[i]-C[j]), sp = sym(P), sc = sym(C), s1 = sp[1]-sc[1], s2 = sp[2]-sc[2],
     s3 = sp[3]-sc[3], D = s2^2-4*s1*s3, X3 = matrix(3,3), Y = matrix(3,3));
  for(i=1,3, for(j=1,3,
    my(rb = prod(k=1,3, if(k==j,1,M[i,k])), cb = prod(k=1,3, if(k==i,1,M[k,j])));
    X3[i,j] = 64*rb*cb; Y[i,j] = 4*(rb + cb - s1*M[i,j])));
  [M, X3, Y, D, s1, s2, s3]
};
rq() = (random(2001)-1000)/(random(9)+1);
rects() = my(L=List()); for(i=1,3,for(k=i+1,3,for(j=1,3,for(l=1,3, if(j!=l, listput(L,[i,j,k,l])))))); Vec(L);

\\ ---------- (A) equal Cayley products on the two diagonals, as an identity in Q(K), K^2 = 16 Delta ----------
nA = 0; badA = 0;
{
for(trial=1,200,
  my(P=vector(3,i,rq()), C=vector(3,i,rq()), R=data(P,C), Y=R[3], D=R[4], K);
  if(D==0 || prod(i=1,3,prod(j=1,3,R[1][i,j]))==0, next);
  K = Mod(x, x^2-16*D); nA++;
  foreach(rects(), q, my(i=q[1],j=q[2],k=q[3],l=q[4]);
    if((Y[i,j]+K)*(Y[k,l]+K)*(Y[i,l]-K)*(Y[k,j]-K) != (Y[i,l]+K)*(Y[k,j]+K)*(Y[i,j]-K)*(Y[k,l]-K), badA++));
  \\ transversal products equal one: (y1+K)(y2+K)(y3+K) = (y1-K)(y2-K)(y3-K) on every transversal
  forperm(3, s, my(pr=Vec(s));
    if(prod(i=1,3,Y[i,pr[i]]+K) != prod(i=1,3,Y[i,pr[i]]-K), badA++)));
}
chk(Str("Cayley products: equal on both diagonals of all 18 rectangles and 1 on all 6 transversals (", nA, " random rational grids)"), badA==0 && nA>150);

\\ ---------- (B) pair uniqueness on both real forms (numerical sanity check of the lemma) ----------
cay(P, K) = if(#P==1, 1, (P[2]+K)/(P[2]-K));
pairtest(B) = {
  my(E = ellinit([0,0,0,0,B]), w = E.omega[1], K = if(B>0, sqrt(B), I*sqrt(-B)), bad = 0, u0, vals, n = 400);
  for(rep=1,20,
    u0 = random(1.0);                                  \\ S0 = point with parameter 2*u0
    vals = vector(n-1, s, my(t = s/(2*n), P = ellztopoint(E,(u0+t)*w), Q = ellztopoint(E,(u0-t)*w));
                  cay(P,K)*cay(Q,K));
    if(B>0,
      \\ real values: injectivity on the grid (no two products agree to 1e-30 relative)
      my(sv = vecsort(real(vals))); for(s=2,#sv, if(abs(sv[s]-sv[s-1]) < 1e-30*max(1,abs(sv[s])), bad++)),
      \\ unit circle: unwrapped argument strictly monotone with total change < 2*Pi
      my(a = vector(#vals, s, arg(vals[s])), tot = 0, dir = 0, step);
      for(s=2,#a, step = a[s]-a[s-1]; step -= 2*Pi*round(step/(2*Pi));
        if(dir==0, dir = sign(step)); if(sign(step) != dir, bad++); tot += step);
      if(abs(tot) >= 2*Pi, bad++)));
  bad
};
{
chk("pair uniqueness, B > 0: products of pairs with a fixed sum are pairwise distinct (20 sums x 399 pairs, B = 1, 108, 6400)",
    pairtest(1) + pairtest(108) + pairtest(6400) == 0);
chk("pair uniqueness, B < 0: the product angle is strictly monotone with total change < 2 Pi (B = -2, -48, -176890)",
    pairtest(-2) + pairtest(-48) + pairtest(-176890) == 0);
}

\\ ---------- (C) (12a) on real positive grids, archived near-grids and degenerate boards ----------
realmarks(Mv) = {
  \\ Mv: 3x3 matrix of positive real cube values in additive layout
  my(P = [Mv[1,1], Mv[2,1], Mv[3,1]], C = [0, Mv[1,1]-Mv[1,2], Mv[1,1]-Mv[1,3]], R = data(P,C), E, Z);
  E = ellinit([0,0,0,0,16*R[4]]);
  Z = matrix(3,3,i,j, [sqrtn(R[2][i,j],3), R[3][i,j]]);
  [E, Z, R[4]]
};
gap12a(E, Z) = {
  \\ smallest distance (in units of the real period) between the two diagonal sums over the 18 rectangles
  my(w = E.omega[1], best = 1.0);
  foreach(rects(), q, my(i=q[1],j=q[2],k=q[3],l=q[4], Dp = ellsub(E, elladd(E,Z[i,j],Z[k,l]), elladd(E,Z[i,l],Z[k,j])), z, f);
    if(#Dp==1, best = 0; next);
    z = real(ellpointtoz(E,Dp))/w; f = abs(z - round(z)); best = min(best, f));
  best
};
{
my(worst = 1.0, wcase);
for(trial=1,300,
  my(P = vecsort(vector(3,i, 1 + random(10^6)/10^3)), C = vecsort(vector(3,i, -random(10^6)/10^3)), Mv, r, g);
  Mv = matrix(3,3,i,j,P[i]-C[j]);
  if(#Set(concat(Vec(Mv))) < 9, next);
  r = realmarks(Mv); if(r[3]==0, next);
  g = gap12a(r[1], r[2]); if(g < worst, worst = g; wcase = Mv));
print("  random real positive grids: smallest diagonal-sum separation (period units) = ", worst);
chk("(12a) holds on 300 random real positive grids with nine distinct values", worst > 1e-15);
}
\\ real grids with an exact axial opposite pair (r*s = A*B), the case excluded over Q only by Fermat
{
my(worst = 1.0, n = 0);
for(trial=1,200,
  my(A = 1+random(1000)/10., B = 1+random(1000)/10., T = 1+random(1000)/10., r = 1+random(1000)/10., s, Mv, rr, g);
  s = A*B/r;
  Mv = [A, B, T; A+r, B+r, T+r; A+s, B+s, T+s];
  if(#Set(concat(Vec(Mv))) < 9, next);
  rr = realmarks(Mv); if(rr[3]==0, next);
  if(abs(rr[2][1,1][2] + rr[2][1,2][2]) > 1e-40*abs(rr[2][1,1][2]), next);   \\ confirm the opposite pair
  n++; g = gap12a(rr[1], rr[2]); worst = min(worst, g));
chk(Str("(12a) also holds on ", n, " real grids carrying an exact opposite pair in a row"), n > 100 && worst > 1e-15);
}
\\ archived eight-cube near-grids (eight rational cube values, the ninth value real): real marks
{
my(f = fileopen("barrier/programme-a/archive.csv"), line, worst = 1.0, n = 0);
while(line = filereadstr(f),
  my(v = eval(Str("[", line, "]")), a = v[2..10], Mv);
  Mv = matrix(3,3,i,j, my(e = a[3*(i-1)+j]); if(e > 0, e^3, -e));
  my(r = realmarks(Mv*1.)); if(r[3]==0, next);
  n++; worst = min(worst, gap12a(r[1], r[2])));
fileclose(f);
print("  archived near-grids: ", n, " grids, smallest separation = ", worst);
chk("(12a) holds on all archived eight-cube near-grids (real arithmetic)", n == 227 && worst > 1e-15);
}
\\ degenerate boards where (12a) must fail: row-constant Latin board (equal marks along each row)
{
my(Mv = [2., 2., 2.; 5., 5., 5.; 11., 11., 11.], r);
\\ additive layout needs M_ij = P_i - C_j: constant rows mean all C_j equal; use a generic real version instead
Mv = [8., 27., 64.; 8.+19, 27.+19, 64.+19; 8.+61, 27.+61, 64.+61];   \\ distinct: control
r = realmarks(Mv);
chk("control grid with distinct entries passes (12a)", gap12a(r[1], r[2]) > 1e-15);
\\ repeated entries within a column: rows 2 and 3 equal (shift r = s) gives Z_2j = Z_3j and (12a) fails
Mv = [8., 27., 64.; 27., 46., 83.; 27., 46., 83.];
r = realmarks(Mv);
if(r[3] == 0, error("degenerate control has D = 0"));
chk("degenerate grid with two equal rows (repeated entries in every column) violates (12a)", gap12a(r[1], r[2]) < 1e-30);
}


\\ ---------- (C') adversarial hill climbing: can the separation vanish without a same-axis collision? ----------
axisgap(Mv) = {
  my(g = 1.0);
  for(i=1,3, for(j=1,3, for(l=j+1,3, g = min(g, abs(Mv[i,j]-Mv[i,l])/max(abs(Mv[i,j]),abs(Mv[i,l]))))));
  for(j=1,3, for(i=1,3, for(k=i+1,3, g = min(g, abs(Mv[i,j]-Mv[k,j])/max(abs(Mv[i,j]),abs(Mv[k,j]))))));
  g
};
{
my(worstratio = oo, report);
for(start=1,6,
  my(P = vecsort(vector(3,i, 50 + random(10^4)/100.)), C = vecsort(vector(3,i, -random(10^4)/100.)), cur, best, step = 1.0);
  my(ev = ((P,C) -> my(Mv = matrix(3,3,i,j,P[i]-C[j]), r); if(vecmin(concat(Vec(Mv))) <= 0, return([1.0, 1.0])); r = realmarks(Mv); if(r[3]==0, return([1.0,1.0])); [gap12a(r[1], r[2]), axisgap(Mv)]));
  best = ev(P,C);
  for(it=1,250,
    my(P2 = P + vector(3,i, step*(random(2001)-1000)/1000.), C2 = C + vector(3,i, step*(random(2001)-1000)/1000.), v);
    v = ev(P2,C2);
    if(v[1] < best[1], P = P2; C = C2; best = v, step = max(step*0.97, 1e-6)));
  worstratio = min(worstratio, best[1]/best[2]);
  print("  climb ", start, ": separation ", precision(best[1],8), "  same-axis relative gap ", precision(best[2],8)));
chk("hill climbing: the separation never becomes small relative to the smallest same-axis relative gap", worstratio > 1e-6);
}

\\ ---------- (D) the equal-mark locus (10): W != O identity, (12b), and depths (12c) at p = 5 ----------
fam10(t, A, B, k) = [t, A, B; k*B, A+k*B-t, (1+k)*B-t; k*A, (1+k)*A-t, k*A+B-t];
{
my(bad = 0);
for(trial=1,200,
  my(t=rq(), A=rq(), B=rq(), k=rq(), Mv, P, C, R, Y);
  Mv = fam10(t,A,B,k); if(prod(i=1,3,prod(j=1,3,Mv[i,j]))==0, next);
  P = [Mv[1,1], Mv[2,1], Mv[3,1]]; C = [0, Mv[1,1]-Mv[1,2], Mv[1,1]-Mv[1,3]];
  if(Mv != matrix(3,3,i,j,P[i]-C[j]), bad++; next);                       \\ (10) is additive
  R = data(P,C); Y = R[3];
  if(R[2][2,2] != R[2][3,3] || Y[2,2] != Y[3,3], bad++);                   \\ Z11 = Z22
  if(Y[2,1]-Y[3,1] != -k*(Y[1,2]-Y[1,3]), bad++);                          \\ (12b), raw ordinates
  if(Mv[2,2]-k*Mv[3,3] != (1-k)*Mv[3,2], bad++);                            \\ M11 - k M22 = (1-k) M21
  if(k != (P[3]-P[2])/(C[3]-C[2]), bad++));
chk("(10) is an additive grid with Z11 = Z22; (12b) holds; M11 - k*M22 = (1-k)*M21; k = (P2-P1)/(C2-C1) (200 random rational instances)", bad==0);
}
loc12c(n) = {
  \\ configuration (b) of Part V: P = (t, k(t-4), k(t-3)), C = (0,3,4), k = 1 + 2u, t = u^2, u = 5^(3n)
  my(u = 5^(3*n), t = u^2, k = 1+2*u, P = [t, k*(t-4), k*(t-3)], C = [0,3,4], R = data(P,C), D = R[4],
     prec = 12*n+24, E, pt, dep, Dr, Dc, W);
  E = ellinit([0,0,0,0, 16*D/5^(6*n) + O(5^prec)]);
  pt = ((i,j) -> [sqrtn(R[2][i,j]/5^(6*n) + O(5^prec), 3), R[3][i,j]/5^(3*n) + O(5^prec)]);
  dep = ((Q) -> if(#Q==1, oo, max(0, -valuation(Q[1],5)/2)));
  Dr = ellsub(E, pt(1,2), pt(1,3)); Dc = ellsub(E, pt(2,1), pt(3,1)); W = elladd(E, Dr, Dc);
  [valuation(D,5), valuation(R[6],5), dep(pt(1,1)), dep(Dr), dep(Dc), dep(W)]
};
{
my(ok = 1);
for(n=1,3, my(v = loc12c(n));
  if(n==1, print("  (12c) at p=5, n=1: [v(Delta), v(s2), depth Z00, depth D_r, depth D_c, depth W] = ", v));
  ok = ok && v[1]==6*n && v[2]==3*n && v[3]==n && v[4]==3*n && v[5]==3*n && v[6]>=6*n && v[6]!=oo);
chk("(12c) on Part V configuration (b), n = 1..3: depths n, 3n (and 3n for D_c), W of finite depth >= 6n", ok);
}

\\ ---------- (E) Section 1 table: identical fifteen valuations, different excess and credit ----------
{
my(ok = 1);
for(n=1,2,
  my(u = 5^(3*n), t = u^2);
  foreach([[6, 2, 0, 0], [1+2*u, 6*n, n, 0], [1+5*t, 6*n, n, n]], row,
    my(k = row[1], P = [t, k*(t-4), k*(t-3)], C = [0,3,4], R = data(P,C), vD = valuation(R[4],5), w = valuation(R[6],5),
       vals = vector(9,m, valuation(P[(m-1)\3+1]-C[(m-1)%3+1],5)), gaps, sig, a, sp, cp);
    gaps = [valuation(P[1]-P[2],5), valuation(P[1]-P[3],5), valuation(P[2]-P[3],5), valuation(C[2]-C[1],5), valuation(C[3]-C[1],5), valuation(C[3]-C[2],5)];
    sig = vD\6;
    \\ (1): u_ij = v(M_ij)/3, a_ij = sum over arms, g_tau = 0 here (only M00 is divisible); s_p = min(sig, max a/2) - 0
    a = matrix(3,3,i,j, (sum(l=1,3,if(l!=j,vals[3*(i-1)+l]))+sum(l=1,3,if(l!=i,vals[3*(l-1)+j])))/3);
    sp = min(sig, vecmax(concat(Vec(a)))/2);
    cp = if(vD == 6*n && vals[1] >= 6*n, max(min(n, max(0,w-3*n)), min(n, max(0, vals[1]/3-2*n))), 0);
    ok = ok && vals == concat([6*n], vector(8,i,0)) && gaps == vector(6,i,0) && vD == row[2] && sp == row[3] && cp == row[4]));
chk("Section 1 table (k = 6, 1+2u, 1+5t; n = 1, 2): same fifteen valuations, v(Delta), s_p, c_p as printed", ok);
}

\\ ---------- (F) the 11-adic example: order four of the neighbours modulo E_n ----------
{
my(ok = 1);
for(n=1,2,
  my(r = 11^n, u = r^3, t = u^2, prec = 12*n+16, lam, Cc = -10752, f, P, C, R, E, pt, dep);
  f = Cc^2 + 20*((96*y)^2-Cc)*Cc - 8*((96*y)^2-Cc)^2;
  lam = select(z -> valuation(z - 2, 11) >= 1, polrootspadic(f, 11, prec));
  if(#lam != 1, ok = 0; next);
  lam = truncate(lam[1]);
  P = [t, (1+lam*u)*(t-4), (1+lam*u)*(t-3)]; C = [0,3,4]; R = data(P,C);
  E = ellinit([0,0,0,0, 16*R[4]/r^6 + O(11^prec)]);
  pt = ((i,j) -> [sqrtn(R[2][i,j]/r^6 + O(11^prec), 3), R[3][i,j]/r^3 + O(11^prec)]);
  dep = ((Q) -> if(#Q==1, oo, max(0, -valuation(Q[1],11)/2)));
  foreach([[1,2],[1,3],[2,1],[3,1]], ij, my(Q = pt(ij[1],ij[2]));
    ok = ok && dep(Q)==0 && dep(ellmul(E,Q,2))==0 && dep(ellmul(E,Q,4)) >= n);
  ok = ok && dep(pt(1,1)) == n && valuation(R[4],11) == 6*n);
chk("11-adic example, n = 1, 2: the four corner neighbours have order exactly four modulo E_n; corner depth n; v(Delta) = 6n", ok);
}

\\ ---------- (G) the lattice family of Coupled Packets III, section 4 ----------
{
my(ok = 1);
for(N=2,40,
  my(v = matrix(3,3,i,j, N*(3*(i-1)+(j-1)+1) + ((i==1)&&(j==1))));
  ok = ok && v[2,2]+v[3,3] == v[2,3]+v[3,2];                       \\ the rectangle with equal diagonal sums
  ok = ok && #Set(vector(3,j, v[3,j]-v[2,j])) == 1);               \\ all three free row differences agree
chk("lattice family: rows 1,2 x columns 1,2 has equal diagonal sums, and the three free differences between rows 1 and 2 coincide (N = 2..40)", ok);
my(ok3 = 1);
for(i=0,2, for(k=i+1,2, for(j=0,2, for(l=0,2, if(j!=l, ok3 = ok3 && ((i*j + k*l - i*l - k*j) % 3 != 0))))));
chk("order-three offsets tau_ij = i*j*T make every rectangle offset nonzero (so (12a) alone does not exclude that torsion assignment)", ok3);
}

print(if(fails, "SOME CHECK FAILED", "ALL PASS"));
quit;
