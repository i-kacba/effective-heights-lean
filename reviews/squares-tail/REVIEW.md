# Review: the unbounded two-support tail (`squares/tail/REPORT.md` at bf38c77)

Adversarial referee from a different model family. Under review: [`squares/tail/REPORT.md`](../../squares/tail/REPORT.md)
and [`tail_check.gp`](../../squares/tail/tail_check.gp) as committed at bf38c77, read against
[`squares/sector23/PART2.md`](../../squares/sector23/PART2.md) (refereed), its review
[`REVIEW-PART2.md`](../squares-sector23/REVIEW-PART2.md), the cited parts of
[`PART3.md`](../../squares/sector23/PART3.md) and of [`squares/depth/REPORT.md`](../../squares/depth/REPORT.md).

## Verdict

**I could not break claims (i)–(v). Claim (vi) is a correct conditional deduction. No clear defect.**

- (i) The squarefreeness argument is valid for **every** odd `q ≥ 3`: it needs only one odd prime `p | q`, so prime
  powers and composite `q` are covered alike. The genus `24q² − 31` follows by Riemann–Hurwitz. My own code confirms
  it exactly for `q = 3, 5, …, 15`, by a count that does not assume the distinctness argument. Modular certificates
  confirm distinctness for `q = 17, …, 41`.
- (ii) The gonality, the uniqueness of the pencil and the order 64 of the automorphism group are right, including at
  `q = 3`. Numerically, the set-stabiliser of the branch locus in `PGL₂(C)` has order exactly 8 for `q = 3, 5`.
- (iii) The quotient bound and the degree bound are right. Over all 569 subgroups of the group, for `q = 3, …, 15`
  and `29`, the smallest positive genus is exactly `(q² − 5)/4`, attained only by the middle-square quotient.
- (iv) and (v) are right. (v)'s constants have slack factors of about 4 and 3.
- (vi) The threshold `3/8` is correct. Its proof also uses the depth report's unrefereed phase-lattice statement
  (§2.1 there). The report says so in the body; the README row and the opening summary do not.

The defects are of wording and labelling (§ Fixable gaps): a citation that misdescribes Silverman's conditional
theorem, the excluded classes of PART3 quoted incompletely, a replay whose printed genus columns are formulae rather
than computations, and the missing dependency label on (vi).

## Per-claim table

| Claim | Verdict | How checked |
|---|---|---|
| (i) eight geometrically integral components, genus `24q²−31` | correct | proof re-derived; exact Kani–Rosen genus `q ≤ 15`; exact squarefree/disjoint `q ≤ 15`; modular certificate `17 ≤ q ≤ 41`; key step evaluated exactly at `q = 3,5,9,15,21,25,27` |
| (ii) gonality 8, unique `g¹₈`, `Aut = (Z/2)⁵ ⋊ C₂`, order 64, over `Q` | correct | Castelnuovo–Severi step re-derived, small `q` checked by hand; the two closed forms (rotation coefficient, `P(1)/P(0)`) verified exactly `q ≤ 15`; numerical Möbius stabiliser = 8 for `q = 3, 5` |
| (iii) min positive quotient genus `(q²−5)/4`; descent genus `(q²−9)/8`; `m ≥ 8(q²−1)/(g+7)` | correct, scope as stated | proof re-derived; all 569 subgroup quotients from independently derived branch data; middle-square quotient and descent factors computed `q ≤ 15` |
| (iv) Pell boundary is a `K`-square | correct (and the converse holds) | proof re-derived; `nfroots` check for the five Pell `q ≤ 5741` and no non-Pell odd `q ≤ 301` |
| (v) real gaps | correct; vacuous given the height bound, as the report says | proof re-derived; high-precision grid for `q = 3,…,15, 29, 169`; 15 genuine integral six-square configurations |
| (vi) gcd coefficient `< 3/8` would cap `q` | correct as a conditional deduction | threshold derived independently; literature checked |
| Opening summary | slightly over-labelled ("Proved here" also covers the conditional (vi)) | — |

## Clear defects

None.

## Fixable gaps

