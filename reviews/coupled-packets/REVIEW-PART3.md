# Referee report: coupled packets, Part III (`classical/coupled-packets/PART3.md`, commit `0323784`)

Independent referee: the same referee as for Parts I and II. Read-only on the author's folder; nothing outside `reviews/coupled-packets/` was modified. My scripts have the prefix `part3_` and their outputs are in [`out/`](out/). Binaries and large intermediates were kept outside the repository. Machine rules were observed; one run started above the load limit was stopped and restarted later.

## Verdict

**No significant issue found in PART3.** The three exclusions hold as stated:

- torsion-free, Δ ≤ 7, word bound two;
- torsion-free, Δ ≤ 3, arbitrary words;
- any marked torsion, Δ ≤ 2.

**The new input is used exactly as far as it reaches.** The Lean theorem `mark_ne_neg` excludes exact opposite marks, and nothing else. PART3 removes exactly those: labels `v_i = −v_j` without torsion, and `v_i = −v_j` with `t_i + t_j ≡ 0` with torsion. Equal marks stay.

**The old enumerator still runs, and agrees.** For Δ = 3, …, 7 the new orbit sets equal the old corrected sets restricted to arrays with no opposite pair, exactly. The same holds for the local survivor sets at every Δ = 6, …, 11.

**The two new certificates for Δ = 6, 7 are proofs.** They are the first-order test for non-flex order-three reductions and the 11-adic lifting argument. I re-derived both and independently checked their finite inputs at p = 11.

**I re-ran the pipeline for Δ ≤ 7, and every count matches.** My own no-opposites enumeration at Δ = 4 gives **exactly the same 11,938 orbits**, compared set for set. The author's Δ = 5 comparison against my keys also re-runs.

**Torsion at Δ = 2 is confirmed.** It reproduces in full: 459 → 11 → 0 for order two, 20,092 → 0 for order three. I checked all 11 Hensel certificates independently, and the author's independent calibration slices (63,976 and 174,486 arrays) agree on re-run.

**§4 is correct.** `Δ ≤ 109` is exact, the family is as stated, and so is the `⌊200C/√3⌋` implication. One wording point: the ATTACK_LOG says the family satisfies "every scalar constraint known", but it violates the refereed gram-cone inequality `h < q_row + q_col + 4.669`. A centred variant (§4) satisfies all of them with Δ unbounded, so the conclusion stands.

## Per-claim table

| Claim | Verdict | Level |
|---|---|---|
| 1. New input; branches removed; old enumerator agrees | Correct: removal is exactly what `mark_ne_neg` licenses; old and new agree on the no-opposite restriction | Input: **Lean**. Removal: written, refereed. Agreement: computed, refereed |
| 2a. Torsion-free, Δ ≤ 3, arbitrary words | Correct (two-line consequence of the Part I caps) | Written proof, refereed |
| 2b. Torsion-free, Δ ≤ 7, word bound two | Correct; pipeline re-run, the two new certificates are proofs | Computer-assisted, refereed; conditional on the Prior inputs and PARI bounds |
| 2c. Any marked torsion, Δ ≤ 2 | Correct | Computer-assisted, refereed; same conditions plus Olson |
| 2d. Undecided 831, 58, 863, 64 at Δ = 8–11 | Not re-derived; not claims of exclusion | Computed by the author |
| 3. Torsion Δ = 2 enumeration and completeness | Correct; calibration cross-check reproduced | Computer-assisted, refereed |
| 4. `Δ ≤ 109`; family; `q/μ ≤ C ⇒ Δ ≤ ⌊200C/√3⌋` | Correct as scoped (lattice data); log wording (b1) | Exact computation, refereed |
| 5. Inputs and labels | Correct and complete | — |

## 1. The new input and the removed branches (claim 1)

**What the theorem says.** `EffectiveHeights.CubeGrid.mark_ne_neg` (`EffectiveHeights/CubeCellMarks.lean`, l. 147) is kernel-checked; the audit lists only `propext`, `Classical.choice` and `Quot.sound`. It states that for any rational additive cube board with all roots nonzero, any common scaling `s ≠ 0`, and any two cells `a, b` (including `a = b`), the marks satisfy `P_a ≠ −P_b`.

