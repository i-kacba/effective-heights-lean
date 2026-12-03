# Division covers for one axis of a magic square of squares

**Independently refereed.** Every odd division cover for one axis has points over every completion above the nonzero distinct-entry chart. This includes all ten admissible classes at three and all classes at five and seven. Every smooth projective model of such a cover has irregularity zero, so it admits no nonconstant rational map to a curve of positive genus, even over an algebraic closure. These two obstructions leave the target \((3,3)\) theorem unresolved by the proposed local exclusions and direct curve maps. [Independent referee](../../reviews/squares-covers/REVIEW.md)

The existing theorem gives an axis of rank three for every distinct integer-square board. The degree-nine covers and their geometric irreducibility were refereed at three. The subpower count for the remaining sector uses a separate argument whose report is awaiting review. The computations here do not assume that count or the low-degree census of relation curves. [Existing theorem and review](../THEOREM.md) · [Theorem referee](../../reviews/squares-theorem/REVIEW.md) · [Division-cover referee](../../reviews/squares-22/REVIEW-PART3.md#3-thinness-and-the-ten-covers) · [Subpower count](../sector23/REPORT.md) · [Root-cover curve calculations](../exceptional/PART5.md) · [Higher-degree follow-up](../exceptional/PART6.md)

## 1. Equations, components and arithmetic classes

**Refereed setup.** Write \(m=e^2\), \(d=D/m\), \(s=S/m\). The root surface on the central-root chart has coordinates \(z_{00}=1\) and
\[
 z_{ij}^2=1+i s+j d,\qquad
 E_d:\ y^2=x^3-d^2x,\qquad
 P_i=(1+i s,\ z_{i,-}z_{i,0}z_{i,+}).
\]
Work where the steps, cell values and pairwise cell differences are nonzero. Its real physical chamber has \(D,S>0\), \(m>D+S\) and positive roots. At a finite prime the corresponding local condition is nonzero distinct square cells, with the primitive congruences at two and three when working on the integral unit chart. Over a finite field the same congruences alone specify only necessary tests. Reflecting an additive axis or flipping marked ordinate signs preserves the rank question. [Dictionary](../THEOREM.md#1-board-marks-and-centre)

**Proved here for every odd prime.** For a nonzero row \(a\in\mathbb F_\ell^3\) take integer lifts and write
\[
 A_a=\sum_i[a_i]P_i,\qquad Y_{\ell,a}=\{[\ell]R=A_a\}.
\]
It is the pullback of a finite étale isogeny of degree \(\ell^2\). For explicit affine equations write \(R=(w,v)\), take \(f_\ell(w)=x([\ell]R)\) by the usual division polynomials, and compute \(A_a=(A_x,A_y)\) by the secant and tangent laws on \(E_d\). On the finite chart where the denominators are nonzero the equations are
\[
 v^2=w^3-d^2 w,\qquad f_\ell(w)=A_x,\qquad
 v f_\ell'(w)=\ell A_y.
\]
The last equation follows by pulling back \(dx/(2y)\) along \([\ell]\). For example \(f_3(w)=w-\psi_2\psi_4/\psi_3^2\), with
\[
 \psi_2=2v,\quad \psi_3=3w^4-6d^2 w^2-d^4,\quad
 \psi_4=4v(w^6-5d^2w^4-5d^4w^2+d^6).
\]
Replace \(v^2\) by \(w^3-d^2w\) in \(f_3\). The group equation defines the finite model also at \(A_a=O\) and at points where an affine addition chart fails. Changing integer lifts translates \(R\) by an integer word. If \(b=\lambda a\bmod\ell\) with \(\lambda\ne0\), use \(R\mapsto[\lambda]R+\sum[(b_i-\lambda a_i)/\ell]P_i\). It is invertible on each fibre and identifies the covers. Thus we index by \(\mathbb P^2(\mathbb F_\ell)\). [Multiplication and invariant differentials](https://doi.org/10.1007/978-0-387-09494-6)

**Proved here, with the geometric connectedness calculation in §3.** Let \(X'\) be the double cover adjoining \(\delta=\sqrt d\). In the plane of entries, the line \(D=0\) is distinct from the nine cell lines, so its general valuation on the central-root field is odd. Over \(X'\) the twist is trivialized by dividing \(x,y\) by \(\delta^2,\delta^3\). The covering torsor group becomes the constant group \(E[\ell]\) after adjoining its field of definition, where \(E:y^2=x^3-x\). The whole twist-trivialized cover is geometrically integral. Consequently \(Y_{\ell,a}\) has one component over \(\mathbb Q\) and over \(\overline{\mathbb Q}\). Over \(\overline{\mathbb Q}\) the cover over \(X'\) is Galois with group \((\mathbb Z/\ell)^2\). Over the root surface the geometric normal closure has group
\[
 E[\ell]\rtimes\langle -1\rangle .
\]
The sign involution negates the normalized \(R\) and conjugates translations to their inverses. The quotient by that involution is \(Y_{\ell,a}\). The involution stabilizer has trivial core and is self-normalizing because \(\ell\) is odd. In particular there are no nonidentity geometric deck transformations over the untrivialized root chart. Over \(\mathbb Q\) translations are the group scheme \(E_d[\ell]\). Splitting constants by \(\mathbb Q(E[\ell])\) gives the stated group on the twofold trivialization and gives the semidirect action on descent. This specifies the quotient without choosing a rational torsion basis.

**Proved here, with finite-field certificates.** For the arithmetic normal closure let \(\Gamma_\ell\) be the constant Galois image on \(E[\ell]\). The split field obtained from the twist-trivialized cover and \(\mathbb Q(E[\ell])\) has group \(E[\ell]\rtimes(\Gamma_\ell\times\{\pm1\})\), acting on translations by \((\gamma,\epsilon)\mapsto\epsilon\gamma\). The lifts of the two factors are the constant-field action and the geometric sign involution. Geometric integrality makes the constant extension independent of the function field. The subgroup fixing the original cover is the stabilizer \(\Gamma_\ell\times\{\pm1\}\). Its core is the kernel of its action on translations. Thus the arithmetic normal closure has group \(E[\ell]\rtimes\langle\Gamma_\ell,-I\rangle\).

At \(3,5,7\) the image \(\Gamma_\ell\) is the full normalizer of the Cartan centralizing \([i]\). Over \(\mathbb Q(i)\) the action commutes with \([i]\), and conjugation sends \([i]\) to \(-[i]\). At \(3,7\) the Cartan is \(\mathbb F_{\ell^2}^\times\). At the split prime \(5\) of \(\mathbb Q(i)\), the Frobenius polynomial is \(T^2+2T+5\) and its roots have orders \(8,48\) modulo \(3,7\), respectively. At \(\ell=5\) the two CM eigenspaces are distinct, since a scalar with square \(-1\) would have determinant \(-1\), whereas \([i]\) has degree one. The Cartan is \((\mathbb F_5^\times)^2\); the split prime \(37\) has Frobenius eigenvalues \(1,2\) modulo five. Its conjugate supplies the interchanged eigenvalues. Thus the three constant Galois orders are \(16,32,96\), and the arithmetic normal-closure orders are \(144,800,4704\). The replay verifies the two point counts by both direct pairs and quadratic residues. [Frobenius replay](local_witness.py)

**Refereed arithmetic and proved consequences.** A primitive exact relation \(c\) has nonzero reduction modulo every prime. Its lift to each cover follows from
\[
 A_{c\bmod\ell}=[\ell]\sum_i[(a_i-c_i)/\ell]P_i.
\]
For \(\ell=3\), all three finite marks on a primitive board have nonzero smooth additive-cusp reductions, since \(24\mid D,S\) and each root is a unit. With a fixed alignment of signs at three the allowed rows reduce to a projective line, with four directions. Across the sign choices, the allowed classes are the six weight-two directions and the four weight-three directions. A single supported slot is excluded for an **exact relation**. The parity theorem gives exactly two odd coefficients for a primitive relation, and the norm bound excludes integer profiles of sup-norm at most four. Neither forces the omission of a projective direction modulo five or seven. Indeed any such class can be lifted by CRT with exactly two odd entries and an aligned mod-three row, while ensuring primitivity by prescribing one other coefficient to be a unit at the finitely many prime factors of a fixed nonzero coefficient coprime to \(6\ell\). The third coordinate can be made arbitrarily large. This is a compatibility statement for those necessary tests. Additional board-dependent local conditions at five or seven can restrict a relation at a specified board. For two itself, each \(P_i\) has a rational half and the two-torsion is rational, so each degree-four division pullback is four copies of the root chart. It gives no thinness test. Thus the useful prime degrees for thinness are all odd primes, including \(3,5,7\). The direction counts are \(10,31,57\) on the stated necessary menus. [Parity, norm and cusp facts](../THEOREM.md#3-further-one-axis-estimates) · [Independent direction enumeration](local_witness.py)

## 2. Local points at every prime

**Proved here.** One rational repeated-row family proves local solubility for every class and every odd prime \(\ell\), including at the division prime. Use \(E_6:y^2=x^3-36x\), with \(H=(12,36)\) nontorsion. The good-prime orders at \(5,7,11\) are \(8,8,12\), so the rational torsion is the four two-torsion points. Set \(P=[2\ell]H=(m,y_0)\), \(D=6\). The duplication formula, with \(e_i\) a two-torsion abscissa and \(e_j,e_k\) the others, gives
\[
 x([2]Q)-e_i =
 \left(\frac{(x(Q)-e_i)^2-(e_i-e_j)(e_i-e_k)}{2y(Q)}\right)^2 .
\]
Applying it to \(Q=[\ell]H\) gives a nonzero rational square progression \(m-D,m,m+D\) with \(m>D\). Repeat the row at \(S=0\), choosing its three root signs so that its ordinate is \(y_0\). At the resulting rational point all three \(P_i=P\) and \(R=[2\sum_i a_i]H\) gives an explicit lift on \(E_6\), or its central-root rescaling on \(E_d\).

Allow \(S=0\) temporarily but keep \(D\) and every cell nonzero. The root chart is smooth at the repeated point because the derivatives in its root variables are nonzero over \(\mathbb Q_p\). The division map remains étale there in characteristic zero, including if \(p=\ell\). The implicit function theorem over each \(\mathbb Q_p\) gives a neighbourhood of the repeated base parameters with local lifts. A sufficiently small nonzero \(S\) gives nine pairwise distinct cells. One can choose \(S\) rational with the desired \(p\)-adic valuation and real size \(0<S<\min\{D/3,m-D\}\). The centre and original step can stay fixed. In the two and three charts first scale the progression to coprime integer roots. Such a progression has roots prime to six and step divisible by 24, by the square-residue progression argument. Small perturbations preserve these conditions on the ratios in the central-root chart. Over \(\mathbb R\) choose a small positive \(S\), and choose positive square roots. The map \([\ell]\) on the real elliptic curve is surjective for odd \(\ell\), as it is surjective on the connected circle and invertible on the group of components.

For a quantitative local witness let \(g_j^2=m+jD\) be the three rational squares at the repeated row. Choose \(S\) with
\[
 v_p(S)=N=4+2\max_{j}\{0,|v_p(g_j)|,|v_p(m)|,|v_p(y_0)|\}.
\]
For \(i=\pm1\), the \(p\)-adic square roots of \(1+iS/g_j^2\) near one exist by Hensel and differ from one to order \(N-2v_p(g_j)-v_p(2)\ge3\). Hence \(v_p(y_i+y_0)=v_p(2y_0)\). The secant formula at \(P_i-P\) has slope \((y_i+y_0)/(iS)\). The squared and cubed slope terms dominate, giving formal parameter of depth \(r=N-v_p(2y_0)\ge3\). Thus every \(\sum a_i(P_i-P)\) is a formal point of depth at least three. When \(p\ne\ell\), \([\ell]\) is invertible on the formal group. When \(p=\ell\), its series is \(p z+O(z^2)\) with integral coefficients. Dividing by \(p\) and solving by contraction on \(p^2\mathbb Z_p\) shows that its image contains all formal points of depth at least three. Add the resulting division point to the rational \(R\) of the repeated row. This is an independent secant and formal-group construction of the local points, using the same rational base. For any finite collection of odd division tests for the same axis the construction can also use \(P=[2M]H\) with \(M\) a common multiple of the division levels.

**Refereed, limits of the smooth-reduction search.** The independent search restricted to unit-cell boards with good \(D\)-axis reduction found no smooth residue point for the three single-support classes at \(\ell=3\) and \(p=11,23\), and for thirteen classes at each of \(p=13,17,19,29\) for \(\ell=5\). The independent local lifts in those 58 cases use \(p\mid D\) on the scaled integral chart. The formal-group construction works there. [Referee's independent local replay](../../reviews/squares-covers/REVIEW.md#2-2-local-points-at-every-place)

**Exact arithmetic and independent cross-check.** The Python replay constructs each rational progression and verifies the depth inequalities at all 25 primes through 97. It compares all projective directions with a direct orbit enumeration, and the mod-three support filter with direct sums over all cusp signs. PARI independently computes the rational progressions by its elliptic group routines. The proof applies at every prime and in particular does not convert an empty good-reduction search into a local obstruction. The three single-support directions, while inadmissible for exact relations modulo three, can also have local points on the division covers. The cusp argument for exact relations does not require the auxiliary division point to reduce to a nonzero smooth point on the unscaled model. [Python exact valuation and direction replay](local_witness.py) · [Independent PARI replay](local_witness.gp)

## 3. Compact surface, irregularity and fibrations

### Geometric model after adjoining the twist root

**Proved here.** On \(X'\) use the nine roots \(h_{ij}=z_{ij}/\delta\). For one row write its three roots \((g_-,g_0,g_+)\). They have squares \(X-1,X,X+1\) and independent sign choices. The projective smooth curve of these root triples has degree eight over the \(X\)-line, with inertia two at each of \(-1,0,1,\infty\), so it has genus one. There is a specific \(\mathbb Q\)-isomorphism to \(E\):
\[
 H_i=\big((g_-+g_0)(g_0+g_+),\ (g_-+g_0)(g_0+g_+)(g_-+g_+)\big).
\]
Its double is \((g_0^2,g_-g_0g_+)\) by the tangent formula. Since the composite of this map with \([2]\) and the abscissa map has degree eight, the map to \(E\) has degree one. Simultaneously negating the roots of a row negates \(H_i\). Thus \(X'\) is an open of the progression divisor in \(A=E^3\), with
\[
 f_-(H_-)-2 f_0(H_0)+f_+(H_+)=0,\qquad f_i(H_i)=x([2]H_i).
\]
On the finite chart we recover the normalized centre and opposite step from the three abscissae and all roots from the three \(H_i\). Returning to the central chart requires division by its normalized centre root. This gives the prescribed function fields in both directions.

The twist-trivialized division cover is the dense open of the pullback of this divisor to
\[
 A_{\ell,a}=\{(H_-,H_0,H_+,R')\in E^4:\ [\ell]R'=2\sum_i[a_i]H_i\}.
\]
Choose a projective representative with some entry one, so an integral lift can be chosen primitive. An integral unimodular change of the three \(H_i\) puts the linear combination in the first factor. Since \(\gcd(2,\ell)=1\), \([\ell]R'=[2]H_1'\) identifies that pair with \((H_1',R')=([\ell]W,[2]W)\). Thus \(A_{\ell,a}\simeq E^3\) over \(\mathbb Q\), and its projection \(\pi\) to \(A\) is an étale isogeny with kernel \(E[\ell]\). The original division cover descends by simultaneous negation of the four normalized points.

### Resolution and cohomology

**Proved here, with polynomial checks of the local models.** On \(A\) let \(D_i\) be the pullback of the reduced pole divisor \(E[2]\) from the \(i\)-th factor, and use the same notation on \(A_{\ell,a}\) for its pullback. The progression equation cleared of its poles is a divisor of class
\[
 L=\mathcal O(2D_-+2D_0+2D_+).
\]
There are no polar components because where exactly one abscissa has a pole, its term has nonzero leading numerator and the other two denominators are units. Along a general point of \(D_i\cap D_j\) the multiplicity is two. At \(D_-\cap D_0\cap D_+\) it is four. Local parameters at poles can be chosen over the completed geometric local ring so that the abscissae are exactly inverse squares. Thus the local equations are, with \((u,v)\) the two polar parameters,
\[
 w_i v^2+w_j u^2+u^2v^2 w_k f_k=0
 \quad\text{or}\quad
 y^2z^2-2x^2z^2+x^2y^2=0 ,
\]
where the weights are \(1,-2,1\). The plane quartic in the second equation has exactly the three coordinate nodes. Blow up the triple points first. The three pairwise polar curves have disjoint strict transforms, and blowing these curves up separates the two transverse branches in each local node. In the three-pole charts this is the same operation on the three nodes of the exceptional plane quartic, times the radial parameter. Away from the boundary the only possible singularities have all three abscissa derivatives zero. The finite branch values of \(x([2]H_i)\) are \(-1,0,1\), with simple index two. At a critical progression the local equation is a nondegenerate quadratic in three variables. Hence any remaining singularities are ordinary double points, whose resolutions preserve irregularity. The polynomial replay proves the quartic singularity test in all three homogeneous charts and checks the pair-pole transforms. [Local resolution replay](polar_resolution.py)

Write \(B\) for the smooth threefold after the point and curve blowups of \(A_{\ell,a}\), \(b:B\to A_{\ell,a}\) for its map, and \(Z\) for the strict transform of the progression surface. At the point blowups the ambient canonical coefficient is two and the divisor multiplicity four. At the curve blowups they are one and two. Therefore
\[
 \mathcal O_B(K_B+Z)=b^*L\otimes\mathcal O_B(-2E_{\rm pt}-E_{\rm curv}),
\]
where \(E_{\rm pt}\) denotes the total transforms of the point exceptional divisors and \(E_{\rm curv}\) the sum of the curve exceptional divisors.

Here is the pushforward calculation. Put \(I=I_{\cup_{i<j}(D_i\cap D_j)}\) on \(A_{\ell,a}\), with its reduced scheme structure. The curve blowup pushes \(\mathcal O(-E_{\rm curv})\) to the ideal of the disjoint strict transforms, with no higher direct images. On the point blowup, use the ideal sequence of these strict transforms tensored by \(\mathcal O(-2E_{\rm pt})\). The middle term pushes to the square of the triple-point ideal, with no higher direct images. Each curve term pushes to its smooth original curve with order-two vanishing at its triple points, again with no higher direct images. The restriction map onto the sum of those curve terms is surjective. At a triple point, the restrictions of the ambient square of the maximal ideal to the three transverse coordinate axes can be prescribed independently using pure powers of the three coordinates. Its kernel is the ideal of the three axes, generated by the pairwise products of the three local parameters. This ideal already imposes order at least two at the point. It follows that
\[
 b_*\mathcal O_B(K_B+Z)=L\otimes I,\qquad R^j b_*\mathcal O_B(K_B+Z)=0\quad(j>0).
\]
The same calculation holds after tensoring by a line bundle from \(A_{\ell,a}\).

Let \(D_{\mathrm{tot}}=\sum_iD_i\). The ideal of the union has the exact resolution
\[
 0\longrightarrow
 \mathcal O(-D_{\mathrm{tot}})^{\oplus2}\longrightarrow
 \bigoplus_{i<j}\mathcal O(-D_i-D_j)\longrightarrow I\longrightarrow0.
\]
Locally this is the resolution of the ideal of coordinate-pair products, or its restriction where some polar parameters are units. The differential uses the two relations obtained by multiplying each pair product by the missing coordinate and comparing with the product of all three. After tensoring by \(L\), the two terms before \(LI\) are sums of ample bundles. Indeed all three individual factor degrees are positive on \(E^3\) and remain ample after finite pullback. Kodaira vanishing, also after a twist by \(\xi\in\operatorname{Pic}^0(A_{\ell,a})\), gives
\[
 H^i(B,\mathcal O_B(K_B+Z)\otimes b^*\xi)=0\qquad (i>0).
\]
By Serre duality and the sequence of the divisor \(Z\), restriction induces
\[
 H^0(Z,\mathcal O_Z)=\overline{\mathbb Q},
 \qquad
 H^1(B,\mathcal O_B)\ \xrightarrow{\sim}\ H^1(Z,\mathcal O_Z)
\]
over geometric constants. In particular the strict transform, whose only singularities are normal double points, is connected and geometrically integral. This also supplies connectedness of the odd division covers after the twist is trivialized. Resolving the double points gives a surface of irregularity three. The induced Albanese homomorphism to \(A_{\ell,a}\) is an isogeny. It is an isomorphism: for nontrivial \(\xi\in\operatorname{Pic}^0(A_{\ell,a})\), \(H^0(B,b^*\xi)=0\), and \(H^1(B,b^*\xi(-Z))=0\) by the same duality and vanishing. Hence \(H^0(Z,b^*\xi|_Z)=0\), and such a line bundle cannot become trivial on \(Z\) or its resolution. This kills the kernel of the dual isogeny.

All centres are preserved by negation. On the \(H^1\) just identified, it acts as negation on \(H^1(A_{\ell,a},\mathcal O)\). Therefore every smooth projective model of \(Y_{\ell,a}\) has \(q=0\) and trivial Albanese. One can see this either from invariant cohomology of the finite quotient and rational quotient singularities, or by pulling back differential forms from a resolution of the quotient and taking invariants. A nonconstant map from \(Y_{\ell,a}\) to a curve of genus at least one would induce a nonzero regular one-form after resolving the map, which is impossible. The argument includes maps after arbitrary extension of the constant field in characteristic zero.

### Geometric genus of the surfaces

**Proved here, by the same cohomology calculation.** The geometric genus before descent is \(256\ell^2+2\), and after descent it is \(128\ell^2-17\). For the first number use the ideal resolution. Each of the three middle bundles after tensoring by \(L\) has factor degrees \(4,4,8\), giving \(128\ell^2\) sections on the isogeny pullback by Riemann–Roch on the abelian threefold. The two left bundles have factor degrees \(4,4,4\), giving \(64\ell^2\) each. Thus \(h^0(B,K_B+Z)=256\ell^2\). Adjunction and the preceding vanishing sequence subtract \(h^0(B,K_B)=1\) and add \(h^1(B,K_B)=3\).

For descent compute the trace of negation. On \(\mathcal O_E(E[2])\) the trace on sections is \(-2\), because the only even meromorphic functions with at most simple poles at the fixed points are constants, and the dimension is four. On \(\mathcal O_E(2E[2])\) the trace is \(2\). The even sections descend to the quotient line with at most simple poles at four points, giving dimension five out of eight. Thus the trace on \(LI\) for the identity isogeny is \(3(-2)^2(2)-2(-2)^3=40\). For an odd isogeny the added torsion-character spaces are interchanged in pairs under negation, so add zero to the trace. The ambient volume form contributes a factor of minus one to the trace on \(K_B+Z\). In adjunction the trace on \(H^0(K_B)\) is \(-1\) and that on \(H^1(K_B)\) is \(3\), giving total trace \(-36\) on the canonical sections of the resolved surface. Taking invariants gives \(128\ell^2-17\). At the identity isogeny this yields \(111\) for the nine-root surface, agreeing with the adjunction count \(\binom{11}{3}-6\cdot9\) on its six-quadric complete intersection. The root model has only ordinary double points: at a plane point at most three of the nine cell lines meet, and precisely three simple square roots of linear forms on the plane give the local quadratic equation. In particular its canonical bundle is big, and so is the canonical bundle of a smooth projective model of each cover by generically finite pullback. [Complete-intersection model](../REPORT.md#1-marks-and-their-ambient-surface)

### Inherited fibrations

**Proved here.** On the trivialization the three projections to \(H_i\in E\) supply elliptic bases. The constant elliptic curve has rank zero over \(\mathbb Q\) by Fermat's area-one theorem. It also has rank zero over \(\mathbb Q(i)\), since the quadratic twist by \(-1\) has the same equation. This rank computation does not restrict the original rational boards to finitely many fibres. The projections are available after adjoining the *moving* twist root. After descent the corresponding base is \(E/\{\pm1\}\simeq\mathbb P^1\). [Congruent-number dictionary](https://arxiv.org/abs/1009.0872)

For a general fixed \(H_i\), the two moving rows give six square roots of distinct linear forms over the remaining step-ratio line. The cover has degree \(64\), ramified at six finite places and at infinity, with inertia two. Its genus is \(49\). If at least one moving coefficient \(a_j\) is nonzero, restriction of the odd cover is geometrically connected. The varying \(P_j\) generates the elliptic function field with index a power of two in this multiquadratic fibre. Dividing \(P_j\) by \(\ell\) has full Kummer image by coprimality. Flipping one root in its row changes \(P_j\) to \(-P_j\), leaving the other mark and the fixed row intact. The Kummer images of the original and flipped words are equal under this field automorphism, and their difference is the class of \(2a_jP_j\). Hence the original word has full image. The compact fibre cover is étale by the ambient isogeny, so its genus is \(1+48\ell^2\). The descended fibration over \(x(H_i)\) has this same geometric generic fibre. If the word is supported only on the fixed row, choose it to be \(e_i\), use \(H_i=[\ell]W,\ R'=[2]W\), and take the Stein base on descent to be the \(x(W)\)-line. The geometric generic fibre has genus \(49\). The distinguished board abscissa \(x([2]H_i)\) factors through \(x(H_i)\), so in using it as a base one must also account for the degree-four map induced by \([2]\) on the quotient line. Other fibrations inherited from the projective board have Stein bases of genus zero whenever there is a fibration on the division cover, by \(q=0\).

## 4. Scope of the obstruction

**Proved here.** No admissible congruence class at three, five or seven is discarded by local solubility of these covers, even with arbitrarily large finite-prime bounds. For each cover, irregularity zero rules out direct maps to curves of positive genus, including rank-zero elliptic bases. The existence of a division point certifies divisibility and does not by itself certify an integral relation. The local witnesses may be combined with integral lifts at all sufficiently large primes by applying Lang–Weil to a smooth geometrically integral model of the open cover. The resulting adelic points leave global rational occupation undecided.

**Open.** The \((2,3)\) sector remains open. Any further application of these covers would need a global restriction on their physical rational points, or an arithmetic condition coupling division data to a fixed integral relation beyond divisibility at a given modulus. Fibrations over the projective line with orbifold base of general type, étale covers of positive irregularity, Brauer–Manin tests and simultaneous division covers on the other axis remain open here. The projective Albanese calculation concerns the full surface, so it is consistent with the earlier positive-genus curves appearing as subvarieties rather than bases.

The arithmetic and polynomial replays are:

    python3 local_witness.py
    gp -q local_witness.gp
    python3 polar_resolution.py

The third command uses SymPy. The two exact arithmetic implementations independently agree on \(x([2\ell]H)\) for \(\ell=3,5,7\). The checked replays took 0.080 seconds and about 12 MiB for Python arithmetic, 0.053 seconds and about 13 MiB for PARI, and 1.925 seconds with under 70 MiB for the polar checks. No surface normalization or large database search is needed. Candidate Lean pieces are the duplication square identity, the direct direction enumerations, and the coordinate-node and polar-ideal identities. The birational resolution, coherent cohomology and specialization arguments are written proofs.