1. **Dependency of (vi) not stated where it is read.** The "sharper conditional deduction" (§4) needs that the
   aligned differences `T_±^ε` have common formal denominator divisible by `N_ε`. That is the membership
   statement of [`depth/REPORT.md` §2.1](../../squares/depth/REPORT.md), **unrefereed** (its review is in progress
   and the README marks that report "under correction"). The report says this in the preceding paragraph. The
   opening summary ("Proved here …") and the README row ("A uniform elliptic greatest-common-divisor estimate …
   would cap these multipliers") present it as unconditional apart from the gcd estimate. Repair: add "given the
   depth report's unrefereed phase-lattice statement".
2. **Citation of Silverman misdescribes the known conditional result.** The report says a "fixed-curve bound with
   constants depending on the pair of points cannot be substituted here", citing Silverman (Monatsh. Math. 145
   (2005), arXiv math/0407415). Silverman's **Theorem 3** is stronger than that description. Assuming Vojta's
   conjecture for `E²` blown up at `(O,O)`, for a **fixed** `E/Q` and every `ε > 0` it gives
   `gcd(D_P, D_Q) ≤ (H(P)H(Q))^ε` for **all** pairs `(P,Q) ∈ E²(Q)` outside a finite union `Z_ε` of translates of
   proper algebraic subgroups. The constant depends on `E` and `ε` only. Pair-dependent constants appear only in
   his Example 2, for multiples `mP, nQ`. The real obstructions to using it here are different:
   - the curve `E_{n_D}` varies, so the constant `C_ε(E_{n_D})` must be replaced by `κ log n_D + O(1)`;
   - the exceptional set `Z_ε(E_{n_D})` must be controlled uniformly.

   The general form of Vojta's conjecture for quadratic points on the blow-up of `E_1²` predicts exactly this
   shape, with a discriminant term, outside an exceptional set. The depth report's §3.4 already says so; citing it
   would complete the picture. Unconditional results that I could find are over function fields only (Silverman,
   arXiv math/0402016; Ghioca–Hsia–Tucker, arXiv 1703.01343; Barroero–Capuano–Turchet, Res. Number Theory 10
   (2024), arXiv 2205.05562). That matches the depth report's literature paragraph.
3. **PART3 quoted incompletely.** §1 says "Sector Part 3 excludes the classes `q ≡ 9, 19 (mod 28)`". PART3's
   table excludes eight odd classes, `±3, ±7, ±9, ±11 (mod 28)` (its own summary lists `3,7,9,11,17,19,21,25`).
   Pell multipliers are `≡ 1, 5 (mod 28)` (I checked the recurrence modulo 28), so "outside the Pell family"
   holds for all eight. Note also that PART3 is unrefereed.
4. **The replay prints formulae as if they were results.** In `tail_check.gp` the columns "root genus",
   "middle-square genus" and "quadratic descent genus" are `24r−31`, `(r−5)/4`, `(r−9)/8`, not computed values.
   `A_q`, `B_q` and `2B_q² − A_q²` are never formed. The Pell part checks the arithmetic of the boundary square
   only. The multipliers tested (`3, 5, 7, 9`) include no `q` with two distinct prime factors. The checks it does
   make are correct and pass. My replay closes these gaps: genus computed, middle square and descent formed,
   `q = 15, 21, 33, 35, 39` included.

## Weak concerns

- **The Pell lift in the opening summary.** "The Pell boundary lifts to the uniform quadratic descent" refers to
  the descent set-up of PART3 (unrefereed). The lemma actually proved, that `(1+q√2)/(1+√2)` is a square in
  `Q(√2)` exactly for Pell `q`, is self-contained and correct. Only the phrase "uniform quadratic descent" leans on
  PART3.
- **Physical relevance of small `q`.** `q = 3` is already excluded by the refereed norm floor `‖c‖∞ ≥ 5`. PART3
  (unrefereed) excludes all `q ≡ ±3, ±7, ±9, ±11 (mod 28)`. The geometric theorems are correct for all odd `q`;
  only `q ≡ ±1, ±5, ±13 (mod 28)`, `q ≥ 5`, matter for boards. This is not a defect, but the statements could say so.

## Optional remarks

