\\ Referee replay of the square census (PART2 section 1) on 1 <= n <= N.
\\ Independent Monsky matrix (written from Monsky's appendix to Heath-Brown II),
\\ checked against PARI's 2-descent; root numbers from ellrootno; pass counts by n mod 8.
\\ Usage: gp -q -D N=1000 square_replay.gp  (N defaults to 1000)
default(parisize, 128*10^6);
if (type(N) != "t_INT", N = 1000);
lg(a, p) = if (kronecker(a, p) == 1, 0, 1);   \\ additive Legendre symbol
nullity(n) =
{
  my(ps = [p | p <- factor(n)[,1]~, p > 2], t = #ps, A, D2, Dm2, Dm1, M);
  if (t == 0, return (0));
  A = matrix(t, t, i, j, if (i == j, 0, lg(ps[j], ps[i])));
  for (i = 1, t, A[i,i] = sum(j = 1, t, A[i,j]));
  D2 = matdiagonal(vector(t, i, lg(2, ps[i])));
  Dm2 = matdiagonal(vector(t, i, lg(-2, ps[i])));
  Dm1 = matdiagonal(vector(t, i, lg(-1, ps[i])));
  M = if (n % 2, matconcat([A + D2, D2; D2, A + Dm2]), matconcat([D2, A + D2; A~ + D2, Dm1]));
  2*t - matrank(M * Mod(1, 2));
}
tun(n) =   \\ Tunnell counts for odd n, or n/2 for even n; returns [lhs, rhs]
{
  my(m = if (n % 2, n, n/2), a = if (n % 2, 2, 4), c1 = 0, c2 = 0);
  for (x = -sqrtint(m), sqrtint(m), for (y = -sqrtint(m), sqrtint(m),
    my(r = m - a*x^2 - y^2); if (r >= 0 && r % 8 == 0 && issquare(r/8), c1 += if (r, 2, 1));
    if (r >= 0 && r % 32 == 0 && issquare(r/32), c2 += if (r, 2, 1))));
  [c1, 2*c2];
}
{
  my(cnt = vector(8), mon = vector(8), cas = vector(8), bad = 0, signbad = 0, rk2 = List(), amb = List());
  for (n = 1, N,
    if (!issquarefree(n), next);
    my(E = ellinit([0, 0, 0, -n^2, 0]), R = ellrank(E), nu = nullity(n), w = ellrootno(E), r = n % 8);
    if (R[2] + R[3] != nu, bad++; print("MISMATCH ", n, " ", R[1..3], " nu=", nu));
    if (w != if (r == 1 || r == 2 || r == 3, 1, -1), signbad++);
    cnt[r]++;
    if (nu >= 2 + (w < 0), mon[r]++);
    if (R[2] >= 2 + (w < 0), cas[r]++);
    if (n <= 300 && R[1] == 2 && R[2] == 2, listput(rk2, n));
    if (n <= 300 && R[1] != R[2] && R[2] >= 2, listput(amb, [n, R[1..3], tun(n)]));
  );
  print("N = ", N, "; Monsky vs PARI mismatches: ", bad, "; root-number rule failures: ", signbad);
  print("residue  classes  Monsky-axis-pass  Cassels-axis-pass");
  for (r = 1, 7, if (cnt[r], print(r, "  ", cnt[r], "  ", mon[r], "  ", cas[r])));
  my(tm = vecsum(mon), tc = vecsum(cas), tt = vecsum(cnt));
  print("total ", tt, " ", tm, " ", tc, "; ordered pairs ", tt^2, " ", tm^2, " ", tc^2);
  print("rank-two curves n <= 300 (r1 = r2 = 2): ", #rk2, " ", Vec(rk2));
  print("ambiguous n <= 300 with r2 >= 2 [n, ellrank, Tunnell lhs/rhs]: ", Vec(amb));
}
quit;
