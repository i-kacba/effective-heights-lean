\\ Referee replay for Programme B, Part V (PARI/GP 2.17), independent of part5_depths.py.
\\ Run from the repository root:  nice -n 19 gp -fq reviews/programme-b/part5_check.gp < /dev/null
\\ Marks are computed from the definitions: for cell (i,j) of the additive grid M = P_i - Q_j,
\\ x^3 = 64 * (product of the four arm values), y = 4 * (row-arm product + column-arm product - s1*M_ij),
\\ on y^2 = x^3 + 16*Delta, Delta = s2^2 - 4 s1 s3, s_k = e_k(P) - e_k(Q).
default(nbthreads,1); default(realprecision,60); setrand(20261203);
fails = 0;
chk(name, c) = if(c, print("PASS ", name), fails++; print("FAIL ", name));
sym(v) = [v[1]+v[2]+v[3], v[1]*v[2]+v[1]*v[3]+v[2]*v[3], v[1]*v[2]*v[3]];
grid(P,Q) = matrix(3,3,i,j,P[i]-Q[j]);
marks(P,Q) = {
  my(M = grid(P,Q), sp = sym(P), sq = sym(Q), s1 = sp[1]-sq[1], s2 = sp[2]-sq[2], s3 = sp[3]-sq[3],
     D = s2^2-4*s1*s3, X3 = matrix(3,3), Y = matrix(3,3));
  for(i=1,3, for(j=1,3,
    my(rb = prod(k=1,3, if(k==j,1,M[i,k])), cb = prod(k=1,3, if(k==i,1,M[k,j])));
    X3[i,j] = 64*rb*cb; Y[i,j] = 4*(rb + cb - s1*M[i,j])));
  [M, X3, Y, D, s1, s2, s3]
};
rq() = (random(2001)-1000)/(random(9)+1);

\\ ---------- (A) identities on random rational additive grids (entries need not be cubes) ----------
nA = 0; badA = 0;
{
for(trial=1,300,
  my(P=vector(3,i,rq()), Q=vector(3,i,rq()), R, M, X3, Y, D);
  R = marks(P,Q); [M, X3, Y, D] = R[1..4];
  if(D == 0 || prod(i=1,3,prod(j=1,3,M[i,j])) == 0, next);
  nA++;
  for(i=1,3, for(j=1,3, if(Y[i,j]^2 != X3[i,j] + 16*D, badA++)));
  \\ same row i, cells j < l, third entry T; other rows obtained by adding r = M[k,.]-M[i,.]
  for(i=1,3, for(j=1,3, for(l=j+1,3,
    my(n = 6-j-l, A = M[i,j], B = M[i,l], T = M[i,n], ks = [k | k<-[1..3], k!=i],
       r = M[ks[1],j]-A, s = M[ks[2],j]-A);
    if(Y[i,j] + Y[i,l] != 8*(r*s - A*B), badA++);
    if(Y[i,j] - Y[i,l] != 8*T*(B - A), badA++))));
  \\ same column (transpose): entries A,B in column j, rows i<k
  for(j=1,3, for(i=1,3, for(k=i+1,3,
    my(n = 6-i-k, A = M[i,j], B = M[k,j], T = M[n,j], ls = [l | l<-[1..3], l!=j],
       r = M[i,ls[1]]-A, s = M[i,ls[2]]-A);
    if(Y[i,j] + Y[k,j] != 8*(r*s - A*B), badA++))));
  \\ off-axis pairs (i,j),(k,l): y + y' = -8 * M[i,l] * M[k,j]   (c^3 of the shared transversal)
  for(i=1,3, for(j=1,3, for(k=1,3, for(l=1,3,
    if(i!=k && j!=l && Y[i,j] + Y[k,l] != -8*M[i,l]*M[k,j], badA++))))));
}
chk(Str("ordinate formulas on ", nA, " random rational grids: y^2=x^3+16D, y_A+y_B=8(rs-AB), y_A-y_B=8T(B-A), off-axis sum -8c^3"), badA==0 && nA>200);

\\ forced coincidences on rational grids: rs = AB gives opposite marks; M10*M01 = M20*M02 gives equal marks
nB = 0; badB = 0;
{
for(trial=1,200,
  my(A=rq(), B=rq(), T=rq(), r=rq(), s, P, Q, R);
  if(A*B*r == 0, next); s = A*B/r;
  \\ row 1 has values (A,B,T): P1 - Q = (A,B,T); rows 2,3 shifted by r, s
  Q = [0, A-B, A-T]; P = [A, A+r, A+s];
  R = marks(P,Q);
  if(R[4] == 0, next); nB++;
  if(R[3][1,1] != -R[3][1,2] || R[2][1,1] != R[2][1,2], badB++));
for(trial=1,200,
  my(t=rq(), Q1=rq(), Q2=rq(), k=rq(), P, Q, R);
  if(k == 0, next);
  \\ Q0 = 0, P0 = t, P1 = k(t-Q2), P2 = k(t-Q1): then M10 M01 = M20 M02
  P = [t, k*(t-Q2), k*(t-Q1)]; Q = [0, Q1, Q2];
  R = marks(P,Q);
  if(R[4] == 0 || R[1][2,1]*R[1][1,2]*R[1][3,1]*R[1][1,3] == 0, next); nB++;
  if(R[2][2,2] != R[2][3,3] || R[3][2,2] != R[3][3,3], badB++));
}
chk(Str("rs = AB forces exact opposites, and the product identity forces equal off-axis marks (", nB, " grids)"), badB==0);

