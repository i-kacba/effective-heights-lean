\\ Referee check of PART3.md section 3 (the determinant-six record over Q_5). Own code.
\\ Marks aU + bV with labels L below; packets = rows and columns of the 3x3 packet-order array.
\\   D1  residue tables: every pair (U~, V~) in the admissible reduction group of each model is run
\\       through the six homogenised ordinate traces Y1Y2W3 + Y1W2Y3 + W1Y2Y3 + B W1W2W3 = 0 (mod 5),
\\       using PARI's own group law over F_5 (ellinit over Mod(., 5)); compared with the report's table;
\\   D2  the slope cubics for the all-formal pair (all of P^1(F_5), all six packets);
\\   D3  reduction modes at bad reduction from 5-adic points: random 5-adic points on y^2 = x^3 + B with
\\       v_5(B) = 1..5 (and units), classified by the normalised invariant t = x^3/B;
\\   D4  the depth contradiction on actual 5-adic points of good reduction: for every surviving mode,
\\       lift U, V to 5-adic points (V nontorsion), and check v(f(U) f(-U-4V) - 1) = d0 and
\\       v(f(6V)^(-1) - 1) = 3 d0 with d0 = depth of 2V, so the first packet Cayley product is never 1;
\\       f is computed in Q_5(sqrt B) via norms (valuations of the two conjugates when B is a square).
\\ Run from the repository root:  nice -n 19 gp -fq reviews/rank2-uniform/part3_delta6.gp < /dev/null

default(parisizemax, 10^9);
L = [[1,0],[0,6],[-1,-4],[-1,-2],[-1,1],[-1,-2],[0,-4],[1,1],[-1,-5]];
PK = [[1,2,3],[4,5,6],[7,8,9],[1,4,7],[2,5,8],[3,6,9]];
p = 5;

