\\ Referee check for squares/effective/PART3.md, section 3: the ten division covers Y_a.
\\ PARI/GP 2.17.  Run:  nice -n 19 gp -q -f reviews/squares-22/part3_covers.gp < /dev/null
\\
\\ Claim: for every non-zero a in (Z/3)^3 the cover  Y_a = {(u, R) : 3R = sum a_i P_i(u)}  of the root chart is
\\ geometrically irreducible, i.e. the Kummer class of A_a = sum a_i P_i in E(F)/3E(F) has full image E[3].
\\
\\ Numerical counterpart over a finite field F_p with E[3] inside E(F_p), E: Y^2 = X^3 - X.  For a point
\\ (delta, s) of the chart with d = delta^2 and all eight cells 1 + i s + j d non-zero squares, the normalised
\\ marks (X_i, Y_i) = ((1 + i s)/d, +-sqrt(.)/(d delta)) lie on E(F_p).  Their classes in E(F_p)/3E(F_p) = (Z/3)^2
\\ are read off with the reduced Tate pairing against a basis of E[3].  All eight sign patterns of the three
\\ marks are counted (they are the points of the root surface above (delta, s), up to signs that do not matter).
\\ If Y_a is geometrically irreducible with group E[3], the class of A_a is equidistributed over the nine
\\ classes up to an error O(p^(-1/2)) with a constant depending on the cover (Chebotarev for function fields);
\\ if Y_a were reducible the class would be confined to a proper subgroup or coset: at most three classes.
\\ The stronger statement that the three classes are jointly equidistributed over (Z/3)^6 is tabulated too.

default(parisizemax, 1000000000);
setrand(20261205);

findprime(lo) = {
  my(E, g);
  forprime(p = lo, lo + 20000,
    if(p % 3 != 1, next);
    E = ellinit([-1, 0], p);
    g = ellgroup(E);
    if(#g == 2 && g[2] % 3 == 0, return(p)));
  error("no prime found")
};

\\ class of a point in E(F_p)/3E(F_p).  PARI returns the Tate pairing unreduced (modulo cubes): raise to (p-1)/3.
classof(E, P, T1, T2, z) = {
  my(q = E.p, a = elltatepairing(E, T1, P, 3)^((q-1)/3), b = elltatepairing(E, T2, P, 3)^((q-1)/3));
  [if(a == 1, 0, if(a == z, 1, 2)), if(b == 1, 0, if(b == z, 1, 2))]
};

\\ one chart point: returns 0 if (delta, s) is not on the chart, else 1 after updating the global tallies
TAB = 0; JOINT = 0;
onepoint(E, p, T1, T2, z, dirs, delta, s) = {
  my(d = Mod(delta, p)^2, ex, x, P, c = vector(3), cl, k2, w);
  for(i = -1, 1, for(j = -1, 1,
    if(i || j, ex = 1 + i*s + j*d; if(ex == 0 || !issquare(ex), return(0)))));
  for(i = -1, 1,
    x = Mod(1 + i*s, p);
    P = [x/d, sqrt(x*(x^2 - d^2))/(d*delta)];
    if(!ellisoncurve(E, P), error("not on E"));
    c[i+2] = classof(E, P, T1, T2, z));
  for(e1 = 0, 1, for(e2 = 0, 1, for(e3 = 0, 1,
    w = [(-1)^e1*c[1], (-1)^e2*c[2], (-1)^e3*c[3]] % 3;
    for(t = 1, #dirs,
      cl = (dirs[t][1]*w[1] + dirs[t][2]*w[2] + dirs[t][3]*w[3]) % 3;
      TAB[t, 3*cl[1] + cl[2] + 1]++);
    k2 = 0; for(t = 1, 3, k2 = 9*k2 + 3*w[t][1] + w[t][2]);
    JOINT[k2 + 1]++)));
  1
};

\\ nsample = 0: all pairs (delta, s);  nsample > 0: that many random pairs
run(p, nsample) = {
  my(E = ellinit([-1, 0], p), gens = ellgenerators(E), g = ellgroup(E), T1, T2, z, dirs = List(),
     npts = 0, ctl = vector(9), R, cl, mxdev = 0, mxdev10 = 0, dev, hit, minhit = 9, nj, total, expect, tab, joint);
  T1 = ellmul(E, gens[1], g[1]/3); T2 = ellmul(E, gens[2], g[2]/3);
  z = Mod(lift(znprimroot(p))^((p-1)/3), p);
  if(ellweilpairing(E, T1, T2, 3) == 1, error("T1, T2 dependent"));
  \\ the 13 directions of (Z/3)^3 up to sign
  for(a = 0, 2, for(b = 0, 2, for(c3 = 0, 2,
    my(v = [a, b, c3], first = 0);
    if(v == [0, 0, 0], next);
    for(t = 1, 3, if(v[t] && !first, first = v[t]));
    if(first == 1, listput(dirs, v)))));
  TAB = matrix(#dirs, 9); JOINT = vector(729);
  \\ control: random points, both signs
  for(t = 1, 9000, R = random(E);
    if(R != [0], cl = classof(E, R, T1, T2, z); ctl[3*cl[1] + cl[2] + 1]++; cl = (-cl) % 3; ctl[3*cl[1] + cl[2] + 1]++));
  if(nsample,
    for(t = 1, nsample, npts += onepoint(E, p, T1, T2, z, dirs, 1 + random((p-1)/2), 1 + random(p-1))),
    for(delta = 1, (p-1)/2, for(s = 1, p-1, npts += onepoint(E, p, T1, T2, z, dirs, delta, s))));
  tab = TAB; joint = JOINT;
  total = 8*npts; expect = total/9;
  for(t = 1, #dirs,
    hit = #select(v -> v > 0, tab[t, ]); minhit = min(minhit, hit);
    dev = vecmax(abs(tab[t, ] - vector(9, k, expect)))/expect;
    mxdev = max(mxdev, dev);
    if(#select(v -> v, dirs[t]) > 1, mxdev10 = max(mxdev10, dev)));
  nj = #select(v -> v > 0, joint);
  print("p = ", p, " (", if(nsample, Str(nsample, " random pairs"), "all pairs"), "); E(F_p) = ", g,
        "; chart points with nine square cells: ", npts, " (", strprintf("%.1f", 100.*npts/if(nsample, nsample, (p-1)^2/2)*256),
        "% of the count expected for eight independent square conditions)");
  print("   control (random points, both signs): ", ctl);
  print("   classes hit by A_a: at least ", minhit, " of 9 for each of the 13 directions");
  print("   largest relative deviation of a class frequency from 1/9: ", strprintf("%.1f", 100.*mxdev10), "% over the ten directions, ",
        strprintf("%.1f", 100.*mxdev), "% over all thirteen; sampling noise alone would give about ", strprintf("%.1f", 100.*sqrt(9./npts)), "%");
  print("   joint classes of (P_-, P_0, P_+) in (Z/3)^6 that occur: ", nj, " of 729; frequencies between ",
        strprintf("%.2f", vecmin(joint)*729./total), " and ", strprintf("%.2f", vecmax(joint)*729./total), " times uniform");
  [minhit, nj]
};

{
  my(r, ok = 1);
  r = run(findprime(1500), 0); ok = ok && r == [9, 729];
  r = run(findprime(2600), 0); ok = ok && r == [9, 729];
  r = run(findprime(30000), 9000000); ok = ok && r == [9, 729];
  print(if(ok, "ALL 13 CLASS MAPS SURJECTIVE AT EACH PRIME; ALL 729 JOINT CLASSES OCCUR", "FAILURE: SOME CLASS DOES NOT OCCUR"));
}
quit;
