# Stage 0. Gap and joint anomalous indices

**Evidence.** Independently refereed written proofs with exact finite-field certificates. The Habegger theorem and Rémond openness are literature inputs. The numerical ranks below follow from exact finite-field arithmetic and nonvanishing of the corresponding characteristic-zero minors. The Lean targets remain specifications. [Independent referee](../../reviews/gap-index/REVIEW.md)

**Repairs after review.** The Habegger citation now points to the definition, theorem and openness used in the proof. The wedge certificate uses the referee's point at prime \(1\,000\,003\), recovering the quartet counts masked by reduction at 1009 in the 33-, 44- and 50-mark systems. The nonvanishing of \(D\) now covers signed rational grids. Optimality is restricted to maps on the full joint Kummer cover, and each bounded-height claim retains the relevant open-set condition. [Follow-up on anomalies and the intersection form](PART2.md)

| Marked system | Ambient dimension \(n\) | Image dimension | Sharp \(s_0\) | Rank cap \(n-s_0\) |
| --- | ---: | ---: | ---: | ---: |
| One gap | 3 | 3 | 3 | 0 |
| Two gaps on one axis | 6 | 4 | 5 | 1 |
| Full axis cover | 13 | 4 | 10 | 3 |
| Eighteen physical gap marks | 18 | 4 | 10 | 8 |
| All triangle pencils | 20 | 4 | 11 | 9 |
| Nine Heron cells and eighteen gap marks | 27 | 4 | 10 | 17 |
| The preceding 27 plus six mixed Heron marks | 33 | 4 | 10 | 23 |
| All Fermat pencils | 35 | 4 | 16 | 19 |
| Nine Heron cells and all Fermat pencils | 44 | 4 | 16 | 28 |
| Full joint Kummer cover | 50 | 4 | 16 | 34 |

The rank cap in each row concerns the actual tuple in the fixed ambient power modulo torsion. Section 5 gives the precise descent to the marked ranks on the rational twists. The bounded-height conclusion requires membership in the actual \(s_0\)-open. For rank \(r<n-s_0\), the \((n-r)\)-open is a possibly larger locus. The one-gap projection forgets a grid parameter.

The same owner's earlier cube attack claimed \(s_0=10\) for the eighteen marks in its README and in the manuscript paragraph “Bounded height on the eighteen marked points.” Its sharp index and rank-eight conclusion are reproduced here. The same owner's earlier multiplicity analysis reported \(3,6,13,35\) Fermat factors for the gap covers. Those counts are reproduced. The joint cover carries six more factors than the separate Heron and Fermat lists give.

## 1. Covers and marks

Work over \(\overline{\mathbb Q}\) for the geometry. Write the six labels \(p=(P_0,P_1,P_2,Q_0,Q_1,Q_2)\) and \(T_{ab}=p_a-p_b\) for \(a<b\). The nine cell values are \(M_{ij}=P_i-Q_j=c_{ij}^3\), and the other six differences are the gaps. The base is the projectivization of the space of six labels modulo common translation. On the chart with \(M_{00}\ne0\), use \(P_0=1, Q_0=0\), and take cube roots \(r_{ab}^3=T_{ab}\), with \(r_{03}=1\). This divides the original roots by \(c_{00}\). A selected gap cover adjoins the eight nonpivot cell roots and the selected gap roots. Each radical has a private simple zero along its own difference hyperplane. The full gap cover is therefore connected of degree \(3^{14}\). On the finite étale chart all pair differences are nonzero.

For a nonzero signed gap \(G=y^3-x^3\), each of the three presentations gives \([x:\sqrt[3]{G}:y]\) on the same fixed Fermat cubic \(F:U^3+V^3=W^3\), with origin \([1:0:1]\). These are rational points on the twist \(v^3-u^3=Gz^3\) with coordinates \([x:y:1]\) before normalization. The six target twists all become isomorphic over the algebraic closure. On the cover, the ratios \(U/W\) recover endpoint root ratios throughout the connected rook graph of cells. Ratios \(V/W\) then recover the gap roots. It follows that the eighteen-mark image is birational to its cover on the chart. Two gaps on one axis also give a four-dimensional image. Indeed one common gap root ties the root scales in the three parallel positions, and the two pairs connect all three labels on that axis. One gap leaves the unused label on its own axis free, and its three reads vary independently as the labels on the opposite axis vary.

