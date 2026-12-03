\\ Review of squares/sector23/PART6.md, optional: strict residue witnesses for q = 6161 and 8399 (and
\\ 3401 as a control) at every odd prime up to LIMIT (environment variable PART6_LIMIT, default 200000):
\\ a disc where the three raw values and, at split primes, the six unit quotients are NONZERO squares.
\\ This is the step that PART6 records as the first one on resumption, done with the referee's
\\ pointwise method of the part 4 review (part4_lib.gp).
\\ Run from the repository root:  gp -fq reviews/squares-sector23/part6_strict.gp < /dev/null
read("reviews/squares-sector23/part4_lib.gp");
strictwitness(q, p) =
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
my(lim = if (getenv("PART6_LIMIT"), eval(getenv("PART6_LIMIT")), 200000), allok = 1);
foreach ([6161, 8399, 3401], q, my(np = 0, fail = List(), n0 = 0, nr = 0, ng = 0, extra);
  forprime (p = 3, lim, my(w = strictwitness(q, p));
    np++;
    if (w === -1, listput(fail, p), if (w === 0, n0++, if (w === 1 || w === "oo", nr++, ng++))));
  \\ the prime factors of 2q^2 - 1 and q^2 - 2 above the limit
  extra = select(p -> p > lim, concat(factor(2*q^2 - 1)[, 1]~, factor(q^2 - 2)[, 1]~));
  for (i = 1, #extra, if (strictwitness(q, extra[i]) === -1, listput(fail, extra[i])));
  if (#fail, allok = 0);
  print("   q = ", q, ": odd primes up to ", lim, ": ", np, "; strict witness at d = 0: ", n0, ", reverse boundary: ", nr, ", generic: ", ng,
        "; also at ", extra, "; primes without a strict witness: ", Vec(fail)));
print(if (allok, "ALL PASS", "SOME PRIMES WITHOUT A STRICT WITNESS"));
}
