# Second referee's report on `squares/THEOREM.md`

Reviewed text: `squares/THEOREM.md` as last changed by commit `0cec2f9` (SHA-256 of the file begins `05c931a9ecb48164`); it is unchanged at the head I worked on. Role: the second, slower pass. I rewrote the whole proof before opening the first referee's reports; the rewritten proof is [`PROOF-REWRITTEN.md`](PROOF-REWRITTEN.md).

## Verdict

**The proof is complete and correct.** No step fails.

> **Theorem.** In any 3×3 magic square of nine distinct integer squares, at least one of the two axial triples of congruent-number marks is independent over **Z**; equivalently the two marked subgroups cannot both have rank at most two.

- I re-derived every lemma, every case of every case distinction and every constant from scratch. My derivation agrees with the source in **every constant, sign and hypothesis**; there was no point at which I had to decide between two different values.
- The gaps I had to fill are all small: one or two lines each (§2 below, 17 items). None needed a new idea.
- Everything that can be tested numerically was tested with code written from my rewritten proof: 75,225 exact checks of the height formula and of the prime-by-prime coupling identity on 271 genuine pairs of lines of squares (Bremner's and Parker's squares included), 32 symbolic identities, 73 exact constant and combinatorial checks. No failure.
- The claim "no computer search, no sieve, no unpublished input" is true of the proof of the theorem. For `e ≥ 65`, which is all the theorem needs, every numerical inequality reduces to comparisons a reader can do by hand (`PROOF-REWRITTEN.md`, Lemma 5.3).
- The Lean declarations cited by the text state what the text says they state, and depend only on the three standard axioms (§5).

Three wording points in the source should be repaired before the text is shown outside (§3, items D1–D3). They are citation and convention points; none touches the mathematics.

Level of evidence of the theorem after this pass: **written proof, independently refereed twice inside the project; partly Lean-verified** (the short-relation half), **not peer reviewed outside the project, not fully formalised**.

## 1. What was done

| File | Content |
| --- | --- |
| [`PROOF-REWRITTEN.md`](PROOF-REWRITTEN.md) | The proof in my own words, self-contained: 5 external facts stated exactly with their hypotheses checked, 7 sections, every case written out, every constant derived. |
| [`constants_exact.py`](constants_exact.py) → `.out` | Every scalar claim of the source (§2 spectral test, the sharpness remark, §5) with exact rationals; logarithm comparisons as comparisons of integers; scans of the whole range of `e`. 48 checks. |
| [`identities.gp`](identities.gp) → `.out` | Every polynomial identity used, symbolically; the formal group law of `y² = x³ + ax` recomputed from the chord construction to degree 13 and compared with actual addition on `p`-adic points, `p = 2, 3, 5, 7`, non-minimal models included. 32 checks. |
| [`heights_coupling.gp`](heights_coupling.gp) → `.out` | Height formula for doubles against PARI and against the direct limit; coupling identity prime by prime; real term; polarisation; lattice minimum; parity on genuine relations. 75,225 checks. |
| [`board_gram_lattice.py`](board_gram_lattice.py) → `.out` | Normal form of a magic square, offsets, residues, count of representations and centre floor by brute force (`e ≤ 4000`), contents, Gram criterion and vertex bound on random exact matrices, covolume bound and relation bound on random lattices. 25 checks. |
| [`section3_tests.gp`](section3_tests.gp), [`rows_norm5.py`](rows_norm5.py) → `.out` | Light tests of the side statements of §3 of the source (not used by the theorem). 12,876 checks. |
| [`LeanAxioms.lean`](LeanAxioms.lean) → `.out` | Statements and axioms of the Lean declarations the text cites. |

Order of work: (1) read the text; (2) derivation and rewritten proof; (3) numerical tests; (4) Lean declarations; (5) only then the first referee's `REVIEW.md` and `REVIEW-REORDERED.md` and the repository's `theorem_constants.py`. The two cross-checks added after step 5 are marked as such in §7.

## 2. Gaps I had to fill

Each item: what the source leaves implicit, and the filling (reference to `PROOF-REWRITTEN.md`). "Small" means one or two lines.

**Board (§1 of the source)**

