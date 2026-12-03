# Referee report, part 2: the numerical large-class cutoff

Report under review: [`classical/rank2-effective/PART2.md`](../../classical/rank2-effective/PART2.md),
with `part2_bounds.py`, `gram_probe.py` and `gram_probe.gp`. Part 1 of this review:
[`REVIEW.md`](REVIEW.md).

**Outcome.**

- **Main claim: correct as stated, conditional on one prior theorem.** The claim is: every
  primitive positive semi-magic square of nine distinct cubes of marked Heron rank two with
  `log|d| ≥ (log Z)/10` satisfies `log Z < 10^95` and `log|d| < 10^94`.
  - The prior theorem is the earlier attack's free-scalar-action theorem, which was refereed only
    inside that attack. PART2 uses it within its stated scope.
  - The reduction is sound. Bilu–Strambi–Surroca Theorem 1.3 is applied within its hypotheses.
    Singular and branch points of the plane models are handled correctly, outside that theorem.
    Turning the discriminant bound into a bound on `|d|` accounts for the exponents and for the
    primes 2 and 3.
  - Every uniform input is proved at the level of a written argument. The terse steps are listed
    in §2; none affects the numbers.
  - My independent recomputation gives `log|d| < 10^89.6` and `log Z < 10^90.6`, so the stated
    ceilings hold with room. With the actual surface-degree bound instead of `D_* = 10^11` the same
    chain gives `log Z < 10^84.2`.
- **Small-class conjecture (§4 of PART2): well posed, but stronger than needed.** It asserts a
  linear spectral gap for grids of every rank, and nothing supports that at rank three. I recommend
  restating it as a rank-two implication.
- **The numerical probe** reproduces exactly, and its height normalisation is right. It is not
  evidence for the conjecture: every control has `2L ≤ 3.08`, below the proven error budget
  `10.932`, and the controls are algebraic, not rational squares.

## 1. The reduction, step by step

| Step | Status |
|---|---|
| L < 1440, or the exceptional classes `d = 4, −27` (`L ≤ 10 log 27`) | trivial, correct |
| Isolated points: `log Z < 2.679·10²⁵` | Part 1 of this review: correct |
| Non-isolated points lie on a component `C` of `V ∩ (A+ζ)`, `A` saturated with Plücker coordinates below 4320, `ζ ∈ E[6]⁹` | correct (Part 1 review, §3a) |
| `C` is a component of a single proper packet-hyperplane section of `A+ζ`, so `deg C ≤ deg A < 10^11` | correct; the properness needs one sentence (repair R1) |
| `C̃ → C̃/H_C` is finite étale on the **smooth projective** normalisation | prior theorem, in scope (§1.1) |
| Galois conjugates of a physical point over `F_C` are scalar translates; if a scalar is outside `H_C`, the point lies on `C ∩ ηC`, which bounds its height directly; otherwise the quotient readings `(x, y)` lie in `F_C` | correct |
| At a non-exceptional `x`, the plane point is smooth, so there is a unique `F_C`-rational point of the quotient normalisation | correct |
| BSS Thm 1.3 gives `∂_{F_C(P̃)/F_C} ≤ W` | correct application (§1.2) |
| `Q(μ₆, d^{1/6}) ⊆ F_C(P̃)`, and `log|d| ≤ 6 log rd(Q(μ₆, d^{1/6})) ≤ 6(log rd F_C + W)` | correct (§1.3) |
| `L ≤ 10 log|d|` | the sector hypothesis; no fixed-class height result is used |

### 1.1 The free-action statement and its scope

The prior note "Rank-two Heron directions and free scalar quotients" (read only) states:

- **Hypothesis.** `C` is the smooth normalisation of an irreducible matching curve that contains
  the normalised tuple of a rational physical grid and lies on an integer rank-two surface
  translate.
- **Conclusion.** Every nonidentity element of the full scalar stabiliser `H_C` "acts without fixed
  branches", and `g(C/H_C) ≥ 2`.

"Branches" are the points of the smooth normalisation, so the conclusion is freeness on the
projective model. The note:

- excludes fixed branches by a local analysis covering pole, flex and order-two patterns;
- excludes all-origin branches globally, by a count modulo six of the Heron contacts;
- then applies Riemann–Hurwitz.

So `C̃ → C̃/H_C` is finite étale, which is what BSS needs.

