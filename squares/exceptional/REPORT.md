# Exceptional curves and effective heights for two rank-two axes

**Outcome.** The six-mark surface has independently refereed sharp index $s_0=2$. There are genuine anomalous curves above the quartic $J=0$ in the real admissible locus. They contain no primitive square board. A second quartic arises for Gaussian unit coefficients and misses the real admissible locus. Below are exact finite tests for small relation pairs, a degree and coefficient bound for **all** exceptional curves meeting the affine chart, and an algorithm for a uniform height bound outside them. The full enumeration and the numerical height bound have yet to be evaluated.

The prior results cited here are from the same owner's earlier attack. The exact local Gram formula and its two-axis coupling are in the companion squares report. The present report uses those estimates for context and treats geometry, relation searches and the effective height argument separately.

## 1. Six and eight marks

**Dictionary and six-mark index (prior construction, independently refereed index).** Use homogeneous plane coordinates $[r:t:z]=[m:a:b]$, and $L_{ij}=r+it+jz$ with $i,j=-1,0,1$. Orient and, when needed, exchange the steps so $a>b>0$. The six normalized abscissae are
\[
 X_{R_i}=(r+it)/z,\qquad X_{C_j}=(r+jz)/t.
\]
Write $T_6\subset E^6$ for the projective closure of these six marks on $E:Y^2=X^3-X$, with all choices of signs. On the chart $tz\prod L_{ij}\ne0$ it is the multiquadratic covering with radicands
\[
 z\prod_j L_{ij},\qquad t\prod_i L_{ij}.
\]
Indeed multiplication of an ordinate by the square of its abscissa denominator removes the cube in the denominator of $X^3-X$. The signs are independent because a putative product of radicands with exponent bits $u_i,v_j$ has valuation $u_i+v_j$ along $L_{ij}=0$. All six bits would have to agree. The all-ones vector has odd valuation along $t=0$. Thus the degree is 64.

