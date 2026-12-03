# Referee report on `exotic/fibrations/PART4.md` (rational points of `h³ = t⁶ + (t+1)³ − 1`)

**Verdict.** No significant issues found. The complete determination is correct: the genus-four
curve has exactly the six rational points `(−1,0), (−1/3,−8/9), (0,0), (1/3,10/9), (1,2)` and the
rational point `I` at infinity. The argument is unconditional: no GRH, no finiteness of Sha.

The review was adversarial. Every load-bearing computation was recomputed from scratch with the
referee's own code; only the witness abscissae were reused, and they were checked on the curves.
Specifically:

- exact ranks (independent lower bounds at another inert prime, upper bounds from the referee's
  Part III Selmer computation);
- the 43-adic residue disks of rows 1, 5, 6;
- the whole 2-adic Chabauty computation of rows 2, 3, with a direct test of the analytic
  continuation;
- the 2-saturation, by PARI's `ellisdivisible`;
- the Mordell–Weil sieve at 11.

Every printed result agrees with the author's. Saturation is proved at every prime the argument
needs, and no saturation at 3 or 11 is needed. The consequence for the threefold is correctly
deduced. The bound "largest root `> 3.6·10^10`" now rests on two sieve implementations: the author's
own script, run here to `D ≤ 10^9` (185 s), agrees with the referee's.

There are no clear defects. The weak concerns are labelling and wording:

- "Prior" is used for results refereed within this attack;
- one positive-control sentence is slightly loose;
- the analytic-continuation paragraph could be stated more cleanly.

Reviewed versions (SHA-256 prefixes, commit `dcc67d7`):

- `PART4.md` `5e4ff737`, `residual_points.gp` `a59f1eca`, `quartic_points.gp` `95f86bc2`;
- `quartic_disks.gp` `4506ff2c`, `quartic_mws.gp` `c7165cb4`, `quartic_twoadic.gp` `7ad5d44a`.

Unchanged at the end of the review. I had no part in writing them.

## Per-claim table