The curves in PART2 satisfy the hypothesis. They are components through a physical point of the
minimal torsion coset, which is a torsion translate of a saturated plane. They span that plane
because their abelian span is exactly two (Part 1 review, §3b).

Evidence level: written, with an independent audit inside the earlier attack and Lean-checked
pieces there. I did not re-referee the local branch analysis. The prior-cubes review of this attack
did not re-derive it either, and I found no separate private review of it.

### 1.2 The Chevalley–Weil theorem cited

Bilu–Strambi–Surroca, *Quantitative Chevalley–Weil theorem for curves*, arXiv 0908.1233v4,
Theorem 1.3. I checked it at the source; I did not check the journal version.

- **Setup.** `K` is a number field and `C` an absolutely irreducible smooth projective curve over
  `K`. `x ∈ K(C)` is non-constant. `φ: C̃ → C` is a covering by a smooth irreducible projective
  curve, with `C̃` and `φ` defined over `K`. `K(C) = K(x, y)` with `f(x, y) = 0` and `f`
  `K`-irreducible; `K(C̃) = K(x, ỹ)` with `f̃` irreducible. The bidegrees are `(m, n)` and
  `(m̃, ñ)`.
- **Singular models are allowed.** Remark 1.2: "we do not assume these models non-singular." The
  smooth projective curves are the abstract ones; the plane equations serve only to measure
  degrees and heights.
- **Conclusion.** If `φ` is unramified, then for every `P ∈ C(K̄)` and every `P̃` above it,
  `∂_{K(P̃)/K(P)} ≤ 400(Ω+Ω̃) + 2Υ + 6mñ²`, where `∂_{L/K} = log N_{K/Q} D_{L/K} / [L:Q]`.
- **What the bound depends on.** Only the bidegrees and projective heights of `f` and `f̃`. It
  does not depend on `P`, bad primes or a smooth plane model.
- **PART2's formulas** for `Ω, Ω̃, Υ, W` match the theorem.

"The proof covers singular points of the plane models" is justified by PART2's exception route,
not by BSS. The issue at a singular plane point is that the quotient point need not be
`F_C`-rational; BSS itself would apply but would bound only `∂` over the unknown `K(P)`.

- PART2 makes such `x`-values roots of `f_n(X)·Res_Y(f, ∂f/∂Y)`. This polynomial is nonzero
  because `f` is irreducible and separable in `Y`.
- It bounds their heights from `h_p(f)`.
- It then bounds the physical point directly, by Bézout of `C` with the slice `L₁ = u L₀`, where
  `u³ = x`.

This is correct. It needs no smooth lift and covers poles in `Y` and multiple branches alike.

### 1.3 From the discriminant bound to `|d|`

PART2 does not go through a set of primes. It bounds a root discriminant directly:

1. The lift field `F_C(P̃)` contains the physical mark coordinates. A normalised mark with nonzero
   `x, y` gives `δ = (y_raw x)/(x_raw y)` with `δ⁶ = D = d s⁶`, so `δ/s` is a sixth root of `d`.
   The field also contains `μ₆` because `F_C ⊇ Q(E[6])`.
2. Root discriminants do not decrease in extensions, and `∂` is additive in towers. Hence
   `log rd(Q(μ₆, d^{1/6})) ≤ log rd F_C + W`.
3. The prior radical-different inequality is kernel-checked in the earlier attack. For Galois `L`
   containing a sixth root of `d`, it gives `W(d)^{[L:Q]} | disc(L)⁶` with
   `v_p(W(d)) = 6 − gcd(6, v_p(d)) ≥ v_p(d)`. This holds for every digit `1, …, 5` and **includes
   2 and 3**.
   - I re-derived it independently: `e_p ≥ 6/gcd(6, v_p(d))` and the different exponent is at
     least `e_p − 1`, so `(1 − 1/e_p) log p ≥ (v_p(d)/6) log p`, wild primes included.
   - So `log|d| ≤ 6 log rd`, with exponents accounted for. It is applied to the Galois splitting
     field, as required.
4. The set of possibly ramified primes, `{2,3} ∪ {p ≤ exp(10^94)}`, is a corollary and is not
   needed.

## 2. The uniform inputs: proved or sketched

