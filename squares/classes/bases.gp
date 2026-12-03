\\ Recompute rank intervals and generators. The Python certificate checks the
\\ interval closures, the saturation index bound and agreement with the census.
default(nbthreads, 1);
basis(n) = {
  my(E = ellinit([0,0,0,-n^2,0]), R = ellrank(E), W = R[4]);
  my(lo = R[1], hi = R[2]);
  if(lo == hi && lo > 0 && lo <= 2,
    foreach([2,4,8,16], effort,
      if(#W < lo, W = ellrank(E, effort, W)[4]);
    );
    if(lo == 1 && #W == 0, W = [ellheegner(E)]);
    if(#W != lo, error("missing independent generators at ", n));
    W = ellsaturation(E, W, 31);
  );
  print([n,lo,hi,R[3],apply(P -> apply(x -> Str(x), P), W)]);
};
for(n = 1, 1000, if(issquarefree(n), basis(n)));
quit;
