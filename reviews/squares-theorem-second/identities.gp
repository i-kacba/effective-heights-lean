\\ Symbolic verification of every polynomial identity used in PROOF-REWRITTEN.md.
\\ Run:  gp -q identities.gp
\\ variable priorities (first created = highest): the truncation and series variables come first
TT; zs; z1; z2; zz; aa; yp; yq;
nfail = 0; ntest = 0;
chk(name, cond) = { ntest++; if(cond, print("PASS  ", name), nfail++; print("FAIL  ", name)); };

\\ (I1) halving a line.  a^2 = b^2 - D, c^2 = b^2 + D.  Work modulo c^2 = 2b^2 - a^2, D = b^2 - a^2.
{
my(D=b^2-a^2, red(f)=lift(Mod(f, c^2-2*b^2+a^2)), U=(a+b)*(b+c), V=U*(a+c));
chk("I1  U-D = (a+b)(a+c)", red(U-D-(a+b)*(a+c))==0);
chk("I1  U+D = (b+c)(a+c)", red(U+D-(b+c)*(a+c))==0);
chk("I1  V^2 = U^3 - D^2 U", red(V^2-U^3+D^2*U)==0);
chk("I2  3U^2 - D^2 = 2V(a+b+c)   (tangent slope a+b+c)", red(3*U^2-D^2-2*V*(a+b+c))==0);
chk("I2  (a+b+c)^2 - 2U = b^2", red((a+b+c)^2-2*U-b^2)==0);
}
\\ (I3) duplication on y^2 = x^3 - D^2 x from the tangent construction
{
my(lam=(3*x^2-D^2)/(2*y), x2=lam^2-2*x, num=numerator(x2-(x^2+D^2)^2/(4*y^2)));
chk("I3  x(2R) = (x^2+D^2)^2/(4y^2) on the curve", lift(Mod(num, y^2-x^3+D^2*x))==0);
my(X=A/B);
chk("I3  X(2R) = (A^2+B^2)^2/(4AB(A^2-B^2))", (X^2+1)^2/(4*X*(X^2-1))==(A^2+B^2)^2/(4*A*B*(A^2-B^2)));
}
\\ (I4) the two duplication forms
chk("I4  (A^2+B^2)^2 + 4AB(A^2-B^2) = (A^2+2AB-B^2)^2", (A^2+B^2)^2+4*A*B*(A^2-B^2)==(A^2+2*A*B-B^2)^2);
chk("I4  (A^2+B^2)^2 - 4AB(A^2-B^2) = (A^2-2AB-B^2)^2", (A^2+B^2)^2-4*A*B*(A^2-B^2)==(A^2-2*A*B-B^2)^2);
chk("I4  (A+B)^4 - (A^2+2AB-B^2)^2 = 4AB^2(A+2B)", (A+B)^4-(A^2+2*A*B-B^2)^2==4*A*B^2*(A+2*B));
\\ (I5) chord formulas on Y^2 = X^3 - X  (yp, yq the ordinates)
{
my(red(f)=lift(Mod(lift(Mod(f, yp^2-u^3+u)), yq^2-v^3+v)), lam=(yp-yq)/(u-v), lamm=(yp+yq)/(u-v), binf=(u+v)*(u*v-1));
chk("I5  X(P+Q) (u-v)^2 = b - 2 yp yq", red(numerator((lam^2-u-v)*(u-v)^2-(binf-2*yp*yq)))==0);
chk("I5  X(P-Q) (u-v)^2 = b + 2 yp yq", red(numerator((lamm^2-u-v)*(u-v)^2-(binf+2*yp*yq)))==0);
chk("I5  b^2 - 4(u^3-u)(v^3-v) = (u-v)^2 (uv+1)^2", binf^2-4*(u^3-u)*(v^3-v)==(u-v)^2*(u*v+1)^2);
}
\\ (I6) parameter identity:  tau = -X/Y,  1/tau^2 = X - 1/X
chk("I6  Y^2/X^2 = X - 1/X on Y^2 = X^3 - X", (X^3-X)/X^2==X-1/X);
chk("I6  (u-1/u) - (v-1/v) = (u-v)(1+1/(uv))", (u-1/u)-(v-1/v)==(u-v)*(1+1/(u*v)));
\\ (I7) the (1,1,2) shape:  r = v/u, k = D/u, on y^2 = x^3 - D^2 x
{
my(red(f)=lift(Mod(lift(Mod(f, yp^2-u^3+D^2*u)), yq^2-v^3+D^2*v)), r=v/u, k=D/u, F=(1+r)*(r-k^2), J=2*yp*yq/u^3, lam=(yp-yq)/(u-v), lamm=(yp+yq)/(u-v));
chk("I7  x(P+Q)/u = (F - J)/(1-r)^2", red(numerator((lam^2-u-v)/u-(F-J)/(1-r)^2))==0);
chk("I7  x(P-Q)/u = (F + J)/(1-r)^2", red(numerator((lamm^2-u-v)/u-(F+J)/(1-r)^2))==0);
chk("I7  J^2 = 4(1-k^2) r (r^2-k^2)", red(numerator(J^2-4*(1-k^2)*r*(r^2-k^2)))==0);
chk("I7  F - (1-r)^2 = r(3-k^2) - (1+k^2)", F-(1-r)^2==r*(3-k^2)-(1+k^2));
}
\\ (I8) the Gram test in product form
chk("I8  prod(h+b) - b*sum prod_{j!=i}(h_j+b) = xyz - b^2(x+y+z) - 2b^3", (x+b)*(y+b)*(z+b)-b*((y+b)*(z+b)+(x+b)*(z+b)+(x+b)*(y+b))==x*y*z-b^2*(x+y+z)-2*b^3);
\\ (I9) scaling to the 2-adic model:  x = 4x', y = 8y'
chk("I9  y^2 = x^3 - D^2 x  <=>  y'^2 = x'^3 - (D/4)^2 x'", (8*yy)^2-(4*xx)^3+D^2*(4*xx)==64*(yy^2-xx^3+(D/4)^2*xx));