The orchestrator's brief mentions "degree below 10^20 and Chow height below 10^26". Those numbers
are from Part 1's scale. PART2 proves sharper ones: `deg C < D_* = 10^11` and
`h₂(C) < H_* = 10^16`, from one proper packet-hyperplane section of `A+ζ`. Its Segre degree is
`648·4320² < 1.21·10^10`, and the hyperplane has coefficients `1, 1, 1, 16`.

| Input | Verdict |
|---|---|
| `deg C < 10^11`, `h₂(C) < 10^16` | **Proved.** Repair R1 for properness. The torsion height (6 per factor) is prior, but Viada's published Proposition 2.1 gives 8.29 on the short model directly, and the chain is unchanged in order (my script uses 11). |
| Field of definition and `F_C = F₀(Q₀)` | **Proved.** The orbit bound gives degree at most `D_*` over `F₀`. An anchor point `Q₀` avoids the at most `D_*³` points on distinct conjugates, so `[F_C:Q] < 288 D_*²`. PART2 does **not** descend to a compositum of sample fields; the coefficient heights are absolute, so none is needed. |
| `log rd F_C < 10^74` | **Proved.** I re-derived the primitive element by a grid argument, `log a ≤ m h(α)`, and the Vandermonde estimate `log rd ≤ (m−1) log 2 + 2(m−1)(m+1) h(α)`. Nit R2: `h(α)` omits `Σ log|c_i|` (≤ 115 per generator); there is a factor 5 of slack. |
| Plane models with `m, m̃ ≤ D_*`, `n, ñ ≤ 3D_*` | **Proved.** `x = u³` is scalar-invariant with pole degree ≤ `3 deg C`. `ỹ` is a small integer combination of the affine coordinates. `y` comes from invariant monomials of length ≤ `|H_C|`: the Davenport constant of a cyclic group gives the length bound, and the orbit-norm and Reynolds argument shows these monomials generate the invariant field. Pole degrees divide by `|H_C|` downstairs. |
| Interpolation from more than `16 D_*²` points on slices | **Proved** (an existence argument). There are `16D_*² + 1` samples with distinct `x = t³` and `t < 10^34`. Any second polynomial in the bidegree box shares more than `(m+n)²` zeros with `f`, so it is a multiple of `f`. Cofactors of an `(N−1)`-row submatrix give `h_p(f) ≤ Σ` row heights `+ log N!`. |
| Branch, singular and read-out exceptions | **Proved.** Points on `C ∩ ηC` have `h₂ < 10^28`. Roots of `f_n·disc` give `h₂ < 10^85`, from the resultant degree `2n` in the coefficients of `f`. The combinatorial cost per factor is asserted rather than derived (nit R3), with ample slack. The read-outs are defined at physical points because `L₀ ≠ 0`. |
| Exclusion of directions supported on at most four marks | **Proved, but unused.** Supports of at most three, and the 117 non-rectangle four-supports, are forests, so their fibres are finite. The nine rectangles carry the prior exact-span-four frozen cross. I confirmed the count `22,541,291,853,564` by an independent Möbius count, checked by brute force for small boxes. The bound uses uniform estimates for all directions, so this exclusion does not affect it. |

The offset menus are correct (2,568; 835,434; 6,559; 841,992 by inclusion–exclusion), as is the
entry count `< 10^76.31 < 10^77`. Only `F₀ ⊇` all offsets enters the bound.

## 3. Arithmetic

- `part2_bounds.py` runs and every assertion passes. It reports `W = 7.2000…·10^91`.
- I recomputed the chain independently from the inequalities in [`part2_check.py`](part2_check.py),
  output in [`part2_check.out`](part2_check.out). I used a generous torsion constant (11) and
  explicit logarithms of the coefficients.

| Quantity | PART2 ceiling | Recomputed, `D = 10^11` | Recomputed, `D = 648·4320²` |
|---|---|---|---|
| `h₂(C)` | `10^16` | `10^15.16`* | `10^15.16` |
| sample `h₂` | `10^18` | `10^17.23` | `10^16.34` |
| `log rd F_C` | `10^74` | `10^70.7` | `10^66.2` |
| `h_p(f)` | `10^55` | `10^52.0` | `10^48.3` |
| `W` | `10^93` | `10^88.8` | `10^82.4` |
| `log|d|` | `10^94` | `10^89.6` | `10^83.2` |
| `log Z` | `10^95` | `10^90.6` | `10^84.2` |
| exceptional `log Z` | `10^86` | `10^78.3` | `10^72.8` |

