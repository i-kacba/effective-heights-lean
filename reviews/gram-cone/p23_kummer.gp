\\ Referee replay for classical/gram-cone/PART3.md §3 (examples) and §5 (saturation).
\\ Uses the mark construction and logarithm rows of p23_certificates.gp (SPEC §1, PARI elllog).
\\ Run from the repository root:
\\   nice -n 19 gp -fq reviews/gram-cone/p23_kummer.gp < /dev/null

default(parisizemax, 2*10^9);
ELL = 1000003;
readcsv(f) = my(L = readstr(f)); vector(#L, k, my(v = eval(Str("[", L[k], "]"))); v[2..10]);
BOARDS = readcsv("barrier/programme-a/archive.csv");
values(g) = vector(9, k, if(g[k] > 0, g[k]^3, -g[k]));
esym(v) = [v[1]+v[2]+v[3], v[1]*v[2]+v[1]*v[3]+v[2]*v[3], v[1]*v[2]*v[3]];
gridD(g) =
{
  my(M = values(g), P, Q, e, f, s);
  P = vector(3, i, M[3*(i-1)+1]); Q = vector(3, j, M[1] - M[j]);
  for(i = 1, 3, for(j = 1, 3, if(M[3*(i-1)+j] != P[i] - Q[j], error("not additive"))));
  e = esym(P); f = esym(Q); s = e - f;
  [s[2]^2 - 4*s[1]*s[3], s[1]];
}
\\ marks over a ring R (R = Mod(1,p) or 1 for rationals); roots given as elements of R
marks(g, one) =
{
  my(M = values(g), Dd = gridD(g), s1 = Dd[2], r, Z = vector(9));
  r = vector(9, k, if(g[k] > 0, g[k]*one, sqrtn(M[k]*one, 3)));
  for(i = 0, 2, for(j = 0, 2,
    my(row = [3*i+k | k <- [0..2], k != j], col = [3*k+j | k <- [0..2], k != i], u, B, C);
    u = r[row[1]+1]*r[row[2]+1]*r[col[1]+1]*r[col[2]+1];
    B = M[row[1]+1]*M[row[2]+1]; C = M[col[1]+1]*M[col[2]+1];
    Z[3*i+j+1] = [4*u, 4*(B + C - s1*M[3*i+j+1])*one]));
  Z;
}
logrow(g, p, ell) =
{
  my(M = values(g), D = gridD(g)[1], E, Z, c, R, base = 0);
  if(D % p == 0, return(0));
  for(k = 1, 9, if(M[k] % p == 0, return(0)));
  E = ellinit([0, 0, 0, 0, 16*D], p); Z = marks(g, Mod(1, p));
  if(ellcard(E) != p + 1 || (p+1) % ell || ((p+1)/ell) % ell == 0, error("prime conditions"));
  c = (p+1)/ell;
  R = vector(9, k, if(!ellisoncurve(E, Z[k]), error("off curve"), ellmul(E, Z[k], c)));
  for(k = 1, 9, if(R[k] != [0], base = R[k]; break));
  if(base === 0, return(vector(9)));
  vector(9, k, if(R[k] == [0], 0, elllog(E, R[k], base, ell)));
}

\\ ---------- §5: rank nine and ell-saturation on all 227 controls ----------
NINE = [54000161, 84000251, 90000269, 126000377, 150000449, 228000683, 246000737, 258000773, 276000827];
{
  my(ok = 0, tors = vector(227));
  for(i = 1, 9, my(p = NINE[i]); if(!isprime(p) || p % 3 != 2 || (p+1) % ELL || ((p+1)/ELL) % ELL == 0, error("prime list")));
  for(n = 1, 227,
    my(g = BOARDS[n], rows = vector(9, i, logrow(g, NINE[i], ELL)), D = gridD(g)[1], t = 0);
    for(i = 1, 9, if(rows[i] === 0, error("bad prime ", n)));
    if(matrank(Mod(matconcat(rows~), ELL)) == 9, ok++);
    \\ small good prime t = 2 mod 3 with E(F_t) of order t+1 < ELL: no ELL-torsion over K_i
    forprime(q = 5, 47, if(q % 3 == 2 && D % q, t = q; break));
    if(!t || ellcard(ellinit([0,0,0,0,16*D], t)) != t + 1, error("no torsion prime ", n));
    tors[n] = t);
  print("PART3 s5: nine-row matrix invertible mod ELL on ", ok, " of 227 controls; largest torsion prime used: ", vecmax(tors));
}

\\ ---------- §3: repeated-value grid with constant root rows 14, 7, 6 ----------
{
  my(g = [14,14,14,7,7,7,6,6,6], D = gridD(g)[1], E, Z, a, b, H, pk);
  E = ellinit([0, 0, 0, 0, 16*D]);
  Z = marks(g, 1);
  for(k = 1, 9, if(!ellisoncurve(E, Z[k]), error("repeated grid off curve")));
  pk = (3^3 - 6^3 - 7^3)^2 - 4*(6*7)^3;
  print("repeated grid: D = ", D, ", packet D(3,6,7) = ", pk, ", D/pk = ", D/pk, " (sixth power: ", ispower(D/pk, 6), ")");
  print("  distinct marks: ", #Set(Z), "; torsion: ", elltors(E)[1]);
  a = logrow(g, 54000161, ELL); b = logrow(g, 84000251, ELL);
  print("  rows: ", a, "  ", b);
  H = matrix(9, 9, i, j, ellheight(E, Z[i], Z[j])/2);
  print("  rank of 9x9 height Gram (numerical): ", matrank(round(H*10^20)), "; max height h = ", vecmax(vector(9, i, H[i,i])));
}

\\ ---------- §3: nine distinct auxiliary points on y^2 = x^3 - 213248 ----------
{
  my(E = ellinit([0,0,0,0,-213248]), A = [168, -2128], B = [84, -616], co, P, G, h, mu);
  co = [[1,0],[0,1],[1,1],[-1,1],[2,1],[1,2],[2,0],[0,2],[2,2]];
  P = vector(9, k, elladd(E, ellmul(E, A, co[k][1]), ellmul(E, B, co[k][2])));
  print("auxiliary: on curve ", vector(9, k, ellisoncurve(E, P[k])), "; distinct positive abscissae: ",
        #Set(vector(9, k, P[k][1])) == 9 && vecmin(vector(9, k, P[k][1])) > 0);
  print("  t-height bits: ", vector(9, k, my(t = P[k][1]^3/(-213248)); #binary(max(abs(numerator(t)), denominator(t)))));
  G = [ellheight(E, A, A), ellheight(E, A, B); ellheight(E, A, B), ellheight(E, B, B)]/2;
  h = vecmax(vector(9, k, ellheight(E, P[k])/2));
  mu = qfminim(G, , 1, 2)[2];
  print("  det Gram(A,B) = ", matdet(G), "; h = ", h, "; mu = ", mu, "; h/mu = ", h/mu);
}
