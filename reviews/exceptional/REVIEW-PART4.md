# Referee report, part 4: span-two curves through norm seven, and the repairs

**Reviewed** (commit `32d7e07`):
- [`classical/geometry/REPORT.md`](../../classical/geometry/REPORT.md), with `height_bound.py` and `boundary_certificate.py`;
- the revised [`classical/exceptional/REPORT.md`](../../classical/exceptional/REPORT.md);
- [`classical/exceptional/PART3.md`](../../classical/exceptional/PART3.md), with its scripts.

The referee is the same agent as for parts 1–3, independent of the author. My scripts in this folder have the prefix `part4_`; their output is in [`checks-part4.out`](checks-part4.out), and the replay of the author's sieve and census is in [`checks-part4-replay.out`](checks-part4-replay.out). I replayed the author's sieve from a private copy, so nothing was written into the author's folder.

## Verdict

**No significant issues found.** Every claim I was asked to check is correct as stated. The one exception is the `(2,4)` label in `REPORT.md`, which is now **too cautious**: my part-3 report re-derived the earlier-attack inputs it is conditional on.

- **Degree floor.** The universal floor rises from 24 to **27**. I checked the `(2,3,3)` obstruction step by step, including the self-fibre-product argument, and recomputed the degree budget by exhaustive enumeration.
- **The sieve.** It is sound: an eliminated triple always has a characteristic-zero witness, so a genuine curve cannot be lost.
  - "108 reference cases" is the complete list of (reference model, shift, branch) tests for a precisely stated class of directions (§3(b)).
  - **All 108 replayed with the author's code: every case reproduces its stated outcome.** The census numbers of `slope_patterns.py` also reproduce exactly.
  - I redid five cases with my own code, which enumerates every `F_p`-point of the reference curve. They agree.
  - The surviving Latin curves miss the physical chart.
- **The repairs in `classical/geometry/REPORT.md`** are all correct:
  - the Viada constants, recomputed: `ĥ < 9.04·10⁶⁴`, `h₂(S) < 20,476`;
  - the signed-support certificate, recomputed independently;
  - the birational inverse along physical curves;
  - the degree-12 example.

| Claim | Verdict | Level |
|---|---|---|
| 1a Viada constants: `ĥ(P) < 9.2·10⁶⁴`, `h₂(S) < 20,476` | **Correct as stated** | Exact rational arithmetic; recomputed independently |
| 1b Exhaustive signed boundary-support certificate | **Correct as stated** | Exact; recomputed from circulation sign vectors |
| 1c Inverse of the nine-mark map defined along every curve meeting the physical chart | **Correct as stated** | Written proof, checked |
| 1d Degree-12 non-physical curve outside `W^{oa,[6]}` | **Correct as stated** | Exact; matches my part-1 computation |
| 2 `(2,4)` labelled conditional in `REPORT.md` | **Too cautious** (see §2) | — |
| 3a `deg_L ≥ 27` for every physical span-two curve | **Correct as stated** | Written proof, checked; budget exhaustive |
| 3a' `deg_L ≥ 30` in the primary-torsion sector with degree-form minimum ≥ 3 | **Correct as stated** | Written deduction from 3b |
| 3b Exact sieve, 108 reference cases through norm 7 | **Correct as stated**, for the class in §3(b) | Exact modular sieve with a characteristic-zero witness per elimination; replayed |
| 3c What remains open up to norm 7 | **Accurately stated** | — |

## 1. `classical/geometry/REPORT.md`

**Viada constants.** The script now uses the printed factors `C₂(1) = 32`, `s·2^(N+2) = 64` and `(2·6⁶)²`. These match my reading of arXiv:1609.04615, Proposition 5.1. My [`viada_bound.py`](../nine-cell-index/viada_bound.py) gives `ĥ(P) < 10^(64.956) ≈ 9.04·10⁶⁴` and `h₂(S) < 20,475.9`. Both of the author's bounds hold. The logarithm and `π` bounds in `height_bound.py` are rigorous (series with explicit remainder, Machin's identity).