| # | Claim | Verdict | Evidence after this review |
|---|---|---|---|
| 1 | Exact ranks over `F` of the six cubics' Jacobians: 2, 3, 3, 1, 2, 2 | Correct | **Refereed.** Upper bounds: Part III certified 3-isogeny descent, reproduced independently (`part3_descent.gp`). Lower bounds: author's logarithms at 43, and independently the referee's at 61 (another inert prime, own `p`-adic arithmetic). Row 4: `Q` non-torsion at 7 (Part III review) |
| 2 | 43-saturation of the witness groups (rows 1, 5, 6); 2-saturation in rows 2–3 after one replacement in row 2 | Correct | **Refereed.** Independence mod 43 of `r` normalised logs plus rank `r` implies `43 ∤` index. The proof is written out below and was rechecked at 43. Halving is redone with PARI's `ellisdivisible`, which gives the same replacement (half of `P₁ + P₂` in row 2, none in row 3) |
| 3 | Rows 1, 5, 6: Chabauty at 43 leaves only `z = 1`, `0`, `∞` | Correct | **Refereed.** All 44 residue disks per row recomputed. Survivors and admissible digits are identical (`1,6,36 / 0,33,9`; `0/0`; `∞/0`), and a second-order check at `z₀ + 86` confirms the linear formula on every surviving disk. The row-1 digits match the 43-adic cube roots of 1 |
| 4 | Rows 2, 3: the local rational-parameter locus at 2 is one closed disk `v ∈ Z₂`; `𝒜(v) ≡ v + v⁴ (mod 2)`; exactly two 2-adic zeros | Correct (rigorous) | **Refereed.** Splitting `F ⊗ Q₂ = Q₂ × K₃` (`K₃` unramified cubic) and the valuations `(1,2,1)`, `(1,8,1)`, `(1,0,0)` recomputed. `𝒜` was rebuilt from `dX/(2H)` by explicit power series, without the author's closed form, at precision `2^220`. Coefficients are integral and above the a-priori bound. The zero count is Hensel with unit derivative in both residue classes. Extra zeros 130644 and 170869 mod `2^18`, identical |
| 5 | Analytic continuation of the logarithm over the whole disk | Correct | **Refereed.** Written argument checked (images lie in the residue disk of `±T` on a good model). Independently, the group-law logarithm of `Q(v)` agrees with the series to `2^34` at 14 parameters spread over classes mod 2, 4, 8 |
| 6 | Sieve at 11: the coefficient vectors mod 4 of the extra zeros are `(2,3,0)`, `(0,1,2)`; the allowed `z mod 11` at the two degree-one places are disjoint | Correct | **Refereed.** Coefficients and both sets recomputed: row 2 `{1,8,10}`, `{5,6,9}`; row 3 `{4,6,7}`, `{0,3,∞}`. Group exponent 12 checked. Positive control: the known points' coset `(0,3,0)` keeps `z = 1` (row 2) and `z = −1` (row 3) |
| 7 | Completeness: five classes `s = dz³`, six rows, boundary points | Correct | **Refereed** through the chain below. Part II's 3-adic exclusion of four `(A,B)` pairs and Part III's six classes were both recomputed independently in the Part III review |
| 8 | §4: on threefold (1) the only parameter with nine distinct positive cubes is `t = 1/3`; largest root `> 3.6·10^10` | Correct | **Refereed.** It imports the first report's rationality-of-`t` and root proportions (refereed in `REVIEW.md`). The sieve bound now has two implementations: the referee's (Part II review) and the author's script, run here to `10^9` |
| 9 | §5: plane theorem, Langer's Theorem 0.1, conditional Bombieri–Lang consequence | Correct; labels to fix | Hypotheses of Langer's Theorem 0.1 match the source (Proc. LMS 86 (2003) 358–396, DOI checked). The consequence is labelled conditional wherever it appears; the README carries no such statement. See (b)1 |

## (a) Clear defects

None.

## (b) Weak concerns

1. **Labels.** PART4 calls the plane theorem and the cubic-field intervals "Prior" (§4 last
   paragraph, §5 heading). In this repository "Prior" means the earlier attacks. Both results were
   refereed here (`REVIEW-PART3.md`), so the label should be "Refereed".
2. **Positive control, row 3.** "The same calculation for the known-root coset `(0,3,0)` retains
   `z = 1` in row 2 and `z = −1` in row 3." In row 3 the intersection is `{8, 10}`. It contains
   `−1 ≡ 10`, but also 8. That is harmless for a positive control, but the sentence suggests
   uniqueness.
3. **Analytic continuation (§3).** The argument is correct but terse. A cleaner statement: on the
   good model `Y′² + Y′ = X′³` (over `K_v((2B)^{1/3})`) the whole closed `v`-disk maps into the
   residue disk of `T = (0,B)` at `K₁` and of `−T` at `K₃`. Hence `log Q(v) = log(Q(v) ∓ T)` is
   the formal logarithm of an integral power series in `v` with values in the maximal ideal: one
   analytic function on the closed disk, with no locally constant ambiguity. The referee's numerical
   test (claim 5) is consistent with this.
4. **Precision tracking in the author's code.** The author's 2-adic code divides `p`-adic polmods
   by PARI's generic inversion and relies on PARI's precision tracking. That is believed sound but
   is not a certified interval method. The referee's recomputation uses only ring operations with
   explicit Newton inverses from the residue field. It reproduces every printed digit, so the
   results are not in doubt.
5. **README after this report.**
   - The Part III row ("The other five covers are not yet solved") is now superseded by Part IV.
   - The Part IV row should be marked refereed (wording below).

## Answers to the brief, point by point

**1. Mordell–Weil groups and saturation.**

