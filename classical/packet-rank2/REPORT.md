# T1. Rank two on the packet plane

Four rational curves give unbounded positive scalene packets with an exact relation of coefficient size at most two. Relations modulo torsion give more, including a rational cubic and a genus-one curve modeled by \(Y^2=X^3-48\). For any primitive integral word \(\lambda\ne0\), the identity fiber has degree \(\|\lambda\|_2^2-1\) with multiplicities and before removing the three coordinate axes. Every geometric component below the twist cover has genus at most \(1+9\|\lambda\|_2^2\). At rank two,
\[
 \|\lambda\|_\infty\le\frac{2h}{\sqrt3\,\mu},\qquad
 \|\lambda\|_2\le\frac{\operatorname{tr}G}{\sqrt3\,\mu}
 \le\frac{\sqrt3(\log H+0.63445)}{\mu},
\]
where \(H\) is the primitive line height, \(h=\max_i\widehat h(P_i)\), \(G\) is the mark height Gram matrix, and \(\mu\) is the shortest nonzero lattice height. The geometric and lattice arguments are written proofs awaiting independent review. Computations are exact unless marked numerical. No claims are Lean-checked here.

## 1. Programme A. The fibers

Put \(k=16D\) and work on \(U=\{abcD\ne0\}\subset\mathbb P^2\). Let \(Q_\lambda=\sum_i[\lambda_i]P_i\) on the family \(y^2=x^3+k\). Let \(C^0_\lambda\) be the plane closure of \(Q_\lambda=O\) on \(U\), and \(C^{(n)}_\lambda\) the closure of the exact-order-\(n\) fiber. The rational torsion fiber \(C_\lambda\) is the union of \(C^0_\lambda\) and \(C^{(n)}_\lambda\) for \(n=2,3,6\). Rational torsion on a Mordell curve has exponent dividing six, by good inert reductions of order \(p+1\) and Dirichlet's theorem in progressions. Over \(\overline{\mathbb Q}\) take the union over all positive torsion orders.

On \(U\), the equations for identity, exact order two and exact order three are, respectively, the reduced denominator of \(x(Q_\lambda)\), the numerator of \(y(Q_\lambda)\), and the union of the numerators of \(x(Q_\lambda)\) and \(x(Q_\lambda)^3+4k\). Saturate by \(abcD\). The identity denominator has twice the multiplicities of the identity divisor. The order-six equations come from testing \([2]Q_\lambda\) for order three and removing the order-three fiber. In the variable \(t=x(Q_\lambda)^3/k\) these are \(t=8\) and \(t^3+228t^2+48t+64=0\). These equations work scheme-theoretically on the smooth elliptic family on \(U\) with the indicated multiplicities. At \(O\), \(x,y\) have poles of order two and three. The nonzero order-three test uses the division polynomial \(3x(x^3+4k)\). [Equation generator](relations.py)

**Degree and generic Gram matrix.** Choose a general line \(L\subset\mathbb P^2\). On its degree-six cover \(B\) given by \(w^6=16D\), the maps \(\phi_i\) to \(E:y^2=x^3+1\) use coordinates \(x_i/w^2,y_i/w^3\). Each pulls \(O\) back at the six simple branch points with multiplicity one, giving degree six. Write \(T=a^2+ab+b^2\). The chord law gives
\[
 x(P_a+P_b)=4\{T^2-c^3(a+b)\}/c^2.
\]
After dividing by \(w^2\), this abscissa has double poles at the six branch points and at the six preimages of \(c=0\). Thus \(\deg(\phi_a+\phi_b)=12\). The quadratic degree pairing has Gram matrix \(6I_3\) in the normalization \(\deg\phi_i^*(O)\). For the Hermitian pairing over \(\mathbb Z[\omega]\), \(\deg(\phi_a+[\omega]\phi_b)=12\) by replacing \(a\) by \(\omega a\) in the same chord formula.

