# Referee report on `classical/rank2-uniform/PART4.md`

Reviewed, as committed on main at `b37ba26`: `PART4.md` and `part4_check.py`.

## Verdict

**No clear mathematical defect.** I could not break any of the five claims. The multipliers, the new
charges, three of the five local records, the cutoff arithmetic and the containment all check: by hand,
with the author's replay, and with my own code.

| # | Claim | Verdict | Level after this review |
|---|---|---|---|
| (i) | Uniform multipliers 12, 36, 6, `≤13` or 42 at small and bad primes; their cost `6480μ + 7.8 + 108 log M_D` | **Correct, for every twist.** On random `ℚ_p`-points (a stronger test than rational points) for all `v_p(B) = 0…5`: the minimum depths `4/3` at 2 and `3/2` at 3 are attained, so they are sharp. At bad 7 the depth after `[42]` is at least `7/6`, more than the claimed `1/3` | Written proof, refereed; numerical check on 3,323 p-adic points |
| (ii) | Shallow-word, flex-depth, close-abscissa and flex-rectangle charges | **Correct.** (3)/(4) and (5) confirmed on actual 89- and 29-adic configurations; the equal-depth coherent `22` is paid `2n ≥ s_p` | Written proof, refereed |
| (iii) | `h/μ < max(6.6·10⁶, 339/δ)` outside `ℛ**_δ ⊆ ℛ*_δ ⊆ ℛ_δ`; `1.6·10⁷` with CM phases | **Correct.** Constants re-derived from Part VI. The fixed points are `6.26·10⁶`, `1.46·10⁷`, and `0.99·10⁶` for the small/bad sector | Refereed deduction. Conditional on Programme B Part VII for the norm term and on the Prior floor for numerical cutoffs |
| (iv) | Local records evade every test, so no unconditional bound follows | **Correct as local statements.** `(7)`, `(8)` and the refined `23` were recomputed by direct 89-adic computation, including the exact-word lift. Each evades every test **provided the pole is independent of its preferred sums**, as the report says | Written proof plus exact local computation, refereed |
| (v) | Third-place congruence; class 68 | **Correct as a local lemma.** The class-68 consequence depends on Programme B Part VIII, which is **not in the repository** at `b37ba26`. It prunes exact words only and pays no excess | (7a) refereed; the class-68 statement is conditional on Part VIII (unrefereed, not yet public) and on Prior class-68 congruences |

**Two dependency points matter for the record.**

1. **Part VIII is not public.** `barrier/programme-b/PART8.md` is cited for (v) (two links) but is not in
   the repository at `b37ba26`; it is an uncommitted working file. This is the same situation as Part VII
   at Part 3. Commit it, or mark the dependency "in preparation" and drop the links.
2. **The constant `0.354`.** The rational word floor in (1) is now applied with depths counted at 2 and
   3. Use the refereed, Prior-free `0.677`, which is valid for every point over every number field with all
   places counted, or justify `0.354` in that setting. The change is harmless: the constant in (1) becomes
   `10.35` instead of `7.8`, and the cutoffs move by about `10³`.

**Precisely what (iv) and (v) say.**

- **(iv).** These are local cube grids with one exact word, not boards. They show that **these local
  tests** cannot give an unconditional bound. Each record still needs the pole to be independent of its
  preferred sums, and no global rank-two array is attached to it.
- **(v).** In class 68, the exact words `2/3` and `2/1` (and `13/7` at 29) are excluded, given Part VIII.
  The same shapes with ratios `m ≡ n (mod 9)` are untouched: the implicit-function construction can
  presumably target such a ratio, though I did not construct one. No excess is paid.

## 1. Claim (i): multipliers and cost

**Why each multiplier works.** "Depth" below is the formal depth on `E₁ : Y² = X³ + 1`.

- **Bad `p ≥ 5`.** Inertia acts by sextic scalars on the normalised reduction, so the reductions are `O`,
  flexes or two-torsion, all killed by `[6]`.
- **Good 5.** The curve is supersingular, so `#Ẽ(𝔽₅) = 6`.
- **Good 7.** `#Ẽ(𝔽₇) ≤ 13` by Hasse; over all unit classes the maximum is 13.
- **Bad 7.** Formal depth `≥ 1/6` after `[6]`. Ordinary reduction gives `[7](z) ≡ u·z⁷ (mod 7)`, so after
  `[7]` the depth is at least `min(1 + 1/6, 7/6) = 7/6`. The report's `1/3` is correct but weak.