- In the genus table of `REVIEW-PART2.md` for `(1,b)`, `b = 2..7`: the values 185, 569, 1145 (`b = 3, 5, 7`)
  belong to this family and equal `24b² − 31`. The values 89, 377, 857 (`b = 2, 4, 6`) are outside it: even
  multipliers fail the refereed parity condition. They fit `24b² − 7`. My computation adds 1913, 2873, 4025, 5369
  for `q = 9, 11, 13, 15`.
- For `q = 3` the smallest positive-genus quotient is an elliptic curve over `Q`: `Y² = −7T⁴ + 60T³ + 30T² − 84T + 17`,
  `j = 185193/73`, conductor 1168. It is not the CM curve `y² = x³ − x`. This does not matter, since `q = 3` is
  excluded anyway.
- The converse of (iv) also holds. `(1+q√2)/(1+√2)` has norm `2q² − 1`, so it is a `K`-square only if
  `2q² − 1` is a rational square. No odd non-Pell `q ≤ 301` gives a `K`-square.
- Asymptotically the three real quantities are `gap₁ ≈ e q⁵d³/40`, `η ≈ q²d²/5` and `gap₂ ≈ e q³d³/20`. The stated
  bounds `1/10`, `(1/6, 1/3)` and `1/6` therefore hold with factors of about 4, 1.2 and 3.3.

## Details by claim

### (i) Components, squarefreeness, genus

Setting, matching PART2 (12) for `(a,b) = (1,q)` in the adjacent placement with `x_a` central:
`Z = 2 − dR_q(1/d) = F_0(x)/x`, `Z ± d = F_{±1}(x)/x`. My code computes the genus of (12) over the `t`-line
directly and gets the same values.

Re-derivation of the squarefreeness step:

1. `P_j = ((2x+j)B − N)/(x+j)` has degree `q² − 1` and leading coefficient `2q² − 1`. It is coprime to `B`,
   because `N, B` are coprime.
2. The removed root `x = −j` is simple because `F_j'(−j) = 2 − R'(−j) = 2 − q²`. Here `R(x) − e = q²(x − e) + O((x−e)²)`
   at a two-torsion abscissa `e`, since `[q]` is étale and fixes the two-torsion.
3. `[q]*(dx/y) = q·dx/y` gives the identity `R'²(x³ − x) = q²(R³ − R)`, verified exactly for `q ≤ 15`. At a double
   root `x₀` of `F_j` this forces `4(x₀³ − x₀) = q²((2x₀+j)³ − (2x₀+j))`. The roots of this cubic are `0, ±1` and
   `x*`, with `x*² = (q²−2)/(4q²−2)` for `j = 0` and `x* = j(1+q²)/(1−2q²)` for `j = ±1`. The roots `0, ±1` other
   than `−j` are not zeros of `F_j`, because `F_j(e) = e + j`.
4. Take any odd `p | q`. Numerator and denominator of `x*` (or `x*²`) are `p`-units, and `x* ≡ e (mod p)` with
   `e = ±1` (`j = 0`) or `e = j`. The curve `y² = x³ − x` has good reduction at `p`, and the point over `x*`
   reduces to the two-torsion point `(e, 0)`. Since `q` is odd, `[q]` fixes it, so `R(x*)` is `p`-integral with
   `R(x*) ≡ e`. But `2x* + j ≡ 2e + j ≢ e`, because `e + j ≠ 0` and `p` is odd. Hence `F_j(x*) ≠ 0`.

   Nothing more about `q` is used. I evaluated this step exactly, including `v_p(R(x*) − e) > 0` at every odd
   `p | q`, for `q = 3, 5, 9, 15, 21, 25, 27` ([`independent.out`](independent.out)).

Disjointness: `F_i − F_j = i − j`, and `F_j(e) = e + j ≠ 0` off `e = −j`.

The square classes over `C(x)` are generated by `x(x−1)`, `x(x+1)`, `P_{−1}`, `P_0`, `P_1`. They have rank 5,
branch points `3(q²−1) + 3`, and are unramified at `∞`. Riemann–Hurwitz gives `2g − 2 = −64 + 16·3q²`, so
`g = 24q² − 31`. The multiplied row adds nothing: `(R+j)/(x+j)` has even divisor on the `x`-line and limit
`1/q²` at `∞`, so it is a square in `Q(x)`. The 8 components are its sign choices, each defined over `Q`.
Rational `t` gave rational squares for all six cells of rows 0 and `+` in every example I built.