Any two abscissae are projections from distinct centers of pencils of lines in $\mathbf P^2$. The row centers are $[-i:1:0]$, and the column centers $[-j:0:1]$. Two abscissae generically recover $[r:t:z]$ by intersecting the two lines. On the smooth chart write $\omega_k=dX_k/(2Y_k)$ for the invariant one-forms. The $\binom62$ nonzero wedges $\omega_k\wedge\omega_l$ have distinct sign characters. For a rank-two Gaussian matrix $\Phi$, the two-form of the quotient $E^6\to E^2$ pulls back to their linear combination with coefficients the minors of $\Phi$, acting through the fixed embedding $\mathbf Z[i]\hookrightarrow\mathbf C$. At least one minor is nonzero. Every abelian-surface quotient is isogenous to $E^2$ by Poincaré reducibility, so every such quotient is dominant on $T_6$. Habegger's Corollary 2 gives $T_6^{\rm oa,[2]}\ne\varnothing$. The index is never below the dimension, so $s_0=2$. Rémond's closedness makes the excluded set a finite union of curves. It includes the curves above the nine zero-cell lines, where the corresponding row and column marks are at two-torsion. The generic curves over $t=0$ and $z=0$ have three marks at infinity and are also anomalous. [Habegger, Corollary 2](https://user.math.uzh.ch/habegger/abvar.pdf) · [Rémond III, Theorem 1.4](https://ems.press/content/serial-article-files/43213)

A board with both axes of rank two has joint Gaussian rank at most $6-s_0=4$. For distinct positive quadratic classes the rank is exactly four, because the two twist eigenspaces are independent and positive-class points are real, so Gaussian relations split into integral real and imaginary relations. Coincident classes can lower the joint rank.

**Eight marks (written deduction here using the same index test).** Append the central marks of the two opposite-pair progressions with steps $a+b$ and $a-b$. Each is the point with normalized abscissa $r/(t\pm z)$, on $E$, and physical ordinate a product of the three roots at $m,m\pm(a\pm b)$ before dividing by $(a\pm b)^{3/2}$. Its radicand after clearing the denominator is
\[
 (t\pm z)\,r\bigl(r-(t\pm z)\bigr)\bigl(r+(t\pm z)\bigr).
\]
Call the joint closure $T_8\subset E^8$. At the lines $t+z=0$ and $t-z=0$ only the corresponding new radicand has odd valuation. Thus a square product must omit both new bits, and the previous six-bit proof applies. The degree over the plane is $2^8$. The two new pencil centers are $[0:\mp1:1]$, distinct from each other and the six old centers. All 28 wedge forms are again nonzero with distinct sign characters. Hence all abelian-surface quotients are dominant on $T_8$ and its sharp generic index is also $s_0=2$.

This gives qualitative bounded height up to joint Gaussian rank $8-s_0=6$ on $T_8^{\rm oa,[2]}$. With four distinct classes the two diagonal marks are nontorsion and in separate character spaces, so the joint rank is $r_a+r_b+2$. In that case the enlarged range still requires $(2,2)$. Coincidences can bring some higher six-mark ranks into range if the new marks contribute fewer than two independent directions. Every lift of a six-mark anomalous curve meeting the chart has joint span dimension at most $4+2=6$ in the eight-mark product, so it remains anomalous. The larger range cannot remove any old exceptional curve, and new exceptional curves can appear. [Habegger, Corollary 2](https://user.math.uzh.ch/habegger/abvar.pdf)

## 2. Uniform degree and coefficient bounds for exceptional curves

**Written proof here.** Let $W_N$ be the normalization of $\mathbf P^2$ in the function field of $T_N$ for $N=6,8$. The branch lines for $W_6$ are exactly the nine cell lines and $t=0,z=0$. For $W_8$ add $t+z=0,t-z=0$. Every divisorial inertia group is of order two, since locally at a line the extension is obtained from square roots of units and at least one root of a uniformizer. Away from the branch lines the model is finite étale and identifies with the marked surface chart. With $\pi:W_N\to\mathbf P^2$ and $H$ a line, codimension-one Riemann–Hurwitz gives
\[
 K_{W_6}\sim_{\mathbf Q}\tfrac52\pi^*H,\qquad
 K_{W_8}\sim_{\mathbf Q}\tfrac72\pi^*H.
\]
These are canonical Weil divisor classes on the normal covers of the original plane. In particular \(2K_{W_6}\sim5\pi^*H\) on that normal model. On the smooth six-mark model over the blown-up plane no crossing produces an \(A_1\) point, and the invariants are \(K^2=96\) and \(e=384\). The canonical class on a resolution differs from the pullback by exceptional divisors, which have zero intersection with the pullback of a plane line. The invariant forms pull back holomorphically on the resolved model, so the same intersection bound applies there. [Smooth model](PART2.md#1-a-smooth-cover-and-the-quotient-menus)

Let $C$ be an anomalous curve meeting this chart and $B=\pi(C)$. There are two independent Gaussian rows whose elliptic maps are constant along $C$. Both pulled-back one-forms annihilate its tangent, so their wedge vanishes along $C$. The wedge is nonzero on the surface by the sign-character argument. It has no poles at any divisorial generic point of $W_N$. Each rational mark extends there by properness of $E$, and the pullback of a regular invariant form is regular at the smooth codimension-one point of $W_N$. The wedge therefore gives an effective canonical divisor containing $C$. Intersecting with $\pi^*H$ yields the bounds
\[
 [\mathbf C(C):\mathbf C(B)]\deg B\le 160 \text{ for }N=6,
 \qquad
 [\mathbf C(C):\mathbf C(B)]\deg B\le896 \text{ for }N=8.
\]
In particular the remaining six-mark physical candidates have plane degree between 3 and 160. Prior written exclusions with Lean-checked identities cover degrees 1 and 2 and any curve with a relation supported on at most two coordinates. Rémond already proves finiteness of the quotient directions and general degree bounds. The estimates here use the specific branch divisors and invariant forms. [Rémond III, Theorem 3.1 and Proposition 3.2](https://ems.press/content/serial-article-files/43213)

There is also a finite enumeration in *coefficients* for the six-mark geometry. For the normalization $C^\nu$ of such a curve, each coordinate map $f_i:C^\nu\to E$ has degree at most 80, since the abscissa map factors through a linear pencil on $B$ and the map $E\to\mathbf P^1$ has degree two. Constant maps have degree zero. For the six-mark product polarization \(M=\sum_i\mathrm{pr}_i^*[O]\), this also gives \(M\cdot C=\sum_i\deg f_i\le480\). After subtracting a base point, let $u_i:J(C^\nu)\to E$ be the induced homomorphisms. Use the integral Hermitian form on $\operatorname{Hom}(J(C^\nu),E)$ given by $u_i u_j^\dagger\in\operatorname{End}(E)=\mathbf Z[i]$, where the dual uses the principal polarizations. Its diagonal is $\deg f_i$ by norm followed by pullback. The form is positive on the free Gaussian module, since the diagonal of every nonzero linear combination is the positive degree of its associated map. Its Hermitian extension is positive definite on an independent span, equivalently by the polarized differential norm on the Jacobian.

Write $r_C\le4$ for the dimension of the smallest abelian translate containing $C$. It equals the Gaussian rank of the $u_i$. Choose an independent sublist of size $r_C$. Cramer's rule using its Gram matrix gives $6-r_C$ independent integral Gaussian relations, up to constants, clearing denominators by the determinant. The coefficients are Gram minors (including mixed minors replacing one column). The exterior-product Cauchy–Schwarz inequality and Hadamard bound each by $80^{r_C}$. In particular two independent coefficient rows can always be chosen with absolute values at most $80^4=40{,}960{,}000$. The analogous eight-mark bound is $448^6$. These are geometric bounds on relations *holding identically on curves*, independent of the height of any point on the curve.

For each pair one can enumerate the factors of a norm of the pulled-back wedge and test the lifts of each factor. The curve's normalization comes from factoring the radicands over its function field, and a relation is constant if and only if its pulled-back one-form vanishes there. Thus the large finite coefficient menu gives an algorithm to list all chart anomalies. The exact search below evaluates smaller slices of that menu. The big menu is finite but was not enumerated.

For an admissible six-mark curve there is a further pruning rule. On the function field of its plane image, the sign characters of the six square roots split the pullback of every constant relation into blocks. A block with a relation needs at least three coordinates by the prior exclusion. Two relations therefore require either two dependent disjoint triples, or a block of at least four coordinates carrying at least two relations. In particular it is insufficient to examine only disjoint triples. [Prior work: SixAxisPair and SixAxisPairResidual]

## 3. Exact small-pair computation

**Algorithm and evidence.** `classify.py` uses exact integer polynomial arithmetic via Python-FLINT. On $z=1$ the row form has numerator $(1,i)$ over the row radical, with $i=-1,0,1$ here an index. The column numerator is $(t,-(r+j))$ over the radical with square $t\prod_iL_{ij}$. An irrelevant common factor 2 in the differential is omitted. For two relations on disjoint triples the determinant of their numerators, after clearing denominators, is an element in four relative square-root variables. Take the sign norm and factor it in $\mathbf Q[r,t]$. Gaussian conjugation of the coefficient unit phases can be absorbed by changing signs of those particular marks, so the norm is rational in the tested cases.

For a factor $F$ of this norm, a tangent on its generic smooth point is $(F_t,-F_r)$. Evaluate both relation forms on that tangent. For each triple, the sign norm of this evaluation modulo $F$ is zero exactly when that relation vanishes for one of its sign choices. As the supports are disjoint, the two choices combine. The same test applies over geometric factors of $F$, since the rational irreducible factors have conjugate geometric components and all the tests are Galois invariant on the cases run. The factorization and tangent test therefore classify the **plane projections of positive-dimensional fibres for all constant translates of a tested pair**, on the chart. The factors killed by the tangent test may still meet a zero fibre in isolated points. The `--scope zero` mode of `classify.py` computes their polynomial locus for the unit cases. Boundaries are recorded separately.

**Results (exact computations).** For the 16 pure-axis phase pairs with all nonzero coefficients Gaussian units, up to independent mark signs and multiplying an entire relation by a unit, only two plane projections survive. The center coefficient phase is fixed at 1 on each axis. They are
\[
\begin{aligned}
 J_0&=3r^4-6r^2(t^2+z^2)-(t^2-z^2)^2=0
 &&\text{for phase pattern }(1,1,1)\text{ on both axes},\\
 J_1&=5r^4-2r^2(t^2+z^2)+(t^2-z^2)^2=0
 &&\text{for phase pattern }(i,1,i)\text{ on both axes}.
\end{aligned}
\]
The remaining phases have no curve on the chart. For 49 ordered pairs of primitive real triples with coefficients in $\{1,2\}$ up to signs, the only curve is $J_0$ for the all-ones pair. The nine mixed disjoint support partitions give no curve for any of the 16 Gaussian-unit phase pairs per partition (144 tests). The representative ordered nonunit pair $(1,4,5)/(2,3,5)$ gives no curve in any translate. These last magnitudes are allowed by the prior arbitrary-height exclusions. None of these tests is a completeness assertion for arbitrary overlapping supports or larger coefficient norms.

**Lifts and real versus rational boards (written proof).** For zero sum of a triple with distinct signed abscissae $x_1,x_2,x_3$, collinearity of the three points is necessary and sufficient. If the line has slope $u$ and intercept $v$, comparison with $(X-x_1)(X-x_2)(X-x_3)$ gives $u^2=s_1$, $2uv=-(s_2+1)$, $v^2=s_3$ for the elementary symmetric polynomials. Elimination gives $(s_2+1)^2=4s_1s_3$. The phase $i$ negates the corresponding abscissa. The resulting pair of quartics for arbitrary units is computed by `zero_fiber`. After dividing out their common factor, the residual exact locus is obtained by taking the roots of the computed resultant in $t$, retaining $t
e0$, and taking the common roots of the specialized two polynomials in $r$. The two axes then lift by the line-slope and intercept equations. This description uses distinct signed abscissae, as hold on the physical chart. The only positive-dimensional components are the two common factors displayed above.

Both projective quartics are geometrically integral. Differentiating gives exactly two ordinary nodes for each, at $r=0,t=\pm z$. A decomposition into two or more components of total degree four would contribute at least three pairwise intersections counted with multiplicity, by Bézout. Two ordinary nodes cannot account for this. Along either quartic the two line slopes determine the ordinates, up to one sign per triple. The function field of the chosen zero-sum lift is $\mathbf C(J_\nu)(\sqrt r,\sqrt{r/t})$ on $z=1$, since the squares of the two slopes are $3r,3r/t$ for $J_0$, and $-r,-r/t$ for $J_1$. The classes are independent. At a branch of a node with $r=0$, $r$ has odd valuation and $t$ is a unit. At the four simple intersections with $t=0$ the valuation of $t$ is odd and $r$ is a unit. So the fixed unit pair has one irreducible lift of relative degree four. Any other sign component would have a sum that is $\pm2$ times one moving mark, so the relation with the fixed signs cannot be constant there. All 16 sign components above each quartic are covered if the coefficient signs vary.

For $J_0=0$ and $t=3,z=1$ there is a solution $r>4$, since $J_0(4,3,1)<0$ and the leading $r$ coefficient is positive. Its nine entries are positive and distinct, and the line slopes are real on both axes. Hence an anomalous curve does meet the real admissible chart. The prior congruence $J_0(m,a,b)\equiv3\bmod144$ excludes a primitive board directly in the value plane: $m\equiv1\bmod8$, $3\nmid m$, and $24\mid a,b$. The earlier public collinear-triples result is stronger, excluding a signed unit relation on either axis alone. The congruence provides a plane certificate without reconstructing the marks. For $r>1+t$ and $t>0$, $5r^2>2(t^2+1)$ gives $J_1>0$. The computed curves thus give no primitive rational square. More generally, an exact zero relation with mixed Gaussian unit phases on three real nontorsion marks is impossible: complex conjugation separates the real and imaginary coefficient groups, one of which consists of a single mark. The zero-cell boundary curves also have no physical boards. Whether any other anomalous curve contains a physical point remains to be determined by the larger enumeration and the arithmetic at its surviving curves. [Prior arithmetic: JarlskogCells] · [MagicNumbers, “Collinear triples”](https://labs.ofertiber.com/magic-square/research.html?doc=research%2Fthree-prime-20260909%2Fgroup-law%2FPROOF.md)


## 4. Specialization on a rank-two axis

**Prior mathematics, recast here.** Put $H_0=\log(2e^2)$, $b_n=4n(6/\gcd(6,n))^2$, $K_n=\sqrt{(b_n+1)^2+b_n^2}$ and $\rho=H_0/\log K_n$. The canonical height convention is for the divisor $(O)$, so $\widehat h$ is asymptotic to one half of the abscissa height. On either axis the three half-marks have heights $<H_0/8$, and every nonzero class of the group they generate has height at least $\log K_n/8$. The corresponding inequalities for the doubled marks multiply both bounds by four. In marked rank two the unique primitive coefficient row $c$ of the three doubles satisfies
\[
  \|c\|_\infty < \frac{2}{\sqrt3}\frac{H_0}{\log K_n}
    <\frac{2}{\sqrt3}\frac{H_0}{\log n}
    \quad(n>1).
\]
Thus $C=2/\sqrt3$ and $k=1$ work, with the first and sharper form valid also when the class logarithm is small. The classes $n=1,2$ give rank zero by the prior descent test. The bound is an arithmetic specialization statement on the rational twist, rather than a bound on the Gaussian kernel of a curve.

The general elementary estimate uses the $r$ marks of greatest $r$-volume as a basis of a finite-index sublattice. Cramer's rule gives an integral row for each omitted vector with every coefficient bounded by that index. Hadamard gives an upper bound $h^{r/2}$ for the volume, and Hermite gives a lower bound $(\mu/\gamma_r)^{r/2}$ for the covolume of the whole generated lattice. Hence $N-r$ independent rows have coefficient bound $(\gamma_r h/\mu)^{r/2}$. The one row in the axis case can be made primitive, and $\gamma_2=2/\sqrt3$ gives the displayed bound. The index of the resulting row lattice in its saturation is irrelevant to the bound on independent rows, but those rows need not form a basis of the full integral kernel for larger nullity. Compare Masser's specialization framework for the general arithmetic idea. [Masser](https://doi.org/10.1090/S0002-9947-1989-0951881-7)

The prior results give constraints on where rows of this size can occur.

- **Independence and exclusions, prior written with Lean components.** $H_0\le7\log K_n$ forces independence on either axis. In rank two each axis therefore has $n< (2e^2)^{1/7}/(4\sqrt2)$ using $K_n>4\sqrt2\,n$. The improved second-minimum bound restricts each odd prime factor by $p^2+1<2(2e^2)^{1/14}$. Magnitudes $(1,2,3),(1,2,5),(3,4,5)$ are excluded at all heights. The coefficient placements and other tests in the prior work strengthen these basic constraints.
- **Support, prior written with Lean components.** With $S_D=\prod_{p\mid D}p^{v_p(S)}$, rank two forces $S_D<\max(9\rho^4/4,128\rho^2/(3\sqrt3))$. This comes from the products of the four signed sums, or the product of the other half-sums and the nonzero endpoint difference when one sum vanishes. It rules out inclusion of the transverse prime support in the parallel prime support. If both triples have rank two, both steps contain a squared prime absent from the other. The support statement does not bound the primes that occur on only one step.
- **Lean scope.** The rational duplication floor and its identification with actual iterated doubles are kernel checked in `AxisRankDuplicationIteration.lean`, `AxisRankHeightLimit.lean`, `AxisRankHeightFloor.lean`, `AxisRankHeightPoint.lean` and `AxisRankHeightOrbit.lean`. `AxisRankLatticeSeven.lean` checks the abstract seventh-power lattice argument **given the modulo-19 relation hypotheses** on the selected axis. The all-axis seventh-power claim uses a separate written classification and local exclusions. `AxisRankSecondMinimum.lean` checks the integer second-minimum gap. `AxisRankResidualCharacter.lean`, `AxisRankFortyThree.lean` and the physical secant modules check identities, local depth implications and finite sign tables. `AxisRankLatticeTriangle.lean` and `AxisRankLatticeSupport.lean` check the lattice inequalities. The assembly with the canonical-height space, the all-axis cutoff and the physical support theorem is written. Heard's external rank-one exclusion is formalized modulo his primitive-divisor and rational-torsion inputs. [Heard, Remark 5.6](https://github.com/rheard/magic-squares-rank-one/blob/main/paper/rank1-exclusion.pdf)

**Exceptional ranges (prior bounds and a written consequence).** If $\log K_n\ge\eta H_0$ then the bound gives a constant relation menu. The companion Gram report also supplies one when the common finite pole depth is at least a fixed proportion of $H_0$. When both lower bounds are small relative to $H_0$, the coefficient menu above grows. The two-rank-two support theorem shows that shared primes alone cannot account for this difficulty. It supplies no cutoff for contributions from disjoint-step primes or the real place.

Some real growth is quantified by the prior step-size bounds. On one axis $1<X_i<2e^2/|D|<\sqrt2\,e^{1/2}$, so the real diagonal depth is at most $\frac14\log e+\frac14\log2$ per mark. Summing the two axis maxima improves the leading term to $\frac14\log e$, up to constants, by $e^7<11(ab)^2$. For the real off-diagonal term of the companion calculation,
\[
 |A_{\infty,ij}|\le\tfrac12\log\frac{2(X_i+X_j)}{|X_i-X_j|}
                    \le\tfrac12\log\frac{8e^2}{|S|}.
\]
The first bound uses $B+|C|\le 2(X_i+X_j)(X_iX_j-1)$ in the exact real formula. The sum of the two axis maxima is at most $\frac14\log e+\log8+\frac14\log11$. These bounds allow real terms of order $\log e$. A large real term does not create an additional unbounded $h/\mu$ regime once the class or common pole floor grows proportionally to $\log e$. It is a concrete term that must be controlled if both floors are small. The coefficient method alone still needs a uniform replacement for those floors or a separate treatment of that regime.

## 5. Effective height roadmap

### 5.1 What the literature directly supplies

**External results, applicability checked.** Habegger gives bounded height for joint Gaussian rank at most $6-s_0=4$ on $T_6^{\rm oa,[2]}$, without an evaluated constant. Viada's Proposition 5.1 gives a height term proportional to $T_{\rm aux}^{\,1-N/(ms)}\widehat h(P)$ for approximants of codimension $s$ through a point of rank $m$ in $E^N$. Here $N=6,m=4,s=2$ give $1-6/8=1/4>0$. The coefficient grows with $T_{\rm aux}$. Counting Gaussian rather than integer rank is already built into $m=4$. Rank three gives exponent zero. Using codimension one yields a decaying exponent for rank four, but one auxiliary translate cannot isolate a point on the surface. Applying the estimate independently to both axes yields individual exponents $-1/2$, and the arithmetic Bézout product of their degrees introduces factors $T_2/\sqrt{T_1}$ and $T_1/\sqrt{T_2}$. Both cannot tend to zero. An isolated rank-four point in a codimension-two torsion coset on $T_6$ also misses the strict torsion-anomaly inequality, since the expected dimension is zero and relative codimension four equals $\operatorname{codim}T_6$. The literature checked here provides **no direct numerical $B$ for this rank-four surface sector**. [Habegger](https://doi.org/10.1007/s00222-008-0170-6) · [Viada, Proposition 5.1](https://arxiv.org/abs/1609.04615) · [Checcoli–Veneziano–Viada, definition and relative-codimension-one bound](https://arxiv.org/abs/1204.1435)

On a fixed transverse curve in $E^5$, Viada's Theorem 6.1 does apply at rank at most four, with $s=1,N=5,m=4$. This is used below on explicitly computable support curves rather than directly on the surface.

### 5.2 A finite algorithm for a uniform bound

**Written construction here, unevaluated.** The strategy follows Habegger's finite family of approximants and lower bounds from positivity on the surface. For this surface the degree and mixed intersection quantities are explicit. Take a smooth projective resolution that is an isomorphism on the étale chart, and pull all line bundles back to it. Put $M=\sum_i{\rm pr}_i^*(O)$ and $L_\Phi=\Phi^*((O)\boxtimes(O))$ for a Gaussian two-row matrix $\Phi$. Heights are additive, with $h_M=\sum_i\widehat h(P_i)$ and $h_{L_\Phi}=\sum_{j=1}^2\widehat h(\Phi_j(P))$ for the canonical metrics.

For $T_N$ each projection onto a pair of elliptic coordinates has degree $d_N=2^{N-2}$. Indeed the two abscissae fix the base and the two signs are prescribed. The pullbacks of the invariant wedges for distinct unordered pairs are orthogonal: a deck sign that changes their product sign preserves integration over the smooth chart. Normalizing the invariant volume on $E$ to one gives
\[
  L_\Phi^2=2d_N\det(\Phi\Phi^\dagger),\qquad
  L_\Phi\cdot M=d_N(N-1)\|\Phi\|_F^2,\qquad
  M^2=d_N N(N-1).
\]
The first formula follows by squaring the wedge norm and applying the Cauchy–Binet identity. For the mixed term, sum the degrees from wedging each row with each coordinate form. Each squared entry of a row contributes to $N-1$ wedges. For $T_6$ the constants are $32,80,480$.

For the sector $(2,2)$ choose a real integral relation on each disjoint triple. Scale each coefficient row to length four and round its three entries to the nearest integers. Denote the two rounded rows, placed on the corresponding six columns, by $\Phi$. The squared error is at most $3/4$ on each axis. As the unrounded combinations have canonical height zero, Cauchy–Schwarz in the real canonical-height pairing gives
\[
 h_{L_\Phi}(P)\le\tfrac34h_M(P).
\]
The two squared row norms $u,v$ lie in $[10,23]$ and the entries in $[-4,4]$. The divisor $D_\Phi=L_\Phi-M$ satisfies
\[
 D_\Phi^2=32uv-160(u+v)+480\ge480,\qquad
 D_\Phi\cdot L_\Phi=32uv-80(u+v)>0 .
\]
The rounding cubes of 314 rows intersect the sphere of radius four, giving 157 rows up to sign and $157^2=24{,}649$ matrices for this sector before further symmetries. Sign reversal preserves $L_\Phi$. This menu works for distinct or coincident classes. [Exact count and orbit reduction](PART2.md)

For completeness a larger menu also handles all joint Gaussian ranks $\le N-2$. In the complex annihilator take two orthonormal rows, scale by 16 for $N=6$ or 20 for $N=8$, and round real and imaginary parts. The sum of squared errors is at most $N$. The height comparison follows by extending the canonical-height space with the complex structure from $[i]$, which is an isometry. The rounded singular values lie in $[13,19]$ or $[17,23]$, respectively. For $\ell=7$ on $T_6$ or $\ell=9$ on $T_8$, $L_\Phi-\ell M$ has positive square and positive intersection with the nef $L_\Phi$, by the displayed intersection formulas. For instance on $T_8$ the lower bound for $L_\Phi^2$ is $128\cdot17^4$ and the upper bound for $2\ell L_\Phi M$ is $18\cdot448\cdot2\cdot23^2$. The roundings and spectral constraints specify finite Gaussian matrix menus.

**From effective divisors to an evaluated constant.** Write $D=L_\Phi-\ell M$ for one matrix in the chosen menu, with $\ell=1$ in the smaller two-axis menu. Surface Riemann–Roch gives a nonzero section of some $3kD$. Indeed $(K-3kD)\cdot L_\Phi<0$ for large $k$, so Serre duality gives $h^2(3kD)=0$, and the Euler characteristic is eventually positive since $D^2>0$. A search for the first nonzero section using exact projective computations terminates. The factor 3 is convenient because the plane cubic embedding is given by $3(O)$.

There is an effective lower height comparison for a computed section $s$ off its divisor. To make the constants explicit without canonical metrics, fix a projective embedding of the resolution by a very ample bundle $A$. Take all Segre–Veronese monomials giving the height of $A^d(3M)^{\ell k}$, and multiply them by $s$. These sections of $A^d(3L_\Phi)^k$ can be represented by bihomogeneous polynomials on the graph of the map to the product of the $A$-embedding and the $E^2$ plane-cubic Segre embedding. Raise $s$ to a power and take $d$ large if needed. The surjection to sections in both sufficiently large bidegrees follows from a finite bigraded resolution of the graph ideal, or can be checked by solving the corresponding linear systems until it holds.

On the complement of $(s=0)$ the two evaluated coordinate vectors are proportional. Exact additivity for Segre–Veronese heights and the coefficient bound for evaluating bihomogeneous polynomials therefore give
\[
  \ell k\,h_{\rm Segre,M}(P)
       \le k\,h_{\rm Segre,L_\Phi}(P)+c_\Phi ,
\]
where $c_\Phi$ is an upper bound from the coefficient heights and number of monomials. Both functions $h_{\rm Segre}$ differ from three times their respective $(O)$ canonical height by explicit bounds from Viada's Proposition 2.1 and the difference between $h_2$ and the sup-norm Weil height. In particular with $C_E'=C(E)+\frac12\log 3$ one may take
\[
 \ell h_M(P)\ \le h_{L_\Phi}(P)+\Delta_\Phi,\qquad
 \Delta_\Phi=\frac{c_\Phi}{3k}+\frac{(\ell N+2)C_E'}3 .
\]
In the smaller menu this yields $h_M(P)\le4\Delta_\Phi$ away from the support of the chosen section. The Gaussian menus give $h_M(P)\le\Delta_\Phi$ since $\ell-N=1$.

**Removing the artificial support curves from the exceptions.** For every section, decompose its support on the chart and compute the linear rank of the restrictions of the $N$ invariant forms to each normalized curve. A curve of rank $\le N-2$ is geometrically anomalous, since the rank of the span of the induced maps on the Jacobian equals the dimension of its abelian translate. This also follows by factoring the pullback of invariant differentials through that abelian subvariety in characteristic zero. In every other case, select $N-1$ coordinate forms with independent restrictions and project to those coordinates. The image curve is transverse in $E^{N-1}$. The projected point has rank $\le N-2$ and Viada's transverse-curve theorem bounds its height. Compute its Chow form by exact elimination to get the degree and bound the Chow height from its coefficients. The canonical height appearing in Viada is for the plane-cubic normalization, so divide it by three to obtain the $(O)$ height here, by Proposition 2.1 and $\mathcal O_E(1)=\mathcal O_E(3O)$. [Viada, Proposition 2.1 and Theorem 6.1](https://arxiv.org/abs/1609.04615)

The larger Gaussian menus also give a second algorithm to list **all** geometric anomalies on the chart. For an anomalous curve, round an orthonormal pair in its space of constant Gaussian relations. Replace point heights in the rounding argument by the Hermitian degree norm of maps from the curve to $E$. The same inequality gives $(L_\Phi-\ell M)\cdot C<0$. An effective representative of a positive multiple must therefore contain $C$. Decomposing all finitely many supports and testing the invariant-form restriction rank gives exactly the excluded curves on the chart. This reasoning does not make the menu practical to evaluate.

Any projection to $N-1$ of the six or eight coordinates contains two row abscissae. Writing them as $x_i,x_j$ recovers $[m:a:b]=[j x_i-i x_j:x_j-x_i:j-i]$. Hence $2\log e=h([m:a:b])\le h(x_i)+h(x_j)+\log2$, since a primitive board has $\gcd(m,a,b)=1$ and $m>|a|,|b|$. The prior duplication comparison implies $h(x)\le 2\widehat h+\frac12\log2$ for the normalized rational marks. Thus $\log e$ is bounded by the sum of the two heights plus $\log2$. A formula for the sector $(2,2)$ is therefore
\[
 B=\log2+\max\left(\max_\Phi 4\Delta_\Phi,\ 
                  \max_{C'} \tfrac13\,\mathcal V_5(\deg C',h_2(C'))\right),
\]
where $C'$ runs over the chosen five-coordinate images of the non-anomalous section components, and $\mathcal V_5$ is the maximum of Viada's Theorem 6.1 bounds for ranks 1 to 4, with zero included for rank zero. This finite algorithm gives an effective bound outside the geometrically anomalous curves. A numerical value requires constructing the sections, decomposing their supports and evaluating their height data. None of those large steps has been run here.

### 5.3 Remaining computations and arithmetic

1. **Explicit exceptional list.** Finish the finite all-coefficient test of §2 or decompose the supports for the larger Gaussian menu in §5.2. The two quartics and the boundary are the classified components in the tests reported here. For any further curve meeting the real chamber, either certify that it has no primitive full lift, or determine the primitive points on its lift to the root surface. Genus and moduli alone give no effective determination in general.
2. **Numerical $B$.** Compute or sharpen the section heights and the projected curve heights in §5.2. A smaller divisor family or a sharper direct height comparison could avoid the printed curve constants. The reported exhaustive search through $e=10^{15}$ corresponds to $B=15\log10\simeq34.5388$. Neither a qualitative constant nor the unevaluated finite algorithm certifies a bound at that scale. [MagicNumbers validation report](https://labs.ofertiber.com/magic-square/research.html?doc=research%2Fcompleted-validation-20261004%2FREADME.md)
3. **Alternative arithmetic route.** For a simpler small-coefficient strategy one needs a uniform floor for the minimum of the rational marked lattice relative to $H_0$ on both axes, or an arithmetic treatment of the small-class and small-common-depth cases. Then the specialization bound reduces that route to finitely many exact *zero*-relation fibres. The prior arbitrary-height coefficient and support exclusions and the coupled local Gram estimates are available inputs. This alternative could lead to a much smaller bound and may also address points on the exceptional curves.

## Reproduction

Run from the directory of this report with Python-FLINT installed. Each command is exact and single-process.

~~~sh
nice -n 19 python3 classify.py --scope zero
nice -n 19 python3 classify.py --scope units
nice -n 19 python3 classify.py --scope small
nice -n 19 python3 classify.py --scope real
nice -n 19 python3 classify.py --scope mixed-units
~~~

There are 16 zero-fibre and 16 arbitrary-translate pure-axis unit phase pairs, 49 real pairs of coefficients at most two, and 144 mixed Gaussian unit phase pairs. No Lean compilation or formalization was performed for this follow-up.

