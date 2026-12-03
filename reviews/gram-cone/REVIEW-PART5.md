# Referee report on `classical/gram-cone/PART5.md`

## Verdict

**No significant issues found.** I checked every step of claim 1 by hand:

- the cancellation bound (3) with `c = 0.677 + (2/3)log 2 + (1/2)log 6 = 2.0349779 < 2.035`;
- the local rectangle inequality (4);
- the assembly (5) with `2c + 0.599 = 4.6689557 < 4.669`.

Claim 1, **`h < q_row + q_col + 4.669` at every rank**, is correct. It uses no rank hypothesis and no input
from the earlier attack.

My independent check confirms it on the 227 completed controls (2,043 cells), with canonical heights
computed by PARI directly over each control's cubic field and none of the author's reductions. It also
reproduces the author's measured ranges to every printed digit.

**The other claims.**
- The rank-three exclusion `h < 11.338·max(q_row, q_col)` is a valid deduction.
- The four-contrast block test and its scalar corollary (2) are correct; (2) is weaker than (1).
- The sharpness and limit examples are consistent real Gram data for every inequality of PART4 and
  PART5. The "no height bound, no Programme B relation bound" conclusion is scoped as a statement about
  the method, correctly.

**What to change.** Nothing is wrong, but two statements undersell what is proved:

- The `11.338` exclusion holds without earlier-attack inputs at **every marked rank ≥ 2**, not only at
  rank exactly three.
- PART4's `h/q < 100` is Prior-free at marked rank exactly two.

One process point: the new enumeration rule wants the independent cross-check of the census in the
replay.

## Scope and method

**Reviewed.**
- `PART5.md` and `rank_three_centroids.py` as committed in 7626784.
- The PART4 wording repairs: `git diff 2b46a11 7626784 -- classical/gram-cone`.

**Background.**
- [`REVIEW-PART4.md`](REVIEW-PART4.md), [`REVIEW-PARTS-2-3.md`](REVIEW-PARTS-2-3.md).
- The [same-axis review](../sameaxis/REVIEW.md) §2 (exceptional-place bounds).
- [Programme B Part II review](../programme-b/REVIEW-PART2.md).

**My checks** (this folder):

| File | What it checks |
|---|---|
| `p23_part5_cells.gp` | Independent numerical check of claim 1, (3), (4) and PART4 (3) on genuine points. For each of the 227 archived grids it builds the nine marks of SPEC §1 over `K = ℚ(∛m)`, with `m` the missing cube value. Heights are PARI's number-field `ellheight`, divided by `2[K:ℚ]`. Label distances use my own code in `ℚ(√D)`. The exact label identity `f(Z_ij) = F_{P_i}/F_{Q_j}` is tested in exact arithmetic. |
| `p23_part5_arith.gp` | Recomputes every constant of PART5, and the ten census ranks. Two methods: 2-descent with certified class groups, and root number with `L′(E,1)`. |

## Per-claim verdicts