\\ ---------- (C) the two local configurations over Q_5 ----------
loc(n, kind) = {
  my(t = 5^(6*n), u = 5^(3*n), P, Q = [0,3,4], R, M, X3, Y, D, s2, prec = 12*n+20, E, Xp, pts = matrix(3,3), dep = matrix(3,3), out = Map());
  P = if(kind=="a", [t, t+3*(t-3), t+(t-4)/3], my(k=1+2*u); [t, (t-4)*k, (t-3)*k]);
  R = marks(P,Q); [M, X3, Y, D] = R[1..4]; s2 = R[6];
  mapput(out,"distinct", #Set(concat(Vec(M))) == 9 && vecmin(concat(Vec(M))) > 0);
  mapput(out,"onedivisible", sum(i=1,3,sum(j=1,3, valuation(M[i,j],5)>0)) == 1 && valuation(M[1,1],5) == 6*n);
  mapput(out,"vD", valuation(D,5));
  mapput(out,"w", valuation(s2,5));
  E = ellinit([0,0,0,0, 16*D/5^(6*n) + O(5^prec)]);
  for(i=1,3, for(j=1,3,
    Xp = sqrtn(X3[i,j]/5^(6*n) + O(5^prec), 3);
    pts[i,j] = [Xp, Y[i,j]/5^(3*n) + O(5^prec)];
    dep[i,j] = max(0, -valuation(Xp,5)/2)));
  mapput(out,"depths", dep);
  if(kind=="a",
    mapput(out,"exact", X3[1,2] == X3[1,3] && Y[1,2] == -Y[1,3]);
    my(Q2 = ellmul(E, pts[1,2], 2)); mapput(out,"pairdepth", -valuation(Q2[1],5)/2),
    mapput(out,"exact", X3[2,2] == X3[3,3] && Y[2,2] == Y[3,3]);
    my(Dd = ellsub(E, pts[1,2], pts[1,3])); mapput(out,"pairdepth", -valuation(Dd[1],5)/2));
  \\ each of the six gaps has a read with two unit endpoints
  my(okgap = 1);
  for(i=1,3, for(k=i+1,3, okgap = okgap && sum(j=1,3, valuation(M[i,j],5)==0 && valuation(M[k,j],5)==0) > 0));
  for(j=1,3, for(l=j+1,3, okgap = okgap && sum(i=1,3, valuation(M[i,j],5)==0 && valuation(M[i,l],5)==0) > 0));
  mapput(out,"unitread", okgap);
  out
};
{
my(okA = 1, okB = 1);
for(n=1,3,
  my(a = loc(n,"a"), b = loc(n,"b"), pa = matrix(3,3,i,j, if((i==1)!=(j==1), 0, n)));
  okA = okA && mapget(a,"distinct") && mapget(a,"onedivisible") && mapget(a,"vD") == 6*n
        && mapget(a,"depths") == pa && mapget(a,"exact") && mapget(a,"pairdepth") == 3*n
        && mapget(a,"w") >= 4*n && mapget(a,"unitread");
  okB = okB && mapget(b,"distinct") && mapget(b,"onedivisible") && mapget(b,"vD") == 6*n
        && mapget(b,"depths") == pa && mapget(b,"exact") && mapget(b,"pairdepth") == 3*n
        && mapget(b,"w") == 3*n && mapget(b,"unitread");
  if(n==1, print("  (a) n=1: v5(Delta)=", mapget(a,"vD"), " w=v5(s2)=", mapget(a,"w"), " depth of 2*Z01 = ", mapget(a,"pairdepth"),
                 ";  (b) n=1: w=", mapget(b,"w"), " depth of Z01-Z02 = ", mapget(b,"pairdepth"))));
chk("(a) n=1..3: nine distinct, one divisible cell, v(Delta)=6n, depth pattern n on corner+block and 0 on its four neighbours, Z01+Z02=O exactly, 2*Z01 of depth 3n, w >= 4n (full doubling credit), every gap has a unit read", okA);
chk("(b) n=1..3: same pattern, Z11=Z22 exactly, Z01-Z02 of depth 3n, w = 3n (both credits in (1) vanish), every gap has a unit read", okB);
}

\\ ---------- (D) the global conic family ----------
fam(u,v) = {
  my(a=u*(u+v), b=v*(u+v), c=u^2+u*v+v^2, D=(a^3-b^3-c^3)^2-4*b^3*c^3, f=factor(abs(D)), s, d, E, pts, dens);
  s = prod(i=1,#f~, f[i,1]^(f[i,2]\6)); d = D/s^6;
  E = ellinit([0,0,0,0,16*d]);
  pts = [[4*b*c/s^2, 4*(a^3-b^3-c^3)/s^3], [4*a*c/s^2, 4*(b^3-c^3-a^3)/s^3], [4*a*b/s^2, 4*(c^3-a^3-b^3)/s^3]];
  dens = apply(P->sqrtint(denominator(P[1])), pts);
  [a,b,c,D,s,d,E,pts,dens]
};
{
my(r = fam(9,4), a,b,c,D,s,d,E,pts,dens, G, S, T);
[a,b,c,D,s,d,E,pts,dens] = r;
chk("u=9,v=4: (a,b,c)=(117,52,133), D = -176890*12^6, points on curve", [a,b,c]==[117,52,133] && D == -176890*12^6 && d==-176890 && s==12 && prod(i=1,3,ellisoncurve(E,pts[i])));
chk("u=9,v=4: Z_a + Z_b = Z_c (packet sign convention), semidenominators 3,2,1, gcd 1", elladd(E,pts[1],pts[2]) == pts[3] && dens == [3,2,1]);
S = log(s); T = max(1, log(abs(d))/6);
G = matrix(2,2,i,j, ellheight(E,pts[i],pts[j])/2);
chk(Str("u=9,v=4: S = log 12 = ", S, " > T = ", T, "; torsion trivial; Gram det of Z_a,Z_b = ", matdet(G), " > 0 (rank exactly two)"),
    S > T && elltors(E)[1] == 1 && matdet(G) > 1e-10);
}
nfam = 0; badfam = 0;
{
for(m=0,3,
  my(j = 9705 + 30*7^5*m, k = j+2, r = fam(j^2,k^2), a,b,c,D,s,d,E,pts,dens, W, Wf, sform, G);
  [a,b,c,D,s,d,E,pts,dens] = r;
  W = 4*j^4 + 7*j^2*k^2 + 4*k^4;
  Wf = factor(W); if(vecmax(Wf[,2]) >= 6, next);      \\ the family uses only sixth-power-free W
  nfam++;
  sform = j*k*prod(i=1,#factor(c)~, my(f=factor(c)); f[i,1]^(f[i,2]\3));
  G = matrix(2,2,i1,i2, ellheight(E,pts[i1],pts[i2])/2);
  if(!(s == sform && s >= 7*j*k && valuation(c,7) == 4 && gcd(dens) == 1 && log(s) > max(1, log(abs(d))/6)
       && abs(d) < (7*j*k)^6 && valuation(d,7) == 2 && elltors(E)[1] == 1 && elladd(E,pts[1],pts[2]) == pts[3]
       && matdet(G) > 1e-10 && #Set([a,b,c]) == 3 && D == -(j*k)^6*c^2*W), badfam++;
    print("  family m=",m," failed"));
  print("  m=", m, ": j=", j, " S=log s=", log(s), "  T=", max(1,log(abs(d))/6), "  Gram det=", matdet(G)));
}
chk(Str("conic family j = 9705 + 30*7^5*m, m = 0..3 (", nfam, " with W sixth-power-free): s formula, 7^4||c, F = 0, S > T, |d| < (7jk)^6, v7(d)=2, trivial torsion, relation, rank two, three distinct values"), badfam==0 && nfam>=3);

\\ ---------- (E) inputs of the rank-two consequences ----------
chk("y^2 = x^3 - 48 (all-equal packet, class -3) has rank one, so an all-equal packet is impossible at rank two", ellrank(ellinit([0,0,0,0,-48]))[1..2] == [1,1]);
\\ informative: h/mu on the conic family (lattice generated by Z_a, Z_b, which contains Z_c)
{
for(m=0,3,
  my(j = 9705 + 30*7^5*m, k = j+2, r = fam(j^2,k^2), E = r[7], pts = r[8], G, h, mu);
  G = matrix(2,2,i1,i2, ellheight(E,pts[i1],pts[i2])/2);
  h = vecmax(vector(3,i, ellheight(E,pts[i])/2));
  mu = qfminim(G, , , 2)[2];
  printf("  conic family m=%d: h=%.4f  mu=%.4f  h/mu=%.4f\n", m, h, mu, h/mu));
}

print(if(fails, "SOME CHECK FAILED", "ALL PASS"));
quit;
