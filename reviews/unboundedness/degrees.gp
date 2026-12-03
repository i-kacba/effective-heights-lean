\\ Referee check of the plane degrees of the relation fibres (classical/packet-rank2, section 1):
\\   identity d0 = |lam|^2 - 1, exact order two 3|lam|^2, order three with x = 0: 2|lam|^2,
\\   order three with x != 0: 6|lam|^2 (all with multiplicities, axes retained, D removed).
\\ Method: restrict to a random rational line s -> (a,b,c) and count zeros/poles exactly in Q(s).
\\ Run: gp -fq degrees.gp
setrand(7);
Dl(a,b,c) = (a^3-b^3-c^3)^2 - 4*b^3*c^3;
marks(a,b,c) = [[4*b*c, 4*(a^3-b^3-c^3)], [4*c*a, 4*(b^3-c^3-a^3)], [4*a*b, 4*(c^3-a^3-b^3)]];
add(P,Q) = { my(l, x3);
  if(#P==1, return(Q)); if(#Q==1, return(P));
  if(P[1]==Q[1], if(P[2]==-Q[2], return([0])); l=3*P[1]^2/(2*P[2]), l=(Q[2]-P[2])/(Q[1]-P[1]));
  x3=l^2-P[1]-Q[1]; [x3, l*(P[1]-x3)-P[2]]; }
mul(n,P) = { my(R=[0], Q=P); if(n<0, Q=[P[1],-P[2]]; n=-n);
  while(n, if(n%2, R=add(R,Q)); n\=2; if(n, Q=add(Q,Q))); R; }
\\ degree of a polynomial after removing every irreducible factor that divides Dd; also parity flag
stripdeg(f, Dd) = { my(F=factor(f), d=0, even=1);
  for(i=1,#F~, if(poldegree(F[i,1])==0, next); if(Dd % F[i,1] == 0, next);
    d += poldegree(F[i,1])*F[i,2]; if(F[i,2]%2, even=0));
  [d, even]; }
{
  my(words=List());
  forvec(v=vector(3,i,[-3,3]), if(gcd(v)==1,
     my(s=vecsort(v), t=vecsort(-v)); if(lex(s,t)<=0 && s==v, listput(words, v))));
  my(bad=0);
  for(trial=1,3,
    my(r);
    \\ the point at s = infinity is (r2:r4:r6); keep it off the axes and off a = b, b = c, a = c
    until(r[2]*r[4]*r[6]!=0 && #Set(abs([r[2],r[4],r[6]]))==3, r=vector(6,i,random(41)-20));
    my( L=[r[1]+r[2]*'s, r[3]+r[4]*'s, r[5]+r[6]*'s], Dd=Dl(L[1],L[2],L[3]),
       M=marks(L[1],L[2],L[3]));
    print("line ", L);
    foreach(Vec(words), v,
      my(Q=[0], n2=norml2(v), x, y, id, o2, o3a, o3b);
      for(i=1,3, if(v[i], Q=add(Q, mul(v[i], M[i]))));
      x=Q[1]; y=Q[2];
      id  = stripdeg(denominator(x), Dd);
      o2  = stripdeg(numerator(y), Dd);
      o3a = stripdeg(numerator(x), Dd);
      o3b = stripdeg(numerator(x^3 + 4*16*Dd), Dd);
      my(ok = (id[1]==2*(n2-1) && id[2] && o2[1]==3*n2 && o3a[1]==2*n2 && o3b[1]==6*n2));
      if(!ok, bad++);
      print1(v, ":", if(ok,"ok",Str("FAIL ",[id[1]/2,o2[1],o3a[1],o3b[1]])), "  ")));
  print(); print(if(bad, Str("FAILURES: ",bad), "all degree formulas confirmed for |lam|_inf <= 3"));
}