| # | Claim | Verdict | Level |
|---|---|---|---|
| 1 | `h < q_row + q_col + 4.669` at every rank; each cell bounded by half the four opposite squared differences plus 4.669 | **Correct** | Written proof, refereed. Inputs: refereed exceptional-place bounds and PART4 (3). Checked numerically on 2,043 genuine cells (PARI heights) |
| 1a | (3): `0 ≤ T ≤ Δ + c`, `c < 2.035` | **Correct** | Written proof, refereed |
| 1b | (4): `2d_ij ≤ Σ` of the four opposite detours | **Correct** | Written proof, refereed (local ℓ¹ argument) |
| 2 | Marked rank three: `h < 11.338·max(q_row, q_col)` without earlier-attack input; every rank: `h < 19.903·max` | **Correct**; holds at every marked rank ≥ 2 (§2) | Written deduction plus the refereed census and rank certificates |
| 3 | The four-contrast Gram is singular at rank ≤ 3; block test; scalar (2) | **Correct** | Written proof, refereed. (2) is weaker than (1) |
| 4 | Sharpness `h = R + C`; one-axis failure; `μ = 9`, `h = 4n² + 1` family; rank-two family | **Correct and consistent** with all PART4 and PART5 inequalities; scope stated right | Exact real models (author's exact replay); hand-checked |
| 5 | Replay script | Passes. Its assertions can fail (§5) | — |
| — | PART4 repairs | Applied | — |

## 1. Claim 1

**(3) The cancellation bound.**
- *Detour as cancellation.* `f(Z_ia) = F_{P_i}/F_{Q_a}` and `f(Z_ib) = F_{P_i}/F_{Q_b}`, so the
  quotient is `F_{Q_b}/F_{Q_a}`. With `h(x/y) = h(x) + h(y) − C(x,y)`, the cancellation identity used
  and checked in the PART4 review, `3T_{i;ab} = C(f(Z_ia), f(Z_ib))` exactly. `T ≥ 0` is the triangle
  inequality.
- *The flex bound.* PART4: `log⁺|f| ≤ 3e_v(P ∓ T₀) + c_v`, with `c_v = log 2` at 2 and ∞.
  - At 2 the bound holds even when `|X(P−T₀)| ≤ 1`, since then `log|f| ≤ log 2`.
  - Finite nesting is by formal groups, and the same translate `±T₀` is used for both points, so
    `U − V = P₁ − P₂ ≠ O`.
- *The sharper archimedean step.* `|z| ≥ 6t` is impossible:
  - `(7/8)u² − (65/16)u − 4` at `u = 6` equals `31.5 − 28.375 > 0`, and it is increasing beyond.
  - So the loss is `(1/2)log 6`; PART4 used `(1/2)log 8`.
  - If an abscissa has modulus below 4, the smaller depth is at most `(1/2)log 4`, which is smaller still.
- *Closing the bound.* `Σ n_v e_v(P₁ − P₂) = h_W(t)/6 ≤ Δ + 0.677`. This uses the lower exceptional
  bound, valid over any number field by the same-axis review §2. The places above 2 and ∞ each carry
  total weight one.
- Hence `T ≤ Δ + 0.677 + (2/3)log 2 + (1/2)log 6`.

**(4) The local rectangle inequality.**
- At one place, put row logs `x_i` and column logs `y_j`. Their sums agree. I re-derived the identity
  `Π F_{P_i} = Π F_{Q_j}`: `F_a = (a − r₊)/(a − r₋)` with `r±` the roots of `H`, and `H(r±) = 0`.
- Hence the omitted difference is `|u + v − a − b| ≤ |u − a| + |v − b|`.
- The detour through a point `x` between `u` and `v` is `2·dist(x, [u,v])`.
- Each endpoint difference is charged to the outer endpoint. The two charges fall on distinct points:
  if `a < u` and `b > v`, then `a ≠ b`.
- Summing with nonnegative weights gives `2d_ij ≤ Σ T_e`.

**(5) Assembly.**
- `H_ij ≤ d_ij + 0.599`, the refereed PART4 (3).
- So `H_ij ≤ ½ΣΔ_e + 2c + 0.599`, with four edges and half the sum.
- Two row edges are at most `q_row` each and two column edges at most `q_col` each. So
  `h < q_row + q_col + 4.669`.

**Inputs.** The refereed exceptional-place bounds:
- upper `Ξ ≤ (log 2)/3 + log(3/2)/3`, which enters through 0.599;
- lower `Ξ ≥ −0.677`.

Plus the PART4 flex identity, the reciprocal chord quadratic, formal-group nesting and distinct same-axis
ordinates. No rank hypothesis and no Prior input enter. Positivity is used only for `s ≠ 0`.

**Genuine points.** No rational board of nine distinct cubes is known. The best genuine data are the 227
eight-cube grids completed over real cubic fields. Every input above holds over number fields, so (1)
and (5) apply to them verbatim. On all 2,043 cells (`p23_part5_cells.out`):

| Quantity | Observed | Claim |
|---|---|---|
| `H_ij − ½ΣΔ_e` | `[−69.541, −18.076]` | `< 4.669` |
| `max(T_e − Δ_e)` | −5.662 | `≤ 2.035` |
| `ΣT_e − 2d_ij` | `[0, 16.509]` | `≥ 0` |
| `H − d` | `[−0.275, 0.275]` | `[−1.024, 0.599]` |
| `h − q_row − q_col` | `[−83.40, −27.40]` | `< 4.669` |

The exact label identity holds on all 2,043 cells. These agree to every printed digit with the
author's values (−69.54104, −18.07628, −5.66196, slack up to `8.25433 = 16.5087/2`). That independently
confirms the author's twist reduction for the radical marks and the claimed orthogonality of rational
and radical marks.

## 2. Claim 2: rank three and the floors

**The deduction is valid.**
- A board of marked rank 3 lies on `E_D` with `rank E_D(ℚ) ≥ 3`.
- Any single row or column of diameter below 1/2 yields a census triple, because its three distinct
  marks are not in one torsion coset (Part 2 lemma, refereed). That forces `E_D` to be one of the ten
  curves.
- Their ranks are at most two. So at marked rank ≥ 3 **every** line, on **both** axes, has diameter
  ≥ 1/2.
- Then `h < 2Q + 4.669 ≤ (2 + 2·4.669)Q = 11.338Q`.

The argument needs only `max(q_row, q_col) ≥ 1/2`. It gives more, and works unchanged at every marked
rank ≥ 3, not only at rank three.

**At marked rank exactly two.**
- Ambient rank ≥ 2 excludes the nine rank-one curves.
- The refereed two-prime test excludes all rows, or all columns, small on 297.
- So `q_row, q_col ≥ 1/2` there too, Prior-free.

Two consequences:
- `h < 11.338·max` holds at every marked rank ≥ 2 without earlier-attack inputs.
- PART4's `h/q ≤ (√87 + 2/3)² < 100` is also Prior-free **at marked rank exactly two**. The earlier
  attack's inputs are needed only to exclude marked rank ≤ 1, which they do.

PART5 §3 says the opposite ("< 100 using them"), which undersells this.

**Ranks recomputed** (`p23_part5_arith.out`).
- *Nine curves* (−343, 8, 9, 36, 80, 100, 108, 784, 1225). 2-descent gives `[1, 1]` with certified
  class groups. Independently: root number −1 and `L′(E,1) ∈ [1.245, 6.380]`, so rank one by
  Gross–Zagier–Kolyvagin.
- *297.* 2-descent gives `[2, 2]` with certified class groups, root number +1, analytic rank 2.
- The upper bound `rank ≤ 2` for 297 rests on the 2-descent alone; no second method bounds it. The
  conclusion does not depend on it: if 297 had rank ≥ 3, the two-prime test would still exclude all
  rows small there, which is all that `max ≥ 1/2` needs.

**Arithmetic** (all recomputed):

| Quantity | Value | Claimed |
|---|---|---|
| `2 + 2·4.669` | `= 11.338` | 11.338 |
| `2 + 4.669/0.2608` | 19.90261 | < 19.903 |
| `(2/3 + √(137/27 + 20/0.2608))²` | 94.26189 | < 94.262 |
| `(2/3 + √(137/27 + 40))²` | 54.47015 | < 54.471 |
| Hermite basis bounds at `h/μ < 2000` | 2,309 and 126,491 | 2,309 and 126,491 |

The 2000 comes from Programme B Part II, refereed, which uses the Prior floor 0.074; PART5 says so. The
margins of 19.903 and 94.262 are small (4·10⁻⁴ and 10⁻⁴) but correct.

## 3. Claim 3: four centroid contrasts

**Singularity.** Two independent row contrasts and two column contrasts are four vectors. At rank ≤ 3
their Gram `𝒢` is singular. In rank ≥ 4 there is no automatic relation: the only identity, `ΣU = ΣV`, is
removed by taking contrasts.

**The block test.** With `A, B ≻ 0`, positivity and singularity give
`‖A^{−1/2}XB^{−1/2}‖ = 1`. Strict dominance `‖X‖² < λ_min(A)λ_min(B)` therefore excludes rank ≤ 3.

**Diagonal estimate.** Each step checks:
- `J(G) ≤ t − x_i − x_k` comes from PART4 (6).
- Like signs cost `2|α_iα_k|J` and unlike signs cost `|α_iα_k|J`.
- `Σc ≤ 1` reduces to `2ab ≤ a² + b²`.
- The `x` terms are recovered by `Σ_{k≠i} c_ik ≥ α_i²`.
- The variance is at most `‖α‖₁²R/3`, by Minkowski in `L²(j)`, and `‖α‖₁² ≤ 8/3`.
- So `λ_min(A) ≥ s_*/3 − 35R/9 − 20 ≥ b_h(R)`.

**Cross estimate.** `X = −½PD′P` by polarisation. `D′ ≤ (4/9)(√R + √C)²` by the path through the cell.
Shifting by the midpoint and the ℓ¹ bound `‖α‖₁² ≤ 8/3` give `‖X‖ ≤ (8/27)(√R + √C)²`. The scalar
corollary `b_h(Q) ≤ 32Q/27` follows since `b_h` is decreasing.

**What it adds to claim 1.** As a scalar exclusion, nothing: (2) gives 94.262 or 54.471 where (1)
gives 19.903 or 11.338. Its value is as a **matrix** test on measured data. It separates configurations
with identical `(h, R, C)`: orthogonal equilateral planes, `X = 0`, are rejected, while the Latin
arrangement, with zero contrasts, passes. On the 227 controls strict block dominance holds everywhere
(numerical), as reported.

## 4. Claim 4: sharpness and limits

I checked each model against every homogeneous inequality:

- PART4 (3) and (4);
- pentagonal (5) and (6), both axes;
- PART5 (3)–(5) and (2);
- balanced label sums at every coordinate;
- for rank two, PART4's centroid bound.

| Model | What it shows |
|---|---|
| Sharp `h = R + C` | Latin `w_{i+j}` with unit vectors at pairing 3/4 (PD Gram; eigenvalues 2.5, ¼, ¼), nine cuts of weight ¼. `d_cross = 1`, `d_same = 3/2`. Detours `1/2 = Δ`; rectangle and pentagon hold with equality; contrasts vanish |
| One axis can vanish | `Z_ij = Oʲe_i`: `h = 1`, `C = 2`, `R → 0`. Horizontal detours 0, vertical 2 = Δ. Pairings: vertical 0, horizontal ≤ 1 (`2G ≤ 2 = d`). Both pentagon orientations hold. `μ ≤ R` gives `h/μ → ∞` |
| Rank three, `μ = 9` | The horizontal projection has norm `2n²[(a−b)² + (b−c)² + (c−a)²] ≥ 4n² > 9` unless `a = b = c`. `R = C = 12n²`, axial pairings `1 − 2n²`, `J = 2n² − 1 ≤ 3h/2`. Detours `h/2 ≤ 12n²`. Floors clear |
| Rank two | Norms `4n²`. The off-diagonal `−2n² − 4n + 2` equals the printed `2(1−n)² − 4n²` and lies in `[−3h/2, 3h/4]`. Detours `2n² ≤ 12n² − 4n`. The PART4 centroid bound holds trivially (`q ≈ 12n²`) |

Every model is consistent real Gram data for all inequalities of PART4 and PART5. Mixed-mark heights
are unconstrained, since they live on other twists. The non-homogeneous versions only add slack.

**Scope.** PART5 says these "make no assertion about rational cube boards or local height allocations",
and lists arithmetic realisation as open. That is the right scope: the conclusion is about the method,
these inequalities alone, not about boards. What the real model ignores is the algebraic origin of the
six label coordinates, `F_a = (u_a − √D)/(u_a + √D)` with `u_a` determined by the grid. That is where
further arithmetic would have to enter.

## 5. Replay and scripts

**`rank_three_centroids.py`** passes (0.9 s): 21,609 balanced-log rectangle checks; numerical controls
227/227 positive contrast determinant, 227 strict dominance, 0 scalar exclusions; ranges as printed;
`c = 2.034977855` and error `4.668955710`.

**Could it fail?** Yes.
- The exact models are Fractions with hard asserts (determinants, ranks, equalities `h = R + C`).
- The control checks assert every inequality with `loss = c`, and the count dictionary.
- The constants are asserted through rational atanh upper bounds for `log 2` and `log 6`.
- The control heights are the author's floating series, so that part is numerical, and labelled so.

**The PART4 scripts now assert their counts:** 12 types, 24 and 0 triples, 12 relaxed, and the Schur-box
counts. The PART4 wording repairs are all applied:
- the opening paragraph names both Prior inputs;
- §6 labels the scalene count as Prior and sources −0.522;
- PART2 §1 item 4 is headed "(refereed here)".

**New enumeration rule.** The census enumeration of PART4 §6 carries a proof, and claim 2 depends on it.
Its independent cross-check, written from the definitions with no shared screening code and covering the
full range, is `reviews/gram-cone/p23_part4_small.gp`. That script is not in the author's replay list.
Add it to PART5's reproduction commands (or PART4's) so the cross-check stays in the replay.