**Signed boundary supports.** `part4_boundary_budget.py` does not use the author's directed-cycle criterion. It computes the feasible sign patterns directly, as the sign vectors of integer circulations of `K₃,₃` (cycle-basis combinations with coefficients in `[−4, 4]`). The results:
- 493 feasible patterns, with boundary sizes `{0:1, 4:18, 6:48, 7:108, 8:216, 9:102}`;
- after contraction: 468 single loops, 144 double loops and 144 parallel non-loop pairs.

This is exactly the author's certificate. As the report says, it is exhaustive for the discrete step; the frozen values remain continuous parameters.

**Birational inverse along physical curves.** I checked the argument.
- At a physical point `J > 0`, `Δ ≠ 0` and no node is a root of `h`.
- After normalising the roots of `h` to `0, 1`, the identities `e₃(p) = e₃(q)` and `e₁(p) − e₁(q) = e₂(p) − e₂(q)` hold. If both differences vanished, the multisets of `p_i` and `q_j` would agree, giving a zero cell. So the denominator of the orientation inverse is nonzero on a neighbourhood.
- Root phases are then fixed by the arm matrix, which is invertible mod 3 with row sums 4, up to the weighted rescaling.
- So the inverse is regular near physical points, and the root-degree bound `deg Y₀ ≤ 8 deg_L Y` of `REPORT.md` holds for every curve meeting the physical chart. This settles the weak concern of my first report.

**Degree-12 example.** `Δ = −280,000` and the traces `−40` and `−600` (recomputed here) agree with my part-1 computation of this cross: Kummer rank 2, genus 4, degree 12, contained in an abelian-surface translate, anomalous at indices 6 and 7. The report's "not opposite traces" criterion is equivalent to the vertex condition `r ≠ 1`.

## 2. The `(2,4)` label in `classical/exceptional/REPORT.md`

The revised report calls the `(2,4)` exclusion conditional on three inputs: (i) the FourfoldSurface lemmas, (ii) the compulsory cross, (iii) the transverse pole lemma. It says (i) was never independently reviewed. That was accurate before my part-3 report. My [`REVIEW-PART3.md`](REVIEW-PART3.md) re-derived:
- (i): every packet of rank three, six distinct hyperplanes, packet dominance and moving centre, no constant slot;
- (iii);
- the parts of CrossBoundary that (ii) uses: the linear conditions on elliptic lifts, the orbit matching at zero centre, and the nonzero-centre lemma;
- the geometric steps of CrossRank (ii) itself;
- the `F₃` certificate, by brute force;
- the pencil step, which this attack reproduces.

I found no gap. **The label is therefore too cautious.** I am not aware of any remaining reason for it. Two pieces were checked in outline rather than line by line; neither is a reason to keep the label:
- the earlier attack's product argument that all rank-two packet slope spaces coincide (I re-derived its main steps);
- the pair-pencil chord formula `r(P)r(S−P) = r(S)t³`. It was kernel-checked in the earlier attack and numerically checked by its referee.

**Suggested wording:** "The `(2,4)` exclusion uses the earlier attack's FourfoldSurface lemmas, compulsory cross and transverse pole lemma, re-derived by this attack's referee ([REVIEW-PART3](../../reviews/exceptional/REVIEW-PART3.md)); Lean covers only their scalar algebra."

## 3. `classical/exceptional/PART3.md`

### (a) Degree at least 27, and at least 30 in a sector

**The `(2,3,3)` obstruction** for the reduced form `(a,b,c) = (2,−1,2)`.
- **Setup.** The degree-three rays are `(1,ζ), (1,ζ⁻¹)` with `ζ = −ω²`. Their mutual determinant has norm 3, and their determinants with every degree-two ray are units (checked in my part-3 script). After cubic rotations the packet relation is `P ± Q = [π]R + t`.
- **Plus case.** The chord cubic over `E_R` has radicand class sum `[π̄]` applied to elements of `F`, which is `O`, plus `−T`. So it is a connected étale cubic, forcing `3 | d_R`, which contradicts `d_R = 2`. Correct.
- **Minus case.**
  - `det G = 3` in the basis `(R,P)` gives `|γ|² = 3`, and `d_Q = 3` gives `Re(γπ̄) = 3`. So `γ = π` (equality in Cauchy–Schwarz).
  - The covering involution of `C → E_R` sends `(P,Q,R) ↦ (κ−Q, κ−P, R)`. Hence `f_κ(P)f_κ(Q) = 1` with `f_κ(Z) = r(Z)r(Z−κ)`.
  - The image of `C` under `(P, κ−Q)` is a component of the self-fibre product of degree 3 over `E_P`. The map from `C` is birational, since degree 3 would make `P` and `Q` parallel.