- **At 2.** The model change to `y² + y = x³` is right, and `Ẽ(𝔽₄) ≅ (ℤ/3)²`. The doubling formula
  `x(x³−2)/(4x³+1)` and the gain `min(4d′, 1+d′)` check, giving `d′ ≥ 5/3`, hence `E₁`-depth `≥ 4/3`.
- **At 3.** The lift `y² = x³ − π²x² + x` is good with `Ẽ(𝔽₉) = E[4]`, and `[3](z)` has degree-3, 5, 7
  coefficients of valuation `≥ 1/2` and unit `z⁹`. This gives `d′ ≥ 7/4`, hence `E₁`-depth `≥ 3/2`.

**Isometry.** `E₁` has invariant differential `Σ c_k z^{6k} dz` with integral `c_k`; I checked this
through `z⁵⁸`. So the logarithm has only the denominators `6k + 1`:

- at 2 and 3 these are units, so the logarithm is isometric at **every** positive depth;
- at 5 and 7 the report's criterion applies (depth `≥ 1/6` at 5, `≥ 1/3` at 7);
- at bad `p ≥ 11`, depth `1/6 > 1/(p−1)`.

**Numerical check** (`part4_multipliers.gp`). Random `ℚ_p`-points on `y² = x³ + B` for `p ∈ {2, 3, 5,
7, 11, 13}`, `v_p(B) = 0…5` and several unit classes, 3,323 points in all. Each `[m_p]P` was
computed with PARI's p-adic group law. No point fell below the claimed depth. The observed minima are:

| Prime | Minimum depth observed |
|---|---|
| 2 | `4/3`, attained at `v₂(B) = 2` |
| 3 | `3/2`, attained at `v₃(B) = 3` |
| Bad 5, 11, 13 | `r/6`, with `r = v_p(B) mod 6` |
| Good 5 and 7 | 1 |
| Bad 7 | `7/6` and up |

**Cost.**

- Grouping the primes by multiplier and applying the floor to `[m]w` for a shortest word `w` gives
  `Σ_E t_p log p ≤ 3240μ + 4c`, with `c` the floor constant.
- Cramer on a shallowest `[m_p]Z_i` gives `x ≤ d ≤ t_p + v_p(I)` for each crossing. With paths of at most
  two crossings and each of the 54 fixed integers `≤ M_D` used at most twice per prime, this gives (1).
- The constant is `2.832 + 3 log 2 + 2 log 3 + ⅓ log 7 = 7.757 < 7.8`.
- For `ℒ`, using `λ` and Part 1's `3μ ≥ F_λ − 0.677` gives (2), with `9.154 < 9.16`.

I checked the step `s_p ≤ (spread along two transversals) + 1_{p=2}` against Part VI (1) by reading only.
Its dyadic bookkeeping (`P₀ = v(D)/6 − ε/3`, depths `(P₀ − a_ij/2)⁺`) matches the cell-depth formula. Part
VI §3 (refereed) uses the same path argument.

## 2. Claim (ii): the new charges

- **Auxiliary word.** Cramer with an isometric `X` gives `v_p(I) ≥ (d − t)⁺`. Correct.
- **Flex coordinate (4).** `w = X/(Y+1)^{2/3}` satisfies `w³ = f⁻¹` and has unit derivative at the flex.
  The ratio of the two `w`'s is a cube root of `F^{±1}` and has contact `3e`, so `e(S) = 3e + κ`. This is
  confirmed on the 89-adic records `(8)` and refined `23`: both preferred sums have depth `4n = 3n + n`.
  (3) is confirmed on `(7)` and on the 29-adic example (depth `3n`).
- **Close abscissae (5).** From (3), `ℓ(S₁)X_{a′} ≡ ℓ(S₂)X_a` modulo depth `6e`. For `S₁ = aU`,
  `S₂ = bU` with unit `a, b`, this gives `v(a − b) ≥ min(3e, v(X_a − X_{a′}))`. Also `a ≠ b` by (12a) and
  `|a − b| ≤ 4√Q`. The independent case charges `2e` to `det(S₁, S₂) ≤ 4γQ`. Correct.
- **The equal-depth coherent `22` at 29** (`part4_cutoffs.gp` K3, `n = 1, 2`):
  - the inside reduction is `(4, 0)` on `y² = x³ − 64`;
  - the incident depths are `n, n`, the alternating depth is `5n`, and the pole depth is `n`;
  - the preferred sums have depth `3n`, and the abscissa contact is `2n`.

  So (5) pays `2n ≥ s_p = n`, exactly as claimed, while the coherent rectangle test ties.
