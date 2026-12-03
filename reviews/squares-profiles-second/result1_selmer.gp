\\ Second referee, result 1, part 2: an independent bound for the fake 2-Selmer group of
\\ J(H), H: Y^2 = f(T) = 2B^2 - A^2  (genus 5, degree 12).
\\ Method (Poonen-Schaefer, sections 5, 11-13): the classes are searched in L(S,2), S = primes
\\ above 2 of L = Q[T]/(f); local conditions at the real place and at 2 modulo scalars.
\\ Local square classes at a prime P | 2 are read from (O/P^(2e+1))^* (units congruent to 1
\\ modulo 4*pi are squares), cross-checked on samples with Hilbert symbols.
\\ Run from this directory:  gp -fq -s 1500M result1_selmer.gp < /dev/null
T = 'T;
A = 5*T^6 - 62*T^5 - 105*T^4 + 300*T^3 - 125*T^2 + 50*T + 1;
B = T^6 + 50*T^5 - 125*T^4 + 300*T^3 - 105*T^2 - 62*T + 5;
f = 2*B^2 - A^2;
g = (-23)^11*subst(f, T, x/(-23));          \\ monic, root -23*theta
pb = polredbest(g, 1);
bnf = bnfinit(pb[1], 1); nf = bnf.nf;
th = -pb[2]/23;                              \\ theta as a t_POLMOD modulo pb[1]
print("f(theta) = 0: ", subst(f, T, th) == 0);
print("defining polynomial: ", pb[1]);
print("field discriminant: ", factor(nf.disc), ", signature ", nf.sign, ", class group ", bnf.cyc, ", torsion units ", bnf.tu[1], ", regulator ", precision(bnf.reg, 19));
S = idealprimedec(nf, 2);
print("primes above 2, (e,f): ", apply(p -> [p.e, p.f], S));
if(#S != 2 || S[1].f != 1, error("unexpected decomposition"));
print("local factorisation of f over Q_2, degrees: ", apply(poldegree, factorpadic(f, 2, 400)[,1]~));
{my(rt2 = -subst(A, T, th)/subst(B, T, th)); print("(-A(theta)/B(theta))^2 = 2: ", rt2^2 == 2);}

\\ ---------------------------------------------------------------------------------------
\\ local square classes at P | 2
{locinit(pr) =
  my(e = pr.e, bid = idealstar(nf, idealpow(nf, pr, 2*e + 1), 1), pi = nfbasistoalg(nf, pr.gen[2]), ev);
  if(nfeltval(nf, pi, pr) != 1, pi = nfbasistoalg(nf, idealappr(nf, Mat([pr, 1]))));
  if(nfeltval(nf, pi, pr) != 1, error("no uniformiser"));
  ev = select(i -> bid.cyc[i] % 2 == 0, [1..#bid.cyc]);
  [pr, bid, pi, ev];
}
{loccls(loc, xi) =   \\ class of xi in L_P^*/L_P^*2 as a vector over F_2 of length 1 + #even
  my(pr = loc[1], v = nfeltval(nf, xi, pr), u = xi/loc[3]^v, l = ideallog(nf, u, loc[2]));
  concat([v % 2], vector(#loc[4], i, l[loc[4][i]] % 2));
}
LOC = [locinit(S[1]), locinit(S[2])];
{for(i = 1, 2, my(n = S[i].e*S[i].f);
  print("prime ", i, ": degree ", n, ", dim of L_P^*/squares found ", 1 + #LOC[i][4], " (expected ", n + 2, ")");
  if(1 + #LOC[i][4] != n + 2, error("dimension mismatch")));}
cls2(xi) = concat(loccls(LOC[1], xi), loccls(LOC[2], xi));
DIM2 = #cls2(Mod(1, nf.pol) + 0);

\\ cross-check of the class map against Hilbert symbols on random elements
{my(bad = 0, tot = 0);
 for(k = 1, 60,
   my(a = Mod(sum(i = 0, 11, random([-9, 9])*x^i), nf.pol), b = Mod(sum(i = 0, 11, random([-9, 9])*x^i), nf.pol));
   if(a == 0 || b == 0, next);
   for(i = 1, 2,
     \\ a is a local square at P  <=>  class vector zero;  then (a,b)_P = 1 for all b
     my(ca = loccls(LOC[i], a)); tot++;
     if(ca == vector(#ca) && nfhilbert(nf, a, b, S[i]) != 1, bad++);
     \\ bilinearity test of the class map: class(a b) = class(a) + class(b)
     if((loccls(LOC[i], a*b) - ca - loccls(LOC[i], b)) % 2 != vector(#ca), bad++)));
 \\ non-degeneracy: an element with nonzero class has (a,b)_P = -1 for some b among random ones
 for(k = 1, 20,
   my(a = Mod(sum(i = 0, 11, random([-9, 9])*x^i), nf.pol));
   if(a == 0, next);
   for(i = 1, 2, my(ca = loccls(LOC[i], a), found = 0);
     if(ca != vector(#ca),
       for(t = 1, 40, my(b = Mod(sum(j = 0, 11, random([-9, 9])*x^j), nf.pol)); if(b != 0 && nfhilbert(nf, a, b, S[i]) == -1, found = 1; break));
       tot++; if(!found, bad++))));
 print("class map versus Hilbert symbols and multiplicativity: ", tot, " tests, failures ", bad);}

\\ ---------------------------------------------------------------------------------------
\\ scalars Q_2^*/squares = <-1, 2, 5>
sc = apply(c -> cls2(Mod(c, nf.pol) + 0), [-1, 2, 5]);
SC = Mod(Mat(apply(v -> v~, sc)), 2);
print("classes of the scalars -1, 2, 5: rank ", matrank(SC), "; class of 2 trivial: ", sc[2] == vector(DIM2));
{my(k1 = 0, k2 = 0); forvec(e = vector(3, i, [0, 1]), if(e != [0,0,0],
   my(c = (-1)^e[1]*2^e[2]*5^e[3], v1 = loccls(LOC[1], Mod(c, nf.pol) + 0), v2 = loccls(LOC[2], Mod(c, nf.pol) + 0));
   if(v1 == vector(#v1), k1++; print("   ", c, " is a square in L_1 (degree 4)"));
   if(v2 == vector(#v2), k2++; print("   ", c, " is a square in L_2 (degree 8)"))));
 print("non-trivial classes of Q_2^* that are squares in L_1: ", k1, ", in L_2: ", k2);}

\\ ---------------------------------------------------------------------------------------
\\ local image at 2: points of H over Q_2 and over quadratic extensions, base point (0,7)
base = cls2(-th);
issq2(r) = my(w); if(r == 0, return(0)); w = valuation(r, 2); (w % 2 == 0) && ((r/2^w) % 8 == 1);
IM = List(); IMsrc = List();
{addimg(v, src) =
  my(cur = concat(Vec(IM), sc), M = Mod(Mat(apply(u -> u~, cur)), 2), M2 = Mod(Mat(apply(u -> u~, concat(cur, [v]))), 2));
  if(matrank(M2) > matrank(M), listput(IM, v); listput(IMsrc, src); 1, 0);
}
\\ rational abscissae, 2-adically spread: t = a/2^k
{for(k = 0, 5, forstep(a = -257, 257, if(k, 2, 1),
   my(t0 = a/2^k);
   if(issq2(subst(f, T, t0)), addimg((cls2(t0 - th) + base) % 2, Str("T = ", t0)))));}
print("after rational abscissae: ", #IM, " independent classes modulo scalars, from ", Vec(IMsrc));
\\ quadratic points: T^2 + b T + c irreducible over Q_2, f(tau) a square in Q_2(tau)
{quadsq(b, c) =   \\ 1 if u = T^2+bT+c is irreducible over Q_2 and f(tau) is a square in Q_2(tau)
  my(dsc = b^2 - 4*c, K, pr, loc, ftau, e, bid, pi, v, u, l, ev);
  if(dsc == 0 || issq2(dsc), return(0));
  K = nfinit(y^2 + b*y + c);
  pr = idealprimedec(K, 2); if(#pr != 1, return(0)); pr = pr[1];
  ftau = subst(f, T, Mod(y, K.pol));
  if(ftau == 0, return(0));
  e = pr.e; bid = idealstar(K, idealpow(K, pr, 2*e + 1), 1);
  pi = nfbasistoalg(K, pr.gen[2]); if(nfeltval(K, pi, pr) != 1, pi = nfbasistoalg(K, idealappr(K, Mat([pr, 1]))));
  v = nfeltval(K, ftau, pr); if(v % 2, return(0));
  u = ftau/pi^v; l = ideallog(K, u, bid);
  ev = select(i -> bid.cyc[i] % 2 == 0, [1..#bid.cyc]);
  for(i = 1, #ev, if(l[ev[i]] % 2, return(0)));
  1;
}
{for(b = -24, 24, for(c = -24, 24,
   if(#IM >= 6, break(2));
   if(quadsq(b, c), addimg(cls2(th^2 + b*th + c), Str("T^2 + ", b, " T + ", c)))));}
print("after quadratic points: ", #IM, " independent classes modulo scalars");
print("generators used: ", Vec(IMsrc));
W2 = Mod(Mat(apply(u -> u~, concat(Vec(IM), [sc[1], sc[3]]))), 2);
print("dim of (local image at 2) + (scalars) inside L_2^*/squares (dim ", DIM2, "): ", matrank(W2), "  [expected 6 + 2]");
\\ exhaustion test: no further class from a much larger sample enlarges the span
{my(extra = 0, tried = 0);
 for(k = 0, 8, forstep(a = -1025, 1025, if(k, 2, 1), my(t0 = a/2^k);
   if(issq2(subst(f, T, t0)), tried++; my(v = (cls2(t0 - th) + base) % 2); if(matrank(matconcat([W2, Mod(v~, 2)])) > matrank(W2), extra++))));
 for(b = -32, 32, for(c = -32, 32, if(quadsq(b, c), tried++; my(v = cls2(th^2 + b*th + c)); if(matrank(matconcat([W2, Mod(v~, 2)])) > matrank(W2), extra++))));
 print("further local divisors tested: ", tried, "; classes outside the span: ", extra, "  [must be 0, since dim J(Q_2)/2 - 1 = 6]");}

\\ ---------------------------------------------------------------------------------------
\\ global generators of L(S,2): -1, fundamental units, S-units
su = bnfsunit(bnf, S);
gens = concat([Mod(-1, nf.pol) + 0], concat(bnf.fu, su[1]));
gens = apply(u -> if(type(u) == "t_POLMOD", u, Mod(u, nf.pol)), gens);
print("number of generators of the S-units modulo squares: ", #gens, " (1 + ", #bnf.fu, " + ", #su[1], ")");
\\ independence modulo squares, proved by residues at auxiliary primes of degree one
{my(rows = List(), q = 100);
 while(#rows < 60, q = nextprime(q + 1);
   my(dec = idealprimedec(nf, q));
   foreach(dec, pp, if(pp.f == 1 && pp.e == 1,
     my(mo = nfmodprinit(nf, pp), r = vector(#gens, j, my(z = nfmodpr(nf, gens[j], mo)); if(z == 0, error("unit not a unit")); if(issquare(z), 0, 1)));
     listput(rows, r))));
 print("rank modulo squares of the generators, from quadratic residue symbols at 60 degree-one primes: ", matrank(Mod(Mat(apply(r -> r~, Vec(rows))), 2)));}

C2 = Mod(Mat(apply(u -> cls2(u)~, gens)), 2);                 \\ DIM2 x 12
\\ real places, sorted by the value of theta
r1 = nf.sign[1];
thv = vector(r1, k, subst(lift(th), x, nf.roots[k]));
perm = vecsort(thv, , 1);
print("real embeddings of theta, sorted: ", apply(z -> precision(z, 6), vecextract(thv, perm)));
{my(sgn = vector(r1, k, sign(subst(f, T, (vecextract(thv, perm)[k] + if(k < r1, vecextract(thv, perm)[k+1], 10^6))/2))));
 print("sign of f between consecutive real roots (last entry: beyond the largest root): ", sgn);}
sg = apply(u -> my(s = nfeltsign(nf, u)); vector(r1, k, if(s[perm[k]] < 0, 1, 0)), gens);   \\ sorted sign bits
SG = Mod(Mat(apply(v -> v~, sg)), 2);                                               \\ 8 x 12
\\ image of J(R) times scalars: sign bits equal on the pairs (2,3), (4,5), (6,7), (8,1)
RE = matrix(4, r1, i, j, 0);
RE[1,2] = 1; RE[1,3] = 1; RE[2,4] = 1; RE[2,5] = 1; RE[3,6] = 1; RE[3,7] = 1; RE[4,8] = 1; RE[4,1] = 1;
RC = Mod(RE, 2)*SG;                                                                          \\ 4 x 12
\\ norm condition: N(xi) a rational square: even number of negative real signs, v_{P1} even
NC = Mod(matconcat([Mat(vector(#gens, j, vecsum(sg[j]) % 2)); Mat(vector(#gens, j, nfeltval(nf, gens[j], S[1]) % 2))]), 2);
\\ solve: C2 x in span(W2), RC x = 0, NC x = 0
nW = matsize(W2)[2];
BIG = matconcat([C2, W2; RC, Mod(matrix(4, nW), 2); NC, Mod(matrix(2, nW), 2)]);
K = matker(BIG);
print("rank of the conditions on the 12 generators: real ", matrank(RC), ", norm ", matrank(NC), ", dyadic ", 12 - matsize(matker(matconcat([C2, W2])))[2], ", all ", 12 - matsize(K)[2]);
print("number of words satisfying all conditions: 2^", matsize(K)[2]);
{my(Kx = K[1..12, ], e1 = Mod(vectorv(12, i, i == 1), 2));   \\ the word -1 is the first generator
 print("the scalar -1 is among them: ", matrank(matconcat([Kx, e1])) == matrank(Kx), "; the words are distinct as S-units modulo squares: ", matrank(Kx) == matsize(K)[2]);}
print("=> dim of the fake Selmer group <= ", matsize(K)[2] - 1, ";  rank J(Q) + dim J(Q)[2] <= ", matsize(K)[2], ";  with dim J(Q)[2] >= 1: rank <= ", matsize(K)[2] - 1);

\\ ---------------------------------------------------------------------------------------
t0 = getabstime();
cert = bnfcertify(bnf);
print("bnfcertify (unconditional class group and units): ", cert, "   [", (getabstime() - t0)\1000, " s]");

\\ A second, elementary certificate that L(S,2) is spanned by the twelve generators above:
\\ (1) class number one: every prime ideal of norm at most the Minkowski bound is principal,
\\     with an explicit generator whose ideal is recomputed and compared;
\\ (2) the generators are independent modulo squares (the residue-symbol rank above), so the
\\     computed S-unit group has odd index in the full one.
{my(mb = floor((4/Pi)^nf.sign[2] * 12!/12^12 * sqrt(abs(nf.disc))), bad = 0, cnt = 0, t1 = getabstime());
 forprime(p = 2, mb,
   foreach(idealprimedec(nf, p), pr, if(pr.p^pr.f <= mb,
     cnt++;
     my(r = bnfisprincipal(bnf, pr));
     if(idealhnf(nf, r[2]) != idealhnf(nf, pr), bad++))));
 print("Minkowski bound ", mb, ": prime ideals of norm up to the bound: ", cnt, ", not shown principal by an explicit generator: ", bad, "   [", (getabstime() - t1)\1000, " s]");}
quit;