- **No such component.**
  - `κ = O` makes `R` constant.
  - `κ = ±T` gives a Galois cubic, whose self-fibre product consists of graphs.
  - Otherwise `f_κ` has degree 6 with two triple zeros and two triple poles.
    - A degree-3 first factor is impossible: an elliptic target cannot preserve a two-point zero set, and a rational target would need four totally ramified points, `8 > 6` in Riemann–Hurwitz.
    - A degree-2 first factor exists only as the translation by a 2-torsion `κ`. Here the text ("multiplies each component degree by at most two") is terse. The conclusion is right, by a parity argument: a component stable under translation by `(0,κ)` has even degree over the first factor, because that translation acts freely on its fibres, and the others come in pairs. So the degrees are 1, 2, 4.
    - An indecomposable `f_κ` has primitive monodromy of degree 6. The argument that it is doubly transitive (no subdegree 1 except the trivial one; subdegrees 2+3 would give an invariant 6-cycle, hence blocks) is correct. It also agrees with the known list of primitive groups of degree 6: `PSL₂(5)`, `PGL₂(5)`, `A₆`, `S₆`, all 2-transitive.

**Budget.** I checked the case analysis and recomputed it in `part4_boundary_budget.py` over all degree boards with sum ≤ 26.
- Form `(2,0,2)`: every board has a `(2,2,4)` or full degree-two packet (715 boards).
- Form `(2,−1,2)`, no degree 4: every board has a `(2,2,3)` or `(2,3,3)` packet, or a full degree-two row and column (6,937 boards).
- Form `(2,b,3)`: no board survives once degree-two slots are pairwise non-packet and `(2,3,3)` is excluded.
- Form `(2,b,≥4)`: at least five degree-two slots, so two share a row.

Together with the Part 2 facts (refereed), this gives **`deg_L C ≥ 27`** for every physical span-two curve, at any norm and offset.

**At least 30 in the sector.**
- A degree-form minimum ≥ 3 gives `det G ≥ 2a²/3 ≥ 6`.
- Some packet has `D_J ≤ ⌊29/3⌋ = 9`. Cauchy–Binet with the two positive eigenvalues gives total minor norm `≤ 81/24 < 4`, so all nonzero minors are units. That is a tested reference: three-unit or repeated with unit ratio.
- Reduced entries have norm `≤ 39/6 < 7`.
- Primariness of the offsets does not depend on the pivot, because `F` and `E[2]` are `R`-submodules.
- **Correct, in the sector:** primary torsion offsets and degree-form minimum ≥ 3.

### (b) The exact sieve

**What a reference case is.** A reference case is a triple:
- a reference model, i.e. the local form of one packet in the coordinates of a unit pivot of that packet. There are ten models:
  - mixed `U, V, U+V+τ`;
  - all-same `U, V, τ−U−V`;
  - repeated `U, ±U+τ, V`;
  - `U, V, ±[2]U−V+τ`, with the undoubled members of equal sign;
  - `U, V, [±π]U−V+τ`;
  - repeated `U, [α]U+τ, V` for `α = ±2, ±π`;
- a primary shift `τ`, in `F` or in `E[2]`;
- a branch, where the reference curve splits (all-same `j = 0,1,2`; doubled-plus `j = 0,1,2`).

The count is `7 + 19 + 7 + 5 + 7 + 21 + 14 + 28 = 108`, after dropping the two empty charts at each of `τ = O` for all-same `j = 0` and repeated-minus. The script's loop structure matches this.

