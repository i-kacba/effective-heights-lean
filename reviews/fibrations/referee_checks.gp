\\ Referee checks for exotic/fibrations, Sections 2-3 (arithmetic inputs).
\\ Run: nice -n 19 gp -fq referee_checks.gp
default(parisize, 2*10^8);

check(c, msg) = if (!c, error(msg));

\\ ---- 1. The direction curve x^3+y^3=2z^3 (Section 2) ----
E2 = ellinit([0,0,0,0,-27]);
r2 = ellrank(E2);
check(r2[1] == 0 && r2[2] == 0, "rank of Y^2=X^3-27 not proven zero");
print("Y^2=X^3-27: conductor ", ellglobalred(E2)[1], ", 2-descent rank bounds ", [r2[1], r2[2]], ", analytic rank ", ellanalyticrank(E2)[1], ", torsion ", elltors(E2));
\\ Birational map (x:y:z) -> (X,Y) = (6z/(x+y), 9(x-y)/(x+y)) on x^3+y^3 = 2 z^3:
\\ substitute z^3 = (x^3+y^3)/2 and check Y^2 - X^3 + 27 = 0 identically.
{
  my(X = 6*'z/('x+'y), Y = 9*('x-'y)/('x+'y));
  \\ the numerator is c0 + c3 z^3 with no other z-powers; replace z^3 by (x^3+y^3)/2
  my(Rz = numerator(Y^2 - X^3 + 27));
  check(poldegree(Rz, 'z) == 3 && polcoef(Rz,1,'z) == 0 && polcoef(Rz,2,'z) == 0, "unexpected shape");
  check(simplify(polcoef(Rz,0,'z) + polcoef(Rz,3,'z)*('x^3+'y^3)/2) == 0, "map does not land on Y^2=X^3-27");
  print("map (x:y:z) -> (6z/(x+y), 9(x-y)/(x+y)) lands on Y^2 = X^3 - 27: ok");
}
\\ The two rational points of x^3+y^3=2z^3 lifted to the fourth root w^3=(x^3+7y^3)/8:
print("lift of [1:1:1]: w^3 = ", (1+7)/8, "; lift of [1:-1:0]: w^3 = ", (1-7)/8, " (cube? ", ispower((1-7)/8, 3), ")");

\\ ---- 2. Fermat cubic x^3+y^3=z^3 (Section 3, empty companion) ----
EF = ellinit([0,0,0,0,-432]);
rF = ellrank(EF);
check(rF[1] == 0 && rF[2] == 0, "Fermat rank");
print("Fermat Y^2=X^3-432: conductor ", ellglobalred(EF)[1], ", rank bounds ", [rF[1], rF[2]], ", torsion ", elltors(EF)[1], " (three points: [1:-1:0],[1:0:1],[0:1:1])");
print("lifts w^3 = A+7D at [A:D] = [1:0],[0:1],[1:-1]: ", [1, 7, -6], " cubes? ", [ispower(1,3), ispower(7,3), ispower(-6,3)]);

\\ ---- 3. Residual curve h^3 = t^6 + (t+1)^3 - 1 (Section 3) ----
f = t^6 + (t+1)^3 - 1;
print("f = ", factor(f));
check(poldegree(gcd(f, f')) == 0, "f not squarefree");
\\ cyclic triple cover branched at the 6 simple roots, unbranched at infinity (deg 6 = 0 mod 3):
print("genus of h^3=f: 1 + (3*(-2) + 6*2)/2 = ", 1 + (3*(-2) + 6*2)/2);
\\ real-sign remark: the quartic factor is positive on R, so f(t) > 0 iff t > 0 or t < -1
print("roots of quartic factor (all nonreal): ", polroots(t^4 - t^3 + t^2 + 3));
\\ small search for rational points t = p/q, q > 0, gcd(p,q) = 1, |p|,q <= N
{
  my(N = 1500, found = List());
  for (q = 1, N, for (p = -N, N,
    if (gcd(p, q) != 1, next);
    my(n = p^6 + (p+q)^3*q^3 - q^6);
    if (n == 0 || ispower(n, 3), listput(found, p/q))));
  print("rational t = p/q with |p|,q <= ", N, " and f(t) a cube: ", Vec(found));
}

\\ ---- 4. Implicit equation of the direction surface and the norm formula used in referee_checks.py ----
R1 = polresultant(t^6 - U, (t+1)^3 - V, t);
\\ norm of (s-1)^6 - U in Q[U,V][s]/(s^3 - V): alpha + beta s + gamma s^2
al = V^2 - 20*V + 1 - U; be = 15*V - 6; ga = -6*V + 15;
N1 = al^3 + V*be^3 + V^2*ga^3 - 3*V*al*be*ga;
check(R1 == N1 || R1 == -N1, "norm formula disagrees with polresultant");
print("Res_t(t^6-U,(t+1)^3-V) equals the norm formula used in referee_checks.py (degree ", poldegree(R1,'U), " in U, ", poldegree(R1,'V), " in V)");

\\ ---- 5. Variant through a prescribed grid (Section 3): residual sextic squarefree for lambda > 0 ----
\\ test on the selected roots (ra, rb, rc) = (51, 162, 72) of the first archived grid
{
  my(ra = 51, rb = 162, rc = 72, g, d, bad = List());
  g = rb^3*t^6 + rc^3*((t+'l)/(1+'l))^3 - ra^3;
  d = numerator(poldisc(numerator(g), t));
  print("discriminant in lambda has degree ", poldegree(d, 'l), "; positive rational roots: ",
        select(x -> x > 0, nfroots(, d)));
}

\\ ---- 6. The value line over t = 1/3 (A00,A01,A10,A11,A22 = 9^3,1^3,12^3,10^3,36^3) ----
\\ remaining cells: A02 = s, A12 = s+999, A20 = 47385-s, A21 = 46657-s. Points s = x^3 with x^3+999 a cube
\\ come from X^3+Y^3 = 37 (x = -3X); search small combinations of its Mordell-Weil generators.
{
  my(n = 37, E = ellinit([0,0,0,0,-432*n^2]), G, hits = List(), cnt = 0, P, XY, x, s);
  my(rk = ellrank(E)); G = rk[4];
  print("X^3+Y^3=37: rank bounds ", rk[1..2], ", torsion ", elltors(E)[1]);
  for (a = -8, 8, for (b = -8, 8,
    P = elladd(E, ellmul(E, G[1], a), ellmul(E, G[2], b)); if (#P == 1, next);
    XY = [(36*n + P[2])/(6*P[1]), (36*n - P[2])/(6*P[1])];
    foreach([XY, [XY[2], XY[1]]], W, x = -3*W[1]; s = x^3; cnt++;
      if (ispower(47385 - s, 3) || ispower(46657 - s, 3), listput(hits, s)))));
  print(cnt, " values of s tested; s with a third cube: ", Set(hits), " (s = 1 and 729 repeat A01 resp. A00)");
}