1. *Distinct offsets.* "The four positive offsets are distinct since the nine cells are distinct" needs `S ≠ 2D` and `D ≠ 2S` as well as `D ≠ S`. They hold because `m+S−D = m+D` and `m+D−S = m+S` would identify two cells. In general distinctness is `aS+bD ≠ 0` for all nonzero `(a,b)` with `|a|,|b| ≤ 2`. (Lemma 1.2.)
2. *Roots prime to six.* The step from "progressions of square residues are constant" to "all roots prime to six" is: `12 ∣ D, S`, so every cell is `≡ m` modulo 12, so a common factor 2 or 3 of `m` would divide every root. (Lemma 1.3.)
3. *Offsets and representations.* `a ≡ b (mod 2)` is needed for `X, Y` to be integers; it follows from `a² + b² = 2e²`. (Lemma 1.6.)
4. *Normalisation of the pairing.* The text says "its bilinear pairing" without fixing the factor. The formula `2⟨P,Q⟩ = Σ A_v + …` and the Gram matrix with diagonal `h_i` are consistent only with `⟨P,P⟩ = ĥ(P)`, i.e. one half of the pairing of Silverman VIII.9.3(c). With that convention every constant is right. (§0.2.)

**Heights (§2 of the source)**

5. *Even denominator when `A, B` are both odd.* The text says the second form "is divisible by four". For the reduced denominator to be even one needs `8 ∣ A² − B²`, which holds. (Lemma 3.1.)
6. *No multiple of a nonzero double is `O`.* The telescoping needs every `[2^ℓ]R` to be finite. It is: odd numerator and even nonzero denominator give `AB(A²−B²) ≠ 0` at each step. The clause "`w_ℓ = 0` at infinity" is therefore never used. (Lemma 3.2(1).)
7. *Upper bound for a mark.* Precisely: `A_ℓ > B_ℓ > 0` persists (strictly, since `1+√2` is irrational), `s_ℓ = 4^{-ℓ} log(A_ℓ+B_ℓ)` is strictly decreasing, and `4^{-ℓ} log A_ℓ < s_ℓ ≤ s_1 < s_0`. (Lemma 3.4.)
8. *From depth to height.* `h(X) ≥ log|denominator| = Σ_p log⁺|X|_p`. (Lemma 3.5.)
9. *Depth of a rational point equals the valuation of its parameter* on `Y² = X³ − X` over `Q_p(√D)`, half-integral when `v_p(D)` is odd. (§2.2.)
10. *Formal group on non-minimal models and ramified extensions.* The text asserts this with a citation to chapters in which the key proposition (Silverman VII.2.2) is stated for a minimal equation. I checked that its proof uses only integrality of the coefficients, found the statement in exactly the needed generality in the literature (Pannekoek, arXiv:1211.5833, §2.1, formula (2) and Proposition 4: any Weierstrass curve over the integers of a finite extension of `Q_p`), and tested it numerically, non-minimal models included. ((E2).)
11. *Divisibility of the formal law by `z₁+z₂`.* Proof: `F(z,−z) = 0`, substitute `z₂ = u − z₁`, divide by `u`; the quotient has constant term 1. (Lemma 2.1(2).)
12. *Real place.* "Both sums are on the identity component, where `X ≥ 1`" is correct. I used instead: a nonzero double has `|X| ≥ 1` and `X ≠ −1`, and real points have `X ∈ [−1,0] ∪ [1,∞)`. (Proposition 4.5.)

**Gram test (§2 of the source)**

13. *Lowering the trace* in the vertex bound needs `3u ≤ T_tr`; it follows from `u < T_tr − u − H` and `u < H`. A vertex of the polygon has two *different* coordinates at a bound. (Lemma 5.2(3).)
14. *"The axis opposite the lesser depth"* must be read as: the axis whose off-diagonal bound contains the lesser depth. The other reading gives nothing. (Proposition 5.4(2).)
15. *The diagonal bound of the first test* uses `log S ≥ (3/2)L`, from the step bound; not said at that place. (Lemma 3.6.)

**Ranks (§2 of the source)**

