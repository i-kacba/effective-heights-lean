# Referee report: `exotic/parity/REPORT.md` and `exotic/parity/PART2.md`

## Verdict

**PART2 section 3, the cube exclusion, is correct.** In each of the classes `d = 68, 181, 199` there is no positive square of nine distinct cubes all of whose marks have `ĥ ≤ 4096`, `16384` and `32768` respectively. Hence `Z > 10^889`, `10^3557`, `10^7115`. I checked the whole chain:

- rank and torsion;
- index one of the basis;
- the certified ellipse;
- the modular packet prefilter;
- the reduction to the refereed grid search;
- the final inequality.

I replayed the author's script for all three classes and got identical counts. I also wrote an independent implementation using two other primes and a tighter ellipse; it agrees. Only wording repairs are needed: positivity, distinctness, the height normalisation, and the qualifier on "residual".

**PART2 sections 1–2, squares of squares, are correct.** Everything was replayed: the census over the full range `n ≤ 1000` and the Mordell–Weil search. My own Monsky matrix and my own arithmetic-progression search agree with the author's. One status label needs repair: every axis inequality uses Heard's theorem, which is an unrefereed 2026 preprint.

**REPORT.md is correct in its statements, with one defective proof.** The parity theorem, the root-number tables, the dyadic statements for squares and the four-curve example (steps `16·65`, `16·226`) all hold. The citations that carry weight were checked at the source. The defect is in the local-existence proof for cubes (§2), which uses the wrong layout: in the additive table, row-pair products are not packets. As a result the proof computes the wrong discriminant, and its real-place recipe fails in both directions. The statement itself is true, and a repaired proof is given below.

No defect changes a claimed result.

## Per-claim table

