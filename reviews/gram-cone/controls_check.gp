\\ Independent replay of the numerical controls of classical/gram-cone (claim 5).
\\ Run from the repository root:
\\   nice -n 19 gp -fq reviews/gram-cone/controls_check.gp < /dev/null
\\ Differences from the author's controls.gp: heights on the unminimised curve
\\ y^2 = x^3 + 16D, off-diagonal pairings by polarisation of single heights,
\\ eigenvalues from the real roots of the characteristic polynomial.
\\ The ratio lambda_min / trace does not depend on the height normalisation.
default(realprecision, 60);
read("reviews/gram-cone/controls_input.gp");

{marks(D, lines) =
  my(E = ellinit([0,0,0,0,16*D]), M = List());
  foreach(lines, l, for(i = 1, 3,
    my(a = l[i], b = l[i%3+1], c = l[(i+1)%3+1]);
    my(P = [4*b*c, 4*(a^3 - b^3 - c^3)]);
    if(!ellisoncurve(E, P), error("mark off curve"));
    if(!setsearch(Set(Vec(M)), P), listput(M, P))));
  [E, Vec(M)];}

{ratio(D, lines) =
  my(X = marks(D, lines), E = X[1], P = X[2], n = #P, h, G, r);
  if(n != 5, error("expected five distinct marks, got ", n));
  h = vector(n, i, ellheight(E, P[i]));
  G = matrix(n, n, i, j, if(i == j, h[i],
        (ellheight(E, elladd(E, P[i], P[j])) - h[i] - h[j]) / 2));
  r = vecsort(real(polroots(charpoly(G))));
  if(r[1] <= 0, error("nonpositive eigenvalue"));
  r[1] / trace(G);}

lo = 1.0; hi = 0.0; worst = 0; best = 0; vals = List();
{for(k = 1, #RECORDS,
  my(R = RECORDS[k], q = ratio(R[2], [R[3], R[4]]));
  listput(vals, round(q * 10^30));
  if(q < lo, lo = q; worst = R[1]);
  if(q > hi, hi = q; best = R[1]));}
\\ Many records are rescalings of one primitive pair of lines (same marks up to
\\ a sixth-power twist), so the number of distinct values is the honest sample size.
{prim = Set(vector(#RECORDS, k, my(R = RECORDS[k]); [R[3]/content(R[3]), R[4]/content(R[4])]));
print("distinct primitive line pairs: ", #prim, "; distinct ratios (30 digits): ", #Set(Vec(vals)));}
print("records: ", #RECORDS);
print("min lambda_min/trace = ", precision(lo, 12), " (record ", worst, ")");
print("max lambda_min/trace = ", precision(hi, 12), " (record ", best, ")");
print("inside [0.07311, 0.16619]: ", lo >= 0.07311 && hi <= 0.16619);
\\ The three standalone controls of the author, by index in the archive.
for(k = 1, 3, my(R = RECORDS[k]); print("record ", R[1], ": ", precision(ratio(R[2], [R[3], R[4]]), 12)));
quit;