The enlarged Fermat lists use the following relations, with \(A+B=C\) and map \([\sqrt[3]{A}:\sqrt[3]{B}:\sqrt[3]{C}]\). Products of chosen roots are used for products of differences.

- Triangles \(a<b<c\) use \((A,B,C)=(T_{ab},T_{bc},T_{ac})\). Exactly eighteen triangles use both axes. The two remaining triangles use one axis each.
- Quartets \(a<b<c<d\) use \((A,B,C)=(T_{ab}T_{cd},T_{ad}T_{bc},T_{ac}T_{bd})\). The identity is the two-by-four Plücker relation.

Changing the order of the pencil coordinates changes its map by a Fermat automorphism. The induced differential changes by a unit and a change of origin adds a flex torsion point. Counting the triangles and quartets supported on the available edges gives \(3,6,13,35\). Equivalently, on the full cover the 35 pencils are the four-element subsets of the six labels and infinity. Exactly the triangles contain infinity.

Put \(h(T)=\prod_j(T-Q_j)-\prod_i(T-P_i)=ST^2-E_2T+E_3\), with \(D=E_2^2-4SE_3\). In the joint model adjoin \(t^6=D\) on the same affine chart. In homogeneous notation the radicand is \(D/M_{00}^4\). The generic valuation of \(D\) on its irreducible quartic divisor is one, so this sixth-root extension is independent of the preceding cubic roots. Restrict the joint chart to \(D\ne0\). For any labels \(a,b\), write \(G=p_a-p_b\) and

\[
L=h(p_a)+h(p_b)-SG^2,\qquad L^2-4h(p_a)h(p_b)=DG^2.
\]

Indeed \(h(p_a)-h(p_b)=G(S(p_a+p_b)-E_2)\), and expansion of \(L^2-4h(p_a)h(p_b)\) gives the displayed discriminant. Each \(h(P_i)\) and \(h(Q_j)\) is the corresponding product of three cell values. If \(p_a,p_b\) are on opposite axes, \(L\) in the display is divisible by \(G=M_{ij}\) and the two products share that cell factor. Dividing by the shared factors gives \(L_{ij}=b_{ij}+e_{ij}-SM_{ij}\), where \(b_{ij},e_{ij}\) are the products of the two remaining cells of that row and column. The normalized cell point on \(E:Y^2=X^3+16\) is

\[
  (4u/t^2,\ 4L_{ij}/t^3),\qquad u^3=b_{ij}e_{ij},
\]

with \(u\) the product of those four cell roots. If \(p_a,p_b\) are on the same axis, \(u\) is the product of the six incident cell roots, \(u^3=h(p_a)h(p_b)\), and the mixed point is

\[
  (4u/(t r_{ab})^2,\ 4L/(t r_{ab})^3).
\]

Before normalization this is a rational point on \(Y^2=X^3+16DG^2\). These six mixed maps account for the difference between 44 and 50. For **every** rational cube grid with nonzero cells, the transversal Heron identity gives \(D\ne0\): if \((a^3-b^3-c^3)^2=4b^3c^3\), then \(bc\) is a rational square. Write \(b=dv^2, c=dw^2\) with \(v,w,d\ne0\). The identity gives \(a^3=d^3(v^3\pm w^3)^2\). As \(a\ne0\), unique factorization of rational valuations gives \(v^3\pm w^3=z^3\) with \(z\ne0\), contradicting Fermat's cubic equation. The product coordinates here may have either sign.

## 2. Quotients and sharpness

Habegger defines \(W^{\mathrm{oa},[s]}\) by removing each irreducible \(Y\subset W\) in a coset of an algebraic subgroup of dimension \(h\) for which \(\dim Y\ge\max(1,s+h-n+1)\). For irreducible \(Y\) one can take the coset of a connected subgroup. In a quotient of dimension \(q=n-h\), the inequality becomes \(\dim Y\ge\max(1,s-q+1)\). The coset can have arbitrary translate. Habegger's theorem bounds Néron–Tate height on the intersection of this open with the union of subgroups of codimension at least \(s\), by taking the subgroup subset of his truncated cone. Rémond's Zariski openness in this convention is recorded in Habegger's introduction. [Habegger, pp. 406–407](https://doi.org/10.1007/s00222-008-0170-6)

