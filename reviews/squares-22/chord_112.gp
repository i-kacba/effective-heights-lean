\\ The two chord identities behind the exclusion of the relation profile (1,1,2), as polynomial identities.
\\ Run:  gp -q -f reviews/squares-22/chord_112.gp < /dev/null
\\ On y^2 = x^3 - D^2 x take P = (u, yP), Q = (v, yQ);  X(P +- Q) = (B -+ C)/(u-v)^2,
\\ B = (u+v)(uv - D^2), C = 2 yP yQ.  Put z = v/u, k = D/u.
{
  my(u = 'u, v = 'v, D = 'D, B, C2, z, k, lhs, rhs, ok = 1, E, P, Q, S, T);
  B = (u+v)*(u*v - D^2); C2 = 4*u*(u^2-D^2)*v*(v^2-D^2);        \\ C^2
  z = v/u; k = D/u;
  \\ Case 1: X(P+Q) + X(P-Q) = 2u   <=>   B = u (u-v)^2   <=>   z(3 - k^2) = 1 + k^2
  lhs = (B - u*(u-v)^2)/u^3; rhs = z*(3 - k^2) - (1 + k^2);
  ok = ok && (lhs == rhs);
  \\ Case 2: 2 X(P+Q) = u + X(P-Q)   <=>   B - u(u-v)^2 = 3C   =>   [z(3-k^2) - (1+k^2)]^2 = 36 z (1-k^2)(z^2-k^2)
  lhs = 9*C2/u^6; rhs = 36*z*(1 - k^2)*(z^2 - k^2);
  ok = ok && (lhs == rhs);
  \\ the chord formula itself, on numerical points
  E = ellinit([-34^2, 0]); P = ellmul(E, [-16, 120], 2); Q = ellmul(E, [-2, 48], 2);
  S = elladd(E, P, Q); T = ellsub(E, P, Q);
  ok = ok && (S[1] + T[1] == 2*(P[1]+Q[1])*(P[1]*Q[1] - 34^2)/(P[1]-Q[1])^2);
  ok = ok && (S[1]*T[1] == ((P[1]+Q[1])^2*(P[1]*Q[1] - 34^2)^2 - 4*P[2]^2*Q[2]^2)/(P[1]-Q[1])^4);
  \\ 1 + k and 1 - k both squares in Q_3 force v_3(k) > 0: residues, and the case v_3(k) < 0 needs -1 a square
  for(r = 1, 2, ok = ok && !(issquare(Mod(1+r, 3)) && issquare(Mod(1-r, 3)) && (1+r) % 3 && (1-r) % 3));
  ok = ok && !issquare(Mod(-1, 3));
  print(if(ok, "chord identities for the (1,1,2) exclusion: ALL CHECKS PASSED", "FAILURE"));
}
quit;