**The class for which the 108 are complete:**
- saturated rank-two directions with a presentation whose entries have norm ≤ 7;
- having **some packet** that, in the coordinates of one of its own unit pivots, has one of the ten forms above;
- with the seven split offsets (relative to that pivot) wholly in `F⁷` or wholly in `E[2]⁷`.

It is complete because the pivots are all unit-determinant pairs from the norm-7 box (433 classes up to the norm-preserving column operations). Every row of such a direction lies in the transported box, and every shift in the primary menu is tested. The class **excludes** directions with no packet of a tested form (in particular no unit pivot anywhere), other local words, mixed `E[6]` offsets, and nontorsion offsets.

**Soundness.** I checked `reference_sieve.py`, `pivot_boxes.py`, `pivot_sieve.cpp` and `pivot_certificate.py`.
- *Sample points.* Each sample is a smooth `F_p`-point of the reference curve:
  - nonzero derivative sum in the three-direction models;
  - nonzero `V`-derivative in the repeated models;
  - for split references, a point on the selected branch, fixed by the exact chord value, where only that branch passes.
- *Hensel lifting.* At a good split prime (`p ≡ 1 mod 6`, `p ∤ 6`), each sample lifts to a point of the characteristic-zero component. Torsion, `[ω]` and the group law reduce correctly.
- *No loss of curves.* A packet identity on that component evaluates to zero at the lift, hence to zero mod `p`. The pair join in C++ handles readings `0`, `∞` and `1` homogeneously, and the zero/pole loop covers both of the first two samples. Survivors are rechecked at further primes and then decided exactly. So a real curve is never lost at the chosen primes.
- The irreducibility statements the soundness needs hold:
  - the mixed curves by my part-3 monodromy check;
  - the repeated curves by a simple zero of `ρ − 1`, which I checked;
  - the chord-cubic references by connected étale covers.

**Replay.**
- The author's certificate for all 108 cases, run from a private copy: **every case passes `check_sector`.** That is, only the literal reference triple and its inverse for the three-direction models, and only pivot-slope candidates for the repeated models. The survivor counts per case match `PART3.md` (two per shift; four per nonzero flex shift for repeated plus).
  - I ran it twice. First from the working-tree copy, which the author has since refactored to add an `E[6]` menu; for `F` and `E[2]` its shift maps are identical. Then from the exact scripts of commit `32d7e07`: all 108 cases pass, with per-case summaries identical to the first run.
- The branch-assignment scripts (`same_sign_components.py`, `double_components.py`) and `ramified_two_genus.py` reproduce the stated branches and the genus 7.
- **Own redo** (`part4_reference_check.py`, my own group law and labels, every `F_p`-point of the reference curve at `p = 727`):
  - rainbow at `τ = O, T, T₂` and `[π]U−V`: only the literal reference triple and its inverse survive, modulo independent cubic rotations;
  - repeated plus at `τ = T`: four survivors, all using only the two pivot slopes.

  This matches `PART3.md`.

**The Latin survivors miss the physical chart.** Each colour class is a perfect matching of `K₃,₃`, so its edges pairwise share an additive axis. A colour has equal readings, while physical readings on an axis are distinct. The six-sign matching argument that forces a Latin grid is correct.

### (c) What remains open up to norm 7

The report states it correctly:
- directions with no packet of a tested local form, including all those without a unit pivot; the census shows that `5,859,792` labelled norm-one assignments survive the repeat restriction without an all-unit reference;
- the other sign pattern of the norm-4 word, and words with other coefficients;
- mixed `E[6]` offsets (the classes `4` and `−27`);
- moving (nontorsion) offsets, which need a relative fibre-dimension calculation.

I reran the census in `slope_patterns.py`. It reproduces every number in PART3 §1: the ray pools 8/20/44/128; the equality patterns and their orbits (26, 96, 110, 52, 14, 2, 1); the 8,202 patterns and 175 orbits after the repeat test; and the 6,792,480 and 5,859,792 labelled norm-one assignments.

## 4. Which span-two statements hold for every curve

