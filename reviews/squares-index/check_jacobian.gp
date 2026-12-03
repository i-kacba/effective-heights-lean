\\ Independent numerical check of dominance of phi: T -> E^2 for Gaussian 2x6 matrices.
\\ Run: nice -n 19 gp -q check_jacobian.gp
\\ The marks are lifted at a generic complex (r,t); phi(P) = sum alpha_k P_k is computed with the
\\ actual group law and PARI's CM multiplication by Gaussian integers (ellmul with complex n);
\\ elliptic logarithms of the two images are differentiated by central differences in (r,t).
\\ This does not use the formula dz = dX/(2Y) or the analytic representation of Z[i]; the
\\ result is compared with the wedge formula sum_{k<l} minor_kl * J_kl / (4 Y_k Y_l).
default(realprecision, 150);
E = ellinit([-1, 0]);
W = E.omega;
Mw = [real(W[1]), real(W[2]); imag(W[1]), imag(W[2])];
red(z) = my(c = matsolve(Mw, [real(z); imag(z)])); z - round(c[1,1])*W[1] - round(c[2,1])*W[2];

ab(r, t) = [r - t, r, r + t, (r - 1)/t, r/t, (r + 1)/t];
\\ partial derivatives of the abscissae: rows: (1, i); columns: (1/t, -(r+j)/t^2)
dab(r, t) = [[1, -1], [1, 0], [1, 1], [1/t, -(r - 1)/t^2], [1/t, -r/t^2], [1/t, -(r + 1)/t^2]];

liftm(r, t, ref) = {
  my(X = ab(r, t), P = vector(6), Y);
  for (k = 1, 6,
    Y = sqrt(X[k]^3 - X[k]);
    if (ref != 0 && abs(Y + ref[k][2]) < abs(Y - ref[k][2]), Y = -Y);
    P[k] = [X[k], Y]);
  P;
};
img(P, al) = {
  my(Q = [0]);
  for (k = 1, 6, if (al[k] != 0, Q = elladd(E, Q, ellmul(E, P[k], al[k]))));
  ellpointtoz(E, Q);
};

\\ Jacobian of (r,t) -> (log phi_1, log phi_2) by central differences
fdjac(r, t, P0, al, be) = {
  my(h = 10^-45, J = matrix(2, 2), Pp, Pm, d);
  for (c = 1, 2,
    d = if (c == 1, [h, 0], [0, h]);
    Pp = liftm(r + d[1], t + d[2], P0);
    Pm = liftm(r - d[1], t - d[2], P0);
    J[1, c] = red(img(Pp, al) - img(Pm, al)) / (2*h);
    J[2, c] = red(img(Pp, be) - img(Pm, be)) / (2*h));
  J;
};
wedge(r, t, P, al, be) = {
  my(D = dab(r, t), s = 0);
  for (k = 1, 6, for (l = k + 1, 6,
    s += (al[k]*be[l] - al[l]*be[k]) * (D[k][1]*D[l][2] - D[k][2]*D[l][1]) / (4*P[k][2]*P[l][2])));
  s;
};
mrank(al, be) = matrank(matconcat([al; be]));

r0 = 0.6180339887 + 0.3141592653*I;
t0 = 1.4142135623 - 0.5772156649*I;
P0 = liftm(r0, t0, 0);
setrand(20261203);
gi() = (random(7) - 3) + (random(7) - 3)*I;
{
tests = List([
  ["e1, e2 (two rows)", [1,0,0,0,0,0], [0,1,0,0,0,0]],
  ["row with i-twist of itself plus row", [1,I,0,0,0,0], [I,1,0,0,0,0]],
  ["row/column mix", [1,0,0,1,0,0], [0,1+I,0,0,2,0]],
  ["dense", [1,1,1,1,1,1], [1,I,-1,-I,1+I,2]],
  ["rows only vs columns only", [1,-2,1,0,0,0], [0,0,0,1,-2,1]],
  ["CONTROL rank 1: beta = i*alpha", [1,0,0,0,0,0], [I,0,0,0,0,0]],
  ["CONTROL rank 1: beta = (1+i)*alpha", [2,1-I,0,I,0,3], (1+I)*[2,1-I,0,I,0,3]]
  ]);
}
for (n = 1, 6, listput(tests, [Str("random Gaussian #", n), vector(6, k, gi()), vector(6, k, gi())]));

print("phi | rank over Q(i) | |det| finite-difference | rel. diff. to wedge formula | min |det| over 64 lifts (wedge)");
{
for (n = 1, #tests,
  my(nm = tests[n][1], al = tests[n][2], be = tests[n][3], J, dfd, dw, rel, mn = oo, P, sg);
  J = fdjac(r0, t0, P0, al, be);
  dfd = matdet(J);
  dw = wedge(r0, t0, P0, al, be);
  rel = if (abs(dw) > 10^-100, abs(dfd - dw)/abs(dw), abs(dfd - dw));
  for (m = 0, 63,
    P = vector(6, k, [P0[k][1], if (bittest(m, k - 1), -1, 1) * P0[k][2]]);
    mn = min(mn, abs(wedge(r0, t0, P, al, be))));
  printf("%s | %d | %.3e | %.2e | %.3e\n", nm, mrank(al, be), abs(dfd), rel, mn);
  if (mrank(al, be) == 2, if (abs(dfd) < 10^-20 || rel > 10^-30, error("check failed: ", nm)),
                          if (abs(dfd) > 10^-60 || mn > 10^-100, error("control failed: ", nm))));
print("OK: every rank-2 phi has a non-degenerate differential on T at this point (all 64 lifts); rank-1 controls vanish.");
}
quit;