- **Flex rectangles (6).** The identity `a^j − b^j − c^j + d^j = (b^j−a^j)(c^j−a^j)/a^j` under `ad = bc`,
  and the gain `(j−1)·min v(w) − v_p(j) > 0` with `min v(w) ≥ 1/3`, check. The `27`, `1458`, `81` and
  `243` counts check.
- **Unrefined `23`/`32` at inert primes.** Checked by reading only: the arm valuations `9n`/`6n`, the case
  `a ≠ 9n ⟹` all of `ℒ`, and the `a = 9n` contact argument.

## 3. Claim (iii): cutoffs and containment

**The constants.** Part VI converts an `S`-bound `αμ + β + Σ c·log` into
`Q < 10α + 70 + (10β + 20.075 + 10Σ c·log)/0.074`; its own instance is `6090`, `48.395`. Re-deriving with
`α = 602 + 2·6486` and `β = 2.832 + 2·9.16` gives exactly `135,810` and `231.595`. The logarithm
coefficients also match:

| Term | Coefficient | Origin |
|---|---|---|
| `log M_D` | 3240 | `= 2·10·162` |
| `log M(Q)` | 3240 | `= 2·10·162` |
| `log(8γQ)` | 540 | `= 2·10·27` |
| `log(4γQ)` | 180 | `= 2·10·9` |
| `log(32γQ)` | 20 | |

**High-precision evaluation** (K2):

| Version | Right side at the cutoff | Slope there | Fixed point |
|---|---|---|---|
| Ordinary, at `6.6·10⁶` | `6,281,779` | `0.055` | `6,262,665` |
| CM, at `1.6·10⁷` | `14,629,037` | `0.050` | `14,553,974` |
| Small/bad sector `S_E ≥ S/2`, at `1.1·10⁶` | `993,003` | — | `986,654` |

The isogenous criterion gives `3 + 0.677/0.074 = 12.1486 < 12.15`.

**Containment.** Part III's term is `min(s_p, max(c_p, b_p, r_p, j_p))`. Part IV's `w_p` dominates it,
because `r̃_p ≥ r_p` and `ℰ ∪ ℒ` receives the full `s_p`. So `C**_fin ≥ C*_fin ≥ C_fin`, and
`ℛ**_δ ⊆ ℛ*_δ ⊆ ℛ_δ`. Adding the budgets instead of taking an lcm is conservative.

The `b_p` term, worth `3240·log M(Q)`, is Programme B Part VII's: unrefereed, now in the repository. With
`0.677` in place of `0.354` (fixable gap 2) the cutoffs still hold.

## 4. Claim (iv): the local records, recomputed

`part4_records.gp` uses 89-adic cube roots, the SPEC marks, the scaled good model and PARI's group law
and formal logarithm, for `n = 1, 2`. The exact word is lifted by Newton's method in `b` (the derivative
is a unit) and then checked with the group law. The rows of the table are:

- **coefficient**: the scaled curve coefficient mod 89;
- **residues**: the eight finite residues;
- **pole, `s_p`**: the depth of the single pole and the weight of a transversal through it;
- **sums**: the depth of the two ordinary preferred sums;
- **lift**: the depth of the exact word after the lift;
- **menu**: the least positive menu depth (marks, doubles, `λ` images, all signed pairs, the nine
  rectangle words);
- **identical-reduction rectangles**: rectangles whose four reductions coincide;
- **`λ`-formal**: how many of the nine marks have a formal `λ` image;
- **`[12]` survivor**: a residue not killed by `[12]`;
- **pair abscissae**: residues of the abscissae of the two pairs.

| Check | `(7)` separated `22` | `(8)` equal-flex `22` | Refined `23` |
|---|---|---|---|
| Coefficient | 15 | 78 (`= 256`) | 16 |
| Residues | as in the report | as in the report, `02 → (84, 65)` | as in the report |
| Pole, `s_p` | one pole `Z₂₂`, depth `n`; `s_p = n` | same | same |
| Sums | `3n, 3n` | `4n, 4n` | `4n, 4n` |
| Lift | `7S₁ = 13S₂`: depth 57 at `n = 1`, `∞` to working precision at `n = 2` | `3S₁ = 2S₂`: 31 / 62 | `S₁ = 2S₂`: 85 / `∞` |
| Menu | `n`, none below | `n`, none below | `n`, none below |
| Identical-reduction rectangles | none | rows 0,2 × cols 0,1, depths `(n, n, n)`: a tie | none |
| `λ`-formal | 1 of 9 | 8 of 9 | 7 of 9 |
| `[12]` survivor | all eight finite marks | `02` | `(17, 37)` |
| Pair abscissae | `20, 20` / `45, 45`: contact 0 | flex/flex, equal `κ` | flex/flex, equal `κ` |