\*Uses the published torsion constant 11 in place of the prior 6 and the actual
`deg A ≤ 1.21·10^10` in (7); the curve-degree bound elsewhere is `D`.

**What dominates.** `400(Ω+Ω̃)` is the whole of `W` (share 1.000000), and `log rd F_C` is about
`10⁻¹⁸ W`. In turn `Ω ≈ m n² h_p(f)` with `h_p(f) ≈ (#columns)·(row height) ≈ 3D²·3D·6S` and
`S ≈ D·M·(log t + 5)`. So `log|d| ≈ c·D⁷` with `D` the curve-degree bound, which itself scales like
`(432/ε)²`. The dominant input is the uniform coefficient height of the interpolated plane models,
multiplied by the cubic degree factors in BSS.

## 4. The small-class conjecture and the probe

**Well posed: yes.** It is a universal statement about rational positive primitive grids with
`log|d| < L/10`, about the true real Néron–Tate Gram matrix. If no such grids exist it is vacuous.

- The deduction "rank two forces `2L ≤ b/a`" is immediate.
- The leading-matrix version uses `‖C − H‖₂ < 10.932`, which is refereed
  (`reviews/sameaxis/REVIEW.md`).
- The benchmark threshold `a ≥ 10.932/27.6 = 0.39609` is right.

**Stronger than needed.** The statement asserts `λ₃(C) ≥ a·2L − b` for grids of **every** rank,
not only that rank two is impossible.

- For a rank-three grid with lattice basis `G₁, G₂, G₃`, coefficient matrix `U` and shortest
  vector of height `μ`: `λ₃(C) ≤ ‖U‖²_op · μ`.
- In the small-class range Voutier–Yabuta give only `μ > ℓ/36 − 0.27`.
- So a rank-three grid with a short third generator and bounded coefficients would have
  `λ₃ = O(1)` while `L → ∞`. Nothing known excludes this.

The conjecture therefore claims more than the rank-two exclusion it is used for, without support.
Recommended restatement: "positive primitive rational grids of marked rank two with
`log|d| < L/10` satisfy `2L ≤ B`", or the leading-profile form "`λ₃(H) ≥ a·2L − b₀` on all
admissible rank-two profiles".

**The derived constraints in §4 are correct as algebra.**

- Gershgorin on a transversal plus Cauchy interlacing gives
  `λ₃ ≥ K + max_T(2 min X − Σ_T X) − 5.0256`, with `5.0256 = 0.5216 + 2·2.252`, the refereed
  error constants. The leading off-diagonal bound `|H_ij| ≤ X_k` is imported from the cone
  patterns.
- Summing over the six transversals gives `ΣX ≥ 3K − 15.0768`.
- If every `X_i ≤ K/20`, then `0.9K − 5.0256`.
- The `K_fg` bound follows from Part 1's (3) with `μ ≥ K_fg − 0.354`.
- `log s > (119/60)L − ρ`, and the `log s` decomposition checks out.

**The probe.** I reran it: 1,747,698 arrays, 96 with `|D|` a sixth power, ratio
`λ₃/(2L) ∈ [0.37798, 0.90012]`, matching PART2.

- PARI's number-field `ellheight` is `[K:Q]` times its rational value (checked on `y² = x³ − 2`,
  `P = (3, 5)`). So the script's division by 6 for cubic fields and by 2 over `Q` is the correct
  `ĥ_O` normalisation.
- It is **not relevant evidence**, for three reasons:
  1. All cube values are at most 102, so `2L ≤ 2·log(102)/3 ≈ 3.08`. This is below the proven
     remainder `10.932`, the regime where no slope `a` can be read off.
  2. The controls have real irrational cube roots. Their marks lie over different cubic fields,
     not as rational points on one twist, so the rank notion of the conjecture does not apply.
  3. Ratios at bounded height carry no information about uniform asymptotic constants.
- PART2 itself says the probe is neither a test on a rational square nor a proof. Its README label
  should be "numerical illustration, not evidence".

## 5. Findings

**(a) Clear defects.** None.

**(b) Repairs.**

- **R1.** State why some packet hyperplane is proper on `A+ζ`. On the Cayley chart the packet
  hyperplanes cut out the torus `U`, and its étale preimage away from `O` is irreducible, equal to
  `V°`. So `A+ζ` inside every packet hyperplane would force `A+ζ ⊂ V`, which the no-abelian-translate
  result excludes. This is the same sentence as repair G1 in Part 1.
