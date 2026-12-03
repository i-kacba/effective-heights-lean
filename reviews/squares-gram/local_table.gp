\\ Referee checks for squares/REPORT.md, section 3 (finite places) and Lean-ready statement 4.
\\ Purely local and synthetic: random rational abscissae X_i, X_j (not necessarily from global points),
\\ ordinates in Q_p chosen by a p-adic square root of f(X_i) f(X_j), f(X) = X^3 - X.
\\ Run: nice -n 19 gp -q -f reviews/squares-gram/local_table.gp
default(realprecision, 38);
setrand(31122026);
check(ok, label) = if(!ok, error(label));
PREC = 400;
f(X) = X^3 - X;
depth(z, p) = max(0, -valuation(z, p))/2;     \\ pole depth in v_p units, v_p(p) = 1

\\ ---- the table of section 3 (my own implementation), odd p ----
\\ returns [depth(P_i+P_j) - depth(P_i-P_j), case], from X_i, X_j, YY = Y_i Y_j (in Q_p), f_i, f_j.
pred_odd(p, Xi, Xj, YY, fi, fj) = {
  my(ki = depth(Xi,p), kj = depth(Xj,p), h, w, ratio, vi, vj, q);
  if(ki > 0 && kj > 0,
    if(ki != kj, return([0,1]));
    h = valuation(Xi - Xj, p); w = h + 2*ki;
    if(w == 0, return([0,2]));
    ratio = (Xi/Xj)*fj/YY;                      \\ tau_i/tau_j, tau = -X/Y
    if(valuation(ratio - 1, p) > 0, return([-w,3]));
    if(valuation(ratio + 1, p) > 0, return([w,3]));
    error("pole ratio not +-1 mod p"));
  if(ki > 0 || kj > 0, return([0,4]));
  h = valuation(Xi - Xj, p);
  if(h <= 0, return([0,5]));
  vi = valuation(fi, p)/2; vj = valuation(fj, p)/2;  \\ v(Y_i), v(Y_j)
  if(vi != vj, return([0,7]));
  q = vi; w = h - 2*q;
  check(w >= 0, "branch: h >= 2q");
  if(w == 0, return([0, if(q, 7, 6)]));
  ratio = YY/fj;                                \\ Y_i/Y_j
  if(valuation(ratio - 1, p) > 0, return([-w, if(q, 8, 6)]));
  if(valuation(ratio + 1, p) > 0, return([w, if(q, 8, 6)]));
  error("ordinate ratio not +-1 mod p");
};
\\ |w| of the table when no ordinate choice is available (needed for the conjugate case)
abs_w_odd(p, Xi, Xj) = {
  my(ki = depth(Xi,p), kj = depth(Xj,p), h, vi, vj);
  if(ki > 0 && kj > 0, if(ki != kj, return(0)); return(valuation(Xi-Xj,p) + 2*ki));
  if(ki > 0 || kj > 0, return(0));
  h = valuation(Xi - Xj, p); if(h <= 0, return(0));
  vi = valuation(f(Xi),p)/2; vj = valuation(f(Xj),p)/2;
  if(vi != vj, 0, h - 2*vi);
};
\\ actual depth difference from the exact secant formula X(P_i +- P_j) = (B -+ C)/delta^2
actual(p, Xi, Xj, C) = {
  my(B = (Xi+Xj)*(Xi*Xj-1), del = Xi - Xj, zp = B - C, zm = B + C);
  check(zp != 0 && zm != 0, Str("p-adic precision exhausted ", [p,Xi,Xj]));
  check(valuation(zp,p) < PREC/2 && valuation(zm,p) < PREC/2, "precision margin");
  depth(zp/del^2, p) - depth(zm/del^2, p);
};
\\ p-adic C = 2 Y_i Y_j = sqrt(c), c = 4 f_i f_j, if c is a square in Q_p, else 0
padicC(p, c) = {
  my(z = c + O(p^(valuation(c,p) + PREC)));
  if(!issquare(z), return(0));
  sqrt(z);
};

rndunit(p) = { my(u); until(u % p, u = 1 + random(10^6)); u };
rndrat(p, e) = p^e * rndunit(p) / rndunit(p);

