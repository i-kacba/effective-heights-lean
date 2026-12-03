\\ Spherical heights of the 35 non-zero points of E[6] on E: y^2 = x^3 + 16 (short model).
\\ All coordinates are algebraic integers (checked below: the x-polynomial of each exact order is
\\ monic after removing its content, and y^2 = x^3 + 16), so h2(x:y:1) is the Galois average of
\\ log sqrt(1+|x|^2+|y|^2); the maximum over the 35 complex points bounds it from above.
\p 60
E = ellinit([0,0,0,0,16]);
w = E.omega;
best = 0;
for(i=0,5, for(j=0,5, if(i||j, \
  P = ellztopoint(E, (i*w[1]+j*w[2])/6); \
  if(#P==2, v = log(sqrt(1+norm(P[1])+norm(P[2]))); best = max(best, v)))));
print("max over E[6]\\{O} of log sqrt(1+|x|^2+|y|^2) = ", best);
\\ integrality of x for exact orders 2, 3, 6
f2 = elldivpol(E,2); f3 = elldivpol(E,3); f6 = elldivpol(E,6);
g6 = f6 / (f2*f3); g6 = g6/gcd(g6, deriv(g6)) ;
for(k=1,3, my(q=[f2,f3,g6][k]); q = q/content(q); print("order ", [2,3,6][k], ": degree ", poldegree(q), ", monic after content removal: ", abs(pollead(q))==1));
