\\ Referee's independent rank/torsion replay for y^2 = x^3 + 16d, all signed sixth-power-free
\\ 0 < |d| <= 1000 (PART3).  Independent of the author's driver: fresh ellinit/ellrank (no
\\ ellrankinit state, different random seed, effort 1), certification of the class groups of
\\ every field in the 2-descent algebra Q[x]/(x^3 + 16d) by bnfinit + bnfcertify, torsion by
\\ elltors, root number by ellrootno, and the parity check r = (1-w)/2 mod 2 when r1 = r2.
\\ For r1 < r2 it also prints a 120-digit value of L(E,1) (lfun) as an independent check.
\\ Output: one line per class [d, w, r1, r2, s, torsion order, all fields certified, L(E,1) or 0].
default(nbthreads, 1);
default(parisizemax, 400000000);
setrand(20261203);
sixfree(m) = m == 1 || vecmax(factor(m)[,2]) < 6;
certified(k) =
{
  my(f = factor(x^3 + k)[,1], ok = 1);
  for (i = 1, #f, if (poldegree(f[i]) > 1, ok = ok && (bnfcertify(bnfinit(f[i], 1)) == 1)));
  ok;
}
{
  my(bad = 0, cnt = 0);
  for (m = 1, 1000, if (!sixfree(m), next);
    forstep (s = -1, 1, 2,
      my(d = s*m, k = 16*d, E = ellinit([0, 0, 0, 0, k]), R = ellrank(E, 1), w = ellrootno(E), L = 0);
      cnt++;
      if (R[1] == R[2] && (R[1] % 2) != (1 - w)/2, bad++);
      if (R[1] != R[2], localprec(120); L = lfun(E, 1));
      print([d, w, R[1], R[2], R[3], elltors(E)[1], certified(k), L])));
  print("classes ", cnt, ", parity failures ", bad);
}
quit;
