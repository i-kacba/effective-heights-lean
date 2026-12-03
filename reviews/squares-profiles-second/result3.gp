\\ Second referee, result 3: the table modulo 28 for the profiles (0,q,1).
\\ For every odd q in [3, QMAX] the three-column test at 7 is run from the definitions
\\ (division polynomials modulo 7, polynomial square roots, both embeddings sqrt2 = 3, -3)
\\ and compared with the residue class of q modulo 28.
read("descent.gp");
QMAX = 141;
p = 7;
needed = concat([1], select(q -> q % 2, [3..QMAX]));
VAL = values_mod_p(p, needed);
print("admissible discs d mod 7 (index p+1 = infinity): ", apply(k -> if(k == p+1, "oo", k-1), admissible(p)));
excluded = Set([3, 7, 9, 11, 17, 19, 21, 25]);
tab = Map(); bad = 0; cnt = 0;
{forstep(q = 3, QMAX, 2,
  my(c = [0, q, 1], D = decode(c), dl = dyadic_adj(D[4], D[5]), sv3, sv2, sv1, cls = q % 28);
  if(#dl != 1, error("dyadic unit not unique for q=", q));
  if(dl[1] != (-1)^((q-1)/2), error("delta differs from (-1)^((q-1)/2) at q=", q));
  sv3 = survivors(p, VAL, D[1], D[2], D[3], dl[1], 3);
  sv2 = survivors(p, VAL, D[1], D[2], D[3], dl[1], 2);
  sv1 = survivors(p, VAL, D[1], D[2], D[3], dl[1], 1);
  cnt++;
  if((#sv3 == 0) != (setsearch(excluded, cls) > 0), bad++; print("MISMATCH at q=", q));
  if(mapisdefined(tab, cls),
    if(mapget(tab, cls) != [sv3, sv2, sv1], bad++; print("class ", cls, " not constant at q=", q)),
    mapput(tab, cls, [sv3, sv2, sv1])));}
print("odd q from 3 to ", QMAX, ": ", cnt, " values, delta = (-1)^((q-1)/2) in every case");
print("q mod 28 | surviving discs d mod 7: three columns | three rational squares, unit in the middle column only | middle column only");
forstep(cls = 1, 27, 2, my(t = mapget(tab, cls)); print("  ", cls, " | ", t[1], " | ", t[2], " | ", t[3]));
print("mismatches with the claimed excluded classes {3,7,9,11,17,19,21,25}, or classes not constant: ", bad);

\\ the closed criterion derived by hand in REVIEW.md, compared on all 14 classes
{my(bad2 = 0); forstep(cls = 1, 27, 2,
  my(q = Mod(cls, 7), dq = (-1)^((cls-1)/2), d0, d1);
  d0 = issq0(2*q^2 - 1) && issq0((1 + 3*q)/(dq*4)) && issq0((1 - 3*q)/(dq*(-2)));
  d1 = issq0(2 - q^2) && issq0((q + 3)/4) && issq0((q - 3)/(-2));
  my(t = mapget(tab, cls)[1], has0 = #select(z -> z == 0, t) > 0, has1 = #select(z -> z == 1, t) > 0, has6 = #select(z -> z == 6, t) > 0);
  if(d0 != has0 || d1 != has1 || d1 != has6, bad2++));
 print("hand criterion (d=0: 2q^2-1, (1+-3q)/(delta(1+-3)); d=+-1: 2-q^2, (q+-3)/(1+-3)) disagrees on ", bad2, " of 14 classes");}

\\ boundary values used in the hand criterion, checked over Z for small n
{my(P = divpols(16), ok = 1);
 forstep(n = 1, 15, 2,
   my(r2 = (n^2-1)/2, dn = (-1)^((n-1)/2), Bd = rev(P[n], r2));
   if(subst(Bd, x, 0) != n || subst(Bd, x, 1) != dn*2^(r2/2), ok = 0);
   if(n > 1, foreach([1, 0, -1], h,
     my(A = rev(apol(P, n, h), r2));
     if(subst(A, x, 0) != 1, ok = 0);
     if(subst(A, x, 1) != if(h == 1, n*dn*2^(r2/2), 2^(r2/2)), ok = 0);
     \\ translation formula for a_{n,h}
     my(k = 3*h^2 - 1, tr = (x - h)^r2 * subst(P[n], x, h + k/(x - h)) / subst(P[n], x, h));
     if(tr != apol(P, n, h), ok = 0);
     \\ reflection d -> -d exchanges the columns h and -h
     if(subst(A, x, -x) != rev(apol(P, n, -h), r2), ok = 0))));
 print("over Z, n <= 15: B_n(0)=n, B_n(1)=delta_n 2^r, A_{n,h}(0)=1, A_{n,1}(1)=n delta_n 2^r, A_{n,0}(1)=A_{n,-1}(1)=2^r, translation formula, reflection: ", ok);}
quit;