## 6. Findings by class

**(a) Clear defects.** None.

**(b) Should be reworded** (each understates what is proved):

1. **PART5 header and §3, "unconditional at marked rank exactly three".** It holds at every marked rank
   ≥ 3 by the same census argument, and at marked rank two through the two-prime test. Suggested: "at
   every marked rank ≥ 2, without earlier-attack inputs".
2. **PART5 §3, "h/R, h/C < 178 without the Prior inputs, or < 100 using them".** At marked rank exactly
   two the bound `< 100` needs no Prior input. The Prior inputs only exclude marked rank ≤ 1.
3. **PART5 reproduction.** Add the census cross-check (§5).

**(c) Weak concerns.**
- `rank E₂₉₇ ≤ 2` is certified by one method only (2-descent, certified class groups). As shown in §2,
  no conclusion depends on it.

**(d) Optional.**
- The archimedean loss `(1/2)log 6` could replace `(1/2)log 8` in PART4 (4) as well, improving 3.38 to
  about 3.233.

## 7. Paste-ready README row

| I | Gram route, fifth report: marked rank three, the top of the classical range for the nine cells. (i) For every positive additive rational board of nine distinct cubes with `D ≠ 0`, at every rank, `h < q_row + q_col + 4.669`. Here `h` is the largest canonical height of a cell mark and `q_row`, `q_col` are the largest heights of a difference within a row and within a column. In fact each cell height is at most half the sum of the four squared differences on the opposite `2×2` rectangle plus 4.669; no rank hypothesis and no earlier input is used. (ii) Hence `h < 19.903·max(q_row, q_col)` at every rank, from the Prior-free diameter floor 0.2608. At every marked rank ≥ 2, `h < 11.338·max(q_row, q_col)` with no input from the earlier attack: at rank ≥ 3 every line has diameter ≥ 1/2, because the ten census curves have rank ≤ 2; at rank two the two-prime test on `y² = x³ + 297` gives the same. (iii) The Gram matrix of two row-centroid and two column-centroid contrasts is singular at rank ≤ 3. Its block test separates configurations with equal `h`, `q_row`, `q_col` but gives no stronger scalar bound. (iv) Limits of the method: `h ≤ q_row + q_col` is sharp at rank three in the real metric model, either ratio alone can tend to zero, and exact families of rank two and three (one with `μ = 9`, `h = 4n² + 1`) satisfy every inequality of parts 4–5 with `h/μ → ∞`. So these inequalities alone give neither a height bound nor a Programme B relation bound; nothing is claimed about actual boards | **Refereed** (no significant issue). (i) is checked numerically on all 2,043 cells of the 227 completed controls with PARI number-field heights | not used | [`classical/gram-cone/PART5.md`](classical/gram-cone/PART5.md), [`replay`](classical/gram-cone/rank_three_centroids.py), [`reviews/gram-cone/REVIEW-PART5.md`](reviews/gram-cone/REVIEW-PART5.md) |

