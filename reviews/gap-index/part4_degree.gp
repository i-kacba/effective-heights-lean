\\ Referee checks of PART4 section 2 (degree of a strip and height loss), no code shared with the author.
\\ 1. Degree of the projective strip map on the ratio line, computed symbolically, against formula (2)
\\    D = i^2+j^2+k^2 - gcd(i,j)^2 - gcd(i,k)^2 - gcd(j,k)^2 + 1, for every primitive triple with max <= 6.
\\ 2. Exact test of H(strip) * C >= B^D on every coprime ratio A/B, |A| < B <= 200, for the four low
\\    words and the author's constants C (the inequality the degree sieve relies on).
\\ Run:  nice -n 19 gp -q part4_degree.gp < /dev/null > part4_degree.out

default(realprecision, 38);
default(parisizemax, 2^30);

wadd(P, Q) =
{
  if (#P == 1, return(Q)); if (#Q == 1, return(P));
  my(l);
  if (P[1] == Q[1], if (P[2] == -Q[2], return([0])); l = 3*P[1]^2/(2*P[2]), l = (Q[2]-P[2])/(Q[1]-P[1]));
  my(x = l^2 - P[1] - Q[1]); [x, l*(P[1]-x) - P[2]];
}
wmul(P, n) = { my(R = [0], S = P); while (n, if (n % 2, R = wadd(R, S)); n \= 2; if (n, S = wadd(S, S))); R; }
reads(a, b, word) =
{
  my(D = b^3 - a^3, G = [12*D/(b-a), 36*D*(b+a)/(b-a)]);
  concat(vector(#word, i, my(Q = wmul(G, word[i])); [(Q[2]-36*D)/(6*Q[1]), (Q[2]+36*D)/(6*Q[1])]));
}

\\ ---- 1. symbolic degree
stripdeg(word) =
{
  my(r = reads('t, 1, word), L = lcm(apply(denominator, r)), p = apply(f -> simplify(f*L), r), g = 0);
  for (i = 1, #p, g = gcd(g, p[i]));
  vecmax(apply(f -> poldegree(simplify(f/g), 't), p));
}
formula(w) = { my([i,j,k] = w); i^2+j^2+k^2 - gcd(i,j)^2 - gcd(i,k)^2 - gcd(j,k)^2 + 1; }
{
  my(bad = 0, cnt = 0);
  forvec(w = [[1,6],[1,6],[1,6]], if (gcd(w) != 1, next); cnt++;
    my(d = stripdeg(w));
    if (d != formula(w), bad++; print("   mismatch ", w, " symbolic ", d, " formula ", formula(w))), 2);
  printf("1. degree formula (2) against symbolic strip degree: %d primitive triples with max <= 6, mismatches %d\n", cnt, bad);
  print("   low words: ", vector(4, i, my(w = [[1,2,3],[1,2,4],[1,3,4],[2,3,4]][i]); [w, stripdeg(w)]));
}

\\ ---- 2. height loss
{
  my(words = [[1,2,3],[1,2,4],[1,3,4],[2,3,4]], Cs = [522, 96843, 75059638, 115456965], Ds = [12,16,24,24]);
  for (i = 1, 4,
    my(worst = oo, wB = 0, wA = 0, n = 0);
    for (b = 2, 200, for (a = 1-b, b-1,
      if (a == 0 || gcd(a, b) != 1, next); n++;
      my(v = reads(a, b, words[i]), den = lcm(apply(denominator, v)), H);
      v = v * den; v = v / gcd(v); H = vecmax(apply(abs, v));
      if (H * Cs[i] < b^Ds[i], error(Str("height loss bound fails for ", words[i], " at ", a, "/", b)));
      my(r = log(H * Cs[i]) - Ds[i]*log(b)); if (r < worst, worst = r; wA = a; wB = b)));
    printf("2. word %s: H*C >= B^%d on all %d ratios with B <= 200; tightest at %d/%d with log(H*C/B^D) = %.3f\n",
           words[i], Ds[i], n, wA, wB, worst));
}
