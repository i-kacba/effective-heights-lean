\\ Referee exercise of the reconstruction theorem of classical/gram-cone/PART3.md §5
\\ on the two explicit rank-two markings of PART3 §3 (repeated grid, nine auxiliary points).
\\ From two reduction rows at ell = 1000003 > 2*112^2 recover the 2x2 minors of V
\\ (all bounded by D_2 = 112 in the sector h/mu < 97) and compare with the true V.
\\ Run from the repository root:
\\   nice -n 19 gp -fq reviews/gram-cone/p23_reconstruct.gp < /dev/null

ELL = 1000003; DB = 112;
PAIRS = concat(vector(8, i, vector(9 - i, j, [i, i + j])));
minors(a, b) = vector(36, t, my(i = PAIRS[t][1], j = PAIRS[t][2]); a[i]*b[j] - a[j]*b[i]);
cent(x) = my(r = lift(Mod(x, ELL))); if(r > ELL\2, r - ELL, r);
plucker(m) =
{
  my(M = matrix(9, 9));
  for(t = 1, 36, my(i = PAIRS[t][1], j = PAIRS[t][2]); M[i, j] = m[t]; M[j, i] = -m[t]);
  forsubset([9, 4], s, my(i = s[1], j = s[2], k = s[3], l = s[4]);
    if(M[i,j]*M[k,l] - M[i,k]*M[j,l] + M[i,l]*M[j,k], return(0)));
  1;
}
\\ all primitive bounded Pluecker lifts of the measured projective point
lifts(d) =
{
  my(t0 = 1, out = List());
  while(d[t0] % ELL == 0, t0++);
  for(m = -DB, DB, if(m,
    my(k = Mod(m, ELL)/d[t0], v = vector(36, t, cent(lift(k*d[t]))));
    if(vecmax(apply(abs, v)) <= DB && content(v) == 1 && plucker(v), listput(out, v))));
  Vec(out);
}
logrows(E, Z, p) =
{
  my(Ep = ellinit(E, p), c = (p + 1)/ELL, R, base = 0);
  R = vector(9, k, ellmul(Ep, Z[k]*Mod(1, p), c));
  for(k = 1, 9, if(R[k] != [0], base = R[k]; break));
  vector(9, k, if(R[k] == [0], 0, elllog(Ep, R[k], base, ELL)));
}
test(name, E, Z, V) =
{
  my(a = logrows(E, Z, 54000161), b = logrows(E, Z, 84000251), L, truth);
  L = lifts(minors(a, b));
  truth = minors(V[1, ], V[2, ]);
  print(name, ": ", #L, " bounded Pluecker lifts; equal to +-(true minors of V): ",
        #L == 2 && (L[1] == truth || L[1] == -truth || L[2] == truth || L[2] == -truth));
}
{
  \\ repeated grid: three distinct marks P1, P2, P3 = P1 + P2 on y^2 = x^3 + 16*(-13328)
  my(E = [0, 0, 0, 0, -213248], P1, P2, P3, Z, V);
  P1 = [4*6*7, 4*(2*3^3 - 3^3 - 6^3 - 7^3)];
  P2 = [4*3*7, 4*(2*6^3 - 3^3 - 6^3 - 7^3)];
  P3 = [4*3*6, 4*(2*7^3 - 3^3 - 6^3 - 7^3)];
  if(elladd(ellinit(E), P1, P2) != P3, error("chord"));
  Z = [P1, P1, P1, P2, P2, P2, P3, P3, P3];
  V = [1, 1, 1, 0, 0, 0, 1, 1, 1; 0, 0, 0, 1, 1, 1, 1, 1, 1];
  test("repeated grid", E, Z, V);
}
{
  my(E = [0, 0, 0, 0, -213248], e = ellinit(E), A = [168, -2128], B = [84, -616], co, Z, V);
  co = [[1,0],[0,1],[1,1],[-1,1],[2,1],[1,2],[2,0],[0,2],[2,2]];
  Z = vector(9, k, elladd(e, ellmul(e, A, co[k][1]), ellmul(e, B, co[k][2])));
  V = matrix(2, 9, i, k, co[k][i]);
  test("nine auxiliary points", E, Z, V);
}
