\\ Referee remark on claim (iii): at a good prime p (p odd, p not dividing D), a common prime of the
\\ two odd division denominators of (2,a,b) forces P_0, P_+ to reduce to torsion of orders a, b; the
\\ relation then forces P_- to reduce to 2-torsion.  The normalised abscissae of these torsion
\\ points are in progression modulo p, so p divides
\\     Res_x( psi_a(x), psi_b(2x - e) ),   e in {0, 1, -1},
\\ (the normalised abscissae X = x/D do not depend on the quadratic twist).  If these resultants are
\\ nonzero, such primes form an explicit finite set.
default(parisize, "64M");
default(nbthreads, 1);
E1 = ellinit([0,0,0,-1,0]);
{
foreach([[3,5],[5,3]], ab,
  my(a = ab[1], b = ab[2], A = elldivpol(E1, a), B = elldivpol(E1, b), all = []);
  foreach([0, 1, -1], e,
    my(r = polresultant(A, subst(B, x, 2*x - e)));
    if(r == 0, print("  (2,", a, ",", b, ") e = ", e, ": resultant ZERO (exact torsion progression in characteristic 0)"); next);
    my(f = factor(r)[,1]~);
    all = setunion(all, Set(f));
    print("  (2,", a, ",", b, ") e = ", e, ": nonzero resultant, ", #f, " prime factors: ", f));
  print("(2,", a, ",", b, "): all prime factors ", all);
  print("   contains 7321: ", setsearch(all, 7321) > 0, ", contains 521041: ", setsearch(all, 521041) > 0));
}
quit