The proof shows `y_a + y_b ≠ 0`. Off an additive axis this is the packet identity `y_a + y_b = −8c³`. For a common axis, an abscissa collision would make a nonzero cube gap a cube, which Fermat at exponent 3 forbids (`nonzero_cube_gap_not_cube`). Positivity and distinctness are not needed. The theorem is stronger than Part I's collision lemma: on rational boards with distinct axis levels there are no abscissa collisions on an additive axis at all.

**What it licenses.**

| Setting | Excluded | Not excluded |
|---|---|---|
| Torsion-free marks (label determines point) | exactly the labels `v_i = −v_j` | equal labels: one equal pair stays, in the unique possible nonscalene packet, as PART3 says |
| With marked torsion, labels `(v, t)` | exactly `v_i = −v_j` with `t_i + t_j ≡ 0 (mod m)` | the non-cancelling pairs `v_i = −v_j`, `t_i + t_j ≢ 0` |

PART3 §1 states both rows correctly, including "with torsion this test excludes exact opposites only".

**In the code.**

- `bounded.cpp` with `-DCUBEGRID_NO_OPPOSITES` rejects a candidate equal to the negative of any placed label. Equality is untouched.
- `torsion_no_opposites.cpp` rejects `p.v = −q.v` exactly when `t_p + t_q ≡ 0` (`shift_signs` returns 0). For the other pairs it imposes sign rules:
  - order two: the translate flips the ordinate sign;
  - order three: the aligned pair `P, P+T` has signs `(−, +)`, and `P, P−T` has `(+, −)`. I re-derived this from `w(P+T) = 1/(1 − w(P))`: positivity needs `0 < w(P) < 1`, so `y(P) < 0`, and then `w(P+T) > 1`, so `y(P+T) > 0`;
  - for opposite free labels the earlier mark is negated first.

  Equal marks are kept, both negative.

**Which branches are removed.**

- Part I: the six short-word Cayley cases all contain two opposite pairs and go.
- Part II: the axis-placement and opposite-sign ties go.
- Part II §3 at Δ = 1: the "one duplicate plus two inverse pairs" branch goes. Without exact opposites there are at most 3 × 2 = 6 distinct points, against the 8 required.

The argument for that last count is correct. Over each unoriented free label there are at most two physical inverse classes, because a C₃ orbit has at most two physical lifts, and each class now contributes one point.

**The old enumerator and agreement.** The old enumerator stays runnable: without the flag `bounded.cpp` is the repaired Part II code. I ran both on the same input. For every Δ = 3, …, 7 the new orbit set equals the old orbit set restricted to arrays with no opposite pair, line for line:

| Δ | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|
| new orbits | 0 | 11,938 | 1,134 | 120,817 | 27,274 |
| old orbits | 6 | 48,247 | 4,778 | 200,720 | 36,884 |
| old orbits with no opposite pair | 0 | 11,938 | 1,134 | 120,817 | 27,274 |

For the local stage at Δ = 6, …, 11, the fresh local survivor sets equal my earlier corrected local sets (from the Part II review) restricted to arrays with no opposite pair, exactly:

| Δ | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|
| old local | 6,753 | 965 | 89,234 | 10,583 | 65,434 | 4,607 |
| new local = old without opposites | 3,694 | 616 | 55,218 | 9,366 | 51,013 | 3,611 |

The orbit counts at Δ = 8–11 (1,874,172; 89,116; 1,660,003; 160,388) also reproduce. PART3's statement "the fresh local sets at all eleven determinants were checked to equal the no-opposite restriction of the old local sets" is therefore confirmed.

## 2. The ranges and the new certificates (claim 2)