Numerics (my code; division polynomials by the classical recursion, validated against PARI's group law over
`F_1000003` and by `R_9 = R_3∘R_3`, `R_15 = R_3∘R_5 = R_5∘R_3`):

| `q` | 3 | 5 | 7 | 9 | 11 | 13 | 15 |
|---|---|---|---|---|---|---|---|
| `deg P_j` (each), squarefree, pairwise coprime, off `0,±1`, `B` | 8 ✓ | 24 ✓ | 48 ✓ | 80 ✓ | 120 ✓ | 168 ✓ | 224 ✓ |
| branch places | 27 | 75 | 147 | 243 | 363 | 507 | 675 |
| genus by Kani–Rosen (31 quadratic subcovers, Yun decomposition of the actual radicands) | 185 | 569 | 1145 | 1913 | 2873 | 4025 | 5369 |

Over the `t`-line, for `q = 3, 5`, the seven quadratic subcovers of (12) have genera
`(2q²−3, 2q²−3, 4q²−5, 2q²−3, 4q²−5, 4q²−5, 6q²−7)`; their sum is again `24q² − 31`.

### (ii) Gonality, pencil, automorphisms

**Inequality used.** Castelnuovo–Severi (Stichtenoth, §3.11): if `F = F₁F₂` with `[F:F_i] = n_i`, then
`g(F) ≤ n₁g₁ + n₂g₂ + (n₁−1)(n₂−1)`. The report applies it to the compositum `F' = C(t)·C(G)` inside `C(C_q)`.
The compositum hypothesis (the two maps do not factor through a common nontrivial map) therefore holds by
construction. `F'` is intermediate in the Galois `(Z/2)³` extension `C(C_q)/C(t)`, so `h = [F':C(t)] ∈ {1,2,4,8}`.

**The genus input.** Every intermediate cover of degree `h ≥ 2` over the `t`-line has genus at least
`1 + h(q² − 2)`. A nontrivial character involves some colour, whose `4(q²−1)` points are then branched. Equality
holds for one-colour quadratic subcovers (`2q² − 3`). My subgroup computation confirms this for every
intermediate cover.

**`P¹`, `m ≤ 8`.** For `h ≥ 2` we would need `1 + h(q²−2) ≤ (h−1)²`. At `q = 3`: `15 > 1`, `29 > 9`, `57 > 49`.
This is tightest at `h = 8` and holds with room to spare for larger `q`. So `h = 1`, `C(G) ⊆ C(t)`, and
`m ≤ 8 = [F:C(t)]` forces equality. Gonality 8 and the unique `g¹₈` hold for every odd `q ≥ 3`.

**Automorphisms.** Every automorphism preserves `C(t)`, with kernel the deck group (order 8). The image is a
finite subgroup of `PGL₂(C)` containing the natural `D₄`, so it is `D_n` with `4 | n` or `S₄`.

- `D_n` with `n ≥ 8` is excluded: the order-4 rotation `u ↦ iu` lies in the rotation subgroup. The branch
  polynomial `Q(u) = (1−u⁴)^{N₀}P(x(u))` is squarefree, of degree `4N₀`, with nonzero constant term, and is a
  polynomial in `u⁴`. Its `u⁴` coefficient is nonzero. I verified the formula `x(u) = 2u²/(i(1−u⁴))` symbolically.
  I verified `Q(u)` itself (degree, squarefree, only powers `u⁴ᵏ`) for `q ≤ 7`, and the closed form of the `u⁴`
  coefficient against the actual polynomials for `q ≤ 15`. I also re-derived the closed form from
  `β = (r−r³)/5`, the `B`-jet `r(r−1)/6` and the product formula for `P`.
