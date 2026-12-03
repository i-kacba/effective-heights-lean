\\ Referee's own bounded-coefficient relation test for the perpendicular pairs (no code shared with the
\\ author): for each strip of part4_independent_strips27.txt and each column pair, search all
\\ [a]P = [b]Q with 1 <= a <= N_Z, 1 <= |b| <= N_Z, a != |b|, gcd(a,b) = 1, by matching the multiples
\\ in PARI's group E(F_p) at three large primes p not dividing 6g, then checking survivors over Q.
\\ This is exactly the necessary condition for a rank-one perpendicular packet (Part 3, (3)).
\\ Run:  nice -n 19 gp -q part4_relations.gp < /dev/null > part4_relations.out

default(parisizemax, 2^30);
NZ = 25;    \\ N_Z at 10^27

\\ returns [number of modular survivors, list of exact relations]
matches(g, P, Q) =
{
  my(cand = List(), first = 1, p = 10^9, exact = List());
  for (r = 1, 3,
    p = nextprime(p + 1); while ((6*g) % p == 0, p = nextprime(p + 1));
    my(Ep = ellinit([0, -432*g^2], p), mP = vector(NZ, a, ellmul(Ep, P, a)), mQ = vector(NZ, b, ellmul(Ep, Q, b)));
    if (first,
      for (a = 1, NZ, for (b = 1, NZ, if (a != b && gcd(a, b) == 1,
        if (mP[a] == mQ[b], listput(cand, [a, b]));
        if (mP[a] == ellneg(Ep, mQ[b]), listput(cand, [a, -b])))));
      first = 0,
      cand = List(select(c -> mP[c[1]] == if (c[2] > 0, mQ[c[2]], ellneg(Ep, mQ[-c[2]])), Vec(cand)))));
  if (#cand,
    my(E = ellinit([0, -432*g^2]));
    for (i = 1, #cand, if (ellmul(E, P, cand[i][1]) == ellmul(E, Q, cand[i][2]), listput(exact, cand[i]))));
  [#cand, Vec(exact)];
}

{
  \\ control: on class 7, P = (84,756) and Q = -3P must be found with (a,b) = (3,-1)
  my(E = ellinit([0, -432*49]), P = [84, 756], Q = ellmul(E, P, -3));
  print("control (P, -3P) on class 7: ", matches(7, P, Q));
  \\ control with both points non-generators: Q1 = 2P, Q2 = -5P must give (5,-2)
  print("control (2P, -5P) on class 7: ", matches(7, ellmul(E, P, 2), ellmul(E, P, -5)));
}

L = apply(s -> eval(s), readstr("part4_independent_strips27.txt"));
{
  my(tests = 0, survivors = 0, exact = 0, T = getabstime());
  for (t = 1, #L, my(s = L[t]);
    forvec(jk = [[1,3],[1,3]], my(j = jk[1], k = jk[2], g = s[k]^3 - s[j]^3);
      my(P = [12*g/(s[k]-s[j]), 36*g*(s[k]+s[j])/(s[k]-s[j])]);
      my(Q = [12*g/(s[k+3]-s[j+3]), 36*g*(s[k+3]+s[j+3])/(s[k+3]-s[j+3])]);
      my(r = matches(g, P, Q));
      survivors += r[1]; exact += #r[2]; tests++, 2));
  printf("relation test at 10^27: %d strips, %d perpendicular pairs, %d modular survivors, %d exact relations (%d ms)\n",
         #L, tests, survivors, exact, getabstime() - T);
}
quit;
