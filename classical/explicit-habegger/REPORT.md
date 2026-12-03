# An effective Habegger argument for the nine-mark fourfold

**Outcome, independently refereed.** On the cube fourfold \(V\subset E_0^9\), \(E_0:y^2=x^3+16\), the sharp geometric index is \(s_0=6\). For ranks at most \(9-s\) at \(s=6,7\), the determinantal margin and arithmetic Siu give \(\hat h_M<2.57\cdot10^9\) and \(<2.21\cdot10^9\), respectively, on \(V\setminus Z_s\) over \(\overline{\mathbf Q}\). The proper closed set \(Z_s\) is nonempty and depends on the chosen small sections. Its equations and degrees are uncomputed, the proof gives no degree bound, and containment in the anomalous locus is open. No physical square is known to avoid these sets. For a physical square outside the relevant \(Z_s\), the bounds give \(\log Z<2.57\cdot10^9+7\) and \(<2.21\cdot10^9+7\), independently of the twist class. The separate dimension-descent algorithm for the full ordinary open at each index has not been evaluated. [Geometry and degrees](../geometry/REPORT.md) · [Independent review](../../reviews/explicit-habegger/REVIEW.md)

We write \(M=\sum_i \pi_i^*(O)\) on \(E_0^9\), \(L=\sum_j\pi_j^*(O)\) on the target, and \(L_\Phi=\Phi^*L\). The rank of a point is the \(\operatorname{End}(E_0)\)-rank of its coordinates modulo torsion. All canonical heights in this report are for the indicated line bundles. In particular \(\hat h_M\) is the sum of the nine origin heights and \(3M\) gives the product of plane-cubic embeddings followed by Segre. \(V^{\mathrm{oa},[s]}\) excludes positive-dimensional \(Z\subset V\) in translates of connected \(H\subset E_0^9\) satisfying \(\dim Z>\max(0,s-\operatorname{codim}H)\).

## 1. Intersection form

**Proved here, from the companion model.** Let \(\mathcal B\) consist of the four-element subsets of the nine edges of the transversal \(K_{3,3}\) whose complements are spanning trees. The degree of the projection of \(V\) to \(E_0^B\) for \(B\in\mathcal B\) is \(3^5\). For all other four-sets the projection is nondominant and contributes zero. There are 81 members of \(\mathcal B\). With \(G=\Phi^*\Phi\) as a Hermitian matrix and \(\det G_{\varnothing,\varnothing}=1\), put
\[
 S_i(G)=\sum_{B\in\mathcal B}\sum_{\substack{J\subset B\\|J|=i}}\det G_{J,J}.
\]
For \(0\le i\le4\) the formula is
\[
  L_\Phi^{\,i}M^{4-i}\cdot[V]=i!(4-i)!\,3^5 S_i(G),\qquad
  \det G_{J,J}=\sum_{\substack{I\subseteq\{1,\ldots,s\}\\|I|=i}}|\det\Phi_{I,J}|^2 .
\tag{1}
\]
Thus \(M^4=4!\,81\,3^5=472392\). The multiplicity of a given minor is \(3^5\) times the number of cotrees \(B\) containing its column set, before the factorial factor. [Multidegrees in the companion geometry report](../geometry/REPORT.md)

**Proof.** On an equivariant smooth projective model of \(V\), pull back normalized invariant differentials \(dz_j\). Write \(\eta_j\) for these forms, with the normalization in which \(\frac{\sqrt{-1}}2\eta_j\wedge\overline{\eta_j}\) represents the \(j\)-th origin class. This can be obtained by rescaling uniformly using the area of the lattice of \(E_0\). For any Hermitian \(G\), the Hermitian form of \(c_1(L_\Phi)\) in the \(\eta_j\) has matrix \(G\) up to transpose convention, and \(c_1(M)\) has matrix \(I\). The fourth power of the form with matrix \(G+tI\) has coefficients \(\det(G+tI)_{B,B'}\) in the wedges \(\eta_B\wedge\bar\eta_{B'}\), times \(4!\) and the standard real normalization. The nine coordinate deck characters of \(\mu_3^9\) are independent. Distinct four-sets give distinct product characters, so invariance of integration kills \(B\ne B'\). The integral for \(B=B'\) is the coordinate degree by projection formula. Expanding \(\det(G_{B,B}+tI)\) in principal minors and matching the coefficient of \(t^{4-i}\) proves the first equality of (1). Cauchy–Binet proves the second. The argument also works on a smooth model finite of generic degree \(g\) over an image, with all coordinate degrees divided by \(g\).

