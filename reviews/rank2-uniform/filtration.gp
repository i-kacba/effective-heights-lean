\\ Referee check of REPORT.md section 4, second and fourth paragraphs, on constructed configurations.
\\ For rank-two curves y^2 = x^3 + 16d and good primes p >= 11, build two points A, B whose images
\\ under lambda = 1 - w lie in the formal group at p (multiples of the generators that reduce into
\\ ker(lambda mod p) = {O, (0, +-4 sqrt d)}), so that some marks have positive Cayley depth. Take nine
\\ marks Z_c = a_c A + b_c B including A and B (so the coordinates w_c = (a_c, b_c) are in a basis
\\ of the generated lattice). Check:
\\   F1  y_c = e_p(lambda Z_c) > 0 for all nine, computed from the directly computed lambda Z_c;
\\   F2  for every independent pair: v_p(det(w_a, w_b)) >= min(y_a, y_b) - min_c y_c;
\\   F3  the isogenous floor 3 mu >= F_lambda - 0.677, F_lambda = sum_{q>=5} log q min_c e_q(lambda Z_c)
\\       over the primes q < 10^6 dividing the data, mu = minimum of hhat on <A, B> (qfminim on the
\\       height Gram), hhat = ellheight/2.
\\ Run from the repository root:  nice -n 19 gp -fq reviews/rank2-uniform/filtration.gp < /dev/null

default(parisizemax, 10^9);
nfw = nfinit(w^2 + w + 1);
sp(n) = my(F = factor(n, 10^6)[,1]~); select(q -> q > 1 && q < 10^6, F);
tl(E, Enf, d, P) = my(L = elladd(Enf, P, ellneg(Enf, [w*P[1], P[2]]))); if(L == [0], oo, nfalgtobasis(nfw, L[1]^3/(16*d))[1]);
ey(tL, q) = if(tL == oo, oo, max(0, -valuation(tL, q))/6);

\\ a multiple of P reducing into ker(lambda) at p with nonzero image (x = 0 mod p), else 0
cayleymult(E, P, p) =
{
  my(N = ellcard(ellinit(E, p)), k, Q);
  fordiv(N, k, Q = ellmul(E, P, k);
    if(Q != [0] && valuation(Q[1], p) > 0 && valuation(Q[1]^3/(16*E.a6/16), p) > 0, return(k)));
  0;
}

{
  my(tests = 0, f2 = 0, f3 = 0, minmargin = oo, ncfg = 0, cay = 0);
  forstep(d = -60, 60, 1, if(d == 0 || !issquarefree(abs(d)), next);
    my(E = ellinit([0,0,0,0,16*d]), G = ellrank(E));
    if(G[1] < 2 || #G[4] < 2, next);
    my(Enf = ellinit([0,0,0,0,16*d], nfw), G1 = G[4][1], G2 = G[4][2]);
    forprime(p = 11, 60, if((6*d) % p == 0, next);
      my(k1 = cayleymult(E, G1, p), k2 = cayleymult(E, G2, p), A, B, W, Z, y, Gm, mu, Fl);
      \\ fall back to the formal group (full order) when no Cayley multiple exists
      if(!k1, k1 = ellcard(ellinit(E, p)));
      if(!k2, k2 = ellcard(ellinit(E, p)));
      A = ellmul(E, G1, k1); B = ellmul(E, G2, k2);
      W = [[1,0],[0,1],[1,1],[1,-1],[2,1],[1,2],[3,-1],[-1,3],[2,3]];
      Z = vector(9, c, elladd(E, ellmul(E, A, W[c][1]), ellmul(E, B, W[c][2])));
      if(#select(P -> P == [0], Z), next);
      my(tLs = vector(9, c, tl(E, Enf, d, Z[c])));
      y = vector(9, c, ey(tLs[c], p));
      if(vecmin(y) <= 0, error("F1: nonpositive isogenous depth d=", d, " p=", p));
      cay += #select(c -> valuation(Z[c][1]^3/(16*d), p) > 0, [1..9]);
      ncfg++;
      for(a = 1, 9, for(b = a+1, 9, my(dt = matdet(Mat([W[a]~, W[b]~])));
        if(dt, tests++; if(valuation(dt, p) < min(y[a], y[b]) - vecmin(y), f2++;
          printf("F2 FAIL d=%d p=%d pair %d %d\n", d, p, a, b)))));
      \\ F3
      Gm = matrix(2, 2, i, j, ellheightmatrix(E, [A, B])[i, j]/2);
      mu = qfminim(Gm, , 1, 2)[2];
      my(qs = Set()); for(c = 1, 9, if(tLs[c] != oo, qs = setunion(qs, setunion(sp(numerator(tLs[c])), sp(denominator(tLs[c]))))));
      Fl = sum(i = 1, #qs, my(q = qs[i]); if(q >= 5, log(q)*vecmin(vector(9, c, ey(tLs[c], q))), 0));
      minmargin = min(minmargin, 3*mu - (Fl - 0.677));
      if(3*mu < Fl - 0.677, f3++)));
  printf("configurations %d (rank-two curves 16d, |d| <= 60, good p in [11, 60]); marks with positive Cayley depth %d\n", ncfg, cay);
  printf("F2 determinant filtration: %d independent pairs, %d failures\n", tests, f2);
  printf("F3 isogenous floor: %d failures; min of 3 mu - (F_lambda - 0.677) = %.4f\n", f3, minmargin);
}
