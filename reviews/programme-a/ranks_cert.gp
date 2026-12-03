\\ PARI/GP functions used by ranks_check.py (referee replay of rank certificates).
markset(g, m, t) = {
  \\ g: 3x3 semi-magic roots with one negative entry marking the hole (value m).
  my(val = matrix(3,3,i,j, if(g[i,j] < 0, m, g[i,j]^3)));
  my(rt = matrix(3,3,i,j, if(g[i,j] < 0, t, g[i,j])));
  my(P = vector(9), rational = vector(9));
  for(r = 1, 3, for(c = 1, 3,
    my(rr = setminus([1,2,3],[r]), cc = setminus([1,2,3],[c]), x, y, colv);
    x = 4*rt[rr[1],cc[1]]*rt[rr[1],cc[2]]*rt[rr[2],cc[1]]*rt[rr[2],cc[2]];
    colv = (k -> val[rr[1],k]*val[rr[2],k]);
    y = 4*(colv(c) - colv(cc[1]) - colv(cc[2]));
    P[3*r+c-3] = [x, y];
    rational[3*r+c-3] = !(g[rr[1],cc[1]] < 0 || g[rr[1],cc[2]] < 0 || g[rr[2],cc[1]] < 0 || g[rr[2],cc[2]] < 0);
  ));
  [P, rational, val];
}

cert(g, m, primes, p0) = {
  my(K = nfinit(y^3 - m), t = Mod(y, y^3 - m), data = markset(g, m, t));
  my(P = data[1], rational = data[2], val = data[3]);
  \\ sanity: semi-magic, positive, distinct
  my(s = sum(j=1,3,val[1,j]));
  for(i=1,3, if(sum(j=1,3,val[i,j]) != s || sum(j=1,3,val[j,i]) != s, error("not semi-magic")));
  if(#Set(concat(Vec(val))) != 9 || vecmin(concat(Vec(val))) <= 0, error("not positive distinct"));
  \\ common curve y^2 = x^3 + B with rational B
  my(B = simplify(lift(P[1][2]^2 - P[1][1]^3)));
  for(i=1,9, if(simplify(lift(P[i][2]^2 - P[i][1]^3)) != B, error("mark off curve")));
  if(type(B) != "t_INT" || !B, error("bad B"));
  my(rows = List());
  foreach(primes, p,
    my(dec = select(pr -> pr.f == 1, idealprimedec(K, p)));
    if(#dec != 1, error("expected a unique degree-one prime above ", p));
    my(modpr = nfmodprinit(K, dec[1]));
    my(E = ellinit([0,0,0,0,Mod(B,p)]), N = ellcard(E));
    if(N != p+1 || N % 7, error("bad group order at ", p));
    my(Q = vector(9, i, [Mod(simplify(nfmodpr(K, lift(P[i][1]), modpr).pol), p), Mod(lift(P[i][2]), p)]));
    for(i=1,9, if(!ellisoncurve(E, Q[i]), error("reduced mark off curve")));
    Q = apply(R -> ellmul(E, R, N/7), Q);
    my(gen = 0);
    for(i=1,9, if(Q[i] != [0], gen = Q[i]; break));
    my(row = vector(9));
    if(gen != 0,
      my(tab = vector(7, k, ellmul(E, gen, k-1)));
      row = vector(9, i, my(k = select(z -> tab[z] == Q[i], [1..7])); if(#k != 1, error("log")); k[1]-1));
    listput(rows, row));
  my(Mrows = matrix(#rows, 9, i, j, rows[i][j]));
  my(full = matrank(Mod(Mrows, 7)));
  my(ratcols = select(i -> rational[i], [1..9]));
  my(rat = matrank(Mod(vecextract(Mrows, "..", ratcols), 7)));
  \\ torsion prime
  if(!isprime(p0) || (6*B*m) % p0 == 0, error("bad torsion prime"));
  my(dec0 = select(pr -> pr.f == 1, idealprimedec(K, p0)));
  if(!#dec0, error("no degree-one prime above p0"));
  my(N0 = ellcard(ellinit([0,0,0,0,Mod(B,p0)])));
  [full, rat, #ratcols, N0 % 7 != 0, B];
}