**Why each test fails to pay.**

- `p` is good, so not in `ℰ`.
- Not every `λ`-image is formal, so not in `ℒ`.
- A residue survives `[12]`, so not in `P₁₂`, and there are no equal marks.
- More than one divisible cell, so `c_p = 0`.
- A single pole, so no whole-pole or order-lcm packet: `b_p` and `B_ord` are zero.
- Not a Part 2 neighbourhood, so `j_p = 0`.
- No rectangle with four identical reductions, or a tie, so `r̃_p = 0`.
- No menu word below the pole depth, so `D_p = 0` on independent crossings.
- Separated abscissae or equal flex depths, so `O_p = 0`.
- The dependent-crossing branch of `D_p` would pay `2n`. This is the report's stated condition.

The `22 + 11` record at 107 I did not recompute; the author's residue replay passes. The same mechanism
applies.

So the four remaining top-level shapes (`22`, `23`, `32` by transposition, `22 + 11`) all have local
refinements with unpaid weight `n` under the report's tests. That supports exactly the stated conclusion:
these tests alone give no unconditional bound.

## 5. Claim (v): the third place

**(7a)** is the 3-adic analogue of Part 2 (3): the common value of the two pair logarithms divided by
`−6K` is `ℓ(S)/x(P)`, and equal pair products give equal depths. The 3-adic example checks by hand:

- `9 = 10 − 1` and `x₀³/8 − 1 = 1/4`, so both points lie on `y² = x³ − 1`;
- the limiting equation is `2/x₀ = 1/x(P′)`.

So the local pair identity alone does not force `m ≡ n (mod 3)`.

**The class-68 consequence.**

- `E₆₈` has coefficient `1088 ≡ 20 (mod 89)`.
- For `(7)`, `15/20 ≡ 3/4` is a nonsquare mod 89, and squares are the sixth powers in `𝔽₈₉*`. So `(7)`
  cannot occur on a class-68 board at all.
- For `(8)`, `78/20 ≡ 84 ≡ 4/17`, a square; for refined `23`, `16/20 ≡ 4/5 ≡ 1/68`, a square. Both are
  locally compatible.
- Their words `3/2` and `2/1` violate `m ≡ n (mod 9)`. That congruence is Part VIII's, not public at
  `b37ba26`; its inputs, the class-68 mod-72 rows, are Prior via the rank-two-classes review.

The report's scope sentence ("a fixed-word congruence, with no established lower fraction of `s_p`") is
accurate. The README wording "excludes the class-68-compatible records in that class" should say "excludes
their exact words".

## 6. Inputs from the earlier attack (Prior), unrefereed and non-public inputs

| Where | Input | Status |
|---|---|---|
| (i) floor in (1) | Rational subtraction `0.354` | **Prior** (via the earlier Gram report); `0.677` is Prior-free and safe here |
| (iii) numerical cutoffs, `339/δ` | `μ > 0.074` | **Prior**, labelled in the report |
| (iii) `b_p` term | Programme B Part VII Fermat norm | **Unrefereed** (now in the repository) |
| (v) class-68 words | Programme B Part VIII; class-68 mod-72 congruences | Part VIII **unrefereed, not in the repository**; congruences Prior (refereed with provenance in the rank-two-classes review) |
| (i)–(iv) | Part 1 `λ` identity and `3μ ≥ F_λ − 0.677`; Part 2 (3), coherent identity; Part 3 budgets; (12a); `rank-two-gap.md` preferred-sum depth; Part VI (1), (13), the comparison | Refereed |

## 7. Findings, by kind

**Clear defects.** None.

**Fixable gaps.**

1. **Part VIII.** Commit it, or mark it "in preparation, unrefereed" and drop the two links.
2. **`0.354` in (1).** Replace it by `0.677`, or justify `0.354` with depths at 2 and 3 counted; mark it
   Prior either way.
3. **README (iv).** Add "provided the pole is independent of its preferred sums; local cube grids, no
   physical board". The report itself says both.
