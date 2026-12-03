# Global depth charges and the determinant-six residual

**Proved here, with exact finite checks.** The labelled torsion-free determinant-six survivor from Coupled Packets V is excluded over \(\mathbb Q_5\), uniformly in the sextic twist. Its first packet contains \(6V\) and an outer pair with sum \(-4V\). In every nonzero surviving reduction, \(2V\) is formal and the first outer point is finite nonflex. The Cayley identity then requires the depth of \(-4V\) to be three times the depth of \(6V\), although both depths are equal and positive. Separately, the coherent rectangle charges and the Fermat norm charges combine by an lcm. They bound the height ratio on a verifiable sector and give credit on an explicit \(22\) refinement previously unpaid. Uniform exclusion of all marked rank two remains open here.

## 1. Global bounds from fixed relations

Write \(h=\max_i\widehat h(Z_i)\), \(\mu\) for the lattice minimum in the generated group modulo torsion, \(Q=h/\mu\) and \(\gamma=2/\sqrt3\). All depth valuations have \(v_p(p)=1\) and are multiplied by \(\log p\) in height sums. Planar Hermite and Hadamard bound a minor of free vectors of heights \(\le c_1^2 h,c_2^2 h\) by \(c_1c_2\gamma Q\), also for Eisenstein coordinates with the Hermitian pairing. This uses the refereed lattice normalization. The absolute floor \(\mu>.074\) used in numerical ratio cutoffs is **Prior**, as audited in the cited report. [Determinant and height floor audit](../../reviews/gram-cone/REVIEW-PARTS-2-3.md)

