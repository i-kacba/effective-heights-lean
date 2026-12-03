# Referee report on `classical/gram-cone/PART4.md`

## Verdict

**No clear mathematical defect found.** The two main claims are correct as stated:

- the centroid bound `√h ≤ √(7q+40) + (2/3)√q` in marked rank at most two;
- `q ≥ 1/2` for every positive rational board of nine distinct cubes.

The corollary `h/q ≤ (√87 + 2/3)² < 100` therefore holds. I checked every step of the centroid bound and
all its constants by hand. I reproduced the finite part of `q ≥ 1/2` with my own code: an independent
enumeration with PARI heights, ranks by a different method from the author's, and my own implementation
of the two-prime test. Everything agrees.

**What `q ≥ 1/2` rests on.** It is **conditional on two inputs from the earlier attack**:

- the rank-one classification of positive scalene packets (Prior, refereed there, not in this
  repository);
- the existence of a scalene packet on every board (Prior).

PART4 names the first, but not prominently, and does not label the second.

**Robustness found during the review.** The enumeration range `|a|, b ≤ 511` uses the rational lower
constant −0.5216. That constant is refereed (the same-axis review lists it), but the result does not
even need it: the cruder constant 0.677 requires `|a|, b ≤ 1166`, and that larger range gives exactly
the same retained points. A weaker corollary needs **no** Prior input at all: every row and column has
diameter at least 0.2608, so `h/q < 178` in marked rank ≤ 2.

**Repairs needed.** All are wording and labelling (§7): label the two Prior inputs, and update the
README status line. The edits to PART2 and PART3 answer my earlier
points and add no new claims.

## Scope and method

**Reviewed.**
- `PART4.md` as committed in 2b46a11.
- `coupled_depths.py`, `rank_curves.gp`, `small_differences.py`.
- `git diff 25cc76d 2b46a11 -- classical/gram-cone`.

**Background.**
- [SPEC](../../classical/gram-spec/SPEC.md).
- The [same-axis referee](../sameaxis/REVIEW.md) §1 (chord formula).
- [Programme B](../../barrier/programme-b/REPORT.md) and [its review](../programme-b/REVIEW.md).
- The [prior digest](../prior-cubes-vectors/DIGEST.md) (rank-one classification).
- My earlier reports [`REVIEW-PARTS-2-3.md`](REVIEW-PARTS-2-3.md) and Part 1's [`REVIEW.md`](REVIEW.md).

**My checks** (all in this folder):

| File | What it checks |
|---|---|
| `p23_part4_small.gp` | Independent check for claim 2. Enumerates every `t = a/b` with `|a|, b ≤ 511` (318,381 values). Finds the sixth-power-free model and point by my own factorisation, heights by PARI `ellheight/2`, the triple search with PARI group law, and the ranks by root number and `L′(E,1)`. Reimplements the two-prime test on `y² = x³ + 297` (PARI finite fields, `fflog`). |
| `p23_part4_metric.gp` | Numerical check of (3) and (4), the two inequalities behind claim 1. Covers 396 points and 7,362 pairs on 20 Mordell curves, with my own Cayley-coordinate and Mahler-measure code. |
| `p23_part4_range.py` | Reruns the author's certified enumeration on the range `|a|, b ≤ 1166` that the refereed constant 0.677 requires. It uses the author's functions, so it is not independent. |

## Per-claim verdicts

