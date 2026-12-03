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
for(n = 1, 1000,
  if(!issquarefree(n), next);
  my(E = ellinit([0,0,0,-n^2,0]), nu = monsky_nullity(n));
  my(R = ellrank(E), basis = []);
  if(R[2] != nu-R[3], error("disagreement between Monsky and PARI at ",n));
  if(n <= 300 && R[1] == 2 && R[2] == 2,
    if(#R[4] != 2, R = ellrank(E,2,R[4]));
    if(#R[4] == 2,
      basis = apply(p -> apply(x -> Str(x), p), ellsaturation(E,R[4],31))
    );
  );
  print([n,nu,ellrootno(E),R[1],R[2],R[3],basis]);
);
}
quit;
