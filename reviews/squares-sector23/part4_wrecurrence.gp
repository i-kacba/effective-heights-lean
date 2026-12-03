\\ Review of squares/sector23/PART4.md, claim (iii): the recurrence for W_n on real points that are NOT
\\ rational, with an arbitrary symmetric "Gram" block (h_P, h_Q, F). It tests the identity
\\     W_n = exp( l(S_n) - Q(n e_P + e_Q) ),   S_n = nP + Q,
\\ which rests on the quasi-parallelogram law  l(S+P) + l(S-P) = 2 l(S) + 2 l(P) - log|X(S) - X(P)|
\\ of the real Neron function  l = (1/2) log X + sum_{k>=0} 4^(-k-1) log(1 + X_k^(-2))  on Y^2 = X^3 - X.
\\ Run from the repository root:  gp -fq reviews/squares-sector23/part4_wrecurrence.gp < /dev/null
default(realprecision, 60);
bad = 0; done = 0;
ok(c, s) = if (!c, bad++; print("FAIL: ", s));
dupx(X) = (X^2 + 1)^2 / (4*X*(X^2 - 1));
\\ real Neron function on the identity component (X > 1); 0 at the origin is never needed
ell(X) = my(x = X*1., s = log(x)/2); for (k = 0, 110, s += log(1 + 1/x^2) / 4^(k + 1); x = dupx(x)); s;
E = ellinit([-1, 0]);
pt(X) = my(x = X*1.); [x, sqrt(x^3 - x)];
{
my(worst = 0, cnt = 0, data = [[17/10, 23/7, 3/5, 11/13, 2/7], [sqrt(5), Pi, 1/3, 7/9, -5/11], [41/40, 1 + exp(1), 2, 3, 1/4]]);
for (i = 1, #data,
  my(P = pt(data[i][1]), Q = pt(data[i][2]), hP = data[i][3], hQ = data[i][4], F = data[i][5], S, lP, lQ, R, G, wP, wQ, W0, W1, Wn, Wp, X1);
  lP = ell(P[1]); lQ = ell(Q[1]);
  \\ duplication law of l, used in the definition
  ok(abs(ell(dupx(P[1])) - (4*lP - log(2*P[2]))) < 1e-50, "duplication");
  S = elladd(E, P, Q); X1 = ellsub(E, P, Q)[1];
  R = (ell(S[1]) - ell(X1)) / 2;                    \\ R_PQ
  G = (R + F) / 2;                                  \\ candidate pairing: 2 G_PQ = R_PQ + F
  wP = exp(lP - hP); wQ = exp(lQ - hQ);
  W0 = wQ; W1 = wP*wQ*exp(-F) / sqrt(abs(P[1] - Q[1]));
  ok(abs(W1 - exp(ell(S[1]) - (hP + hQ + 2*G))) < 1e-45, "W_1");
  Wp = W0; Wn = W1;
  for (n = 1, 14,
    my(Wnext = Wn^2 * wP^2 / (Wp * abs(S[1] - P[1])), direct);
    S = elladd(E, S, P);                            \\ S_{n+1}
    direct = exp(ell(S[1]) - ((n + 1)^2*hP + hQ + 2*(n + 1)*G));
    worst = max(worst, abs(Wnext/direct - 1)); cnt++;
    Wp = Wn; Wn = Wnext));
ok(worst < 1e-40, "recurrence");
print("   three pairs of real points with irrational coordinates, arbitrary h_P, h_Q, F:");
print("   W_1 and ", cnt, " recurrence steps agree with exp(l(S_n) - Q(n e_P + e_Q)); largest relative error ", precision(worst, 3));
done = 1;
}
print(if (bad || !done, "FAILURES", "ALL PASS"));
