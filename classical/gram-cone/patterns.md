# Pattern matrices and horizontal differences

**Scope and evidence.** Written cone calculation, with an exact finite enumeration in the [replay](certificates.py). The scalar height, finite transversal shapes and packet pairings were refereed in the same owner's earlier attacks. The 18 same-axis entries and the compatibility of phases now also have an [independent referee report](../../reviews/sameaxis/REVIEW.md). The cone concerns freely weighted admissible local records. The arithmetic assertion that any such sum is the Gram matrix of a rational square would be much stronger and is false for the rank-two example with its specified depth masses.

## Explicit lists

Write \(F_{ij}=E_{ij}+E_{ji}\) for the symmetric off-diagonal matrix unit, and \(d_O=\sum_{i\in O}E_{ii}\). Indices \(i,j\) may represent cells in row-major order. All matrices here use ordinary off-diagonal pairings, rather than twice the pairing.

* A packet on three indices has the seven generators \(I_3\) and \(E_{cc}+\alpha F_{ab}\), for each opposite pair and \(\alpha\in\{1,-1/2\}\). A common minimum has weight \(k\); the excess at a pole has weight \(x\). The eigenvalues of each excess generator are \(1,\alpha,-\alpha\), including multiplicities. At the real place use the excess over the minimum individually even when the lower two depths differ. The exact local formulas and uniform bounded corrections handle that defect.
* For nine cells a finite depth layer is a subset \(O\) such that no transversal meets \(O\) twice. A layer of height \(\Delta\) adds \(\Delta\,d_O\) to the diagonal. For each transversal meeting \(O\) once, let \((a,b)\) be its opposite pair. Add \(\Delta\alpha_{ab} F_{ab}\), where \(\alpha_{ab}=1\) if the two low phases agree, or \(-1/2\) otherwise. Axial entries in these generators are zero. Different layer weights on the same local record are retained. The labels can be represented by a coloring of the nine cells in \(\mathbf Z/3\), because the active edge phase is the ratio of leading residues of the local abscissae inside a common valuation and cube-residue group. The integer 2 or \(-1\) in the twice-pairing convention is thereby divided by two.
* Include both \(+F_{ij}\) and \(-F_{ij}\) for each of the 18 same-axis edges. The proof below shows that their whole linear span lies in the good-place cone. These signed generators are **not** predictions that a single prime affects no other entries.

The following is an indexed finite list, with unit entries determined by the rules above. The congruence data may couple the directions within one prime.

| Kind of \(O\) | Number of supports | Distinct opposite-edge patterns per support | Matrices |
|---|---:|---:|---:|
| All cells | 1 | 1 | 1 |
| A singleton | 9 | 4 on two disjoint edges | 36 |
| A transversal | 6 | 8 on three disjoint edges | 48 |
| A corner plus the opposite \(2\times2\) block | 9 | 12 on a four-cycle | 108 |
| Signed same-axis edge | 18 | 2 | 36 |

There are 229 generators. The list is not asserted minimal. A subset of a common axis contributes the sum of its singleton generators since no transversal meets two of its cells. The empty subset contributes zero. The 50 subsets including empty and full give these cases by direct inspection of all 512 masks. On the four-cycle, an equality/inequality pattern is feasible exactly when it does not have a unique inequality. For oriented differences the stronger condition is zero signed sum around the cycle; before forgetting orientations this leaves 14 phase-tuples modulo conjugation per corner. Thus only \(45+84+9\cdot14+1=256\) of the 499 pure depth-and-phase atoms can pass that compatibility test. This reduction alone does not remove either singleton witness. A corner is above the **global** minimum but need not be an excess on a transversal through it.

### Why these generate exactly the good-place cone

At a good residue characteristic \(p\ge5\), which may divide the twist, write \(V=v_p(D),\ r_i=v_p(u_i)\) for the raw arm product \(u_i\), and \(e_i=(V-3r_i)^+/6\). For an axis pair, let \(g=T(B-A)\) be its ordinate-gap parameter as in the main report. In the prior same-axis formula, unequal depths give no excess. For equal depths \(e\) the bonus in valuation units is
\[
 b=(v_p(g)+V/2-3\min(r_i,r_j)-3e)^+ .
\]
The entry is \(-b\log(p)/3\) at equal phases and \(b\log(p)/6\) at unequal phases. These weights are distinct from the depths \(e_i\). Inclusion in the listed cone follows by peeling the sorted positive depth layers and using the signed axis entries.