**General hypothesis.** In dimension \(d\) it is sufficient that the products of the coordinate characters in distinct \(d\)-sets with nonzero wedges are distinct. Pairwise distinct one-form characters alone do not ensure this. For example, in the character group \((\mathbf Z/3)^2\) the pairs \(\{(1,0),(2,0)\}\) and \(\{(0,1),(0,2)\}\) have the same product. Independent coordinate rotations on the ambient power restricted to the cover do give the required condition. In dimension \(d\) the general formula replaces \(i!(4-i)!\) by \(i!(d-i)!\), and uses each coordinate degree separately as a weight. In the squares surface with independent two-fold products of sign characters, and all pair degrees 16, it gives \(L_\Phi^2=32\det(\Phi\Phi^*)\) for a rank-two map to \(E^2\) and \(L_\Phi M=80\|\Phi\|_{\rm F}^2\).

**Exact check.** The accompanying script compares the two minor expressions over \(\mathbf Z[\omega]\) and the expansion obtained by computing \(\det(G_{B,B}+tI)\) directly at five integers. The sums \(S_0,\dots,S_4\) for its mixed two-, six-, and seven-row examples are respectively \((81,144,51,0,0)\), \((81,432,774,528,117)\), and \((81,504,1002,756,183)\). [check.py](check.py)

## 2. Sharp orthonormal margin and failure at index five

**Proved here.** For an \(s\times9\) complex matrix \(U\) with \(UU^*=I_s\), write \(P_U=U^*U\). For an \(s\)-set \(I\) let \(p_I=|\det U_I|^2\). These numbers sum to one. The identity
\[
 \det(P_U)_{J,J}=\sum_{\substack{|I|=s\\I\supseteq J}}p_I
\tag{2}
\]
follows by expanding \(\det(U\,{\rm diag}(1+t_i)\,U^*)\) first by Cauchy–Binet and then as \(\det(I+{\rm diag}(t_i)P_U)\). Hence
\[
 \frac{L_U^4}{4L_U^3 M}=\frac{S_4(P_U)}{S_3(P_U)}
 =\frac{\sum_I p_I u_I}{\sum_I p_I v_I},\quad
 u_I=\#\{B\in\mathcal B:B\subset I\},\quad
 v_I=\sum_{B\in\mathcal B}\binom{|B\cap I|}{3}.
\tag{3}
\]
For \(s=6,7\) every \(v_I>0\). The ratio in (3) is a weighted average of \(u_I/v_I\), and every coordinate \(s\)-plane occurs as an orthonormal frame. Consequently the minima below are sharp for the orthonormal problem. Counts use the spanning-tree condition in (1). [check.py](check.py)

| Index \(s\) | \((u_I,v_I)\) and multiplicity | Sharp minimum \(\theta_s\) |
| --- | --- | --- |
| 6 | \((8,74):36\), \((9,72):6\), \((11,80):36\), \((12,84):6\) | \(4/37\) |
| 7 | \((21,132):18\), \((24,138):18\) | \(7/44\) |