| # | Claim | Verdict | Level |
|---|---|---|---|
| 1 | `√h ≤ √(7q+40) + (2/3)√q` for positive boards, nine distinct cubes, `D ≠ 0`, marked rank ≤ 2; transposed version | **Correct** | Written proof, refereed here. Inputs: the refereed exceptional-place constants (0.367 upper for rational points; 0.677 lower over ℚ(ω)). Rank ≤ 2 is used exactly once (§1) |
| 2 | `q ≥ 1/2` for every positive rational board of nine distinct cubes, at any rank | **Correct**, conditional on two Prior inputs | Finite part: computed with exact certificates, replayed independently. Lift argument: written proof, refereed here. Ranks: 2-descent with certified class groups, confirmed independently. **Prior**: rank-one classification for positive scalene packets; existence of a scalene packet |
| 2a | Every row and column has diameter ≥ 0.2608, hence `h/q < 178` in marked rank ≤ 2 | **Correct**, no Prior input | Computed with exact certificate (range-robust, §2) plus claim 1 |
| 3 | No board of marked rank ≤ 2 has `q ≤ h/100` on either axis; `h/q ≤ (√87 + 2/3)² < 100` | **Correct** | Same as claim 2. Arithmetic checked |
| 4a | (1): one mixed Heron depth for all three parallel pairings at `p ≥ 5` | **Correct** | Written proof on top of the refereed same-axis chord formula. Checked by the author on 114,300 records |
| 4b | (3): the 15 marks are within `[−0.599, +1.024]` of the six-label `ℓ¹` distances | **Correct** | Written proof; constants derived. Numerically supported (observed range `[−0.272, 0.275]`) |
| 4c | (5)/(6): the pentagonal inequality excludes both rank-two row-constant witnesses for every local allocation | **Correct** | Written proof |
| 4d | Every nonzero row-constant growing-height limit has three orthogonal rows of equal norm | **Correct** | Written proof (same argument as 4c) |
| 5 | Scripts | All three reproduce their printed output, and their key assertions can fail (§5) | — |
| 6 | Edits to PART2 and PART3 | Answer the earlier points; no new claims | — |

## 1. Claim 1, step by step

**Setting.**
- `H(T) = Π(T − Q_j) − Π(T − P_i) = sT² − s₂T + s₃` has discriminant `D`. `H` at a label is the
  product of the cube values on that line.
- I checked `L² − 4H(a)H(b) = Dg²` and `u_a u_b − D = 2sL` symbolically; `u_a − u_b = 2sg` and
  `u_a² − D = 4sH(a)` are immediate.
- Hence `f(Z_ab) = (L + g√D)/(L − g√D) = F_a/F_b`. For a cell, `L/g` is SPEC's `L_ij`, so `f` is the
  Cayley coordinate of the actual mark.
- `F_a` is finite and nonzero because `s > 0` (positive grid) and `H(a) ≠ 0`.

**(2) The label distances form an ℓ¹ pseudometric.** By the product formula,
`h_W(x) = ½ Σ n_v |log|x|_v|`, so the distances are an ℓ¹ pseudometric.

**(3) Comparison with heights.** Here `t = 4f/(f−1)²`. On `(a:b)`, the vector `(4ab, (a−b)²)` has norm:
- equal to `max(|a|,|b|)²` at odd places;
- between `|4|` times that and that at 2;
- between ½ and 4 times that at ∞ (split at `|b/a| = 1/4`).

So `−log 8 ≤ h_W(t) − 2h_W(f) ≤ log 4`. With `Ξ = Ĥ − h_W(t)/6` this gives:

| Bound | Arithmetic | Value |
|---|---|---|
| Lower | `0.367 + (log 4)/6` | 0.598 |
| Upper | `0.677 + (log 8)/6` | 1.0236 |

**Which constants are needed.** All 15 marks are **rational** points, cells on `E_D` and mixed marks on
`y² = x³ + 16Dg²`. So the upper constant 0.367 is needed only over ℚ. The lower constant 0.677 is needed
only over ℚ(ω), for `R` in (4). PART4 says "over any number field". That is supported: the same-axis
review §2 derives the closed forms at 2 and 3 for arbitrary valuations, and the archimedean bounds
`U₀ = log(3/2)/3` and `L_ℂ = log(10/3)/3` for complex `t`. Together these give `[−0.676, 0.3662]` at
every place.

**(4) Upper bound.** `h(x/y) ≤ h(x) + h(y)`.

**(4) Lower bound.** Each step checks.
- The cancellation identity `h(x/y) = h(x) + h(y) − Σ n_v[min(log⁺|x|, log⁺|y|) + min(log⁺|1/x|, log⁺|1/y|)]`
  is exact.
- The chord `X(P−T) = 2(Y+1)/X²` gives `X(P−T)³ = 4f(f−1)`. Hence `log⁺|f| ≤ 3e_v(P−T) + c_v`, with
  `c_v = log 2` at 2 and ∞. At ∞, use `|f − 1| ≥ |f|/2` for `|f| ≥ 2`, and `log⁺|f| < log 2` otherwise.