**Torsion-free, Δ ≤ 3, arbitrary words: correct, by a two-line proof.** At most one equal pair means at least 8 distinct points among the nine marks. Without opposites, distinct points of a torsion-free group have distinct unoriented labels. Part I's label caps (3, 5, 7 at Δ = 1, 2, 3) are refereed and were reproduced twice, so 8 labels never fit. The run `bounded -DCUBEGRID_NO_OPPOSITES 3 3 3` also gives 0 orbits, which I reproduced.

**Torsion-free, Δ ≤ 7, word bound two: correct.** I reran the full pipeline from the committed sources for Δ ≤ 7. The stages are `bounded -DCUBEGRID_NO_OPPOSITES`, local screen, real-log, the Part II Cayley stage, then `formal_boundary` on the undecided:

| Δ | Orbits | Local | Real | Part II Cayley | After nonflex refinement |
|---:|---:|---:|---:|---|---:|
| 4 | 11,938 | 28 | 0 | — | 0 |
| 5 | 1,134 | 1 | 0 | — | 0 |
| 6 | 120,817 | 3,694 | 27 | 2 multiples, 25 undecided | 2 |
| 7 | 27,274 | 616 | 7 | 1 doubling, 6 undecided | 0 |

Every number agrees with PART3. In the refinement log, 23 of the 25 at Δ = 6 and all 6 at Δ = 7 fail at p = 5. The two Δ = 6 arrays left are the two of §2.2: same orbit keys, checked by `transverse_boundary.py`.

**§2.1, nonflex order-three refinement: a proof.** I re-derived each step:

- On the nonsquare unit model the order-3 points are `x³ = −4B, y² = −3B`, which are F_p-rational because `−3` is a nonsquare for `p ≡ 2 mod 3`.
- The homogeneous packet trace is `−8B` (equal signs) or `4B` (mixed signs) for three finite points of this subgroup. With two identities it is also nonzero. So the only footprints are all-`O`, or `O` together with a pair `F, −F`.
- For the pair, `dy/dℓ = 3x²` is the same unit at `F` and `−F`.
- The packet identity gives `y_a + y_b = −(B + y_a y_b)/y_c = O(z_c³)`, and `B + y_a y_b ≈ 4B ≠ 0`. So the two leading forms sum to zero, with one common slope for all packets after subtracting the Hensel lift of `F`.

`formal_boundary.cpp` implements exactly this. Its order-3 branch on the square model stays with Part II's flex test, which is correct.

**§2.2, the lifting argument for the two Δ = 6 arrays: a proof**, conditional on its finite footprint inputs, which I confirmed independently. The first packet gives `w(X+W)/w(X) = w(ε[2]W)`; the right side is `1 + (valuation exactly 3v(t))` at 11, since 2 and 8 are units. The three cases:

- **`X` finite nonflex.** `d log w/dℓ = −2/x³ · 3x² = −6/x` is a unit, so the left side is `1 + (valuation v(t))`.
- **`X` reducing to `O`, with `W` deeper.** By the integral formal group law and `w − 1 = −2z³(1 + O(z³))`, the left side is `1 + (valuation 2v(s) + v(t) < 3v(t))`.
- **`X` reducing to a flex.** On `y² = x³ + 1` one has exactly `w = u⁻³` with `u = x/(y+1)^{2/3}`. The ratio `u(X+W)/u(X)` is a unit of `Q₁₁`: its cube is `w(ε[2]W)⁻¹ ≡ 1`, and cube roots of 1-units are unique for `p ≠ 3`. So `u(X+W) − u(X)` would have valuation ≥ `v(u(X)) + 3v(t) > v(t)`, against the unit derivative of the local coordinate `u`. In the bad models with `e = 2, 4` the ratio is still a unit, as the text says.

Each case contradicts `W ≠ O`, so both arrays are excluded.

**Finite inputs, checked independently** ([`part3_boundary_check.py`](part3_boundary_check.py), [output](out/part3_boundary_check.txt)). With my own group law and local tests at 11, for both values of `ε`:

- every admissible assignment has `W̄ = O` and `X̄ ≠ O`;
- the only all-formal slope is `(1:0)`, so `W` is strictly deeper than `X`.

That is 20 good-model assignments: their 18, plus two flex assignments I keep under the weaker homogeneous test. There are also 3 small-image assignments and 1 formal slope.