16. *Rank at most two gives a Gram matrix that is not positive definite*: a nonzero relation `c` has `cᵀGc = ĥ(Σ c_iP_i) = 0`. "Singular" is not needed. (Proof of the theorem.)
17. *Rank two.* A shortest vector is primitive, hence part of a basis; the pair "area" is the `2×2` Gram determinant `= n_k²Δ ≤ h_ih_j`; the definiteness argument written out with Dirichlet's theorem. (Lemmas 7.3, 7.4, Proposition 7.5.)

Points I checked where the source is already complete, because they looked like possible gaps: in the case `p ∤ D`, `p ∣ S`, `l = 0` the factor `X_P² + X_PX_Q + X_Q² − 1` need not be a unit, and the text does not claim it (only "valuation at least `s`" is used); in the cases `0 < l < s` and `l ≥ s` the half-integers `l/2`, `s/2` are automatically integers in the unramified field; evenness of `v_3(r)` is needed in both cases of the `(1,1,2)` argument and is used in both.

## 3. Discrepancies with the source

**In mathematics: none.** Every constant (`T(e)`, `H₀ = 11091/10000`, `b₀ = 19/125`, `x₀ = 9/50`, `x₁ = 4269/10000`, the three positive fractions, `4H₀² < 27x₁²`, the dyadic term `(1 − ½v₂(i−j)) log 2`, the correction `(log 2)/6`, the factor `6m/S`), every sign and every hypothesis of §§1–2 came out the same in my derivation.

**In wording** (suggested one-line repairs; correctness unaffected):

- **D1. Evidence table, row "Canonical height is quadratic and positive definite modulo torsion … Theorem 9.3".** Theorem VIII.9.3 gives quadraticity and vanishing exactly on torsion; positive definiteness on `E(Q) ⊗ R` is Proposition VIII.9.6. More to the point, the proof as now written uses *neither*: it uses only the existence of the limit and the quadratic-form property (VIII.9.1, 9.3(a)–(c)), proves non-torsion of doubles by the explicit height floor, and proves the rank-two definiteness inline. The row should say "quadratic form", and the inputs should list Dirichlet's approximation theorem, which the inline argument uses ("by rational approximation").
- **D2. Normalisation of the pairing** (gap 4): add "`⟨P,P⟩ = ĥ(P)`".
- **D3. "the second form is divisible by four"** (gap 5): say "by 32", or "`8 ∣ A² − B²`".
- D4. "[p]z = pz + O(z³)" in "Local group facts" is used only in §3, not in the theorem. In §3, "modulo 64 at two" is weaker than what is proved (`2^{2v₂(D)+1}`, at least 128 on a board).
- D5. The letter `h` denotes heights and, in the `(1,1,2)` paragraph, `v₃(r)`.
- D6. The proof of the theorem never uses that the contents `g_i` are squares (§1 of the source proves it; §3 uses it).

The source claims the caps `H₀`, `b₀` for all `e ≥ 24`. That is correct (`2^{5000} < 24^{1091}`, which follows from `3^{12} > 2^{19}`; `β(24) < 19/125` as one integer comparison; monotonicity). The theorem needs only `e ≥ 65`, where `H(e) < 13/12` and `β(e) < 85/576` follow from `65 > 2⁶`, `φ(65) > 7`, `6⁶ < 9·7³·2⁴`, `9⁴ < 2^{13}`.

## 4. Numerical tests

All scripts end with `ALL PASS`. Outputs are in the `.out` files.