- The finite nesting `min(e(U), e(V)) ≤ e(U−V)` comes from formal subgroups of `Y² = X³ + 1`.
- At ∞, I re-derived the quadratic for `s′ = 1/X(U ± V)` from the sum and product formulas for
  `x(U+V), x(U−V)`. It is exactly as printed. The coefficient bounds 7/8, `(4 + 1/16)t₀` and `4t₀²`
  check, and `|s′| > 8t₀` is impossible. This gives the loss `(log 8)/2`.
- `T` is fixed by `[ω]`, and `R = P − [ζ]Q ≠ O` by distinct ordinates.
- `Σ n_v e_v(R) = h_W(t(R))/6 ≤ H_R + 0.677`, with `R ∈ E_D(ℚ(ω))`.

The constant is `2(0.599) + 0.677 + (2/3)log 2 + (1/2)log 8 = 3.3768 < 3.38`.

For `ζ = 1`, `H_P + H_Q − H_R = 2G`. For `ζ` nonreal, conjugation gives `⟨P,[ω]Q⟩ = ⟨P,[ω̄]Q⟩ = −G/2`,
so the difference is `−G`. Hence `J(G) = max(2G, −G)`. The side bounds `J − 4.404 ≤ H_M ≤ H_P + H_Q + 2.647`
follow from (3) applied to the mixed mark. They are not used for claim 1.

**(5) Pentagonal inequality.** The weights `(+1, +1, +1, −1, −1)` on a two-valued cut give `k(1 − k) ≤ 0`.
Each place contributes a positive combination of one-dimensional `|α − β|`, so (5) holds exactly for
the actual numbers.

**(6) Assembly.**
- Apply (4) to the column pair (`≤ d_rs + 3.38`) and to the three row pairs (`≤ d_ab + 3.38` each).
- Apply (5).
- Apply (3) to the six cells (`d_rj ≤ H_rj + 1.024`).
- The total error is `4(3.38) + 6(1.024) = 19.664 ≤ 20`.

**From (6) to the bound.**
- `ĥ(Z_ia − Z_ib) ≤ q` gives `2G ≥ H_ia + H_ib − q`. Summing over the three pairs of the row with
  maximal `A_i = A` gives `2A − 3q`.
- Hence `|G_{rj,sj}| ≤ J ≤ t − x_r − x_s` with `t = 3q + 20` and `x_i = A − A_i ≥ 0`.
- With row centroids `U_i`:
  - `v_i = (1/9)Σ_{a<b}‖Z_ia − Z_ib‖² ≤ q/3`;
  - `‖U_i‖² = A_i/3 − v_i`;
  - `|⟨U_i,U_k⟩ − (1/3)Σ_j G_{ij,kj}| ≤ √(v_i v_k)` by Cauchy–Schwarz. The cross terms vanish because
    the deviations sum to zero.
- In rank ≤ 2 the 3 × 3 centroid Gram matrix is singular, so it is not strictly diagonally dominant
  (Levy–Desplanques). For some `i`: `(A − x_i)/3 − q/3 ≤ 2t − 2x_i − x_j − x_k + 2q/3`. Hence
  `A/3 ≤ 2t + q = 7q + 40`.
- Finally `‖Z_ia − U_i‖ ≤ (1/3)(‖Z_ia − Z_ib‖ + ‖Z_ia − Z_ic‖) ≤ 2√q/3` and `‖U_i‖ ≤ √(A/3)`.

**Where the constants come from.**
- 7 and 40 come from `2t + q` with `t = 3q + 20`.
- The 3 in `3q` counts the three row pairs.
- 20 rounds 19.664.
- 2/3 is the centroid distance.

**Where "rank at most two" is used.** Only in the singularity of the centroid Gram matrix. Everything
before it holds at every rank.