**Independent enumeration (the cross-check rule).** PART3 compares its Δ = 5 orbits with my Part II independent keys restricted by a wedge test: 1,134 = 1,134. I re-ran that comparison (`check_part3_enumeration.py ordinary`: all 1,134 keys agree). I also ran my own enumeration with the no-opposites rule written from the definition: [`part3_independent.py`](part3_independent.py), [output](out/part3_independent_D4.txt). It was written from the definitions with no shared screening code, and gives **11,938 orbits at Δ = 4, identical set for set to `bounded -DCUBEGRID_NO_OPPOSITES`** ([comparison](out/part3_compare_D4.txt)); 15,630 orbits before the sign screen. The run took 1.9 h with 3 Python workers; Δ = 6 with this implementation would take much longer, and I did not run it. With Δ = 4 (mine) and Δ = 5 (the author's comparison against my Part II keys), the proof-carrying ordinary enumerator is cross-checked on two determinants. Combined with the exact agreement of old and new runs on the no-opposite restriction at Δ ≤ 7 (§1), and with the exhaustive Part II screen comparison, I consider the Δ ≤ 7 enumeration complete.

**Δ ≥ 8: scope.** The undecided counts 831, 58, 863 and 64 are not claims of exclusion. They rest on restricting previously verified Part II real and Cayley outputs, plus the refinement. I did not re-derive them: they are stages costing hours on 55,218 boards at Δ = 8. The orbit and local counts at Δ = 8–11 do reproduce; see §1.

## 3. Torsion at Δ = 2 (claim 3)

**Enumeration design: correct.** I read `torsion_no_opposites.cpp` against the definitions.

- **Charts and pivots.** The three index-two Cramer charts, with pivots in cells `(0,1)` and `(0,4)`, are as in Part II. Pivot offsets are minimal in their gauge class (lifts of the two basis vectors changed by torsion), and independence of the pivots modulo `m` is not required.
- **Sign screen.** The 34 sign masks are the empty set plus all nonempty subsets of single additive axes. That is the complete list of lower ideals meeting each packet at most once, now that no smallest-axis condition is needed. With order three only the 6 full lines remain, since `D > 0`.
- **Equality and opposites.** An equal pair must share a packet and both members are negative. Exact opposites are rejected; non-cancelling pairs get the sign rules checked in §1.
- **Words and local tests.**
  - Word types use the torsion target, and A is impossible with order three.
  - At 5, 11, 17 and 23, images larger than the torsion subgroup use the homogeneous trace.
  - Small images use the Part II first-order conditions, adding the torsion offsets to the reductions but not to the leading forms. A rational torsion lift has formal log zero.
- **Deduplication.**
  - It uses the first unimodular pair under each of the 72 symmetries. One always exists, since the gcd of minors from {0, ±1, ±2} is 1.
  - The offsets of that pair are gauged to zero.
  - Boards whose offsets all vanish (really torsion-free) are dropped.

  Keys are not identified under `T ↦ −T`. This can only inflate orbit counts and does not affect completeness.

**Δ = 1.** The code prints zero without searching. That is justified by the pigeonhole count of §1: at most 6 distinct points, fewer than 8.

**Counts, re-derived now:**

| Order | After first-order tests | Orbits | Real survivors | Final |
|---:|---:|---:|---:|---:|
| 2 | 47,272 (17,248 + 17,248 + 12,776) | 459 | 11 | 0, by 11 Hensel certificates |
| 3 | 1,270,996 (467,076 + 467,076 + 336,844) | 20,092 | 0 | 0 |

Peak memory was 20 MB and 60 MB. I did not rerun the "before first-order tests" counts (15.9 and 30.1 million); they carry no proof.

**The eleven order-two survivors: Hensel argument confirmed.** The argument itself is standard:

- the residue disc of `(U, V)` around the rational torsion lift is parametrised by two formal parameters in `5Z₅`;
- the six packet equations are integral power series vanishing at the origin;
- two of them have a unit Jacobian, so the origin is their only common zero in the disc;
- hence `U` and `V` would be torsion.

The finite inputs are checked independently ([`part3_torsion_check.py`](part3_torsion_check.py), [output](out/part3_torsion_check.txt)). My own enumeration of footprints at 5, covering both unit classes and the small images (the bad model `e = 3` has the same small images), finds for every survivor exactly two footprints, both on the square model. The lift to `E₁(Q)_tors = ⟨(2,3)⟩` satisfies all six packet equations exactly, and the minor 216 is a unit at 5. This matches `torsion_residues.py`.

**Completeness (the cross-check rule).** The author's calibration is a separate Python implementation (`check_part3_enumeration.py`), sharing no screening code with the C++ enumerator. It covers:

- one chart (`h = 2, b = 1`), the adjacent pivot, and p = 5;
- sign masks rebuilt from the definition of lower ideals;
- its own word classification, finite-field groups and pair rules.

It reproduces the exact sets of **63,976** order-two and **174,486** order-three marked arrays, which I re-ran. Both implementations come from the same author and share the stated rules: the C₃ sign rule and the first-order tests. I checked those rules by hand in §1 and §2.1. This meets the rule on independent cross-checks for a small range.

## 4. Section 4: the favourable sector and the family (claim 4)

Script: [`part3_planar.py`](part3_planar.py), written independently of `favourable_minor.py`. [Output](out/part3_planar.txt).

**Δ ≤ 109: confirmed.** Setup: Gauss-reduced form `a² + 2tab + sb²` with `|t| ≤ 1/2` and `s ≥ 1`, minimum normalised to 1. Every coordinate is ≤ 11, since `Q ≥ a² − |ab| + b² ≥ 3·max(a², b²)/4`. For a fixed pair, `Q` increases with `s`, so `s = 1` is optimal. The feasible `t` then form an intersection of two open half-lines with `[−1/2, 1/2]`, decided in exact rationals.

Results:

- The maximum pair determinant is exactly **109**, witnessed by `±(11, 7), (−3, 8)` at `t = −49/100`.
- A grid over `s ∈ [1, 2]` and `t ∈ [−1/2, 1/2]` finds no pair with determinant ≥ 110.
- The nine quoted vectors all have height < 97 at `t = −49/100, s = 1`.
- Each packet word is a signed pair determinant divided by a gcd, so word sup-norms are ≤ 109 too.

The sharpness is, as stated, for the metric hypotheses alone.

**The family `v_ij = (1, N(3i+j+1) + [i = j = 0])`: confirmed.** For every `N = 2, …, 40`:

- `μ = 1` and the vectors generate Z² (differences `(0, N−1)` and `(0, N)`);
- `h = 1 + 81N²`, `q_row = 4N²`, `q_col = 36N²` (largest height of a difference within an additive row or column, as defined in the gram-cone Part 5 review);
- `Δ = 8N − 1`;
- the nine vectors are distinct and contain no opposite pair;
- `h/q_row < 100`, `h/q_col < 100` and `q ≥ 1/2` hold.

The additive diagonal `i = j` is a packet (constant `i − j`). Its primitive word is `±(4N, −(8N−1), 4N−1)`, as stated.

**Scope.** These are lattice data with the Euclidean form standing for the height pairing, not boards. PART3 says so ("It makes no claim to a semi-magic cube square"). The implication "`q/μ ≤ C` on one axis ⇒ `Δ` and every word ≤ ⌊200C/√3⌋" is correct: `h/q < 100` and `q/μ ≤ C` give `h/μ < 100C`, and Hermite gives `Δ ≤ 2h/(√3μ) < 200C/√3`.

**One weak point (c1).** The quoted family **violates** the refereed gram-cone Part 5 inequality `h < q_row + q_col + 4.669`: here `81N² + 1 > 40N² + 4.669`. PART3 itself only claims that the family satisfies `h/q < 100` and `q ≥ 1/2`, and that is true.

The ATTACK_LOG line goes further: it says the data "satisfy every scalar constraint known". As written, that is false for this family. The conclusion survives with a centred variant, which I verified for `N = 2, …, 40`:

- `v_ij = (1, a_i + b_j)` with `a = (−N, 0, N)` and `b = (−(3N+1), 0, 3N+1)`;
- distinct labels, no opposites, generates Z², `μ = 1`;
- `h/q < 100` on both axes and `q ≥ 1/2`;
- `h < q_row + q_col + 4.669`, and also `h < 11.338·max q`;
- `Δ = 8N + 2`, unbounded.

## 5. Inputs and labels (claim 5)

| Input | Where used | Label in PART3 | Correct? |
|---|---|---|---|
| Six-shape theorem (earlier attack) | at most one equal pair; A/C opposite-parity rules | named | yes, Prior |
| Scalene rank-one classification (earlier attack) | a rank-one packet needs a repeat | named | yes, Prior |
| Packet-plane identity classification, Parts I–II Cayley certificates | allowed words; final certificates | named | yes, refereed here |
| Fermat at exponent 3 | Part I; also inside the Lean proof | named | yes |
| Olson's torsion classification | torsion orders 1, 2, 3 on positive-rank twists | named | yes, published |
| PARI 2-descent upper bounds (Part II, incl. `y² = x³ − 48`) | final Cayley certificates | named | yes. These are computational inputs; I re-ran them in the Part II review |
| `CubeGrid.mark_ne_neg` | removal of exact opposites | "kernel-checked" | yes: Lean, axioms `propext`, `Classical.choice`, `Quot.sound` |

The link to `reviews/programme-b/REVIEW-PART5.md` is to the human-readable account. The Lean statement is the authority, and it says what PART3 uses.

## 6. Findings

### (a) Clear defects

None found, in the mathematics or in the code paths that carry the three exclusions.

### (b) Fixable gaps

- **(b1) The ATTACK_LOG overstates the family.** It says the family of lattice data "satisfy every scalar constraint known". The quoted family violates the refereed gram-cone Part 5 inequality `h < q_row + q_col + 4.669`. PART3 §4 and the README row are scoped correctly (only `h/q < 100` and `q ≥ 1/2`).

  **Repair:** either scope the log line in the same way, or use the centred variant of §4, `v_ij = (1, a_i + b_j)` with `a = (−N, 0, N)`, `b = (−(3N+1), 0, 3N+1)`, `Δ = 8N + 2`. That variant satisfies the gram-cone inequality as well, and the conclusion ("no finite run can finish without a ratio bound") stands.

### (c) Weak concerns

- **(c1)** The Δ ≥ 8 "undecided" counts (831, 58, 863, 64) were produced by restricting earlier outputs. I did not re-derive them. They are not claims of exclusion.
- **(c2)** Torsion orbit keys do not identify `T ↦ −T`, so the orbit counts 459 and 20,092 may count some arrays twice. This has no effect on completeness.
- **(c3)** In the torsion branch rule, typed packets must share type and orientation. That does not enforce "at most two A packets". It is a weaker cut, so it is sound.
- **(c4)** The author's own cross-checks cover Δ = 5 (ordinary) and one chart, pivot and prime (torsion). That is a small range, as the rule asks. My ordinary check at Δ = 4 adds a second Δ. Nobody independently re-enumerated the torsion search beyond the calibration slice.

### (d) Remarks

- The Lean theorem is stronger than Part I's collision lemma: there are **no** abscissa collisions at all on rational boards. Part I §1's "at most one collision per additive family, on its smallest axis" could carry a one-line pointer to it.
- §2.2 can be shortened. On `y² = x³ + 1`, `w = u⁻³` exactly near the flex, which makes the flex case a one-line valuation comparison.

## 7. README

**Paste-ready row:**

> | I | Rank 2, exact exclusion, third report. New input: no two cell marks of a rational cube board are opposite (`CubeGrid.mark_ne_neg`, Lean). Excluded: marked rank two with torsion-free marked group and pair determinant `Δ ≤ 7` when every rank-two packet's primitive word has sup-norm ≤ 2; torsion-free with `Δ ≤ 3` and arbitrary words (two-line consequence of the Part I label caps); any marked torsion with `Δ ≤ 2` and arbitrary words. `Δ = 6, 7` are closed by a new first-order test for non-flex order-three reductions and a 11-adic lifting argument; torsion at `Δ = 2` by real tests and 11 two-variable Hensel certificates at 5. Undecided at word bound two: 831, 58, 863, 64 orbits at `Δ = 8, 9, 10, 11`. In the sector `h/μ < 97`, `Δ ≤ 109` and packet words ≤ 109 (exact; sharp for the metric alone). The scalar bounds `h/q < 100`, `q ≥ 1/2` (and `h < q_row + q_col + 4.669`) do not bound `Δ` (explicit lattice data, not boards); a uniform exclusion needs a bound `q/μ ≤ C` on one axis or a structural obstruction | **Refereed** (computer-assisted; conditional on the two earlier-attack inputs, Olson's classification and PARI 2-descent rank bounds; enumerations cross-checked independently at `Δ = 4, 5` and on a torsion calibration slice) | not used | [`classical/coupled-packets/PART3.md`](classical/coupled-packets/PART3.md), [`reviews/coupled-packets/REVIEW-PART3.md`](reviews/coupled-packets/REVIEW-PART3.md) |