## 8. Statements safe to put in the README

1. **Cell estimate at every rank.** For a positive additive rational board of nine distinct cubes with
   `D ≠ 0`, every cell height is at most half the sum of the four squared differences on the opposite
   `2×2` rectangle plus 4.669. Hence `h < q_row + q_col + 4.669`.
   *Level:* written proof, refereed. Inputs: refereed exceptional-place bounds and PART4 (3). Checked
   numerically on 2,043 genuine cells over cubic fields.
2. **The two ratio bounds.** `h < 19.903·max(q_row, q_col)` at every rank, with no earlier-attack input.
   `h < 11.338·max(q_row, q_col)` at every marked rank ≥ 2, also with none.
   *Level:* written deduction, refereed, from statement 1, the refereed PART4 census, the rank
   certificates (nine curves by two methods, 297 by 2-descent) and the refereed two-prime test.
3. **Marked rank exactly two** (from PART4, strengthened here): `h/q_row` and `h/q_col` are both
   `≤ (√87 + 2/3)² < 100`, with no earlier-attack input.
   *Level:* written deduction, refereed.
4. **Four-contrast test.** The 4 × 4 Gram matrix of two row-centroid and two column-centroid contrasts
   is singular at marked rank ≤ 3. Strict block dominance `‖X‖² < λ_min(A)λ_min(B)` therefore certifies
   rank ≥ 4. *Level:* written proof, refereed.