**Normalisation.** `ĥ ≈ h(x)/2`, which is PARI's `ellheight/2`. My script prints `ellheight/2 = 0.25376`
against `h(x(2⁶P))/(2·4⁶) = 0.25396` on `y² = x³ + 297`. Canonical heights are invariant under the
scaling isomorphisms between models. Claim 1 uses only cell heights on `E_D` and the label distances;
heights on the mixed twists never enter. With this normalisation my numerical check of (3) and (4)
holds with wide margins:

| Inequality | Observed | Claimed |
|---|---|---|
| (3), `h(f)/3 − ĥ` | `[−0.272, 0.275]` | `[−0.599, 1.024]` |
| (4) lower, `d − J` | ≥ −0.130 | ≥ −3.38 |
| (4) upper, `d − ĥ(P) − ĥ(Q)` | ≤ 0.549 | ≤ 2.048 |

**Consequences.**
- *`q ≤ h/100` forces `h < 50`.* From `(14/15)√h ≤ √(7h/100 + 40)` we get `(196/225 − 7/100)h ≤ 40`,
  so `h ≤ 49.93`.
- *Unbounded rank-two sequences.* `liminf q/h ≥ (√7 + 2/3)⁻² = 0.0911`.
- *Root scale.* The analytic root-scale cap `2 log Z < 1217` (for `h < 50`) uses the Prior
  reconstruction, which PART4 labels.

## 2. Claim 2: `q ≥ 1/2` at any rank

**Reduction to a triple.**
- If `q < 1/2`, every row gives `O, U, V` with `U, V, U−V ≠ O`, all of height < 1/2.
- At least one of them is nontorsion. Three distinct positive-abscissa marks are not in one torsion
  coset; this was proved in Part 2 and refereed in my earlier report.
- `t = x³/k` determines the curve class: `k ≡ t²/(t+1)³ ≡ a²b(a+b)³` modulo sixth powers. Hence
  `(a(a+b), a(a+b)²)` lies on `y² = x³ + a²b(a+b)³`, as printed.
- `h_W(t) < 6(1/2 + c)` bounds `max(|a|, b)`.

**Range of the enumeration.** With the rational constant `c = 0.5216` the bound is 511. That constant is
the SPEC diagonal interval, Prior and listed as refereed in the same-axis review. The cruder `c = 0.677`
needs 1166. Rerunning the author's certified filter on the larger range gives the **identical** 543
models and 1,149 retained points (`p23_part4_range.out`). The finite result is therefore insensitive to
which of the two constants is used.

**Independent replay** (`p23_part4_small.out`, PARI heights, numerical):

| Item | Result |
|---|---|
| Curves with a triple | The same ten: −343, 8, 9, 36, 80, 100, 108, 297, 784, 1225 |
| Least diameters | Each lies inside the author's bracket. −343: 0.2634, in [0.2608, 0.2655]. 297: 0.4665, in [0.4630, 0.4676] |
| Ordered offset types on 297 | 12 |
| Observed `ĥ − h_W(t)/6` over all 318,381 points | `[−0.467, 0.327]` |
| Closest height to 1/2 | 5.9·10⁻⁵ away, which PARI's precision settles |

Curve 36's least diameter is 0.4999…, just below the cut. That is irrelevant, because the curve has
rank one.

**Ranks.**
- *Author.* `ellrank` gives lower = upper = 1 on nine curves and 2 on 297, with all descent class
  groups certified by `bnfcertify`, so GRH is not assumed. Replayed.
- *Independent method.* For the nine curves the root number is −1 and `L′(E,1)` lies in `[1.24, 6.38]`,
  clearly nonzero. So the analytic rank is 1, and the rank is 1 by Gross–Zagier–Kolyvagin.
- *Curve 297.* Root number +1, analytic rank 2, consistent with the two descent points. Its rank is not
  needed: the two-prime test excludes it regardless.

**The imported statement.** It is from the earlier attack, digest "Uniform rank-one exclusion": *for
primitive `(a, b, c)` with `abcD ≠ 0`, nontorsion marks and pairwise distinct abscissae, the span of the
three marks modulo torsion has rank one iff the line is a permutation of `±(1, −2, −3)`.*
- **Level:** Prior, refereed in the earlier attack after an exact replacement of its height filter.
  README lists it as "Prior (refereed there)". Its Lean port is a classification modulo named
  hypotheses. It is **not refereed in this repository.**