4. **README (v).** "Excludes the class-68-compatible records" should read "excludes their exact words in
   class 68 (conditional on Part VIII); the same shapes with ratios `≡ 1 (mod 9)` are not excluded".

**Weak concerns.**

- As in Part 3, the new cutoffs constrain only boards whose unpaid mass is less than half of `S`. The
  evading records show why no stronger conclusion is available from local tests.
- The `22 + 11` record is replayed only by the author's residue script.

**Optional remarks.**

- At 2 and 3 the `E₁` logarithm is isometric at every positive depth, since the denominators are `6k + 1`.
  So the "budget directly" gaps at 2 and 3 can be dropped.
- At bad 7, `[42]` gives depth `≥ 7/6`.
- The fixed points are `6.26·10⁶`, `1.46·10⁷` and `0.99·10⁶`.
- In the coherent `22` at 29 the alternating depth is `5n`, deeper than the `2n` the tie analysis needs.

## 8. Earlier repairs still unapplied in the committed files

From my reviews of Parts 1–3. The README rows were replaced by my rows, so those repairs are in; the
report texts below are unchanged at `b37ba26`.

| File | Unapplied repair (my review) |
|---|---|
| `REPORT.md` line 5 | "exact finite-place coupling" → "at every place above a prime `p ≥ 5`" (Part 1, gap 1) |
| `REPORT.md` line 5 | add "in the zero-error leading model, no height threshold" to the singleton exclusions; the "Open" paragraph has it, the summary does not (Part 1, gap 2) |
| `REPORT.md` §3, line 86 | the leading condition is argued only at `p ≥ 11`; add `2, 3, 5, 7` and the real place (`rank-two-gap.md` §§3–4) and name the uniform floor (Part 1, gap 3) |
| `REPORT.md` line 109 | cosmetic: `τ_rj` refers to the other positive column `1 − j` (Part 1, optional) |
| `PART2.md` lines 128–130 | `0.354` labelled "refereed selected-floor"; it is Prior, or use `0.677` (Part 2, gap 3) |
| `PART2.md` §5, line 145 | "cannot bound the finite pairing" → "at a single place" (Part 2, gap 1; Part 3, §4.1) |
| `PART2.md` §5, line 145 | "Programme B VII" without the "unrefereed" label (Part 3, §4.3) |
| `PART2.md` §5, line 147 | "reaches Δ = 5" → "with packet words of sup-norm ≤ 2; Δ ≤ 3 with arbitrary words (refereed)" (Part 3, §4.2) |
| `PART3.md` line 26 | `0.354` labelled "refereed rational selected-place height floor" (Part 3, gap 3) |
| `classical/gram-cone/patterns.md` line 50 | stale "separate, unrefereed deductions"; the cone is refereed in `reviews/gram-cone/REVIEW.md` §4 (Part 1, inputs table) |

Two earlier points are now resolved: Part VII and Coupled Packets V are committed, and the Programme B
Part VI README phrase "satisfied all earlier scalar constraints" is gone.

## 9. What I did not check

- Part VII and Part VIII proofs.
- The `22 + 11` record at 107 by my own computation.
- The CM-phase claims for `(8)`: I checked only ordinary phases. The author's script enumerates all 27.
- The step `s_p ≤ spread + 1_{p=2}`, the unrefined-`23` argument and the flex-rectangle bookkeeping:
  checked by reading.
- p-adic computation in ramified extensions. Bad primes were tested through `ℚ_p`-points with the
  depth read from `t`.

## 10. Reproduction

Run in bash from the repository root, with PARI/GP 2.17.4 and Python 3 (standard library). The block
takes a few seconds.

~~~sh
scratch="$(mktemp -d)"
nice -n 19 python3 -B classical/rank2-uniform/part4_check.py
nice -n 19 gp -fq reviews/rank2-uniform/part4_multipliers.gp < /dev/null > "$scratch/part4_multipliers.out"
nice -n 19 gp -fq reviews/rank2-uniform/part4_records.gp < /dev/null > "$scratch/part4_records.out"
nice -n 19 gp -fq reviews/rank2-uniform/part4_cutoffs.gp < /dev/null > "$scratch/part4_cutoffs.out"
for f in part4_multipliers part4_records part4_cutoffs; do
  diff <(grep -v Warning "$scratch/$f.out") reviews/rank2-uniform/$f.out && echo "$f: same"
done
~~~