- **R2.** Add `Σ log|c_i|` to `h(α)`.
- **R3.** Write out the resultant's combinatorial term.
- **R4.** Optionally replace the prior torsion height by Viada's Proposition 2.1.

None changes a ceiling.

**(c) Weak concerns.**

- The theorem rests on the prior free-action theorem, refereed only in the earlier attack; its
  local branch analysis was not re-checked by this attack.
- The arXiv version of BSS was checked; the journal version was not.
- The constants rely on Viada's statements of Zhang's inequality and Philippon's Bézout constant
  (see the weak concern in Part 1 of this review).

**(d) Optional.**

- Using the actual degree bound `1.21·10^10` instead of `10^11` gives `log Z < 10^84.2`.
- The `1/ε` dependence is roughly `ε^{−14}`.
- The cutoff is far above the search benchmark `27.6` and closes nothing numerically; PART2 says so.

## 6. Verdicts

| Claim | Verdict |
|---|---|
| Large-class rank-two cutoff `log Z < 10^95`, `log|d| < 10^94` | **Correct as stated**, conditional on the prior free-action theorem; repairs R1–R4 are wording |
| Reduction (étale cover, Chevalley–Weil, discriminant to `|d|` to `Z`) | **Correct** |
| Uniform inputs without enumeration | **Proved** (terse steps R1–R3); the support-≤4 exclusion is proved and unused |
| Arithmetic | **Correct**, conservative: the stated `log|d| < 10^94` versus a recomputed `10^89.6` |
| Small-class third-eigenvalue conjecture | **Well posed; unproven; stronger than needed.** Restate as a rank-two implication |
| Numerical probe | **Reproduced; not evidence** for the conjecture |

## 7. Statement safe for the README

> **Rank 2, large class: numerical cutoff.** Status: written here; refereed and correct,
> conditional on one prior theorem.
>
> Let `Z` be the largest root and `d` the signed sixth-power-free Heron class of a primitive
> positive 3×3 semi-magic square of nine distinct cubes whose nine marks generate a group of rank
> exactly two. If `log|d| ≥ (log Z)/10`, then `log Z < 10^95` and `log|d| < 10^94`.
>
> Proof outline:
> - Isolated points satisfy `log Z < 2.679·10²⁵` (Part 1).
> - All other points lie on finitely many explicitly indexed matching curves, of degree below
>   `10^11` and height below `10^16`.
> - On each curve the scalar quotient is a finite étale cover of smooth projective curves.
>   Bilu–Strambi–Surroca's quantitative Chevalley–Weil theorem, applied to uniformly bounded plane
>   models, bounds the root discriminant of the twist field, hence `|d|`, hence `Z`. No
>   fixed-class height bound is used.
>
> Dependencies:
> - **Prior, refereed only in the earlier attack:** the free scalar action on the smooth
>   normalisation of every physical rank-two matching curve.
> - **Classical/geometry, under review; also prior:** no elliptic or abelian-surface translates
>   through physical points.
> - **Prior, kernel-checked there and re-derived here:** the radical-discriminant inequality
>   `log|d| ≤ 6 log rd`.
> - **Prior, recomputed here:** the nine-mark model.
> - **Published:** Bilu–Strambi–Surroca Thm 1.3, Viada's statements of Philippon's Bézout and
>   Zhang's inequality, Voutier–Yabuta.
>
> The bound is effective but far beyond the search range. Small classes (`log|d| < (log Z)/10`)
> remain open. The third-eigenvalue conjecture of PART2 §4 is an unproven target; its probe on 96
> low-height algebraic controls is an illustration, not evidence.

## 8. Reproduction

From this folder (Python 3 standard library; PARI/GP 2.17):

```sh
nice -n 19 python3 -B ../../classical/rank2-effective/part2_bounds.py       # the author's checks
nice -n 19 python3 -B part2_check.py                                        # independent chain, counts; see part2_check.out
nice -n 19 python3 -B ../../classical/rank2-effective/gram_probe.py > probe.tmp.gp
nice -n 19 gp -fq -s 256M probe.tmp.gp ../../classical/rank2-effective/gram_probe.gp   # see gram_probe_rerun.out
```