If the singular values of \(\Phi\) lie in \([a,b]\), write \(U=(\Phi\Phi^*)^{-1/2}\Phi\). Then \(a^2P_U\preceq G\preceq b^2P_U\), so positivity of principal determinants in Loewner order gives
\[
 \frac{L_\Phi^4}{4 L_\Phi^3 M}\ \ge\ \theta_s\,\frac{a^8}{b^6}.
\tag{4}
\]
With any fixed \(0<a\le b\), Siu's geometric criterion applies to \(L_\Phi-c\|\Phi\|_{\rm F}^2M\), for example with \(c=\theta_s(a/b)^8/(2s)\). Indeed \(\|\Phi\|_{\rm F}^2\le sb^2\). For the operator norm replace \(s\) by 1. The coefficient below uses the larger direct margin for the rounded matrices. For rational classes (or rational multiples of the displayed choices), bigness means a positive integral multiple has sections. [Siu's criterion as used in Habegger, Lemma 7](https://doi.org/10.1007/s00222-008-0170-6)

**Failure criterion and example.** For arbitrary \(\Phi\), \(L_\Phi^4=0\) exactly when there is no \(B\in\mathcal B\) whose columns in \(\Phi\) are independent. Equivalently, the image of \(V\) has dimension below four. A positive-dimensional component in a fibre of a rank-\(s\) map is anomalous at that index. At \(s=5\), select the five coordinates in the union of an even and an odd transversal. The omitted four edges form a cycle, so no cotree \(B\) lies in the set of frozen readings. These nine coordinate five-sets have \((u_I,v_I)=(0,32)\). The resulting \(L_\Phi\) is not big, and \(L_\Phi-cM\) cannot be big for \(c>0\), since adding an ample bundle to a big class would make \(L_\Phi\) big. At \(s=4\) use four of those readings, and below four the target dimension suffices. Other rank-five matrices with \(L_\Phi^4>0\) can be individually usable; it is the uniform margin that vanishes. Even at \(s=6,7\), no Frobenius-normalized positive uniform margin is asserted for matrices whose condition numbers grow without bound. Also, a positive ratio for a map is a generic statement and does not exclude its exceptional fibres.

## 3. Rounding, including the actual height gap

**Proved here.** For \(P\) of rank at most \(9-s\), choose an \(s\)-row Hermitian orthonormal frame \(U\) in the complex span of the annihilator relations modulo torsion. For a finite-rank subgroup generated by coordinates and their CM images, the origin height is a positive Hermitian form after tensoring with the chosen copy of \(\mathbf C\), by the Rosati involution and the Néron–Tate pairing. If \(H_P\) is the Gram matrix with this convention, then
\[
 UH_PU^*=0,\qquad {\rm tr}(H_P)=\hat h_M(P),\qquad
 \hat h_L(\Phi P)={\rm tr}(\Phi H_P\Phi^*).
\]
Round each entry of \(Q U\) to a nearest Eisenstein integer. The hexagonal lattice of unit edge has covering radius \(1/\sqrt3\), given by the circumradius of an equilateral unit triangle. Thus \(\|\Phi-QU\|_{\rm op}^2\le\|\Phi-QU\|_{\rm F}^2\le3s\), and
\[
 \hat h_L(\Phi P)\le 3s\,\hat h_M(P).
\tag{5}
\]
Weyl's singular-value inequality puts the singular values in \([Q-\sqrt{3s},Q+\sqrt{3s}]\). The argument uses real continuation of the Hermitian form and requires no new group endomorphism with nonintegral coefficients.

Take \(Q=40\), \(\delta_6=17/4\), \(\delta_7=23/5\), and \(m=6s\). Use all integral matrices with entry modulus at most \(40+1/\sqrt3\) and singular values in \([40-\delta_s,40+\delta_s]\). A conservative box is \(|a_{ij}|,|b_{ij}|\le46\) for entries \(a_{ij}+b_{ij}\omega\), since \(|a+b\omega|^2\ge3\max(a^2,b^2)/4\). There are at most \(93^{18s}\) candidates before imposing the singular-value cutoff. This has base-ten logarithm \(212.60\) or \(248.03\), respectively. The lower bounds from (4) are greater than \(38.42\) and \(49.84\), while \(m=36,42\). In both cases \(m/\big(L_\Phi^4/(4L_\Phi^3M)\big)<15/16\). Hence \(L_\Phi-mM\) is big and the pointwise height gap left after rounding is \(m-3s=3s\).

## 4. A numerical cap outside an uncomputed closed set

**Proved here using arithmetic Siu as a published input.** Let \(X\) be the graph of one of these maps restricted to \(V\), in the two plane-cubic Segre spaces, and let \(A=3L_\Phi\), \(B=3M\) denote the pullbacks of the two hyperplane bundles to the graph. Use their Fubini–Study metrizations on the flat projective closure over a field of equations, with arithmetic intersections divided by the degree of that field. Thus \(h_{\bar A}(P)=h_2(\Phi P)\), \(h_{\bar B}(P)=h_2(P)\), and \(h_{\bar J}=h_{\bar A}+h_{\bar B}\) for the graph Segre bundle \(\bar J=\bar A+\bar B\). The standard Fubini–Study bundles pulled back from the projective factors are arithmetically nef, with nonnegative mixed intersections on the arithmetic graph. Nakai–Moishezon in the hermitian formulation yields ample bundles below by adding an ample positive rational combination and a positive metric shift. The multipliers are rational on the geometric bundles; pass to a common integral power in applying arithmetic Siu. [Yuan, §§2.1–2.2](https://arxiv.org/abs/math/0612424) · [Zhang, arithmetic ampleness](https://doi.org/10.1090/S0894-0347-1995-1254133-7)

Here \(D=B^4=38263752\). The nine-point Weierstrass comparison is \(|h_{\bar B}-3\hat h_M|\le 9C_E\) and the corresponding comparison for \(\bar A\) is \(|h_{\bar A}-3\hat h_L\circ\Phi|\le s C_E\), where \(C_E=4+\log(110592)/4+\log(16)/2<9\). The graph's input height can be bounded without estimating its addition polynomials. Indeed roots of unity on the Cayley torus are Zariski dense after deleting the divisors \(r_i=1\). On this locus \(y_i=4(r_i+1)/(r_i-1)\) has absolute height at most \(\log 8\), and \(x_i^3=y_i^2-16\) gives \(h(x_i)\le(2\log 8+\log17)/3\). All lifts have \(h_2([x_i:y_i:1])\le h(x_i)+h(y_i)+\frac12\log3<5\). They are dense on \(V\). It follows that \(\mu_{\bar B}(V)\le45\) and \(h_2(V)\le225D\). Put \(R=2025\). The rounded singular values are below 45, so \(A\preceq R B\) geometrically in the nef cone and \(\hat h_L(\Phi P)\le R\hat h_M(P)\). Consequently
\[
 J^4\le (R+1)^4D,\qquad
 \mu_{\bar J}(X)\le (R+1)45+9(7+9R)=255258.
\]
Apply Zhang's successive minima to \(\bar J(c)\), \(c>0\), and take \(c\downarrow0\). The normalization \(H_{\rm gr}=\widehat c_1(\bar J)^5\) satisfies \(H_{\rm gr}\le 5(R+1)^4D\cdot255258<8.23\cdot10^{26}\). The same limiting argument applies to \(\bar B\) on the Segre model of \(V\). In the height comparison, Viada's Proposition 2.1 uses three times the degree-one origin height, as required by the plane-cubic Segre height. [Zhang, Theorem 5.2](https://doi.org/10.1090/S0894-0347-1995-1254133-7) · [Viada, Proposition 2.1](https://arxiv.org/abs/1609.04615) · [Referee's normalization check](../../reviews/explicit-habegger/REVIEW.md#1-part-1-section-4-and-the-part-2-audit-from-yuan-to-the-numbers-item-1)

Set \(\varepsilon=10^{-6}\), \(A_\varepsilon=A+\varepsilon J\), \(B_\varepsilon=mB+\varepsilon J\), with the same notation for metrics. Write \(\Delta=A_\varepsilon^4-4A_\varepsilon^3B_\varepsilon\) and \(t=\varepsilon(R+1)\). From (2) and the chart enumeration, \(S_4(P_U)\ge8\), so \(A^4\ge e_{\min}=D(8/81)35^8\). Both rounded \(\sigma_{\min}\) are greater than 35. The unperturbed margin is at least \(A^4/16\). The possible loss in \(\Delta\) is bounded by
\[
 4D\big[tR^3+(42+t)((R+t)^3-R^3)\big] < e_{\min}/32 .
\]
This follows from \(A_\varepsilon\preceq A+tB\), \(B_\varepsilon\preceq(m+t)B\) and expansion with \(A^jB^{4-j}\le R^jD\). Thus \(\Delta>e_{\min}/32>2.65\cdot10^{17}\). All comparisons are of nef forms on the projective graph, so they also hold on the intersection cycle.

Choose \(\lambda=(2\cdot10^{11})\log 2\). Let \(\bar F=\bar A_\varepsilon(1+\lambda)\), \(\bar G=\bar B_\varepsilon(1)\), where the shift \((c)\) scales metric norms by \(e^{-c}\) and adds \(c\) to point heights. Both are hermitian ample: the underlying rational bundles are positive combinations of both projective hyperplane pullbacks, and the shifts make horizontal arithmetic intersections positive. In arithmetic degree,
\[
 \widehat F^{\,5}-5\widehat F^{\,4}\widehat G
 =\widehat A_\varepsilon^{\,5}
  -5\widehat A_\varepsilon^{\,4}\widehat B_\varepsilon
  +5\lambda\Delta-20 A_\varepsilon^3B_\varepsilon .
\]
The mixed arithmetic term without its factor 5 is at most \((1+\varepsilon)^4(m+\varepsilon)H_{\rm gr}<43H_{\rm gr}\), by comparison with the arithmetically nef \(\bar J\). Also \(4A_\varepsilon^3B_\varepsilon<A_\varepsilon^4\le (R+t)^4D\). The right-hand side is positive because
\[
 \frac{43\cdot5(R+1)^4D\cdot255258+(R+t)^4D}{e_{\min}/32}
 <1.331\cdot10^{11}<\lambda .
\tag{6}
\]
Yuan's Theorem 2.2 supplies a nonzero strictly small integral section of some positive multiple of \(\bar F-\bar G=\bar A-m\bar B+(\lambda)\). Outside its support the height of this hermitian difference is nonnegative, by pulling the section back to the integer model of the point and using its local norms. Combining this with (5) and the Weierstrass comparison gives
\[
 (3m-9s)\hat h_M(P)\le\lambda+9(s+9m).
\tag{7}
\]
Choose one small section per matrix and let \(Z_s\) be the union of their supports. Off \(Z_s\), inequality (7) applies to the matrix selected by rounding. The resulting bounds are \(\hat h_M<2.57\cdot10^9\) at index six and \(<2.21\cdot10^9\) at index seven. The rational checks use \(2/3<\log2<0.6932\). The unknown section powers cancel from the point bound. They enter the degrees of the supports, for which the proof gives no bound. The union has at most \(93^{18s}\) section supports, about \(10^{212.60}\) or \(10^{248.03}\). A choice-independent minimal version is the union, over matrices, of the common zero loci of all strictly small sections in all positive powers for that matrix. Neither version has been computed, and containment in the anomalous locus is open. Both are nonempty: the mixed monomial examples at ranks three and two have unbounded height, so their curves lie in the corresponding exceptional sets. No physical square is known to avoid \(Z_s\). [Yuan, Theorem 2.2](https://arxiv.org/abs/math/0612424) · [Numerical checks](check.py) · [Mixed monomial examples](PART3.md#selection-in-the-rounded-menu)

**Scale on physical squares.** The arms identity and the degree-three Cayley height comparison give
\[
 2\log Z\le 2\hat h_M(P)+6\log3+8\log2 .
\]
This gives \(\log Z<2.57\cdot10^9+7\) at index six and \(<2.21\cdot10^9+7\) at index seven for the stated ranks and outside the corresponding uncomputed \(Z_s\). The cutoff \(2\log Z\simeq27.6\) is far smaller. [Root height transfer](PART2.md#3-height-transfer-and-coordinate-selection)

## 5. Computing section supports and treating them

**Proved here, algorithmic.** The conclusion can use a computable constant on the full \(V^{\mathrm{oa},[s]}\), rather than adding the section supports to the prescribed exceptional set. The descent is Habegger's in §10. The extra steps replace compactness and implicit height constants by effective algebraic operations. They apply to any fixed subvariety of a CM power given by equations; the determinantal form is what makes the first step inexpensive as a numerical bound for the present fourfold.

**Real-rank test on a stratum.** Let \(Y\subseteq V\) be an irreducible closed component encountered in the descent and let \(d=\dim Y\) with \(1\le d\le s\). Form the real polynomial \(p_Y(U)=L_U^d\cdot[Y]\) in the real and imaginary parts of the \(s\times N\) matrix \(U\). The coefficients are effectively real algebraic: classes of the diagonal coordinate divisors and the pullbacks of \((O)\) by \(\pi_i+\pi_j\) and by \(\pi_i+\tau\pi_j\), for one nonreal CM endomorphism \(\tau\), span the Hermitian matrix classes. Express \(U^*U\) in this basis and compute the mixed intersection numbers algebraically, for example by intersections with general hyperplanes of globally generated powers. No character hypothesis on \(Y\) is used. It would be unjustified to apply (1) to an arbitrary component of an effective section support.

Quantifier elimination over the real algebraic numbers decides whether \(p_Y(U)=0\) occurs on \(UU^*=I_s\). In the CM case \(\operatorname{Hom}(E^N,E^s)\otimes_{\mathbf Z}\mathbf R\) is the space of complex matrices. The real-rank statement used here is precisely Habegger's Lemma 24 and Proposition 5, with \(v_Y\) proportional to \(p_Y\) by the invariant volume-form description. If \(p_Y(U)=0\) for such a frame, those results give \(Y\cap V^{\mathrm{oa},[s]}=\varnothing\). This direction uses Ax's functional transcendence theorem through Habegger. It allows dropping \(Y\) without knowing the abelian subgroup which certifies its anomaly. If there is no zero, compactness and quantifier elimination give a computable positive rational lower bound on
\[
  \frac{L_U^d\cdot[Y]}{d\,L_U^{d-1}M\cdot[Y]} .
\]
For example, on a coisometry \(L_U\preceq M\), so the denominator is at most \(d M^d\cdot[Y]\), and a positive rational lower bound for the numerator is found by successively halving a trial bound and testing feasibility. Choose a new integer rounding scale \(Q_Y\) so that multiplying this ratio bound by \((Q_Y-\delta)^{2d}/(Q_Y+\delta)^{2d-2}\) exceeds \(m\), with \(m\) an integer greater than the squared rounding error bound. This produces a finite new family of matrices and a positive margin on \(Y\). [Habegger, Lemma 24, Proposition 5 and Lemma 25](https://doi.org/10.1007/s00222-008-0170-6)

**Height constant on a positive stratum.** Repeat the argument of §4 with \(d\) in place of four. For each matrix choose a rational perturbation \(\varepsilon>0\) so that \(\Delta_Y=A_\varepsilon^d-dA_\varepsilon^{d-1}B_\varepsilon>0\), by exact intersection computation and trying successive negative powers of two. A feasible \(H_{\rm gr}\) follows from the same degree bound and a bound for the essential minimum of \(Y\). The latter is bounded by \(h_2(Y)/\deg_{3M}Y\). For \(Y\) given by equations, obtain its Chow form by elimination and bound its spherical Chow height from the coefficient height, the monomial count and the harmonic normalization term. For instance, for degree \(D_Y\) in \(\mathbf P^u\) a coarse upper bound is the logarithmic projective coefficient height plus \(2(d+1)D_Y(u+1)\): bound the integrand on products of unit spheres by the coefficient sup norm times the number of monomials, and each normalization term by the corresponding harmonic sum. This suffices without integrating a logarithm numerically. A valid shift \(\lambda_Y\), an integer multiple of \(\log 2\), is any value greater than
\[
  \frac{(1+\varepsilon)^d(m+\varepsilon)H_{\rm gr}
          + d A_\varepsilon^{d-1}B_\varepsilon}{\Delta_Y}.
\tag{8}
\]
Indeed the arithmetic Siu intersection difference for \(\bar A_\varepsilon(1+\lambda_Y)\) and \(\bar B_\varepsilon(1)\), divided by \(d+1\), is bounded below by the denominator times \(\lambda_Y\) minus the numerator. The cap for \(\hat h_M\) off the resulting support is then \((\lambda_Y+C_E(s+Nm))/(3(m-\delta_{\rm ht}^2))\), where \(\delta_{\rm ht}^2\) is the squared rounding bound actually used in the height inequality. One can choose \(C_E\) from a fixed integral Weierstrass model and keep it throughout the descent.

**Recovering the divisor equations.** The use of a small section in (8) need not be an oracle. Let \(\mathcal X\) be the integral projective graph closure over the integers of a number field of definition. For \(n>0\) consider the generic bundle \(n(A-mB)\), and let \(X_j,Z_\ell\) be homogeneous coordinates in the two Segre factors. For integers \(a\ge0\), search for polynomials \(F_{j\ell}\) over the ring of integers, of bidegree \((a,n+a)\), satisfying on the graph
\[
 F_{j\ell}X_{j'}^{nm+a}Z_{\ell'}^a
    =F_{j'\ell'}X_j^{nm+a}Z_\ell^a
 \quad\text{for all }j,\ell,j',\ell'.
\tag{9}
\]
Also require some \(F_{j\ell}\) to be nonzero on the graph. Equation (9) is checked over the field by ideal membership and holds on the flat integral closure. The quotient \(F_{j\ell}/(X_j^{nm+a}Z_\ell^a)\) on the chart \(X_jZ_\ell\ne0\) gives the coordinates of a single integral section \(\sigma\) of the stated bidegree \((-nm,n)\). For \(a=0\) one still uses charts with \(Z_\ell\ne0\). Its support is cut out by all the \(F_{j\ell}\). There is no need to evaluate the section at any unknown grid point.

If \(\lambda_Y=k\log 2\), a strict smallness test on the unit-sphere representatives \(\|X\|_2=\|Z\|_2=1\) in each complex embedding is
\[
 |F_{j\ell}(X,Z)|^2
   < 2^{2nk}|X_j|^{2(nm+a)}|Z_\ell|^{2a}
 \quad\text{whenever }X_jZ_\ell\ne0.
\tag{10}
\]
The right-hand side has a positive exponent on 2 because the shifted norm scales by \(2^{-nk}\). This is a polynomial universal test over the real algebraic numbers. Strict pointwise smallness gives a strict supremum bound by compactness, since the descended hermitian norm is continuous. The existence of such a finite certificate follows from Yuan: take the indicated integral small section on \(\mathcal X\); for large \(a\), each \(\sigma X_j^{nm+a}Z_\ell^a\) is represented by an integral ambient polynomial of bidegree \((a,n+a)\) by relative Serre vanishing for the graph ideal. Search by dovetailing \(n,a\) and finite boxes of coefficients in an integral basis of the field. Thus the procedure terminates and yields actual support equations, even though its search size is enormous. A positive section without the smallness requirement can also be found by linear algebra for (9). In that case the analogous height term uses the coefficient-vector height plus the logarithm of the largest count of monomials, by the product formula applied to the quotients in (9).

**Descent.** Take the union of the supports for the finite family, decompose it over the algebraic closure, and handle each proper component by the real-rank test and a new finite family if needed. Zero-dimensional components give finitely many computable projective heights. Every retained positive-dimensional component is cut down in dimension. The resulting tree has finite branching and depth at most \(\dim V\), so the maximum of the caps is computable. This proves an effective bound on the ordinary open, with rank at most \(N-s\). It does not show that the section supports themselves lie in the anomalous locus. Rémond III, §3 and Proposition 3.2 and Lemma 2.6, give a separate finite-degree description of anomalous directions, with the fibre dimension threshold \(\max(0,s-\operatorname{rank}\phi)\). That description is useful for giving equations for the exceptional locus, but cannot be used to discard an arbitrary section support. [Rémond III, §3](https://ems.press/content/serial-article-files/43213)

**Size of the unevaluated part.** If the top small section has power \(n\), the generic divisor \(Z_\sigma\) on the graph satisfies \(\deg_J Z_\sigma\le nJ^4\) and \(h_{\bar J}(Z_\sigma)\le n(H_{\rm gr}+\lambda J^4)\). For the second inequality use the arithmetic divisor identity, with nonnegative \(-\log\|\sigma\|\) at infinity and effective vertical components; \(h_{\bar J}\) of each horizontal component is nonnegative. At the top these upper bounds are less than \(6.45\cdot10^{20}n\) and \(9.1\cdot10^{31}n\), respectively. They show how uncomputed arithmetic section powers and new real-rank minima enter the recursion. Neither Yuan's asymptotic error term nor the geometric section bound below estimates the first such small section power. The exact support calculation and descendant intersection/height inputs are the bottleneck for a numerical cap on the **full** ordinary open. Approximating orthonormal frames more precisely alone does not remove that bottleneck.

### A bound for the geometric section power

**Proved here on a resolution, independent of arithmetic smallness.** Let \(A,B\) be the actual pullbacks of the graph hyperplane bundles to a smooth projective resolution of an integral \(d\)-fold, where \(A\) is basepoint free and generically finite, \(B\) is basepoint free with map birational onto its image, and \(e=A^d>dmb\) for an integer \(m>0\), \(b=A^{d-1}B\). There is an effective divisor in \(|n(A-mB)|\) whenever
\[
  n\ge (e-1)b,\qquad
  e\binom{n-(e-1)b+d}{d} > nm b \binom{n+d-1}{d-1}.
\tag{11}
\]
In particular a sufficient integer choice is any \(n>2[d(e-1)b+(d-1)^2]/(1-dmb/e)\) with \(n\ge1\).

To show (11), take a general linear projection of the \(A\)-image to \(\mathbf P^d\). Its composite has field degree \(e\). Take a primitive element of that field extension as a generic ratio of linear forms from the \(B\)-image, using that in this application the original \(B\) is a projective embedding and hence its coordinate ratios generate the function field. The same proof applies whenever those ratios generate the extension. The image in \(\mathbf P^d\times\mathbf P^1\) is a hypersurface of bidegree \((b',e)\), \(b'\le b\). Intersect with \(d-1\) general \(A\)-hyperplanes and a general member of the chosen \(B\)-pencil to see the degree inequality; the pencil base locus has codimension at least two off the fixed exceptional locus of the resolution, and a general target intersection counts on the open where the map is birational. More intrinsically, the pencil has no fixed divisor since \(B\) is globally generated and the two linear forms are general, so the base has dimension at most \(d-2\). Multiplying the primitive element by the leading coefficient of its equation makes a regular section of \(b' A\): it satisfies a monic polynomial in each trivialization after this multiplication and the source is normal. Its powers \(0,\ldots,e-1\) give \(e\) linearly independent elements over the base field of rational functions in the \(A\)-coordinates. Multiplying by base polynomials gives \(h^0(nA)\ge e\binom{n-(e-1)b+d}{d}\).

A general smooth \(B\)-divisor \(D_B\) has components on which \(A\) is generically finite. In fact a component on which it is not generically finite would have to be a fixed codimension-one component of the exceptional locus, which can be avoided by a general \(B\)-divisor. The same argument for successive general \(A\)-hyperplanes gives \(h^0(D_B,nA)\le b\binom{n+d-1}{d-1}\), by the hyperplane exact sequence and induction, with degree \(b\) in dimension zero. Bertini applies on the resolution in characteristic zero. Subtracting \(D_B\) successively \(nm\) times loses at most \(nm h^0(D_B,nA)\) sections, since \(B|_{D_B}\) has a section nonzero on all its components. This proves (11). The claimed sufficient choice follows by lower bounding the binomial ratio using \((1-\ell/n)^d(1+(d-1)/n)^{-(d-1)}\ge 1-[d\ell+(d-1)^2]/n\) for \(\ell=(e-1)b\) and \(n\) in the stated range.

For the rounded matrices on \(V\), we have \(e\le R^4D\), \(b\le R^3D\), \(1-4mb/e>1/16\). Hence a geometric power at most \(3\cdot10^{40}\) suffices uniformly on the resolution. This deliberately coarse number has no direct implication for the arithmetic smallness search. [check.py](check.py)

## 6. Scope and point of comparison

**Proposed general formulation, with a written constructive proof above.** Fix an elliptic curve with CM \(E/\overline{\mathbf Q}\) and equations for an irreducible \(V\subset E^N\) of dimension \(d\). Fix \(d\le s\le N\) and the product origin polarization. There is a terminating procedure to bound the height of every point of coordinate rank at most \(N-s\) on \(V^{\mathrm{oa},[s]}\). If \(V\) is the image of a projective cover whose nonzero coordinate \(d\)-wedges lie in pairwise distinct characters of its finite deck group, its first intersection polynomial is the weighted determinantal form of §1. The sharp first-layer orthonormal constant is obtained from the finite coordinate-subset ratios as in (2)–(3), with the projection degrees as weights. A uniform positive one exists when every coordinate \(s\)-set contains a dominant coordinate \(d\)-set. The lower-dimensional strata need no deck action. The theorem concerns an exact rank constraint and a fixed CM power, and assumes the given line bundles and algebraic coefficients are supplied effectively. It gives a computable bound in terms of actual equations, without presently yielding a closed numerical bound in \(\deg V,h(V)\) alone or a bound on the positive-dimensional torsion-anomalous part. For several nonisogenous twists one would need a separate formulation of the family of quotient shapes.

**Literature check.** Habegger's abelian 2009 article already supplies bigness, approximation, and the qualitative descent, with the real-quotient nonvanishing implication. The fully explicit toric height bound in his *Effective Height Upper Bounds on Algebraic Tori*, Theorem 11, instead uses tropical degrees. A Cayley coordinate on \(E_0\) does not identify a CM relation with a monomial relation. Rémond's *Inégalité de Vojta généralisée*, Theorem 1.2, supplies explicit height comparisons for products with rapidly separated weights, assuming the mixed intersection and section-height hypotheses in that theorem; it does not directly give the single-point coefficient in (7). His series I–III gives related subgroup height bounds and the finite directions discussed above. Yuan's *Big Line Bundles over Arithmetic Varieties*, Theorem 2.2, gives the arithmetic intersection test used here but its \(o(n^{d+1})\) error does not specify a threshold for arithmetic small sections. The related effective CM translate bounds and the newer literature are compared in the companion audit. This note does not claim bibliographic priority for the constructive descent. [Habegger 2009](https://doi.org/10.1007/s00222-008-0170-6) · [Habegger, explicit toric theorem](https://arxiv.org/abs/1201.3255) · [Rémond, generalized Vojta](https://www.numdam.org/item/10.24033/bsmf.2494.pdf) · [Rémond III](https://ems.press/content/serial-article-files/43213) · [Yuan](https://arxiv.org/abs/math/0612424) · [Literature audit](../../literature/bounded-height/REPORT.md)

**Next calculation.** Use the rounding criterion to test whether a mixed matrix can be selected in the physical high-height range before calculating its section support. Bigness controls the generic intersections. The rank test in §5 is needed on the components of any resulting support. [Selection checks](PART3.md#selection-in-the-rounded-menu)

Run the exact finite checks with `nice -n 19 python -B classical/explicit-habegger/check.py`.
