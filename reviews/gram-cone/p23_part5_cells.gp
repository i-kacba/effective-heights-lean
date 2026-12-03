\\ Referee check for classical/gram-cone/PART5.md, claim (1)/(5) and (3)-(4), on genuine points.
\\ Data: the 227 archived eight-cube grids, completed over K = Q(alpha), alpha^3 = m (the missing
\\ cube value). The nine marks of SPEC §1 are built directly over K and their canonical heights
\\ are PARI's number-field ellheight (not degree-normalised: divide by 2[K:Q] for the SPEC
\\ normalisation). No twist reduction and no orthogonality claim of the author is used.
\\ Label distances: own code, d_ab = h(F_a/F_b)/3 with F_a = (u_a - sqrt D)/(u_a + sqrt D) in Q(sqrt D).
\\ The proof of (1) uses only number-field-valid local bounds, so it applies to these points.
\\ Numerical evidence only (heights are floating point).
\\ Run from the repository root:
\\   nice -n 19 gp -fq reviews/gram-cone/p23_part5_cells.gp < /dev/null

default(parisizemax, 10^9);
readcsv(f) = my(L = readstr(f)); vector(#L, k, my(v = eval(Str("[", L[k], "]"))); v[2..10]);
BOARDS = readcsv("barrier/programme-a/archive.csv");
esym(v) = [v[1]+v[2]+v[3], v[1]*v[2]+v[1]*v[3]+v[2]*v[3], v[1]*v[2]*v[3]];

\\ absolute Weil height of a norm-one alpha + beta sqrt(D), D not a square
hnorm1(D, z) =
{
  my(pol = 'X^2 - 2*z[1]*'X + (z[1]^2 - D*z[2]^2), r);
  if(z[2] == 0, return(if(z[1] == 1 || z[1] == -1, 0, error("rational norm-one element"))));
  pol = pol/content(pol); r = polroots(pol);
  (log(abs(pollead(pol))) + sum(i = 1, 2, log(max(1, abs(r[i])))))/2;
}
qmul(D, u, v) = [u[1]*v[1] + D*u[2]*v[2], u[1]*v[2] + u[2]*v[1]];
qconj(u) = [u[1], -u[2]];
cayley(D, w) = [(w^2 + D)/(w^2 - D), 2*w/(w^2 - D)];   \\ (w + sqrt D)/(w - sqrt D)

ROWS = [[1,2,3],[4,5,6],[7,8,9]]; COLS = [[1,4,7],[2,5,8],[3,6,9]];
\\ the four edges opposite cell (i,j): two row edges, two column edges (as cell index pairs)
opp(i, j) =
{
  my(r = [k | k <- [1..3], k != i], c = [k | k <- [1..3], k != j]);
  [[3*(r[1]-1)+c[1], 3*(r[1]-1)+c[2]], [3*(r[2]-1)+c[1], 3*(r[2]-1)+c[2]],
   [3*(r[1]-1)+c[1], 3*(r[2]-1)+c[1]], [3*(r[1]-1)+c[2], 3*(r[2]-1)+c[2]]];
}

{
  my(worst = vector(8, i, -oo), best = vector(8, i, oo), idfail = 0,
     names = ["H - (sum of 4 opposite Delta)/2", "T_e - Delta_e", "sum T_e - 2 d_ij",
              "H - d_ij", "h - R - C", "h / max(R,C)", "d_ij - H", "T_e (min)"], cnt = 0);
  for(n = 1, #BOARDS,
    my(g = BOARDS[n], M, mv, nf, al, rt, P, Q, e, f, s, D, E, Z, H, Dl, lab, F, dd, d, T, hmax, R, C);
    M = vector(9, k, if(g[k] > 0, g[k]^3, -g[k]));
    mv = -vecmin(g);                                     \\ the missing cube value
    nf = nfinit('x^3 - mv); al = Mod('x, 'x^3 - mv);
    rt = vector(9, k, if(g[k] > 0, g[k], al));
    P = vector(3, i, M[3*(i-1)+1]); Q = vector(3, j, M[1] - M[j]);
    e = esym(P); f = esym(Q); s = e[1] - f[1];
    D = (e[2]-f[2])^2 - 4*s*(e[3]-f[3]);
    if(issquare(D) || s <= 0, error("board ", n));
    E = ellinit([0,0,0,0,16*D], nf);
    \\ marks of SPEC §1
    Z = vector(9); dd = vector(9);
    for(i = 1, 3, for(j = 1, 3,
      my(k = 3*(i-1)+j, row = [r | r <- ROWS[i], r != k], col = [c | c <- COLS[j], c != k], u, L);
      u = rt[row[1]]*rt[row[2]]*rt[col[1]]*rt[col[2]];
      L = M[row[1]]*M[row[2]] + M[col[1]]*M[col[2]] - s*M[k];
      Z[k] = [4*u, 4*L];
      if(!ellisoncurve(E, Z[k]), error("mark off curve ", n, " ", k));
      dd[k] = cayley(D, L)));
    \\ six label coordinates: labels 1..3 rows (P_i), 4..6 columns (Q_j)
    lab = concat(P, Q);
    F = vector(6, a, my(u = 2*s*lab[a] - (e[2]-f[2])); cayley(D, -u));   \\ (u - sqrt D)/(u + sqrt D)
    \\ exact identity f(Z_ij) = F_{P_i}/F_{Q_j} up to inversion
    for(i = 1, 3, for(j = 1, 3,
      my(r = qmul(D, F[i], qconj(F[3+j])), z = dd[3*(i-1)+j]);
      if(z != r && z != qconj(r), idfail++)));
    Dl = matrix(6, 6, a, b, if(a == b, 0, hnorm1(D, qmul(D, F[a], qconj(F[b])))/3));
    H = vector(9, k, ellheight(E, Z[k])/6);
    my(delta = Map());
    R = 0; C = 0;
    for(ax = 1, 2, my(lines = if(ax == 1, ROWS, COLS)); foreach(lines, line,
      for(p1 = 1, 3, for(p2 = p1 + 1, 3,
        my(a = line[p1], b = line[p2], v = ellheight(E, elladd(E, Z[a], ellneg(E, Z[b])))/6);
        mapput(delta, [a, b], v); if(ax == 1, R = max(R, v), C = max(C, v))))));
    hmax = vecmax(H);
    \\ detour of an edge [a,b] (cell indices): common row -> through the row label
    T = (ed -> my(a = ed[1], b = ed[2], ia = (a-1)\3+1, ja = (a-1)%3+1, ib = (b-1)\3+1, jb = (b-1)%3+1);
         if(ia == ib, Dl[ia, 3+ja] + Dl[ia, 3+jb] - Dl[3+ja, 3+jb],
                      Dl[ia, 3+ja] + Dl[ib, 3+ja] - Dl[ia, ib]));
    for(i = 1, 3, for(j = 1, 3,
      my(k = 3*(i-1)+j, ed = opp(i, j), Ts = apply(T, ed), Ds = apply(x -> mapget(delta, x), ed), v);
      v = [H[k] - vecsum(Ds)/2, vecmax(Ts - Ds), vecsum(Ts) - 2*Dl[i, 3+j], H[k] - Dl[i, 3+j],
           0, 0, Dl[i, 3+j] - H[k], vecmin(Ts)];
      for(t = 1, 8, if(t == 5 || t == 6, next); worst[t] = max(worst[t], v[t]); best[t] = min(best[t], v[t]))));
    worst[5] = max(worst[5], hmax - R - C); best[5] = min(best[5], hmax - R - C);
    worst[6] = max(worst[6], hmax/max(R, C)); best[6] = min(best[6], hmax/max(R, C));
    cnt++);
  print("boards: ", cnt, "; failures of the exact label identity f(Z_ij) = F_P/F_Q: ", idfail);
  for(t = 1, 8, print("  ", names[t], ": [", best[t], ", ", worst[t], "]"));
  print("claimed: (5) H - half perimeter < 4.669; (3) T - Delta <= 2.035; (4) >= 0; PART4 (3): H - d <= 0.599, d - H <= 1.024; (1) h - R - C < 4.669");
}