- `S₄` is excluded. The colour action is nontrivial, since `x ↦ −x` swaps colours `±1`. So its kernel is `V₄`
  or `A₄`, and `B₀` is their normal Klein subgroup. The induced `S₃` permutes `0, ±1`. Its order-3 element has
  matrix `M` with `M³ = −8I`, and the eigenvalue `λ` is real because `P ∈ Q[x]`, so `λ = P(1)/P(0) = 2^{N₀}`. But
  `P(e) = (2−r)B(e)³` and `B(1)/B(0) = 2^{(r−1)/2}` (positive, as `B = ψ_q²`) give `2^{N₀/2}`. Both evaluations
  were verified exactly for `q ≤ 15`.

All 64 automorphisms have rational formulas: sign changes, and `x ↦ −x` lifted by `w_± ↦ w_∓`, `z_j ↦ z_{−j}`,
which is an involution. So the group is `(Z/2)⁵ ⋊ C₂` over `Q`.

**Independent numerical check** ([`mobius.py`](mobius.py)). Every Möbius map sending a fixed triple of branch
points to any ordered triple of branch points was tested on the whole branch set. Exactly 8 maps preserve the set,
the dihedral group `u ↦ iᵏu, iᵏ/u`, for `q = 3` (96 points) and `q = 5` (288 points). This bounds the image even
before colours are used.

### (iii) Quotients and maps

**Quotient bound.** The report's argument re-derives correctly. A quotient by a subgroup of the sign group with a
private character has degree `h ≥ 2` over `x`, hence genus `≥ 1 + h(q²−5)/4`. A further involution over
`x ↦ −x` has at most `2h` fixed points, all above `x = 0, ∞`, so the genus is `≥ 1 + h(q²−9)/8 ≥ (q²−5)/4`.

**Independent computation** ([`quotients.py`](quotients.py)). I derived the branch data of `C_q → C_q/G = P¹_{x²}`
myself:

| place | inertia |
|---|---|
| `T = 0` | cyclic of order 4 |
| `T = ∞` | order 2 |
| `T = 1` | order 2 |
| roots of `P_0` and of `P_{±1}` | order 2 |

The script lists explicit generators. Riemann–Hurwitz with double cosets then gives the genus of `C_q/H` for all
569 subgroups `H`. For `q = 3, 5, 7, 9, 11, 13, 15, 29`:

- the smallest positive quotient genus is `(q²−5)/4`, attained by exactly one quotient, the middle-square
  quotient;
- within the sign group it is `(q²−3)/2`;
- the `t`-line bound holds;
- `|H| ≥ 8(q²−1)/(g+7)` holds for every positive-genus quotient.

**Middle square** (computed, `q ≤ 15`): `A_q, B_q` have degree `(q²−1)/4`, `A_q(0) = 1`, `B_q(0) = q`, and
`2B_q² − A_q²` is squarefree of degree `(q²−1)/2`, so the genus is `(q²−5)/4`. Squarefreeness of `A_q² − 2B_q²`
gives simple roots for `A_q ± √2 B_q`, so the descent covers have genus `(q²−9)/8`. That is 0 at `q = 3` and 2 at
`q = 5`, matching the reviewed `(0,5,1)` descent.

**The degree bound.** From the same inequality, `h(q²−1) ≤ k(g + h − 1)` with `k = mh/8`. Hence
`m ≥ 8(q²−1)/(g+h−1) ≥ 8(q²−1)/(g+7)`.

**What it excludes:**

- automorphism quotients of bounded genus along any infinite set of `q`;
- maps of bounded degree to curves of bounded genus, uniformly in `q`.

**What it does not exclude** (the report says the first; the rest should be read the same way):

- maps of degree `≥ q² − 1` to a fixed elliptic curve, or to fixed curves of small genus;
- isogeny factors of small dimension in `Jac C_q`. `Jac C_q` is isogenous to the product of the Jacobians of the
  31 quadratic subcovers. Nothing here rules out elliptic or other small factors, and such a factor gives exactly a
  map of large degree;
- correspondences, and étale covers followed by quotients. The `Q(√2)` descent curves are of this kind: they have
  genus `(q²−9)/8`, **smaller** than every positive-genus quotient, yet they are not quotients of `C_q`;