| Test | Data | Result |
| --- | --- | --- |
| Height of a nonzero double: `ĥ = ½h(X) + ξ`, `0 < ξ ≤ (log 2)/3`, odd numerator and even denominator, no cancellation, `½ log A ≤ ĥ < ½ log(A+B)` | 618 doubles on `E_n`, `n ≤ 400` (2-descent generators and combinations); PARI's height and, independently, the direct limit | identity to `10^{-25}`; ratio PARI/formula exactly 2; `ξ ∈ (2.7·10^{-6}, 0.1733]` |
| Same quantity on non-doubles (not claimed) | 2,472 points | takes values down to `−(log 2)/4`: the hypothesis "double" is necessary |
| Coupling identity at every odd prime and at 2; `Σ_p\|A_p\| = K_S − (1 − ½v₂(i−j)) log 2`; the three labellings `(0,1), (1,0), (−1,1)` | 271 pairs of full lines `M ± D, M`, `M' ± D, M'` of integer squares, both middles odd, coprime: 248 from generators (mixed rank), 23 from the exhaustive list of progressions with middle root `≤ 4500`; 813 labelled pairs | exact, no mismatch |
| Sub-cases reached (labelling `(0,1)`) | | `p∣D,p∣S`: 227; `p∣D,p∤S`: 467 / 223 / 1,703; `p∤D,p∣S`: `l=0` 2,610, `0<l<s` 22, `l≥s` 211; `p=2`: 271 |
| Formal-group fact `depth(P ± Q) = v(τ_P ± τ_Q)` at 2 and at ramified odd primes | same pairs | exact |
| Real term: chord formulas, `b² − c² = δ²(uv+1)²`, `X(P±Q) ≥ 1`, `\|A_∞\| < ½ log(2(u+v)/\|δ\|)` | same pairs | holds |
| Polarisation `2⟨P,Q⟩ = Σ_v A_v + (ξ₊ − ξ₋)/2` against PARI's bilinear height | same pairs | to `10^{-25}` |
| Pair bound of (1) | 581 labelled pairs with `m > D+S` | holds; least slack 0.354 |
| Intermediate pair bound (before worst cases are inserted) | 813 labelled pairs | holds; largest ratio 0.99677 |
| Lattice minimum: `depth_p(aP+bQ) ≥` common depth; `ĥ ≥ K_common`; `ĥ ≥ ½ log 2` | combinations `\|a\|,\|b\| ≤ 2` | holds |
| Parity of exact relations between two marks | 18 dependent pairs (24 in `section3_tests.gp`) | coefficient sum even |
| Local identity on arbitrary integral pairs (not doubles) | 8,175 prime incidences | exact |
| Bremner's square with seven squares (`m = 425²`, `D = 138600`, `S = 41496`): two full `D`-lines, one full `S`-line | | all identities exact; `K_S/L = 0.878`, `K_D/L = 0.712`; heights in their windows |
| Parker's square: progressions `1, 29², 41²` and `23², 37², 47²` (`D = 840`) | | all identities exact |
| Scalar inequalities over the whole range | `H(e)`, `β(e)` for `2 ≤ e ≤ 2·10⁵` and `e = 2^k+1`, `k < 3000` (60-digit decimals); both spectral steps with the exact `H(e)`, `β(e)` for `24 ≤ e ≤ 20000` | decreasing; below the caps from 24 on; the direct test first passes at `e = 24` |
| Exact constants | 48 checks | equal to the published fractions |
| Gram criterion; vertex bound; covolume and relation bounds | 80,464 exact matrices; 65,567 feasible points; 12,844 binary forms | holds |
| Centre floor | brute force `e ≤ 4000` against the formula; least `e` with four representations | 65 |

**What "genuine" means here.** Three full `D`-lines with middles in progression *are* a magic square of squares, and two marks on both axes at once need eight square cells; neither is known. So the coupling identity is tested on two full lines of one axis against the second axis defined by gcds, which is all the identity involves. Bremner's square is the only configuration I know with a full line on the other axis as well.

## 5. The Lean declarations cited by the source

Checked against the compiled library (object files newer than their sources), with `LeanAxioms.lean`; I did not rebuild the library.

| Text | Declaration | Statement | Agrees with the text? |
| --- | --- | --- | --- |
| `gcd(g_i,g'_j) = 1`, crossing divisibility | `crossing_content`, `contents_pairwise` | for `Primitive m D S`: the contents are coprime and their product divides the cell; contents on one axis pairwise coprime for odd `m`, even `S` | yes |
| halving, duplication, chord algebra | `congruent_tangent`, `doubling_gcd_and_parity`, `doubling_sup_norm`, `doubling_sum`, `secant_product`, `secant_positive_bound`, `opposite_axis_depth` | the polynomial and parity statements used in §§1–2 | yes ("the relevant algebra") |
| centre floor `e > 64` | `center_floor_64 : ∀ B : Board, 64 < B.e.natAbs` | for every board of nine distinct positive squares; primitivity not assumed | yes |
| parity | `Board.relation_even` | primitive board, `relationSum B.mark r = 0` ⟹ `(r 0 + r 1 + r 2) % 2 = 0` | yes |
| short-row splitting | `norm_two_shapes` | primitive row, entries `≤ 2` in absolute value, even sum ⟹ unit pair or group progression | yes |
| unit pair, group progression | `no_unit_pair_axis`, `no_progression_axis` (via `no_group_progression`, stated for any congruent-number curve) | no such relation on a board | yes |
| assembly | `no_board_22_short_kernel`, `no_board_rank_at_most_two_short_kernel` | **given** `ShortRowHeightInput sector` there is no primitive board in the sector | yes: "assumes only a short-row height input" |