At a general branch point take \((a:b:c)=(u^2:v^2:z^2)\) with \(u^3+v^3+z^3=0\), which parametrizes the sextic from its Fermat-cubic normalization. For generic square roots the sign pattern is unique up to simultaneous reversal. The leading formal parameters \(-x/y\) of the normalized marks are proportional to \((u,v,z)w\). For example \(a^3-b^3-c^3=2v^3z^3\) there. No nonzero linear form in \(u,v,z\) vanishes identically on this cubic. Thus the six branch points each contribute exactly one to the identity fiber on a general \(B\). Elsewhere the projection has degree six, and the deck action of \(\mu_6\) preserves the identity and torsion order. The plane degrees, with axes retained and before reduction, are
\[
 d_0=\|\lambda\|_2^2-1,\qquad
 d_{(n)}=J_2(n)\|\lambda\|_2^2\ (n>1),\qquad
 d_{\mid n}=n^2\|\lambda\|_2^2-1.
\]
Here \(J_2(n)=n^2\prod_{p\mid n}(1-p^{-2})\). Removing axes or multiplicities decreases these degrees if a removed component is present. For exact order three the \(x=0\) part has degree \(2\|\lambda\|_2^2\), and the \(x\ne0\) part degree \(6\|\lambda\|_2^2\). The formulas use \(\sum_i|\lambda_i|^2\) for Eisenstein words as well.

**Genus and the quotient.** The cover maps to the divisor \(V\subset E^3\) given by \(y_a y_b+y_a y_c+y_b y_c=-1\), homogenized in the three \(y\)-coordinates. Indeed \(t_i=(y_i-1)/(y_i+1)\) gives \(t_at_bt_c=1\) and \(x_i^3=4t_i/(1-t_i)^2\). The three Kummer classes over \(\mathbb C(t_a,t_b)\) are independent by their valuations at the three distinct divisors \(t_i=1\) on the torus. This proves irreducibility on the open chart. There is no extra boundary component, since the divisor equation does not vanish identically on a coordinate fiber \(t_i=0,\infty,1\). On the packet open the inverse is \((a:b:c)=(1/x_a:1/x_b:1/x_c)\). For example where \(a=1\), \(w^2=4x_a/(x_bx_c)\), \(w^3=-8/(y_b+y_c)\), and \(w=w^3/w^2\). These formulas agree by \((y_i+y_j)(y_i+y_l)=x_i^3\).

Let \(D_i=\{P_i=O\}\). The class of \(V\) is \(3(D_a+D_b+D_c)\), because \(E\to\mathbb P^1_y\) has degree three. Its degree for the product principal polarization \(L_0=\sum_i D_i\) is \(L_0^2[V]=3L_0^3=18\). For primitive \(\lambda\), \(H_\lambda=\ker(\lambda:E^3\to E)\) is a connected abelian surface. The restriction of \(V\) to any translate of \(H_\lambda\) has square \(18\|\lambda\|_2^2\). Indeed \(D_i^2=0\), and intersecting with \(D_i,D_j\) leaves multiplication by \(\lambda_l\) on the remaining elliptic coordinate, of degree \(\lambda_l^2\). This computes the intersection also for \(\lambda_l=0\), by taking general translates. The two surfaces cannot coincide because \(V\) is ample and an abelian subvariety translate is not. Translating an irreducible curve on an abelian surface shows that its self-intersection is nonnegative. Distinct curve components also intersect nonnegatively. Consequently any component \(F\) of the intersection has \(F^2\le18\|\lambda\|_2^2\), and adjunction gives
\[
 g(\widetilde F)\le p_a(F)=1+\frac{F^2}{2}\le1+9\|\lambda\|_2^2.
\]
Riemann–Hurwitz gives the same upper bound for the plane component below it. The plane bound \((d-1)(d-2)/2\) can be sharper at small \(d\). These are upper bounds and do not rule out more low-genus components.