- methods that are not maps at all: Chabauty-type or uniform Mordell bounds, whose constants grow with the genus,
  and arguments on the nine-root surface, in which these curves are Zariski dense (§3 of the report).

### (iv) Pell boundary

`1 + q√2` and `1 − q√2` are coprime in `Z[√2]`: a common prime divides 2, and the norm `−k²` is odd. Their product
is `−k²`, so `1 + q√2 = ±(1+√2)^{odd}·γ²`. The sign is `+` at the real embedding with `√2 > 0`. This is correct,
and `q ≡ 1 (mod 4)` is not used.

Exact check: a `K`-square for `q = 5, 29, 169, 985, 5741` (all Pell `q ≤ 6000`), and for no odd non-Pell
`q ≤ 301`. The boundary fibre over
`x = ∞` has radicals `±1`, `±√(2 − q⁻²)`, `±1/q`, so it splits over `Q` exactly for Pell `q`.

### (v) Real gaps

Both proofs re-derive.

- **First gap.** `w' = √(1 + w⁴/4)`, `x = 1/w² + w²/4`, `w(u)² ≤ d/(1 − d/4)`, `qu ≤ 1/2`, the integer equals
  `e√d (w(qu) − q w(u))`, and `(5/4)^{5/2} < 2`.
- **Pell gap.** The difference equals `eqd√(2a)(V^{−1/2} − (aU)^{−1/2})`. The bounds
  `2η − ad² ≤ aU − V ≤ 2η + d²/b` hold, and `η > q²d²/6 ≥ 3d²/2 > ad²/2` gives positivity.

Numerics at 80 digits, with `R_q` evaluated by the elliptic exponential and cross-checked against the exact
polynomial (`q = 3, 5, 7, 9, 15, 29, 169`; `d` from `1/(5q²)` down by a factor `e^{−20}`):

- `gap₁/(e q⁵d³) ∈ [0.0247, 0.0251]`, inside `(0, 1/10)`;
- `η/(q²d²) ∈ [0.1975, 0.2006]`, inside `(1/6, 1/3)`;
- `gap₂/(e q³d³) ∈ [0.047, 0.0502]`, inside `(0, 1/6)`, for `q = 5, 29, 169`.

**Genuine integral examples.** 15 six-square configurations with rows 0 and `+` integral squares and `d ≤ 1/(5q²)`
(`q = 3, 5, 7`). The first gap uses only these two rows. Each has `0 < I < e q⁵d³/10`, with `log₁₀(e q⁵d³)`
between 37 and 387. The test cannot be sharp, because the minimal scale `e` is enormous.

The comparison with the height bound is also correct. `d > 2^{−1/q²}e^{−2/q²}` implies both cutoffs for `q ≥ 3`
and all `e ≥ 1`. For example, the first cutoff needs `e^{1/3 − 2/q²} ≥ 10^{1/3}2^{1/q²}q^{−5/3}`, and the right
side is below `0.38` at `q = 3`.

### (vi) The threshold `3/8`

**Derivation.**

- `ĥ(P_+) = q²ĥ(P_0) < L + ½log 2` and `ĥ(P_0) ≥ ½log(m/g_0)` give `g_0 > m^{1−1/q²}2^{−1/q²}`.
- Crossing divisibility gives `g_0 g'_j | m + jD < 2m` (with `gcd(g_0, g'_j) = 1` by primitivity), so
  `g'_j < 2^{1+1/q²}m^{1/q²}`.
- With `S > e^{3/2}` and `F_S = S/∏g'_j = ∏_ε N_ε`, this gives `log F_S ≥ (3/2 − 6/q²)L − O(1)`, with an absolute
  `O(1)`. So the largest phase has `log N ≥ (3/8 − 3/(2q²))L − O(1)`.
- For `(0,q,1)` all four signed sums are `±(q±1) ≠ 0`. `T_+ ∈ {(q±1)P_0}` and `T_− = ε_−P_− − P_0` are
  independent, and both have `ĥ ≤ (1 + 1/q)²(L + ½log 2)`.
