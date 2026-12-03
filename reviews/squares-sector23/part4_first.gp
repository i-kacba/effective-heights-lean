\\ Review of squares/sector23/PART4.md, claim (i): first obstructing prime of every odd q <= QMAX
\\ (default 3401) among the odd primes below PMAX (default 5000), all admissible discs at each prime.
\\ Writes "q p" (p = 0: no obstruction) to the file named by PART4_SIEVE.
\\ Run from the repository root:  PART4_SIEVE=... gp -fq reviews/squares-sector23/part4_first.gp < /dev/null
read("reviews/squares-sector23/part4_lib.gp");
{
my(out = getenv("PART4_SIEVE"), qmax = if (getenv("PART4_QMAX"), eval(getenv("PART4_QMAX")), 3401),
   pmax = if (getenv("PART4_PMAX"), eval(getenv("PART4_PMAX")), 5000), live, first, kept, surv, pell = List(), hist = Map(), c);
live = vector((qmax - 1)\2, k, 2*k + 1);
first = Map();
forprime (p = 3, pmax,
  my(P = placedata(p));
  kept = List();
  for (i = 1, #live, if (witness(live[i], P, 0) === -1, mapput(first, live[i], p), listput(kept, live[i])));
  live = Vec(kept);
  if (p == 7 || p == 31 || p == 151 || p == 499 || p == 997 || p == 1999 || p == 4999, print("   after the primes up to ", p, ": ", #live, " indices left")));
forstep (q = 3, qmax, 2, my(p = 0); mapisdefined(first, q, &p); write(out, q, " ", p));
forstep (q = 1, qmax, 2, if (issquare(2*q^2 - 1), listput(pell, q)));
print("   odd q from 3 to ", qmax, ", odd primes below ", pmax, ": no obstruction for ", live);
print("   Pell indices in the range: ", Vec(pell));
surv = select(q -> !issquare(2*q^2 - 1), live);
print("   non-Pell indices without obstruction: ", surv);
print("   largest first obstruction: ", vecmax(apply(q -> mapget(first, q), Vec(first))));
\\ the claim of PART4 concerns qmax = 3401; for another range the list above is the result
print(if (qmax != 3401, "DONE", if (surv == [3401], "ALL PASS", "DIFFERENT FROM THE CLAIM")));
}
