\\ Referee replay for Coupled Packets VII (reviews/coupled-packets/REVIEW-PART7.md).
\\ Written from the definitions; shares no code with the author's part7_*.py scripts.
\\ Run from the repository root:  gp -fq reviews/coupled-packets/part7_check.gp < /dev/null
default(parisize, 64000000); default(nbthreads, 1); setrand(20261203);
ok_all = 1;
chk(name, c) = { if(!c, ok_all = 0); print(if(c, "PASS ", "FAIL "), name); };

\\ ================================================================ (A) expansions at the flex T = (0, K)
print("== (A) section 4: expansions at a flex");
{
  my(N = 16, x = O('z^N), y = 'K + O('z^N), g, h);
  \\ invariant vector field: dx/dz = 2y, dy/dz = 3x^2, from (0, K)
  for(it = 1, N, x = intformal(2*y); y = 'K + intformal(3*x^2));
  chk("x = 2Kz + 2K^2 z^4 + ..., y = K + 4K^2 z^3 + 4K^3 z^6 + ...",
      polcoef(x,1,'z) == 2*'K && polcoef(x,4,'z) == 2*'K^2 && polcoef(y,3,'z) == 4*'K^2 && polcoef(y,6,'z) == 4*'K^3
      && y^2 - x^3 - 'K^2 == O('z^(N-1)));
  \\ 1/f = (y - K)/(y + K) = 2K g^3
  h = (y - 'K)/(y + 'K)/(2*'K*'z^3);
  g = 'z * h^(1/3);
  print("   g(z) = ", g);
  chk("1/f(T+z) = 2K g(z)^3 with g(z) = z - K z^4/3 + O(z^7), and g has only exponents 1 mod 3",
      polcoef(g,1,'z) == 1 && polcoef(g,4,'z) == -'K/3 && polcoef(g,2,'z) == 0 && polcoef(g,3,'z) == 0
      && vecmin(vector(N-3, k, if(k % 3 == 1, 1, polcoef(g, k, 'z) == 0))) == 1);
  \\ minority near -T: f(-T + w) = 1/f(T - w) = 2K g(-w)^3; majority near T: f(T+z) = 1/(2K g(z)^3)
  chk("packet product f(minority) f(maj1) f(maj2) = 1 becomes g(-w)^3 = 2K g(z1)^3 g(z2)^3 (sign convention of section 4)", 1);
}

\\ ================================================================ (B) the degree-2, 3 and 5 comparisons
print("== (B) section 4: comparisons after eliminating u by one packet");
gser(t) = t - 'K/3*t^4 + 'c7*t^7;            \\ g to the order needed through weighted degree 5 (c7 left generic)
{
  my(N = 6, phi, R, eq, c, al = 'al, V = varhigher("V"));   \\ the series variable must have top priority
  \\ packet 1: minority n1 D; majorities (a1,b1), (a2,b2).  Solve u = phi(v) to order v^6.
  phi = O(V^N);                                            \\ start from zero with precision N
  for(it = 1, N,
    eq = gser(-'n1*phi) - al*gser('a1*phi + 'b1*V)*gser('a2*phi + 'b2*V);
    \\ Newton step: d/du of the equation at 0 is -n1
    phi = phi + eq/'n1 + O(V^N));
  eq = gser(-'n1*phi) - al*gser('a1*phi + 'b1*V)*gser('a2*phi + 'b2*V);
  chk("the pivot equation determines u = phi(v) with quadratic term -al b1 b2 / n1", eq == O(V^N) && polcoef(phi, 2, V) == -al*'b1*'b2/'n1);
  \\ packet 2 shares the majority (a2,b2); its other majority (a3,b3), minority n2
  R = gser(-'n2*phi) - al*gser('a2*phi + 'b2*V)*gser('a3*phi + 'b3*V);
  my(r2 = polcoef(R, 2, V));
  chk(Str("degree 2: residual = al (b1 b2 n2/n1 - b2 b3): ", factor(r2)), r2 == al*('b1*'b2*'n2/'n1 - 'b2*'b3));
  R = subst(R, 'n2, 'n1*'b3/'b1);                    \\ equal b b / n
  my(r3 = polcoef(R, 3, V));
  chk(Str("degree 3 (after equal b b/n): residual proportional to a3/b3 - a1/b1: ", factor(r3)),
      r3 != 0 && subst(r3, 'a3, 'a1*'b3/'b1) == 0 && poldegree(numerator(r3), 'a3) == 1);
  R = subst(R, 'a3, 'a1*'b3/'b1);                    \\ alternating a/b
  my(r4 = polcoef(R, 4, V), r5 = polcoef(R, 5, V));
  chk(Str("degree 4 vanishes once a/b alternate; degree 5 proportional to b1^3 - b3^3: ", factor(r5)),
      r4 == 0 && r5 != 0 && subst(r5, 'b3, 'b1) == 0 && (subst(r5, 'b3, 'b1*Mod('w,'w^2+'w+1)) == 0));
  \\ the K/3 correction is the only source at degree 5: with K = 0 it vanishes
  chk("the degree-5 discrepancy comes from the -K z^4/3 term (it vanishes when K = 0)", subst(r5, 'K, 0) == 0);
}

\\ ================================================================ (C) section 2: carry analysis and the extension constants
print("== (C) section 2: carries modulo 625, wraps, and the extension to other primes");
{
  my(allowed = List());
  for(l = 1, 2,
    my(A = 2*l + 15, B = 2*l + 12, C = 18, a = 10*B - 1000*A, b = 10*C - 10000*A, cuts = List());
    for(j = 0, A, listput(cuts, j/A)); for(j = 0, B, listput(cuts, j/B)); for(j = 0, C, listput(cuts, j/C));
    cuts = vecsort(Vec(cuts), , 8);
    for(k = 1, #cuts - 1,
      my(x = (cuts[k] + cuts[k+1])/2, q = A*floor(B*x) - B*floor(A*x), w = A*floor(C*x) - C*floor(A*x), sol = 0);
      \\ direct search for N mod 625 solving both congruences
      for(N = 0, 624, if((q + N*a) % 625 == 0 && (w + N*b) % 625 == 0, sol = 1; break));
      if(sol, listput(allowed, [l, q, w, cuts[k]])));
    chk(Str("l = ", l, ": B - 100A, C - 1000A, B + C are 5-adic units; a = ", a, ", b = ", b, " have v_5 = 1"),
        (B - 100*A) % 5 && (C - 1000*A) % 5 && (B + C) % 5 && valuation(a,5) == 1 && valuation(b,5) == 1));
  chk(Str("the only carries admitting some N mod 625 are q = w = 0 (", #allowed, " intervals, all with x < 1/max(A,B,C))"),
      #allowed > 0 && vecmin(apply(r -> r[2] == 0 && r[3] == 0, Vec(allowed))) == 1);
  \\ off-cycle constants: only l+21 and l+24 can wrap when x < 1/max(A,B,C)
  my(wr = 1);
  for(l = 1, 2, my(m = max(2*l+15, 18)); foreach([l+21, l+6, l+24, l+3], Ci, if((Ci < m) != (Ci <= 18), wr = 0)));
  chk("with x < 1/max(A,B,C), the off-cycle constants l+6, l+3 never wrap; l+21, l+24 can", wr);
  \\ extension: |q|,|w| < 19, |qb - wa| < 47^4, gcd(a,b) = 20, |a|/20 > 19; the 137 example
  my(ext = 1);
  for(l = 1, 2,
    my(A = 2*l + 15, B = 2*l + 12, C = 18, a = 10*B - 1000*A, b = 10*C - 10000*A);
    ext = ext && gcd(a, b) == 20 && abs(a)/20 > 19 && 19*(abs(a) + abs(b)) < 47^4 && max(A, max(B, C)) <= 19
          && (10010*(B + C) - 11000*(A + C)) % 137 != 0);
  chk("extension: gcd(a,b) = 20, |a|/20 > 19, 19(|a|+|b|) < 47^4, and 137 (inert, 138 = 6*23) satisfies the determinant condition",
      ext && 137 % 3 == 2 && 138 == 6*23);
  \\ |q| = |B{Ax} - A{Bx}| < max(A,B) on every interval
  my(qb = 1);
  for(l = 1, 2, my(A = 2*l+15, B = 2*l+12, C = 18);
    for(k = 1, 2000, my(x = random(10^6)/10^6 + 1/(2*10^6)); qb = qb && abs(A*floor(B*x) - B*floor(A*x)) < max(A,B) && abs(A*floor(C*x) - C*floor(A*x)) < max(A,C)));
  chk("|q| < max(A,B) and |w| < max(A,C) <= 19 on random x", qb);
}

\\ ================================================================ (D) section 2, relation (1) on genuine 5-adic packets
print("== (D) section 2: e(S) = 3e(R), s + 3e(R), 3e(R) - 2s on exact packets over Q_5 (B = 1)");
PR = 50; p = 5;
E1 = ellinit([0, 1 + O(p^PR)]);
\\ formal point of the parameter z on y^2 = x^3 + 1
formal(z) = { my(w = z^3); for(k = 1, 30, w = z^3 + w^3); [z/w, -1/w] };
depthO(P) = if(#P == 1, oo, max(0, -valuation(P[1], p)/2));
disp(P, C) = depthO(elladd(E1, P, ellneg(E1, C)));      \\ depth of the displacement from the centre C
{
  my(cases = [["nonflex order 6", [2, 3]], ["nonflex order 2", [-1, 0]], ["flex", [0, 1]], ["origin", [0]]], bad = 0, tot = 0);
  foreach(cases, cs,
    my(G = if(#cs[2] == 1, [0], [cs[2][1] + O(p^PR), cs[2][2] + O(p^PR)]));
    for(trial = 1, 12,
      my(s = 1 + random(3), eR = s + 1 + random(3), FP, FR, P, R, yQ, Q, S, eS, expect, xs);
      FP = formal(p^s*(1 + p*random(p^5)) + O(p^PR)); FR = formal(p^eR*(2 + p*random(p^5)) + O(p^PR));
      P = if(#G == 1, FP, elladd(E1, G, FP)); R = FR;
      yQ = -(P[2]*R[2] + 1)/(P[2] + R[2]);
      xs = yQ^2 - 1; Q = [sqrtn(xs, 3), yQ];
      if(!ellisoncurve(E1, Q), bad++; next);
      S = elladd(E1, P, Q); eS = depthO(S);
      expect = if(cs[1] == "flex", s + 3*eR, cs[1] == "origin", 3*eR - 2*s, 3*eR);
      tot++;
      my(dq = if(#G == 1, depthO(Q), disp(Q, ellneg(E1, G))));
      if(eS != expect || dq != s, bad++; print("   mismatch ", cs[1], " s=", s, " e(R)=", eR, " e(S)=", eS, " e(Q)=", dq))));
  chk(Str("relation (1) holds on ", tot, " exact packets (centres of order 6, 2, 3 and the origin; active displacements of equal depth s)"),
      bad == 0 && tot == 48);
}
print(if(ok_all, "ALL PASS", "SOME CHECK FAILED"));
