\\ Second referee, shared definitions. Written from the definitions; no code of the
\\ authors or of the first referees is read or called.
\\
\\ Fixed model E: Y^2 = X^3 - X.  Division polynomials by the standard recurrence
\\ (Silverman, AEC, Exercise III.3.7) with A = -1, B = 0.  For odd n, psi_n is a
\\ polynomial in x; for even n we store g_n with psi_n = y*g_n.  y^2 = x^3 - x.

{divpols(N, m = 0) =
  \\ returns [P, G]: P[n] = psi_n (n odd) or psi_n/y (n even), as polynomials in x,
  \\ over Z if m == 0 and over Z/m otherwise.
  my(one = if(m, Mod(1, m), 1), F = (x^3 - x)*one, P = vector(max(N, 4)), F2 = F^2);
  P[1] = one + 0*x;
  P[2] = 2*one + 0*x;
  P[3] = (3*x^4 - 6*x^2 - 1)*one;
  P[4] = 4*(x^6 - 5*x^4 - 5*x^2 + 1)*one;
  for(n = 5, N,
    my(k = n \ 2);
    if(n % 2,
      \\ psi_{2k+1} = psi_{k+2} psi_k^3 - psi_{k-1} psi_{k+1}^3
      if(k % 2 == 0,
        P[n] = F2*P[k+2]*P[k]^3 - P[k-1]*P[k+1]^3,
        P[n] = P[k+2]*P[k]^3 - F2*P[k-1]*P[k+1]^3),
      \\ psi_{2k} = psi_k (psi_{k+2} psi_{k-1}^2 - psi_{k-2} psi_{k+1}^2) / (2y)
      P[n] = P[k]*(P[k+2]*P[k-1]^2 - P[k-2]*P[k+1]^2)/2));
  P;
}

{phipol(P, n, m = 0) =
  \\ phi_n = x psi_n^2 - psi_{n+1} psi_{n-1}, n odd: psi_{n+-1} = y*g, product y^2 g g
  my(one = if(m, Mod(1, m), 1), F = (x^3 - x)*one);
  if(n == 1, return(x*one));           \\ psi_0 = 0
  x*P[n]^2 - F*P[n+1]*P[n-1];
}

\\ monic square root of a monic polynomial of even degree (exact; errors if none)
{monicsqrt(S) =
  my(d = poldegree(S), r, q);
  if(d % 2, error("odd degree"));
  \\ Newton-free: coefficient comparison from the top
  r = x^(d/2)*polcoef(S, d)^0;
  forstep(k = d/2 - 1, 0, -1,
    \\ coefficient of x^(d/2 + k) in S - r^2 determines the x^k coefficient of r
    my(c = polcoef(S - r^2, d/2 + k));
    r += (c/2)*x^k);
  if(S - r^2 != 0, error("not a square"));
  r;
}

\\ a_{n,h}(x): monic, (x - h) a^2 = phi_n - h psi_n^2  (h in {-1,0,1})
{apol(P, n, h, m = 0) =
  my(one = if(m, Mod(1, m), 1), num = phipol(P, n, m) - h*P[n]^2, q);
  q = num / ((x - h)*one);
  if(type(q) != "t_POL" && poldegree(denominator(q)) > 0, error("not divisible"));
  q = numerator(q)/denominator(q);
  monicsqrt(q);
}

\\ reverse to the d = 1/x chart: polynomial of formal degree D
rev(p, D) = if(p == 0, p, polrecip(p)*x^(D - poldegree(p)));