- **Second Prior input.** Applying it needs one scalene packet. "At least five of six packets are
  scalene" is a Prior input of the earlier attack; one would suffice. Positive lines are never
  `±(1, −2, −3)`. Marks are nontorsion by the elementary argument of the Part 1 review.
- Together these force ambient rank ≥ 2, which excludes the nine rank-one curves.

**Two-prime test on `y² = x³ + 297`.** The argument is correct.
- At `p = 5, 23` (both `≡ 2 mod 3`, 297 a nonsquare), `f = (y + √297)/(y − √297)` maps `E(F_p)`
  bijectively onto the norm-one group of order `p + 1`. This is a bijection, **not** a homomorphism. The
  test uses only:
  - the exact six-label identity, which makes the column offsets of `log f` common to all rows;
  - transversal product one, `x₁ + x₂ + x₃ + a + b = 0` for any row order.

  Both are exact identities in ℚ(√33), so they reduce modulo the inert prime.
- **Residue-disc injectivity.** `d log f = −6√297·(dx/2y)/x`. Both components of
  `P ↦ (f(P+U)/f(P), f(P+V)/f(P))` degenerate only if `x(P̄) = x(P̄+Ū) = x(P̄+V̄)`. That is impossible for
  three distinct reduced points, since fibres of `x` have size ≤ 2. `x ≡ 0` is impossible because 297 is
  a nonsquare. So two rows with the same type and the same reduced start coincide, contradicting distinct
  cells in the first column.
- **My implementation.**

  | Rule | At 5 | At 23 | Common |
  |---|---:|---:|---:|
  | With the residue-disc rule | 24 | 0 | **0** |
  | Rows allowed to repeat | 24 | 24 | 12 |

  These are exactly the author's numbers. With the rule, `p = 23` alone already admits no triple. The
  exclusion of 297 does rest on the lift argument, which I checked.

## 3. Claim 3: the corollary

- **Arithmetic.** `(√87 + 2/3)² = 99.881 < 100`, and `√87 = 9.3274 < 28/3`. It is correct.
- **Logic.** `q ≥ 1/2` and claim 1 give `h/q ≤ (√(7 + 40/q) + 2/3)² ≤ (√87 + 2/3)²`.
- **Conditions.**
  - Positive board, nine distinct cubes, `D ≠ 0`, marked rank ≤ 2: all stated.
  - The two Prior inputs of §2. The README status says "uses one result of the earlier attack"; it uses
    two.
  - The refereed exceptional-place constants.

Nothing else is hidden. The weaker `h/q < 178` (claim 2a) needs neither Prior input.

## 4. Supporting statements

- **(1) Mixed depth.** Proved. In the referee's notation the excess is `(c + 3h − 3a)⁺` with
  `c = v(Y − Y′)`, `a = min v(X) + 2h`. Substituting `w = 2c`, `u = 3v(X)`, `e = h` gives exactly
  `6B_p = (3w − 6min(u,u′) − 18e)⁺`.
  - `t(M_ab) = t(P)t(Q)/(Y − Y′)²` follows from `Y − Y′ = 2T(B−A)/√D`.
  - The three cases are right:
    - unequal depths: the deeper pole dominates;
    - equal poles: `w ≥ u`;
    - unequal nonnegative `u`: `(Y−Y′)(Y+Y′) = t(P) − t(Q)` gives `w ≤ 2min`.
  - The author's script asserts the identity on 114,300 edge-place records.
- **The 1.024 comparison.** Proved (§1).
- **Pentagonal exclusion and orthogonal rows.** Proved.
  - In a growing-height limit with constant free rows, `q/h → 0`. Inequality (6) then forces `x_i/h → 0`
    and `|G_{rj,sj}|/h → 0`: equal row norms, orthogonal rows.
  - Both rank-two witnesses (row norms `1,1,2` and `0,1,1`) fail, whatever the local data. A nonzero
    limit has rank three.
  - The homogeneous ℓ¹ realisation of the identity rows checks: column labels `(1,−1,0)/2` and their
    shifts, norm 1, mutual distance 2, equality in (5).
