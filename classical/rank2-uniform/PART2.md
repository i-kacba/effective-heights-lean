# Isogeny pairings and rectangle words at marked rank two

**Written proofs and exact calculations, refereed.** At a good prime \(p\ge11\), when the four corners reduce to the same point with unit abscissa and ordinate, the formal depth of their alternating rectangle word is exactly the **sum of the two incident axial depths**. At marked rank two this gives a fixed-coefficient divisibility test for unequal incident depths. An explicit local family shows that the individual depths of the nine marks and their degree-three images leave the finite pairing contrasts unbounded at a single place. A separate exact rational family passes the stated Gram, metric and scalar word tests with unbounded \(q/\mu\) on both axes. It fails the shared-place determinant test. Uniform exclusion of physical rank two remains open.

## 1. The finite pairing and its missing term

**Refereed elsewhere, conventions.** Use the raw curve \(y^2=x^3+B\), \(B=16D\), with cell marks \(Z_a\), and normalize to \(y^2=x^3+1\) over the radical field. Use \(t=x^3\), \(f=(y+1)/(y-1)\) on that normalized model and \(f=(y+K)/(y-K)\), \(K^2=B\), on the raw model. Write \(\lambda=1-\omega\). At good normalized places use \(v(p)=1\) and depths in valuation units until multiplying by \(\log p\). The canonical height is half the abscissa height asymptotically. At \(p=2,3\) the exact \(\Xi_v\) corrections of the specification apply to the abscissa invariant of each word. [Refereed height and pairing formulas](../../reviews/sameaxis/REVIEW.md) · [Gram specification](../gram-spec/SPEC.md) · [Combined-depth identity, written proof](REPORT.md#4-a-combined-local-depth-from-the-two-axes)

**Proved here.** When all the arguments are finite and outside \(\ker\lambda\), set \(R_\pm=P\pm Q\). The local summand of \(\langle P,Q\rangle\) in the symmetric polarization at each \(p\ge5\), divided by \(\log p\), is
\[
 B_e(P,Q)=\frac{e(R_+)-e(R_-)}4,\qquad
 B_{e_\lambda}(P,Q)=B_e(P,Q)
       +\frac{|v(f(R_+))|-|v(f(R_-))|}{12}.
 \tag{1}
\]
Here \(B_{e_\lambda}\) is the summand of the pairing of \(\lambda P,\lambda Q\), before dividing by the isogeny degree. The identities follow by polarizing \(\widehat h\) and its pullback, using \(e_\lambda=e+|v(f)|/3\). At the other places use \(t(\lambda R)=-(t+4)^3/(27t^2)\) in the same height formula. For the sideways polarization of the specification put \(R_\zeta=P-[\zeta]Q\) for \(\zeta=1,\omega,\omega^2\). The ordinary summand is \((e(R_\omega)+e(R_{\omega^2})-2e(R_1))/6\). Its change across the isogeny is the same linear combination of the \(|v(f(R_\zeta))|\) with denominator 18. Conjugate places are weighted as in the specification. These are two decompositions of the canonical pairing and need not agree at one place. A torsion word still has canonical height zero. When an argument is \(O\) or maps to \(O\), use the global height identity with its zero entry instead of assigning the identity an infinite summand.

**Proved here, parallel differences.** For a fixed gap between columns \(j,l\), write \(D_i=Z_{ij}-Z_{il}\), \(\eta=F_{C_l}/F_{C_j}\) and \(\beta_i=(b_i+K)/(b_i-K)\), where \(b_i\) is the ordinate intercept of the difference chord. The stated chord identity \(f(D_i)\beta_i^3=\eta\) and \(t=4f/(f-1)^2\) give, at \(p\ge5\),
\[
 e_\lambda(D_i)
 =\frac{[v(\eta-\beta_i^3)-3v(\beta_i)]^+
                +|v(\eta)-3v(\beta_i)|}{3}.
 \tag{2}
\]
The formula applies away from the flex and identity cases, with finite nonzero Cayley factors. In particular the valuation of the distance of \(\eta\) from each cube \(\beta_i^3\) enters. Even giving \(\eta\) itself does not give the intercept of any of the three chords. [Chord and inverse formulas, written proof in Programme B](../../barrier/programme-b/PART6.md#5-an-exact-cross-axis-exclusion)

**Proved here, comparison with squares.** For squares the prime-by-prime identity gives the absolute twice-pairing on one axis as the common pole depth of three marks on the other axis. It yields two reciprocal inequalities by applying a singular Gram test to each lattice. In (1) the depths are on words. The exact global second Gram is \(3C\) by isogeny functoriality. If \(W\) is the rank-two lattice matrix, the seven rational relations are \(\ker_{\mathbb Q}W\) for both Grams. The exact point kernel can enlarge by the isogeny kernel, which is torsion. Inserting a free-kernel vector in the global polarization therefore gives the same scalar equality on both sides. The refereed mixed Heron identity recovers the good-place axial bonus from its own gap mark and the two cell depths, but does not give a pole depth common to three opposite lattice marks. A usable relation estimate needs further information on the depths of words. [Squares reciprocal estimates](../../squares/THEOREM.md#2-proof) · [Mixed Heron depth and its scope](../gram-cone/PART4.md#1-one-mixed-depth-for-three-cell-pairings) · [Refereed determinant method for the cubes](../../reviews/gram-cone/REVIEW.md)

**Proved here, exact cross-axis depth on a coherent rectangle.** Let \(p\ge11\). On the normalized good model suppose the four rectangle marks \(P_{00},P_{01},P_{10},P_{11}\) all reduce to one point with abscissa a unit. Put
\[
 A=P_{01}-P_{00},\quad C=P_{10}-P_{00},\quad
 V=P_{00}-P_{01}-P_{10}+P_{11}.
\]
If \(A,C\ne O\), then \(e(V)\ge e(A)+e(C)\), with **equality when the common ordinate is a unit**. On a physical board the ordinary differences are nonzero and \(V\ne O\) by the referee's (12a). The inequality also works after choosing a fixed CM rotation for each corner at the place to align their reductions, since \(f\) is invariant under rotation. In that case use the rotated words and regard \(O\) as belonging to every filtration subgroup. [Refereed exact Cayley product](../../reviews/programme-b/REVIEW-PART6.md)

For the proof put \(P_0=P_{00}\), and use \(z(P)=f(P)/f(P_0)-1\) on the common residue disk. Both factors \(y\pm1\) are units. The derivative of \(\log f\) with respect to the translated elliptic logarithm is \(-6/x\), a unit. Thus \(z\) is an integral coordinate and \(v(z(P))\) is the depth of \(P-P_0\). The four \(z\)-coordinates are \(0,u,v,u+v+uv\) by the rectangle Cayley identity. Write \(\mathcal L(z)=\ell(P-P_0)\), and let \(a=v_p(u), b=v_p(v)\) with \(v_p(p)=1\). If \(\mathcal L(z)=L_1z+L_2z^2+\cdots\), then
\[
 \ell(V)=\mathcal L(u+v+uv)-\mathcal L(u)-\mathcal L(v)
       \equiv (L_1+2L_2)uv \pmod{\text{depth }>a+b}.
\]
Indeed \(\mathcal L'(z)\) is integral, so a degree-\(j\) term has coefficient of valuation at least \(-v_p(j)\). Its mixed contribution for \(j\ge3\) has depth at least \(a+b+(j-2)\min(a,b)-v_p(j)>a+b\). Here \(\min(a,b)\ge1/6\) in the normalizing extension of the physical twists and \(p\ge11\). To find the coefficient, differentiate with respect to \(\log(1+z)\). The first derivative of \(\mathcal L\) is \(-x/6\), and \(dx/d\mathcal L=2y\), so the second derivative at \(P_0\) is \(x(P_0)y(P_0)/18=L_1+2L_2\). This proves the claimed depth and the unit condition for equality. In the unit-ordinate case the common reduction is not two-torsion, so the two incident symmetric pairing terms in (1) are \(-a/4,-b/4\). Thus the depth of \(V\) equals four times the sum of their absolute values. The same relation holds on the degree-three image if the double of the common reduction is outside the isogeny kernel.

**Proved here, rank-two cost for unequal coherent depths.** For an ordinary rectangle, the heights of \(A,C,V\) are at most \(4h,4h,16h\). At marked rank two they admit one exact integral relation \(m_AA+m_CC+m_VV=O\) with coefficients of absolute value \(<28h/\mu\). This follows from planar Hermite, the pair minors of the three free vectors, and the rational torsion exponent at most 3. If all three are along one free direction, use the relation between the two shortest words on that direction. At primes of this coherent type with \(0<a<b\), the logarithm gives \(v_p(m_A)\ge b-a\) when \(m_A\ne0\). If \(m_A=0\), then \(m_C\ne0\) and \(v_p(m_C)\ge a\). The same inequalities hold after interchanging \(A,C\) when \(b<a\). Each branch sums against the same fixed coefficient at all of its primes. This is an exact cross-axis depth test on a rectangle, with no second independent Gram. Equal-depth coherent records and records without coherent reductions are outside the unequal-depth conclusion.

## 2. A local family and its rank-two cost

**Proved here, local obstruction.** Let \(p\ge11\), \(z=p^n\) for any \(n\ge1\), and put \(M_{ij}=1+z(a_i+b_j)\), \(a_i=3i,\ b_j=j\) for \(0\le i,j\le2\). These are positive distinct integers, and each has a unique cube root in \(\mathbb Q_p\) congruent to 1. Use these roots in the grid formula and use \(P_i=1+za_i,\ Q_j=-zb_j\). The raw curve has good reduction with \(B\equiv-48\bmod p\) and all nine reductions equal \(R=(4,-4)\). Both \(R\) and \(2R\) are finite and have nonzero abscissa. On \(y^2=x^3-48\) their characteristic-zero lifts are \(R\) and \(2R=(28,148)\). The kernel of \(\lambda\) consists of the origin and the two flexes of abscissa zero. Thus all nine ordinary depths, combined depths and individual Cayley valuations are zero. No pair of cells are opposites.

For any same-axis pair \(P,Q\), the ordinate difference has valuation \(n\) by the exact axis identity, since its third cube and the corresponding unscaled label gap are units after removing \(z\) from the gap. The ordinate is a local coordinate at \(R\), since \(3x(R)^2\) is a unit. Translation to the origin and the formal logarithm identify the depth of \(P-Q\) with \(n\). Both \((P+Q)\) and \(\lambda(P+Q)\) have depth zero by the reduction of \(2R\). The isogeny preserves the depth of \(P-Q\). Also \(P-[\omega]Q\) and \(P-[\omega^2]Q\) have depth zero, since neither rotation fixes \(R\). Therefore the two symmetric contrasts are \(-n/4\). The ordinary sideways contrast is \(-n/3\). In particular there is no bound for these contrasts as a function of even all eighteen individual ordinary and combined depths, the label differences in valuation, and the reductions of the marks. All of these data stay fixed as \(n\) varies. [Refereed ordinate identity](../../reviews/sameaxis/REVIEW.md)

**Proved here, exact second and third orders.** Write \(s=a_i+b_j\), \(A=\sum_i a_i\), \(J=\sum_j b_j\), and \(y_{ij}=-4+zY_1(a_i,b_j)+z^2Y_2(a_i,b_j)\). The raw mark formula gives
\[
 Y_1=-8s,\qquad
 Y_2=4(2a_i^2+2b_j^2-2a_i b_j-2Aa_i-2Jb_j+e_2(a)+e_2(b)).
\]
On each curve integrate \(dy/(3x(y)^2)\) from \(y=-4\) on the branch near \(R\). The abscissa at \(y=-4\) is the unit cube root near 4 of \(16-B(z)\). Differences of these integrals are the formal logarithms of the corresponding differences of marks. For the coefficients of degree two in \(a,b\) at order \(z^2\), and degree three at order \(z^3\), \(B(z)\) can be replaced by \(B(0)\). Indeed the change multiplies terms by \(z\) at least once, lowering the available degree in \(a,b\) with \(A,J,B(z)\) fixed across cells. At \(z=0\) the first three derivatives of the integral with respect to the ordinate are \(1/48,1/576,-1/13824\). Consequently the mixed coefficient of \(a b\) at order \(z^2\) is
\[
 -8/48+64/576=-1/18.
\]
The product \(Y_1Y_2\) has no mixed homogeneous cubic term, since \((a+b)(a^2+b^2-ab)=a^3+b^3\). The cubic term of the integral at order \(z^3\) therefore has coefficients \(1/54\) at \(a^2b\) and \(ab^2\). All degree-four and higher Taylor terms are divisible by \(p^{4n}\) after evaluation: the integrand is an integral series, and integration only loses \(v_p(k)\) on degree \(k\), with \(kn-v_p(k)\ge4n\) for \(k\ge4\) at \(p\ge11\).

For each oriented rectangle, its alternating word \(V_{ik;jl}=Z_{ij}-Z_{il}-Z_{kj}+Z_{kl}\) thus has depth exactly \(2n\), since its leading log is \(-z^2(a_i-a_k)(b_j-b_l)/18\). All these words are nonzero. For
\[
 U=Z_{00}-Z_{01},\qquad V=V_{01;01},\qquad
 T=V_{01;01}-V_{12;01}
\]
the three depths are \(n,2n,3n\). In the third case the row coefficients are \(1,-2,1\), so the linear row part vanishes and the quadratic row difference is 18. The column difference is \(-1\), giving leading coefficient \(-1/3\). This verifies rectangle nonvanishing independently of pair uniqueness. The chord proof of uniqueness also holds for pairs reducing to \(R\) in this family: a chord through two such points reduces to the tangent by the unit-denominator identity \(m=(x_1^2+x_1x_2+x_2^2)/(y_1+y_2)\). Its third intersection reduces to \(-2R\), so its ordinate intercept avoids \(\pm K\bmod p\) by the chord product. The ratio of intercept factors of two such chords is 1 modulo the maximal ideal. With identical Cayley products and equal group sums, the cube of that ratio is 1, hence the ratio is 1. The chord then recovers the unordered pair. This local assertion uses only the pairs with distinct abscissae, including the diagonals of this grid: from the expression for \(Y_1\) all nine ordinates are distinct and congruent to a unit, so two equal abscissae would force equal ordinates. [Exact arithmetic check of the coefficient calculations](part2_check.py)

**Proved here, one relation for all coalescing primes.** For a physical board let \(p\ge11\) range over primes with, in a fixed labeling,
\[
 M_{ij}\equiv 1+p^{n_p}(3i+j)\pmod{p^{3n_p+1}},\qquad
 c_{ij}\equiv1\pmod p,\qquad n_p\ge1.
\]
The three depth tests persist in these congruence neighborhoods. In the ordinate integral above the input \(B,y\) changes by multiples of \(p^{3n_p+1}\), which preserves the terms determining all three orders. Any nonzero relation \([m_1]U+[m_2]V+[m_3]T=O\) forces \(p^{n_p}\) to divide the first nonzero among \(m_1,m_2\), by the formal logarithm. If both were zero, \(T\) would have finite order, impossible at its positive isometric depth. At marked rank two there is a relation with every \(|m_i|<112 h/\mu\). The heights of \(U,V,T\) are bounded by \(4h,16h,64h\), so the product of the two largest norms is at most \(32h\). Planar Hermite and the rational torsion exponent at most 3 bound the relation by \(3\cdot32h/(\sqrt3\,\mu/2)\). If the words span one free direction, use the relation between the two shortest words on a primitive generator of their subgroup. The same coefficient serves every selected prime, giving
\[
                   \sum_p n_p\log p < \log(112 h/\mu).
\]
The displayed grids are only local. In fact if \(1+p^n=k^3\) over \(\mathbb Q\), then \(k\) is integral and \(p^n=(k-1)(k^2+k+1)\). The gcd divides 3, so \(k-1=1\), which gives \(p^n=7\). [Refereed lattice and rational torsion bounds](../../reviews/gram-cone/REVIEW-PARTS-2-3.md)

## 3. What rectangle nonvanishing adds to the rank-two model

**Refereed elsewhere.** Programme B (12a) gives \(V_{ik;jl}\ne O\) for physical positive distinct cubes. Both diagonal pairs have the same Cayley product by the row/column dictionary. The proof uses real pair uniqueness for a fixed nonzero group sum and Cayley product, and the off-axis ordinate formula handles the zero sum. In the rank-two model retain the lattice word \(W(e_{ij}-e_{il}-e_{kj}+e_{kl})\) and its one torsion tag. The floor for this word can never take the identity exception. Its free class may vanish with a nonzero torsion tag. [Rectangle and pair uniqueness referee](../../reviews/programme-b/REVIEW-PART6.md) · [No-opposites referee](../../reviews/programme-b/REVIEW-PART5.md)

**Proved here, test of the two earlier examples.** For the distinct rational unit vectors of Part 1 §2, the sum determines the unordered pair. It is the chord midpoint up to a factor of two, and none of these vectors are antipodal. Two diagonal pairs of a rectangle are disjoint, so (12a) holds in that torsion-free family. The hard word \(Z_5+Z_7-2Z_0\) still fails the individual floor (1) of Part 1. In the second three-colour example the first two rows agree componentwise in their free vectors. Their three differences are thus three tags in \(C_3\). Axis distinctness requires each to be nonzero, while (12a) requires them to be pairwise different. This is impossible. In \(C_2\) or trivial torsion there are even fewer choices. Thus the second example cannot be repaired just by changing its tags. [The two examples and the hard floor](REPORT.md#2-a-feasible-unbounded-family-in-the-gram-and-metric-system)

**Exact certificate with independent checker, a stronger scalar witness.** Use the form \(x^2-xy+y^2\) and in additive order take the following vectors divided by 100:
\[
\begin{pmatrix}
(100,0)&(68,69)&(-55,29)\\
(34,-29)&(84,58)&(7,95)\\
(83,54)&(43,104)&(23,-62)
\end{pmatrix}.
\]
The checker contains fifteen balanced six-label records with positive rational weights. Their absolute differences give \(d_{\rm cross}=h_c\) at each cell and the six axial distances. Use the paired negatives of the records to balance each individual label log. The checker verifies rank two, the pair and detour constraints, the opposite rectangle bound, distinctness, absence of opposites, (12a), and both diameter bounds. The pentagonal inequalities follow for each balanced \(\ell^1\) record. For a common gap of distance \(d\), use zero-cell-depth bonus records with mixed depth of total mass \(d\), assigning phase-1 mass \((d-2g)/3\) for each parallel pair with Gram entry \(g\). The checker gives eight positive weights per gap, indexed by which parallel pairs have ordinary phase. Their three marginals reconstruct the axial Gram entries in the free model with the aggregate parallel mixed-depth equations. The individual preferred-difference floors hold as well.

On the opposite pair \(a,b\) of each packet through \(c\), assign the singleton phase-1 mass \(m=(h_c+2C_{ab})/3\) and nonreal mass \(h_c-m\). This reconstructs every transversal entry. The checker tests \(H(Z_a+Z_b-2Z_c)\ge m\), \(H(Z_a+Z_b)\ge3m\), and the half-place nonreal floor \(H(Z_a+[\omega]Z_b)\ge3(h_c-m)/2\). For the two packets through \(c\), let their respective ordinary masses be \(m_1,m_2\). They can share ordinary phase on exactly \(o_c=(m_1+m_2-h_c)^+\) of their paired records. The remaining three intersections have nonnegative masses by construction. The checker verifies \(H(S+S')\ge3o_c\) and the stronger rectangle floor for \(S-S'\). The latter charges \(3o_c\) plus three times the paired ordinary overlap in each of the two named gap records. The allocation counts the singleton and different gap records as separate records, as allowed in this relaxation. [Rational data and checker](part2_model_check.py)

For abstract pair-product tests, take the label factors to be formal multiplicative variables with \(\prod F_{P_i}=\prod F_{Q_j}\) as their only relation. Equality of two pair products then identifies the two row multisets and the two column multisets. Their exponent difference has total zero separately on each axis, while the balance relation has total \(3\) and \(-3\). Thus distinct pairs with the same product are exactly opposite rectangle diagonals, already tested by (12a). This argument concerns formal pair-product tests on the labels. Evaluating the Cayley coordinate of an elliptic sum would require a compatible grid.

**Proved here, unbounded family in that relaxation.** Replace only \((1,0)\) by
\[
\left(\frac{1-2t-3t^2}{1+3t^2},\frac{-4t}{1+3t^2}\right),
\qquad t\in\mathbb Q,\quad 0<t\le10^{-8}.
\]
Its norm is still one. Its displacement has squared norm \(12t^2/(1+3t^2)\). The metric records are unchanged. Change each ordinary gap marginal by moving mass between its singleton phase pattern and the empty pattern. This preserves all double overlaps and gap totals. Each seed phase weight is at least \(10^{-4}\), and these transfers have magnitude less than \(100t\) even after summing at the empty pattern. Each Gram entry moves by at most \(8t\), and each scalar slack in the checker moves by less than \(1000t\), by the coefficients in the displayed inequalities and the total absolute coefficient at most four of any tested word. The seed has minimum slack \(1/5000\). The other eight rational vectors span \(\mathbb Q^2\), so a fixed integer multiple of \((1,0)\) lies in their lattice. The same multiple of the displacement is a nonzero lattice vector tending to zero. Consequently both \(q/\mu\) tend to infinity. The freely weighted system is homogeneous apart from absolute lower bounds, which are preserved by scaling the heights up.

**Exact obstruction to extending this allocation to common places.** At cell 00 the two opposite pairs are \((4,8)\) and \((5,7)\) in row-major order. The checker directly evaluates all nine Eisenstein determinants of their preferred sums and each is nonzero. Those four vectors stay fixed throughout the family. Thus every singleton phase assignment at this centre is in the independent branch of the joint determinant test. On physical boards at increasing heights such records can carry at most \(O(\log(2+h/\mu))=O(\log h)\) mass using the rational positive height floor for \(\mu\). The witness assigns them the whole cell height. This identifies a failed requirement of the indicated allocation in the common-place arithmetic model. [Refereed determinant test and Prior height floor](../../reviews/gram-cone/REVIEW.md)

**Proved here, the exact descent restriction.** Work in the field containing \(K\) and, for CM words, \(\omega\). The map \(\chi(P)=[f(P)]\) to the multiplicative group modulo cubes is a homomorphism, and \(\chi([\omega]P)=\chi(P)\). At the two flexes use the specialized classes \([4B]\), \([1/(4B)]\) at \(y=K,-K\), respectively. Indeed \(f=x^{-3}(y+K)^2=x^3/(y-K)^2\), and \(f(O)=1\). Away from the exceptional cases the homomorphism follows from the chord product. For an exceptional pair, translate the endpoints by generic formal parameters over a Laurent series field, apply that identity, then remove the powers of the parameter divisible by three and take the residue classes. The displayed expressions give exactly the specialized factors. This is the Cayley form of the usual degree-three Kummer map. [Prior descent conventions](../../reviews/prior-cubes-vectors/DIGEST.md)

In additive notation for this exponent-three group, \(\chi(V_{ik;jl})=0\). A preferred sum \(S=Z_a+[\zeta]Z_b\) in a transversal with centre \(c\) has \(\chi(S)=-\chi(Z_c)\), because each transversal Cayley product is one. If \(mS=nS'\) holds exactly for the two preferred sums, with \(m,n\in\mathbb Z[\omega]\), then \((m-n)\chi(Z_c)=0\), using the scalar action \(\omega\mapsto1\). If \(\chi(Z_c)\ne0\), this means \(m\equiv n\bmod(1-\omega)\). When the generated rational group is torsion-free and its descent image has dimension two over \(\mathbb F_3\), the descent kernel in the lattice is exactly \(3\Lambda\). Each rectangle word is then a nonzero element of \(3\Lambda\), with height at least \(9\mu\). This is a lower bound involving the lattice minimum. It gives no upper bound for \(q/\mu\).

**Proved here, a local refinement for dependent preferred sums.** Work at \(p\ge11\) on the normalized good model. Suppose the centre is a pole of depth \(e>0\), the first mark of a preferred pair has unit abscissa \(x_a\), and \(S=Z_a+[\zeta]Z_b\) is strictly formal. Integration of \(d\log f=-6\,dx/(2yx)\), or the expansion of \(f\) after translating \(-Z_a\), gives
\[
 f(Z_c)^{-1}-1=-6\ell(S)/x_a+O(\ell(S)^2).
 \tag{3}
\]
The linear term is a unit times the logarithm, so \(v(\ell(S))=3e\). For the expansion, both \(y_a\pm1\) are units, and the expansion in the formal parameter is integral. Replacing the parameter by the logarithm keeps the congruence modulo depth \(2v(\ell(S))\), since \(j\,v(\ell(S))-v_p(j)\ge2v(\ell(S))\) for \(j\ge2\) at the indicated place. The pole gives \(v(f(Z_c)-1)=3e\). The Cayley product applies also to the rotated second mark because its ordinate does not change.

If a second preferred sum \(S'\) at the same centre has the same unit-abscissa hypothesis and \(mS=nS'\) exactly, the two expansions imply
\[
                   v(m x_a-n x_{a'})\ge 3e. \tag{4}
\]
The logarithm intertwines the CM action with multiplication by the chosen local embedding of the Eisenstein integers. This makes (4) a test of the dependent branch even when the determinant of the two preferred sums is zero. It gives a contact with a specified ratio of two low abscissae, rather than a universal upper bound on the centre depth. For a common relation at several places the test uses the same \(m,n\), and the ratio of abscissae is the ratio of actual four-arm products before normalization. The ordinary equality \(S=S'\) is prohibited by (12a). Proportionalities with other coefficients remain to be controlled.

**Proved here, a rational dependent mass bound.** Fix the two ordinary preferred sums \(S,S'\) through \(c\), and select good normalized primes \(p\ge11\) where each is formal to depth at least \(3x_p>0\). Put \(m_0=\sum_p x_p\log p\). If the two free vectors are proportional and \(m_0>0\), lift the primitive direction of their generated subgroup by an integer Bézout combination \(U\) of the sums. Then \(S=[a]U,\ S'=[b]U\) for coprime nonzero integers \(a,b\). Indeed these equalities hold up to torsion, and the errors are at positive isometric depth at every selected place, so they vanish. The rational selected-floor inequality gives
\[
           3m_0 \le \frac{4h}{\max(a^2,b^2)}+0.677.
\]
If \(\chi(Z_c)\ne0\), then \(a\equiv b\bmod3\). Rectangle nonvanishing gives \(a\ne b\). In the same-sign case this forces \(\max(|a|,|b|)\ge4\), giving \(3m_0\le h/4+0.677\). In the opposite-sign case it forces \(\max(|a|,|b|)\ge2\), giving \(3m_0\le h+0.677\). The result charges only mass for the indicated ordinary pair and does not sum to a uniform height cap over all layer types. [Refereed selected-floor inequality](../../reviews/gram-cone/REVIEW.md)

## 4. Replay

Run the exact checks from the repository root.

~~~sh
nice -n 19 python3 -B classical/rank2-uniform/part2_check.py
nice -n 19 python3 -B classical/rank2-uniform/part2_model_check.py
~~~

## 5. Residual

**Refereed inputs and written deductions.** Let \(Q=h/\mu\) at marked rank exactly two. Each candidate uses one rank-two rational lattice with a common rank-seven relation kernel and fixed torsion offsets. Exact opposites and equal rectangle diagonal sums are forbidden. Rectangle words are nonzero and lie in the Cayley descent kernel. Proportional preferred sums must satisfy the descent congruence and the local abscissa congruence (4) where their hypotheses hold. These conditions concern actual points and common formal subgroups. The rational family in §3 passes the freely weighted Gram and metric tests, the nonvanishing conditions and the stated scalar floors with unbounded \(Q\); its assigned singleton records fail the joint determinant test. [Pair-uniqueness referee](../../reviews/programme-b/REVIEW-PART6.md) · [Common-kernel model and word floors](../gram-cone/PART2.md#1-the-arithmetic-model)

**Written global residual.** The individual isogeny depths cannot bound the pairing summand at a single place. Their common mass \(F_\lambda\) gives \(3\mu\ge F_\lambda-.677\). For the ordinary coherent rectangles at \(p\ge11\), the depth of the alternating word is at least the sum of its incident axial depths. The coefficient-gap budget of Part 3 leaves ties between present lowest-depth terms and records with no unit-abscissa coherent rectangle. The refereed whole-pole-transversal norm budget of Programme B VII pays singleton and suitable disjoint-collision records, subject to its depth thresholds. It leaves refinements of \(22,23,32,22+11\) without an eligible whole pole packet. A coherent \(22\) refinement can gain rectangle credit, while a separated \(22\) record may miss both tests. Without enough combined credit the ratio test leaves \(\mathcal R_\delta^*\): less than half of \(S\) paid, nonextreme real sector, \(S>1800T\) and small class \(L<\delta\log z\). A large \(F_\lambda\) or other independent sector exclusions may still apply to this set. [Isogeny referee](../../reviews/rank2-uniform/REVIEW.md) · [Global budgets and residual](PART3.md#2-comparison-with-the-programme-b-residual) · [Programme B norm test and separated branch](../../barrier/programme-b/PART7.md) · [Programme B VII referee](../../reviews/programme-b/REVIEW-PART7.md)

**Arithmetic scope.** The independent-crossing determinant charge and the two refereed pure singleton exclusions leave unequal norms with phase endpoints or parallel opposite pairs, and allow nonsingleton layers. In the bounded determinant problem the refereed torsion-free range reaches \(\Delta=3\) for arbitrary words and \(\Delta=5\) when the packet words have sup-norm at most two. The unrefereed full-word Coupled Packets V sieve reaches \(\Delta=6\), including the named record excluded over \(\mathbb Q_5\) by its first exact packet word. The latter proof does not cover every determinant-six label or any omitted torsion targets. No family has been shown to pass the entire arithmetic system as physical boards. Uniform exclusion would require controlling the unpaid shared-place records or excluding the physical fibres of their remaining relation lattices. [Singleton exclusions referee](../../reviews/rank2-uniform/REVIEW.md) · [Determinant scope](../coupled-packets/PART5.md) · [Five-adic certificate](PART3.md#3-exclusion-of-the-named-determinant-six-array)
