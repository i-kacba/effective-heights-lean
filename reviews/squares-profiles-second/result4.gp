\\ Second referee, result 4: replay of the three-column quadratic-unit test on the two-support
\\ profiles of norm at most 74, from the definitions (descent.gp).  The authors' table is read
\\ only as data: the three coefficient magnitudes of each row and the prime it claims as first
\\ obstruction (last column), which is compared with the prime found here.
\\ Run from this directory:  gp -fq -s 1G result4.gp < /dev/null
read("descent.gp");
PMAX = 307;
lines = readstr("../../squares/profiles/two-support-74.csv");
rows = List();
{for(k = 2, #lines,
  my(f = strsplit(lines[k], ","), c = [eval(f[1]), eval(f[2]), eval(f[3])], cl = f[#f]);
  my(cm = f[#f - 1]);
  listput(rows, [c, if(cl == "", 0, eval(cl)), if(cm == "", 0, eval(cm))]));}
print(#rows, " rows read (each profile with its end-for-end reversal)");

\\ canonical work items: decode() of a row and of its reversal coincide up to the order of
\\ the two multiples in the endpoint case; keep one item per [kind, m1, m2] with m1, m2 as decoded.
items = Map(); keys = List();
{foreach(rows, rw,
  my(D = decode(rw[1]), key = [D[1], D[2], D[3]]);
  if(D[1] == 2 && D[2] > D[3], key = [2, D[3], D[2]]);   \\ endpoint: symmetric under exchange (U <-> V)
  if(!mapisdefined(items, key), mapput(items, key, 1); listput(keys, key)));}
print(#keys, " distinct placed pairs [kind, m1, m2] (kind 1 adjacent: centre multiple, outer multiple; kind 2: endpoints)");

\\ step 1: the dyadic unit
state = Map();   \\ key -> [unit, first obstruction or 0, first obstruction of the middle-unit variant or 0]
{foreach(keys, key,
  my(c = if(key[1] == 1, [0, key[3], key[2]], [key[3], 0, key[2]]), D = decode(c), un);
  if([D[1], D[2], D[3]] != key, error("decode mismatch"));
  un = if(key[1] == 1, dyadic_adj(D[4], D[5]), dyadic_end(D[4], D[5]));
  if(#un > 1, error("dyadic unit not unique"));
  mapput(state, key, if(#un == 0, [0, 2, 2], [un[1], 0, 0])));}
print("dyadic failures: ", #select(key -> mapget(state, key)[2] == 2, Vec(keys)));

\\ step 2: odd primes 5..PMAX
log_ = List();
{forprime(p = 5, PMAX,
  my(live = select(key -> mapget(state, key)[2] == 0 || mapget(state, key)[3] == 0, Vec(keys)), needed, VAL);
  if(#live == 0, break);
  needed = Set(concat(apply(key -> [key[2], key[3]], live)));
  VAL = values_mod_p(p, needed);
  foreach(live, key,
    my(st = mapget(state, key));
    if(st[2] == 0 && #survivors(p, VAL, key[1], key[2], key[3], st[1], 3) == 0,
      st[2] = p; listput(log_, [key, p, #admissible(p)]));
    if(st[3] == 0 && #survivors(p, VAL, key[1], key[2], key[3], st[1], 2) == 0, st[3] = p);
    mapput(state, key, st)));}

\\ report
hist = Map();
{foreach(keys, key, my(f = mapget(state, key)[2]); mapput(hist, f, if(mapisdefined(hist, f), mapget(hist, f), 0) + 1));}
print("first obstruction : number of placed pairs  (0 = survives every prime 5..", PMAX, ")");
{my(ks = vecsort(Vec(hist))); foreach(ks, f, print("  ", f, " : ", mapget(hist, f)));}
nexcl = #select(key -> mapget(state, key)[2] != 0, Vec(keys));
print("excluded: ", nexcl, " of ", #keys, "; surviving: ", #keys - nexcl);

\\ the authors' "middle-column unit" variant: three rational squares, the unit in the middle column only
hist2 = Map();
{foreach(keys, key, my(f = mapget(state, key)[3]); mapput(hist2, f, if(mapisdefined(hist2, f), mapget(hist2, f), 0) + 1));}
print("middle-column-unit variant, first obstruction : number of placed pairs");
{my(ks = vecsort(Vec(hist2))); foreach(ks, f, print("  ", f, " : ", mapget(hist2, f)));}
{my(bad = 0);
 foreach(rows, rw,
   my(D = decode(rw[1]), key = [D[1], D[2], D[3]]);
   if(D[1] == 2 && D[2] > D[3], key = [2, D[3], D[2]]);
   if(mapget(state, key)[3] != rw[3], bad++; print("DIFFERENCE (variant) at ", rw[1], ": table ", rw[3], ", here ", mapget(state, key)[3])));
 print("rows compared with the table's first middle-column obstruction: ", #rows, ", differences: ", bad);}

\\ comparison with the first-obstruction prime recorded in the authors' table, row by row
{my(bad = 0, tot = 0);
 foreach(rows, rw,
   my(D = decode(rw[1]), key = [D[1], D[2], D[3]]);
   if(D[1] == 2 && D[2] > D[3], key = [2, D[3], D[2]]);
   tot++;
   if(mapget(state, key)[2] != rw[2], bad++; print("DIFFERENCE at ", rw[1], ": table ", rw[2], ", here ", mapget(state, key)[2])));
 print("rows compared with the table's first three-column obstruction: ", tot, ", differences: ", bad);}

print("excluded placed pairs with the obstructing prime and the number of admissible discs all of which fail:");
{foreach(keys, key, my(st = mapget(state, key));
   if(st[2] == 2, print("  ", if(key[1] == 1, [0, key[3], key[2]], [key[3], 0, key[2]]), "  dyadic (no unit class is compatible modulo 8)")));
 foreach(log_, e, my(key = e[1]); print("  ", if(key[1] == 1, [0, key[3], key[2]], [key[3], 0, key[2]]), "  p = ", e[2], ", discs tested ", e[3], ", unit ", mapget(state, key)[1]));}
print("surviving placed pairs: ", apply(key -> if(key[1] == 1, [0, key[3], key[2]], [key[3], 0, key[2]]), select(key -> mapget(state, key)[2] == 0, Vec(keys))));
quit;
