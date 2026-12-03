\\ Independent checks for the referee report on classical/gram-cone.
\\ Run from the repository root:
\\   nice -n 19 gp -fq reviews/gram-cone/local_checks.gp < /dev/null
\\ Sections: (1) preferred-sum abscissa formula, (2) its local depth lemma on
\\ every archived packet line and on random positive lines, (3) torsion of
\\ Mordell curves, (4) differential of the horizontal-difference map,
\\ (5) the phase matrix I+N over F_3, (6) constants of the all-place estimate.
default(realprecision, 60);
read("reviews/gram-cone/controls_input.gp");
W = Mod(w, w^2 + w + 1);

\\ ---------- (1) x(P_a + [zeta] P_b) = 4 N_zeta / c^2 ----------
{xsum(a, b, c, z) =
  my(xa = 4*b*c, ya = 4*(a^3 - b^3 - c^3), xb = z*4*c*a, yb = 4*(b^3 - c^3 - a^3));
  my(l = (ya - yb) / (xa - xb));
  [l^2 - xa - xb, l*(xa - (l^2 - xa - xb)) - ya];}
{Nz(a, b, c, z) = (b^2 + z*a*b + z^2*a^2)^2 - c^3*(b + z*a);}
{fails = 0;
for(k = 1, 300,
  my(a = random(2001) - 1000, b = random(2001) - 1000, c = random(2001) - 1000, D, S);
  if(a*b*c == 0 || a == b, next);
  D = (a^3 - b^3 - c^3)^2 - 4*b^3*c^3;
  foreach([1, W, W^2], z,
    if(4*c*a*z == 4*b*c, next);
    S = xsum(a, b, c, z);
    if(S[1] != 4*Nz(a, b, c, z)/c^2, fails++);
    if(S[2]^2 != S[1]^3 + 16*D, fails++)));
print("(1) preferred-sum abscissa formula: failures ", fails);}

\\ ---------- (2) local depth lemma ----------
\\ Depths in units of (1/6) log p: e6 = max(0, -v_p(t)).  On a primitive line
\\ with a nonconstant depth profile at p, the pole is P_c (v_p(c) > 0) and the
\\ claim is e6(S) >= e6(P_c) + 2*(e6(P_c) - e6(low)) - 6*[p == 3] for the
\\ preferred sum S = P_a + [zeta] P_b, zeta = b/a mod p (zeta = 1 at 2 and 3).
{e6mark(a, b, c, D, p) = max(0, valuation(D, p) - valuation(4, p) - 3*valuation(b, p) - 3*valuation(c, p));}
{checkline(L) =
  my(g = gcd(L), a = L[1]/g, b = L[2]/g, c = L[3]/g, D, F, n = 0, bad = 0);
  D = (a^3 - b^3 - c^3)^2 - 4*b^3*c^3;
  if(D == 0, return([0, 0]));
  F = factor(abs(D))[,1];
  F = setunion(Set(F), [2, 3]);
  foreach(F, p,
    my(T = [[a,b,c],[b,c,a],[c,a,b]], e = vector(3), pole = 0);
    \\ e[k] is the depth of the mark indexed by T[k][1] (mark P_x = (4yz, ...)).
    for(k = 1, 3, e[k] = e6mark(T[k][1], T[k][2], T[k][3], D, p));
    if(vecmax(e) == vecmin(e), next);
    for(k = 1, 3, if(e[k] == vecmax(e), pole = k));
    my(cc = T[pole][1], aa = T[pole][2], bb = T[pole][3], gam = valuation(cc, p), low = vecmin(e), d = e[pole], N, vN);
    if(gam <= 0 || valuation(aa, p) || valuation(bb, p), bad++; next);
    if(p <= 3,
      N = Nz(aa, bb, cc, 1); vN = valuation(N, p),
      \\ p >= 5: lift the cube root of unity congruent to bb/aa.
      my(r = Mod(bb, p)/Mod(aa, p), z);
      if(r^3 != 1, bad++; next);
      if(r == 1, z = 1,
        z = polrootspadic(x^2 + x + 1, p, 30);
        z = if(Mod(truncate(z[1]), p) == r, z[1], z[2]));
      N = Nz(aa, bb, cc, z);
      vN = if(N == 0, 10^6, valuation(N, p));
      if(vN != 0, bad++));
    my(eS = -(valuation(4, p) + 3*vN - 6*gam - valuation(D, p)));
    n++;
    if(eS < d + 2*(d - low) - 6*(p == 3), bad++));
  [n, bad];}
{tot = 0; bad = 0;
for(k = 1, #RECORDS, for(j = 3, 4,
  my(r = checkline(RECORDS[k][j])); tot += r[1]; bad += r[2]));
