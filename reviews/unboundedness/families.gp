\\ Independent referee check of the packet-rank2 families (exact, over Q(t)).
\\ Run: gp -fq families.gp
\\ Own implementation of the chord-tangent law on y^2 = x^3 + k, k = 16 D.

Dl(a,b,c) = (a^3-b^3-c^3)^2 - 4*b^3*c^3;
marks(a,b,c) = [[4*b*c, 4*(a^3-b^3-c^3)], [4*c*a, 4*(b^3-c^3-a^3)], [4*a*b, 4*(c^3-a^3-b^3)]];

\\ points are [x,y] or [0] for O
add(P,Q) = {
  my(l, x3);
  if(#P==1, return(Q)); if(#Q==1, return(P));
  if(P[1]==Q[1],
     if(P[2]==-Q[2], return([0]));
     l = 3*P[1]^2/(2*P[2]),
     l = (Q[2]-P[2])/(Q[1]-P[1]));
  x3 = l^2 - P[1] - Q[1];
  [x3, l*(P[1]-x3) - P[2]];
}
neg(P) = if(#P==1, P, [P[1], -P[2]]);
mul(n,P) = {
  my(R=[0], Q=P);
  if(n<0, Q=neg(P); n=-n);
  while(n, if(n%2, R=add(R,Q)); n\=2; if(n, Q=add(Q,Q)));
  R;
}
comb(v,M) = { my(R=[0]); for(i=1,3, if(v[i], R=add(R, mul(v[i], M[i])))); R; }

check(name, L, v, want) = {
  my(a=L[1], b=L[2], c=L[3], M=marks(a,b,c), k=16*Dl(a,b,c), Q, ok);
  \\ the marks lie on y^2 = x^3 + k identically
  for(i=1,3, if(M[i][2]^2 - M[i][1]^3 - k != 0, error("mark not on curve ", name)));
  Q = comb(v, M);
  if(want=="O", ok = (#Q==1),
     ok = (#Q==2 && Q[1]==0));   \\ "x0": x = 0, a point of order 3
  print(name, "  word ", v, "  result ", want, "  ", if(ok,"OK","FAIL"),
        "   D = ", factor(Dl(a,b,c)));
  if(!ok, error(name));
}

\\ 0. chord abscissa: x(P_a+P_b) = 4(T^2 - c^3(a+b))/c^2 identically in a,b,c
{
  my(M=marks(a,b,c), Q=add(M[1],M[2]), T=a^2+a*b+b^2);
  if(Q[1] != 4*(T^2-c^3*(a+b))/c^2, error("chord"));
  print("chord abscissa x(Pa+Pb) = 4(T^2-c^3(a+b))/c^2 : OK");
}

\\ 1. the four exact families (u,v) -> (t,1)
check("conic c(a+b)=T     ", [t*(t+1), t+1, t^2+t+1], [1,1,-1], "O");
check("conic T=c^2        ", [2*t-1, 1-t^2, t^2-t+1], [-2,-2,1], "O");
check("cubic (a-c)^2(a+2c)=b^3", [t^3+2, 3*t, t^3-1], [-2,0,1], "O");
check("line a=b+c         ", [t+1, t, 1], [-2,1,1], "O");
\\ 2. the two torsion families (relation value of order 3, x = 0)
check("cubic b^3=(a-c)^2(a+c)", [t^3+1, 2*t, t^3-1], [-1,0,1], "x0");
\\ quartic T^2=(a+b)c^3 via Y^2 = X^3 - 48: line (8+2Y : 8-2Y : X^2); check on the curve
{
  my(X='X, Y='Y, a=8+2*Y, b=8-2*Y, c=X^2, M=marks(a,b,c), Q=add(M[1],M[2]), T=a^2+a*b+b^2, num);
  \\ x(Pa+Pb) = 4(T^2-(a+b)c^3)/c^2 ; reduce numerator modulo Y^2 - X^3 + 48
  num = T^2 - (a+b)*c^3;
  if(Mod(num, Y^2-(X^3-48)) != 0, error("quartic"));
  print("quartic T^2=(a+b)c^3 on Y^2=X^3-48, word [1,1,0]: x(Pa+Pb)=0 on the curve : OK");
  \\ the point (4,4) and its 6th multiple give the line quoted in the report
  my(E=ellinit([0,0,0,0,-48]), G=[4,4], P6=ellmul(E,G,6), L=[8+2*P6[2], 8-2*P6[2], P6[1]^2]);
  L = L/content(L); print("6*(4,4) -> primitive line ", L);
  print("  2*(4,4) = ", ellmul(E,G,2), "  ellorder((4,4)) = ", ellorder(E,G));
  print("  #E(F_29) = ", ellcard(ellinit([0,-48],29)), "  #E(F_89) = ", ellcard(ellinit([0,-48],89)));
}