All sixteen declarations printed in `LeanAxioms.out` depend on `propext`, `Classical.choice`, `Quot.sound` only (some on fewer); no `sorryAx`, no `Lean.ofReduceBool`.

Scope, so that nobody overstates it: `ShortRowHeightInput` *is* the whole analytic half of the proof (heights, coupling, Gram test, lattice step): "every primitive board in the sector with `e ≥ 24` has a primitive relation on the `D`-axis with coefficients at most 2". Lean checks the other half and the assembly. The reduction from an arbitrary magic square to a `Board` (orientation, scaling) is in the text only. `Board.axisRank` is the `ℤ`-rank of the subgroup generated by the three marks, as in the text.

## 6. The rest of the document

Not part of the theorem. I re-derived each statement once, without rewriting it in full.

| Part | Status | How checked |
| --- | --- | --- |
| §2, sharpness of 24 for this scalar test | correct as a statement about the test | arithmetic exact (`constants_exact.py`); direct scan |
| Conclusion: joint Gaussian rank is the sum for distinct classes, hence `≥ 4` | correct | re-derived: the normalised marks are real points, complex conjugation splits a Gaussian relation; `D` is not a square (marks are not torsion) and `D/S` is not a square, so an automorphism of `Q(√D,√S)` negates exactly one family |
| Conclusion: "at least five" with Heard's rank-one exclusion | **not checked**; third-party working paper | outside the theorem |
| §3 cusp parameter; sum and endpoint difference | correct | re-derived; 1,984 + 2,988 exact checks; coefficient tests on 24 genuine relations |
| §3 one-axis norm at least five | correct | re-derived shape by shape; enumeration `rows_norm5.py`: nothing of norm `≤ 4` survives, 7 shapes at norm 5; `χ₁₂` identity on 735 lines |
| §3 class floor `μ ≥ f(n)` and shared-prime estimate | correct | re-derived once; floor on 516 points |
| §5 `K_S > 0.23 L` from one singular axis, `e ≥ 65` | correct | every constant exact; Bernstein coefficients recomputed by interpolation |
| §5 remaining paragraphs, §6 | descriptive; nothing claimed as proved | read |

## 7. Comparison with the first referee

Read after my derivation and tests: `reviews/squares-theorem/REVIEW.md` (on commit `848cb32`) and `REVIEW-REORDERED.md` (on `7a119c2`). The current text differs from `7a119c2` in two non-mathematical sentences (the Lean-scope sentence and "in §2"); I confirm both are now accurate.

**Agreement.** Same verdict. Same constants, same case table for the coupling identity, same treatment of ranks. Two independent test suites agree to the last digit where they overlap: the largest ratio of `|⟨P,Q⟩|` to the intermediate pair bound is `0.9967714557462030676` in both; both enumerations leave nothing of norm `≤ 4` and seven shapes at norm 5; both find `ξ ≤ 0.1733` and the defect `−(log 2)/4` for non-doubles. (These two comparisons, the intermediate bound and the row enumeration, I added after reading the first report, to compare like with like.)

**Every point where we differ.**

