\\ Exact rational functions of the generator ratio t on the generic gap.
default(nbthreads, 1);
g = 1-t^3;
E = ellinit([0,0,0,0,-432*g^2]);
P = [12*g/(1-t),36*g*(1+t)/(1-t)];

reading(k) = {
  my(Q = ellmul(E,P,k));
  [(Q[2]-36*g)/(6*Q[1]), (Q[2]+36*g)/(6*Q[1])];
};

stripdegree(a,b,c) = {
  my(f = concat([reading(a), reading(b), reading(c)]), D = 1, common);
  for(i=1,#f, D = lcm(D,denominator(f[i])));
  f = apply(q -> simplify(q*D), f);
  common = f[1];
  for(i=2,#f, common = gcd(common,f[i]));
  vecmax(apply(q -> poldegree(q/common), f));
};

expected(a,b,c) = a^2+b^2+c^2-gcd(a,b)^2-gcd(b,c)^2-gcd(a,c)^2+gcd(a,gcd(b,c))^2;
mapdegree(f) = max(poldegree(numerator(f)),poldegree(denominator(f)));
ratio(k) = {my(Q=reading(k)); Q[1]/Q[2]};

perpendicular(a,b,i,j) = {
  my(p=reading(a), q=reading(b), f=p[1]/q[1], h=p[2]/q[2], d=mapdegree(f));
  my(left=subst(ratio(j),t,f), right=subst(ratio(i),t,h));
  if(subst(f,t,1/t)!=h || d<=0 || d>a^2+b^2, error("row inversion"));
  if(mapdegree(left)!=j^2*d || mapdegree(right)!=i^2*d, error("composition degree"));
  if(left==right, error("identical perpendicular maps"));
  print([a,b,i,j]," perpendicular degrees ",[mapdegree(left),mapdegree(right)]);
};

{for(a=1,4,for(b=a+1,5,for(c=b+1,6,
  if(stripdegree(a,b,c)!=expected(a,b,c) || stripdegree(a,-b,c)!=expected(a,b,c),
    error("strip degree")))));
};
for(i=1,4,w=[[1,2,3],[1,2,4],[1,3,4],[2,3,4]][i]; print(w," ",call(stripdegree,w)));
for(i=1,3,w=[[1,2,1,2],[1,-3,2,-3],[-2,3,-1,2]][i]; call(perpendicular,w));
quit();