for(k = 1, 2000,
  my(r = checkline([random(10^4) + 1, random(10^4) + 1, random(10^4) + 1])); tot += r[1]; bad += r[2]);
print("(2) finite depth lemma: ", tot, " nonconstant (line, prime) profiles, failures ", bad);}

\\ Real place on positive lines: pole opposite the smallest coefficient c,
\\ e(S) - e(P_c) >= 2*(e(P_c) - min e) whenever the pole is unique with positive depth.
{einf(t) = max(0, log(abs(t)))/6;}
{tot = 0; bad = 0;
for(k = 1, 4000,
  my(v = vecsort([random(10^5) + 1, random(10^5) + 1, random(10^5) + 1]), c = v[1], b = v[2], a = v[3], D, tc, ta, tb, N, tS);
  if(b == c, next);
  D = (a^3 - b^3 - c^3)^2 - 4*b^3*c^3;
  tc = 4*a^3*b^3/D; ta = 4*b^3*c^3/D; tb = 4*c^3*a^3/D;
  if(einf(tc) <= max(einf(ta), einf(tb)), next);
  N = Nz(a, b, c, 1); tS = 4*N^3/(c^6*D);
  tot++;
  if(einf(tS) - einf(tc) < 2*(einf(tc) - min(einf(ta), einf(tb))) - 1e-40, bad++));
print("(2') real-place depth lemma on positive lines: ", tot, " cases, failures ", bad);}

\\ ---------- (3) torsion of y^2 = x^3 + 16 d ----------
{big = List();
for(d = -3000, 3000, if(d == 0, next);
  my(E = ellinit([0,0,0,0,16*d]), n = elltors(E)[1]);
  if(n > 3, listput(big, [d, n, ellanalyticrank(E)[1]])));
print("(3) classes |d| <= 3000 with more than 3 rational torsion points [d, #tors, analytic rank]: ", Vec(big));
print("    y^2 = x^3 + 1: torsion ", elltors(ellinit([0,0,0,0,1]))[2], ", analytic rank ", ellanalyticrank(ellinit([0,0,0,0,1]))[1]);}

\\ ---------- (4) differential of the horizontal-difference map ----------
\\ Additive values M_ij = P_i - Q_j at P = (1,1,1), Q = (0,0,0).
{my(s1, s2, s3);
  s1 = (p0+p1+p2) - (q0+q1+q2);
  s2 = (p0*p1+p0*p2+p1*p2) - (q0*q1+q0*q2+q1*q2);
  s3 = p0*p1*p2 - q0*q1*q2;
  Dpoly = s2^2 - 4*s1*s3;}
VARS = [p0,p1,p2,q0,q1,q2];
PT = [1,1,1,0,0,0];
D0 = substvec(Dpoly, VARS, PT);
GRAD = vector(6, k, substvec(deriv(Dpoly, VARS[k]), VARS, PT) / D0);
\\ d log X_ij = (1/3) sum over the four arms of dM/M - (1/3) d log D, with dM_ab = dP_a - dQ_b.
{dlogX(i, j) = my(v = vector(6));
  for(b = 0, 2, if(b != j, v[i+1] += 1/3; v[4+b] -= 1/3));
  for(a = 0, 2, if(a != i, v[a+1] += 1/3; v[4+j] -= 1/3));
  v - GRAD/3;}
