\\ From the repository root, GP 2.17 or newer.
default(nbthreads, 1);
default(parisize, 64000000);
default(parisizemax, 256000000);
default(factor_proven, 1);
rank_cache = Map();

heron(x,y,z) = (x+y+z)^2-4*(x*y+y*z+z*x);
disc(triple) = heron(triple[1], triple[2], triple[3]);
cube_value(root) = if(root < 0, -root, root^3);
curve(d) = ellinit([0,0,0,0,16*d]);

root2(d) = {
  my(e = valuation(d,2), u = d/2^e);
  if((e+4)%2 == 0 && (e+4)%6 != 4, -1, kronecker(-1, u%4))
};

root3(d) = {
  my(e = valuation(d,3), u = 16*d/3^e);
  if(((e == 1 || e == 2) && u%3 == 1)
      || ((e == 4 || e == 5) && u%3 == 2)
      || (e == 0 && (u%9 == 5 || u%9 == 7))
      || (e == 3 && (u%9 == 2 || u%9 == 4)), -1, 1)
};

root_tame(p,e) = if(e%6 == 0, 1, if(e%2, kronecker(-1,p), kronecker(-3,p)));

signs(E,d,f) = {
  my(w2 = root2(d), w3 = root3(d), tame = 1);
  if(w2 != ellrootno(E,2) || w3 != ellrootno(E,3), error("wild sign ", d));
  for(i = 1, matsize(f)[1],
    my(p = f[i,1], e = f[i,2]%6, w);
    if(p <= 3, next);
    w = root_tame(p,e);
    if(w != ellrootno(E,p), error("tame sign ", [d,p]));
    tame *= w;
  );
  my(w = -w2*w3*tame);
  if(w != ellrootno(E), error("global sign ", d));
  [w,w2,w3,tame]
};

csv(row) = print(strjoin(apply(x -> Str(x), row), ","));

archive_marks(h, values, missing, s) = {
  my(known = List());
  for(r = 1, 3, for(c = 1, 3,
    my(rows = setminus([1,2,3], [r]), cols = setminus([1,2,3], [c]), product, trace);
    if(setsearch(rows, (missing-1)\3+1) && setsearch(cols, (missing-1)%3+1), next);
    product = prod(i = 1, 2, prod(j = 1, 2, h[rows[i],cols[j]]));
    trace = 2*prod(i = 1, 2, values[rows[i],c]) - sum(j = 1, 3, prod(i = 1, 2, values[rows[i],j]));
    listput(known, [4*product/s^2, 4*trace/s^3]);
  ));
  Vec(known)
};

archive_row(line, cohort) = {
  my(roots = matrix(3,3,i,j,line[3*i+j-2]));
  my(h = matrix(3,3,i,j,roots[(i+j-2)%3+1,(i-j)%3+1]));
  my(values = apply(cube_value, h), missing = 0);
  for(i = 1, 3, for(j = 1, 3, if(h[i,j] < 0,
    if(missing, error("multiple holes"));
    missing = 3*i+j-3;
  )));
  if(!missing, error("missing hole"));
  my(D = disc(vector(3,j,values[1,j]*values[2,j])), f = factor(abs(D)));
  my(s = prod(i=1,matsize(f)[1], f[i,1]^(f[i,2]\6)), d = D/s^6);
  for(i = 1, 3,
    my(other = setminus([1,2,3],[i]));
    if(D != disc(vector(3,j,values[other[1],j]*values[other[2],j])), error("row invariant"));
    if(D != disc(vector(3,j,values[j,other[1]]*values[j,other[2]])), error("column invariant"));
  );
  my(E = curve(d), P = archive_marks(h,values,missing,s));
  if(#P != 5 || !vecmin(apply(Q->ellisoncurve(E,Q),P)), error("archive marks ",line[1]));
  my(w = signs(E,d,f), R = [-1,-1,-1], state = "ok");
  my(saved);
  if(mapisdefined(rank_cache,d,&saved),
    [R,state] = saved
  ,
    alarm(1);
    iferr(
      R = ellrank(E,0,P),
      err,
      R = [-1,-1,-1];
      if(errname(err) == "e_ALARM", state = "time_limit",
        if(errname(err) == "e_STACK", state = "stack_limit", error(err)))
    );
    alarm();
    mapput(rank_cache,d,[R[1..3],state]);
  );
  csv(concat([cohort,line[1],d],concat(w,concat(R[1..3],[state]))));
};

print("cohort,id,d,w,w2,w3,w_tame,pari_lower,pari_upper,pari_sha2_quotient_dim,status");
{
for(d = -200, 200,
  if(!d, next);
  my(f = factor(abs(d)));
  if(matsize(f)[1] && vecmax(f[,2]) >= 6, next);
  my(E = curve(d), R = ellrank(E), w = signs(E,d,f));
  csv(concat(["small_class",d,d],concat(w,concat(R[1..3],["ok"]))));
);
foreach(readstr("barrier/programme-a/archive.csv"), line,
  archive_row(apply(eval, strsplit(line, ",")), "archive227")
);
foreach(readstr("barrier/programme-a/archive400.csv"), line,
  archive_row(apply(eval, strsplit(line, ",")), "archive400")
);
}
quit;
