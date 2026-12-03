# The unbounded two-support tail

**Written proof, independently refereed.** For every odd \(q\ge3\), the \((0,q,1)\) root curve has eight geometrically integral \(\mathbb Q\)-components of genus \(24q^2-31\). Each has gonality eight, a unique degree-eight pencil and geometric automorphism group \((\mathbb Z/2)^5\rtimes C_2\) of order 64, defined over \(\mathbb Q\). Its smallest positive-genus automorphism quotient has genus \((q^2-5)/4\). A map of degree \(m\) to any curve of genus \(g\ge1\) requires \(m\ge 8(q^2-1)/(g+7)\). The Pell boundary lifts to the uniform quadratic descent. The integral spacing inequalities near that boundary give weaker size restrictions than the central-mark height bound. Given the depth report’s phase-lattice statement, a twist-uniform elliptic gcd estimate for the pairs supplied by such boards, with height coefficient below \(3/8\), would cap this tail. Excluding the physical points and obtaining a word cap remain open. [Tail review](../../reviews/squares-tail/REVIEW.md) · [Depth review](../../reviews/squares-depth/REVIEW.md)

## 1. The root components for every odd multiplier

**Setup, using the earlier two-support model.** Let \(m=e^2\), \(d=D/m\), \(s=S/m\) with the multiplied row labelled \(+\), allowing reversal of the transverse step. Put \(x=1/d\) and \(R=R_q=x\circ[q]\) on \(E:y^2=x^3-x\), where \(x\) in the composition is the elliptic abscissa map. The plane curve is \(1+s=R(x)/x\). The root curve means the closure of its lift on the central-root chart with \(d\ne0\) and all nine cell values nonzero. Write \(R=N/B\) in coprime polynomials, with \(N\) monic of degree \(q^2\) and \(B=\psi_q^2\) of degree \(q^2-1\). Thus the leading coefficient of \(B\) is \(q^2\). The coefficients are rational. CM gives \(R(-x)=-R(x)\), so \(N\) is odd and \(B\) is even. For each column \(j=-1,0,1\), set
\[
 F_j(x)=2x+j-R(x),\qquad
 P_j(x)=\frac{(2x+j)B(x)-N(x)}{x+j}.
\]
The three reflected square conditions in the normalized chart are \(F_j(x)/x\) square, while the central row gives \(1\pm1/x\) square. [General two-support equation (12)](../sector23/PART2.md#7-explicit-residual-curves-for-all-two-support-profiles) · [The \(q=5\) model](../profile-curves/REPORT.md#3-the-two-mark-curve-and-its-descent)

**Proved here.** For \(j=-1,0,1\) the function \((R(x)+j)/(x+j)\) is a square in \(\mathbb Q(x)\). Odd multiplication preserves each two-torsion point with abscissa \(0,\pm1,\infty\). The abscissa map branches exactly at those four points. Its ramification explains why the zeros and poles in the numerator have even order except for the simple ones at \(-j,\infty\), which cancel in the ratio. Its constant at infinity is \(1/q^2\). The three multiplied roots therefore introduce no new square classes. Conversely the five radicals just displayed give all nine roots on the regular chart, up to three independent sign choices on the multiplied row.

**Proved here, uniform squarefreeness.** Every \(P_j\) is a polynomial of degree \(q^2-1\). The roots removed at \(x=-j\) are simple, because \(R'_q(e)=q^2\) at each finite two-torsion abscissa \(e\). At any possible repeated root outside \(0,\pm1\), the equations \(R=2x+j,\ R'=2\) and the multiplication identity for the invariant differential imply
\[
                 4(x^3-x)=q^2\big((2x+j)^3-(2x+j)\big).
\]
For \(j=0\) the remaining solution has \(x^2=(q^2-2)/(4q^2-2)\). For \(j=\pm1\) it has \(x=j(1+q^2)/(1-2q^2)\). At any odd \(p\mid q\), in an algebraic extension of \(\mathbb Q_p\) these solutions reduce to \(x=\pm1\) when \(j=0\), and \(x=j\) when \(j\ne0\). The point of \(E\) with that abscissa reduces to finite two-torsion. Good reduction and odd \(q\) make the reduction of \(R(x)\) the same abscissa. The proposed \(2x+j\) has a different residue. This excludes every repeated root. The remaining roots avoid all three finite two-torsion abscissae and all poles of \(R\). The three sets of roots are mutually disjoint since \(F_i-F_j=i-j\). [Division-polynomial and chord cross-check](tail_check.gp)

In the \(x\)-line, \(F_j(x)/x\) has odd order at its \(q^2-1\) private roots. For \(j=\pm1\) it also has odd orders at \(x=0,-j\), which are in the three-point branch set of the central row. The even orders at the nonzero \(q\)-division poles do not contribute. At \(x=\infty\) the functions are units. Thus there are \(3(q^2-1)+3=3q^2\) geometric branch points. The private valuations and the central-row valuations at \(x=\pm1\) prove geometric square-class rank five. There are exactly eight geometric components, each already defined over \(\mathbb Q\) by choosing the signs of the three multiplied roots using rational square roots of the matching ratios. They are isomorphic by root-sign changes. Each has degree 32 and inertia two at all the indicated places. Riemann–Hurwitz gives \(g=24q^2-31\). At \(d=0\), its value in the reflected row is \(2-q^{-2}\) and the central and multiplied rows have roots \(1\) and \(1/q\), up to signs. Consequently this boundary fibre splits completely over \(\mathbb Q\) exactly for the positive Pell multipliers \(2q^2-1=k^2\). The maps are unramified there. [Pell local branches](../profiles/REPORT.md#5-exact-local-mixed-rank-families-for-the-residual-words)

**Proved here, using the unrefereed uniform descent for its twist.** Write \(R(x)/x=(A_q(T)/B_q(T))^2\), \(T=1/x^2\), and take \(A_q(0)=1,\ B_q(0)=q\). These polynomials are both of degree \((q^2-1)/4\): the square root has equal-degree numerator and denominator in \(x\), is even, and has nonzero limits at \(0,\infty\). The middle-square quotient
\[
                 Y^2=2B_q(T)^2-A_q(T)^2
\]
has genus \((q^2-5)/4\). In fact \(P_0\)'s \(q^2-1\) roots occur in opposite pairs and map to distinct simple roots of its right hand side. In the quadratic descent over \(K=\mathbb Q(\sqrt2)\) each of \(A_q\pm\sqrt2 B_q\) has degree \((q^2-1)/4\) and simple roots, so either corresponding double cover has genus \((q^2-9)/8\), independently of the constant twist. Positive Pell multipliers have \(q\equiv1\bmod4\): the positive solutions start at \((k,q)=(1,1)\), and multiplication by \(3+2\sqrt2\) takes \(q\) to \(2k+3q\) with odd \(k\). The boundary value on the descent is \((1+q\sqrt2)/(1+\sqrt2)\), which is a \(K\)-square. Indeed the two norm factors are coprime in \(\mathbb Z[\sqrt2]\) because a common prime divides 2 and the norms are odd. Their product is \(-k^2\), so unique factorization leaves a unit with odd exponent in \(1+\sqrt2\) times a square. Positivity at the first real embedding fixes the unit sign. The same values apply in all three columns at the boundary, giving nearby local lifts in the three-column descent. The unrefereed Sector Part 3 excludes the eight classes \(q\equiv\pm3,\pm7,\pm9,\pm11\pmod{28}\), outside the Pell family, and gives the same genus formula at \((a,b)=(1,q)\). The fixed \(q=5\) descent has been independently reviewed. [Uniform descent](../sector23/PART3.md#3-excluded-profiles-and-the-boundary-that-survives) · [Review of the descent at \(5\)](../../reviews/squares-profile-curves/REVIEW.md#2-claim-ii-051)

## 2. Pencils, automorphisms and quotients

**Proved here.** Let \(C_q\) be one component. Its rational points are finite by Faltings for each fixed \(q\). The central-row roots alone give a rational curve, parametrized by
\[
 d=\frac{4t(1-t^2)}{(1+t^2)^2}.
\]
The extension \(C_q\to\mathbb P^1_t\) is Galois of degree eight with elementary abelian group of rank three. The branch points are exactly the four distinct preimages of each of the \(3(q^2-1)\) private roots in the \(x\)-line. They inherit three colors, each indicating the inertia element corresponding to a single reflected root. All these roots avoid the branch values of \(\mathbb P^1_t\to\mathbb P^1_x\). At the three central-row branch values, ramified pullback doubles the odd valuations of the reflected classes and makes them even. Consequently every nontrivial intermediate cover of degree \(h\) over the \(t\)-line has genus at least \(1+h(q^2-2)\).

Let \(C_q\to G\) be a map of degree \(m\), and take the compositum of the function fields of \(G\) and the \(t\)-line in that of \(C_q\). The compositum curve maps with degrees \(h\) to the \(t\)-line and \(k=mh/8\) to \(G\). If \(h>1\), Castelnuovo–Severi gives
\[
        1+h(q^2-2)\le k\,g(G)+(h-1)(k-1).
\]
For \(G=\mathbb P^1\) and \(m\le8\), the right side is at most \((h-1)^2\), which is impossible for \(2\le h\le8,\ q\ge3\). Thus all such maps factor through \(t\), and their degree is eight with only a change of coordinate on the target. For \(g(G)\ge1\) factoring through \(t\) is impossible. The inequality gives
\[
                     m\ge \frac{8(q^2-1)}{g(G)+7}.
\]
In particular a route using a fixed positive-genus target and maps of uniformly bounded degree cannot treat the tail. This still allows maps whose degrees grow. [Castelnuovo–Severi inequality, Stichtenoth §3.11](https://doi.org/10.1007/978-3-540-76878-4)

**Proved here, full automorphism group.** The unique pencil forces every automorphism to preserve the \(t\)-line. Its image there permutes the three colors of branch points; its kernel is the rank-three deck group. The natural subgroup on the \(t\)-line is dihedral of order eight, from the four central-row sign choices and the reflection \(x\mapsto-x\). In the coordinate \(u=(t-i)/(t+i)\) its rotation of order four is \(u\mapsto i u\), since \(x=2u^2/[i(1-u^4)]\). The sign-choice subgroup \(B_0\) of order four fixes \(x\). The finite subgroups of \(\operatorname{PGL}_2(\mathbb C)\) containing this dihedral group can only be dihedral of rotation order divisible by four or octahedral. We exclude the larger possibilities below. [Finite subgroups of the complex projective line](https://doi.org/10.1017/CBO9781139084437)

Put \(r=q^2,\ N_0=3(r-1)\), and let \(P=P_{-1}P_0P_1\) be the total polynomial of private roots. At \(x=0\), write \(R=rx+\beta x^3+O(x^5)\). The differential identity in §1 gives \(\beta=(r-r^3)/5\). Also
\[
        B(x)/B(0)=1+\frac{r(r-1)}6x^2+O(x^4).
\]
For the latter formula take a uniformizer \(z\) with \(x=\wp(z)\) and invariant differential \(dz\). The elliptic function \((\log\psi_q(x(z)))''\) is \(r(\wp(z)-\wp(qz))\): both sides have the same polar parts at the \(q\)-division points and their Laurent series at zero have no constant term. At the two-torsion point with \(x=0\), take local coordinate \(w=z-z_0\), so \(x=-w^2+O(w^6)\). Comparing the \(w^2\)-terms gives coefficient \(r(r-1)/12\) for \(\psi_q(x)/\psi_q(0)\), and doubles it for \(B\). If \(a=2-r\) and \(b=-\beta\), the formula
\[
 P(x)= B(x)^3\,\frac{(2x-R(x))((2x-R(x))^2-1)}{x(x^2-1)}
\]
now gives coefficient \(b/a+1-a^2+r(r-1)/2\) for \(x^2\) in \(P(x)/P(0)\). Hence the coefficient of \(u^4\) in \((1-u^4)^{N_0}P(x(u))/P(0)\) is
\[
                \frac{4r(r^2-1)}{5(r-2)}+(r-1)(2r-15)>0 .
\]
This polynomial has nonzero constant term and its zeros are precisely the branch set. A larger dihedral rotation would act by \(u\mapsto\zeta u\). Preserving the polynomial up to scalar forces that scalar to be one and \(\zeta^4=1\) by the displayed coefficient. So the rotation order is four.

In the octahedral case the color action is nontrivial since the natural reflection swaps the two outer colors. Its kernel in \(S_4\) would be \(V_4\) or \(A_4\), and \(B_0\) in either is the normal Klein four group. Thus \(S_4/B_0\) acts faithfully on the \(x\)-line and permutes \(0,\pm1\), the branch values of \(t\mapsto x\). An order-three element would preserve the roots of \(P\) under \(x\mapsto(x+1)/(1-3x)\) or its inverse. The matrix of this map cubes to \(-8I\). By homogeneity of degree \(N_0\) and evaluation at zero, preservation implies \(P(1)/P(0)=2^{N_0}\). In fact \(P(e)=(2-r)B(e)^3\) at \(e=0,\pm1\), from \(R(e)=e,\ R'(e)=r\). For translation by finite two-torsion \(e\), the abscissa map is \(m_e(x)=e+\alpha/(x-e)\) with \(\alpha=\prod_{e'\ne e}(e-e')\). It commutes with \(R\). Homogenize \((N,B)\) to degree \(r\); the two polynomial pairs for this commutation differ by a constant. Evaluation at infinity makes the constant \(B(e)\), and evaluation at \(e\) gives \(B(e)^2=\alpha^{r-1}\). Thus \(B(1)/B(0)=2^{(r-1)/2}\), and \(P(1)/P(0)=2^{N_0/2}\). This excludes the octahedral case. The geometric automorphism group therefore has order 64. Its generators are the five independent sign changes over the \(x\)-line and the reflection exchanging the two central roots and the two outer reflected roots. Their formulas are rational, proving the claimed group over \(\mathbb Q\) on each component. [Independent division-coefficient checks](tail_check.gp)

**Proved here, sharp quotient bound.** For any subgroup of the automorphism group, first divide by its intersection with the sign group over the \(x\)-line. If all surviving characters come from the central radicals alone, the resulting quotient is rational. Otherwise its degree \(h\ge2\) over \(x\) and a private reflected branch block give genus at least \(1+h(q^2-5)/4\). A further involution over \(x\mapsto-x\) has at most \(2h\) fixed points, all above zero or infinity. Riemann–Hurwitz then gives genus at least \(1+h(q^2-9)/8\ge(q^2-5)/4\). The middle-square quotient in §1 achieves equality. Thus no positive-genus quotient by automorphisms has bounded genus along an infinite subfamily.

## 3. Uniform restriction near the Pell boundary

**Proved here, real gap.** Suppose a primitive integral physical board realizes the profile with central root \(e\) and \(0<d=D/m\le1/(5q^2)\). Let \(A_\pm=\sqrt{m\pm D}\) and \(B_\pm=\sqrt{m R_q(1/d)/(1/d)\pm D}\). Then
\[
  0<(B_+-B_-)-q(A_+-A_-)< \frac{e q^5d^3}{10}.
\]
The middle expression is an integer. In particular every such board has \(e q^5 d^3>10\), equivalently \(D>(10e^5/q^5)^{1/3}\).

To prove the bound, take the positive real elliptic parameter \(u\) near the origin with \(x(u)=1/d\) and \(x'(u)=-2\sqrt{x(u)^3-x(u)}\). Multiplication by \(q\) takes the abscissa to \(x(qu)\). For small positive \(v\) define \(w(v)=\sqrt{x(v)+1}-\sqrt{x(v)-1}\). Differentiation gives \(w'=\sqrt{1+w^4/4}\), with \(w(0)=0\) and \(x=1/w^2+w^2/4\). In particular \(w(v)/v\) is strictly increasing on this branch. For \(0<v\le1/2\) one has \(w(v)<1\), since until first reaching one its derivative is at most \(9/8\). There \(w(v)-v\le(9/8)^4v^5/40<v^5/20\). Also \(w(u)^2\le 2d<1\), and \(u^2\le w(u)^2\le5d/4\). Hence \(qu\le1/2\). The integer in question is \(e\sqrt d\,(w(qu)-qw(u))\), and the bound follows from \((5/4)^{5/2}<2\). For a fixed \(q\) the values of \(d\) compatible with this bound can still approach zero as \(e\) grows.

**Proved here, strengthened Pell gap.** For \(k^2=2q^2-1\), let \(C_\pm=\sqrt{m(2-dR_q(1/d))\pm D}\) be the reflected endpoints. In the same range of \(d\),
\[
   0< k(C_+-C_-)-q(A_+-A_-) < e q^3d^3/6,
\]
using the positive Pell integer \(k\). The integer difference then gives \(D>6^{1/3}e^{5/3}/q\).

Indeed, for \(z_v=1/\sqrt{x(v)}\) the elliptic differential gives
\[
v=z_v I(z_v),\qquad I(z)=\int_0^1(1-z^4t^4)^{-1/2}\,dt .
\]
For \(0\le z\le1/2\) the mean value theorem gives \(z^4/10\le I(z)-1\le z^4/9\), hence \(z^4/5\le I(z)^2-1\le z^4/4\). Write \(\alpha=101/100\). We have \(z_u=\sqrt d\), \(z_{qu}\le qu\le\alpha q\sqrt d<1/2\) and \(z_{qu}\ge q\sqrt d/\alpha\) by the same integral bounds. Thus, for \(\eta=dR_q(1/d)-q^{-2}\),
\[
\eta=q^{-2}\frac{I(z_{qu})^2-I(z_u)^2}{I(z_u)^2},\qquad
q^2d^2/6<\eta<q^2d^2/3.
\]
Here the lower bound uses \(q\ge3\) and \(\alpha^{-2}(1/(5\alpha^4)-1/324)>1/6\). The upper bound uses \(\alpha^4/4<1/3\).

Set \(a=2-q^{-2}\), \(b=a-\eta\), \(U=1+\sqrt{1-d^2}\) and \(V=b+\sqrt{b^2-d^2}\). Both \(aU\) and \(V\) exceed \(3\). The inequalities \(1-y\le\sqrt{1-y}\le1\) on \([0,1]\) give
\[
  0<2\eta-a d^2\le aU-V\le 2\eta+d^2/b < (2/3+1/9)q^2d^2 .
\]
Since \(k=q\sqrt a\), the integer difference is \(e q d\sqrt{2a}\,(V^{-1/2}-(aU)^{-1/2})\). The derivative of \(z^{-1/2}\) has magnitude at most \(1/(2\cdot3^{3/2})\) for \(z\ge3\), giving the claimed strict upper bound.

**Proved here, scope of a common family.** The curves are distinct already in the plane because \(s(0)=q^{-2}-1\). The nine-root surface on the central-root chart is geometrically integral: the eight nonconstant cell forms have disjoint zero divisors at their respective generic points and hence independent square classes. The curves are Zariski dense in that surface, even with one component per Pell multiplier, since a proper closed subset has finitely many curve components. This is a geometric statement about full curves. A projective family of curves of finite type over the Pell conic cannot have fibres mapping nonconstantly onto \(C_q\) for all these \(q\). In a fixed projective embedding, the fibre degrees are bounded on an open subset of the conic by generic flatness. The genera of their normalized irreducible components are then bounded by generic plane projection and the plane arithmetic genus formula. Riemann–Hurwitz contradicts \(g(C_q)\to\infty\). The fixed nine-root surface already contains the curves as subvarieties. Whether their physical rational points can be controlled on that surface remains open.

## 4. What a uniform word cap would require

**Refereed inputs and written deduction.** For \(L=\log e\), the area argument gives \(\|c\|_\infty\le 2(L+\tfrac12\log2)/(\sqrt3\,\mu)\), where the least positive marked height \(\mu\) is bounded below by \(K_D\) and by \(\tfrac12\log n_D\), with \(n_D\) the squarefree class of \(D\). A positive uniform lower bound for \(\mu/L\) on the deficient axis would cap the word norm. For \((0,q,1)\) the central mark satisfies \(\tfrac12\log(m/g_0)\le\widehat h(P_0)<(L+\tfrac12\log2)/q^2\), where \(g_0=\gcd(m,D)\). Hence \(g_0>m^{1-1/q^2}2^{-1/q^2}\), so any absolute power saving \(g_0\ll m^{1-\delta}\) would cap \(q\). The existing lower bound proportional to \(L\) concerns the opposite depth \(K_S\). The six-square family realizes low \(K_D\), a fixed \(D\)-class and a short central generator in the scalar relaxation. Its irrational reflected ordinate fails the exact sign test. [Coefficient bounds and exact sign test](../sector23/PART2.md) · [Independent review](../../reviews/squares-sector23/REVIEW-PART2.md)

Since \(D\ge g_0\), the same height argument gives \(d>2^{-1/q^2}e^{-2/q^2}\). For \(q\ge3\) this already implies both size cutoffs of §3. Also, crossing divisibility gives \(g_0g'_j\mid m+jD<2m\) for each of the three column contents \(g'_j\). Combining \(S>e^{3/2}\) with \(F_S=S/\prod_jg'_j\) gives
\[
                  \log F_S\ge (3/2-6/q^2)L-O(1).
\]
This bound holds on the whole physical chart. Near the Pell boundary in §3 the same proof gives \((2-6/q^2)L-O(1)\), using \(S=m|1-dR_q(1/d)|\asymp m\). [Crossing divisibility and step floor, §1](../THEOREM.md)

**Open, using Sector Part 3's unrefereed equivalence on exact profiles.** The exact sign system splits the odd part of \(F_S\) into whole prime powers and compares them with real local terms. Its equivalence to square completion on a primitive integral frame with an exact relation and square contents leaves the resulting rational-point problem. At good unit primes of the opposite step, the depth identities for \((0,q,1)\) put the prime powers in the formal denominators of \([q-1]P_0\) or \([q+1]P_0\), depending on the alignment. These multiples have heights \((q\pm1)^2\widehat h(P_0)\). A uniform cap via this route needs a bound on how much of those denominators can occur in the reflected square completion, or an exact phase incompatibility uniform in \(q\). [Exact signed equations](../sector23/PART3.md#1-what-the-exact-signed-equations-force) · [Depth and word inequalities](../profiles/REPORT.md#4-effective-per-profile-size-restrictions) · [Local witnesses](../profiles/REPORT.md#5-exact-local-mixed-rank-families-for-the-residual-words)

**Refereed conditional deduction, using the depth report’s phase-lattice and height bounds.** Some nonzero phase carries an opposite-step factor \(N\) with \(\log N\ge0.115L-O(\log\|c\|_\infty)\). It gives two independent aligned differences with heights at most \(4L+O(1)\) whose formal denominators have common divisor \(N\) up to a dyadic factor. A bound \(\log N\le4\varepsilon L+\kappa\log n_D+O(1)\), uniform for these pairs with \(\varepsilon<0.02875\), \(\kappa>0\), would force \(\log n_D\gg L\) for large \(L\), since the refereed norm bound makes \(\log\|c\|_\infty=O(\log L)\). The area estimate would then give a uniform word cap. Silverman’s Theorem 3, conditional on Vojta’s conjecture, treats all rational pairs on a fixed elliptic curve outside a finite union of translates of proper algebraic subgroups, with constants depending only on the curve and the height coefficient. Here the twist varies and the exceptional set is uncontrolled. On the untwisted curve the points have degree at most two, over varying quadratic fields. [Silverman, Theorem 3](https://arxiv.org/abs/math/0407415) · [Depth report, §3.4](../depth/REPORT.md#34-one-possible-missing-input)

**Sharper conditional deduction for \((0,q,1)\).** All four phase sums are nonzero. The largest factor has \(\log N\ge(3/8-3/(2q^2))L-O(1)\) by the crossing bound. The two independent differences are \(T_\pm=\epsilon_\pm P_\pm-P_0\), so \(\max\widehat h(T_\pm)\le (1+1/q)^2(L+\tfrac12\log2)\) by the height triangle inequality and the short central mark. A uniform bound
\[
            \log N\le\varepsilon\max\widehat h(T_\pm)+\kappa\log n_D+O(1),
            \qquad \varepsilon<3/8,\quad\kappa>0,
\]
would cap \(q\), if it applies to these pairs or its exceptions are controlled. For all sufficiently large \(q\), the two inequalities force \(\log n_D\gg L\) up to an additive constant. The finitely bounded values of \(L\) are covered by the existing word bound, and for large \(L\), \(q^2\widehat h(P_0)<L+\tfrac12\log2\) and \(\widehat h(P_0)\ge\tfrac12\log n_D\) give the cap. This is a sufficient estimate and remains open.

The written proofs give the uniform results. The light exact replay exercises the division identities, all three branch polynomials, the denominator expansion and the boundary descent at small multipliers. It compares division polynomials with an independent calculation using successive elliptic chords. Its genus columns are evaluations of the formulas. The referee’s independent replay computes the genera from the covers. [Referee replay](../../reviews/squares-tail/independent.gp)

    nice -n 19 gp -q squares/tail/tail_check.gp

The replay took under one second with a peak RSS below 16 MiB.