\\ Expected: (1/3)(R_i + C_j) with r = dP, c = -dQ, centred.
{expect(i, j) = my(v = vector(6));
  for(k = 0, 2, v[k+1] -= 1/9; v[4+k] += 1/9);
  v[i+1] += 1/3; v[4+j] -= 1/3; v;}
{ok = 1; for(i = 0, 2, for(j = 0, 2, if(dlogX(i, j) != expect(i, j), ok = 0)));
print("(4) d log X_ij = (R_i + C_j)/3 at the test point: ", ok, "   (D = ", D0, ")");}
\\ Arm phases eta_ij (exponents of omega): constant on row 0, nonconstant on rows 1, 2.
ETA = [0,0,0; 0,1,0; 0,0,2];
\\ Invariant differential of cell ij is (common factor) * omega^eta_ij * dlogX_ij.
\\ Tangent space: quotient of R^6 by translation and scaling, i.e. the kernel of
\\ the two linear forms; take a basis of 4 tangent vectors in it.
TB = [1,-1,0,0,0,0; 0,1,-1,0,0,0; 0,0,0,1,-1,0; 0,0,0,0,1,-1]~;
{Jac = matrix(6, 4, r, s,
  my(i = (r-1)\2, jj = (r-1)%2 + 1, v1 = dlogX(i, jj), v0 = dlogX(i, 0));
  W^ETA[i+1, jj+1] * (v1 * TB[,s]) - W^ETA[i+1, 1] * (v0 * TB[,s]));
mx = 0; forsubset([6, 4], S, my(m = matdet(matrix(4, 4, a, b, Jac[S[a], b]))); if(m != 0, mx = 1));
print("(4') horizontal-difference differential has a nonzero 4x4 minor (rank 4): ", mx);}
\\ Each tangent direction is killed by translations (P,Q) -> (P+t,Q+t)? check invariance of dlogX:
{inv = 1; for(i = 0, 2, for(j = 0, 2, if(dlogX(i, j) * [1,1,1,1,1,1]~ != 0, inv = 0); if(dlogX(i, j) * PT~ != 0, inv = 0)));
print("    dlogX vanishes on translation and on scaling: ", inv);}

\\ ---------- (5) phase action I + N over F_3 ----------
{\\ cell index 3*i + j: (J (x) I)_{ij,kl} = [j == l], (I (x) J)_{ij,kl} = [i == k]
N = matrix(9, 9, r, s, ((r-1)%3 == (s-1)%3) + ((r-1)\3 == (s-1)\3));
print("(5) arm-phase matrix: det(I + N) mod 3 = ", matdet(Mod(matid(9) + N, 3)), ", N^3 = 0 mod 3: ", Mod(N, 3)^3 == 0);}

\\ ---------- (6) constants of the all-place estimate ----------
delta = log(2 + sqrt(8))/6;
{F(h) = 8*binomial(54,2)*log(27720*(1 + 4000*h^2)) + 16*(log(2) + log(3)/2 + log(5)/4 + log(7)/6)
        + 8*log(3) + 16*(log(12*(1 + 2000000*h)) + 2) + 6;}
print("(6) delta = ", delta, "; 0.5216 + 2*4.504/2 = ", 0.5216 + 4.504, "; delta + 5.0256 + 0.36621 = ", delta + 5.0256 + 0.36621);
print("    covolume floor sqrt(3)/2*0.074 = ", sqrt(3)/2*0.074, "; 16/0.064^2 = ", 16/0.064^2, "; 27720*4/0.064 = ", 27720*4/0.064);
print("    F(600000) = ", F(600000), "; derivative bound at 600000: ", (16*1431 + 16)/600000.);
{lo = 600000; ok = 1; forstep(h = lo, 10^9, lo/10, if(F(h) >= h, ok = 0));
print("    F(h) < h on a grid of [6e5, 1e9]: ", ok, "; F(1e9)/1e9 = ", F(10^9)/10^9);}
print("    log H_T bound 3*(600000 + 0.5216) + log(8)/6 = ", 3*(600000 + 0.5216) + log(8)/6);
print("    2 log Z bound 8*1800002 + (2/3) log 12 = ", 8*1800002 + 2*log(12)/3);
print("    cone error 0.5216 + 4*4.504/2 + 4*0.695/2 + 30*delta = ", 0.5216 + 2*4.504 + 2*0.695 + 30*delta);
print("    Eisenstein floor constant log(3)/4 + log(10/3)/3 = ", log(3)/4 + log(10/3)/3, "; author's ", log(3)/3 + log(10/3)/3);
quit;