\\ ---------- D1 ----------
proj(P) = if(P == [0], [1, 0], [P[2], 1]);
trace_ok(E, B, U, V) =
{
  my(R = vector(9, k, proj(elladd(E, ellmul(E, U, L[k][1]), ellmul(E, V, L[k][2])))));
  for(q = 1, 6, my(a = R[PK[q][1]], b = R[PK[q][2]], c = R[PK[q][3]]);
    if(a[1]*b[1]*c[2] + a[1]*b[2]*c[1] + a[2]*b[1]*c[1] + B*a[2]*b[2]*c[2] != 0, return(0)));
  1;
}
pts(E, B) =
{
  my(out = List([[0]]));
  for(x = 0, 4, for(y = 0, 4, if(Mod(y,5)^2 == Mod(x,5)^3 + B, listput(out, [Mod(x,5), Mod(y,5)]))));
  Vec(out);
}
tab(name, B, group) =
{
  my(E = ellinit([0,0,0,0,Mod(B,5)]), out = List());
  foreach(group, U, foreach(group, V, if((U != [0] || V != [0]) && trace_ok(E, Mod(B,5), U, V),
    listput(out, [lift(U), lift(V)]))));
  printf("D1 %-22s survivors: %s\n", name, Vec(out));
  Vec(out);
}
{
  my(E1 = ellinit([0,0,0,0,Mod(1,5)]), all1 = pts(E1, 1), all2 = pts(ellinit([0,0,0,0,Mod(2,5)]), 2), s);
  s = tab("good B = 1", 1, all1);
  if(Set(s) != Set([[[4,0],[4,0]]]), error("table good 1"));
  s = tab("good B = 2", 2, all2);
  if(Set(s) != Set([[[4,1],[0]], [[4,4],[0]], [[3,3],[2,0]], [[3,2],[2,0]], [[2,0],[2,0]]]), error("table good 2"));
  s = tab("bad inversion (v=3)", 1, [[0], [Mod(4,5), Mod(0,5)]]);
  if(Set(s) != Set([[[4,0],[4,0]]]), error("table bad 3"));
  s = tab("bad flex/origin (v=2,4)", 1, [[0], [Mod(0,5), Mod(1,5)], [Mod(0,5), Mod(4,5)]]);
  if(#s, error("table bad flex"));
  printf("D1 all four tables agree with the report; in every nonzero survivor x(U) is a unit and 2V = O mod 5\n");
}

\\ ---------- D2 ----------
{
  my(bad = 0);
  foreach([[1,0],[0,1],[1,1],[2,1],[3,1],[4,1]], sl,
    my(vals = vector(6, q, sum(k = 1, 3, (L[PK[q][k]][1]*sl[1] + L[PK[q][k]][2]*sl[2])^3) % 5));
    if(vecmax(vals) == 0, bad++);
    printf("D2 slope %s: six packet cubics mod 5 = %s\n", sl, vals));
  printf("D2 slopes with all six cubics zero: %d\n", bad);
}

\\ ---------- D3 ----------
\\ mode of a 5-adic point on y^2 = x^3 + B, v(B) = k: 'formal' (v(t) < 0), 'flex' (v(t) > 0),
\\ 'twotors' (t = -1 mod 5, unit), 'unit-other' (other unit t)
mode(x, B) = my(t = x^3/B, v = valuation(t, 5)); if(v < 0, "formal", if(v > 0, "flex", if((t + 1) % 5 == 0, "twotors", "unit-other")));
{
  setrand(3);
  for(k = 0, 5, my(seen = Map(), cnt = 0);
    for(trial = 1, 4000, my(B = 5^k*(1 + random(4) + 5*random(10^6)) + O(5^40),
                             x = 5^(random(9) - 4)*(1 + random(4) + 5*random(10^6)) + O(5^40), w = x^3 + B);
      if(w != 0 && issquare(w), cnt++; my(m = mode(x, B)); mapput(seen, m, 1)));
    printf("D3 v_5(B) = %d: %d random 5-adic points, modes seen %s\n", k, cnt, Vec(Mat(seen)[,1]~)));
}

\\ ---------- D4 ----------
\\ lift a residue point (x0, y0) of y^2 = x^3 + B to Q_5; for y0 = 0 lift through the ordinate
lift1(B, P0, k) =
{
  my(x, y);
  if(P0 == [0],                      \\ formal point of depth k: x = s^2 5^(-2k)
    my(s = 1 + random(4)); x = s^2*5^(-2*k) + O(5^40); return([x, sqrt(x^3 + B)]));
  if(P0[2] % 5 == 0,                 \\ two-torsion residue: choose y = 5^k w, solve x by Hensel
    y = 5^k*(1 + random(4)) + O(5^40); x = P0[1] + O(5^40);
    for(i = 1, 80, x = x - (x^3 + B - y^2)/(3*x^2)); return([x, y]));
  x = P0[1] + 5*random(10^6) + O(5^40); y = sqrt(x^3 + B);
  if((y - P0[2]) % 5, y = -y); [x, y];
}
zdep(P) = if(P == [0], oo, valuation(-P[1]/P[2], 5));
\\ valuation of f(P1) f(P2) - 1 in Q_5(K), K^2 = B, with f = (y+K)/(y-K); returns the two values
\\ (one per embedding) if B is a 5-adic square, else the unique value v(N(.))/2
fval(B, Ps) =
{
  my(K);
  if(issquare(B),
    K = sqrt(B); return(vector(2, s, my(k = (-1)^s*K, F = prod(i = 1, #Ps, (Ps[i][2] + k)/(Ps[i][2] - k))); valuation(F - 1, 5))),
    my(Fn = prod(i = 1, #Ps, Mod((Ps[i][2] + 'K)/(Ps[i][2] - 'K), 'K^2 - B)), G = Fn - 1);
    [valuation(norm(G), 5)/2]);
}
{
  my(cases = 0, bad = 0);
  setrand(11);
  foreach([1, 4, 6, 9, 11, 2, 3, 7, 8, 12], B0,
    my(B = B0 + O(5^40), E = ellinit([0,0,0,0,B0]), cls = if(issquare(Mod(B0,5)), 1, 2),
       modes = if(cls == 1, [[[4,0],[4,0]]], [[[4,1],[0]], [[4,4],[0]], [[3,3],[2,0]], [[3,2],[2,0]], [[2,0],[2,0]]]));
    foreach(modes, md, for(k = 1, 3,
      my(Ub, Vb, U, V, Vr, W, S6, d0, lhs, rhs);
      \\ residue points of the model B0 are those of the class representative up to the scaling u^2, u^3
      my(u = 1); if(cls == 1, u = lift(sqrt(Mod(B0, 5)))); if(cls == 2, u = lift(sqrt(Mod(B0, 5)/2)));
      \\ B0 = u^6 * rep mod 5 is equivalent to B0 = u^2 * rep since u^4 = 1; scale (x, y) -> (u^2 x, u^3 y)
      my(sc = (P -> if(P == [0], [0], [lift(Mod(u,5)^2*P[1]) , lift(Mod(u,5)^3*P[2])])));
      if(Mod(u,5)^6*if(cls == 1, 1, 2) != Mod(B0,5), next);
      Ub = sc(md[1]); Vb = sc(md[2]);
      U = lift1(B, Ub, k);
      V = if(Vb == [0], lift1(B, [0], k), lift1(B, Vb, k));
      W = elladd(E, ellneg(E, U), ellmul(E, V, -4));
      S6 = ellmul(E, V, 6);
      d0 = zdep(ellmul(E, V, 2));
      if(d0 <= 0 || d0 == oo, error("2V not formal"));
      lhs = fval(B, [U, W]);
      rhs = fval(B, [S6]);
      cases++;
      if(vecmin(lhs) != d0 || vecmin(rhs) != 3*d0 || vecmax(lhs) != d0 || vecmax(rhs) != 3*d0, bad++;
        printf("D4 FAIL B=%d mode %s k=%d: d0=%d lhs=%s rhs=%s\n", B0, md, k, d0, lhs, rhs)))));
  printf("D4 good reduction, all surviving modes, B in {1,4,6,9,11} and {2,3,7,8,12}: %d lifted pairs, %d failures of v(f(U)f(-U-4V)-1) = d0, v(f(6V)-1) = 3 d0\n", cases, bad);
}