- *Ranks are exact.* The lower bounds come from `r` witness logarithms independent modulo an inert
  good prime with reduction order prime to it: 43 (author) and 61 (referee). An integer relation
  modulo torsion, reduced to one with a coefficient prime to `ℓ`, would give a dependence mod `ℓ`.
  The upper bounds come from Part III's certified descent.
- *The 43-adic step needs index prime to 43.* The test "`log(NP)/43 mod 43 ∈ W`" is valid for
  every global `P` exactly when the witness group has index prime to 43 in `E(F)/tors`.
  - Proof: if `43P = Σnᵢ Pᵢ + T` with some `nᵢ ≢ 0`, then applying the homomorphism
    `P ↦ log(NP)/43 mod 43` gives a dependence among the witness columns.
  - The columns are independent (author, and recomputed), so `43 ∤` index.
- *Row 4 at 7 needs no saturation.* It uses only that global logarithms lie on `Q·log Q`, and a
  valuation argument.
- *The 2-adic Chabauty in rows 2–3 needs no saturation.* `𝒜` vanishes on all of `E(F)` because the
  rank is 3.
- *The sieve needs only 2-saturation.* It needs odd index (2-saturation, proved by halving, with
  `E(F)[2] = 0` since `N(B) = 72` is not a cube) and the coefficients mod 4. It works in `3E(k)`,
  of exponent dividing 4, where:
  - odd torsion vanishes: odd divisors of 12 are 1 and 3;
  - an odd index `m` is invertible;
  - 3- and 11-primary information plays no role.
- *Conclusion.* No saturation at 3 or 11 is needed. The 3-isogeny images used as witnesses may
  generate a subgroup of index divisible by 3, which is irrelevant at 43, 61, 2 and in `3E(k)`.

**2. The rank-three rows at 2.**

- *Splitting.* 2 is unramified in `F` (disc 3²·761), with factors of degree 1 and 3; the cubic
  factor is irreducible mod 2.
- *Bad reduction is harmless.* The short model `H² = X³ + B²` has bad reduction at 2 (`v(Δ) > 0`).
  The logarithm on `E(K_v)` is still defined as the unique homomorphism extending the formal
  logarithm of the integral model (`log P = log(mP)/m`). Global logarithms were computed that way,
  by both the author (`m = 2304`) and the referee (`m` found by search, then doubling to
  `v(t) ≥ 12`).
- *Analytic continuation.* See (b)3. It is proved, and checked numerically.
- *Convergence and precision.* The integrated series has coefficients of valuation at least
  `⌊n/3⌋ − 1 − ⌊log₂(n+2)⌋`. The referee's coefficients satisfy this with margin ≥ 2 up to degree
  110, so truncation errors are far below `2^18`.
- *Zero count.* With `𝒜` integral and `𝒜 ≡ v + v⁴ (mod 2)`, both residues are zeros and
  `𝒜′ ≡ 1` is a unit. Write `v = v₀ + 2x`; then `𝒜/2` is linear mod 2 in `x` with unit slope, so
  Strassmann/Hensel gives exactly one zero per residue class. "One extra local zero" is therefore a
  rigorous count, not a numerical observation.

**3. The sieve at 11.**

- *The group.* At the two degree-one primes over 11 (`g ≡ 3, 5`), `E` has good reduction and
  `E(F₁₁)` has exponent 12.
- *What is tested.* Let `σ` be the 2-adic coordinates of `log Q(v_x)` in the saturated basis. It is
  determined by the 4×3 log matrix and checked against the fourth coordinate. If the extra zero
  were a rational `z`, its point `P` would satisfy `3P̄ = 3Σσᵢ P̄ᵢ` at both places. Since
  `11 ≡ 2 (mod 3)`, `w̄` is the unique cube root, and `z` with `v₁₁(z) < 0` reduces to `O`.
- *Separation.* The allowed residues `z mod 11 ∪ {∞}` at the two places are disjoint in both rows.
  Since `z ↦ v` is injective on the disk, the extra zero is not the image of any rational point.