1. *Inputs.* The first report's README sentence lists "the Néron–Tate theorem with positive definiteness". For the current text that is more than is used: positive definiteness is proved inline, and so is non-torsion of doubles. My list is: existence and quadraticity of `ĥ` only, plus Dirichlet's theorem (D1). The first referee asked for exactly this repair; the evidence table was not updated to match.
2. *Non-minimal models.* The first report states, from memory of the book, that the proof of Silverman VII.2.2 uses only integrality. I add an independent written statement in the needed generality (gap 10) and a computation of the formal group law. Like the first referee I had no copy of Silverman's book: statement numbers are from memory, cross-checked against papers that cite them (VII.2.1, VII.2.2, IV.1.1 with these numbers in Pannekoek's paper, which I read; VIII.9.3 in the citing literature listed below).
3. *Gaps.* The first report contains, in substance, my items 1, 3, 5–11, 14 and 17 (items 10 and 17 as its findings (b2) and (b1), since repaired in the text). Items 2, 4, 12, 13, 15 and 16 are not in it; each is a line or two.
4. *Scope of the Lean assembly.* The first report (at `848cb32`) says "ranks `(2,2)` only". At the current head there is also `no_board_rank_at_most_two_short_kernel`, and parity is proved; the text says so and I confirm it.
5. *Constants for `e ≥ 65`.* The first report verifies the caps at 24 by integer powers and calls `e ≥ 65` elementary. I give the elementary proof (Lemma 5.3(1)) so that the theorem does not rest on comparing 7,000-digit integers.
6. *Test data.* 170 pairs there, 271 here, generated differently (I add the exhaustive list of small progressions, Parker's square, the third labelling `(−1,1)` and arbitrary integral pairs); every sub-case is reached more often here (for example `0 < l < s`: 22 against 9).
7. *Pair-bound slack.* The first report quotes least slack 0.080 for the intermediate bound; my 0.354 is for the final bound (1) on pairs with `m > D+S`. Different quantities; on the same quantity we agree (above).
8. *Heard.* The first referee read the statement of Heard's theorem; I did not open the paper.
9. *§3.* The first referee read the class floor and shared-prime estimate once with lower priority; so did I, with numerical tests of the local parts.

No point of mathematical disagreement.

**Note on `squares/sector23/PART2.md`** (flagged to me during the work as unrefereed; I did not read it). The theorem itself never used Heard's paper; only the "at least five" corollary does. A three-line check of my own supports the claim that rank one on a single axis is excluded by the inequalities (1) alone: if `Λ_D` had rank one, every `2×2` Gram minor vanishes, so `⟨P_i,P_j⟩² = h_ih_j`; from `h_i < (13/12)L` and `Σh_i > 2L` the two largest diagonals have product `> (4/9)L²`; but (1) with `K_S ≤ ½ log S < L` gives `|⟨P_i,P_j⟩| < (½ + 85/576)L < (2/3)L`. The margin is 3%. Level: my own sketch, not refereed, not a review of that file.

## 8. What I could not check, and why

- **Silverman's book itself**: no copy available. Statements are quoted from memory and confirmed through citing literature; for (E2) I checked the logic of the proof and an independent source. The theorem depends on these statements being as quoted.
- **A configuration with three marks on one axis, or two marks on each axis**: none is known (the first would be a magic square of squares). The Gram step is therefore tested only through its parts.
- **A full rebuild of the Lean library**: not done; statements and axioms were read from the compiled objects.
- **Heard's working paper** and the "at least five" corollary: not read.
- **Novelty**: not assessed. This report says the proof is correct, not that the theorem is new.
- **`reviews/squares-22`, `squares-gram`, `squares-effective`, `squares/effective/PART2.md`, `PART3.md`**: the theorem does not depend on them; not reviewed.
- Monotonicity of `H(e)`, `β(e)` over all `e` rests on the written argument; the scans are decimal arithmetic.

## 9. What may be said outside the repository

**The statement I stand behind.**

> Let nine pairwise distinct squares of integers form a 3×3 magic square (three rows, three columns and both diagonals with the same sum). Write the entries as `m + iS + jD`, `i, j ∈ {−1, 0, 1}`, with `m` the centre. Then the three rational points with abscissae `m − S, m, m + S` on `y² = x³ − D²x` and the three rational points with abscissae `m − D, m, m + D` on `y² = x³ − S²x` are not both linearly dependent over **Z**: at least one of the two triples is independent in the Mordell–Weil group of its curve.

**Its inputs, completely.**

1. The Néron–Tate canonical height of an elliptic curve over **Q**: existence of the limit, parallelogram law, bilinearity of the pairing (Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., VIII.9.1 and 9.3(a)–(c)).
2. The formal group of a Weierstrass equation with integral coefficients over the ring of integers of a finite extension of **Q**_p, and the identification of the points with `v(x) < 0` with the points of the formal group, for equations that need not be minimal and extensions that may be ramified (Silverman IV.1–IV.3 and the proof of VII.2.2; stated in this generality in Pannekoek, arXiv:1211.5833, Proposition 4).
3. Reduction at a prime of good reduction is a group homomorphism whose kernel is the set of points with `v(x) < 0` (Silverman VII.2.1).
4. Unique factorisation in **Z**[i] (proved in the text).
5. Dirichlet's approximation theorem.
6. Finitely many comparisons of explicit integers and rational numbers, each checkable by hand.

Nothing else: no computer search, no sieve, no unpublished or third-party result.

**How to describe its status.** "A written proof, checked by two independent referee passes inside the project and by exact numerical tests on real configurations; the short-relation half is verified in Lean 4, the height half enters the Lean assembly as a named hypothesis. It has not been peer reviewed outside the project."

**What must not be said on the strength of this theorem.**

- That no magic square of nine distinct squares exists. The theorem does not decide existence; a square with ranks `(2,3)` or `(3,3)` is not excluded.
- That each axis has rank at least two. That is not proved here; it rests on a third-party working paper, or on `squares/sector23/PART2.md`, which is not yet refereed.
- That the theorem is "Lean-verified" or "formally verified".
- "Joint Gaussian rank at least five" without naming its extra hypothesis. "At least four when `D/S` is not a rational square" is a correct corollary of the theorem.
- That the result is new, unless a literature search supports it.

## 10. Reproduction

From this folder, with Python 3 (standard library) and PARI/GP 2.15 or later (`ellrank` is used):

```bash
python3 constants_exact.py      # about 40 s
python3 board_gram_lattice.py   # about 40 s
python3 rows_norm5.py           # 1 s
gp -q identities.gp             # 1 s
gp -q heights_coupling.gp       # about 45 s, 1.5 GB PARI stack
gp -q section3_tests.gp         # about 5 s
```

From the repository root, with the pinned toolchain and the compiled library:

```bash
lake env lean reviews/squares-theorem-second/LeanAxioms.lean
```

No process is left running.

## Levels of evidence of the claims in this report

| Claim | Level |
| --- | --- |
| The theorem | written proof, independently refereed (two passes) |
| Parity, unit-pair and group-progression exclusions, centre floor `e > 64`, crossing content | Lean-verified (standard axioms) |
| The Lean assemblies | Lean-verified modulo the named hypothesis `ShortRowHeightInput` |
| Coupling identity, height formula for doubles | written proof, refereed; checked numerically on the data of §4 |
| §3 and §5 of the source, Gaussian-rank corollary `≥ 4` | written proof, refereed (read and re-derived once here) |
| "At least five"; rank at least two on each axis | conditional on work not reviewed here |
| Existence of a magic square of nine distinct squares | open |

## Sources consulted

Read directly (pages 2–4):

- [Pannekoek, *On p-torsion of p-adic elliptic curves with additive reduction*, arXiv:1211.5833](https://arxiv.org/abs/1211.5833), §2.1: Weierstrass curves over the integers of a finite extension of **Q**_p, non-minimal ones included; formula (2), Propositions 2 and 4, citing Silverman IV.1–2, VII.2.1, VII.2.2.

Seen only through search summaries, used for the numbering of Silverman's statements and not as evidence for the mathematics:

- [Gross–Silverman, *S-integer points on elliptic curves*](https://msp.org/pjm/1995/167-2/pjm-v167-n2-p05-s.pdf); [arXiv:2402.14771](https://arxiv.org/pdf/2402.14771); [arXiv:2403.17955](https://arxiv.org/pdf/2403.17955); [arXiv:math/0212132](https://arxiv.org/html/math/0212132) (canonical-height theorem, VIII.9.3).
- [arXiv:1808.07726](https://arxiv.org/pdf/1808.07726); [arXiv:1703.07888](https://arxiv.org/pdf/1703.07888) (Silverman VII.2.2 over finite extensions; the filtration `E_1 ⊃ E_2 ⊃ …`).
