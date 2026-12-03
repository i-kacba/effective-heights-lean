\\ Referee's independent check of PART6 (per-class height floors and saturation) on a sample.
\\ For each class d (k = 16d): enumerate x = a/b^2 with gcd(a,b) = 1, b^6 <= 2048, |a|^3 <= |k| 2048,
\\ a^3 + k b^6 a square and H(t) <= 2048 (t = x^3/k); also an enlarged box (b <= 6, |a| <= 2A+10,
\\ H(t) <= 8192) as a robustness check. Floor = min(1/2, PARI hhat of the nontorsion points found).
\\ Then the index bound floor(sqrt(gamma_r^r det(Gram)/mu^r)) with PARI heights, and saturation of the
\\ supplied basis to max(author bound, own bound) + 1, which must leave the regulator unchanged.
\\ Output: [d, rank, #x in box, #nontorsion, own floor, author floor, extra points in enlarged box with
\\ hhat <= 1/2, own index bound, author index bound, saturation unchanged]
default(nbthreads, 1);
default(parisizemax, 400000000);
read("part6_sample.gp");
gam = [1, 4/3, 2, 4];
pt(x, k) = my(c = x^3 + k); [x, sqrtint(numerator(c))/sqrtint(denominator(c))];
enum(k, bmax, amax, hmax) =
{
  my(L = List());
  for (b = 1, bmax, for (a = -amax, amax,
    if (gcd(a, b) != 1, next);
    my(c = a^3 + k*b^6);
    if (c < 0 || !issquare(c), next);
    my(t = a^3/(k*b^6));
    if (max(abs(numerator(t)), denominator(t)) <= hmax, listput(L, a/b^2))));
  Set(Vec(L));
}
{
  my(bad = 0);
  foreach (SAMPLE, row,
    my(d = row[1], B = row[2], af = row[3], ai = row[4], k = 16*d, E = ellinit([0,0,0,0,k]), T, tx, A, X, X2, H, mu, extra, r, det, ib, sat);
    T = elltors(E); tx = Set(apply(P -> P[1], select(P -> #P == 2, vector(T[1] - 1, i, ellmul(E, T[3][1], i)))));
    if (T[1] == 1, tx = []);
    A = sqrtnint(abs(k)*2048, 3);
    X = enum(k, sqrtnint(2048, 6), A, 2048);
    H = [ellheight(E, pt(x, k))/2 | x <- setminus(X, tx)];
    mu = if (#H, min(1/2, vecmin(H)), 1/2);
    X2 = enum(k, 6, 2*A + 10, 8192);
    extra = #[x | x <- setminus(setminus(X2, X), tx), ellheight(E, pt(x, k))/2 <= 1/2];
    r = #B; det = matdet(ellheightmatrix(E, B)/2);
    ib = floor(sqrt(1.000001*gam[r]*det/mu^r));
    sat = abs(matdet(ellheightmatrix(E, ellsaturation(E, B, max(ib, ai) + 1)))/matdet(ellheightmatrix(E, B)) - 1) < 1e-20;
    if (extra || !sat || af > mu || mu - af > 0.02 || ib > ai, bad++);
    print([d, r, #X, #H, Str(mu*1.), Str(af*1.), extra, ib, ai, sat]));
  print("classes with a failed check: ", bad);
}
quit;
