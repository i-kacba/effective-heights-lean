# The Ramanujan line has no affine rational point

**Theorem (proved here, unconditional, with computational certificates).** There is no \(s\in\mathbf Q\) for which
\[
             s,\qquad s+999,\qquad 47385-s,\qquad 46657-s
\]
are all rational cubes. Signs, zero entries and coincidences are allowed in the theorem. The smooth projective genus-55 cover has exactly one rational point, above infinity. By Part IV the explicit threefold \(Y\) of (1) therefore contains **no positive grid of nine distinct rational cubes**. The line theorem has an independent proof below. Its application to the whole threefold uses the genus-four determination in Part IV. [Disk certificate](ramanujan_disk.gp) · [Threefold reduction](PART4.md#4-the-threefold-the-ramanujan-line-and-the-two-cubic-field-ranks)

**Method (proved here).** The prime for elliptic Chabauty is **61**. The field is \(K=\mathbf Q(g)\), \(g^3=37\), in which 61 splits completely. A three-isogeny descent over \(K\) uses the finite primes \(2,3,5,7,13,37\). All ten elliptic quotient classes over \(\mathbf Q\) have positive rank. A genus-two quotient has Jacobian rank one, and its elliptic image over \(K\) has rank two. Reduction of the original four cube conditions at 61 puts every possible affine point in one specified disk of the genus-two quotient. That disk contains precisely one point compatible with the global Mordell–Weil logarithms. It is the point at infinity. The auxiliary prime 211 sharpens the two rank-one pairwise restrictions in §4.

## 1. The forced disk and the elliptic map

**Proved here / computed with certificate.** Absorb the two minus signs into the roots. Put \(A=\{-999,0,46657,47385\}\) and write \(u_a^3=s-a\). Direct enumeration of all 61 residues gives
\[
   \{s_0\in\mathbf F_{61}:s_0-a\in\mathbf F_{61}^3
                                      \text{ for every }a\in A\}=\varnothing,
\]
with zero included among the cubes. Hence every affine rational solution must have \(v_{61}(s)<0\). Since \(s\) is a cube, write this valuation as \(-3n\), \(n\ge1\). Above \(s=\infty\), use homogeneous coordinates \([U_{-999}:U_0:U_{46657}:U_{47385}:V]\) with \(u_i=U_i/V\). The three differences of the \(U_i^3\) are the corresponding constants times \(V^3\). At \(V=0\) the four cubes are equal and nonzero. Their ratios give 27 geometric points and a single rational one, \([1:1:1:1:0]\). These points are smooth, since the three differences have independent derivatives in the nonzero root coordinates. On the affine chart at most one radical vanishes, and the same equations are smooth there. [Finite residue test](ramanujan_disk.gp)

**Proved here.** Keep the three roots at \(-999,0,47385\) and put
\[
 w=\frac{u_{-999}u_0}{3u_{47385}},\qquad h=\frac{2s+999-27w^3}{27}.
\]
Eliminating \(s\) gives the genus-two curve
\[
              C:\qquad h^2=w^6-7094w^3+1369.
\]
Indeed \(27w^3=s(s+999)/(s-47385)\), and the displayed equation is the discriminant of the quadratic for \(s\). Its sextic is squarefree. The residue test already excludes \(s=47385\). For \(v_{61}(s)=-3n\) we have \(v_{61}(w)=-n\) and
\[
       \frac{h}{w^3}=\frac{2s+999}{27w^3}-1\equiv1\pmod{61}.
\]
Thus every possible affine solution maps to the disk of \(I_+\), the infinity point with \(h/w^3\to+1\). Its local parameter \(\tau=1/w\) has valuation \(n\). The other rational point \(I_-\) at infinity on \(C\) is outside the disk. The known point \((w,h)=(-1,92)\) above \(s=729\) is a point of the *three*-condition quotient.

**Proved here.** Put \(X=-w/g,\ H=-h/37\) over \(K\). Then \(H^2=X^6+(7094/37)X^3+1\). The involution \((X,H)\mapsto(1/X,-H/X^3)\) fixes
\[
 \xi=X+1/X,\qquad V_1=H(X-1)/X^2,\qquad
 V_1^2=(\xi-2)(\xi^3-3\xi+7094/37).
\]
For \(q=37,\ \lambda=7168/37,\ A_0=3q=111,\ B=q^3\lambda=9812992\), the elliptic map is
\[
 x=\frac{q^2\lambda}{\xi-2},\qquad y=\frac{q^3\lambda V_1}{(\xi-2)^2},
 \qquad E:\ y^2=x^3+(A_0 x+B)^2.
\]
The image of \(I_+\) is the flex \(T=(0,B)\). Write \(P\) for the image of \((-1,92)\) and take the rational point
\[
                  R=(384442663/8649,\ 14054190574564/804357).
\]
The certificate checks both rational-function identities and both elliptic points exactly. [Map, points and finite arithmetic](ramanujan_disk.gp)

## 2. Exact ranks and saturation

**Computed with certificate.** The algebraic ranks are \(\operatorname{rank}E(\mathbf Q)=1\) and \(\operatorname{rank}E(K)=2\). PARI's rational two-descent gives matching bounds for the first. For the cubic field, take \(\phi:E\to E'=E/\langle T\rangle\) and its dual \(\psi:E'\to E\). The tangent function \(y-A_0x-B\) represents the \(\psi\)-descent. Its divisor is \(3(T)-3(O)\). At a prime outside \(2B\) its valuation is a multiple of three on any local point. To see this, multiply by \(y+A_0x+B\) to obtain \(x^3\). For integral points the two factors cannot both vanish in the residue field when \(x\) does, and at a pole the valuation of \(y\) is \(3v(x)/2\). The exceptional flexes give the classes of \(\pm(2B)^{\pm1}\), with the sign a cube. PARI certifies the class group of \(K\) of order three. A prime above \(2B\) generates it, so the possible classes are represented by units away from the primes of \(2B\). This group modulo cubes has dimension five. [Cubic-field certificate](ramanujan_disk.gp) · [Refereed isogeny-descent derivation in Part III](../../reviews/fibrations/REVIEW-PART3.md)

For a finite place \(v\), the local cokernel-to-kernel ratio of \(\psi\) is
\[
 c_v(\psi)=\frac{c_v(E)}{c_v(E')}\,(\mathrm Nv)^{v(3u_E/u_{E'})},
\]
where the \(c_v\)'s on the right are Tamagawa numbers and \(u_E,u_{E'}\) are the scalings to minimal equations. The normalized Vélu isogeny has unit differential scale in the displayed equations and its dual has scale three. In standard PARI prime order, the exponents \(\log_3 c_v(\psi)\) above \(2,3,5,7,13,37\) are respectively \((1,1),(0,0),(0,-1),(1),(-1),(0)\). The real contribution is zero and the complex one is \(-1\), giving global exponent zero. All other places have good reduction and residue characteristic different from three. The required local image dimension is \(\log_3 c_v(\psi)+\dim_{\mathbf F_3}\mu_3(K_v)\). At three, \(37\equiv1\bmod9\), so the completions are \(\mathbf Q_3\) and \(\mathbf Q_3(\sqrt{-3})\). [Isogeny Selmer ratio and local formula](https://doi.org/10.1215/00127094-2019-0031)

The restrictions of dimension zero and the one-dimensional restriction at the ramified place \(v\mid3\) suffice. At that last place use elliptic abscissa \(2\) and tentative ordinate \(Y=-6-3g\). With \(f=2^3+(2A_0+B)^2\) and \(J=Y-2A_0-B\) one has
\[
                     v(Y)=3,\qquad v(Y^2-f)=9,\qquad v(J)=0 .
\]
Hensel produces an exact square root differing from \(Y\) by an element of valuation at least six. The unit \(J\) thus gives the true tangent class modulo \(v^5\), and its local signature is nonzero. Valuation and the unit residue modulo \(v^{2e+1}\) at three, or modulo \(v\) away from three, suffice to compute classes modulo cubes. The five global unit columns satisfy a matrix of rank four over \(\mathbf F_3\), giving \(s_\psi=\dim\mathrm{Sel}_\psi\le1\). The global isogeny formula gives \(s_\psi-s_\phi=-1\), since \(E[\phi](K)\) has order three and \(E'[\psi](K)\) has order one. Factoring multiplication by three gives \(\operatorname{rank}E(K)\le s_\psi+s_\phi-1\le2\). The field certification, local generator and matrix calculation use no conjectural class-group or Tate–Shafarevich input. [Certificate](ramanujan_disk.gp)

**Proved here / computed with certificate.** At 61 all three embeddings of \(K\) land in \(\mathbf Q_{61}\), with \(g\equiv18,51,53\) in that order. The curve has good reduction and \(\#E(\mathbf F_{61})=54\). Define the three-coordinate logarithm \(\ell(Q)=\log(54Q)/61\), using \(dx/(2y)\). It is integral on all of \(E(K)\). The columns below are \(\ell(R),\ell(P)\) and the embeddings of \(g\), reduced modulo 61:
\[
           M=\begin{pmatrix}34&27&18\\34&6&51\\34&28&53\end{pmatrix},
           \qquad\det M\equiv57\pmod{61}.
\]
The computation lifts the three roots of \(g^3=37\) modulo \(61^2\) and uses exact projective elliptic arithmetic modulo \(61^2\). In the formal group, \(\log\) agrees with \(-x/y\) modulo \(61^2\), and a translation to short Weierstrass coordinates gives the same first digit. The first two columns prove independence, attain the rank upper bound, and certify 61-saturation modulo torsion. In particular their integral span is the entire integral lattice of their two-dimensional \(\mathbf Q_{61}\)-span because one of their \(2\)-minors is a unit. [Exact determinant](ramanujan_disk.gp)

**Proved here.** The Jacobian of \(C\) has rational rank exactly one. The three conjugates of the elliptic map induce a homomorphism to \(\operatorname{Res}_{K/\mathbf Q} E\) with image in the kernel of the trace. Their sum on the Jacobian vanishes by the order-three rotation \(X\mapsto\zeta_3X\), whose quotient has genus zero. The pullback \(d\xi/V_1=(X+1)dX/H\) and its rotates span both holomorphic differentials, so the image has dimension two. The trace kernel is connected of dimension two, as is seen on \(E^3\) after extending constants. This proves an isogeny with the trace kernel. The trace contains \(3E(\mathbf Q)\) from diagonal points, giving the rank difference \(2-1=1\). Section 4 excludes rank zero for every elliptic quotient, so genus two is the smallest genus with a deficient Jacobian factor here. [Trace construction in Part II](PART2.md#3-the-ramanujan-line)

## 3. Isolating infinity at every depth

**Proved here.** On the disk of \(I_+\), \(h/w^3\) is the root with constant term one of
\[
                  (h/w^3)^2=1-7094\tau^3+1369\tau^6 .
\]
Its Taylor coefficients are 61-integral by Hensel. Since \(1/X=-g\tau\), the formula for \(x\) becomes \(q^2\lambda(1/X)/(1-1/X)^2\). Both elliptic coordinates are integral power series in \(\tau\) here and \(y(0)=B\) is a 61-adic unit. In each embedding the pullback of the invariant differential is
\[
       \frac{dx}{2y}
             =\left(-\frac{g}{2q}+O(\tau)\right)d\tau,
             \qquad O(\tau)\in\tau\mathbf Z_{61}[[\tau]].
\]
Translation by \(T\) into the formal group integrates this differential on the residue disk. Write \(Q(\tau)\) for the elliptic image. For \(v_{61}(\tau)=n\ge1\),
\[
 \frac{\log(54Q(\tau))}{61^n}
 \equiv -\frac{54}{2q}\frac{\tau}{61^n}\,(18,51,53)^{\mathsf T}
                                                    \pmod{61}.
\]
Here \(54T=O\), and an integrated term of degree \(j\ge2\) has valuation at least \(jn-v_{61}(j)\ge n+1\). The scalar on the right is a unit.

If \(Q(\tau)\in E(K)\), the vector on the left lies in the two-dimensional global logarithm space. It is integral, so by saturation its reduction lies in the span of the first two columns of \(M\). The unit multiple of the third column on the right cannot lie there. This rules out every nonzero \(\tau\) in the disk. Precisely one compatible point remains at \(\tau=0\), namely \(I_+\). The rational point of the genus-55 cover above it is displayed in §1. This proves the theorem at arbitrary height.

## 4. All elliptic quotients over the rationals

**Computed with certificate / proved here.** The table lists every elliptic isogeny class over \(\mathbf Q\) admitting a nonconstant map from the genus-55 curve. Use the representative \(E_d:y^2=x^3-432d^2\). A pair of finite branch zeros \(a,b\) gives \(u_a^3-u_b^3=b-a\), with \(d\) the positive cube-free part of \(b-a\). For three finite zeros \(a,b,c\), projection to \([u_a:u_b:u_c]\) gives the diagonal cubic with coefficient vector \((b-c,c-a,a-b)\). It contains \([1:1:1]\), and its Jacobian has \(d\) the cube-free part of the absolute product of the coefficients. The last column gives the abscissae of independent points on the representative. [Twists, exact points and descent upper bounds](ramanujan_quotients.gp) · [Diagonal cubic identification and independent Part II review](../../reviews/fibrations/REVIEW-PART2.md)

| Finite zeros used | \(d\) | Rank | Independent abscissae |
|---|---:|---:|---|
| \(-999,0\) | 37 | 2 | \(148,444\) |
| \(-999,46657\) | 5957 | 1 | \(3108\) |
| \(-999,47385\) | 28 | 1 | \(84\) |
| \(0,46657\) | 46657 | 2 | \(15132,46657\) |
| \(0,47385\) | 65 | 2 | \(156,676\) |
| \(46657,47385\) | 91 | 2 | \(156,1092\) |
| \(0,46657,47385\) | 125615 | 4 | \(21049,26481,301476,703444/25\) |
| \(-999,46657,47385\) | 44252 | 2 | \(40404,455988\) |
| \(-999,0,47385\) | 67340 | 3 | \(40404,23569,427609/4\) |
| \(-999,0,46657\) | 203021 | 3 | \(26481,35308,2207244/49\) |

For each row the certificate takes exact square roots for the ordinates and compares the algebraic two-descent upper bound with the number of witnesses. At good primes with a simple rational root \(\alpha\) of \(x^3-432d^2\), the quadratic character of \(x-\alpha\) is a homomorphism on the elliptic group modulo doubles, by its even divisor \(2(\alpha,0)-2O\) and leading square at \(O\). The script finds a full-rank matrix of such characters on the witnesses, using only nonzero finite evaluations. No listed curve has rational two-torsion since \(432d^2\) is never a rational cube. This proves independence. Good-prime traces distinguish the ten isogeny classes. [Rank and independence certificate](ramanujan_quotients.gp)

**Proved here / computed with certificate, rank-one restrictions.** Both rank-one pairs have infinitely many points and both admit the positive pair given by \(s=45657\). Before the Chabauty test, they already impose divisibilities on the image of a hypothetical completion. Its images lie in \(244E_{5957}(\mathbf Q)\) and \(35E_{28}(\mathbf Q)\) under the respective Fermat identifications with the rational flex at infinity as origin. Indeed the four-form residue test forces negative valuation of \(s\) at both 61 and 211. Each pair reduces to a flex at infinity at both primes, hence its image is killed by 3. The groups over \(\mathbf Q\) are torsion-free by exact torsion computation. At 61 and 211 the displayed witness on \(E_{5957}\) has orders 4 and 183, while that on \(E_{28}\) has orders 21 and 15. The order of the reduction of a primitive global generator is a multiple of the witness order. Thus its coefficient must be divisible by \(4\cdot61\) or \(7\cdot5\), respectively. [Reduction-order certificate](ramanujan_quotients.gp)

**Proved here / computed with certificate, exhaustiveness.** Over \(\mathbf Q(\zeta_3)\) the deck group is \((\mathbf Z/3)^4\). A nontrivial character up to sign is specified by five exponents on the branch set \(A\cup\{\infty\}\), summing to zero modulo three. Its cyclic cubic quotient has genus \(m-2\) for support of size \(m\), by Riemann–Hurwitz. There are ten genus-one character pairs (three equal nonzero exponents), fifteen genus-two pairs (two plus, two minus), and five genus-three pairs (four plus, one minus). Support two contributes genus zero. Each cyclic quotient is defined over \(\mathbf Q\) by adjoining the corresponding product of radicals. Their pullback differentials are in disjoint character pairs and their dimensions add to \(10+30+15=55\), giving a rational isogeny decomposition. For a pair of finite zeros the cyclic quotient is obtained with the function \(u_a u_b\). For three finite zeros, the projective cubic admits the functions \((u_a/u_c)^3=(s-a)/(s-c)\), which recovers \(s\), and \(u_a u_b/u_c^2\), whose cube is \((s-a)(s-b)/(s-c)^2\). These give nonconstant maps between genus-one curves, hence isogenies on Jacobians.

For the twelve genus-two characters supported at infinity take \(z^3=(s-a)(s-b)/(s-c)\) as in §1, without scaling. Their sextics are \(z^6+2(a+b-2c)z^3+(a-b)^2\). For the three characters supported at the four finite zeros write \(d=47385\), \(u=1/(s-d)\). The other three ratios have the form \(1+l_i u\) with \(l_i=d-a_i\). Take
\[
 z^3=\frac{(1+l_i u)(1+l_j u)}{1+l_k u}.
\]
The discriminant in \(u\), divided by \(l_k^2\), is \(z^6+B_1z^3+C_1^2\) with \(B_1=(4l_i l_j-2(l_i+l_j)l_k)/l_k^2\) and \(C_1=(l_i-l_j)/l_k\). For each of these fifteen sextics the certificate exhibits a good prime with irreducible degree-four Frobenius polynomial.

For the five genus-three characters use \(y^3=\prod_{a\in A}(s-a)\) when the exceptional branch is infinity. When it is \(d\in A\), put \(u=1/(s-d)\) and obtain \(y^3=u\prod_{a\ne d}(1+(d-a)u)\). These smooth quartic Picard models have one point at infinity. For the exceptional branches \(-999,0,46657,47385,\infty\), respectively, counting over the first three finite extensions at primes \(31,19,31,31,19\) gives irreducible degree-six Frobenius polynomials by Newton's identities. A rational elliptic factor would give an elliptic factor of the good reduction, and hence a degree-two factor of its Frobenius polynomial. Thus none of the twenty higher-dimensional factors adds any rational elliptic isogeny class. [All twenty irreducibility certificates](ramanujan_quotients.gp)

**Reproduction and status.** Run the following in this directory with PARI/GP. The first script checks the line theorem on its own. The second certifies the elliptic list and its exhaustiveness. A preliminary cubic-field descent measured with GNU time in verbose mode used 16,276 KiB peak RSS. The line theorem is a written proof with unconditional computational certificates, pending independent review. It resolves the remaining line in Part IV. [Line certificate](ramanujan_disk.gp) · [Quotient certificate](ramanujan_quotients.gp)

```sh
nice -n 19 gp -fq ramanujan_disk.gp </dev/null
nice -n 19 gp -fq ramanujan_quotients.gp </dev/null
```
