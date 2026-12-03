\\ Shared definitions for the rank-one Gram referee checks (reviews/rank-one-gram).
\\ Everything is computed from the definitions in classical/rank-one/PROOF.md, "Gram provenance":
\\   line (a,b,c), D = (a^3-b^3-c^3)^2 - 4 b^3 c^3, curve y^2 = x^3 + 16 D,
\\   P_a = (4bc, 4(a^3-b^3-c^3)) and cyclically, t(Q) = x(Q)^3/(16 D),
\\   e_v = log^+|t|_v / 6, k_v = min_i e_{v,i}, x_{v,i} = e_{v,i} - k_v,
\\   S = P_j + P_l (the pair opposite i), N_i = (c_j^2+c_j c_l+c_l^2)^2 - c_i^3 (c_j+c_l),
\\   6 mu_i(v) = log max|4N^3, c_i^6 D|_v - log max|4 c_l^3 c_i^3, D|_v - log max|4 c_j^3 c_i^3, D|_v,
\\   Xi_v(t) = sum_{n>=0} 4^(-n-1) Psi_v(F^n t), F(U,W) = (U(U-8W)^3, 64 W (U+W)^3),
\\   Psi_v = (1/6) log( ||F(U,W)||_v / (|64|_v ||(U,W)||_v^4) ),
\\   R_p = mu_i(p) - 2 x_{p,i} + Xi_p(S) - Xi_p(P_j) - Xi_p(P_l)   (p = 2, 3),
\\   delta_inf = mu_i(inf) - 2 x_{inf,i},  DXi_inf = Xi_inf(S) - Xi_inf(P_j) - Xi_inf(P_l).
\\ p-adic quantities are kept as exact rationals in units of log p.
default(realprecision, 80);

L2 = log(2); L3 = log(3);
LP = (log(2) + log(11/10)/2)/3;           \\ L_+ (refereed real lower bound for Xi_inf is -L_+)
U0 = log(3/2)/3;                           \\ refereed upper bound for Xi_inf
JJ = 2 + sqrt(8);
DLO = -log(65536*20*JJ^2)/6;               \\ claimed lower bound for delta_inf
DHI = log(4*5324)/6;                       \\ claimed upper bound for delta_inf
RHOLO = -4488378/10^6; RHOHI = 2752168/10^6;
XILO = -521588/10^6; XIHI = 366205/10^6;
C1 = 1897672/10^6; C2 = 5009966/10^6;
BIG = 10^9;                                \\ stands for +infinity in valuation minima

check(v, msg) = if(!v, error(msg));
Dsc(a,b,c) = (a^3-b^3-c^3)^2 - 4*b^3*c^3;
val(x, p) = if(x == 0, BIG, valuation(x, p));
hgt(t) = log(max(abs(numerator(t)), denominator(t)));
other(i) = [i % 3 + 1, (i + 1) % 3 + 1];
marks(co) = vector(3, i, my(o = other(i)); [4*co[o[1]]*co[o[2]], 4*(co[i]^3 - co[o[1]]^3 - co[o[2]]^3)]);

\\ ---- closed forms of the refereed pointwise corrections (units of log p) ----
xi2c(t) = { my(r); if(t == 0, return(0)); r = valuation(t, 2); if(r <= 0, 1/3, if(r == 1, 1/6, 0)) };
xi3c(t) = { my(m); if(t == 0 || valuation(t, 3) != 0, return(0)); if(t == -1, return(-1/4));
  m = valuation(t + 1, 3); if(m == 0, 0, if(m == 1, -1/6, -1/4)) };

\\ ---- the defining series at p (units of log p), iterated p-adically ----
xips(t, p) = {
  my(U = numerator(t) + O(p^3000), W = denominator(t) + O(p^3000), s = 0, v64 = valuation(64, p));
  for(n = 0, 39,
    my(m = min(valuation(U, p), valuation(W, p)), F1, F2);
    U /= p^m; W /= p^m;
    F1 = U*(U - 8*W)^3; F2 = 64*W*(U + W)^3;
    s += (v64 - min(valuation(F1, p), valuation(F2, p))) / (6*4^(n+1));
    U = F1; W = F2);
  s   \\ omitted tail at most 4^-40 log(64)/18 in absolute value
};
\\ ---- the defining series at the real place, iterated projectively ----
xiinf(t) = {
  my(U = t*1., W = 1., s = 0.);
  for(n = 0, 89,
    my(M = max(abs(U), abs(W)), F1, F2);
    U /= M; W /= M;
    F1 = U*(U - 8*W)^3; F2 = 64*W*(U + W)^3;
    s += log(max(abs(F1), abs(F2))/64) / (6*4^(n+1));
    U = F1; W = F2);
  s
};
einf(t) = log(max(1, abs(t)))/6;
ep(t, p) = max(0, -val(t, p))/6;          \\ units of log p