- If `log N ≤ ε max ĥ(T_±) + κ log n_D + O(1)` with `ε < 3/8`, then for `q ≥ q₀(ε)` we get
  `κ log n_D ≥ δL − O(1)` with `δ > 0`. Then `q² < (L + ½log 2)/(½log n_D)` is bounded. Bounded `L` is covered by
  the refereed two-support bound `‖c‖∞ < 2√((L + ½log 2)/log 1201)`.
- The threshold is the limit of `(3/8 − 3/(2q²))/(1 + 1/q)²`.

**Normalisation.** `ĥ` here is the one with `ĥ(T) ≥ ½log den x(T)`, and `N` divides the **formal** denominators
(`N² | den x`). In that normalisation the trivial bound is `log N ≤ min ĥ(T_±)` (coefficient 1). So `3/8` is a
fixed saving over the trivial bound, not an `ε`.

**The statement that would be needed.** There must be an absolute constant `C` such that the following holds for
every squarefree `n` and every pair of independent `T₁, T₂ ∈ E_n(Q)` (at least every pair arising as the aligned
differences of a board):

```
log gcd(formal den T₁, formal den T₂) ≤ ε max ĥ(T_i) + κ log n + C
```

with `ε < 3/8`, `κ` fixed, and either no exceptional set or one shown to miss these pairs. The bound must be
uniform in the curve: the twist is unknown, so a constant `C(E_n)` would make the argument circular.

**What is known.** I found nothing unconditional over number fields, even for a fixed curve. Silverman's
Theorem 3 (see Fixable gap 2) is the fixed-curve conditional statement. The twist-uniform shape with a `log n`
term is what Vojta's conjecture for quadratic points with its discriminant term predicts. That leaves an exceptional
set, which is also not controlled.

**Inputs.** The crossing divisibility, the step floor, `ĥ(P_0) ≥ ½log(m/g_0)` and `μ ≥ ½log n_D` (PART2:
`μ ≥ f(n) > ½log n`) are refereed elsewhere and were not re-refereed. The phase membership `N_ε | den(T_±^ε)`
(depth §2.1) is unrefereed.

### Opening summary

The summary matches the body, except that "Proved here" also covers the conditional sentence on the gcd estimate
(Fixable gap 1) and the phrase "uniform quadratic descent" (weak concern above). It does say plainly that the
physical points and a word cap remain open. The README row likewise matches, apart from the label on (vi).

## What I did not check

