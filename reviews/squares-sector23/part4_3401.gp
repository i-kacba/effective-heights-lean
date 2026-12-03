\\ Review of squares/sector23/PART4.md, claim (i): strict residue witnesses for q = 3401 at every odd
\\ prime up to LIMIT (environment variable PART4_LIMIT, default 10000): a disc at which the three raw
\\ values and, at split primes, the six unit quotients are NONZERO squares.
\\ Search order as in the report: d = 0, the reverse boundary, generic d = 2, 3, ...
\\ Run from the repository root:  gp -fq reviews/squares-sector23/part4_3401.gp < /dev/null
read("reviews/squares-sector23/part4_lib.gp");
\\ lazy version of witness(): generic discs are prepared one at a time
lazywitness(q, p) =
{
  my(o = Mod(1, p), tt = polrootsmod('x^2 - 2, p), rev = (#tt > 0) || (p % 4 == 1));
  if (pairpass(o, o*q, dl(q), tt, 1), return(0));
  if (rev && pairpass(o*q, o, 1, tt, 1), return(if (#tt, 1, "oo")));
  for (d = 2, (p - 1)\2,
    if (kronecker(1 + d, p) == 1 && kronecker(1 - d, p) == 1,
      my(pr = pairs(q, discdata(d, p), d), good = 1);
      for (k = 1, 3, if (!pairpass(pr[k][1], pr[k][2], dl(q), tt, 1), good = 0; break));
      if (good, return(d))));
  -1;
}
{
my(q = 3401, lim = if (getenv("PART4_LIMIT"), eval(getenv("PART4_LIMIT")), 10000), n0 = 0, n1 = 0, noo = 0, ng = 0, np = 0, fail = List(), D0 = 2*q^2 - 1);
print("   2 q^2 - 1 = ", D0, " = ", factor(D0)~, ", square: ", issquare(D0));
forprime (p = 3, lim,
  my(w = lazywitness(q, p));
  np++;
  if (w === -1, listput(fail, p), if (w === 0, n0++, if (w === 1, n1++, if (w === "oo", noo++, ng++))));
  if (D0 % p == 0, print("   p = ", p, " divides 2q^2 - 1: witness d = ", w)));
my(w2 = lazywitness(q, 64439));
print("   p = 64439 (the other prime factor): witness d = ", w2);
print("   odd primes up to ", lim, ": ", np, "; witness at d = 0: ", n0, ", at d = 1: ", n1, ", at infinity: ", noo, ", generic: ", ng, "; no strict witness: ", Vec(fail));
print(if (#fail == 0 && !(w2 === -1), "ALL PASS", "FAILURES"));
}