For the reverse inclusion it suffices to work at \(p=31\), where \(2\) is a cube and all three phases occur. First use the additive grid \(M_{ij}=1+p(3i+j)\), \(0\le i,j<3\). All entries have cube roots in \(\mathbf Q_p\), all depths are zero, \(D\equiv-3\bmod p\), and all axis bonuses are positive. The nine choices of phases of the cube roots act surjectively on the nine phases of arm products: the matrix over \(\mathbf F_3\) is \(I+J\otimes I+I\otimes J\). The two extra summands commute and cube to zero even in sum. To isolate one axis edge average over all arm phases, constraining its two endpoints to have equal labels, respectively a fixed nonzero difference. Every other edge averages to zero because its endpoints have a uniform relative phase. The chosen edge has opposite nonzero signs in the two averages. This proves axis lineality using actual \(31\)-adic records and nonnegative weights.

To realize the other generators choose \(M_{ij}=a_i+b_j\) with the following inputs. The vector of valuations of the roots and \(v_p(D)\) can be checked as small integers by the replay; unit residues are checked to be cubes, so Hensel supplies actual local roots. The discriminant here is \(D=(e_2(a)-e_2(b))^2-4(\sum a+\sum b)(\prod a+\prod b)\). Put \(q=31^3\).

| Support | \(a\) | \(b\) | Nonzero values of \(6e_i\) |
|---|---|---|---:|
| singleton \(00\) | \(1+q,q,(1+p)q\) | \(1,0,2pq\) | 6 |
| diagonal | \(q,1+q,2+q\) | \(0,-1,-2\) | 6 |
| corner \(00\) and block | \(q,1+q,1+p+q\) | \(0,1,1+p\) | 3 |
| all | \(1,1+p^2,8\) | \(0,p^2,3p^2\) | 1 |

Changing arm phases as above gives the permitted opposite-edge signs. Use axis lineality to erase the resulting axis entries. Permuting rows and columns suffices for all supports. Equal values off an axis in a seed can also be separated by arbitrarily small additive parameter perturbations preserving the finite valuations. This is local realizability. Independent choices of roots at \(p=31\) need not be the phases of positive rational cube roots in one global square.

For 2 and 3 the exact same-axis contributions are the local contrast of the invariant depths of the real and CM-twisted differences, with coefficients \((-2,1,1)/6\) for the ordinary Gram entry. The same contrast works at the infinite place with the absolute weights. In all three cases an axial scalar belongs to the free axis direction. The finite depth layers at 2 and 3 use only equal phases. At infinity discard layers meeting a transversal twice. Their total thickness is at most \(6\delta\), charging each to a second-minus-first defect, with \(\delta=\log(2+\sqrt8)/6\). This changes each diagonal or transversal entry by at most \(6\delta\). Keeping the exact exceptional-place axis contrasts, every true positive rational grid thus has \(G=M+E\) with \(M\) in the 229-generator cone and
\[
 \|E\|_{\rm op}\le 0.5216+4(4.504/2)+4(0.695/2)+30\delta<18.80 .
\]
Here \(0.695\) is the same-axis twice-pairing remainder, from the prior same-axis calculation; its underlying scalar constants are the prior referee's safe real/complex bounds. At the real place the packet opposite-\(c\) term is \(e_c-\min_T e\), so peeling an invalid layer changes an entry by at most its thickness even when two cells are high. All 45 entries now have a refereed formula. To reconstruct exact corrections, also retain the clipped valuations of t at 2 and of t+1 for units at 3, as specified by the same-axis referee. The cone and its reverse inclusion were verified separately. [Cone referee](../../reviews/gram-cone/REVIEW.md)

### Why no positive spectral constant exists