**Statements safe to put in the README, with evidence level:**

1. No two cell marks of a rational additive cube board with nonzero roots are opposite, on any common scaling. **Lean-verified.**
2. For a positive rational square of nine distinct cubes whose marks generate a torsion-free group of rank two, `Δ ≥ 4`, whatever the words. **Written proof, refereed:** Part I label caps plus statement 1.
3. Under the same hypotheses, if every rank-two packet word has sup-norm ≤ 2, then `Δ ≥ 8`. **Computer-assisted, refereed;** conditional on the earlier attack's six-shape theorem and scalene rank-one classification, and on PARI 2-descent rank bounds.
4. For any marked torsion, rank two forces `Δ ≥ 3`. **Computer-assisted, refereed;** same conditions plus Olson's classification.
5. In the sector `h/μ < 97`, `Δ ≤ 109` and every packet word has sup-norm ≤ 109. **Exact computation, refereed;** metric hypotheses only.
6. The inequalities `h/q < 100`, `q ≥ 1/2` and `h < q_row + q_col + 4.669` admit lattice data with distinct, non-opposite labels and unbounded `Δ`. **Exact computation, refereed;** lattice data, not boards.

## 8. What I did not check

- The Δ = 8–11 real, Cayley and refinement stages, and their undecided counts.
- The "before first-order tests" torsion counts.
- An independent torsion enumeration beyond the author's calibration slice.
- The Lean proof itself: I read the statement and the axiom audit; the kernel check is the evidence.
- The Programme B Part V review, beyond locating the theorem it cites.

## 9. Reproduction

From `reviews/coupled-packets`, with `$BIN` a scratch directory and `$PART3 = ../../classical/coupled-packets`. Peak memory stays below 100 MB everywhere.

~~~sh
c++ -O3 -std=c++17 -DCUBEGRID_NO_OPPOSITES $PART3/bounded.cpp -o $BIN/bounded_new
c++ -O3 -std=c++17 $PART3/bounded.cpp -o $BIN/bounded_old
for d in 3 4 5 6 7; do $BIN/bounded_new $d 2 $d > $BIN/boards-$d; $BIN/bounded_old $d 2 $d > $BIN/old-$d; done
# compare: new orbit lines == old orbit lines without an opposite pair (Delta 3..7)
python3 -B part3_independent.py 4 3        # independent Delta = 4 keys
python3 -B part2_compare_counts.py 4 out/part3_independent_D4.keys $BIN/boards-4
python3 -B part3_boundary_check.py         # p = 11 footprints of the two Delta = 6 arrays
python3 -B part3_planar.py                 # Delta <= 109 and the two families
python3 -B part3_torsion_check.py < t-real-2   # the eleven order-two survivors (from torsion_real.py)
~~~