**Lower bounds.** Move one label and fix all others, keeping the projective pivot unchanged by choosing the moving label off the pivot. The curve lifts through the given chart point by étaleness. For the eighteen mixed triangles, moving a label leaves nine fixed. For the twenty triangles it leaves ten. For all 35 pencils it leaves fifteen, namely the ten triangles and five quartets among the other five finite labels. For the two-gap and full-axis systems move one label on the opposite axis, leaving four and nine fixed respectively. All these counts hold for the respective larger joint systems because the indicated Fermat coordinates remain fixed. Closures of the moving curves lie in the corresponding coordinate cosets. A curve with \(q\) fixed slots removes its points at every \(s\le q\). The one-gap image is \(F^3\), which itself gives the lower bound 3.

**Uniform upper bounds.** A quotient of a power of a fixed \(j=0\) elliptic curve is isogenous to a power of that curve. The quotient is represented up to isogeny by a constant matrix with coefficients in \(\mathbb Q(\omega)\), acting faithfully on invariant differentials. One may identify \(F\) and \(E\) by an isomorphism over the algebraic closure for this purpose. Each marked pullback differential is a single Kummer eigencharacter times a rational differential from the base. The following descriptions specify both:

- For a Fermat pencil put \(x=\sqrt[3]{A/C}\), \(y=\sqrt[3]{B/C}\). The pullback \(dx/y^2\) is \(x/y^2\) times \(d\log(A/C)/3\). On cubic phases the character is the sum of the characters of the three homogeneous radicals, so its support is all three triangle edges or all six quartet edges, with pivot phase zero. A rational form with the same direction is \(C\,dA-A\,dC\).
- For a cell use \(B=D\) and the ordinate numerator \(L_{ij}\). For a mixed mark use \(B=DG^2\) and \(L\). Writing \(w=(y+4)/(y-4)\) on \(E\) gives \(d\log w=-24\,(dx/(2y))/x\). Substitution shows that the rational differential direction is \(2B\,dL-L\,dB\). The cubic support is the four cell arms or the six incident cells and their gap. The sixth-root exponent in both cases is 1. One can also read the phase directly from the automorphism \((x,y)\mapsto(\zeta^{-2}x,\zeta^{-3}y)\), which multiplies the invariant differential by \(\zeta\).

All individual characters within each displayed system are distinct, even with pivot phase zero, and all indicated forms are nonzero. Hence the rank of the eighteen generic sections is exactly eighteen over \(\mathbb Z[\omega]\), and there is no nonzero combination that is constant or torsion. The same independence holds for each enlarged list. The constancy assertion follows because an invariant differential of a linear combination is the corresponding linear combination of differentials, with coefficients in the faithful CM embedding.

[The wedge certificate](verify_wedges.py) tests four-column minors at \(p=(1,418790,914039,0,818133,526924)\) over \(\mathbb F_{1\,000\,003}\). For each row with four-dimensional image it checks the following statement: every subset of \(s_0\) columns contains a quartet whose rational differential determinant is nonzero and whose total character occurs only once among all quartets of that system. The check lists all quartets, counts total characters, then enumerates increasing subsets by extending only sets without a successful quartet. The final layer is empty in every case. The 33-, 44- and 50-mark runs detect 29,979, 112,554 and 172,689 qualifying quartets, in agreement with the referee's independent computation. The modular minors certify nonzero rational determinants in characteristic zero.