| File | Checks |
|---|---|
| `part4_multipliers.gp` | (i): the `E₁` differential; `[m_p]P` depths on random `ℚ_p`-points for all `v_p(B) = 0…5` at 2, 3, 5, 7, 11, 13 |
| `part4_records.gp` | (iv): `(7)`, `(8)` and refined `23` at 89, `n = 1, 2`: residues, pole, `s_p`, sums, exact-word lift, full menu, rectangles, `[12]`, `λ`-formality, abscissa contact |
| `part4_cutoffs.gp` | (iii): constants and fixed points; (ii): the equal-depth coherent `22` at 29 |

## Statements safe to put in the README

Status-table row (replaces the current Part 4 row):

| I | Marked rank two, uniformly in the class, fourth report: the uncharged complement. (i) The multipliers 12 at 2, 36 at 3, 6 at 5 and at bad primes `p ≥ 11`, and at 7 the order of the residue group (at most 13) or 42 at bad reduction, send every `ℚ_p`-point into the isometric formal-logarithm disc of the normalised model, for every twist. With them all primes below 11 and all bad primes contribute at most `6480μ + 7.8 + 108·log(4(γh/μ)²)` to `S`, and good primes where every `(1−ω)`-image is formal receive full credit. (ii) New charges at good primes `p ≥ 11`: a shallower formal auxiliary word on a crossing; unequal flex depths of the two preferred sums at a pole (depth `3e + κ`); close unit abscissae of two ordinary preferred sums, which pays the equal-incident-depth coherent `22` rectangle; flex rectangles. (iii) Hence `h/μ < max(6,600,000, 339/δ)` in `S > T` outside a residual contained in that of Programme B part 6 (`16,000,000` with the CM-phase versions), and `h/μ < 1,100,000` on the sector `S_ℰ ≥ S/2`. (iv) Explicit local cube grids at 89 and 107, each with one pole of depth `n` and an exact word between its two preferred sums (separated and equal-flex `22`, `22 + 11`, refined `23` and its transpose), carry unpaid weight `n` under every test of the report provided the pole is independent of its preferred sums; so these local tests give no unconditional bound on `h/μ`. No physical board is asserted. (v) At 3 a dependent pair of ordinary diagonal sums with unit abscissae satisfies `m/x(P) ≡ n/x(P′) (mod 3^d)`. With Programme B part 8's class-68 congruence `m ≡ n (mod 9)` (in preparation), the exact words of the class-68-compatible records are excluded in class 68; this prunes words and pays no excess. Uniform exclusion of rank two remains open | Written proofs with exact local checks; **refereed** (no defect; dependency and constant repairs). (i) checked on 3,323 random `ℚ_p`-points over every valuation class at 2, 3, 5, 7, 11, 13; (iv) three records recomputed by direct 89-adic computation including the exact-word lift; cutoffs recomputed. Uses the Prior floor `0.074` for numerical cutoffs and Programme B part 7 (unrefereed) for the norm term; (v) is conditional on part 8 (unrefereed, not yet in the repository) and on the Prior class-68 congruences | `s0 = 6`: refereed; not used | [`classical/rank2-uniform/PART4.md`](classical/rank2-uniform/PART4.md), [`reviews/rank2-uniform/REVIEW-PART4.md`](reviews/rank2-uniform/REVIEW-PART4.md) |

The same content, one statement at a time:

1. **(i)** The multipliers and the bound (1) for small and bad primes, and full credit on `ℒ`. *Written
   proof, refereed; checked on random `ℚ_p`-points for every valuation class.* With the Prior-free
   constant `0.677` the additive constant becomes `10.35`.
2. **(ii)** The four new charges, with the equal-depth coherent `22` paid `2n ≥ s_p`. *Written proof,
   refereed; (3), (4) and (5) confirmed on 29- and 89-adic configurations.*
3. **(iii)** `h/μ < max(6.6·10⁶, 339/δ)` outside `ℛ**_δ ⊆ ℛ*_δ ⊆ ℛ_δ` in `S > T`; `1.6·10⁷` with CM
   phases; `1.1·10⁶` on `S_ℰ ≥ S/2`. *Refereed deduction; conditional on Programme B part 7 for the norm
   term and on the Prior floor for the numbers.*
4. **(iv)** The local records carry unpaid weight `n` under every test, given pole independence; these
   tests give no unconditional bound. *Exact local computation (three records recomputed independently),
   refereed; local only.*
5. **(v)** (7a) and the 3-adic example. *Written proof, refereed.* The class-68 word exclusions are
   *conditional on Programme B part 8 (not yet public, unrefereed) and Prior congruences*; no excess is
   paid.
