\\ Input CSV: id, then additive-layout roots (negative entry = minus the missing value).
\\ From this directory: gp -q ranks.gp
default(realprecision, 65);
default(parisize, 64000000);

cube_value(root) = if(root < 0, -root, root^3);

marks(values, roots, omit) = {
  my(points = List(), indices = List());
  for(r = 1, 3, for(c = 1, 3,
    my(rows = setminus([1, 2, 3], [r]), cols = setminus([1, 2, 3], [c]), product, trace);
    if(omit && setsearch(rows, (omit-1)\3+1) && setsearch(cols, (omit-1)%3+1), next);
    product = prod(i = 1, 2, prod(j = 1, 2, roots[rows[i], cols[j]]));
    trace = 2*prod(i = 1, 2, values[rows[i], c]) - sum(j = 1, 3, prod(i = 1, 2, values[rows[i], j]));
    listput(points, [4*product, 4*trace]);
    listput(indices, 3*r+c-3);
  ));
  [Vec(points), Vec(indices)];
};

lookup(table, Q) = {
  my(j = select(k -> table[k] == Q, [1..7]));
  if(!#j, error("noncyclic 7-part"));
  j[1]-1;
};

log_row(E, P, p) = {
  my(projected = apply(Q -> ellmul(E, Q, (p+1)/7), P), generator = [0]);
  foreach(projected, Q, if(Q != [0], generator = Q; break));
  if(generator == [0], return(vector(#P)));
  my(table = vector(7, j, ellmul(E, generator, j-1)));
  apply(Q -> lookup(table, Q), projected);
};

gram_scan(P, B) = {
  my(change, E = ellminimalmodel(ellinit([0,0,0,0,B]), &change), relations = List());
  P = apply(Q -> ellchangepoint(Q, change), P);
  my(n = #P, G = matrix(n,n,i,j,ellheight(E,P[i],P[j])/2));
  my(U = qflll(matconcat([round(10^35*G); matid(n)])));
  for(j = 1, n,
    my(v = U[,j]);
    if(norml2(v) > 10^8 || abs(v~*G*v) > 10^-24, next);
    my(Q = [0]);
    for(i = 1, n, Q = elladd(E, Q, ellmul(E, P[i], v[i])));
    if(elltors(E)[1] > 0 && ellmul(E, Q, elltors(E)[1]) == [0], listput(relations, Vec(v)));
  );
  [vecmin(qfjacobi(G)[1]), Vec(relations)];
};

analyse(line, cohort) = {
  my(id = line[1], h = matrix(3,3,i,j,line[3*i+j-2]));
  my(g = matrix(3,3,i,j,h[(i+j-2)%3+1,(i-j)%3+1]), hole = 0, missing = 1);
  for(i = 1, 3, for(j = 1, 3, if(g[i,j] < 0,
    if(hole, error("two holes"));
    hole = 3*i+j-3; missing = -g[i,j];
  )));
  my(vals = matrix(3,3,i,j,cube_value(g[i,j])), rational = marks(vals, g, hole), known = rational[1]);
  my(entries=vector(9,i,vals[(i-1)\3+1,(i-1)%3+1]));
  if(vecmin(entries)<=0 || #Set(entries)!=9, error("not positive and distinct"));
  my(total=sum(j=1,3,vals[1,j]));
  for(i=1,3,if(sum(j=1,3,vals[i,j])!=total || sum(j=1,3,vals[j,i])!=total,error("not semi-magic")));
  my(B = known[1][2]^2 - known[1][1]^3);
  if(!B || #known != if(hole, 5, 9), error("invalid grid or discriminant"));
  if(!vecmin(apply(Q -> Q[2]^2-Q[1]^3 == B, known)), error("rational mark off curve"));
  my(gram = gram_scan(known, B));
  my(rows = List(), primes = List(), rank = 0, no_torsion_prime = 0);
  forprime(p = 5, 40000,
    if(p%3 != 2 || (B*missing)%p == 0, next);
    if((p+1)%7, if(!no_torsion_prime, no_torsion_prime = p); next);
    my(F = ellinit([0,0,0,0,Mod(B,p)]));
    my(mod_roots = matrix(3,3,i,j,if(g[i,j] < 0, Mod(-g[i,j],p)^lift(1/Mod(3,p-1)), Mod(g[i,j],p))));
    my(P = marks(Mod(1,p)*vals, mod_roots, 0)[1]);
    if(!vecmin(apply(Q -> ellisoncurve(F,Q), P)), error("reduced mark off curve"));
    my(row = log_row(F, P, p), trial = concat(Vec(rows), [row]));
    if(matrank(matrix(#trial,9,i,j,Mod(trial[i][j],7))) > rank,
      listput(rows, row); listput(primes, p); rank++;
    );
    if(rank == 9 && no_torsion_prime, break);
  );
  if(!no_torsion_prime, error("missing torsion certificate"));
  my(fixed = rational[2], fixed_rank = matrank(matrix(#rows,#fixed,i,j,Mod(rows[i][fixed[j]],7))));
  print(cohort, ",", id, ",", fixed_rank, ",", rank, ",", precision(gram[1], 8), ",", no_torsion_prime, ",\"", Vec(primes), "\",\"", gram[2], "\"");
};

run(filename, cohort) = {
  foreach(readstr(filename), line, analyse(apply(eval, strsplit(line, ",")), cohort));
};

print("cohort,id,rational_lower_rank,full_lower_rank,least_gram_eigenvalue,no_7_torsion_prime,rank_primes,certified_lll_relations");
run("archive.csv", "archive227");
run("archive400.csv", "archive400");
run("small.csv", "small");
quit;