- The refereed inputs named above (THEOREM §1, PART2's `μ`-floor, the parity theorem), Faltings, and Stichtenoth's
  statement number. Castelnuovo–Severi itself I used in its standard form.
- The genus formula for other placements and other pairs `(a,b)` (PART3 §4).
- §3 "scope of a common family" was read and is correct as stated, but was not computed.
- The depth report's §2.1, on which (vi) depends.
- The q = 3 elliptic quotient was not analysed beyond its `j`-invariant and conductor.
- No magic square exists to test (v) on. The integral tests use six-square configurations, which are what the
  first gap's proof uses.

## Reproduction

Run from the repository root with PARI/GP 2.17 and Python 3. `mobius.py` needs `numpy` and `cypari2`:

```sh
scratch="$(mktemp -d)"
nice -n 19 gp -q squares/tail/tail_check.gp                 # author's replay, < 1 s
nice -n 19 gp -q reviews/squares-tail/independent.gp        # claims (i)-(v), about 6 s, ends "ALL PASS"
nice -n 19 python3 -I reviews/squares-tail/quotients.py     # all 569 quotients, about 20 s, ends "ALL PASS"
python3 -m venv "$scratch/venv" && "$scratch/venv/bin/pip" -q install numpy cypari2
nice -n 19 "$scratch/venv/bin/python" -I reviews/squares-tail/mobius.py   # about 90 s
```

Peak memory below 50 MiB for each. Outputs: [`author_replay.out`](author_replay.out),
[`independent.out`](independent.out), [`quotients.out`](quotients.out), [`mobius.out`](mobius.out).

## Statements safe to put in the README

Paste-ready row:

| II | Magic squares of squares, the unbounded two-support tail. For every odd `q ≥ 3` the root curve of the relation `(0,q,1)` has eight geometrically integral components over `Q`, each of genus `24q² − 31`, of gonality eight with a unique degree-eight pencil, and with geometric automorphism group `(Z/2)^5 ⋊ C_2` of order 64, all defined over `Q`. Its smallest automorphism quotient of positive genus has genus `(q² − 5)/4` (the middle-square quotient), and a map of degree `m` to any curve of genus `g ≥ 1` needs `m ≥ 8(q² − 1)/(g + 7)`: no quotient, and no map of bounded degree to a curve of bounded genus, exists uniformly in `q`. Maps of growing degree, small isogeny factors of the Jacobian and correspondences are not excluded. The Pell boundary value `(1+q√2)/(1+√2)` is a square in `Q(√2)` exactly for the Pell multipliers `2q² − 1 = k²`. The integral spacing inequalities near that boundary hold and are weaker than the central-mark height bound. Conditionally on the depth report's unrefereed phase-lattice statement, a gcd estimate for two independent points on the twists `E_n`, uniform in `n` and with height coefficient below `3/8` (plus `O(log n)`), would cap these multipliers; no such estimate is known, even for a fixed curve. Open: the physical points of these curves, and any bound on the relation that does not grow with the height | **Refereed** (adversarial review by an agent of another model family: no clear defect; every proof re-derived; genus confirmed exactly for `q ≤ 15` by an independent Kani–Rosen count, distinctness by modular certificate to `q = 41`; the genera of all 569 automorphism quotients recomputed from independently derived branch data; the set-stabiliser of the branch locus found numerically to have order 8 for `q = 3, 5`). The gcd statement is a refereed conditional deduction. Wording repairs requested: the Silverman citation, the PART3 residue classes, and the dependency label on the gcd deduction | index 2: refereed | [`squares/tail/REPORT.md`](squares/tail/REPORT.md), [`reviews/squares-tail/REVIEW.md`](reviews/squares-tail/REVIEW.md) |

Safe statements, with levels:

1. **For every odd `q ≥ 3`, the `(0,q,1)` root curve has eight geometrically integral components over `Q`, each of
   genus `24q² − 31`.** *Written proof, independently refereed*; checked exactly for `q ≤ 15` and, for
   distinctness, by modular certificate for `17 ≤ q ≤ 41`. The values for `q = 3, 5, 7` agree with the independent
   genus table of `REVIEW-PART2.md` (185, 569, 1145).
2. **Each component has gonality 8, a unique degree-8 pencil (the central-row parameter `t`), and geometric
   automorphism group `(Z/2)⁵ ⋊ C₂` of order 64, all defined over `Q`.** *Written proof, independently refereed*.
   Branch-set stabiliser checked numerically for `q = 3, 5`.
3. **Its smallest positive-genus automorphism quotient has genus `(q² − 5)/4`. The `Q(√2)` descent curves have
   genus `(q² − 9)/8`. Any map of degree `m` to a curve of genus `g ≥ 1` has `m ≥ 8(q² − 1)/(g + 7)`.**
   *Written proof, independently refereed*; all quotient genera recomputed for `q ≤ 15` and `q = 29`. Scope: maps
   of growing degree, small isogeny factors and correspondences are not excluded.
4. **The boundary value `(1+q√2)/(1+√2)` is a square in `Q(√2)` if and only if `2q² − 1` is a square.**
   *Written proof, independently refereed* (the converse is the referee's one-line norm argument).
5. **An integral board with `d ≤ 1/(5q²)` satisfies `e q⁵d³ > 10`, and for Pell `q` also `D > 6^{1/3}e^{5/3}/q`.
   Both are implied by the central-mark height bound `d > 2^{−1/q²}e^{−2/q²}`.** *Written proof, independently
   refereed*; checked numerically to 80 digits.
6. **Conditional:** given the depth report's unrefereed phase-lattice statement, a twist-uniform gcd estimate
   `log N ≤ ε max ĥ(T_±) + κ log n_D + O(1)` with `ε < 3/8` would bound `q`. *Conditional deduction,
   independently refereed*; the estimate is open, even for a fixed curve over `Q`, unconditionally.
7. **Open:** rational points of these curves; a bound on `q` uniform in the height.