\\ (I10) the formal group law of  y^2 = x^3 + a x  (a_4 = a, all other a_i = 0),
\\ computed to total degree NN from Silverman's construction (IV.1):  w = z^3 + a z w^2,
\\ line through (z1,w1),(z2,w2), third point, inversion z -> -z.
NN = 13;
\\ truncation of a polynomial in z1,z2 to total degree <= NN
tr(f) = subst(truncate(subst(subst(f, z1, TT*z1), z2, TT*z2) + O(TT^(NN+1))), TT, 1);
wser = 0; for(it=1, NN, wser = zs^3 + aa*zs*wser^2 + O(zs^(NN+4)));
chk("I10 w(z) = z^3 + a z^7 + 2a^2 z^11 + ...", truncate(wser + O(zs^12)) == zs^3 + aa*zs^7 + 2*aa^2*zs^11);
wp = truncate(wser);
\\ slope lambda = (w(z2)-w(z1))/(z2-z1) = sum_n c_n (z2^n - z1^n)/(z2 - z1)
lam = tr(sum(n=3, poldegree(wp,zs), polcoef(wp,n,zs)*sum(i=0,n-1, z1^i*z2^(n-1-i))));
nu = tr(subst(wp,zs,z1) - lam*z1);
\\ substituting w = lam z + nu into w = z^3 + a z w^2 :
\\ (1 + a lam^2) z^3 + 2 a lam nu z^2 + (a nu^2 - lam) z - nu = 0, sum of roots = -2 a lam nu/(1 + a lam^2)
\\ third root z3 = -z1 - z2 - 2 a lam nu/(1+a lam^2);  F = -z3  (inversion is z -> -z)
al = tr(aa*lam^2);
inv = 0; sg = 1; for(kk=0, NN, inv = tr(inv + sg); sg = tr(-sg*al));     \\ 1/(1+al) truncated
FG = tr(z1 + z2 + 2*aa*tr(tr(lam*nu)*inv));
chk("I10 F has integer coefficients (in Z[a])", denominator(content(FG))==1);
chk("I10 F = z1 + z2 + (terms divisible by z1 z2)", subst(FG,z2,0)==z1 && subst(FG,z1,0)==z2);
chk("I10 F(z,-z) = 0 to the computed order (divisible by z1+z2)", subst(FG,z2,-z1)==0);
GG = FG/(z1+z2);
chk("I10 F/(z1+z2) is a polynomial with constant term 1", denominator(GG)==1 && subst(subst(GG,z1,0),z2,0)==1);
chk("I10 F(z1,z2) = F(z2,z1)", subst(subst(subst(FG,z1,zz),z2,z1),zz,z2)==FG);
evF(av,s1,s2) = subst(subst(subst(FG,aa,av),z1,s1),z2,s2);
\\ a point of the formal group from a parameter: (x,y) = (z/w(z), -1/w(z)),
\\ w the p-adic fixed point of w = z^3 + a z w^2
ptof(av,tz,pr) = { my(wv=tz^3); for(it=1,pr, wv = tz^3 + av*tz*wv^2); [tz/wv, -1/wv] };
assoc_ok = 1; add_ok = 1; val_ok = 1; curve_ok = 1;
{
for(trial=1,24,
  my(p=[2,3,5,7][1+trial%4], pr=80, av=-(p^(trial%3)*(1+random(40)))^2, t1, t2, t3, P, Q, lm, x3, y3, zr, zf, l, r);
  t1=p*(1+random(10^5))+O(p^pr); t2=p*(1+random(10^5))+O(p^pr); t3=p*(1+random(10^5))+O(p^pr);
  l=evF(av,evF(av,t1,t2),t3); r=evF(av,t1,evF(av,t2,t3));
  if(valuation(l-r,p) < NN+1, assoc_ok=0);
  P=ptof(av,t1,pr); Q=ptof(av,t2,pr);
  if(valuation(P[2]^2-P[1]^3-av*P[1],p) < 20, curve_ok=0);
  if(valuation(t1-t2,p) < 30,
    lm=(Q[2]-P[2])/(Q[1]-P[1]); x3=lm^2-P[1]-Q[1]; y3=-(lm*(x3-P[1])+P[2]);
    zr=-x3/y3;
    zf=evF(av,t1,t2);
    if(valuation(zr-zf,p) < NN+1, add_ok=0);
    if(valuation(zr,p) != valuation(t1+t2,p), val_ok=0)));
}
chk("I10 associativity p-adically to the computed order", assoc_ok);
chk("I10 parameter points lie on the curve", curve_ok);
chk("I10 z(P+Q) = F(z(P),z(Q)) mod p^(NN+1) on p-adic points (p=2,3,5,7, also non-minimal a)", add_ok);
chk("I10 v(z(P+Q)) = v(z(P)+z(Q)) on the same points", val_ok);
d2 = tr(subst(FG,z2,z1));
chk("I10 [2]z = 2z + O(z^5), no even terms", polcoef(d2,1,z1)==2 && polcoef(d2,2,z1)==0 && polcoef(d2,3,z1)==0 && polcoef(d2,4,z1)==0);
print("     [2]z = ", d2 + O(z1^10));
print();
print("checks run: ", ntest, ", failures: ", nfail);
if(nfail==0, print("ALL PASS"), print("SOME CHECK FAILED"));
quit(nfail>0);