- **The Latin-square remark.** It checks as a statement about the metric inequalities only, as PART4
  says.
- **Gap readings, §4.** I re-derived the key identities:
  - `t₁t₂/(Y₁−Y₂)² = 4AC/δ²`, using `AE − BC = −gδ`;
  - `t(M_g) = (g⁴/16D)Π t_j*`.

  The case analysis for (7) reads correctly, but I did not replay it beyond the author's asserted checks.
  The local counterexample is checked only through the script's synthetic boards.

## 5. Scripts: could they fail?

**Reruns.** All three exit 0 with the printed output.

| Script | Time | Output |
|---|---|---|
| `rank_curves.gp` | < 1 s | Ranks as stated |
| `small_differences.py` | about 1 s | 543 models; the ten curves; least diameter in [0.2608, 0.2655] on −343; 12 types; 24 at 5, 0 at 23; 12 without the rule |
| `coupled_depths.py` | about 20 s | 114,300 cell and gap records; 16,992 and 16,852 positive; 13,620 pentagons; 908 axial pairs; 227 of 227 certified four-mark boxes |

**Could they fail?**
- `rank_curves.gp` raises an error unless both rank bounds equal the targets and every class group is
  certified.
- `small_differences.py` **asserts** the exact set of ten curves and the empty intersection. The counts
  12, 24 and 12 are printed, not asserted.
- `coupled_depths.py` **asserts**:
  - the label identities and the product formula for `t(M_g)`;
  - identities (1) and (7) at every tested place;
  - every pentagon (float tolerance 1e-8);
  - (4) on all 908 rational axial pairs;
  - the atanh enclosure of log 2.

  The Schur-box counts are printed only, so a regression there would show only in the numbers. Those
  boxes are diagnostics on rank-nine controls, as PART4 says.

## 6. Edits to PART2 and PART3

The diff `25cc76d..2b46a11` does what my earlier report asked.

- **PART2 §1 item 4 and §5.** `0.484` is replaced by `0.677` in all three places.
- **PART2 §4.** It now restates its hypotheses: positive grid, nine distinct cubes, `D ≠ 0`, marked rank
  two.
- **PART3 §3.** The notation clash is fixed (`s_scale`, `S_scale`).
- **README.** The orchestrator has applied the safe statements.

The diff introduces no new claims. Two leftovers:
- PART2 §1 item 4 is still headed "(prior, refereed)". The constant now used is refereed here.
- `REPORT.md` §2 still mentions 0.484 as the earlier attack's refined bound. That is harmless.

## 7. Findings by class

**(a) Clear defects.** None.

**(b) Must be reworded.**

1. **PART4, first paragraph.** "Section 6 excludes q < 1/2 … using a finite exact difference
   enumeration, two-descent on ten explicit curves and a two-prime test" omits the earlier attack's
   rank-one theorem. Add it there.
2. **PART4 §6.** Label "At least five packet triples on a positive board of nine distinct cubes are
   scalene" as **Prior** (earlier attack). Only one scalene packet is needed.
3. **PART4 §6, range.** Give the source of "the rational lower correction −.522": the SPEC diagonal
   interval, Prior and rechecked in the same-axis review.
4. **README, PART4 row.**
   - Status: replace "uses one result of the earlier attack; not yet refereed" with "Refereed (no clear
     defect); conditional on two inputs of the earlier attack: the rank-one classification for positive
     scalene packets, and the existence of a scalene packet".
   - "Every non-zero row-constant Gram limit" should read "every nonzero row-constant growing-height
     limit".
5. **PART2 §1 item 4.** Change "(prior, refereed)" to "(refereed here)".

**(c) Weak concerns.**
- Claim 1 is a **ratio** bound, not a height bound. `q` can be large, so no cap on `h` follows; PART4
  says so.
- The exclusion of 297 depends on the residue-disc argument, since 12 triples survive without it. The
  argument is sound, but it is the one non-mechanical step of the finite proof.

**(d) Optional.**
- Advertise the Prior-free corollary: every row and column has diameter ≥ 0.2608, so `h/q < 178` in
  marked rank ≤ 2.