\\ ---- Part 1: the general odd-prime table on structured random pairs ----
casecount = vector(8);
nonsq = 0;
gen_pair(p) = {
  my(t = random(6), k, e, Xi, Xj, a);
  if(t == 0, k = 1 + random(6); Xi = rndrat(p, -k); Xj = Xi + rndrat(p, -k + random(2*k + 8)));
  if(t == 1, Xi = rndrat(p, -1 - random(6)); Xj = rndrat(p, -1 - random(6)));
  if(t == 2, Xi = rndrat(p, -1 - random(4)); Xj = rndrat(p, random(4)));
  if(t == 3, Xi = rndrat(p, 0) + p*random(p); Xj = Xi + rndrat(p, random(8)));
  if(t == 4, e = random(3) - 1; Xi = e + rndrat(p, 1 + random(8));
             if(random(2), Xj = e + rndrat(p, 1 + random(8)), Xj = Xi + rndrat(p, 1 + random(10))));
  if(t == 5, Xi = rndrat(p, random(7) - 3) + random(5); Xj = rndrat(p, random(7) - 3) + random(5));
  [Xi, Xj];
};
{
  my(p, XX, Xi, Xj, c, C, pr, ac);
  for(it = 1, 60000,
    p = [3,5,7,11,13,17,19,23][1 + random(8)];
    XX = gen_pair(p); Xi = XX[1]; Xj = XX[2];
    if(Xi == Xj || f(Xi) == 0 || f(Xj) == 0, next);
    c = 4*f(Xi)*f(Xj);
    C = padicC(p, c);
    if(C == 0,
      \\ Y_i Y_j not in Q_p: the sum and difference are Galois conjugate, so equal depth;
      \\ the table must then predict weight 0
      nonsq++; check(abs_w_odd(p, Xi, Xj) == 0, Str("nonsquare with w>0 ", [p, Xi, Xj])); next);
    foreach([C, -C], CC,
      pr = pred_odd(p, Xi, Xj, CC/2, f(Xi), f(Xj));
      ac = actual(p, Xi, Xj, CC);
      check(pr[1] == ac, Str("odd table ", [p, Xi, Xj, pr, ac]));
      check(abs(pr[1]) == abs_w_odd(p, Xi, Xj), "unsigned w");
      casecount[pr[2]]++));
  print("Part 1 (odd table, synthetic): cases [unequal poles, eq.poles w=0, eq.poles w>0, one pole, h=0, nonbranch h>0, branch w=0, branch w>0] = ", casecount, "; non-square pairs ", nonsq);
};

\\ ---- Part 2: dyadic equal-depth poles: depths k+1 and h+3k-1, deeper side by ratio mod 4 ----
{
  my(cnt = 0, k, Xi, Xj, c, C, ratio, w, pr, ac, h);
  for(it = 1, 40000,
    k = 1 + random(12);                                      \\ v_2(X) = -k (k may be odd)
    Xi = rndrat(2, -k); Xj = rndrat(2, -k) ;
    if(random(2), Xj = Xi + rndrat(2, -k + 1 + random(2*k + 12)));
    if(Xi == Xj || depth(Xi,2) != depth(Xj,2), next);
    c = 4*f(Xi)*f(Xj); C = padicC(2, c);
    if(C == 0, next);
    foreach([C, -C], CC,
      h = valuation(Xi - Xj, 2); w = h + 2*depth(Xi,2) - 2;
      ratio = (Xi/Xj)*f(Xj)/(CC/2);
      check(valuation(ratio,2) == 0, "dyadic ratio unit");
      pr = if(valuation(ratio - 1, 2) >= 2, -w, w);
      ac = actual(2, Xi, Xj, CC);
      check(pr == ac, Str("dyadic ", [Xi, Xj, pr, ac]));
      cnt++));
  print("Part 2 (dyadic equal-depth poles): ", cnt, " signed pairs passed");
};

