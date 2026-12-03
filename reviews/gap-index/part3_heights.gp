\\ Referee checks for stage0/gap-index/PART3.md, sections 1, 3 and 5 (PARI/GP 2.17).
\\ Conventions of PART3: F_m: b^3 - a^3 = m w^3, origin [1:1:0];
\\ E^-_m: Y^2 = X^3 - 432 m^2 via X = 12m/(b-a), Y = 36m(b+a)/(b-a);  E^+_m: Y^2 = X^3 + 16 m^2.
\\ PARI's ellheight is twice the origin-divisor height used in PART3 (checked below).
\\ Run:  nice -n 19 gp -q part3_heights.gp > part3_heights.out

default(realprecision, 60);
LOG3 = log(3); LOG6 = log(6);
ell(m) = max(log(4/3), log(m/12)) / 3;           \\ PART3 (2): q >= ell(m)
cubefree(n) = { my(f = factor(n)); prod(i = 1, #f~, f[i,1]^(f[i,2] % 3)); }
toE(m, a, b) = [12*m/(b-a), 36*m*(b+a)/(b-a)];  \\ F_m -> E^-_m
fromE(m, Q) = [(Q[2]-36*m)/(6*Q[1]), (Q[2]+36*m)/(6*Q[1])];
ratioH(a, b) = { my(r = a/b); max(abs(numerator(r)), abs(denominator(r))); }
hO(E, Q) = ellheight(E, Q) / 2;                  \\ origin-divisor normalisation

\\ ---- A. model identity, symbolically: substitute m = b^3 - a^3
{
  my(a = 'a, b = 'b, m = b^3 - a^3, X = 12*m/(b-a), Y = 36*m*(b+a)/(b-a));
  if (simplify(Y^2 - X^3 + 432*m^2) != 0, error("model identity"));
  print("A. X=12m/(b-a), Y=36m(b+a)/(b-a) maps b^3-a^3=m onto Y^2=X^3-432m^2: identity OK");
}

\\ ---- B. PARI normalisation, and the factor 3 for the isogeny F_m ~ E^-_m -> E^+_m
{
  my(m = 7, E = ellinit([0, -432*m^2]), P = [84, 756], Q = P, j);
  for (j = 1, 8, Q = elladd(E, Q, Q));
  my(lim = log(max(abs(numerator(Q[1])), denominator(Q[1]))) / (2 * 4^8));
  printf("B. class 7, (a,b)=(1,2): ellheight/2 = %.10f, (1/2)h(x(2^8 P))/4^8 = %.10f\n", hO(E, P), lim);
  forstep (mm = 7, 133, 1,
    if (cubefree(mm) != mm || mm < 3, next);
    my(Em = ellinit([0, -432*mm^2]), r = ellrank(Em));
    if (r[1] == 0 || #r[4] == 0, next);
    my(G = r[4][1], iso = ellisogeny(Em, 'x), E2 = ellinit(iso[1]));
    my(B2 = -E2.c6/864);
    if (!ispower(B2 / (16*mm^2), 6), error("image not E^+"));
    my(x = G[1], y = G[2], k = subst(iso[2][3], 'x, x));
    my(phiG = [subst(iso[2][1], 'x, x) / k^2, subst(subst(iso[2][2], 'x, x), 'y, y) / k^3]);
    if (!ellisoncurve(E2, phiG), error("isogeny image"));
    my(rat = ellheight(E2, phiG) / ellheight(Em, G));
    if (abs(rat - 3) > 1e-40, error(Str("factor 3 fails at m=", mm)));
  );
  print("B. for every cubefree 7<=m<=133 with a point found: kernel x=0 gives Y^2=X^3+11664m^2 = E^+_m (sixth-power twist), heights multiply by exactly 3");
}

\\ ---- C. inequalities (1) and (2) on all primitive ratios [A:B], max(|A|,|B|) <= 40
{
  my(cnt = 0, worstlo = 1e9, worsthi = 1e9, worstfl = 1e9);
  for (B = 1, 40, for (A = -40, 40,
    if (gcd(A, B) != 1 || A == B, next);
    my(D = B^3 - A^3, m = cubefree(abs(D)));
    if (m <= 2, next);
    my(w, c = D / m);
    if (!ispower(c, 3, &w), error("cube"));
    my(a = A/w, b = B/w, E = ellinit([0, -432*m^2]), Q = toE(m, a, b));
    if (!ellisoncurve(E, Q), error("on curve"));
    my(q = 3 * hO(E, Q), H = max(abs(A), abs(B)));
    worstlo = min(worstlo, q - (log(H) - LOG6/3));
    worsthi = min(worsthi, log(H) + LOG3/3 - q);
    worstfl = min(worstfl, q - ell(m));
    cnt++));
  printf("C. %d points: min[q-(log H-log6/3)] = %.4f, min[log H+log3/3-q] = %.4f, min[q-ell(m)] = %.4f (all must be >= 0)\n",
         cnt, worstlo, worsthi, worstfl);
  if (worstlo < 0 || worsthi < 0 || worstfl < 0, error("(1) or (2) fails"));
}

\\ ---- D. floors of the two reports compared with actual lattice minima, cubefree 3 <= m <= 100
\\ PART3: hO_F >= ell/3 (source), hO_{E+}(phi P) = q >= ell (image), hO_{E+} >= ell/9 (ambient)
\\ Programme B part 3: source > max(.1489, u/9-.693); image > max(.4467, u/3-2.080, u/9-.496);
\\ ambient E^+ > max(.2965, u/9-.496).
lattmin(E, L) = { my(M = ellheightmatrix(E, L)); qfminim(M, , 1, 2)[2] / 2; }
{
  my(rows = 0, undecided = List());
  for (m = 3, 100,
    if (cubefree(m) != m, next);
    my(Em = ellinit([0, -432*m^2]), Ep = ellinit([0, 16*m^2]), rm = ellrank(Em), rp = ellrank(Ep));
    if (rm[2] == 0, next);
    if (rm[1] != rm[2] || rp[1] != rp[2] || #rm[4] < rm[1] || #rp[4] < rp[1],
        listput(undecided, m); next);
    my(Lm = ellsaturation(Em, rm[4], 200), Lp = ellsaturation(Ep, rp[4], 200));
    my(minF = lattmin(Em, Lm), minP = lattmin(Ep, Lp), u = log(m));
    my(c1 = minF >= ell(m)/3, c2 = minF > max(.1489, u/9 - .693),
       c3 = 3*minF >= ell(m), c4 = 3*minF > max(.4467, max(u/3 - 2.080, u/9 - .496)),
       c5 = minP >= ell(m)/9, c6 = minP > max(.2965, u/9 - .496));
    if (!(c1 && c2 && c3 && c4 && c5 && c6), error(Str("floor violated at m=", m)));
    rows++;
    if (m <= 20 || m % 10 == 0,
      printf("   m=%3d rank %d: min hO_F=%.4f (ell/3=%.4f, PB %.4f)  image 3min=%.4f (ell=%.4f, PB %.4f)  ambient E+ min=%.4f (ell/9=%.4f, PB %.4f)\n",
             m, rm[1], minF, ell(m)/3, max(.1489, u/9-.693), 3*minF, ell(m), max(.4467, max(u/3-2.080, u/9-.496)),
             minP, ell(m)/9, max(.2965, u/9-.496))));
  printf("D. %d classes with positive rank: every lattice minimum respects all six floors; rank undecided by ellrank for m in %s\n",
         rows, Vec(undecided));
}

\\ ---- E. section 3: doubling endpoints, L(v), U(v) and their monotonicity
{
  my(a = 'a, b = 'b, lo = b*(2*a^3 - b^3)/(a^3 + b^3), up = a*(2*b^3 - a^3)/(a^3 + b^3));
  if (simplify(up^3 - lo^3 - (b^3 - a^3)) != 0, error("double on curve"));
  \\ compare with the group law on class 7 at (1,2)
  my(m = 7, E = ellinit([0, -432*m^2]), Q = elladd(E, toE(7,1,2), toE(7,1,2)), ab = fromE(7, Q));
  if (ab != [subst(subst(lo,'a,1),'b,2), subst(subst(up,'a,1),'b,2)], error("doubling formula"));
  my(v = 'v, dL = deriv(log((2*v-1)) - log(1+v)) - 1/(3*v), dU = 1/(3*v) + deriv(log(2-v) - log(1+v)));
  if (simplify(dL * 3*v*(2*v-1)*(1+v) - (-2*v^2 + 8*v + 1)) != 0, error("L'"));
  if (simplify(dU * 3*v*(2-v)*(1+v) - (-v^2 - 8*v + 2)) != 0, error("U'"));
  \\ signs on (1/2,1): roots of the numerators lie outside the interval
  print("E. double = (b(2a^3-b^3), a(2b^3-a^3))/(a^3+b^3) (group law agrees at (1,2)); L' ~ -2v^2+8v+1, U' ~ -v^2-8v+2: OK");
  print("   roots: ", polroots(-2*'v^2+8*'v+1), "  ", polroots(-'v^2-8*'v+2));
}
