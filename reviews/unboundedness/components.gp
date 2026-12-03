\\ Emit the identity components (and two torsion components) of the relation curves on the chart c = 1,
\\ for the referee's Singular genus check.  Own group law; factors are over Q, saturated by abcD.
\\ Run: gp -fq components.gp > components.sing ; Singular -q components.sing
Dl(a,b,c) = (a^3-b^3-c^3)^2 - 4*b^3*c^3;
marks(a,b,c) = [[4*b*c, 4*(a^3-b^3-c^3)], [4*c*a, 4*(b^3-c^3-a^3)], [4*a*b, 4*(c^3-a^3-b^3)]];
add(P,Q) = { my(l, x3);
  if(#P==1, return(Q)); if(#Q==1, return(P));
  if(P[1]==Q[1], if(P[2]==-Q[2], return([0])); l=3*P[1]^2/(2*P[2]), l=(Q[2]-P[2])/(Q[1]-P[1]));
  x3=l^2-P[1]-Q[1]; [x3, l*(P[1]-x3)-P[2]]; }
mul(n,P) = { my(R=[0], Q=P); if(n<0, Q=[P[1],-P[2]]; n=-n);
  while(n, if(n%2, R=add(R,Q)); n\=2; if(n, Q=add(Q,Q))); R; }
homog(f) = { my(d=0, g); \\ homogenise a polynomial in a,b with respect to c
  g = substvec(f, ['a,'b], ['a/'c, 'b/'c]); d = poldegree(subst(subst(f,'a,'t*'a),'b,'t*'b),'t); numerator(g*'c^d); }
pieces(f) = { my(F=factor(f), out=List(), bnd=['a,'b,Dl('a,'b,1)]);
  for(i=1,#F~, my(g=F[i,1]); if(poldegree(g,'a)+poldegree(g,'b)==0, next);
    my(skip=0); foreach(bnd, h, if(h % g == 0, skip=1)); if(!skip, listput(out, [g, F[i,2]])));
  Vec(out); }
{
  my(M=marks('a,'b,1), jobs=[[[-1,-1,1],"id"],[[-2,0,1],"id"],[[-2,-1,0],"id"],[[-2,-1,-1],"id"],[[-2,-1,1],"id"],
       [[-2,1,1],"id"],[[-2,-2,-1],"id"],[[-2,-2,1],"id"],[[-2,-1,2],"id"],[[-1,-1,0],"ord2"],[[-1,-1,1],"ord2"],[[-1,-1,0],"ord3x0"]]);
  print("LIB \"normal.lib\"; LIB \"absfact.lib\";");
  print("ring R=0,(a,b,c),dp;");
  print("proc report(string name, poly f) {");
  print("  def A = absFactorize(f); setring A; int na = absolute_factors[4]; setring R;");
  print("  print(name + \"  degree \" + string(deg(f)) + \"  absolute components \" + string(na) + \"  geometric genus \" + string(genus(ideal(f)))); }");
  foreach(jobs, J,
    my(v=J[1], Q=[0], f);
    for(i=1,3, if(v[i], Q=add(Q, mul(v[i], M[i]))));
    f = if(J[2]=="id", denominator(Q[1]), if(J[2]=="ord2", numerator(Q[2]), numerator(Q[1])));
    foreach(pieces(f), P,
      my(h=homog(P[1]));
      print("report(\"", J[2], " ", v, " mult ", P[2], "\", ", h, ");")));
  print("quit;");
}