Levels of evidence: **R** = recomputed or replayed here; **I** = independent re-implementation here; **H** = checked by hand; **S** = checked at the source; **2nd** = checked through a secondary source only.

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| P2-3a | `E_d: y² = x³ + 16d` has rank 2 and trivial torsion for `d = 68, 181, 199` | Correct | R: `ellrank = [2,2,0]` and `elltors = 1`. The class groups of `Q(∛16d)` (trivial, `[6,2]`, `[6]`) were certified by `bnfcertify`, so the 2-descent upper bound does not rest on GRH (`cube_inputs.out`) |
| P2-3b | Index one of the proposed generators | Correct; the rounding argument is a proof, but should be written as a finite average | H: details below. I: PARI heights `ĥ(A), ĥ(B)` are `0.2273, 0.3946` / `0.9354, 2.1907` / `2.8321, 4.3202`, so `(ĥA+ĥB)/4 = 0.155 / 0.782 / 1.788 < L`. Cross-check: `ellsaturation` to 200 leaves the basis unchanged |
| P2-3c | Certified height intervals; the ellipse contains every point with `ĥ ≤ h₀` | Correct | H: the constants are Theorem 1 (5) of `general/gram-formula` (refereed). The duplication map on `t` and the lower-form deduction were checked. I: with 6 duplications my ellipses have 43,504 / 37,664 / 31,736 points, against the author's 44,294 / 37,838 / 31,822 |
| P2-3d | Modular packet prefilter at `P = 1152921504606847009` | Correct; no square can be lost | H: identity and degenerate cases, below. R: `isprime(P) = 1` and `s² ≡ k`. I: with two other primes, class 68 gives 16 pair hits = 6 exact rational packets, all containing negative abscissae; classes 181 and 199 give none |
| P2-3e | Packet membership, then the refereed finite-list grid search | Correct | H: the retained set is closed under negation, as completeness of the grid search requires (`reviews/wildcard`, concern (c)). R: the unfiltered control at `h₀ = 32` finds 0 grids. Positive control: the 6 genuine rational packets survive the filter |
| P2-3f | `ĥ ≤ 2 log Z + log(36)/6`, and the final bounds | Correct | H: `t = 4BC/D`, `4BC ≤ 4Z¹²`, `|D| ≤ 3Z¹²`. R: `Z > 10^889.31`, `10^3557.61`, `10^7115.35` (`final_numbers.out`) |
| P2-3 replay | Table: 44,294/12/0, 37,838/0/0, 31,822/0/0; modular pairs 16, 0, 0 | Correct | R: identical output. One niced process: 3 min 08 s (68), 3 min 03 s (181), 2 min 36 s (199) |
| 2 | "The three residual classes" | Correct with a qualifier | The earlier attack's digest lists 68, 181, 199 as the only classes with `0 < |d| ≤ 200` not excluded (Prior, refereed there). The new exclusion does not depend on those 391 exclusions or on any other unrefereed input |
| P2-1a | Selmer inequalities forced by a board (Monsky nullity, Cassels radical, root numbers) | Correct | H: derivation below. S: Heard's Theorem 1.1 matches its use, but it is a preprint |
| P2-1b | Monsky filter has positive lower density (odd step classes) | Correct | 2nd: Heath-Brown II Theorem 1 gives `c₁ = 3`, `c₂ = 15`. H: the Cauchy–Schwarz bounds `2/5` and `1/7` |
| P2-1c | Local Kummer compatibility gives no further pair exclusion | Correct as scoped ("by this argument") | H: center → ∞ puts every mark in `4E(Q_v)`; the zero class meets every local test |
| P2-1d | Census: 608 classes; Monsky 138, Cassels 69; 19,044 and 4,761 pairs; 280 / 70 patterns; 3,135 / 739 / 1,077 / 183 | Correct | R: full range `n ≤ 1000`; the regenerated census file is byte-identical. I: own Monsky matrix against PARI, 0 mismatches; root-number rule, 0 failures |
| P2-2 | 16 rank-two curves with `n ≤ 300`; saturated bases; no arithmetic progression among `2(iA+jB)`, `|i|,|j| ≤ 12` | Correct | R: output identical. I: list of 16; Tunnell settles 113 (32 ≠ 48). Index ≤ 8.3 by Hermite and Voutier–Yabuta Lemma 2.2 (S), and saturated to 200. An exact all-pairs search finds 0 progressions (1 min 32 s) |
| R-1 | Root number −1 and marked rank ≥ 2 force `p^∞`-Selmer corank ≥ 3 | Correct | S: Dokchitser–Dokchitser, Annals 172 (2010), Theorem 1.4 = Theorem 4.19; Crelle paper Theorem 1.8 = Corollary 5.8 |
| R-2a | Root-number table for `y² = x³ + 16d` | Correct | S: Várilly-Alvarado Lemma 4.1. R: agrees with `ellrootno` on all 5,900 sixth-power-free `0 < |d| ≤ 3000` |
| R-2b | Every signed sextic class has a local realisation by a full grid of distinct cubes at every place | **Statement correct, proof wrong; repaired below** | I: `layout_check.out` |
| R-2c | Packet-shape table at 2 and 3 | Correct | H (all eight rows) |
| R-2d | Classes agreeing at finitely many places occur with both root numbers; `d = 1` vs `289` | Correct | H and R: `w = +1, −1`; 289 is a sixth power in `Q₂` and `Q₃` |
| R-2e | Ranks for `0 < |d| ≤ 200`: 168 / 35 / 190 / 1; classes 68, 181, 199 have `w = +1` and rank 2; class −107 has rank 3 | Correct | R: `cube_signs.out` |
| R-2f | Archive control rows (eight-cube grids, `r_p ≥ 6` or `≥ 5`) | Not checked | Depends on the Programme A archive and on PARI timeouts |
| R-3a | 36 axis pairs, 280 four-step tuples, all 16 sign patterns over `Q₂` | Correct | I: direct enumeration of actual steps `D < S ≤ 8192` gives the same set and the same per-pattern counts |
| R-3b | Sign rule: `w = +1` exactly for `n ≡ 1, 2, 3 mod 8` | Correct | S: Lemma 4.7. R: all squarefree `n ≤ 1000` |
| R-3c | Steps `16·65`, `16·226`: soluble everywhere; all four curves of rank exactly 2 | Correct | R: Monsky nullity 2, independent Kummer images, `ellrank = [2,2,0]` on all four curves |
| R-4 | Cassels–Tate, Monsky single-prime remark, CM ranks | Correct | H: the single-prime case `p ≡ 1 mod 8` was rechecked from the matrix |
| R-4' | 3-isogeny Selmer remark (Bhargava–Elkies–Shnidman) | Not checked in detail (side remark) | — |

