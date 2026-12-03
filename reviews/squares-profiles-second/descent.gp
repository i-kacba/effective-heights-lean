\\ Second referee, results 3 and 4: the three-column quadratic-unit test, from the definitions.
\\
\\ Conventions (re-derived in REVIEW.md, section "Common chain"):
\\   a profile is the triple of coefficient magnitudes (c_-, c_0, c_+) with exactly one zero;
\\   the supported marks are multiples of one generator R, the multiple of a mark being the
\\   coefficient of the *other* supported mark;  d = D/x(R) = u/v, 8 | u, v odd;
\\   column j in {-1,0,1} corresponds to h = -j on the fixed model (x = 1/d);
\\   x_n + j d = (1 + j d) (A_{n,h}/B_n)^2,  B_n(d) = d^(deg) psi_n(1/d),  A_{n,h}(0) = 1.
\\ Adjacent (centre multiple mc, outer multiple mo):  U = A_{mo,h} B_mc, V = A_{mc,h} B_mo,
\\   2 V^2 - U^2 = W^2,   (U + sqrt2 V) = delta (1 + sqrt2) s^2.
\\ Endpoints (multiples m1, m2):  U = A_{m1,h} B_m2, V = A_{m2,h} B_m1,
\\   U^2 + V^2 = 2 W^2,   (U + i V) = (1 + i) i^l s^2.
read("common.gp");

\\ --- dyadic unit: brute force over residues modulo 8, no closed formula assumed -----------
{dyadic_adj(U, V) =  \\ returns list of delta in {1,-1} compatible with (U,V) mod 8
  my(L = List());
  foreach([1,-1], dl, my(ok = 0);
    for(xx = 0, 7, for(yy = 0, 7, if(xx % 2,
      \\ dl*(1+sqrt2)*(xx+yy sqrt2)^2 = dl*[(xx^2+2yy^2+4xx yy) + (xx^2+2yy^2+2xx yy) sqrt2]
      if((dl*(xx^2+2*yy^2+4*xx*yy) - U) % 8 == 0 && (dl*(xx^2+2*yy^2+2*xx*yy) - V) % 8 == 0, ok = 1))));
    if(ok, listput(L, dl)));
  Vec(L);
}
{dyadic_end(U, V) =  \\ returns list of l in {0,1} compatible with (U,V) mod 8
  my(L = List());
  for(l = 0, 1, my(ok = 0);
    for(xx = 0, 7, for(yy = 0, 7, if((xx+yy) % 2,
      \\ (1+i)(xx+i yy)^2 = (xx^2-yy^2-2xx yy) + i (xx^2-yy^2+2xx yy); times i^l
      my(re = xx^2-yy^2-2*xx*yy, im = xx^2-yy^2+2*xx*yy);
      if(l, [re, im] = [-im, re]);
      if((re - U) % 8 == 0 && (im - V) % 8 == 0, ok = 1))));
    if(ok, listput(L, l)));
  Vec(L);
}

\\ --- tables of values modulo p ---------------------------------------------------------
\\ VAL[n] = [Bvals, A_{n,1} vals, A_{n,0} vals, A_{n,-1} vals], each a vector of length p+1:
\\ entries 1..p are the values at d = 0..p-1, entry p+1 is the homogeneous value at d = infinity.
{values_mod_p(p, needed) =
  my(N = vecmax(needed) + 1, P = divpols(N, p), VAL = Map(), X = x*Mod(1,p), red = X^p - X);
  foreach(needed, n,
    my(r2 = (n^2-1)/2, res = vector(4), Bd = rev(P[n], r2), ph = phipol(P, n, p));
    my(ev = (pol) -> my(pr = pol % red); concat(vector(p, k, subst(pr, x, Mod(k-1, p))), [polcoef(pol, r2)]));
    res[1] = ev(Bd);
    foreach([1, 0, -1], h,
      my(q = (ph - h*P[n]^2) \ (X - h), rq, A);
      if((ph - h*P[n]^2) % (X - h) != 0, error("not divisible"));
      rq = rev(q, 2*r2);
      if(n == 1, A = Mod(1,p) + 0*x,
        A = truncate(sqrt(rq + O(x^(r2+1))));
        if(polcoef(A, 0) != 1, A = -A));
      if(A^2 != rq, error("square root failed at n=", n, " h=", h, " p=", p));
      res[3 - h] = ev(A));   \\ h=1 -> slot 2, h=0 -> slot 3, h=-1 -> slot 4
    mapput(VAL, n, res));
  VAL;
}

issq0(z) = (z == 0) || issquare(z);

\\ admissible indices k (1..p for d = k-1, p+1 for infinity)
{admissible(p) =
  my(L = List());
  for(d0 = 0, p-1, if(issq0(Mod(1+d0, p)) && issq0(Mod(1-d0, p)), listput(L, d0 + 1)));
  if(issquare(Mod(-1, p)), listput(L, p + 1));
  Vec(L);
}

\\ profile test at an odd prime p.  kind = 1 adjacent (m1 = centre multiple, m2 = outer multiple),
\\ kind = 2 endpoints (m1, m2 the two multiples).  unit = delta (adjacent) or l (endpoints).
\\ mode = 3: all three columns (rational square and unit in each);
\\ mode = 2: the rational squares of all three columns, the unit in the middle column only
\\           (the authors' "middle-column unit" variant);
\\ mode = 1: the middle column only (rational square and unit there, nothing in the other columns).
\\ returns the list of surviving discs (as d0, or "oo").
{survivors(p, VAL, kind, m1, m2, unit, mode = 3) =
  my(v1 = mapget(VAL, m1), v2 = mapget(VAL, m2), adm = admissible(p), out = List(), rts);
  if(kind == 1, rts = if(issquare(Mod(2, p)), my(r = sqrt(Mod(2, p))); [r, -r], []),
                rts = if(issquare(Mod(-1, p)), my(r = sqrt(Mod(-1, p))); [r, -r], []));
  foreach(adm, k,
    my(ok = 1);
    foreach(if(mode == 1, [3], [2, 3, 4]), s,
      my(U, V, ucol = (mode == 3) || (s == 3));
      if(kind == 1,
        U = v2[s][k]*v1[1][k]; V = v1[s][k]*v2[1][k];
        if(!issq0(2*V^2 - U^2), ok = 0);
        if(ucol, foreach(rts, r, if(!issq0((U + r*V)/(unit*(1 + r))), ok = 0))),
        U = v1[s][k]*v2[1][k]; V = v2[s][k]*v1[1][k];
        if(!issq0((U^2 + V^2)/2), ok = 0);
        if(ucol, foreach(rts, r, if(!issq0((U + r*V)/((1 + r)*r^unit)), ok = 0)))));
    if(ok, listput(out, if(k == p + 1, "oo", k - 1))));
  Vec(out);
}

\\ decode a magnitude profile [c_-, c_0, c_+] into [kind, m1, m2, U mod 8, V mod 8]
{decode(c) =
  if(c[2] == 0, return([2, c[3], c[1], c[1], c[3]]));        \\ P_- = [c_+]R, P_+ = [c_-]R; U = A_{m1}B_{m2} = m2, V = m1 at d = 0
  if(c[1] == 0, return([1, c[3], c[2], c[3], c[2]]));        \\ centre multiple c_+, outer multiple c_0; U = B_mc = mc, V = B_mo = mo
  return([1, c[1], c[2], c[1], c[2]]);
}
