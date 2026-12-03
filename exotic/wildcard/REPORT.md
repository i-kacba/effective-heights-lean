# Counting and Gram certificates for additive cube grids

**Independent referee repairs.** Section 1 states the three pairings of the Fermat cubic and the exact cell reindexing. Section 2 states the positive twist scale and the sign-symmetric input contract. Section 3.1 gives the formal-group floor for arbitrary rational points and distinguishes the two numerical thresholds. Section 3.3 records all six excluded overlap cells and the identity branch exhibited by the phase-sensitive model. [Referee report](../../reviews/wildcard/REVIEW.md)

**Results.** Positive additive grids with nine distinct integral roots at most \(Z\) number \(O_\varepsilon(Z^{4/3+\varepsilon})\), without a rank restriction. On a given twist, a complete list of \(N\) small rational marks yields a complete grid search in \(O(N^4)\) rational operations. For the Gram problem, explicit rank-two and rank-three matrices survive the cone of all 45 leading entries and the common floor on every nonzero integer combination. A stronger, phase-sensitive floor excludes this rank-two witness with its displayed decomposition at six cells. A separate trace certificate forces rank at least four when common depth dominates, with an explicit threshold \(K\ge14\).

The counting and algorithm sections have independently refereed written proofs and exact controls. The Gram statements are conditional on the cited local formulas and, where used, the formal-group depth floors. The witness arithmetic is exact. The same-axis formula from the same owner's earlier attacks was refereed in this project. The stronger floors use the earlier attack's reviewed input. The common-depth theorem gives a sufficient criterion for a rank exclusion. A general explicit height cap in the classical range \(r\le n-s_0=3\), with \(s_0=6\) for the nine marks, stays open here. [Same-axis referee](../../reviews/sameaxis/REVIEW.md) · [Index computation](../../classical/geometry/REPORT.md)

## 1. Counting from one rectangle

**Elementary corollary of Heath-Brown's Theorem 1, independently refereed.** For fixed \(k,\ell\ge2\), the number of ordered additive \(k\times\ell\) grids of pairwise distinct positive cubes with all roots at most \(Z\) is \(O_{k,\ell,\varepsilon}(Z^{4/3+\varepsilon})\). This includes both primitive projective grids and all their integral multiples within the box.

The first \(2\times2\) rectangle gives an ordered integer point on \(a^3+d^3=b^3+c^3\), with Euclidean norm at most \(2Z\). The three pairings of the four entries give its rational lines \(a=b,\ d=c\), \(a=c,\ d=b\), and \(a=-d,\ b=-c\), in the plane \(a+d=b+c\). Pairwise distinctness excludes the first two and positivity excludes the third. Heath-Brown's \(N^{(0)}(2Z)\) counts the integer vectors off these rational lines, including imprimitive vectors, and his theorem gives \(O_\varepsilon(Z^{4/3+\varepsilon})\). [Heath-Brown, Acta Arithmetica 79 (1997), pp. 17–19 and Theorem 1](https://doi.org/10.4064/aa-79-1-17-30)

For the transfer from semi-magic order, use indices modulo three and write the entries as \(M_{ij}=e_{j-i}+o_{j+i}\). The six permutation matrices for these two sets of transversals span this five-dimensional space: the only freedom in the six parameters producing the same matrix is shifting every \(e\) by a constant and every \(o\) by its negative. Every such matrix has equal row and column sums. Conversely those linear constraints have codimension four, so every semi-magic matrix has the stated form. The bijection \((i,j)\mapsto(j-i,j+i)\) takes it to an additive table, with \(P_k=e_k\) and \(Q_l=-o_l\), preserving every root and the distinctness condition.

For any nonzero integer gap \(g\), a representation as a difference of two positive cubes has at most \(\tau(|g|)\) choices. For \(g>0\), write \(b=a+t\), with \(t\) a positive divisor of \(g\). Then \(g=t(3a^2+3at+t^2)\), strictly increasing in \(a\ge1\) for fixed \(t\). Reverse the pair for \(g<0\). To add a row, solve the two-cell difference in the original two columns, whose positive or negative gap is already known. To add a column, do the same in the original two rows. The chosen pairs specify the grid because the first row and first column determine every additive entry. There are at most \(k+\ell-4\) such steps, with each divisor bound \(O_\varepsilon(Z^\varepsilon)\) after adjusting \(\varepsilon\) for the fixed dimensions.