## Clear defects

1. **REPORT §2, first paragraph and "Exact local image" (layout error).**
   - **What the report says.** In the additive table `C_ij = u_i + v_j`, the products `C_ij C_kj` of a row pair are said to be packets, and the six values of `D` are said to agree.
   - **What is true.** This holds in the *original semi-magic* order, or equivalently for the off-transversal products of the six transversals of the additive table (the earlier attack's dictionary, `reviews/prior-cubes`). In the additive order the six row/column-pair values differ; for example `1393744, −1141056, …` against a common `2504449` (`layout_check.out`).
   - **Effect on the proof.** For three identical additive rows `(x, y, z)` the common invariant is `D = H(yz, zx, xy) = x²y² − 2xy(x+y)z + (x−y)²z²`, not `H(x², y², z²)`.
     - At the report's own start grid `(1, p³, 1+p³)`, `H(x², y², z²) = 0`, but the actual invariant is `240156001` for `p = 5`. The "simple zero at `z = x + y`" therefore does not occur.
     - The real-place recipe fails both ways. The triple `(1, 1, 3)` has `z > x + y` but `D = −11`. The strict triangle `(1, 10, 10)` has `D = 6000`.
   - **The statement is still true. Repaired proof:**
     - Take identical rows `x = 1`, `y = p⁶`. Then `D(z)` has the simple root `z₀ = p⁶/(1+p³)²`, since its discriminant `16x³y³` is nonzero. The root `z₀` is a nonzero cube in `Q_p` because `1 + p³` is one: for `p ≠ 3` by Hensel, `28 ≡ 1 mod 9` for `p = 3`, and every unit of `Z₂` is a cube.
     - The inverse function theorem gives every small value of `D` for `z` near `z₀`, and such `z` remain cubes. Scaling by `p^{6k}` then reaches every class of `Q_p^×/Q_p^{×6}`.
     - Perturb the offsets of rows 2 and 3 exactly as in the report. Row 1 keeps the unit entry 1.
     - Real place, identical positive rows: `x = y = z` gives `D = −3x⁴ < 0`. The rows `(1, 10, 10)` give `D > 0`. Positivity persists under small distinct perturbations.
   - **Required action.** Rewrite the dictionary sentence and replace the proof.

2. **REPORT §4 (citation).** arXiv 2103.08530 is A. Morgan and A. Smith, *The Cassels–Tate pairing for finite Galois modules*, not "Selmer pairings and their kernels". Its content (the kernels are the images of the larger Selmer groups) does support the use made of it.

## Weak concerns

- **Scope of the cube statement (PART2 §3 and README).** The grid search returns only grids of nine *distinct positive* roots, and the heights are in the `ĥ ~ h(x)/2` normalisation. PARI's `ellheight` uses twice this normalisation. The statement should say both.
- **"Residual".** The qualifier "among `0 < |d| ≤ 200`, not excluded by the earlier attack (Prior)" is needed. The README may add that the earlier row-residue bounds were `Z > 10^413` (68), `10^2453` (181) and `10^4850` (199). The new bounds are independent of them and larger.
- **Heard's theorem.** Ryan Heard, *Magic squares of squares and elliptic divisibility sequences: the rank-one case*, is a GitHub preprint dated November 2026. Its author describes it as Lean-checked modulo stated hypotheses. Its Theorem 1.1 matches the use here: rank ≥ 2 for the three points with step `b`, and likewise for step `a`. All axis inequalities of PART2 §1, and the axis floor in REPORT §3, are conditional on it. The four-curve example does not use it.
- **Heath-Brown II.** I could check it only through a secondary source that quotes its Theorem 1 (arXiv 2509.03129, Theorem 3.4). The same paper's Theorem 2 gives the exact limiting distribution `P(s = r) = c·2^r/∏_{j≤r}(2^j − 1)`, with `c = ∏_{n≥1}(1+2^{-n})^{-1} ≈ 0.419`. From it the pass densities are `1 − c ≈ 0.58` for `h = 1, 3` and `1 − 2c ≈ 0.16` for `h = 5, 7`. The Cauchy–Schwarz bounds (0.4 and 0.143) are valid and not far off. The census rates for 5, 6, 7 mod 8 (3–4 %) reflect slow convergence in `ω(n)`, not the limit.

## Details for the main chain (PART2 §3)

- **Floor enumeration.** Write `x = a/b²` in lowest terms. Then `gcd(a³, kb⁶) = gcd(a³, k)` divides `k`, so `den t ≥ b⁶` and `|num t| ≥ |a|³/k`. The loop bounds `b ≤ ⌊∛⌊√M⌋⌋` and `|a| ≤ ⌊∛(kM)⌋` are exact. The point found is asserted to have its certified lower bound above `L`. Margins are small (181: `ĥ(A) = 0.9354` against `L = 0.93`), but the assertion is exact.
- **Index one.** Let `P ∉ ZA + ZB`, and write `P = αA + βB` in `E(Q) ⊗ R`; this uses rank exactly 2. Let `f, g` be the fractional parts of `α, β`.
  - The four representatives `P − (⌊α⌋+ε)A − (⌊β⌋+δ)B`, with `ε, δ ∈ {0, 1}`, lie in the coset.
  - Their average weighted by `(1−f or f)(1−g or g)` is `f(1−f)ĥA + g(1−g)ĥB ≤ (ĥA+ĥB)/4`, because the mixed term averages to 0.
  - One of them is a nonzero point below `L`, a contradiction. This is a finite averaging argument, hence a proof.
- **Ellipse.** `⟨A,B⟩ = (ĥ(A+B) − ĥ(A−B))/4`. With radius `r`, `2δij ≥ −r(i² + j²)`, so the lower form `(ĥA_lo − r, mid, ĥB_lo − r)` lies below the true form. The bounds `|i|max = ⌊√(N·cc/det)⌋` are exact integer arithmetic.
- **Prefilter.** `∏(y+s) − ∏(y−s) = 2s(σ₂ + s²)`, so `σ₂ = −k` implies `∏u = 1` whenever no `y ≡ s`. Reduction at a prime of good reduction, with `P`-integral `A, B`, is a homomorphism, so the modular `y` is the reduction of the rational `y`. The script asserts every way a mark could be lost:
  - no reduction to `O`;
  - `y ≢ ±s`;
  - an injective `u`;
  - all pairs with repetition are tested.
- **Reduction.** For each class, the 16 pair hits are 6 packets: 4 with distinct marks (counted 3 times each) and 2 with a repeated mark (counted 2 times each). All have a negative abscissa, so they cannot belong to a positive square. My independent run reproduces exactly these 6.

## Derivation for PARI-free use of the square inequalities (PART2 §1)

Write `Sha[2^∞] = (Q₂/Z₂)^δ ⊕ F`, with `F` finite and of square type. Then:

- `ν = dim Sel₂ − 2 = r + δ + dim F[2]`;
- the radical has dimension `R = r + δ + dim 2F[4]`;
- both `dim F[2]` and `dim 2F[4]` are even.

Hence `ν ≥ R ≥ r₂ := r + δ`, and both `ν` and `R` are congruent to `r₂` mod 2. 2-parity (Monsky; Dokchitser–Dokchitser) gives `(−1)^{r₂} = w`. Axis marks give `r ≥ 2`; a diagonal mark has `x > n`, so it is not 2-torsion, and gives `r ≥ 1`. The four inequalities follow, with no hypothesis on Sha.

## Statements safe to put in the README

Parity row (replace "Statement" and "Level"):

> Exotic, parity: if the marks span rank ≥ 2 and the root number is −1, the `p^∞`-Selmer corank is ≥ 3 (unconditional, Dokchitser–Dokchitser; Mordell–Weil rank ≥ 3 if the `p`-primary part of Sha is finite). This gives no exclusion by itself. Every signed sextic class is realised over every `Q_p` and over `R` by a full grid of nine distinct cubes, and classes that agree at any finite set of places occur with both root numbers (for example `d = 1` and `d = 289`). The classes 68, 181, 199 have root number +1 and rank exactly 2. For squares of squares, all 36 pairs of axis step classes modulo 8 and all 16 sign patterns of the four step classes occur 2-adically. The steps `16·65`, `16·226` give a system soluble at every place whose four curves all have rank exactly 2 (existence of a common rational centre open)
>
> Level: **Refereed** (correct; the local-existence proof for cubes used the wrong layout and was repaired by the referee; the axis rank floor for squares uses Heard's theorem, an unrefereed preprint)

Mordell–Weil searches row:

> Exotic, searches by Mordell–Weil coordinates. Cubes: for each of `d = 68, 181, 199` (the only classes with `0 < |d| ≤ 200` not excluded by the earlier attack, Prior) there is no positive square of nine distinct cubes in class `d` all of whose nine marks have canonical height (normalised as `h(x)/2`) at most 4,096, resp. 16,384, 32,768. Method: complete enumeration of a certified height ellipse in an index-one basis, an exact modular packet prefilter, and the refereed finite-list grid search. Since every mark has `ĥ ≤ 2 log Z + (log 36)/6`, a square in these classes needs a largest root `Z > 10^889`, `10^3557`, `10^7115` (the earlier attack's row-residue bounds were `10^413`, `10^2453`, `10^4850`). Squares of squares: of the 369,664 ordered pairs of squarefree step classes `n ≤ 1000`, the Monsky condition passes 19,044 and the Cassels pairing 4,761. On pairs of odd step classes the Monsky condition has positive lower density (Heath-Brown's moments). Local Kummer tests on the halves of the axis marks give no further pair exclusion. On the 16 curves of rank two with `n ≤ 300`, no axis (three doubles with abscissae in arithmetic progression) occurs among the doubles `2(iA + jB)`, `|i|, |j| ≤ 12`
>
> Level: **Refereed** (correct; cube searches replayed for all three classes and re-implemented independently; census and search replayed; ranks certified with `bnfcertify`; the axis Selmer inequalities use Heard's theorem, an unrefereed preprint)

## Reproduction

From the repository root, each command as one niced process (PARI/GP 2.17.4; Python 3.14; numpy only in a git-ignored venv inside this folder):

    gp -q reviews/parity/cube_inputs.gp                        # ranks, torsion, bnfcertify, Gram, saturation
    python3 -B exotic/parity/cube_height_search.py 4096 --class 68     # also 16384 --class 181, 32768 --class 199
    python3 -B exotic/parity/cube_height_search.py 32 --full           # unfiltered control
    python3 -m venv reviews/parity/.venv && reviews/parity/.venv/bin/pip install numpy
    reviews/parity/.venv/bin/python -B reviews/parity/independent_ball.py 68 4096   # also 181 16384, 199 32768
    python3 -B reviews/parity/layout_check.py
    gp -q reviews/parity/cube_signs.gp
    gp -q reviews/parity/square_replay.gp
    gp -fq exotic/parity/square_census.gp </dev/null > reviews/parity/square-census.replay.jsonl
    (cd exotic/parity && python3 -B square_mw.py ../../reviews/parity/square-census.replay.jsonl)
    gp -q reviews/parity/square_saturation.gp
    python3 -B reviews/parity/square_ap_check.py reviews/parity/square-census.replay.jsonl 12
    python3 -B reviews/parity/square_steps_check.py
    gp -fq exotic/parity/square_selmer.gp

Outputs: `cube_inputs.out`, `replay_{68,181,199}.out`, `full_control_32.out`, `independent_{68,181,199}.out`, `layout_check.out`, `cube_signs.out`, `square_replay.out`, `square-census.replay.jsonl`, `square-mw.replay.out` and `square-mw.diff` (only timing lines differ), `square_saturation.out`, `square_ap_check.out`, `square_steps_check.out`, `square_selmer.replay.out`, `final_numbers.out`.

## Not checked

- The archive control rows of REPORT §2 (eight-cube grids).
- The 3-isogeny Selmer remark of REPORT §4 and its citations (Bhargava–Elkies–Shnidman, Koymans–Smith, arXiv 2604.26183).
- The primary texts of Heath-Brown II and of Monsky's appendix. The Monsky matrix was validated against PARI's 2-descent for every squarefree `n ≤ 1000`.
- The packet identity on all six transversals: I relied on its symbolic proof in `reviews/wildcard`.
- PARI's floating-point heights were used only as cross-checks; the author's certificates are exact.
