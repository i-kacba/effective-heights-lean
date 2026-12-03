# Span-two directions through norm seven

**Outcome.** An exact fibre calculation through entry norm seven excludes physical curves in the primary-torsion sector with a reference packet of one of the short types defined below. In directions with at least three projective slopes, the only positive-dimensional fibres on the marked chart are Latin, with both mixed-sign and all-same-sign local words. An independently refereed written proof raises the degree floor for **every** physical span-two curve from 24 to **27** in the product principal polarisation. This applies at arbitrary offsets and norms. The full norm-seven exclusion remains open here, including directions with no short reference packet at norm one.

**Referee repairs.** The Stage 0 report now uses the corrected Viada constants, gives the sharper Chow-height and rank-one estimates, and includes the referee’s nonphysical degree-12 cross. A new exhaustive signed-support certificate covers the discrete part of the degree-one and degree-two boundary classification. The first exceptional-locus report records the index-six surface exclusion as an independently refereed written proof and cites the physical birational inverse in the root-degree estimate. [Stage 0](../geometry/REPORT.md) · [First exceptional-locus report](REPORT.md) · [Part 2](PART2.md)

## 1. Directions and scope of the calculation

Use the packet order on the edges of `K₃,₃`, `E:y²=x³+16`, `T=(0,4)`, `F={O,T,−T}`, and `r(P)=(y(P)+4)/(y(P)−4)`. On the marked chart every packet imposes `∏r(P_i)=1` and every mark avoids `O,T,−T`. A physical point comes from a real projective root grid with nine positive distinct values and nonzero discriminant. In particular any two edges that are disjoint in packet order share an additive axis and have distinct ordinates. [Stage 0, §§2 and 4](../geometry/REPORT.md)

Write a rank-two direction by a saturated matrix `A∈R^(9×2)`, where `R=Z[ω]` and `N(a+bω)=a²−ab+b²`. A norm bound in this report means a presentation with `N(A_ij)≤7`. A projective slope is a row of `A` up to scalar in `Q(ω)*`. By Part 2, physical directions require nine nonzero rows, two independent rows on every packet, at least three projective slopes globally and no cross with four parallel arms. The pattern count for two slopes is 102 labelled boards with both slopes in every packet. Every such board has a monochromatic four-arm cross.

**Exact enumeration of the projective pool and incidence patterns.** In a fixed presentation the sets of possible projective rays at norms 1, 3, 4 and 7 have sizes 8, 20, 44 and 128. Enumerating all equality patterns of at least three rays and retaining the packet and cross conditions gives:

| Number of distinct rays | Set partitions of labelled edges | Up to permutations of the two axes and transposition |
| ---: | ---: | ---: |
| 3 | 1,169 | 26 |
| 4 | 5,373 | 96 |
| 5 | 6,000 | 110 |
| 6 | 2,511 | 52 |
| 7 | 456 | 14 |
| 8 | 36 | 2 |
| 9 | 1 | 1 |

These are equality patterns. Actual slopes on those patterns can have different determinants and local relation words. Already among norm-one rays the script finds 6,792,480 labelled assignments satisfying saturation and the incidence conditions with **no packet having all its nonzero projective pair determinants of norm one**. Saturation is the unit ideal condition on the two-row minors. For these ray representatives all rows are primitive and the nonzero minors have norms 1, 3 or 4, so saturation holds exactly when a norm-one minor occurs or both norms 3 and 4 occur. This count is before quotienting actual ray assignments by changes of basis and grid symmetries. The direct check assigns rays injectively to set partitions and weights each representative by its grid orbit size. [Exact ray and pattern enumeration](slope_patterns.py) · [Independent count](part4_pattern_check.py)

A **unit pivot** means two packet rows of determinant an Eisenstein unit. In this calculation, the reference packet must have such a pivot and one of the following forms in those coordinates, after cubic rotations of its marks. The two pivot readings are `U,V`, including their original translations.

| Reference type | Three mark maps | Condition on shift |
| --- | --- | --- |
| Mixed unit relation | `U,V,U+V+τ` | `τ∈F` or `τ∈E[2]` |
| All-same unit relation | `U,V,τ−U−V` | `τ∈F` or `τ∈E[2]` |
| Repeated slope with unit ratio | `U,±U+τ,V` | `τ∈F` or `τ∈E[2]` |

