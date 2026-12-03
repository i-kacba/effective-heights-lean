\\ Exact certificate for the four step curves in the square-board example.
bit(a,p) = (1-kronecker(a,p))/2;

monsky_nullity(n) = {
  my(p = select(q -> q > 2, Vec(factor(n)[,1])), t = #p);
  my(A = matrix(t,t,i,j,if(i == j, 0, bit(p[j],p[i]))));
  for(i = 1, t, A[i,i] = sum(j = 1, t, A[i,j]));
  my(D2 = matdiagonal(apply(q -> bit(2,q), p)));
  my(Dn2 = matdiagonal(apply(q -> bit(-2,q), p)));
  my(Dn1 = matdiagonal(apply(q -> bit(-1,q), p)));
  my(M = if(n%2, matconcat([D2,A+D2;A+Dn2,D2]), matconcat([D2,A+D2;A~+D2,Dn1])));
  2*t-matrank(Mod(1,2)*M)
};

squareclass(x) = core(numerator(x)*denominator(x));

verify(n,P,Q) = {
  my(E = ellinit([0,0,0,-n^2,0]), nullity = monsky_nullity(n));
  if(nullity != 2 || !ellisoncurve(E,P) || !ellisoncurve(E,Q), error("curve certificate",n));
  my(pairs = concat([[-1,-n],[n,2]], apply(R -> [squareclass(R[1]),squareclass(R[1]-n)],[P,Q])));
  for(mask = 1, 15,
    my(product = vector(2,i,prod(j = 1, 4, if(bittest(mask,j-1),pairs[j][i],1))));
    if(issquare(product[1]) && issquare(product[2]), error("Kummer dependence",n));
  );
  print([n,ellrootno(E),nullity,pairs[3..4]])
};

verify(65,[-25,300],[-16,252]);
verify(226,[-98,2016],[6498,523488]);
verify(161,[-63,1176],[289,4080]);
verify(291,[-3,504],[2883,154008]);
quit;
