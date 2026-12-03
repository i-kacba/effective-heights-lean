\\ Referee check of REPORT.md section 4 on genuine grid data: the 227 archived eight-cube grids
\\ (barrier/programme-a/archive.csv), missing root completed as a real cube root. Own code.
\\ All cell invariants t_ij = x^3/(16D) = 4 (product of the four arm cube values)/D are rational.
\\ Labels (PART4 section 2): u_a = 2 s a - s_2, F_a = (u_a - sqrt D)/(u_a + sqrt D).
\\ At a prime p >= 5 a Galois-stable prime of Q(sqrt D) gives v(F_a) = 0; at a split p (also when
\\ p^2 | D with a square-class cofactor) the two
\\ primes give opposite values, computed in Q_p with a Hensel square root of D.
\\ Checks, at every p >= 5 below 10^6 dividing the data:
\\   G1  |v(F_{P_i}) - v(F_{Q_j})| = v_p(t_ij)^+ for all nine cells (the Cayley half of the identity);
\\   G2  sum_i v(F_{P_i}) = sum_j v(F_{Q_j}) (balance);
\\   G3  counts places where all nine isogenous depths y_ij = (-v_p t)^+/6 + (v_p t)^+/3 are positive,
\\       and, where they are all equal, the pole-slot pattern (all nine / one axis / corner + block).
\\ Run from the repository root:  nice -n 19 gp -fq reviews/rank2-uniform/grid_labels.gp < /dev/null

default(parisizemax, 10^9);
readcsv(f) = my(L = readstr(f)); vector(#L, k, my(v = eval(Str("[", L[k], "]"))); v[2..10]);
BOARDS = readcsv("barrier/programme-a/archive.csv");
esym(v) = [v[1]+v[2]+v[3], v[1]*v[2]+v[1]*v[3]+v[2]*v[3], v[1]*v[2]*v[3]];
sp(n) = my(F = factor(n, 10^6)[,1]~); select(q -> q > 4 && q < 10^6, F);

pattern(z) =
{
  my(c = [k | k <- [0..8], z[k+1]], rows, cols);
  if(#c == 9, return("all"));
  if(#c == 3, rows = Set(apply(k -> k\3, c)); cols = Set(apply(k -> k%3, c));
    if(#rows == 1 || #cols == 1, return("axis")));
  if(#c == 5, for(k = 0, 8, my(i = k\3, j = k%3, blk = [3*r+s | r <- [0..2]; s <- [0..2], r != i && s != j]);
    if(Set(c) == Set(concat(blk, [k])), return("corner+block"))));
  Str("OTHER", c);
}

{
  my(g1 = 0, g1f = 0, g2f = 0, split = 0, allpos = 0, allpos11 = 0, equal = Map(), nb = 0);
  for(n = 1, #BOARDS,
    my(g = BOARDS[n], M, P, Q, e, f, s, s2, D, t, lab, u, primes);
    M = vector(9, k, if(g[k] > 0, g[k]^3, -g[k]));
    P = vector(3, i, M[3*(i-1)+1]); Q = vector(3, j, M[1] - M[j]);
    for(i = 1, 3, for(j = 1, 3, if(M[3*(i-1)+j] != P[i] - Q[j], error("not additive ", n))));
    e = esym(P); f = esym(Q); s = e[1] - f[1]; s2 = e[2] - f[2];
    D = s2^2 - 4*s*(e[3] - f[3]);
    if(issquare(D), error("square D ", n));
    t = vector(9, k, my(i = (k-1)\3, j = (k-1)%3,
          arms = [3*i + c + 1 | c <- [0..2], c != j], arms2 = [3*r + j + 1 | r <- [0..2], r != i]);
          4*M[arms[1]]*M[arms[2]]*M[arms2[1]]*M[arms2[2]]/D);
    lab = concat(P, Q); u = vector(6, a, 2*s*lab[a] - s2);
    primes = Set(); for(k = 1, 9, primes = setunion(primes, setunion(sp(numerator(t[k])), sp(denominator(t[k])))));
    for(a = 1, 6, primes = setunion(primes, sp(u[a]^2 - D)));
    nb++;
    foreach(primes, p,
      my(vF = vector(6), y);
      my(vd = valuation(D, p), D0 = D/p^vd);
      if(vd % 2 == 0 && kronecker(D0, p) == 1,
        split++;
        my(r = p^(vd/2)*sqrt(D0 + O(p^300)));
        vF = vector(6, a, valuation(u[a] - r, p) - valuation(u[a] + r, p)));
      for(i = 1, 3, for(j = 1, 3, g1++;
        if(abs(vF[i] - vF[3+j]) != max(0, valuation(t[3*(i-1)+j], p)), g1f++;
          printf("G1 FAIL board %d p %d cell %d%d\n", n, p, i, j))));
      if(vF[1] + vF[2] + vF[3] != vF[4] + vF[5] + vF[6], g2f++);
      y = vector(9, k, max(0, -valuation(t[k], p))/6 + max(0, valuation(t[k], p))/3);
      if(vecmin(y) > 0, allpos++; if(p >= 11, allpos11++);
        if(vecmin(y) == vecmax(y),
          my(z = vector(9, k, valuation(t[k], p) < 0), key = pattern(z));
          mapput(equal, key, if(mapisdefined(equal, key), mapget(equal, key), 0) + 1)))));
  printf("boards %d; G1 label checks %d, failures %d; G2 balance failures %d; split primes %d\n",
         nb, g1, g1f, g2f, split);
  printf("G3 places with all nine isogenous depths positive: %d (of which p >= 11: %d); equal-profile patterns: %s\n",
         allpos, allpos11, Mat(equal));
}
