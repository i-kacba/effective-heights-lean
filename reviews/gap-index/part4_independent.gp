\\ Referee's independent enumeration for stage0/gap-index/PART4.md (no code shared with the author).
\\ For a height Z it lists every primitive positive two-row strip (three positive reads on one gap
\\ twist, nine... six distinct roots, largest root <= Z) whose three reads are multiples [k]G of one
\\ point G with gcd(k) = 1 and max|k| >= 3, i.e. every rank-one gap packet that can occur in a
\\ primitive positive board of height <= Z.  Bounds used (refereed Part 3, (1)-(4)):
\\   N <= N_Z with (4/3)^(N^2) <= 3 Z^3,   H(G)^(3N^2) <= 6^(N^2) * 3 Z^3   (no doubled-height filter).
\\ Arithmetic: short Weierstrass model Y^2 = X^3 - 432 D^2, D = b^3 - a^3, G = (12D/(b-a), 36D(b+a)/(b-a)),
\\ hand-written chord-tangent law over Q.  A point (X,Y) is a positive read iff X > 0 and Y > 36D.
\\ Then, for each strip and each of its three column pairs, the two known perpendicular reads are tested
\\ for linear dependence by the Neron-Tate Gram determinant (any coefficients, no cap).
\\ Run:  nice -n 19 gp -q part4_independent.gp < /dev/null > part4_independent.out

default(realprecision, 38);
default(parisizemax, 2^30);

wadd(P, Q, c) =
{
  if (#P == 1, return(Q)); if (#Q == 1, return(P));
  my(l);
  if (P[1] == Q[1],
    if (P[2] == -Q[2], return([0]));
    l = 3*P[1]^2 / (2*P[2]),
    l = (Q[2]-P[2]) / (Q[1]-P[1]));
  my(x = l^2 - P[1] - Q[1]);
  [x, l*(P[1]-x) - P[2]];
}

nz(Z) = { my(n = 0); while ((4/3)^((n+1)^2) <= 3*Z^3, n++); n; }

strips(Z, minN) =
{
  my(NZ = nz(Z), HB = vector(NZ, N, sqrtnint(6^(N^2) * 3 * Z^3, 3*N^2)), out = Map(), ratios = 0);
  for (b = 1, HB[minN],
    my(Nmax = 0);
    for (N = minN, NZ, if (b <= HB[N], Nmax = N));
    for (a = 1-b, b-1,
      if (a == 0 || gcd(a, b) != 1, next);
      ratios++;
      my(D = b^3 - a^3, c = -432*D^2, G = [12*D/(b-a), 36*D*(b+a)/(b-a)], Q = [0], pos = List());
      for (n = 1, Nmax,
        Q = wadd(Q, G, c);
        if (#Q == 1 || Q[1] <= 0, next);
        my(Y = if (Q[2] > 36*D, Q[2], if (-Q[2] > 36*D, -Q[2], 0)));
        if (Y, listput(pos, [n, [(Y-36*D)/(6*Q[1]), (Y+36*D)/(6*Q[1])]])));
      for (i = 1, #pos, for (j = i+1, #pos, for (k = j+1, #pos,
        if (pos[k][1] < minN || gcd([pos[i][1], pos[j][1], pos[k][1]]) != 1, next);
        my(R = [pos[i][2], pos[j][2], pos[k][2]], v, den, cont, s);
        v = concat(R);
        den = lcm(apply(denominator, v));
        v = v * den; cont = gcd(v); v = v / cont;
        if (vecmax(v) > Z || #Set(v) != 6, next);
        s = vecsort([[v[1], v[2]], [v[3], v[4]], [v[5], v[6]]], 1);
        mapput(out, [s[1][1], s[2][1], s[3][1], s[1][2], s[2][2], s[3][2]], [pos[i][1], pos[j][1], pos[k][1], b, a]))))));
  [out, ratios, NZ, HB[minN]];
}

perp(L) =
{
  my(worst = oo, tests = 0);
  for (t = 1, #L, my(s = L[t]);
    forvec(jk = [[1, 3], [1, 3]], my(j = jk[1], k = jk[2]);
      my(g = s[k]^3 - s[j]^3);
      if (s[k+3]^3 - s[j+3]^3 != g, error("strip not on one gap"));
      \\ factor the two algebraic factors of g separately so that PARI's global reduction is fast
      addprimes(concat(factor(s[k]-s[j])[,1]~, factor(s[k]^2+s[k]*s[j]+s[j]^2)[,1]~));
      my(E = ellinit([0, -432*g^2]));
      my(P = [12*g/(s[k]-s[j]), 36*g*(s[k]+s[j])/(s[k]-s[j])]);
      my(Q = [12*g/(s[k+3]-s[j+3]), 36*g*(s[k+3]+s[j+3])/(s[k+3]-s[j+3])]);
      my(hP = ellheight(E, P), hQ = ellheight(E, Q), hPQ = ellheight(E, P, Q));
      worst = min(worst, (hP*hQ - hPQ^2) / (hP*hQ)); tests++, 2));
  [tests, worst];
}

{
  \\ detector control: a genuinely dependent pair (P, -3P) on class 7 gives determinant ~ 0
  my(E = ellinit([0, -432*49]), P = [84, 756], Q = ellmul(E, P, -3));
  my(hP = ellheight(E, P), hQ = ellheight(E, Q), hPQ = ellheight(E, P, Q));
  printf("control: relative Gram determinant of (P,-3P) on class 7 = %.3e\n", (hP*hQ - hPQ^2)/(hP*hQ));
}

run(Z, minN, file) =
{
  my(T = getabstime(), r = strips(Z, minN), K = Vec(r[1]), V = vector(#K, i, mapget(r[1], K[i])));
  printf("Z = %s, min index %d: N_Z = %d, ratio bound %d, ratios %d, primitive rank-one strips %d (%d ms)\n",
         Z, minN, r[3], r[4], r[2], #K, getabstime() - T);
  for (i = 1, #K, write(file, Str(K[i])));
  my(p = perp(K));
  printf("   perpendicular pairs tested %d, smallest relative Gram determinant %.4f\n", p[1], p[2]);
  [K, V];
}

\\ Control range: contains the class-7 strip of the word (1,-3,5) (largest root about 3.4e6).
c7 = run(10^7, 3, "part4_independent_strips7.txt");
{
  my(K = c7[1], V = c7[2]);
  for (i = 1, #K, printf("   strip %s: indices %s from ratio %d/%d\n", K[i], V[i][1..3], V[i][5], V[i][4]));
}
\\ Main range of the author's perpendicular-pair statement.
big = run(10^27, 3, "part4_independent_strips27.txt");
quit;
