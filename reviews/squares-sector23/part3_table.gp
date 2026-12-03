\\ Review of squares/sector23/PART3.md, claim (iv): first obstructing place of every two-support
\\ profile, by the referee's own implementation (group law, polynomial square roots).
\\ Usage, from the repository root: the environment variable PART3_IN names a file with one
\\ profile "[l,m,r]" per line, PART3_OUT the file to write, one line per profile:
\\   l m r first_middle first_three raw_middle raw_three
\\ first_* = first obstructing place (0 = passes at every prime 5..307, 2 = fails the dyadic test);
\\ raw_* = 1 if at that place already the three rational squares fail, without any unit test.
read("reviews/squares-sector23/part3_lib.gp");
default(parisizemax, 2000000000);
LIMIT = 307;
\\ signed roots modulo the current prime, cached per index
CACHE = vector(80);
getroots(k, p) = if (CACHE[k] === 0, CACHE[k] = signedroots(k, Mod(1, p))); CACHE[k];
{
my(rows = readvec(getenv("PART3_IN")), out = getenv("PART3_OUT"), n = #rows, st = vector(n));
\\ st[i] = [kind, a, b, c, first3, firstmid, raw3, rawmid]; first = 0 while alive
for (i = 1, n,
  my(l = rows[i][1], m = rows[i][2], r = rows[i][3], kind, a, b, dy);
  if (m, if (l, error("expected (0,m,r)")); kind = 1; a = r; b = m, kind = 0; a = l; b = r);
  \\ adjacent (0,m,r): m P_0 = +- r P_+, so P_0 = [r]R and P_+ = [m]R: central multiple a = r, outer b = m.
  \\ outer (l,0,r): l P_- = +- r P_+, so the marks are [r]R and [l]R; the test is symmetric in (a,b).
  if (gcd(a, b) != 1 || a % 2 == 0 || b % 2 == 0, error("not coprime odd"));
  dy = dyadic(a, b, kind);
  st[i] = if (dy == 0, [kind, a, b, 0, 2, 2, 0, 0], [kind, a, b, dy[2], 0, 0, 0, 0]));
forprime (p = 5, LIMIT,
  CACHE = vector(80);
  for (i = 1, n,
    my(s = st[i], res);
    if (s[5] && s[6], next);
    res = discs(s[2], s[3], s[1], s[4], p, getroots(s[2], p), getroots(s[3], p));
    if (!s[5] && #res[1] == 0, s[5] = p; s[7] = (#res[3] == 0));
    if (!s[6] && #res[2] == 0, s[6] = p; s[8] = (#res[3] == 0));
    st[i] = s));
for (i = 1, n, write(out, rows[i][1], " ", rows[i][2], " ", rows[i][3], " ", st[i][6], " ", st[i][5], " ", st[i][8], " ", st[i][7]));
}