- State in §6 that the enumeration is insensitive to the constant (range 1166 under 0.677 gives the
  same retained set).
- The rank of 297 is irrelevant to the argument. Saying so would shorten §6.
- My numerical margins for (3) and (4) are wide (§1). Sharper constants are possible but not needed.

## 8. Statements safe to put in the README

1. **Centroid bound.** For a positive additive rational board of nine distinct cubes with `D ≠ 0` and
   marked rank at most two, `√h ≤ √(7q+40) + (2/3)√q`, where `h` is the largest canonical height of a
   cell mark and `q` the largest canonical height of a difference within a row. The same holds with
   columns. Rank ≤ 2 enters only through the singularity of the three row-centroid Gram matrix.
   *Level:* written proof, refereed. Inputs: the refereed exceptional-place constants.
2. **Small differences, without Prior inputs.** On any rational Mordell curve, three distinct rational
   points not all in one torsion coset with all pairwise differences of height below 1/2 exist only on
   the ten curves `y² = x³ + B₀`, `B₀ ∈ {−343, 8, 9, 36, 80, 100, 108, 297, 784, 1225}`. The least such
   diameter is in `[0.2608, 0.2655]`, on `B₀ = −343`. Hence every row and column of a positive board has
   diameter at least 0.2608, and in marked rank ≤ 2, `h/q < 178`.
   *Level:* computed with exact certificate; the same retained set under the cruder constant 0.677.
   Replayed independently.
3. **`q ≥ 1/2` at every rank.** Every positive rational board of nine distinct cubes has `q ≥ 1/2` on
   both axes. Nine of the ten curves have rank one: 2-descent with certified class groups, and
   independently the root number with `L′(E,1)` and Gross–Zagier–Kolyvagin. A two-prime test with a
   residue-disc lift argument excludes `y² = x³ + 297`.
   *Level:* computed with exact certificates plus a written lift argument, refereed. **Conditional on
   two Prior inputs** of the earlier attack, refereed there: the rank-one classification for positive
   scalene packets, and the existence of a scalene packet.
4. **The corollary.** Hence no such board of marked rank at most two has `q ≤ h/100` on either axis;
   indeed `h/q ≤ (√87 + 2/3)² < 100`. *Level:* as for 3.
5. **Supporting results.** *Level:* written proofs, refereed.
   - At every `p ≥ 5` the mixed Heron depth of two columns equals, for each row, the common part of the
     two cell depths plus one third of their preferred-phase excess. This rests on the refereed
     same-axis chord formula.
   - All nine cell heights and six mixed heights lie within `[−0.599, +1.024]` of distances in one
     six-label `ℓ¹` metric.
   - Its pentagonal inequality excludes both rank-two row-constant witnesses of the leading-order model
     for every allocation of local data.
   - Every nonzero row-constant growing-height limit has three orthogonal rows of equal norm.

## 9. Reproduction

From the repository root, with a PARI/GP binary as `gp` (2.17.4 used here), one command at a time:

~~~sh
nice -n 19 gp -fq reviews/gram-cone/p23_part4_small.gp < /dev/null
nice -n 19 gp -fq reviews/gram-cone/p23_part4_metric.gp < /dev/null
nice -n 19 python3 -B reviews/gram-cone/p23_part4_range.py
nice -n 19 gp -fq classical/gram-cone/rank_curves.gp < /dev/null
nice -n 19 python3 -B classical/gram-cone/small_differences.py
nice -n 19 python3 -B classical/gram-cone/coupled_depths.py
~~~

Outputs of my checks are in the matching `p23_part4_*.out` files. The first command takes about 75 s; the
others take under 30 s.

## 10. Not checked

- **The Prior inputs themselves.** The rank-one classification and the scalene-packet count. The
  diagonal interval −0.5216 is refereed in the same-axis review, and the result does not depend on it
  (§2).
- **§4 beyond the identities.** The case analysis of (7), the "missing third row" counterexample and the
  opposite-parity examples, checked only through the author's synthetic boards.
- **§5 Schur boxes.** These are diagnostics on rank-nine controls.
- **§7.** The proposed `GramHypotheses` field. It is uncompiled, and PART4 says so.