For comparison, choosing the first row and first column gives the elementary \(O(Z^5)\) for a \(3\times3\) grid. Keeping the divisor argument and replacing Heath-Brown by a free ordered pair followed by another pair with its gap gives \(O_\varepsilon(Z^{2+\varepsilon})\). The independent-cube heuristic, restricted to dyadic boxes where all roots have size comparable to \(Z\), assigns probability of order \(Z^{-2}\) to each of the four completed cells. It predicts order \(Z^{-3}\) per dyadic box. That heuristic assumes equidistribution and independence of the four completed values. The theorem on counts permits infinitely many primitive grids.

**Written proof, arbitrary density.** In an additive \(k\times\ell\) table with distinct row levels and distinct column levels, let \(E\) count cells that are positive integral cubes with root at most \(Z\), and put \(D_Z=\max_{1\le g<Z^3}\tau(g)\) for \(Z>1\). Any two columns have at most \(D_Z\) common cube rows by the gap argument. If \(e_i\) is the number of cube cells in row \(i\), then
\[
E^2/k\le \sum_i e_i^2\le E+\ell(\ell-1)D_Z.
\]
There is also the bound with \(k,\ell\) swapped. For instance \(E\le k+\ell\sqrt{kD_Z}\). For squares with roots at most \(Z\), the proof uses \(b^2-a^2=(b-a)(b+a)\) and \(g<Z^2\). This density bound concerns distinct levels and permits repeated values at different rows and columns. It only constrains large grids relative to the divisor maximum.