Sum the nine singleton generators using equal phases throughout, and add \(+F_{ij}\) on every axis. This gives the all-ones matrix \(J_9\). The whole ray \(tJ_9\), \(t>0\), is positive semidefinite of rank one. On the positive-semidefinite portion of the cone the best lower constant for \(\lambda_{r+1}/\operatorname{tr}\) is exactly zero for \(r=1,\ldots,5\). On the unrestricted cone even a nonnegative spectrum is not guaranteed. Similarly the three equal-phase singleton packet matrices sum to \(J_3\). A single packet can genuinely have unbounded height in rank two in a family of rational lines. None of these calculations concludes that a positive distinct rational nine-cube square exists.

The zero-gap part of the normalized PSD cone has an exact test in the weights: form the above explicit linear combination, require every principal minor to be nonnegative and every order-\((r+1)\) principal minor to vanish, and normalize trace to 1. Sufficiency follows by Gram factorization of a PSD matrix, which has an independent set of \(r+1\) columns if its rank exceeds \(r\). Thus the description is finite and semialgebraic; it is not a classification of global squares or a kernel of a linear map. The six scalar relations \(K_T+\sum X_i=\log H_T+O(1)\) do not themselves prevent \(J_9\): with the exhibited masses \(K_T=0\) and each right side can grow like three times the cell height. The prior physical rank-one theorem for scalene packets excludes its literal rank-one realization. The identity \(K_T+\sum X_i\) requires a mid-minus-min real correction if one tries to use a single scalar maximum; only the safe inequalities are used here.

## Horizontal differences

The fixed map of the normalized grid cover
\[
 \Psi=(P_{i1}-P_{i0},P_{i2}-P_{i0})_{i=0}^2\ \longrightarrow E^6
\]
is generically finite to its image. Here the source is the projective grid fourfold after the finite discriminant normalization, away from \(D=0\), and \(P_c\) are the transported sections on a fixed \(j=0\) curve. To check the differential take the point of the additive-value base with every \(M_{ij}=1\) and allow cube-root phases. All roots and \(D=-3\) are units, so the cover is étale there. In characteristic zero the cube-root grid cover is irreducible on its normalized chart: the eight ratios of the other linear forms to \(M_{00}\) are independent modulo cubes, by valuation on their eight distinct hyperplanes. Each component of the further finite discriminant cover dominates that chart's cube-root cover; at this étale point its discriminant phase only multiplies the differential by a common nonzero scalar.

At the point the cell ordinate factors \(L_{ij}\) all equal \(-1\), and \(X_{ij}\) is a common factor times the arm phase \(\eta_{ij}\). Differentiate \(X_{ij}\propto u_{ij}/D^{1/3}\). The invariant differential \(dX_{ij}/(2Y_{ij})\) is a common nonzero multiple of \(\eta_{ij}(R_i+C_j)\), where the tangent coordinates have \(\sum R=\sum C=0\). Indeed before quotient by common scaling \(dM_{ij}=r_i+c_j\), the arm sum is \(r_i+c_j+\sum r+\sum c\), and \(dD/D=(4/3)(\sum r+\sum c)\). The latter follows from symmetry and homogeneity of degree four. Centering \(r,c\) gives the formula.

Choose phases constant on row 0 and nonconstant on each of rows 1 and 2. Such phases occur by the invertible arm matrix; fixing the projective root \(c_{00}=1\) may require multiplying all phases by the same unit, without affecting this property. If all six horizontal differences have vanishing differential, row 0 forces \(C_j\) constant, hence zero. Rows 1 and 2 then give \(R_1=R_2=0\), and \(R_0=0\). The differential has rank four, proving the assertion. This point is a smooth test point on the algebraic cover, not a physical distinct square.

Consequently on some nonempty Zariski open of each component, source height is \(O(1+h(\Psi))\). For example take an affine open where the map is finite, express each source coordinate as a root of a monic polynomial over the target coordinate ring, and apply the usual root height inequality after bounding coefficient heights. Finitely many affine coordinates bound the projective height on this open. The cell heights are bounded above by a linear function of that source height since the cell coordinates are rational functions there. Thus if all six horizontal differences have sublinear heights relative to an unbounded largest cell height, the sequence eventually leaves this open. This excludes the displayed row-constant directions there, at any rank. The argument gives no effective small constant and does not determine the exceptional fibers. This explicit differential test is also consistent with the earlier general rank-four image bound for six-dimensional quotients. [Index review](../../reviews/prior-cubes/REVIEW.md)

