# Exceptional curves and boundary sections, Part 3

**Result.** No anomalous curve of the six-mark surface meeting the positive distinct-entry locus has a plane image of degree at most three. The line and conic exclusions are **Prior**, as is the exclusion of relations supported on at most two coordinates. The degree-three result uses those inputs and the finite reduction and exact elimination below. The unrestricted degree-four run timed out in all five charts. The known quartic \(J_0\) gives real anomalous curves and carries no primitive rational board. \(J_1\) misses the positive locus.

In the split rounding menu for two rank-two axes, an explicit boundary section works in **393 of 465 orbits**. Every primitive board covered by one of these orbits satisfies \(\log e\le(913/3)\log 2\), with smaller bounds in the individual certificates. The referee found that 65 of these orbits, including the three coordinate pairs, already have \(\log e\le10.65\) by a triangle inequality. The sections give additional height control in the other 328. [Independent referee](../../reviews/squares-exceptional/REVIEW-PART3.md#4-4-boundary-sections-on-393-of-465-orbits) The other **72** need a different section construction or the general argument of Part 2.

## 1. Elimination without the two relation rows

**Proved here.** Write \(L_{ij}=r+it+jz\) for \(i,j\in\{-1,0,1\}\). On \(z=1\) the six radicands in row-then-column order are \(g_{R_i}=\prod_j L_{ij}\) and \(g_{C_j}=t\prod_i L_{ij}\). For a geometrically integral plane equation \(F=0\) of degree at least three, use the tangent derivation \(D=F_t\partial_r-F_r\partial_t\). It is nonzero and extends to the function field of any component of the marked cover above \(F=0\). The constant field is \(\mathbf C\). Evaluation of \(dX/Y\) on this tangent gives \(N_{i,0}/\sqrt{g_i}\), with \(N_{R_i,0}=F_t-iF_r\) and \(N_{C_j,0}=tF_t+(r+j)F_r\). In the row formula \(i\) is the pencil index.

The recurrence
\[
 N_{i,k+1}=2g_iD(N_{i,k})-(2k+1)D(g_i)N_{i,k}
\]
gives \(D^k(N_{i,0}/\sqrt{g_i})=N_{i,k}/(2^kg_i^k\sqrt{g_i})\). For five derivative rows, multiply row \(k\) by \(2^k\) and column \(i\) by \(g_i^4\sqrt{g_i}\). The entries become \(g_i^{4-k}N_{i,k}\) for \(0\le k\le4\), computed modulo \(F\). Over a characteristic-zero differential field a Wronskian vanishes exactly for lists dependent over the constant field. One proof divides by a nonzero first entry, uses row operations to pass to the Wronskian of the derivatives of the other ratios, and inducts. Thus the six minors vanish exactly when the restrictions of the six invariant forms have complex rank at most four. The dimension of the abelian image of the Jacobian of the normalized curve equals that rank, by the differential of its homomorphism to \(E^6\). The curve is anomalous exactly when the rank is at most four. The test applies to all lifts and does not depend on signs.

**Proved here, executable reduction.** This removes the pivot parameters from the 16,575 systems of Part 2. In degree \(d\), order monomials by graded lexicographic order, choose the leading degree-\(d\) monomial and make it monic. There are \(d+1\) charts, and 3,315 over \(3\le d\le80\). The six remainders give polynomial equations in the coefficients of \(F\), since division uses a monic leading coefficient. The reducible locus is the finite union of the projective multiplication images for factor degrees \(a,d-a\). On a coefficient chart those images can be computed by eliminating the factor coefficients in the corresponding monic charts. Their union is closed by projectivity. Saturating by its ideal leaves a finite scheme in each chart by the refereed index and the finiteness of the excluded set. Sign changes of \(t,z\) and their exchange act on the resulting plane factors. One can retain a single normalized equation per orbit and test all its images for positive real membership. The package here includes the coefficient system generator and a saturation option. The saturation option was not exercised on the enumeration.

To recover relation rows for a candidate, choose signs, restore the Wronskian columns, and specialize at an algebraic point where the rank is preserved. Its kernel contains the constant kernel and has the same dimension. The row-reduced constant kernel is over \(\mathbf Q(i)\) by the abelian image description, with coefficients acting through the fixed embedding in \(\mathbf C\). Clearing denominators supplies relations up to constants. The sign deck group gives the rows on every companion lift. [Prior degree bound and coefficient charts](PART2.md) · [Refereed index](../../reviews/squares-index/REVIEW.md) · [Exact rank test](wronskian.py) · [Coefficient system](wronskian_system.py)

## 2. Exhaustion in degree three

**Prior inputs.** The same owner’s earlier work excludes positive admissible anomalies over lines and conics and excludes an admissible anomalous curve with any relation supported on at most two coordinates. These inputs are Prior throughout the degree-three theorem. [Prior work and referee](../../reviews/squares-exceptional/REVIEW-PART3.md#2-2-exhaustion-in-degree-three)

**Proved here using those inputs.** Since sign characters of the induced multiquadratic extension over \(\mathbf C(F)\) are orthogonal, all constant relations split into blocks of equal square class. A block of at most two carries no relation, and one of three carries at most one. Hence there is either a selected set of four coordinates of one square class or a partition into two triples, each of one square class. A selected four may sit inside a larger block. The test on the final plane is the full six-form test from §1.

At each branch of the normalization of a candidate plane curve through an arrangement point, the XOR of the inertia masks of the lines of odd contact order must be constant on each selected block. This follows by taking valuations of the square ratios. A line with nonconstant mask on some block cannot have odd contact away from an arrangement crossing. For a cubic its total contact at arrangement crossings therefore has to be odd. At a smooth branch these orders are all one, except possibly for its one tangent. At a cusp they are all two, except possibly for its tangent. At a node apply the test separately to its two smooth branches and add their contact orders. The genus bound for a plane cubic allows at most one singular point. Bézout bounds each total line contact by three.

For each assignment, vanishing to the prescribed order in the restriction of \(F\) to each line gives linear conditions on its ten homogeneous coefficients. At an assigned singularity the three first partials must vanish too. For a forbidden line with only one contact assigned, the remaining binary quadratic must be the square of a linear form up to scale, so its discriminant vanishes. We require nonzero restrictions at the next order and at every unassigned arrangement point, adjoining the inverse of their product. A candidate with a singularity at the pencil center of any selected coordinate is impossible. Its abscissa pencil has degree \(3-\operatorname{mult}_{p_i}F=1\). If the block's square class is trivial, this is incompatible with the degree-two abscissa map on \(E\). If it is nontrivial, that coordinate gives a degree-one map from the common double cover to \(E\). All the other maps of the block then factor through this elliptic curve and produce a two-coordinate relation.

**Exact computation with script and log.** The arrangement acts by the eight plane symmetries generated by reversal of each step and exchange of the two axes. Use indices \(0,1,2=R_-,R_0,R_+\) and \(3,4,5=C_-,C_0,C_+\). The incidence search reduced the four-sets and triple partitions to nine orbits. Full rank modulo a prime certifies full rank over \(\mathbf Q\). Retained linear families are computed exactly over \(\mathbf Q\).

| Orbit | Selected blocks | Linear families | No cubic after contact equations | Pencil degree one | Rejected by the Wronskian |
|---:|---|---:|---:|---:|---:|
| 0 | \(012/345\) | 0 | 0 | 0 | 0 |
| 1 | \(0123\) | 10 | 10 | 0 | 0 |
| 2 | \(0124\) | 12 | 12 | 0 | 0 |
| 3 | \(013/245\) | 0 | 0 | 0 | 0 |
| 4 | \(0134\) | 247 | 214 | 32 | 1 |
| 5 | \(0135\) | 436 | 379 | 56 | 1 |
| 6 | \(014/235\) | 0 | 0 | 0 | 0 |
| 7 | \(0235\) | 54 | 46 | 8 | 0 |
| 8 | \(024/135\) | 0 | 0 | 0 | 0 |

The two affine equations reaching the Wronskian are
\[
 r^3-rt^2+3rt-t^2-r-t=0,\qquad r^3-rt^2-r+2t=0.
\]
Each has a nonzero five-column minor modulo its equation. Thus neither defines an admissible degree-three anomaly. All nine representative computations exited successfully. The raw log records every incidence family and every elimination answer. There were 20 and 60 seconds respectively for the incidence and coefficient stages of each orbit, with a 2 GiB virtual-memory limit. [Prior line, conic and short-relation results](../../reviews/prior-squares/REVIEW.md) · [Incidence script](cubic_incidence.py) · [Cubic elimination script](cubic_elimination.py) · [Raw cubic log](cubic_elimination.out)

**Exact computation with script and log.** In degree four, each of the five unrestricted coefficient charts had 15 seconds and the same memory limit. All reached the polynomial Wronskian entry stage and exited with timeout status 124, before computing a complete minor. Degrees five to 80 remain unrun. Of the 3,315 replacement charts, the four cubic charts are resolved for the positive locus by the nine incidence orbits and 3,311 charts remain unclassified, five with recorded attempts. The original 20 degree-three pivot/monic charts are resolved for the same locus by the same argument. [Raw quartic log](quartic_elimination.out)

**Dead end and next attempt.** Polynomial expansion already exhausts the quartic chart budget during the generic entry recursion. Impose even line-contact divisors in quartic incidence systems before expanding the Wronskians, then reduce the recurrence in the resulting coefficient rings.

## 3. Known quartics, arithmetic and the height theorem

**Prior exact computation, independently reviewed.** The known quartics are
\[
\begin{aligned}
 J_0&=3r^4-6r^2(t^2+z^2)-(t^2-z^2)^2,\\
 J_1&=5r^4-2r^2(t^2+z^2)+(t^2-z^2)^2.
\end{aligned}
\]
Above \(J_0=0\) the two relations are \(P_-+P_0+P_+=O\) on each axis, after choosing ordinate signs. Above \(J_1=0\) the endpoint coefficients are \(i\) and the central coefficient is 1 on each axis, also up to ordinate signs. Each equation has 16 sign components of degree four over the plane curve. At \(t=3,z=1\) the first equation has a real root \(r>4\), so every lift has points with positive distinct cells and real ordinates. The second equation is strictly positive for \(r>t+z>0\). The exact Wronskian controls give rank four on both quartics. [Refereed quartic calculations](../../reviews/squares-exceptional/REVIEW.md) · [Exact controls](quartic_elimination.out)

**Prior arithmetic, verified in the prior referee report.** A primitive full board has \(m=e^2\equiv1\bmod8\), \(3\nmid m\), and \(24\mid a,b\). Therefore \(J_0(m,a,b)\equiv3\bmod144\). This excludes every primitive rational board on every lift of \(J_0\). The earlier public collinear-triples result excludes the signed unit profile on a single axis. The congruence is a direct base-plane certificate and adds no stronger arithmetic exclusion. [MagicNumbers, “Collinear triples”](https://labs.ofertiber.com/magic-square/research.html?doc=research%2Fthree-prime-20260909%2Fgroup-law%2FPROOF.md)

**Consistency with the sibling's exact certificates.** Its 78 norm-at-most-two profile pairs have only the common real-profile component \(J_0\). The \(i\)-phased \(J_1\) falls outside that profile calculation and has no physical real point. Its local sieve to max coefficient 40 does cover the \(J_0\) profiles. A hypothetical rational board there would have each axis of rank at most two and hence of rank two by the axis rank-one exclusion. The sieve applies even at coincident classes and on anomalous points. For a future anomalous curve, the sieve excludes rational boards when it supplies two such small primitive axis relations or when arithmetic separately puts the board in that range. Two general Gaussian relations need not give this hypothesis. [Exact local sieve and profile elimination](../effective/REPORT.md)

**Theorem, proved here at the stated classification cutoff.** Let \(T_6\subset E^6\) be the six-mark cover for \(E:Y^2=X^3-X\). In the chart \(t,z>0,\ r>t+z,\ t/z\notin\{1/2,1,2\}\) there is no point on a geometric anomalous curve whose plane image has degree \(\le3\). The points on the known quartic lifts above \(J_0\) are excluded for primitive rational boards by the congruence. Habegger at the refereed index \(s_0=2\) bounds \(\log e\) of every primitive magic square of nine distinct positive squares whose six marks have joint Gaussian rank \(\le4\) and whose six-mark point is outside the full finite union of anomalous curves. This includes the two-rank-two-axis sector outside that union. The six-mark theorem also allows coincident classes. The explicit list required to replace the full union in this statement is incomplete from degree four onward. [Refereed height applicability](../../reviews/squares-index/REVIEW.md) · [Part 2 tower bound, written proof with constants sketched](PART2.md)

## 4. Explicit boundary sections in the split menu

**Proved here.** Denote the absolute rounded row and column coefficients by \(a_i,b_j\), \(i,j=-1,0,1\), and put \(A_i=a_i^2-1\), \(B_j=b_j^2-1\), \(c(a)=\sum_{i<j}a_i a_j\) and \(c(b)=\sum_{i<j}b_i b_j\). Write \(D_i=P_i^*(O)\) and \(\Delta_{ij}^{\pm}=(P_i\pm P_j)^*(O)\) for a same-axis pair. On the smooth cover of the plane blown up as in Part 2, the elliptic addition identity for line bundles gives a representative of \(2(L_\Phi-M)\) by adding same-axis terms \(a_i a_j(\Delta_{ij}^{+}-\Delta_{ij}^{-})\) and their column analogues to the diagonal class \(2\sum_i A_iD_{R_i}+2\sum_j B_jD_{C_j}\). Coefficient signs act by deck signs. The identity follows from the pullback of a symmetric origin bundle under an integer linear combination and \(\Delta_{ij}^{+}+\Delta_{ij}^{-}\sim 2D_i+2D_j\). The diagonal class is pulled back from \((\sum_i A_i+\sum_j B_j)H-\sum A_iE_{R_i}-\sum B_jE_{C_j}\), since \(2D_i\sim\pi^*(H-E_i)\).

For row pairs \(X_i-X_j=(i-j)t/z\). The only supports of the difference of the two \(\Delta\)'s with unequal orders are above the strict transform of \(t=0\) and above the exceptional line at \(t=z=0\). On the former exactly one \(\Delta\) has order two, according to the relative sign of the ordinates. On the latter each point tends to \(O\) with order one and their leading formal parameters agree up to sign. One sum or difference has order one and the other has order three. This follows from the divisor of \(X_i-X_j\), which has order zero there and equals \(\Delta_{ij}^{+}+\Delta_{ij}^{-}-2D_i-2D_j\). On the generic strict transform of \(z=0\) both orders are one, since the leading formal parameters have distinct squares. At pencil-center exceptional lines, either one of the two coordinates varies while the other is fixed, or both approach the same two-torsion branch (including \(O\)) with distinct squares of the leading parameters. These facts follow by substituting the exceptional direction in the two linear pencil numerators. They give equal orders for the two \(\Delta\)'s. At all other blowup lines the two abscissae are distinct. The corresponding column formula exchanges \(t,z\).

Choose nonnegative integers \(x,y,n_{ij}\) with
\[
\begin{gathered}
x\ge c(b),\qquad y\ge c(a),\qquad
x+y+\sum_{ij}n_{ij}=\sum_i A_i+\sum_j B_j,\\
x+\sum_j n_{ij}\ge A_i,\qquad y+\sum_i n_{ij}\ge B_j.
\end{gathered}
\]
Use \(x[z=0]+y[t=0]+\sum n_{ij}[L_{ij}=0]\) for the diagonal plane class, taking strict transforms and adding the prescribed differences on exceptional lines. At each pencil center the inequalities give nonnegative exceptional coefficients. The axes and the exceptional line at \(t=z=0\) have pullback multiplicity two, covering even the maximal negative coefficients \(-2c(b),-2c(a),-2(c(a)+c(b))\), respectively. The other boundary divisors have nonnegative coefficients. This gives a section of \(2(L_\Phi-M)\) supported entirely over the boundary, and cubing gives a section of \(6(L_\Phi-M)\).

**Proved here, constants from explicit inequalities.** Put \(p=\sum n_{ij}\) and \(Z=\#\{i:a_i=0\}+\#\{j:b_j=0\}\). Write \(K_R,K_C\) for the sums of minimum pole depth, including the real place. The finite-place formula of the companion report bounds the absolute local pairing term on either axis by the minimum pole depth on the opposite axis. For the real place use \(u,v>1\) in its exact expression. The inequalities
\[
\frac{(u+v)(uv-1)}{uv+1}\le2(u+v-2),\qquad
u+v-2\le4(m-b)/b
\]
for a row pair give \(|A_{\infty,ij}|\le\frac12\log((m-b)/a)+\log4\), using \(|u-v|\ge a/b\). The first inequality follows by writing \(s=u+v\), bounding \(uv\le s^2/4\) for \(2\le s\le4\), and using \(s-4\ge0\) for \(s\ge4\). Interchanging \(a,b\) gives the column bound, where \(a,b\) without subscripts are the two steps.

For each place let \(\beta_i\) be the proximity to the \(i\)-th row center: at a finite prime it is \(\min(v_p(b),v_p(m+ia))\log p\), and at infinity it is \(\log(m/(m+ia))\). Define \(\alpha_j\) by exchanging the axes. Twice a mark's local depth is \(-\log|b|_v-\beta_i\) at finite places and \(\log(m/b)-\beta_i\) at infinity. Taking the maximum over the center proximities gives the corresponding minimum depth. Only one of the six finite proximities can be positive at a given prime by primitivity and the odd numerators at 2. At infinity at most one on each axis is positive, and any negative one's absolute value is at most \(\log2\).

Use \(x\ge c(b),y\ge c(a)\) to majorize the subtracted pairing terms by \(2xK_R+2yK_C\) in \(2(h_{L_\Phi}-h_M)\). Replacing all proximities by their positive parts costs at most \(Z\log2\) from negative diagonal weights. After summing the axis valuations by the product formula, the remaining place inequality has positive term \(p\log m\) and center costs at most \((A_i-x)^+\beta_i^+\) and \((B_j-y)^+\alpha_j^+\). Each cell line has finite proximity at least \(\beta_i^++\alpha_j^+\), since at most one is positive. Its real proximity is \(\log(m/L_{ij})\ge\beta_i^++\alpha_j^+-2\log2\). Indeed \(L_{ij}\) is at most twice either pencil numerator and the smaller of those two positive proximities is at most \(\log2\) by \(m>a+b\). Each cell's proximities sum to \(\log m\). The cell loads therefore pay all center costs for a loss of at most \(2p\log2\). The canonical diagonal error contributes at most \(2Z\log2/3\), and the real pairing and the uniform pairing error for doubles contribute at most \((13/3)(c(a)+c(b))\log2\). Thus
\[
2(h_{L_\Phi}-h_M)\ge -C\log2,\qquad
C=2p+\frac53 Z+\frac{13}3(c(a)+c(b)).
\]
The split rounding inequality \(h_{L_\Phi}\le3h_M/4\) yields \(h_M\le2C\log2\). Recovering the plane from two row abscissae gives \(\log e\le h_M+\log2\) as in Part 1.

**Exact computation with script and log.** For fixed \(x,y\), left and right demands are \((A_i-x)^+\), \((B_j-y)^+\). A nonnegative \(3\times3\) cell matrix of total size \(p\) exists precisely if each sum of demands is at most \(p\). Adding the slack to one row and one column gives two equal totals. Integer transportation then constructs a witness. Enumerating all \(x,y\) selects the smallest \(C\) in this construction for each orbit. The complete list supplies the two rows, the divisor witness, and the resulting \(\log e/\log2\) bound for 393 orbits. The maximum is \(913/3\), about \(211\) on the natural log scale. The elementary triangle-inequality bound \(\log e\le10.65\) places 65 of these orbits below the reported search scale \(15\log10\simeq34.54\). It applies when both rounded rows are sufficiently dominant. The sections give new height control on the other 328. For the three coordinate pairs a direct height comparison gives the sharper \((47/46)\log2\). [Independent referee](../../reviews/squares-exceptional/REVIEW-PART3.md#4-4-boundary-sections-on-393-of-465-orbits) In the center-center orbit the sibling's direct reconstruction improves this to \(2\log e<1.15\). For the remaining 72 orbits this divisor construction has no witness. The two \((2,2,2)\) rows associated with \(J_0\), for example, require \(x+y\ge24\) with budget 18. [Boundary section list and bounds](boundary_sections.out) · [Exact orbit script](boundary_sections.py) · [Companion Gram formula](../REPORT.md) · [Center-center section](../../classical/explicit-habegger/PART2.md)

## Reproduction

Run from this directory. Use a Sage/passagemath Python with the Singular binding and SymPy as SAGE_PYTHON. The two drivers run one computation at a time and print each exit status.

~~~sh
bash run_cubics.sh "$SAGE_PYTHON" 0 1 2 3 4 5 6 7 8
bash run_wronskians.sh "$SAGE_PYTHON" 15 4 4
nice -n 19 python3 -B boundary_sections.py
~~~