**Proved here, coherent rectangles.** For each of the nine additive rectangles fix its first corner. Denote the incident differences by \(A,C\) and the alternating rectangle word by \(V\). A prime is eligible at \(p\ge11\) if the four marks on the normalized good model reduce to the same point of unit abscissa. Then \(a=e_p(A)>0,\ b=e_p(C)>0\) and \(c=e_p(V)\ge a+b\), with equality if the common ordinate is a unit. The nonzero \(V\) follows from the real pair-uniqueness theorem (12a). The isometric formal logarithm on this disk kills no nonzero torsion. [Rectangle Taylor calculation](PART2.md#1-the-finite-pairing-and-its-missing-term) · [Refereed nonvanishing](../../reviews/programme-b/REVIEW-PART6.md)

If \(A,C,V\) span rank two, fix their primitive integer cofactor relation \((m_A,m_C,m_V)\) in the free lattice. At the eligible prime it is an exact relation in the formal group because the error is both torsion and formal. Consider just the depths \(a,b,c\) with nonzero corresponding coefficients. If the smallest depth is unique, its gap to the second-smallest is a lower bound for the valuation of its fixed coefficient. Indeed the smallest valuation of a nonzero summand in a zero sum of logarithms must occur at least twice, and the other coefficients have nonnegative valuations. The coefficient charged is one of \(m_A,m_C\) since \(c>\max(a,b)\). For ties assign zero credit. With \(a<b\) and \(m_A\ne0\) the gap is at least \(b-a\), and if \(m_A=0\) it is at least \(a\). Equal incident depths can still pay if one axial coefficient is absent. Each nonzero axial coefficient is at most \(8\gamma Q\), using the word lengths \(2,2,4\).

If the three words have rank one, use the primitive generator of their free subgroup and let \(k_V\) be the coefficient of \(V\). An integral Bézout lift of the generator is formal at an eligible prime, and the lifted equalities are exact by the same torsion argument. The least depth equals the generator depth, because the three coefficients are coprime. Hence \(v_p(k_V)=c-\min(a,b)\ge\max(a,b)\), allowing equal depths here as well. This one coefficient has \(|k_V|\le4\sqrt Q\).

Let \(r_p\) be the largest credit supplied by one of the eligible rectangles, and zero if there is none. For the strongest lcm version, tie-break by any rule and form \(J\) from the nonzero absolute coefficients actually charged. Then
\[
                \sum_p r_p\log p\le\log J
                      \le18\log(8\gamma Q).
 \tag{1}
\]
One can use the least lcm among tied choices. Separate addition of the nine budgets is unnecessary. The numerical constant counts at most two coefficients per rectangle. An independent bound for the **whole** coherent depth is
\[
           \sum_{p\ \mathrm{eligible\ for\ }R}(a+b)\log p
                      \le \widehat h(V_R)+.677
\]
for any fixed ordinary rectangle \(R\), by the refereed rational selected-place height floor. The latter bound includes equal-depth records with no coefficient charge.

**Proved here, an explicit ratio sector using only the rectangle coefficient budget.** If \(\sum_p r_p\log p\ge h/10\), (1) gives \(h\le180\log(8\gamma Q)\) without a prior height input, and the Prior absolute floor gives \(.0074Q<18\log(8\gamma Q)\), hence \(Q<31{,}000\). At \(31{,}000\) the logarithm is below \(12.6\), the left side is \(229.4\), and its derivative is larger for all subsequent \(Q\). Outside this sector (1) alone gives no uniform ratio bound. The coherent rectangle hypothesis can be extended to CM phase alignment by fixing one corner and rotating the other corners. Then use Eisenstein relations, and norms to charge rational primes. The ordinary bound (1) does not count these extra phase choices. [Rational check of the constants](part3_credit_check.py)

**Proved here, common budget with deeper tests.** In the fixed-labelled congruence neighborhoods of Part 2 the words \(U,V,T\) have depths \(n_p,2n_p,3n_p\). Fix the primitive cofactor relation if they span rank two, or a relation between the two shortest words if they span rank one. The first nonzero among its first two coefficients gives one integer \(J_0\) with \(v_p(J_0)\ge n_p\) simultaneously at these primes, so \(\sum n_p\log p\le\log J_0\), \(J_0\le32\gamma Q\). As above the torsion multiplier is unnecessary in a common formal disk. Write \(j_p=n_p\) on this fixed orientation and zero elsewhere. [Three-order calculation](PART2.md#2-a-local-family-and-its-rank-two-cost)

For comparison, Programme B VII's **refereed Fermat projection** fixes an equal-depth pole transversal \(L=(P_1,P_2,P_3)\) of depth \(n>0\) and a preferred word \(W\) of depth \(\ge n+2u\), \(0<u\le n\). It applies at \(p\ge11\), or at \(p\le7\) with \(n\ge1\). With \(d_i=\det(W,P_i)\) and all \(d_i\ne0\), the integer \(I_{L,W}=|N(\sum_i d_i^3)|\) has valuation at least \(2u\). To see the exponent, use the integral parameter \(z=-x/y\) and formal logarithm \(l=z+O(p^{3n})\) at depth \(n\). The trace divided by the product of the three ordinates gives \(\sum l_i^3=O(p^{5n})\). Cramer's rule gives \(d_1l_i=d_i l_1+O(p^{n+2u})\). Substitute, cube and divide by \(l_1^3\) to get \(v_p(\sum d_i^3)\ge2u\) at the chosen CM embedding. The norm is nonzero by exponent-three Fermat over \(\mathbb Q(\omega)\) as proved there from rational Fermat and the torsion count at 7. When some \(d_i=0\), take a mark \(P_j\) independent of that \(P_i\) and use \(I_{L,W}=|N(\det(W,P_j))|\) by the two parallel formal logarithms. A deterministic choice for \(P_j\) fixes this integer for the whole board. In all cases \(I_{L,W}\le M(Q)=9(2\gamma Q)^6\). The hypothesis of a whole pole transversal is essential for this test. [Programme B VII §2](../../barrier/programme-b/PART7.md#2-a-whole-pole-transversal-bounds-a-crossing-on-the-other-packets) · [Referee report](../../reviews/programme-b/REVIEW-PART7.md)

Write \(b_p\) for the largest eligible \(u\) capped at Programme B's \(s_p\), or zero. In the singleton configuration of the question the whole pole packet and crossing word give \(b_p=s_p=n\) under the stated good-prime conditions. Let \(N\) be the lcm of the \(I_{L,W}\) actually charged. The global inequalities, including overlap between the three tests, are
\[
 \sum_p b_p\log p\le\tfrac12\log N\le162\log M(Q),\qquad
 \sum_p\max(r_p,b_p,j_p)\log p
          \le\tfrac12\log\operatorname{lcm}(J^2,N,J_0^2).
 \tag{2}
\]
Use an lcm of one when a test is absent. The factor \(162\) comes from six transversals and 54 preferred words. These are bounds from the fixed integers. Counting each test's full local payment at a coincident prime would not follow from these divisibilities.

## 2. Comparison with the Programme B residual

**Proved here using the refereed Part VI estimates and Part VII's refereed norm input.** Use \(S,T,s_p,c_p,C_{\rm fin},P_{12},P_{\rm eq},B_{\rm ord},\mathcal R_\delta\) from Part VI §6. Outside \(P_{12}\cup P_{\rm eq}\), replace \(c_p\) by \(\max(c_p,b_p,\min(s_p,r_p),\min(s_p,j_p))\). Keep the original full payment on those two sets and leave \(B_{\rm ord}\) unchanged. Call the result \(C_{\rm fin}^*\). In \(S>T\), replace only \(2C_{\rm fin}<S\) by \(2C_{\rm fin}^*<S\) in (13) to define \(\mathcal R_\delta^*\). Then
\[
            Q<\max(5{,}300{,}000,339/\delta)
                   \quad\text{outside }\mathcal R_\delta^*
                   \text{ in }S>T.
 \tag{3}
\]
Indeed \(C_{\rm fin}^*-C_{\rm fin}\le\tfrac12\log\operatorname{lcm}(J^2,N,J_0^2)\). When \(S\le 2C_{\rm fin}^*\) and the real exception does not apply, the Part VI scalar comparison yields
\[
\begin{split}
 Q<6090+\bigl(&48.395+1080\log(4(\gamma Q)^2)+120\log(\gamma Q)
       +180\log(112Q)\\
      &+3240\log M(Q)+360\log(8\gamma Q)+20\log(32\gamma Q)\bigr)/.074 .
\end{split}
\]
At \(Q=5{,}300{,}000\) the six logarithms are below \(35,17,21,105,19,20\), even using \(10^7\) as their argument bound. The right side is below \(5{,}300{,}000\), and has derivative below one thereafter. The extreme real, \(S/T\), and class cutoffs are inherited from Part VI, as is the bound on the number of sorted primitive boards in the small-class residual. Writing \(C_\delta^*\) for the cutoff in (3), the usual basis bound modulo torsion is \(\lfloor\gamma C_\delta^*\rfloor\). Multiplying by six gives seven independent exact relations. [Refereed Part VI ratio estimates](../../reviews/programme-b/REVIEW-PART6.md) · [Old residual and counts](../../barrier/programme-b/PART6.md#6-residual-count-and-the-finite-exclusion-problem) · [Exact constants](part3_credit_check.py)

**Proved here, new credit for a possible local \(22\) record.** At \(p=29\) set \(t=p^{3n}\) and take additive labels
\[
 (P_0,P_1,P_2)=(t,t(1+p^n),1),\qquad
 (C_0,C_1,C_2)=(0,-tp^{2n},-1),\quad n\ge1.
\]
All nine values are positive and distinct, and their valuations are \(3n\) on the first \(2\times2\) block and 0 elsewhere. Each is a local cube, since cubing permutes the units modulo 29. After removing the sixth-power scale \(p^{6n}\), the discriminant reduces to \(-4\). The first block specializes to the same two-torsion point on \(y^2=x^3-64\) and has a unit abscissa. Its incident ordinary differences have depths \(2n,n\) by the axis ordinate identity and the ordinate coordinate at this point. The rectangle word has depth at least \(3n\) in any physical realization, by the mixed Taylor calculation. Thus \(r_p\ge n\) at marked rank two, whatever coefficients are nonzero. The outside mark at \(02\) reduces to \((17,21)\) of order 15. Only the corner \(22\) is a pole. If the selected transversal goes through that corner, (1) of Part VI gives \(s_p=n\). There is no \(P_{12}\), valuation or equal-mark credit, and there is no all-pole packet for either the order-lcm term or the Fermat norm test. The additional test would pay this \(s_p\) in full. This is a local record with a specified choice of transversal. Its occurrence with the global maximizing transversal and marked rank two has not been established. [Exact calculation](part3_credit_check.py) · [Part VI credit formula](../../barrier/programme-b/PART6.md#1-the-local-types-and-the-missing-credit)

**Open, scope of the complement.** The residue requirement leaves primes with no four coherent corners in a unit-abscissa residue disk, including unaligned phases and flex reductions. Nonunit ordinates alone still permit the depth lower bound and can carry credit, as the \(22\) example shows. Equal incident depths with both coefficients present in a rank-two rectangle relation give no coefficient gap. Small primes are outside the rectangle estimate, with the separate disk threshold in the Fermat estimate. The separated \(22\) limit in Programme B VII §3 illustrates how a positive excess can miss both the ordinary coherence test and the whole-pole-transversal test. The uncharged mass in \(\mathcal R_\delta^*\) has no ratio bound from this comparison. The common isogenous depth still gives its separate bound \(3\mu\ge F_\lambda-.677\), whenever that common depth is large enough. [Isogeny referee](../../reviews/rank2-uniform/REVIEW.md#1-claim-iv-the-1--ω-coupling-re-derived) · [Separated \(22\) local branch](../../barrier/programme-b/PART7.md#3-the-next-collision-a-concrete-class-68-test)

## 3. Exclusion of the named determinant-six array

**Exact computation and written proof.** Write the nine actual marks in packet order
\[
\begin{pmatrix}
 U&6V&-U-4V\\
 -U-2V&-U+V&-U-2V\\
 -4V&U+V&-U-5V
\end{pmatrix}.
\]
Here \(U,V\) are a free basis of the marked group, with no tagged torsion. This is exactly the named array, whose first packet word is \((3,2,3)\). The ambient curve may have torsion. The certificate uses the necessary six homogenized traces \(y_1y_2+y_2y_3+y_3y_1+B=0\) on \(E_B:y^2=x^3+B\), and the exact first packet Cayley product. [Named sieve stage](../coupled-packets/PART5.md) · [Refereed packet dictionary](../../reviews/coupled-packets/REVIEW.md)

At 5, reduce after scaling \(B\) by a sixth power to have \(0\le v_5(B)\le5\). For good reduction the two unit models modulo 5 have \(B=1,2\), because the unit sixth-power classes are the square classes. For bad reduction pass to \(E_1\) by adjoining the sixth root of \(B\) and cube roots of unity. The inertia action is the scalar subgroup of order \(6/\gcd(6,v_5(B))\). For valuations 1 and 5 it fixes only \(O\). For valuations 2 and 4 its fixed locus is \(O\) and the two flexes. For valuation 3 inertia is inversion. The normalized abscissae are rational over \(\mathbb Q_5\) here because \(B\) has a cube root there, so they can reduce only to \(O\) or the unique two-torsion point of \(E_1\) with \(\mathbb F_5\)-abscissa. These are necessary reduction modes, including when fewer flexes are rational over the local base.

Apply the projective ordinate trace to the reductions of the nine linear combinations. The exact tables of surviving \((\bar U,\bar V)\) are

| Model | Nonzero pairs surviving the six residue traces |
|---|---|
| Good, \(B=1\) | \(((4,0),(4,0))\) |
| Good, \(B=2\) | \(((4,\pm1),O),\ ((3,\pm3),(2,0)),\ ((2,0),(2,0))\) |
| Bad, inversion | \(((4,0),(4,0))\) |
| Bad, flex or origin | None |

The checker reproduces these tables directly using the group law and separately using the cyclic ordinate tables. In particular every nonzero surviving pair has \(U\) of unit normalized abscissa and \([2]V\) formal. [Independent residue checks](part3_delta6_check.py)

**Proved here, exclude the all-formal pair.** If both basis marks reduce to \(O\), take the first nonzero common slope of their formal parameters. This lies in \(\mathbf P^1(\mathbb F_5)\): the two normalized formal parameters \(z=-x/y\) have a common normalizing scalar times rational parameters, so after dividing by the parameter of smaller valuation their residue ratios are rational. The leading cubic of a packet is the sum of cubes of its three slope evaluations, by \(f(P)=1-2z(P)^3+\cdots\) and the Cayley product. For the first two packets the pairs of cubic values on slopes \((1,0),(0,1),(1,1),(2,1),(3,1),(4,1)\) are \((0,2),(2,0),(2,1),(3,1),(0,2),(3,1)\) in \(\mathbb F_5\). There is no common zero. This uses the first nonzero parameter terms, without requiring an isometry estimate at a fractional depth.

**Proved here, exclude every other residue pair.** Since \(V\) is nontorsion, \(D=[2]V\) has finite positive formal depth \(d_0\). Multiplication by the 5-adic units \(3,-2\) preserves the formal depth, so \(6V\) and \(-4V\) both have depth \(d_0\). The first packet gives
\[
                    f(U)f(-U+S)=f(6V)^{-1},\qquad S=-4V .
\]
On the good normalized disk of \(-U\), both \(y\pm1\) and \(x\) are units. In the parameter \(z(S)\), the derivative of \(f(U)f(-U+S)\) at \(S=O\) is \(-6/x(U)\), a unit, and the power series has integral coefficients. It follows that the left side minus one has depth \(d_0\). The right side minus one has depth \(3d_0\), since \(f-1\) has exact order three at \(O\) with unit coefficient. This contradiction proves the exclusion over \(\mathbb Q_5\) for all twist classes. It uses the exact depth before the scalar word floors, which would retain only a global lower bound. The two formal points have the same depth also after \(1-\omega\), by the refereed depth identity. Passing to the isogeny therefore cannot repair the incompatible orders.

**Proved here, general form of the missing local test.** In a packet with sum of the two outer marks \([b]W\) and middle mark \([c]W\), take \(g=\gcd(b,c)\). At a normalized good \(p\ge5\), the same contradiction works whenever \([g]W\) has positive finite formal depth, \(b/g,c/g\) are \(p\)-units, and an outer mark is finite nonflex. This includes direction points \(W\) whose reductions are nonzero torsion. It strengthens the necessary local transverse test on that branch. The result above excludes the named array. It does not certify that the whole determinant-six catalogue is empty. [Earlier transverse test](../coupled-packets/PART4.md#2-global-equation-and-local-certificates)

## Replay

From the repository root.

~~~sh
nice -n 19 python3 -B classical/rank2-uniform/part3_delta6_check.py
nice -n 19 python3 -B classical/rank2-uniform/part3_credit_check.py
~~~