**4. Completeness.** The chain of inputs:

- *Part II:* `t = u/v`, `u = Ax³`, `u + v = By³`, 3-adic exclusion of four pairs (independently
  recomputed in `part3_descent.gp`).
- *Part III:* the six cube classes `δ` (independently recomputed) and the row-4 Chabauty.
- *Part IV:* rows 1, 2, 3, 5, 6.

Every point is accounted for:

- `t = 0`, `−1` are `(0,0)`, `(−1,0)`.
- `t = ∞` gives three points at infinity, one of them rational (`h/t² → 1`). It reappears as `z = 1`
  in row 1 (`s = 1`).
- Rows 2, 3, 4 give `t = 1, −1/3, 1/3`.
- Rows 5, 6 have only their boundary points `z = 0, ∞` (`s = 0, ∞`, i.e. `t = −1, 0`).
- The boundaries `z = 0, ∞` of rows 1–4 are covered: by the 43-adic disks at `0` and `∞`, by the
  2-adic valuation argument, and by Part III's boundary cube tests.
- Over each `t`, `h` is the unique real cube root.

**5. Replay.**

- *Memory and time.* `residual_points.gp` takes 1.4 s and peaks at 17 MB.
- *It could have failed.* It raises errors on rank deficiency, unexpected disks, 2-adic precision
  shortfalls, a non-empty sieve set, or a lost positive control.
- *Independent routes.*
  - `part4_inert.gp`: ranks at 61, and the 43-adic disks of rows 1, 5, 6.
  - `part4_twoadic.gp`: all of §3, with a different construction of `𝒜`, a different logarithm
    multiplier, own inverses, `ellisdivisible` and an own sieve.
  - No step of the proof is merely numerical.

**6. §4.** The deduction imports from the first report (refereed, `REVIEW.md`):

- every physical rational point of `Y` has a finite rational `t`;
- the roots at `00, 20, 21, 22` are proportional to `(1,4,t²,t+1)`;
- `B₁₀` gives `h`.

The six points then leave only `t = 1/3`:

- `t = 0, −1` give a zero cell;
- `t = −1/3` gives `h < 0`;
- `t = 1` gives `B₀₀ = B₂₁`.

*Arithmetic of the bound.* The first admissible denominator above `10^9` is
`12871 · 77695 = 1,000,012,345`, so the largest root is `≥ 36D > 3.6·10^10`. The two sieve runs
(referee's C code, author's Python) agree.

**7. §5.**

- *Hypotheses.* The statement of Langer's Theorem 0.1 matches the source: normal projective
  surface, boundary coefficients in `[0,1]`, log canonical, some multiple of `K + D` effective.
  For a reduced SNC boundary `e_orb = e(X∖D)`.
- *The surface.* `S_T` is a complete intersection of six cubics in `P⁸`, smooth for nine lines
  with only double points. `K = O(−9 + 18) = O(9)` is ample, so `S_T` is of general type.
- *Every curve has normalisation of genus ≥ 2.* This is the refereed plane theorem of Part III.
- *The consequence.* Weak Bombieri–Lang for `S_T/L`, then Faltings on finitely many curve
  components, gives `S_T(L)` finite. It is labelled conditional in PART4 and appears nowhere else
  unconditionally.
- *Citations.* The Lang link is a reprint in *Collected Papers III* (original: Bull. AMS 14 (1986)),
  which is acceptable.

## Statements safe to put in the README

Replacement for the Part IV row:

> Special loci, fourth report: the residual genus-four curve `h³ = t⁶ + (t+1)³ − 1` has exactly six
> rational points, `(−1,0)`, `(−1/3,−8/9)`, `(0,0)`, `(1/3,10/9)`, `(1,2)` and one point at infinity.
> Proof: descent to six diagonal cubics over a quartic field `F` (five classes of `(t+1)/t` modulo
> cubes); their Jacobians have exact ranks 2, 3, 3, 1, 2, 2 over `F` (certified 3-isogeny descent,
> independent points). Elliptic-curve Chabauty: at 43 for the three rank-two rows (43-saturated
> witnesses), at 7 for the rank-one row, at 2 for the two rank-three rows, where the 2-adic
> integral is `≡ v + v⁴ (mod 2)` on a single disk and has exactly one extra zero. A Mordell–Weil
> sieve at the two degree-one places over 11, using exact 2-saturation and the extra zero's
> coefficients mod 4, removes both extra zeros. Unconditional: no GRH, no finiteness of Sha.
> Consequence: on the explicit threefold of the first report the only parameter admitting nine
> distinct positive cubes is `t = 1/3`, so a grid on that threefold exists exactly when the
> Ramanujan line has a positive completion. That remains open: finitely many by Faltings (a cover of
> genus 55), and none with denominator `D ≤ 10^9` (two independent sieve implementations), hence
> largest root `> 3.6·10^10`.
>
> Level: **Refereed** (complete determination correct; every certificate replayed; ranks, 43-adic
> disks, the 2-adic integrals and zeros, 2-saturation and the sieve at 11 recomputed independently
> with the referee's own code; analytic continuation proved and checked numerically; referee report
> `reviews/fibrations/REVIEW-PART4.md`).

Also update the Part III row: replace "The other five covers are not yet solved" with "all six
covers are resolved in the fourth report".

If the plane theorem of §5 is added to the README, use this wording:

> On every value plane over `Q` with nine distinct cell lines and no triple point, the surface of
> cube roots (a smooth complete intersection of six cubics in `P⁸` with `K = O(9)`) has no curve of
> geometric genus 0 or 1 over `Q̄` (**Refereed**). Assuming the weak Bombieri–Lang conjecture, it
> has finitely many points over every number field (**Conditional**; no height bound).

## Not checked

- The abscissa search `quartic_search.cpp` was not run. It only finds witnesses, which were then
  verified exactly.
- The author's mod-`43²` Jacobian-coordinate code and 2-adic code were not audited line by line.
  Each was replaced by an independent recomputation that agrees on every printed value.
- Part I–III inputs were refereed in the earlier reports and were not re-derived again here.
  Exception: the descent classes and the 3-adic pair exclusion, which were recomputed in the
  Part III review.

## Files and reproduction

| File | What it does |
|---|---|
| `part4_lib.gp` | Local arithmetic: completions as polmods with `t_PADIC` coefficients, inverses by Newton iteration from the residue field, affine group law, formal logarithm of `y² = x³ + a₆` |
| `part4_inert.gp` → `part4_inert_gp.out` | Rank lower bounds at 61 (rows 1, 2, 3, 5, 6); 43-adic disks of rows 1, 5, 6 with a second-order linearity check (about 2 s) |
| `part4_twoadic.gp` → `part4_twoadic_gp.out` | Rows 2, 3: 2-saturation, global 2-adic logarithms, the annihilator, `𝒜` from `dX/(2H)` as power series, zeros, analytic-continuation test, coefficients mod 4, sieve at 11 (about 1 s) |
| `part4_author_replay.out` | Author's driver `residual_points.gp`, replayed (1.4 s, 17 MB) |
| `part4_author_sieve_1e9.out` | Author's `remaining_height.py` run with argument `10^9` (185 s) |

All processes peaked below 20 MB.

```sh
# author's certificates (from exotic/fibrations)
cd exotic/fibrations
nice -n 19 gp -fq residual_points.gp < /dev/null
nice -n 19 python3 -B remaining_height.py 1000000000

# referee's independent checks (from reviews/fibrations)
cd ../../reviews/fibrations
nice -n 19 gp -fq part4_inert.gp < /dev/null
nice -n 19 gp -fq part4_twoadic.gp < /dev/null
```