**Valid for every physical span-two curve, at any norm and any offset** (usable in `explicit-habegger`):
1. All nine coordinates move. Every packet has slope rank two. Genus is at least 2 and each `d_i ≥ 2`. (REPORT §4; refereed.)
2. **`deg_L ≥ 27`**. (PART3 §3; refereed here.)
3. At least three projective slopes, and no cross with four parallel arms. (PART2 §1; refereed.)
4. **Repeat restriction:** if a slope repeats in two packets, the singleton slopes of those packets agree. (PART3 §1; checked here.)
5. In a reduced basis of the degree form, `N(a_ij) ≤ 3d_i/(2a) ≤ (3/4)d_i`. For each packet, `Σ N(det) ≤ D_J²/(4 det G)`.
6. The packet facts: parallel slots force divisibility by 3; a mixed unit relation has minority degree ≥ 6; an all-same unit relation with a basis pair has degree ≤ 2. For the form `(2,−1,2)`, no two perpendicular full degree-two packets.
7. The root curve satisfies `deg Y₀ ≤ 8 deg_L Y`, the genus bound follows, and the inverse is regular along the curve. (Stage 0 §2, REPORT §5.)

**Valid only in restricted sectors:**
- **Primary torsion offsets only:** three identical rows on a matching give no physical point (pointwise; PART3 §1).
- **The sieved class of §3(b) only:** no physical span-two curve, and every positive-dimensional fibre is Latin (or two-slope for repeated references).
- **Primary torsion offsets and degree-form minimum ≥ 3:** `deg_L ≥ 30`.
- **The Latin direction `(U, V, U+V)` and the 2,568 catalogue:** the six curves of genus 0, 2, 4 on the root variety (part 3).

## 5. Findings

**(a) Clear defects:** none.

**(b) Fixable gaps:**
1. Lift the "conditional" label on `(2,4)` (wording in §2).
2. Add the parity argument in PART3 §3, degree-two first factor: a component stable under translation by `(0,κ)` has even degree.

**(c) Weak concerns:**
1. The Singular genus calculations for the norm-3 words were not replayed (Singular is not available here). They concern curves that miss the physical chart, so no exclusion depends on them.

**(d) Optional:** none.

## Paste-ready README statements

- **Refereed.** Every physical span-two curve on the nine-mark fourfold has degree at least 27 in the product principal polarisation and uses at least three projective slope directions, at any coefficient norm and any offset.
- **Refereed.** In the primary-torsion sector, with degree-form minimum at least 3, the degree is at least 30.
- **Refereed.** Exact sieve through entry norm 7 (108 reference cases, characteristic-zero witnesses). Covered: directions with a packet of one of ten local forms in a unit pivot, with split offsets wholly in `F⁷` or `E[2]⁷`. Every positive-dimensional fibre is Latin or two-slope, and none meets the physical chart. Open up to norm 7: directions with no such packet (including no unit pivot), other local words, mixed `E[6]` offsets and moving offsets.
- **Refereed.** The index-6 trimming (only curves of span two or three through physical points) uses the earlier attack's FourfoldSurface lemmas, compulsory cross and transverse pole lemma, re-derived by this attack's referee.
- **Refereed.** Stage 0 repairs: rank-one packet bound `ĥ < 9.2·10⁶⁴` (Viada normalisation), `h₂(S) < 20,476`, the exhaustive signed boundary-support certificate, and the birational inverse along every curve meeting the physical chart.

## Not checked

- The Singular genus runs for the norm-3 words.
- The all-same and doubled models in my own code (covered only by the author's replay).
- The working-tree changes made after `32d7e07`: the `E[6]` menu, the optimised C++ join and `PART4.md`.
- The `explicit-habegger` reports themselves.

## Reproduction

Run from this folder with a Python 3 that has SymPy and NumPy. The two scripts take about 1 minute and under 2 seconds respectively. The author's replay needs `g++`; run it from a copy of `classical/exceptional`, because it creates a temporary directory there. It takes about 45 minutes.

```sh
nice -n 19 python3 -B part4_reference_check.py 700
nice -n 19 python3 -B part4_boundary_budget.py
```
