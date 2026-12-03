\\ Certificate for the class numbers used in the five rank bounds.
default(nbthreads, 1);
K = bnfinit(y^2+1);
check_ray(p) = {
  my(e = (p-1)/4, ideal = idealprimedec(K,p)[1], R, f, L, h, c);
  R = bnrinit(K,ideal,1);
  f = bnrclassfield(R,,2);
  L = bnfinit(f,1);
  h = L.no;
  c = bnfcertify(L);
  if(poldegree(f)!=2*e || abs(L.disc)!=4^e*p^(e-1) || !c, error("uncertified ",p));
  print(p," class number ",h," cyclic factors ",L.cyc," certified ",c);
};
for(j=1,3,check_ray([29,37,41][j]));
