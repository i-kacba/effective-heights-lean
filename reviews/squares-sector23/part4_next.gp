\\ Review of squares/sector23/PART4.md, optional: the odd indices up to 9999 that have no obstruction
\\ below 5000 (list from part4_first.gp with PART4_QMAX=9999), tested at the odd primes up to LIMIT
\\ (environment variable PART4_LIMIT, default 200000). A prime obstructs q when no admissible disc
\\ passes, zero residues allowed.
\\ Run from the repository root:  gp -fq reviews/squares-sector23/part4_next.gp < /dev/null
read("reviews/squares-sector23/part4_lib.gp");
haswitness(q, p) =
{
  my(o = Mod(1, p), tt = polrootsmod('x^2 - 2, p), rev = (#tt > 0) || (p % 4 == 1));
  if (pairpass(o, o*q, dl(q), tt, 0), return(1));
  if (rev && pairpass(o*q, o, 1, tt, 0), return(1));
  for (d = 2, (p - 1)\2,
    if (kronecker(1 + d, p) == 1 && kronecker(1 - d, p) == 1,
      my(pr = pairs(q, discdata(d, p), d), good = 1);
      for (k = 1, 3, if (!pairpass(pr[k][1], pr[k][2], dl(q), tt, 0), good = 0; break));
      if (good, return(1))));
  0;
}
{
my(lim = if (getenv("PART4_LIMIT"), eval(getenv("PART4_LIMIT")), 200000), L = [3449, 6161, 6799, 8399, 9281, 9889, 5741, 3401]);
for (i = 1, #L, my(q = L[i], first = 0, D0 = 2*q^2 - 1);
  forprime (p = 3, lim, if (!haswitness(q, p), first = p; break));
  print("   q = ", q, if (issquare(D0), " (Pell)", ""), ", 2q^2 - 1 = ", factor(D0)~, ": ",
        if (first, Str("first obstructing prime ", first), Str("no obstruction at the odd primes up to ", lim))));
}
print("DONE");
