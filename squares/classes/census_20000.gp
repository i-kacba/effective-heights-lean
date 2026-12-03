\\ PARI 2.17. Run from the repository root. Output is one JSON row per class.
default(nbthreads, 1);
bit(a,p) = (1-kronecker(a,p))/2;

monsky_nullity(n) = {
  my(p = select(q -> q > 2, Vec(factor(n)[,1])), t = #p);
  if(!t, return(0));
  my(A = matrix(t,t,i,j,if(i == j, 0, bit(p[j],p[i]))));
  for(i = 1, t, A[i,i] = sum(j = 1, t, A[i,j]));
  my(D2 = matdiagonal(apply(q -> bit(2,q), p)));
  my(Dn2 = matdiagonal(apply(q -> bit(-2,q), p)));
  my(Dn1 = matdiagonal(apply(q -> bit(-1,q), p)));
  my(M = if(n%2, matconcat([D2,A+D2;A+Dn2,D2]), matconcat([D2,A+D2;A~+D2,Dn1])));
  2*t-matrank(Mod(1,2)*M)
};

{
my(first = if(type(getenv("SQUARE_CENSUS_FIRST"))=="t_STR", eval(getenv("SQUARE_CENSUS_FIRST")), 5001));
my(last = if(type(getenv("SQUARE_CENSUS_LAST"))=="t_STR", eval(getenv("SQUARE_CENSUS_LAST")), 20000));
for(n = first, last,
  if(!issquarefree(n), next);
  my(E = ellinit([0,0,0,-n^2,0]), nu = monsky_nullity(n));
  my(R = ellrank(E), W = []);
  if(R[2] >= 3 && #R[4] < R[2], R = ellrank(E,4,R[4]));
  if(R[2] != nu-R[3], error("disagreement between Monsky and PARI at ",n));
  if(R[1] >= 3 && R[1] == R[2],
    W = ellsaturation(E, R[4], 31);
    if(#W != R[1], error("basis size at ",n));
  );
  print([n,nu,ellrootno(E),R[1],R[2],R[3],apply(p -> apply(x -> Str(x), p), W)]);
);
}
quit;