5. **Limits of the method.** In the real metric model `h ≤ q_row + q_col` is sharp at rank three, and
   either ratio alone can tend to zero. Exact families of rank two and three satisfy all inequalities of
   parts 4–5 with unbounded `h/μ`. So these inequalities alone give neither a height cap nor a Programme
   B relation bound. This concerns the inequalities, not actual boards.
   *Level:* exact real models, refereed.

## 9. Reproduction

From the repository root, with a PARI/GP binary as `gp` (2.17.4 used here), one command at a time:

~~~sh
nice -n 19 gp -fq reviews/gram-cone/p23_part5_cells.gp < /dev/null
nice -n 19 gp -fq reviews/gram-cone/p23_part5_arith.gp < /dev/null
nice -n 19 python3 -B classical/gram-cone/rank_three_centroids.py
nice -n 19 gp -fq reviews/gram-cone/p23_part4_small.gp < /dev/null
~~~

Outputs of my checks are in the matching `p23_part5_*.out` files. The first takes about 60 s, the last
about 75 s, the others a few seconds.

## 10. Not checked

- **The earlier-attack inputs.** They matter now only for marked rank ≤ 1.
- **Synthetic rotation models.** The exact rational-rotation models of §3 are checked only through the
  author's exact replay and my hand verification of the general construction. I did not rebuild them.
- **The Galois-trace argument for rational/radical orthogonality** in §2 of PART5 was not re-derived;
  my PARI number-field heights agree with its consequences on all 227 controls.
