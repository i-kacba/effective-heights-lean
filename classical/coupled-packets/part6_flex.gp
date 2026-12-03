default(nbthreads, 1);
E = ellinit([0, 1]);
Y = 'Y;
X = varhigher("X", Y);
P = [Mod(X, X^3 - Y^2 + 1), Y];
T = [0, 1];

reading(n, t) = {
  my(R = elladd(E, ellmul(E, P, n), ellmul(E, T, t)));
  my(y = subst(lift(R[2]), X, 0));
  (y + 1)/(y - 1);
};

ordinate(w) = (w + 1)/(w - 1);
chord(u, v, w) = {
  my(a = ordinate(u), b = ordinate(v), c = ordinate(w));
  my(s = a+b+c, t = a*b+a*c+b*c, z = a*b*c);
  numerator(27*(z+s)^2 - t*(t+9)^2);
};

check(t) = {
  my(q = reading(5, 0), b = reading(-4, t), c = reading(-3, t));
  my(w0, w2, w3, w4, w6 = 1/(b*c), side);
  w4 = 1/(q*b);
  if(t == 1,
    w2 = (w6-1)/w6; w0 = 1/(q*w2); w3 = 1/(w0*w6); side = w4,
    w3 = (w4-1)/w4; w0 = 1/(w3*w6); w2 = 1/(w0*q); side = w6
  );
  my(a = chord(w3, 1/b, 1/w2), d = chord(w0, side, reading(-1,0)));
  my(out = [poldegree(a), poldegree(d), poldegree(gcd(a,d))]);
  if(out != if(t == 1, [285,266,0], [261,219,0]), print(out); quit(1));
  print(t, " ", out);
};

iferr(check(1); check(2), err, print(err); quit(1));