\\ ---- Part 3: statement 4 and the coupling on synthetic primitive axes, odd p ----
w4(p, m, D, S) = {        \\ the three-case definition of Lean-ready statement 4
  my(d = valuation(D,p), s = valuation(S,p), rp = valuation(m,p));
  if(rp < min(d,s), return(s - rp));
  if(s > d && rp >= d, return(max(0, s - d - valuation((m/D)^3 - m/D, p))));
  0;
};
rhs4(p, m, D, S) = max(0, valuation(S,p) - vecmax(vector(3, j, valuation(m + (j-2)*D, p))));
{
  my(p, m, D, S, g, X, c, C, cnt = 0, cntpos = 0, wexp, bad = 0, ac);
  for(it = 1, 40000,
    p = [3,5,7,11,13][1 + random(5)];
    D = p^random(7)*rndunit(p); S = p^random(7)*rndunit(p);
    \\ m + lam*D has valuation e exactly (lam in {-1,0,1}); the big multiple keeps m > D + S
    my(lam = random(3) - 1, e = random(9), E, L, u);
    E = e + 1 + random(4); until(u % p, u = 1 + random(50));
    L = (D + S)\p^E + 51 + random(1000);
    m = -lam*D + (1 - 2*random(2))*p^e*u + p^E*L;
    if(m <= D + S, next);
    g = gcd(m, gcd(D, S));
    if(g > 1, if(w4(p, m, D, S) != rhs4(p, m, D, S), bad++); m /= g; D /= g; S /= g);
    wexp = rhs4(p, m, D, S);
    check(w4(p, m, D, S) == wexp, Str("statement 4 ", [p, m, D, S]));
    \\ 2 k_{p,S} computed from the opposite axis abscissae (m + jD)/S
    check(wexp == 2*vecmin(vector(3, j, depth((m + (j-2)*D)/S, p))), "opposite minimum depth");
    X = vector(3, i, (m + (i-2)*S)/D);
    for(a = 1, 3, for(b = a+1, 3,
      c = 4*f(X[a])*f(X[b]); C = padicC(p, c);
      if(C == 0, check(wexp == 0, "axis nonsquare with w>0"); next);
      ac = actual(p, X[a], X[b], C);
      check(abs(ac) == wexp, Str("axis coupling ", [p, m, D, S, a, b, ac, wexp]));
      cnt++; if(wexp, cntpos++)));
  );
  print("Part 3 (statement 4 + odd coupling on synthetic axes): ", cnt, " pairs, ", cntpos, " with w>0; non-primitive inputs violating statement 4: ", bad);
};

\\ ---- Part 4: dyadic coefficient on synthetic primitive axes (m = 1 mod 8, 8 | D, S) ----
{
  my(m, D, S, X, c, C, s, ac, cnt = 0);
  for(it = 1, 20000,
    D = 2^(3 + random(18))*(2*random(10^4) + 1); S = 2^(3 + random(18))*(2*random(10^4) + 1);
    if(D == S, next);
    m = D + S + 1 + 8*random(10^6);
    if(m % 8 != 1 || gcd(m, gcd(D,S)) != 1, next);
    s = valuation(S, 2);
    X = vector(3, i, (m + (i-2)*S)/D);
    for(a = 1, 3, for(b = a+1, 3,
      c = 4*f(X[a])*f(X[b]); C = padicC(2, c);
      check(C != 0, "board ordinates lie in Q_2");
      ac = actual(2, X[a], X[b], C);
      check(abs(ac) == s - 2 + valuation(b - a, 2), Str("dyadic axis ", [m, D, S, a, b, ac]));
      check(depth(X[a],2) == valuation(D,2)/2, "dyadic depth d/2");
      cnt++)));
  print("Part 4 (dyadic axis coefficient s-2+v_2(i-j)): ", cnt, " pairs passed");
};

\\ ---- Part 5: statement 4 without the primitivity hypothesis (common factors p^a allowed) ----
{
  my(p, m, D, S, cnt = 0, common = 0);
  for(it = 1, 200000,
    p = [3,5,7,11,13][1 + random(5)];
    D = p^random(8)*rndunit(p); S = p^random(8)*rndunit(p);
    m = p^random(8)*rndunit(p) + (random(3) - 1)*D;
    if(m <= 0 || D == S, next);
    if(valuation(gcd(m, gcd(D, S)), p) > 0, common++);
    check(w4(p, m, D, S) == rhs4(p, m, D, S), Str("statement 4 without primitivity ", [p, m, D, S]));
    cnt++);
  print("Part 5 (statement 4 with gcd(m,D,S) arbitrary): ", cnt, " inputs, ", common, " with p | gcd(m,D,S); all equal");
};
quit;