Prior unpublished work by the same owner used equal sums of two cubes on **complementary products** in its Klein-coordinate search. The counting argument applies to one rectangle of the original roots and bounds its multiplicity by divisor estimates. I checked the primary paper for the taxicab bound. The independent referee found no published statement of this elementary grid corollary. [Literature check](../../reviews/wildcard/REVIEW.md#1-counting-from-one-rectangle)

## 2. Search from a Mordell–Weil list

**Written proof, exact implementation.** Use \(E_d:y^2=x^3+16d\), \(d\ne0\). Original marks \(Z_{ij}=(4u_{ij},4L_{ij})\) have \(u_{ij}\) the product of the four arm roots and \(L_{ij}\) the sum of the two arm products of cube values minus the magic sum times the cell value. To reach the twist, divide coordinates by \(s^2,s^3\), where \(D=d s^6\) and \(s>0\). The transversal identities are from the same owner's earlier attacks.

Two marked ordinates \(y,z\) in a transversal determine the third as
\[
w=\frac{-16d-yz}{y+z}.
\]
Indeed \(yz+yw+zw=-16d\). For positive roots the packet formula gives \(y+z=-8c^3\) with \(c\) the positive opposite product divided by \(s\). The abscissa on this real model is unique for each ordinate. Thus packet completion uses one dictionary lookup after a bounded number of rational operations.

Index a new \(3\times3\) array by the three even and the three odd transversals, with each entry their unique intersection cell. Its rows and columns are the six transversals. Four marks in its upper-left \(2\times2\) determine the remaining marks by row and column completion. Test the final cell twice. The construction visits each ordered candidate assignment of the four marks once.

There is a direct inverse using all nine abscissae. Put \(v_{ij}=x_{ij}/4\) on the normalized model, \(A_i=\prod_j v_{ij}\), \(B_j=\prod_i v_{ij}\), and \(T=\prod_{ij}c_{ij}\) for the original roots. Multiplying the arm formulas gives
\[
\frac{A_i B_j}{v_{ij}}=\frac{T^2}{s^{10}}c_{ij}^2.
\]
Take the positive square roots of the ratios to the first cell and clear denominators and the gcd. Verify additivity and distinctness. Recover \(s\) by a positive rational square-root test on the first abscissa ratio, then verify every coordinate of the recalculated marks and the twist. This last verification rejects spurious candidates satisfying the six packet equations. The algorithm outputs ordered primitive root grids. Its complexity assumes expected constant-time dictionary access and counts rational arithmetic and square-root tests, with bit costs depending on coordinate sizes. It streams with \(O(N)\) storage. With \(N=O(H^{r/2})\) in a fixed rank-\(r\) lattice at canonical height \(H\), the search phase is \(O(H^{2r})\) in that arithmetic model. The same estimate applies to a rectangular coefficient box obtained from the ellipsoid.

A certified enumeration of the needed lattice vectors can use a rational positive definite lower bound \(L\preceq G_{\rm basis}\) for the basis height matrix. Cauchy–Schwarz in the \(L\) metric gives \(|n_i|^2\le H(L^{-1})_{ii}\) for any mark in the height ball. Supply these outward integer bounds and a full set of rational torsion points to the script. Alternatively give a complete point list from short-vector enumeration. The basis or point-list completeness and the existence of the initial height cap are external inputs. Completeness is relative to the displayed normalisation with \(s>0\). Supply a point list closed under negation to make completeness independent of the sign used for normalisation. A list containing only the negated marks can miss the corresponding grid entirely; on the repeated-cell control it returns zero grids in place of 36. [Fincke–Pohst, *Mathematics of Computation* 44 (1985), 463–471](https://doi.org/10.1090/S0025-5718-1985-0777278-8)

Run `nice -n 19 python3 -B grid_search.py input.json` in this folder. The JSON object contains integer `d` and either `points` or `basis`, `bounds` and optional `torsion` (defaults to the identity). Encode rational coordinates as strings and the identity as `null`. The built-in control is `nice -n 19 python3 -B grid_search.py --self-test`. It recovers 36 ordered repeated-cell controls from the taxicab identity \(1^3+12^3=9^3+10^3\), none passing the distinctness filter, and checks coefficient-box group arithmetic on a torsion control. A distinct rational grid was unavailable as a positive control.

The earlier Klein-coordinate work used two disjoint transversal shapes and cube tests. This version operates on bounded lattice points, needs four input marks, and returns primitive roots by an abscissa-only inverse before verification.

## 3. Gram tests with and without local combination floors

### 3.1 An explicit rank-four criterion

**Written proof given the prior diagonal and transversal bounds and the common formal floor.** Let \(K\) be the sum of minima over all nine cells, \(X=\max_i X_i\), and \(K_{\rm fg}\) the common contribution where all the marks are in the good-prime formal group. Suppose
\[
K\ge14,\qquad X\le K/20,\qquad K_{\rm fg}\ge19K/20.
\]
Then the nine marks of any positive grid with distinct roots span rank at least four. Also \(K\ge6\) and \(X\le K/20\) already force rank at least three, with no hypothesis on \(K_{\rm fg}\).

**Formal-group floor for arbitrary rational points.** On \(E_d:y^2=x^3+16d\), let \(S\) be a finite set of primes \(p\ge5\). If \(Q\ne O\) belongs at each \(p\in S\) to the formal subgroup of depth at least \(j_p\ge1\), put \(k_p=j_p+v_p(d)/6\). Then \(\widehat h(Q)\ge\sum_{p\in S}k_p\log p-0.354\). Indeed the sixth-power-free model is minimal at those primes, with discriminant valuation \(2v_p(d)<12\). The formal parameter \(-x/y\) of depth \(j\) gives \(v_p(x)=-2j\), so the local scale-free depth at each selected prime is at least \(k_p\log p\). The other primes \(p\ge5\) contribute nonnegative depths. The earlier homogeneous height estimates at 2, 3 and infinity bound their combined contribution below by \(-0.354\) for any rational nonidentity point (with a stronger bound when \(D<0\)). This proves the asserted floor for \(Q\). For \(K_{\rm fg}\), take \(k_p\) to be the minimum scale-free depth of the nine marks at primes where all are formal, and use closure of the formal subgroup under addition and subtraction. In particular the floor applies to the sums and differences of two marks on one axis. [Referee's verification and inputs](../../reviews/wildcard/REVIEW.md#3-rank-criteria-31)

For a pair in a transversal, its opposite cell's excess relative to the transversal minimum is at most that cell's excess relative to the global minimum. Therefore, for the normalized Gram matrix, the absolute off-axis correlation is at most
\[
b=\frac{X+2.255}{K-0.522}.
\]
The safe interval on its diagonal is \([K-0.522,K+X+0.367]\). For two marks of distinct abscissae, both their sum and difference are nonidentity. Their heights are at least \(K_{\rm fg}-0.354\). Consequently the normalized absolute same-axis correlation is bounded by
\[
a=\frac{K+X+0.367-(K_{\rm fg}-0.354)/2}{K-0.522}.
\]
The exact same-axis expression can improve the pair's cap by taking the minimum with \((|H_{ij}|+0.3475)/(K-0.522)\), where \(H_{ij}\) is half the same-axis leading formula including the exceptional-place contributions. Use the bounds independently for each pair if the data are available.

For seven suitable cells all same-axis comparisons have distinct abscissae. To see this, sort the rows and columns by their levels. Along a fixed row the cube of the abscissa, up to a row-constant factor, is \(f(A)=(A+x)(A+y)/A\), where \(A\) is the cell value and \(x,y\) are the shifts to the other two rows. This follows by extracting the product of the three row cells from the four arm products. For \(A<B\), equal values of \(f\) require \(AB=xy\). In the middle row the shifts have opposite signs. In the largest row \(|x|,|y|\) are strictly smaller than \(A\) by positivity. Only the smallest row permits a coincidence, and three distinct positive \(A\)'s allow at most one pair with prescribed product. The same holds for columns. Choose two deletions in different rows and columns covering the colliding pairs, adding an arbitrary eligible deletion if fewer than two are needed. The remaining seven contain ten same-axis pairs and eleven transversal pairs. The abscissa ordering was also used in the same owner's earlier packing analysis.

For their correlation matrix \(C\), the trace inequality \((\operatorname{tr}C)^2\le \operatorname{rank}(C)\operatorname{tr}(C^2)\) implies rank greater than three if \(10a^2+11b^2<14/3\). The three hypotheses give
\[
a\le\frac{0.575K+0.544}{K-0.522},\qquad
b\le\frac{0.05K+2.255}{K-0.522}.
\]
Both functions decrease, and at \(K=14\) the claimed inequality holds in exact rational arithmetic. The threshold 14 uses the sharpened floor correction 0.354. With the earlier correction 0.5216, the threshold of this trace estimate is about 14.06 and \(K\ge15\) suffices. For \(K\ge6\) under \(X\le K/20\), any transversal has three strictly diagonally dominant rows since \(K-0.522>2(X+2.255)\). Its principal minor is positive definite. The general trace argument is a degree-two spherical-code bound. The earlier packing work used related trace bounds in a different discriminant and gcd regime. [Delsarte–Goethals–Seidel, *Spherical Codes and Designs*](https://doi.org/10.1007/BF03187604)

### 3.2 Exact obstruction to the conic relaxation with only the common floor

**Written proof conditional on the prior local formulas, checked in exact arithmetic.** Consider the cone of nonnegative real combinations of all allowed \(p\ge5\) local leading matrices. Each local matrix is specified by the nine depths, the 18 transversal terms and 18 same-axis terms of one record. Keep the common good-prime floor \(q(n)=n^\mathsf{T}G n\ge K_{\rm fg}\) whenever \(q(n)\ne0\), with \(K_{\rm fg}\) the conic combination of common good-prime depths. This relaxation admits rank two and rank three at every scale. The positive-combination step here discards prime uniqueness and global product and height budgets. The bounded-error intervals allow the zero-error instance. The stronger floors for individual combinations are assessed in §3.3.

Three explicit local records suffice. All use additive values \(m+r_i+s_j\). Divide each local matrix by \(\log p\).

1. At \(p=73\), take \(r=(0,8,9)\), \(s=(0,55,71)\), \(m=76802398816\). All nine values are nonzero cubes modulo 73, all gaps are units, and \(v_{73}(D)=6\). All depths are one; every off-diagonal term vanishes. Thus the record contributes \(I_9\) and \(K_{\rm fg}=1\).
2. At \(p=31\), put \(m=2+p^3\), \(r=s=(0,-1,-1+p^4)\). The four opposite-block entries have valuation three and unit residue one after dividing by \(p^3\). All other entries are units with cube residues 1 or 2. Also \(v_p(D)=6\), yielding depth one at \(00\) and zero at all other cells. Row and column permutation puts this pole at any cell \(c\). Only the two disjoint pairs opposite \(c\) in its transversals have a nonzero transversal entry. Their Gram coefficients are \(1\) for agreeing phases and \(-1/2\) otherwise. Choose agreement probabilities independently on those two pairs, then distribute phases uniformly on each connected component of the two chosen edges and the free vertices. All other comparisons have agreement probability \(1/3\), so the axial expectation is zero, even where individual bonuses are positive. Thus the average contributes the unit diagonal at \(c\) and arbitrary weights in \([-1/2,1]\) on its two opposite pairs.
3. At \(p=13\), take \(m=1\), \(r=(0,4,7)\), \(s=(0,p,2p)\). The row residues are \(1,5,8\), all cubes modulo 13. The discriminant is a unit (\(D\equiv10\bmod13\)), all depths are zero, and bonuses are one on same-row pairs and zero elsewhere. Choose the phase agreement probability on one same-row pair and give other pairs the default \(1/3\) as before. This generates an isolated axial coefficient in \([-1/3,1/6]\). Transposition handles columns. Multiplication by a nonnegative weight gives any isolated axial coefficient.

At each split prime the labels of the nine abscissae can be chosen independently by choosing the phases of the nine cube roots. The map on phases is \(I+J\otimes I+I\otimes J\) over \(\mathbf F_3\), with \(J\) the \(3\times3\) all-ones matrix. It is invertible because the two added terms commute and both square to zero. This phase argument and the local formula belong to the same owner's earlier work on same-axis pairings. Nonzero unit cube residues lift by Hensel at the displayed primes. Direct discriminant and bonus checks are in `check_gram.py`.

The rank-two witness is the \(3\times3\) array of vectors with rows
\[
(20e_1,21e_1,22e_1),\qquad
(14(e_1+e_2),15(e_1+e_2),16(e_1+e_2)),\qquad
(20e_2,21e_2,22e_2).
\]
Its Gram matrix is \(I_9\) plus the records above. At each cell \(c\) give its singleton-pole record weight \(G_{cc}-1\). Every opposite pairing belongs to \([0,352]\), while \(G_{cc}-1\ge391\), so the two agreement probabilities exist. Supply the actual same-axis pairings using the third record. For rank three take the rows \((20e_i,21e_i,22e_i)\), \(i=1,2,3\), with every opposite pairing zero. Both families have nine distinct vectors up to sign and generate \(\mathbf Z^r\) by consecutive differences on the constant-direction rows. Hence every nonzero integer combination has squared length at least \(1=K_{\rm fg}\), with equality for some differences. Scaling the Gram and the weights together gives arbitrarily large common depth with that floor. This is a feasibility obstruction to any LP or SDP exclusion whose only input is this cone and the common floor. The earlier rank-two search additionally used local combination floors that are stronger.

### 3.3 Which cuts distinguish the witnesses from the arithmetic problem

**Written proof given the earlier type-1 depth statement.** Fix cell \(c\) and the two pairs \(a,b\) and \(a',b'\) opposite \(c\). Restrict to good single-pole primes at that cell. Let \(W\) be the total pole mass on this selection and let \(g_1,g_2\) be the contributions of this selection to the two Gram entries. For each pair the type-1 part has mass \((W+2g_i)/3\). The overlap of the two type-1 parts has mass at least \(\max(0,(2g_1+2g_2-W)/3)\). On this overlap \(P_a+P_b-P_{a'}-P_{b'}\) has depth at least three times the cell's depth by the previous attack's local formula. Thus, for a nonidentity combination, it gives the linear lower bound
\[
\widehat h(P_a+P_b-P_{a'}-P_{b'})
\ge K_{\rm fg}+\max(0,2g_1+2g_2-W)-0.354 .
\]
The common and selected depths count disjoint primes. This is a projected version of the earlier individual combination floors. Exact equality to the identity requires a separate branch.

At \(c=00\) the rank-two witness has \(W=399\), \(g_1=330\), \(g_2=336\), and the corresponding combination is \(-e_1\) with squared height \(1\). The floor would require at least \(934-0.354\). This rejects its indicated decomposition for every phase coupling with those marginals at that cell. The same cut is violated at all six cells in the first and last rows of the displayed witness, and adds nothing at the three middle-row cells. The phase-sensitive rank-two example with rows constant at \((e,e,e+f)\) uses the identity branch: the four-term word vanishes at all nine cells. Its certification uses the diagonal and transversal entries and permits exact relation escapes. [Referee comparison and exact checks](../../reviews/wildcard/REVIEW.md#44-consistency-with-the-siblings-rank-two-solution) The rank-three witness above has zero opposite pairings, and this particular family of cuts adds nothing to its indicated decomposition.

**Written proof given the same-axis local formula.** There is an additional rational-integer budget on a same-axis pair. For distinct integral arm products \(u,u'>0\), put \(g=\gcd(u,u')\), \(a=u/g\), \(b=u'/g\). For the nonexceptional axis bonuses of the earlier formula,
\[
 B_1\le \log|a-b|,\qquad B_\omega\le\log(a^2+ab+b^2).
\]
At a positive bonus prime the arm valuations agree, say \(r\), and the preferred phase is \(\zeta\). Work in the good model over the local extension, with values \(X,Y\), \(X',Y'\), and common formal pole depth \(h\) (or \(h=0\) for integral points). The phase ratio is a cube root of unity modulo the prime. Since \(p\ne3\), factoring gives
\[
 v_p(X^3-X'^3)=v_p(X-\zeta X')+2v_p(X).
\]
The intrinsic axis bonus is \(v_p(Y-Y')+3h-3(v_p(X)+2h)\). Using the curve equation and \(v_p(Y+Y')\ge-3h\) bounds it by \(v_p(u-\zeta u')-r\). For phase 1 this is bounded by \(v_p(a-b)\). For a nontrivial phase it is bounded by \(v_p(a^2+ab+b^2)\) by the cyclotomic factorization, since there is just one matching phase at \(p\ne3\). If \(a,b\) are both units the factors for different phases are disjoint at these primes. Summing with weights \(\log p\) proves the stated budgets. The argument uses rational integrality through the integer factors and the product formula. It supplies explicit arithmetic data for an LP and yields no height cap by itself.

**Dead end.** Summing the local Gram matrices with free nonnegative weights and keeping only the common minimum gives rank-two and rank-three counterexamples, so any proof along that route needs retained arithmetic budgets or combination depths.

**Next steps.** Add the phase-overlap cuts and analogous cuts for the other supports to a rank-two certificate search, along with same-axis product budgets and the equality branches. Separately, use the four-mark search with certified basis and torsion data on a fixed twist after a height cap or another exhaustive enumerating condition is available.

## Replay

Run from this folder.

- `nice -n 19 python3 -B check_gram.py` checks the three local records, all 45 entries of both rank witnesses, the overlap-cut violation and the rank-four threshold.
- `nice -n 19 python3 -B grid_search.py --self-test` runs the exact repeated-grid and group-arithmetic controls.

The prior unpublished reading covered the same owner's physics, Potts, packing, lattice, theta, Klein, Coble, wildcard, anomaly, ideal, kill and hunt analyses, plus the same-axis and rank-two reports. No priority claim is made for the statements here.