In each case the seven split offsets, including `τ`, must lie wholly in one primary subgroup, either `F^7` or `E[2]^7`. This includes the earlier 2,568-offset covering list for the torsion branch outside its two exceptional twist classes. Using all of `E[2]^7` allows the three geometric two-torsion points to occur together after an Eisenstein change of basis. The two sign types exhaust the local relation with three unit coefficients after cubic rotations. Additional references with one coefficient of norm three or four are treated in section 2. [Earlier torsion-offset scope](../../reviews/prior-cubes/REVIEW.md#22-marked-rank-two-chow-height-and-lang-lower-bounds)

For example, colour the grid by the Latin pattern and use rows `(1,0),(1,1−ω),(1,−2)` for its three colours. Their three nonzero minor norms are 3, 4 and 13. The first two minors generate the unit ideal, so the direction is saturated. No two actual rows form a unit pivot, even though its entries have norm at most four and it passes the incidence constraints. Thus the absence of a pivot is possible inside the requested norm range.

**Written restriction valid at arbitrary norms and offsets.** Whenever a projective slope repeats in more than one packet, the singleton slopes in those packets must all agree. Choose a primitive elliptic coordinate `U` for the repeated direction. If two singleton marks `P,Q` belonged to distinct directions, the two packet identities would give `r(P),r(Q)∈k(E_U)`, where `k` is algebraically closed. Every automorphism of the algebraic closure of `k(E_U)` over `k(E_U)` therefore sends `P,Q` to `[ω]^i P,[ω]^j Q` for some `i,j`. Since the slopes of `U,P,Q` lie in the same two-dimensional space, there is a constant relation `[α]P+[β]Q+[γ]U=q` with `α,β≠0`. Subtracting the conjugate relation gives `[α(ω^i−1)]P+[β(ω^j−1)]Q=O`. The two slope directions of `P,Q` are independent, so `i=j=0`. Hence `P,Q` both descend as elliptic-valued functions to `E_U`. A nonconstant map from `E_U` to `E` is a homomorphism plus translation, contradicting the singleton property. The finite equality-pattern check below also applies this restriction.

The repeat restriction leaves 8,202 labelled-edge partitions and 175 up to grid symmetries. The respective orbit counts for three through nine colours are 10, 41, 67, 41, 13, 2 and 1. In the norm-one enumeration of saturated projective boards without an all-unit reference, it leaves 5,859,792 labelled assignments before basis and symmetry reduction. [Exact repeat-pattern check](slope_patterns.py)

**Pointwise primary-offset exclusion for identical slopes.** A matching of three identical matrix rows gives no physical point in a primary-offset fibre at any norm. The mark differences along the matching are torsion in the given primary group. For two-torsion the differences pull back to real two-torsion on the original real twist, which has only two real two-torsion points including the identity. For flex offsets the three readings are in one orbit of `z↦1/(1−z)`. At positive discriminant the physical readings are positive real numbers, and at most two elements of an orbit are positive. At negative discriminant they have modulus one. If both `z` and `1/(1−z)` lie on the unit circle then `|1−z|=1`, which gives a fixed point of the Möbius map. An orbit again cannot give three distinct physical readings. The three matching slots must have distinct readings by additive-axis separation. This also excludes the primary-offset fibres for the explicit no-pivot Latin matrix above. [Latin reading test](PART2.md#3-actual-fibres-in-the-small-latin-direction)

## 2. Exact fibre result for the reference sectors

For a fixed matrix and offset in these sectors a curve on the marked chart exists precisely when the following condition holds. For either three-unit reference, up to a grid symmetry and independent cubic rotations of the nine coordinates, the slots are coloured by a Latin square of order three. The readings on the three colours are those of the corresponding reference packet, with the same offset and slope on each colour. The global inverse of the three readings corresponds to the same statement with the reference signs reversed. In the repeated case every curve in the fibre has at most two projective slopes. Consequently a three-or-more-slope direction in the repeated sector has at most isolated points on the marked chart. The two-slope exclusion in Part 2 covers the remaining repeated directions on the physical chart. The witness sieve for repeated directions in this report is used only to exclude directions with three or more slopes.

**Exact calculation and written deduction.** For the mixed reference, the chart of the curve `r(U)r(V)r(U+V+τ)=1` is irreducible, by the packet plane factors and connected lifts in Part 2. For the repeated reference, the `V` ordinate equation gives the cyclic cubic
\[
  x(V)^3=\frac{64\,r(U)r(\pm U+\tau)}{(1-r(U)r(\pm U+\tau))^2}.
\]
The minus case at `τ=O` has empty chart since it forces `r(V)=1`. In the plus case a choice of `2U=−τ` away from the flex subgroup gives a simple zero of `r(U)r(U+τ)−1`. Indeed `d log r` is a fixed nonzero constant times the invariant differential divided by `x`, and the two abscissae coincide there. A nonzero minus-case shift admits a solution of `([ω]−1)U=−τ` outside the flex subgroup. Then `−U+τ=−[ω]U`, and the logarithmic derivative is proportional to `(1−ω⁻¹)/x(U)`. In each case the radicand has a pole of order two, so the cover is connected and the reference curve is geometrically irreducible.

For the all-same reference, put `R=τ−U−V` and use the unordered chord through `R−τ`. Its intercept parameter `t=(b+4)/(b−4)` satisfies `t³=r(R−τ)/r(R)` by the pair pencil. The right side has the following cube roots `t₀` in the function field of `E_R`. For `τ=O` use 1. For `τ=T` use `x(R)(r(R)−1)/(4r(R))`, and for `τ=−T` use `x(R)²(1−r(R))/(16r(R))`, using the flex Möbius map. For nonzero two-torsion `τ`, use the negative of the ratio of the two monic-in-ordinate line functions through `(τ−T,T)` and `(τ+T,−T)`, respectively. Their common third intersection is `−τ`, so the cube has the required divisor. At `R=O` the ratio of line functions is 1 and `r(R−τ)/r(R)=−1`, fixing the constant.

The branches are `t=ω^j t₀`. For `τ=O,j=0` the chord is vertical and one residual point is `O`, so this branch has empty chart. Each other branch gives a generic chord that is nonvertical and avoids the two flex points, and the two residual points have at most two orderings. A split ordered curve, or a repeated residual point at the generic chord, would give a genus-one graph over `E_R` in the marked chart. The packet classification excludes such a graph. Thus each retained branch gives one geometrically irreducible component. A curve on which `R` is constant would lie in an elliptic translate in the packet and cannot meet the chart.

The reference pivot is an isomorphism of the direction surface with `E²`. Any spanning chart curve is a component of the reference equation there. Every other packet must impose an identity on that component. Transport the entire norm-seven row box to the pivot coordinates. Modulo switching and multiplying the original basis columns by units, there are 433 pivots. Each is tested with all possible nonzero rows in its transported box, with their arbitrary primary shifts. Labels quotient simultaneous application of `[ω]` to both coefficients and the shift, which preserves the reading. The pooled tables contain 99,600 flex labels or 132,800 two-torsion labels. The search uses triples from an individual box.

For each reference equation the code constructs smooth points at explicit good split primes. In the mixed case, smoothness holds if one of `1/x(U)+1/x(U+V+τ)` and `1/x(V)+1/x(U+V+τ)` is nonzero. For the all-same model the signs of those same derivative sums are minus, and the sample is chosen away from the coincidence of the unordered-pair branches. The repeated reference has nonzero derivative in the `V` coordinate on the chosen chart. The prescribed flex and two-torsion specialisations lift into `Q_p`. Hensel lifting gives a characteristic-zero point of the reference at each sample. Any identity of the cross-multiplied packet equation must survive reduction there. This includes samples with Cayley zeros or poles, which are kept exactly when the two product terms agree in homogeneous coordinates. Thus an eliminated triple has a characteristic-zero obstruction. The few surviving triples are handled as follows.

| Model | Primary shifts checked | Outcome of exact witness sieve |
| --- | ---: | --- |
| Mixed | 7, counting the two zero-shift menus separately | Only the literal reference triple and its inverse, modulo cubic rotations |
| All-same | 19 component and shift tests | Only the literal reference triple and its inverse, modulo cubic rotations |
| Repeated, plus | 7 | Two candidates per shift, four for each nonzero flex shift. Every candidate uses only the two pivot slopes |
| Repeated, minus | 5 | Two candidates per shift. Every candidate uses only the two pivot slopes |

The reference triple and its inverse are identities. Each packet in either of those three-unit sectors therefore contains one of each reference reading with a common sign. The shared edge of two packets determines that sign on both, so the six signs agree and each reading occupies a matching. This proves the claimed Latin criterion. In the repeated case a surviving packet candidate has both slopes in the two-element set of pivot slopes. Every slot belongs to a packet, so no additional direction can occur anywhere. [Pivot transport](pivot_boxes.py) · [Characteristic-zero witness construction](reference_sieve.py) · [Exact pair-product search](pivot_sieve.cpp) · [Batch certificate](pivot_certificate.py)

### Equations, relation lattices and genera of the surviving Latin fibres

Choose one representative `i₀,i₁,i₂` for the three colours. With cubic phases stripped off, the relation lattice has the six rows `e_j−e_(i_k)` linking the two other slots of each colour to its representative, and the row `e_(i₂)−e_(i₀)−e_(i₁)` for the mixed word, or `e_(i₂)+e_(i₀)+e_(i₁)` for the all-same word. Their constants are respectively zero and `τ`. In arbitrary cubic phases, apply the corresponding inverse rotations in those rows. This lattice is saturated, since the maps to the two pivots split the direction. Each colour has repeated ordinates across disjoint edges, which excludes every point of the curve from the physical chart.

For the mixed word the root equations are the conic, sextic and nonic of Part 2 inserted into the reciprocal Latin array. Independent cubic phases lift to root phases by the invertible arm matrix modulo three. The resulting root curves therefore have the same normalisation genera as the unrotated representatives. The split offsets are uniform on each colour, zero on the two pivot colours, with `τ` on the third:

| `τ` | Plane family | Genus on the root variety |
| --- | --- | ---: |
| `O` | `a²+ab+b²=c(a+b)` | 0 |
| `T,−T` | Nonboundary sextic from the vanishing abscissa of the relation value | 2 |
| Any of the three nonzero `E[2]` points | Nonboundary nonic from the vanishing ordinate of the relation value | 4 |

The calculation recovers the six mixed Latin fibres from the historic primary menu and adds the all-same Latin fibres below. It excludes every other three-unit-reference direction in the tested range. Its projective pool includes directions outside that reference class. The coupled-packet track gives separate exact exclusions for rational torsion-free marked rank two with determinant bound three and short integer words, and for crossing mixed conics. Those conclusions have different hypotheses from the geometric primary-torsion calculation. [Root equations and genus calculation](PART2.md#3-actual-fibres-in-the-small-latin-direction) · [Coupled-packet constraints](../coupled-packets/REPORT.md)

For the all-same word put `Q=a²+b²+c²+ab+ac+bc`, and let `m_λ` denote the sum of the distinct monomials obtained by permuting the exponents in `λ`. The flex sextic is
\[
 F_6=m_{510}+2m_{420}+3m_{411}+3m_{330}+5m_{321}+7m_{222}.
\]
The two-torsion factors are `(a+b+c)Q−abc` and `F₆+D`, where `D` is the packet discriminant. These are the nonboundary numerator factors of the ordinate of the full sum, and `F₆` is the corresponding nonboundary abscissa numerator for flex targets. The packet classification gives their absolute irreducibility and root genera. In the two-torsion case a smooth witness at 601 on each ordered component distinguishes the two factors, by the same lifting argument as above. The root curves are again given by the reciprocal Latin array. [Packet equations and genus input](../packet-rank2/REPORT.md#3-torsion-fibers) · [Two-torsion branch assignment](same_sign_components.py)

| All-same shift | Branches on the marked chart | Equation of the root packet shape | Root genus |
| --- | --- | --- | ---: |
| `O` | `j=1,2` | `Q=0` | 0 |
| `T,−T` | `j=0,1,2` per shift | `F₆=0` | 4 |
| Nonzero two-torsion | `j=0` per shift | `(a+b+c)Q−abc=0` | 1 |
| Nonzero two-torsion | `j=1,2` per shift | `F₆+D=0` | 4 |

### A local word with one coefficient of norm four

The same method covers the reference readings `U,V,±[2]U−V+τ` through entry norm seven, with a unit pivot and the same primary menus. The two undoubled members have equal signs in the local word. After arranging phases, the other choice of signs for those two members is outside this calculation.

Put `S=±[2]U+τ`. For the unordered pair of the other marks the chord parameter has cube `1/(r(S)r(U))`. In the minus case the third of the divisor of the radicand has class `−(−2+1)T`, which is nonzero. The cubic cover of `E_U` is connected and étale. Ordering the residual points gives a connected double cover of that genus-one curve, since a degree-one component would give a forbidden elliptic curve in the packet chart. In the plus case at `τ=O`, use the tangent at `U` for the pair `(U,U)` of sum `[2]U`. If its chord parameter is `t_tan`, the pencil identity gives `r(U)²=r([2]U)t_tan³`. Hence `t_tan/r(U)` is the required cube root. For general primary `τ` divide it by the cube root of `r([2]U+τ)/r([2]U)`, given by the all-same formulas evaluated at `[2]U` with shift `−τ`. The cube is nonconstant because the maps `r([2]U+τ)` and `r(U)` have different degrees, so no branch is generically vertical. Each ordered branch is irreducible by the elliptic-translate exclusion. The modular smoothness criterion uses the derivatives proportional to `1/x(U)±2/x(Q)` and `1/x(V)−1/x(Q)`, where `Q=S−V`.

Both signs use 101 feasible pivot boxes. In the plus case the three chord branches are checked separately at each offset. All 28 component and offset tests retain only the literal reference triple and its inverse. Thus the same matching argument forces a Latin grid and excludes the physical chart. Its relation lattice has the six same-colour rows and the row `e_(i₂)∓2e_(i₀)+e_(i₁)` of value `τ`. The root curves are obtained by inserting the following packet shapes in the reciprocal Latin array. The degree and genus entries use the packet classification. [Exact batch certificate](pivot_certificate.py) · [Packet factors and genera, sections 2–3](../packet-rank2/REPORT.md)

| Relation in the reference | Shift | Root factors, listed as (degree, genus) |
| --- | --- | --- |
| `V+Q=−[2]U+τ` | `O` | (5, 2) |
| `V+Q=−[2]U+τ` | `T,−T` | (12, 5) |
| `V+Q=−[2]U+τ` | Nonzero two-torsion | (18, 8) |
| `V+Q=[2]U+τ` | `O` | (1, 0), (4, 1) |
| `V+Q=[2]U+τ` | `T,−T` | (12, 7) |
| `V+Q=[2]U+τ` | Nonzero two-torsion | (6, 2), (12, 7) |

For the mixed zero-offset shape the line is `c=a+b` with `c=1/x(U)`, and the quartic is the residual factor. For the minus zero-offset shape take the nonboundary denominator factor of the sum’s abscissa. For the nonzero flex and two-torsion shapes take the nonboundary numerator factors of its abscissa and ordinate, respectively, using the unnormalised sum with the indicated word. [Exact polynomial generator](../packet-rank2/relations.py)

In the split plus case, the phase-zero branch gives the degree-one or degree-six plane factor at zero or nonzero two-torsion shift, respectively. The other phases give the degree-four or degree-twelve factor. Smooth witnesses at 601 separate these factors by the same method as for the all-same unit branches. [Exact branch assignment](double_components.py)

### Norm-three words and nonunit ratios of parallel slopes

Put `π=1−ω`. With the same norm and primary-offset hypotheses, `U,V,[±π]U−V+τ` gives two further three-direction references. The chord cubic over `E_U` is connected and étale since the class of `div(r([±π]U+τ))/3` vanishes and the class contributed by `r(U)` is nonzero. Its ordered double cover is irreducible by the no-elliptic-translate result. The exact test uses 133 feasible pivot boxes and retains only the reference triple and its inverse in all 14 cases. The surviving curves are Latin, with the six same-colour rows and `e_(i₂)∓πe_(i₀)+e_(i₁)` of value `τ`. They miss the physical chart. Their root shape equations are obtained by applying the abscissa-denominator, flex abscissa-numerator and two-torsion ordinate-numerator tests to the indicated CM sum, saturating by `abcD`. [Exact batch certificate](pivot_certificate.py) · [Packet divisor equations, section 1](../packet-rank2/REPORT.md)

The root factors have degree and genus `(4,1)`, `(10,4)` and `(15,7)` at zero, flex and nonzero two-torsion levels respectively. Each level gives one absolutely irreducible root shape for each relation sign by the connected reference and the scalar action on each target orbit. The two signs have the same root genera because `bar(π)=−ω²π`, and a cubic rotation in the coefficient-`π` coordinate leaves its Cayley reading unchanged. For zero and flex offsets the Singular calculation over `Q` takes the product of a factor and its coefficient conjugate when these are distinct. Its arithmetic genus minus total delta is then twice the genus of either component minus one. [Exact CM polynomial and genus calculation](ramified_components.sing)

For order two, scale to `y²=x³+1`, take `τ=(−1,0)` and write `r=(y+1)/(y−1)`. For a point `L` of that curve, let `h(L)=(b_L−1)/(b_L+1)` for the intercept `b_L` of the chord through `L,−[ω]L`. The pair pencil gives `h(L)^3=r([π]L)`. This parametrises the unordered cubic cover by `R=[π]L` with chord parameter `1/(h(L)h(R)t₀([π]R))`, where `t₀` is the two-torsion cube root above in the scaled model. Cubing gives exactly `1/(r(R)r([π]R+τ))`. The scalar involution acts by `L↦−L` and inverts the chord parameter. On the ordered curve it fixes the difference of the two residual abscissae. Over the algebraic closure, the root function field is obtained from the rational function field in `x(L)` by adjoining the square root of the discriminant of the residual quadratic of the chord. If the chord has slope `m` and intercept `b` and meets the curve first at abscissa `x_S`, that discriminant is `(m²−x_S)²−4(b²−1)/x_S`. The exact univariate calculation counts 16 points with odd valuation, including the infinity test, giving genus seven. [Exact univariate genus calculation](ramified_two_genus.py)

For repeated references of the form `U,[α]U+τ,V` with `α=±π,±2`, the equation is the cyclic cubic of the unit-ratio case with `±U` replaced by `[α]U`. For some `k∈{0,1,2}` the norm of `α+ω^k` exceeds three, since the average of these three norms is `N(α)+1≥4`. Take a solution of `[α+ω^k]U=−τ` outside `F`. Then the product `r(U)r([α]U+τ)` is 1 with nonzero logarithmic derivative proportional to `(1+αω^(−k))/x(U)`. This gives a pole of order two in the radicand and proves irreducibility. The exact sieve in 103 pivot boxes finds two surviving triples for each of the 28 component and offset tests. Both use only the two pivot directions. This excludes every physical curve in these sectors by the arbitrary two-slope exclusion of Part 2. [Exact batch certificate](pivot_certificate.py)

## 3. Universal degree floor 27

**Written proof, independently refereed.** Write `d_i` for the nine projection degrees of the normalisation `C` of a physical span-two curve. Each is at least two by the packet analysis and the exclusion of constant slots. In the reduced Eisenstein degree form
\[
 G=\begin{pmatrix}a&b\\\bar b&c\end{pmatrix},
 \qquad 2\le a\le c,\quad |b|^2\le a^2/3 ,
\]
a row of degree `d` has coefficient norms at most `3d/(2a)`. Use the following three facts from Part 2. Parallel slopes in a packet force all its degrees to be divisible by three. For a primitive unit relation, a mixed sign has its minority degree at least six, while an all-same-sign relation bounds one selected degree by two when its complementary pair is a basis. For `a=c=2,b=−1`, perpendicular packets both of type `(2,2,2)` are impossible by comparing the affine involutions exchanging two readings. [Degree form and packet facts](PART2.md#2-a-degree-floor-independent-of-the-slope-matrix)

### The additional obstruction to `(2,3,3)` for `a=c=2,b=−1`

The degree-two rays have representatives `(1,0),(0,1),(1,1)`. The degree-three rays have representatives `(1,ζ),(1,ζ⁻¹)`, where `ζ=−ω²`. Parallel divisibility forces the degree-three rays to be distinct. Their pair determinant has norm three, while their determinants with the degree-two ray are units. Rotate the marks by cubic phases and write the packet relation, after renaming, as either `P+Q=[π]R+t` or `P−Q=[π]R+t`, where `d_R=2`, `d_P=d_Q=3` and `N(π)=3`.

In the plus case put `S=[π]R+t`. The unordered pair pencil of the packet has parameter with cube `1/(r(S)r(R))`. The third of the divisor of the radicand on `E_R` has nonzero class. The contribution from `r(S)` vanishes because the dual of `[π]` kills `T`. The other contribution is `−T`. The cubic is connected, contradicting `d_R=2`.

In the minus case use the degree-two covering involution of `C→E_R`. The linear part of the trace of `P` along this projection is `γ=F_P F_R†`, in the notation of the Gram matrix from the Jacobian. The pair `R,P` is a basis, so `6−|γ|²=det(G)=3`. Also `d_Q=3+6−2Re(γ bar(π))=3`. Equality in Cauchy–Schwarz gives `γ=π`. Therefore the involution sends the two degree-three coordinates to `(κ−Q,κ−P)` for a constant `κ`, and leaves `R` fixed. Comparing the packet equations gives
\[
 f_\kappa(P)f_\kappa(Q)=1,\qquad f_\kappa(Z)=r(Z)r(Z-\kappa).
\]
Since `f_κ(κ−Q)=1/f_κ(Q)`, this would give a component of the self-fibre product of `f_κ` of degree three over its first factor. The map from `C` to that component is birational. Its degree divides three, and degree three would make both induced elliptic projections degree one, forcing parallel slopes.

There is no such component. For `κ=O`, the identity makes the product of the Cayley readings constant, forcing the third slot constant as well. For `κ=±T`, the divisor of `f_κ` is that of a translated Cayley map or its inverse, so the self-fibre product consists of graphs. Otherwise `f_κ` has degree six, two distinct triple zeros and two distinct triple poles. Consider possible factorizations.

- A first factor of degree three cannot have elliptic target, since a kernel of size three cannot preserve the two-point zero set. If its target is rational, the next map has degree two and is unramified at preimages of zero and infinity, since the total multiplicities there are odd. The first map would then have four totally ramified points, contributing eight to its ramification of degree six. This is impossible by Riemann–Hurwitz.
- A first factor of degree two would have an involution preserving both pairs. A reflection `Z↦d−Z` swapping the zeros forces `d=κ−2T`, and swapping the poles forces `d=κ+2T`. Fixing a pair pointwise requires `2κ=0` and respectively `d=−2T` or `2T`. Neither the two identical choices nor the two mixed choices are possible for `κ≠O,±T`. The only possible involution is translation by `κ` of order two. On its quotient the remaining map is cubic, with self-fibre product diagonal of degree one and residual degree two. After pulling back the first factor to `E`, each component still has degree one or two over the first factor. Pull back the second factor through the étale double quotient. If a resulting component is stable under translation by `(0,κ)`, the translation acts freely on its generic fibres over the first factor, so its degree is even. Otherwise its two translates share the degree-two pullback over the intermediate component, and each has degree one over that component. Thus the degrees over the first factor are 1, 2 and 4.
- In the indecomposable case, degree-six monodromy is primitive. Its point stabiliser has no singleton orbit on the remaining five letters. An extra fixed point would have the same stabiliser, and equal stabilisers give blocks unless the action is regular. A regular group of order six is imprimitive. If the stabiliser is intransitive on the remaining letters, the subdegrees must therefore be two and three. The unique length-two orbital is self-paired and gives an invariant undirected graph of valency two. It must be connected by primitivity. It is then a 6-cycle, whose automorphisms preserve its bipartition as a block system. Thus the group is doubly transitive and the self-fibre product has only degrees one and five.

This completes the obstruction.

### The remaining budget check

If `∑d_i≤26`, there is some degree two, so `a=2` and the excess over the all-two tuple is at most eight. If `c≥4`, there is no degree three by the reduced-form bound `H(x,y)≥(c−|b|²/a)|y|²` for `y≠0`. At least five slots would have degree two, all parallel, a contradiction.

If `c=3`, all degree-two slots are parallel and form a matching. There is only one possible degree-three direction when `b=0`, and at most two when `b` is a unit. Normalising the latter case to `b=−1` makes those directions `V,U+V` and the degree-two direction is `U`. A `(2,3,3)` packet is impossible by parallel divisibility or by the unit-packet fact, since in the distinct case all pair determinants are units. Each degree-two slot therefore forces a degree at least four in its row. If there are `h` degree-two slots, they use distinct rows, forcing at least `h` high slots. The excess is at least `9−h+h=9`.

If `a=c=2,b=0`, all degrees are even and at most four slots exceed two. Every row must meet that support since a full degree-two packet has just two available rays. There is a row with exactly one higher slot of degree four. If the support has three slots, at most one can have degree over four. With four slots all must have degree four. In such a row the two degree-two directions are independent and all three pair determinants are units. The unit-packet fact excludes this row.

Finally take `a=c=2,b=−1`. There is no degree-four vector. Packets of type `(2,2,3)` are excluded by the unit-packet fact, and `(2,3,3)` by the argument above. If an axis has no full degree-two packet, let `k` be the number of slots of degree at least five. At least `3−k` packets on that axis contain no such slot and must be all-three. The excess is at least `3k+3(3−k)=9` for `k≤3`, and is larger for `k>3`. Both axes must therefore have a full degree-two packet, which is impossible by the perpendicular-packet exclusion. This proves `deg_L(C)≥27`.

### A local word bound and the primary-torsion degree floor of 30

For a packet `J` put `D_J=∑_(i∈J)d_i` and `D=∑d_i`. Cauchy–Binet and the two positive eigenvalues of its Gram block give
\[
 \sum_{\{i,j\}\subset J} N(\det(A_i,A_j))\le\frac{D_J^2}{4\det G}.
\]
The signed minors divided by their Eisenstein gcd form the primitive local relation. Every slot belongs to two packets, so some packet has `D_J≤D/3`. Its squared local word norm is at most `D²/(36 det G)`. This bound also controls its undivided minors.

**Refereed in this sector.** If the split offsets lie wholly in `F⁷` or wholly in `E[2]⁷` and the degree-form minimum is at least three, the degree is at least 30. Indeed `D≤29` would give `det G≥6` by reduction and a packet with total minor norm at most three. It has at least two nonzero minors because all rows are nonzero and the packet has rank two. The next Eisenstein norm after one is three. Each nonzero minor must therefore be a unit, giving one of the tested reference forms. The common reduced basis has entry norms at most `3(D−16)/(2a)≤6.5`. The primary offset condition is preserved in this pivot basis, and the norm-seven calculation excludes this curve. This improvement uses a hypothesis on the offset and the degree form. The universal bound remains 27.

## 4. Stage I scope and exact next job

The unconditional index-seven statement from the exceptional-locus report identifies its physical exceptional set with the span-two curve locus. The calculation here shows that this locus has no curve in the stated reference sectors through norm seven and gives a universal lower degree bound of 27 for any curve that remains. The upper degree and lattice bounds of the first report still apply, and Part 2 gives the degree-to-entry-norm bound `floor(3(D−16)/4)` for a curve of degree at most `D`. These bounds do not give a practical global stopping norm. Rank-two bounded height holds outside the exact `Z₇` of the first report. Index six also involves span-three curves and uses the independently refereed surface exclusion. [Exceptional-locus theorem](REPORT.md)

A full norm-seven job needs saturated row presentations modulo basis transformations, orientation and graph symmetries, including branches with no unit pivot and those with other local words. Generate them in batches by incidence pattern and choose the reference packet of smallest primitive determinant word. For each primary menu and then for the mixed `E[6]^7` menu, use exact elliptic group arithmetic to construct the reference equations and factor their curve components. Apply independent smooth reductions **on each component**, retaining characteristic-zero certificates for unresolved candidates, and compute the common packet fibre and its normalisation for any survivors. The no-unit-pivot case needs the finite isogeny from two independent reference rows and its component lifts. If the local calculation exceeds one niced process, the batch can run as sequential PARI/GP and Python/FLINT jobs in the shared compute slot, sharded by primitive reference word and with a per-branch memory cap. The remaining geometric case of arbitrary translations needs a relative fibre-dimension calculation with variable offsets, using the multi-affine minors of the first report as necessary conditions. Finite torsion samples alone cannot certify that case.

Concretely, let `B` be the signed five-row incidence matrix of the packet graph. Along a curve in `AU+q`, the matrix `B diag(1/x_i) A` has rank at most one, since `d log r_i=−24η_i/x_i` for `η_i=dx_i/(2y_i)`. Its two-column minors, multiplied by `∏x_i`, are the multiaffine polynomials
\[
 \sum_{i<j}(B_{pi}B_{qj}-B_{pj}B_{qi})\det(A_i,A_j)\!
             \prod_{k\ne i,j}x_k
\]
for row pairs `p,q`. These can be imposed with the six packet equations and the translate equations in the relative calculation.

## Reproduction and candidates for Lean

Run from the repository root with a C++17 compiler and Python 3. The doubling branch assignment and the univariate genus calculation require SymPy. The ramified plane calculations use Singular with `normal.lib`.

```sh
nice -n 19 python3 -B classical/exceptional/slope_patterns.py
nice -n 19 python3 -B classical/exceptional/pivot_boxes.py
nice -n 19 python3 -B classical/exceptional/pivot_certificate.py
for reference in double- double+0 double+1 double+2 ramified+ ramified- repeatpi+ repeatpi- repeat2+ repeat2-; do
    nice -n 19 python3 -B classical/exceptional/pivot_certificate.py --kind "$reference"
done
nice -n 19 python3 -B classical/exceptional/same_sign_components.py
nice -n 19 python3 -B classical/exceptional/double_components.py
nice -n 19 Singular -q classical/exceptional/ramified_components.sing
nice -n 19 Singular -q -c 'int genusLevel=3;' classical/exceptional/ramified_components.sing
nice -n 19 python3 -B classical/exceptional/ramified_two_genus.py
nice -n 19 python3 -B classical/geometry/height_bound.py
nice -n 19 python3 -B classical/geometry/boundary_certificate.py
```

The pivot calculations passed 108 reference cases at norm seven in local runs. The Hensel implication, irreducibility reductions and degree-floor argument were checked in the independent review. The Part 4 replay lists the direct cross-checks for the ray and pattern census, unit-pivot boxes, reference witnesses, split branches and boundary and degree budgets. [Referee report](../../reviews/exceptional/REVIEW-PART4.md) · [Independent replay](PART4.md#6-remaining-norm-seven-statement-and-replay)

Finite Lean targets include the equality-pattern census, exact coordinate transport by a unit pivot, exhaustive pair-product filtering with homogeneous zero/pole handling, the multiaffine two-row minor formula, and the low-degree Eisenstein vector and packet budget checks. The group-theoretic target is the proof that a primitive permutation group of degree six has no subdegree two and hence is doubly transitive.