Given a quotient matrix of rank \(q\ge s_0\), select \(s_0\) independent columns and take the witnessed quartet. Its coefficient minor in some four quotient rows is nonzero. Cauchy–Binet gives a wedge term with a unique total character, so it survives. The generic image dimension is four. For \(s_0-3\le q<s_0\), extend the matrix to rank \(s_0\); adding \(s_0-q\) rows raises generic image dimension by at most \(s_0-q\). Hence the original generic fibre has dimension at most \(s_0-q\). For \(q<s_0-3\) the anomaly inequality requires dimension greater than four. For every fixed quotient the dimension-jump locus through points of \(W\) is closed and proper by upper semicontinuity of local fibre dimension. Quotient directions are countable. The countable union of these proper closed sets cannot fill the complex fourfold, by Baire. Rémond's openness gives a nonempty Zariski open, which also meets the physical chart. Any nonempty strict positive real chamber lifts to a real-analytic sheet of real dimension four, Zariski dense by the identity theorem, with algebraic points dense in the sheet. No existence of a rational cube grid is needed for this geometric statement. At \(s_0=3\) the one-gap image has the entire \(F^3\) as its open.

## 3. Exhausting the Albanese of the Kummer covers

The following upper bound verifies the previous gap counts and detects, then exhausts, the additional joint factors. Let \(X\) be a smooth projective model of a cover. One may bound \(h^1(X,\mathcal O_X)\) from above on a smooth model of its restriction to a general plane in the base. The complement of the branch divisor has the same fundamental group as its general plane restriction by Hamm–Lê. This pulls back to the connected finite étale covers of the complements. Smooth compact models have \(H^1\) injecting into that of these open covers, since loops can avoid the boundary. Resolving the rational map from the compact plane-cover model to \(X\) yields the asserted injection on compact \(H^1\). [Hamm–Lê, Corollary 0.1.2](https://www.numdam.org/articles/10.24033/asens.1250/)

The branch support on a general plane has the fifteen difference lines. Two lines sharing a label meet in a triple point, with the third edge on their three labels. Disjoint edges meet in ordinary double points. The rank-two intersections of the original arrangement are exactly these by the independent coordinate equalities. In the joint case the quartic is smooth on a general plane. For example, put \(y_P=P-(2\sum P-\sum Q)/3\), \(y_Q=Q+(\sum P-2\sum Q)/3\), so \(\sum y_a=0\). Expanding gives \(D=\sum y_a^4-(\sum y_a^2)^2/4\). At a singular point the same cubic equation \(4y_a^3-y_a\sum y_b^2=\mathrm{constant}\) holds for each coordinate. With two distinct values the multiplicities fix their ratio via \(\sum y_a=0\); with three they sum to zero as the cubic is depressed. Thus the singular locus has projective dimension at most one, the general plane quartic is smooth, and the quartic divisor is irreducible. On a cell line the restriction of \(D\) is \((b_{ij}-e_{ij})^2\). The two contacts per cell are simple. Gap lines meet the quartic transversely, and no intersection of arrangement lines lies on the quartic on a general plane. The last assertions are open conditions certified by the sample plane below.

The character indexed by quartic weight \(m/6\), \(0\le m\le5\), and line weights \(0,1/3,2/3\) contributes

\[
h^1(\mathbb P^2,\mathcal I_Z(k)),\qquad k=(2m+2n_2+n_1)/3-3,
\]

where \(n_2,n_1\) count lines of weights \(2/3,1/3\). The pivot weight is fixed by the congruence \(2m+2n_2+n_1\equiv 0\pmod3\). Omitted gap lines have weight zero. This is the character-eigensheaf formula for a plane abelian cover. On a log resolution the eigensheaf is given by the integral part of the weighted divisor with the usual negative homogeneous line-bundle twist. Serre duality and local vanishing for the multiplier ideal give the stated form. Normalization of the cover above the resolved normal-crossings support has rational quotient singularities. The scheme \(Z\) consists of the triple points with all three line weights \(2/3\), and, only at \(m=5\), the two contacts of each cell line of weight \(2/3\). Indeed a triple has one exceptional divisor of discrepancy 1 and total weight 2 exactly in the indicated case. A tacnode of a line and quartic has successive exceptional multiplicities \((1,1),(2,2)\) and discrepancies 1, 2. Only \(m/6+2/3=3/2\) gives a rounded weight exceeding discrepancy, by one on the second divisor. This imposes the reduced point ideal. [Naie, Theorem 3.9 and proof](https://arxiv.org/abs/0905.4936)

[The Albanese certificate](verify_albanese.py) computes upper bounds on these defects by exact homogeneous evaluation ranks over \(\mathbb F_{1009}\), using the plane

\[
(P_0,P_1,P_2,Q_0,Q_1,Q_2)=(x,x+y,x+z,0,-13x-11y-z,-6x-y-18z).
\]

At each pair of lines it checks the expected concurrency and quartic avoidance. At the contacts it reduces restricted polynomials modulo the squarefree contact quadratic, giving two linear conditions even when the roots lie in a quadratic extension of the residue field. It checks squarefreeness of the quartic restriction on each gap. These finite-field ranks are lower bounds on the ranks in characteristic zero on a general plane. The script runs over all heavy-line subsets and over \(m,n_1\); for fixed heavy support the points are independent of the choice of light lines. Larger degrees preserve surjectivity of the evaluation map by multiplication by a linear form avoiding the finite scheme over the algebraic closure.

| \(m\) | \(n_2\) | \(n_1\) | \(|Z|\) | \(k\) | Defect bound | Characters |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 3 | 0 | 1 | -1 | 1 | 20 |
| 0 | 6 | 0 | 4 | 1 | 1 | 15 |
| 5 | 4 | 0 | 8 | 3 | 1 | 9 |
| 5 | 7 | 0 | 15 | 5 | 1 | 6 |

The six last supports are precisely a gap and its six incident cells. The first two rows alone give the cube-cover bounds \(3,6,13,35\) after imposing each support constraint. The joint upper bound is 50. Section 2's distinct holomorphic differential characters give matching lower bounds. Thus on the full joint cover the map to \(E^{50}\) induces an isogeny on Albanese varieties, and all morphisms from a smooth projective model to an elliptic curve factor through this list up to isogeny and translation. The same argument applies to rational maps to elliptic curves, by extension to a smooth projective model. Further finite covers, including composita with ordered splitting covers, are outside this exhaustion.

## 4. Optimality among maps on this cover and height transfer

The cap 34 is maximal for maps on the full joint Kummer cover whose image retains the four grid parameters. Here is a generic-fibre proof that also handles dependent coordinates. Up to isogeny and translation, any such map factors through the 50 marks. If it has ambient dimension \(n'\), a generic frozen-label curve in the full image maps to a curve, because the induced map of images is generically finite. The frozen-label curve lies in a coset of dimension at most \(50-15=35\), and its image still lies in a coset of dimension at most 35. This family therefore forces \(s'_0\ge n'-34\). The 50-mark presentation attains the upper cap. The analogous argument makes 19 optimal on the full Fermat-only cover. The cap 8 for the 18-mark system applies to a different tuple. Rank inequalities on the two tuples and membership in their respective opens must be tested separately.

Whenever the full gap list is included, the bounded marked height bounds primitive integral grid size. Each cell ratio to the pivot is a product of at most two edge ratios in the rook graph. Each edge ratio is the read \(U/W\) or its inverse at a Fermat mark, with height bounded by a fixed multiple of its canonical height plus a fixed constant. The sum of the nine ratio heights bounds projective grid height, which equals the logarithm of the maximum root for a primitive integral grid. The same conclusion holds when the Fermat targets are replaced with fixed isogenous targets, since canonical heights scale by the isogeny degree. All bounds here are qualitative.

## 5. Arithmetic ranks and repeated characters

Let \(K=\mathbb Q(\omega)\), \(R=\mathbb Z[\omega]\), and work modulo torsion. Compute the rank of the normalized tuple as the \(K\)-dimension of the span of its actual points in \(E(\overline{\mathbb Q})\otimes_R K\). This is the dimension of the smallest torsion coset containing the tuple. Indeed homomorphisms from the ambient power to \(E\), up to isogeny, are rows over \(K\). The annihilator rows are exactly those with torsion values at the tuple. After clearing coefficients and torsion they cut out an algebraic subgroup of codimension \(n-r\).

For comparing characters on different sorts of marks, a Fermat pencil with \(A+B=C\) can be sent by a fixed degree-three isogeny, up to flex translation, to \(E:Y^2=X^3+16\). The normalized point is

\[
(-4\sqrt[3]{ABC}/C,\ 4(A-B)/C).
\]

Indeed on the affine Fermat chart \(x^3+y^3=1\), the map is \((-4xy,4(x^3-y^3))\); its generic fibre consists of the three phase pairs preserving \(xy\). Put \(b=ABC\). Before dividing by \(\sqrt[3]{b}^{\,2},\sqrt[3]{b}^{\,3}\) the rational point is \((-4AB,4AB(A-B))\) on \(Y^2=X^3+16b^2\). This model applies whether or not a gap radical occurs in each term.

At a rational grid use the classes in \(K^\times/K^{\times 6}\) of \(b^2\) for Fermat pencils, \(D\) for Heron cells, and \(DG^2\) for mixed Heron marks. The Kummer character of the chosen sixth root is the eigencharacter after normalization, modulo torsion. Group the marks by equal **oriented** characters. Distinct inverse characters remain separate unless equal. Equal characters permit an isomorphism to a common twist over \(K\), using the ratios of the sixth roots. For each block compute the \(R\)-rank of all its points together on that twist over \(K\), modulo torsion. The projectors of the finite Kummer Galois group then give \(r=\sum_\chi r_\chi\). The degree of the radical field, the number of characters, and the sum of ranks of packets that share a character are generally different from this quantity.

For the original eighteen marks, \([b]=[G]\) in the rational cube-class group because both cell values in that triangle are cubes. The map on rational cube classes into \(K^\times/K^{\times3}\) is injective by the degree-two norm. This recovers the manuscript's precise rule: merge same-class gap packets by rational rescaling to one gap twist and measure the rank of the combined rational span. The pure triangle and the three quartets with three labels on its axis have the same cube class, the product of that axis's three gaps. The nine quartets with two labels on each axis give the products of one gap from each axis. These are the forced cubic-character mergers on rational grids before coincidences between the specialized classes are taken into account.

For a common rational twist the integer rank of rational marks equals their Eisenstein rank after transport, since conjugation splits a CM relation into its two rational coefficient relations. When classes from different kinds of marks coincide only over \(K\), use the merged rank on the common \(K\)-twist directly. On the generic covers the nonpivot cell radicals contribute their own characters, and the eighteen gap marks have eighteen independent sections. Habegger bounds the rank sectors in the table for these marked spans, with the actual anomalous-locus condition in each case.

The manuscript's lower bound \(r\ge2\) for positive rational grids also holds. On an axis the two positive adjacent gaps and their sum cannot all have the same cube class, by Fermat at exponent three. Each positive read on a gap \(G\) has infinite order. To see this, its short Weierstrass coordinates on \(Y^2=X^3-432G^2\) are \(X=12G/(y-x)>0\), \(Y=36G(y+x)/(y-x)>36G\). At good primes \(p\equiv2\pmod3\) the group has order \(p+1\). Prime-to-\(p\) torsion injection and Dirichlet give rational torsion order dividing six, by choosing \(p\equiv5\pmod{12}\), \(p\equiv2\pmod9\), or \(p\equiv1\pmod\ell\) for a prime \(\ell\ge5\). Order two has \(Y=0\); order three has \(X^3=1728G^2\) and \(Y=\pm36G\) by the 3-division polynomial, since \(X=0\) gives no rational point. Order six would force both \(432G^2\) and \(1728G^2\) to be cubes, impossible. Thus at least two distinct characters contribute nonzero ranks.

## 6. Reproduction and Lean targets

```sh
nice -n 19 python3 -B verify_wedges.py
nice -n 19 python3 -B verify_albanese.py
```

The finite Lean targets are the character-support tables and unique-weight nonzero-minor witnesses in Section 2 at the stated point modulo \(1\,000\,003\), and the homogeneous evaluation rank bounds of Section 3 on the stated plane. The wedge recursion only needs the invariant that every increasing subset without a witnessed quartet survives its own layer. The algebraic core for the new six maps is the polynomial identity \((h(a)+h(b)-S(a-b)^2)^2-4h(a)h(b)=D(a-b)^2\) for \(h(T)=ST^2-E_2T+E_3\).