The sharp generic Habegger index of the packet surface is \(s_0=2\). At \(s=1\), each point lies on an anomalous curve cut by freezing one coordinate. At \(s=2\), the only possible anomalies are elliptic translates in \(V\), since \(V\) is not a coset. For each elliptic subgroup \(A\), the locus of \(p\) with \(p+A\subset V\) is proper and closed, as the stabilizer of an ample divisor is finite. There are countably many \(A\), and these loci do not cover the complex surface. Bounded height on the corresponding open applies at rank at most \(3-s_0=1\). [Habegger, *Intersecting subvarieties of abelian varieties with algebraic subgroups of complementary dimension*, Invent. Math. 176 (2009), 405–447](https://doi.org/10.1007/s00222-008-0170-6)

Over \(\mathbb Q\) the Eisenstein relation lattice on the original twist is the scalar extension of the integer relation lattice. Write a relation as \(A+[\omega]B\) torsion, for integer combinations \(A,B\). Conjugation shows \([\omega-\bar\omega]B\) torsion, hence \(B\) and then \(A\) torsion. Twisting does not change those relations. Over a general extension this argument need not apply.

## 2. Identity classification for coefficient bound two

The canonical word is the smaller of the sorted word and sorted negative. Other orderings permute \(a,b,c\). Every component below is absolutely irreducible and has multiplicity one in the identity divisor. The factor and singularity computations use exact chord arithmetic, absolute factorization and local normalization. The table refers to positive rational scalene lines irrespective of whether they extend to a square.

| \(\lambda\) | Degree and geometric genus of each component | Positive points |
|---|---|---|
| \((-1,0,0)\), \((-1,-1,0)\) | Empty on \(U\) | None |
| \((-1,0,1)\) | \(1,0\), \(a=c\) | None, non-scalene |
| \((-1,-1,-1)\) | \(2,0\), \(a^2+b^2+c^2+ab+ac+bc\) | No nonzero real point |
| \((-1,-1,1)\) | \(2,0\), \(T-c(a+b)\) | Infinite, e.g. \((3,6,7)\) |
| \((-2,-1,0)\) | \(4,1\), \(T^2-(a+2b)c^3\) | None by Fermat |
| \((-2,0,1)\) | \(3,0\), \((a-c)^2(a+2c)-b^3\) | Infinite, e.g. \((10,6,7)\) |
| \((-2,-1,-1)\) | \(5,2\) | None, all polynomial coefficients are positive |
| \((-2,-1,1)\) | \(5,1\) | None by genus-one calculation |
| \((-2,1,1)\) | \(1,0\), \(a-b-c\). Residual \(4,1\) | Line infinite, e.g. \((3,1,2)\). Quartic has no positive scalene point |
| \((-2,-2,-1)\) | \(8,3\) | Undetermined, none through \(H=30\) |
| \((-2,-2,1)\) | \(2,0\), \(T-c^2\). Residual \(6,2\) | Conic infinite, e.g. \((3,5,7)\). Sextic undetermined, none through \(H=30\) |
| \((-2,-1,2)\) | \(8,2\) | Yes, \((3,2,4)\), and finitely many over \(\mathbb Q\) |

Singularities of the individual components are listed as \((\delta,\tau,\#\text{branches})\) per geometric point. Put \(A=[1:0:1]\), \(B=[0:1:1]\), \(C=[1:1:0]\), \(U_1=[0:\omega:1]\), \(U_2=[\omega:0:1]\), \(U_3=[\omega:1:0]\). Each \(U_i\) includes its conjugate. All remaining individual components are smooth.

| Component | Singularities |
|---|---|
| \((-2,-1,0)\) quartic | \(U_3:(1,2,1)\) |
| \((-2,0,1)\) cubic | \(A:(1,2,1)\) |
| \((-2,-1,-1)\) quintic | \(U_2,U_3:(1,2,1)\) |
| \((-2,-1,1)\) quintic | \(A:(3,5,2)\), \(U_3:(1,2,1)\) |
| \((-2,1,1)\) quartic | \(A,C:(1,2,1)\) |
| \((-2,-2,-1)\) octic | \(U_1,U_2:(1,2,1)\), \(U_3:(7,12,3)\) |
| \((-2,-2,1)\) sextic | \(A,B:(1,2,1)\), \(U_3:(3,5,2)\) |
| \((-2,-1,2)\) octic | \(A:(14,26,3)\), \(B:(3,5,2)\), \(U_3:(1,2,1)\) |

For the reducible \((-2,1,1)\) fiber the line and quartic intersect at \(A,C\) with multiplicity two at each. For the other reducible fiber the intersection scheme is defined by the conic \(T=c^2\) and the sextic from the equation generator. [Equations](relations.py) · [Local invariants](geometry.py) · [Bounded-height points including non-scalene lines](small_points.py)

**Genus-one identity components.** For the \((-2,-1,0)\) quartic, take \(u=T/c\). Then \(u^3=T(a+2b)=(a+b)^3+b^3\), and Fermat's theorem at exponent three rules out a positive line. The \((-2,-1,1)\) quintic has \(f(a,b,a)=-ab^4\) for the monic factor. Put \(c=1,a=1+q,b=tq\). Then \(f/q^3\) is quadratic in \(q\), with discriminant \((t^2-3t-3)(t^2+t+1)^3\). With \(z^2=(t^2-3t-3)(t^2+t+1)\), put \(x=z+t^2-t-3\) and \(W=2xt-x-6\). This gives \(W^2=2x^3+13x^2+36x+36\), with \((x,W)=(2U-2,4Y+2U)\) taking it to \(Y^2+UY=U^3+U\). PARI gives rank zero and torsion \(\mathbb Z/4\) generated by \((1,1)\). The only possible finite \(t\) is \(-1\), where \(q(q+1)=0\), so there is no point on \(U\).

For the residual \((-2,1,1)\) quartic set \(s=b+c,\ x=a/s,\ p=bc/s^2\). Its equation is
\[
 3p^2+2(x-1)(x+2)p+(x-1)^2(x^2+x+1)=0.
\]
On a positive line \(x\ne1\). Put \(t=(3p/(x-1)+x+2)/(1-x)\). Then \(x=(t^2-1)/(t^2+2)\), \(p=3(t^2-t+1)/(t^2+2)^2\), and \(z=(t^2+2)(b-c)/s\) satisfies \(z^2=t^4-8t^2+12t-8\). For \(t\ne2\), take \(r=1/(t-2)\) and \(v=zr^2\). This gives \(v^2=12r^3+16r^2+8r+1\), equivalent via \(Z=3r+1,\ Y=(3v-1)/2\) to \(Y^2+Y=Z^3+Z^2+Z-1\). PARI gives rank zero and torsion \(\mathbb Z/3\) generated by \((1,1)\). The finite points have \(r=0\), hence no finite \(t\ne2\). At \(t=2\) the packet is all-equal. [Exact rank calculations in examples mode](scan.gp)

**Four infinite families.** Parametrizations of the two conics, the cubic, and the line are
\[
\begin{array}{ll}
(-1,-1,1)& (u(u+v),v(u+v),u^2+uv+v^2),\\
(-2,-2,1)& (2t-1,1-t^2,t^2-t+1),\\
(-2,0,1)& (t^3+2,3t,t^3-1),\\
(-2,1,1)& (u+v,u,v).
\end{array}
\]
Use \(u,v>0\), \(1/2<t<1\) on the second row, and \(t>1\) on the third row. Remove equal coordinates and \(D=0\). The first conic comes from the same owner's earlier cube attack. Its large example \((392263554060380,19805645,392263554060381)\) uses \((u,v)=(19805644,1)\). For the line, \((19109300,1,19109301)\) independently checks the positive-\(D\) example supplied by the referee. Each family has a small exact rank-two certificate at primes \(29,59\) with \(\ell=5\), displayed by the example script. On the rational parameter chart, one can retain the same certificate by fixing the two residue classes of the parameter. Infinitely many rational parameters in each such congruence class lie in the positive interval. Thus each family gives infinitely many exact rank-two packets independently of the earlier rank-one result. That result applies to scalene packets with all three marks non-torsion. For example \((1,1,2)\) is non-scalene, has equal first two marks, and the third differs by a point of order two. [Earlier line and Gram checks](../../reviews/gramrank2/) · [Packet checks](scan.gp)

## 3. Torsion fibers

The table gives degrees of factors over \(\mathbb Q\) after removing axes. Parenthetical numbers give exact geometric genera from the normalization computations. The \(x\ne0\) order-three column forces \(D=-27s^6\) for \(s\in\mathbb Q\), by \(x^3=-4k,\ y^2=-3k\). Its Mordell curve is the rank-zero rational Fermat cubic up to scaling. Exact order six requires \(-k\) to be a cube and \(k\) a square, since the alternative three-torsion abscissa \(x^3=-4k\) would make 4 a rational cube. This gives the rank-zero twist \(y^2=x^3+1\). Neither locus contributes rational rank two.

| \(\lambda\) | Order 2 | Order 3, \(x=0\) | Order 3, \(x\ne0\) |
|---|---|---|---|
| \((-1,0,0)\) | 3 (1) | — | 6 (4) |
| \((-1,-1,0)\) | 6 (2) | 4 (1) | 12 (7) |
| \((-1,0,1)\) | 6 (2) | 3 (0) | 12 (7) |
| \((-1,-1,-1)\) | 3 (1), 6 (4) | 6 (4) | 18 (three geometric sextics of genus 4) |
| \((-1,-1,1)\) | 9 (4) | 6 (2) | 18 (10) |
| \((-2,-1,0)\) | 15 (7) | 9 (3) | 30 |
| \((-2,0,1)\) | 15 (7) | 10 (4) | 30 |
| \((-2,-1,-1)\) | 18 (8) | 12 (5) | 36 |
| \((-2,-1,1)\) | 18 (8) | 12 (5) | 36 |
| \((-2,1,1)\) | 6 (2), 12 (7) | 12 (7) | 36 |
| \((-2,-2,-1)\) | 27 | 18 (8) | 54 |
| \((-2,-2,1)\) | 9 (4), 18 | 18 (10) | 54 |
| \((-2,-1,2)\) | 27 | 18 (8) | 54 |

The degree-18 factor for \((-1,-1,-1)\) in the last column has three Galois-conjugate sextics. Its aggregate \(\delta\) is 126 and its arithmetic genus is 136, giving each component genus \((136-126+3-1)/3=4\). All other entries with a genus are absolutely irreducible. The order-two genus-one cubic for a single mark is Fermat's cubic and has no point on \(U(\mathbb Q)\). The order-two cubic and sextic and the \(x=0\) order-three sextic for \((-1,-1,-1)\) have positive coefficients throughout, excluding positive lines. Potential positive rational points on the other high-genus torsion factors have not been exhausted. [Equations](relations.py) · [Absolute factors and local invariants](geometry.py)

**Positive torsion families.** For \((-1,0,1)\) the \(x=0\) cubic is \(b^3=(a-c)^2(a+c)\). Its parametrization \((t^3+1,2t,t^3-1)\) is positive for \(t>1\). The rank-two certificate at \((9,4,7)\) persists on a parameter congruence class, using primes 29 and 179. For \((-1,-1,0)\) the \(x=0\) quartic is \(T^2=(a+b)c^3\). Normalize \(a+b=1\), put \(w=T/c\), \(x=a-b\), and obtain \(x^2=4w^3-3\), \(c=w^2\). Then \((X,Y)=(4w,4x)\) satisfies \(Y^2=X^3-48\). The point \((4,4)\) is non-torsion, by Lutz–Nagell applied to its double \((28,-148)\). Its multiples are dense on the connected real elliptic curve. The interval \(|Y|<4\) gives positive \(a,b,c\). The sixth multiple corresponds to the primitive line \((366183614348580,2232736001811420,2384717461277761)\). Its exact rank-two certificate uses 29 and 89. Multiples with index \(6\bmod90\) keep those residues since the parameter curve has respectively 30 and 90 points at the two primes. This progression remains dense in the real elliptic curve, and removing finitely many non-scalene and singular points gives infinitely many positive rational packets of rank two. [Exact examples](scan.gp)

## 4. Programme B. Coefficient and excess estimates

**Lattice estimate.** Realize canonical height as the Euclidean squared norm on the rank-two free lattice \(\Gamma\) generated by the marks. If \(B\) is the Euclidean \(2\times3\) column matrix and \(A\) is the covolume of \(\Gamma\), the signed minors of \(B\) give \(A\lambda\) up to sign. Indeed the three columns generate the lattice, so the signed minors in a lattice basis are primitive. Cauchy–Binet gives
\[
 A^2\|\lambda\|_2^2=\det(BB^{\mathsf T})
 \le(\operatorname{tr}G/2)^2.
\]
Also each minor has absolute value at most \(h\). Extend a shortest vector to a basis and reduce the other vector modulo the first. Its parallel component has magnitude at most \(\sqrt\mu/2\), and its length is at least \(\sqrt\mu\). Hence \(A\ge\sqrt3\,\mu/2\). This proves the claimed inequalities. In rank \(r\), choosing \(r\) marks of largest volume, applying Cramer's rule, and using Hermite's constant gives \(n-r\) independent integral relations of coefficient height at most \((\gamma_r h/\mu)^{r/2}\). Those relations span the kernel over \(\mathbb Q\). See Masser, *Specializations of finitely generated subgroups of abelian varieties*, Trans. AMS 311 (1989), 413–424, for the specialization context.

**Packet constants.** The same owner's earlier cube attack gives the independently reviewed Gram estimates with corrected real bounds
\[
 h\le\log H+\frac{\log5}{6}+0.36621 <\log H+0.63445,\qquad
 \mu\ge K_{\rm fg}-0.354 .
\]
They also give \(\widehat h(P)\ge h(t(P))/6-0.5216\) for any rational point on a rational Mordell curve, where \(t=x^3/k\). One can recover the earlier uniform bound \(\mu>0.074\) from this alone. A counterexample would have reduced \(t=n/d\), \(|n|,d\le35\), by \(\log36>6(0.074+0.5216)\). Four rational values \(0,-1,8,-4\) have a finite doubling orbit under
\[
 F(n,d)=(n(n-8d)^3,\,64d(n+d)^3).
\]
Since \(t:E\to\mathbb P^1\) has finite fibers, these values give torsion. For the other 1,531 pairs, five exact iterations of \(F\) have maximum numerator and denominator of bit length at least 665. Using \(\log2>0.69\) gives \(\widehat h(P)>0.074\). [Exact finite check](height_floor.py)

For \(b\) the signed sixth-power-free part of \(16D\), Voutier–Yabuta's Theorem 1.2 gives \(\mu\ge\log|b|/36-0.2262\) after combining their cases with the uniform floor. For \(\log|b|\le10\) the right-hand side is below \(0.074\). For \(\log|b|\ge10\), the larger logarithmic slopes in (a), (b) and (c) dominate that bound, while (d) includes it verbatim. If \(d\) is the signed sixth-power-free part of \(D\), \(|b|\ge|d|/4\). Thus a valid explicit denominator in the word estimates is
\[
 \mu_0=\max\{0.074,\ K_{\rm fg}-0.354,\ (\log|d|)/36-0.265\},\qquad
 \log H\ge\mu_0\|\lambda\|_2/\sqrt3-0.63445 .
\]
If either \(K_{\rm fg}\) or \(\log|d|\) is bounded below by a positive constant times \(\log H\) up to an additive constant, the coefficient bound is uniform on that sector. The common-pole floor enters through the shortest nonzero lattice vector. [Voutier–Yabuta, Thm. 1.2](https://arxiv.org/abs/1305.6560v4)

**Necessary excess pattern.** Write \(X_i=X_i^1+X_i^\omega\), with the real excess assigned to type 1, and \(K\) the sum of minimum depths. For a relation \(\lambda\), set
\[
 M(\lambda)=K\|\lambda\|_2^2+
 \sum_{\{i,j,l\}=\{a,b,c\},\,j<l}
 \left[X_i^1(\lambda_i^2+2\lambda_j\lambda_l)
       +X_i^\omega(\lambda_i^2-\lambda_j\lambda_l)\right].
\]
The independently reviewed estimates bound the diagonal residual by \(0.5216\) and twice the off-diagonal residual by \(4.504\) in absolute value. Thus a relation forces \(|M(\lambda)|\le5.026\|\lambda\|_2^2\). In particular \(K>5.026\) requires a place with a negative coefficient of excess. For \((1,1,-1)\) the negative coefficients occur exactly at \(X_a^1,X_b^1\), both \(-1\), and the \(X_c^\omega\) coefficient is zero. For \((1,1,-2)\) only \(X_a^1,X_b^1\) have negative coefficients, both \(-3\).

For the first conic take coprime \(u,v\) and \(c=u^2+uv+v^2\). Then \(D=-u^3v^3c^2R\), \(R=4u^2+7uv+4v^2\). At \(p\ge5\) dividing \(u\) or \(v\), the corresponding mark has type-1 excess \(v_p(u)\log p/2\) or \(v_p(v)\log p/2\). At \(p\ge5\) dividing \(c\), the sole excess is type \(\omega\) at \(c\), of size \(v_p(c)\log p/3\), since the ratio of the two unit coordinates is a primitive cube root. At \(p\ge5\) dividing \(R\), all depths are common. The three types of primes are disjoint by coprimality and \(R=4c+3uv\). On the line \(c=u+v\), \(D=u^2v^2(9u^2+14uv+9v^2)\). At \(p\ge5\) dividing \(u\) or \(v\) the corresponding mark has type-1 excess \(v_p(u)\log p/3\) or \(v_p(v)\log p/3\). Other primes \(p\ge5\) dividing \(D\) contribute only common depth.

Numerically, on the large conic example \(K\simeq5.41739\), \(X^1\simeq(8.40074,8.40074,0.54931)\), \(X^\omega\simeq(0,0,10.83478)\), and \(M(1,1,-1)\simeq1.09861\). The large \(X_c^\omega\) has zero coefficient. On the large line example \(K\simeq5.95477\), \(X^1\simeq(5.35751,5.45341,0)\), and \(X^\omega=0\). These approximations are separate from the exact rank and relation checks. [Example calculations](scan.gp)

## 5. Exact small-height census and rank-two statement

The scan uses primitive integer representatives with \(a<b<c\), \(c>0\), \(c\ge|a|,|b|\), and removes the remaining sign duplicate at \(a=-c\). It excludes \(abcD=0\) and equal coordinates. The PARI canonical-height Gram determinant and LLL select candidate relations. Exact group arithmetic verifies each relation, and finite-field reductions certify each lower rank bound. At a good inert prime \(p\), \(\# E(\mathbb F_p)=p+1\) because the cube map permutes \(\mathbb F_p\). For a prime \(\ell\ge5\) exactly dividing \(p+1\), multiply the reduced marks by \((p+1)/\ell\). Discrete logs in the subgroup of order \(\ell\) give one row over \(\mathbb F_\ell\). The rank of the stacked rows is a lower bound for the rational mark rank because rational torsion is killed. Thus the floating-point selection does not enter the final certificates.

At \(H\le30\) there are 14,442 lines. The rank counts are 13,986 of rank three, 455 of rank two and one of rank one. The rank-one line is \((-1,2,3)\), equivalent to the previously known \((1,-2,-3)\).

| Canonical primitive word | Order of relation value | All rank-two lines | Positive subset |
|---|---:|---:|---:|
| \((-2,-2,1)\) | 1 | 18 | 3 |
| \((-2,-1,2)\) | 1 | 1 | 1 |
| \((-2,0,1)\) | 1 | 6 | 4 |
| \((-2,1,1)\) | 1 | 414 | 138 |
| \((-1,-1,1)\) | 1 | 12 | 4 |
| \((-1,0,1)\) | 3 | 4 | 2 |
| **Total** | | **455** | **152** |

Every rational rank-two packet lies on \(C_\lambda\) for a unique primitive word up to sign. Conversely, a point on one of these curves has rank exactly two if it satisfies no second independent relation. Faltings gives finitely many rational points and hence bounded heights on every individual component of geometric genus at least two, after adding the finitely many singular points. This argument supplies no effective upper bound in terms of \(\lambda\). The explicit results above give a lower bound for packet height in terms of \(\|\lambda\|_2\) and \(\mu_0\). Height is unbounded on individual fixed-word fibers, as the four identity families show. Canonical mark heights are also unbounded along these families, since \(\operatorname{tr}G\ge\log H-(\log8)/6-3(0.5216)\).

The low-genus identity classification covers \(\|\lambda\|_\infty\le2\). For higher words and some degree-18 or higher torsion factors in this range, only the equation and degree/genus bounds are provided. A full description of the positive rational loci of the remaining higher-genus factors would require further arithmetic. The genus-one torsion family above also rules out a claim of finiteness for every positive fixed word.

## 6. Reproduction and Lean candidates

Run from this directory. The equation, geometry, point and identity generators require SymPy. Python-FLINT optionally accelerates factorization. The geometry script uses Singular's normal.lib. The point generator lists representatives for each ordered plane component on \(U\), including non-scalene lines that are outside the rank census.

~~~sh
nice -n 19 python3 relations.py 2 identity > identity.txt
nice -n 19 python3 geometry.py < identity.txt > identity.sing
nice -n 19 Singular -q identity.sing
nice -n 19 python3 small_points.py 12 < identity.txt
nice -n 19 python3 relations.py 2 2 > order2.txt
nice -n 19 python3 relations.py 2 3 > order3.txt
nice -n 19 python3 geometry.py 18 < order3.txt > order3-mid.sing
nice -n 19 Singular -q order3-mid.sing
nice -n 19 gp -fq scan.gp
nice -n 19 env PACKET_EXAMPLES=1 gp -fq scan.gp
nice -n 19 python3 identities.py
nice -n 19 python3 height_floor.py
~~~

1. Over a characteristic-zero field put \(L_a=a^3-b^3-c^3\) cyclically, \(s=a+b\), \(T=a^2+ab+b^2\), \(W=T^2-c^3s\), and \(U_0=ab\). Check \(L_a^2=D+4b^3c^3\), \(\sum_{i<j}L_iL_j=-D\), \(L_a+L_c=-2b^3\), and \((b-a)T=b^3-a^3\). For \(c\ne0,a\ne b\), the chord slope at \(P_a,P_b\) is \(-2T/c\) and the third point has abscissa \(4W/c^2\).
2. **Conic relation.** Check
   \[
   W-U_0c^2=(T-cs)(T+cs+c^2),\qquad
   cb^2+T(a-c)=a(T-cs).
   \]
   The first gives chord abscissa \(x(P_c)\) on \(T=cs\). The second gives chord ordinate \(-y(P_c)\), since \(c(L_a+L_c)-2bT(a-c)=-2b[cb^2+T(a-c)]\). Together they give \(P_a+P_b=P_c\) on the scalene smooth open. Also check
   \[
   D(r(r+s),s(r+s),r^2+rs+s^2)
   =-(rs)^3(r^2+rs+s^2)^2(4r^2+7rs+4s^2).
   \]
3. **Line relation.** At \(c=a+b\), \(T=c^2-U_0\), \(L_c=3U_0c\), and \(W=U_0^2-2U_0c^2\). The tangent at \(P_c\) has slope \(2U_0/c\) when \(abc\ne0\). Both third intersections have abscissa \(4W/c^2\). Their ordinate equality after clearing denominators is
   \[
   -2T(bc^3-W)-c^3L_a=2U_0(U_0c^2-W)-c^3L_c .
   \]
   This gives \(P_a+P_b=[2]P_c\) on the scalene smooth open. Check \(D(a,b,a+b)=a^2b^2(9a^2+14ab+9b^2)\).
4. **Exact finite checks.** For the 1,531 coprime pairs \(d\in[1,35]\), \(|n|\le35\), excluding \((n,d)\in\{(0,1),(-1,1),(8,1),(-4,1)\}\), iterate \(F\) five times, removing the gcd after each iteration. For the final bit length \(B\), check \(6900(B-1)>6(5216+740\cdot4^5)\). Verify the marked coordinates, order relations, and projected discrete-log matrices on the example lines. For \((3,6,7)\) the rows are \((1,2,3),(1,1,2)\) at \(29,59\) for \(\ell=5\), with minor \(-1\bmod5\) in the first two columns.
5. **Abstract lattice inequality.** For a rank-two Euclidean lattice generated by three columns with Gram matrix \(G\), prove the signed-minor identity \(A^2\|\lambda\|_2^2=\det(BB^\mathsf T)\), the two-dimensional Hermite bound \(A\ge\sqrt3\,\mu/2\), and their coefficient consequences under the usual positive height-pairing axiom.
