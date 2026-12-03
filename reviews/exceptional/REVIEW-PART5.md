# Referee report, part 5: review of the author's `PART4.md` (mixed torsion and the remaining span-two directions)

**Reviewed** (commit `4911d3e`):
- [`classical/exceptional/PART4.md`](../../classical/exceptional/PART4.md), with `sector_bounds.py`, `physical_direction_test.py`, `pivot_certificate.py` (and `reference_sieve.py`, `pivot_boxes.py`, `pivot_sieve.cpp`) and `nonunit_certificate.py`;
- the edits to [`REPORT.md`](../../classical/exceptional/REPORT.md) and [`PART3.md`](../../classical/exceptional/PART3.md) since `fe76ecc`.

The referee is the same agent as for parts 1–4, independent of the author. My scripts have the prefix `part5_`; their output is in [`checks-part5.out`](checks-part5.out). The replay of the author's certificates is in [`checks-part5-replay.out`](checks-part5-replay.out). I ran the author's scripts from a private copy of the reviewed commit, so nothing was written into the author's folder.

## Verdict

**No mathematical errors found. One claim is not covered by the computations the report lists; I ran the missing cases and they pass.**

- **§2 (degree, genus, field, stabiliser).** Every bound is correct and re-derived below. The stabiliser statement in quotient form is new and correct. The rank-three referee's argument is used only within its proved scope. Triviality of the stabiliser in torsion fibres is honestly left open.
- **§3 (sector `h/μ < 97`).** All constants are recomputed and correct: `|A_ij| ≤ 11`, `S < 254,043`, `deg_L C ≤ 508,084`, field degree `≤ 18,817` over `Q(E[6])` and `≤ 112,902` absolute. The five-occurrence argument is confirmed by exhaustive enumeration.
- **Certificates at norm ≤ 7.** All of the author's listed runs were replayed from the commit, and every one reproduces its stated outcome:
  - 62/62 `G⁷` unit-pivot tests;
  - 94/94 full-menu `E[6]` tests at norm 1;
  - 6/6 full-menu norm-7 tests at nonflex reference shifts;
  - 874/874 nonunit all-lifts tests.

  Independent direct implementations with no shared code agree on the sub-cases listed in §3(d).
- **Gap (fixable).** §4 says three references are excluded on the **whole** `E[6]⁷` menu at norm seven. The six listed computations cover only the nonflex reference shifts `S₃, S₃+T₂`. The four reference shifts in `G` were run only with `G`-shift labels, so any other slot with a nonflex three-part was never tested. No conjugation moves such a slot into `G`, because `E[3]` is rational over `Q(ω)`. The missing twelve runs (author's code, full labels, shifts `O, T, T₂, T+T₂`) all pass, and so does my independent check for `[π]U−V+τ`. **The claim is true, but its certificate must list these runs.**
- **Wording.** §5 says the integer no-unit sector is "empty on the chart". It should say it contains no physical span-two **curve**, and give the scope "at integral norm seven".

| Claim | Verdict | Level |
|---|---|---|
| §2 `deg_L C ≤ 3 min_J S_{J,*} ≤ 2S`, `deg_L(B+q) = 2S`, `g ≤ 1 + 9⌊S/6⌋` | **Correct** | Written proof, checked |
| §2 field of definition, `[Q(E[6]):Q] = 6` | **Correct** | Written proof, checked |
| §2 stabiliser: `[η−1]q = O`; trivial for nontorsion, mixed-primary or nonflex offsets | **Correct**; torsion fibres open, as stated | Written proof, checked |
| §2 root quotient by `H_C` | **Correct** | Written proof, checked |
| §3 constants in the sector `h/μ < 97` | **Correct** | Written deduction plus exact arithmetic, recomputed |
| §3 no ray on five edges; `|A_ij| ≤ 225` from minors alone | **Correct** (one sub-case left implicit) | Written argument plus exhaustive enumeration |
| §3 gap witness and cost figures | **Correct** | Exact, recomputed |
| §4 `G⁷`: no physical curve in the 16 unit-pivot reference variants at norm 7 | **Correct** | Exact certificate, replayed, cross-checked |
| §4 full `E[6]` menu at norm 1 | **Correct** | Exact certificate, replayed |
| §4 whole `E[6]⁷` at norm 7 for `[±π]U−V+τ`, `−[2]U−V+τ` | **Correct, but the listed certificate is incomplete** (12 runs missing; I ran them: pass) | Exact certificate after adding the runs |
| §5 circulation sign test (252 of 512 Latin boards excluded) | **Correct** | Written proof plus exact finite check, recomputed |
| §5 integer no-unit directions: `deg_L ≥ 30` (`≥ 12` per three-ray packet) | **Correct** | Written proof, checked |
| §5 all-lifts certificate: three-unit words and parallel `±2`, `G` offsets, integer norm 7 | **Correct** (reword "empty on the chart") | Exact certificate, replayed, cross-checked |
| §6 open list | **Accurate** | — |
| REPORT/PART3 edits | **Match my earlier reports** | — |

## 1. §2: uniform geometry

**Degree.** On `B+q ≅ E²` the polarisation is `L = Σ_k A_k^*[O]`. Two coordinate classes meet in the degree of the two-row isogeny, `A_i^*[O]·A_k^*[O] = N(p_ik)`. Hence:
- `L·D_J = 3S_{J,*}`;
- `Σ_J S_{J,*} = 4S`, since each slot lies in two packets, so `min_J ≤ 2S/3`;
- `L² = Σ_{i,k} N(p_ik) = 2S`.

`D_J` is a proper divisor: the section `Π(y_i+4) − Π(y_i−4)` of `⊗ A_i^*O(3[O])` vanishes identically only if the packet surface contains the abelian packet image, which the elliptic-translate exclusion rules out on the chart. `C` is a component of `D_J`, so `deg_L C ≤ L·D_J`.

**Genus.** Effective curves on an abelian surface are nef. Write `D_J = C + R`. Then `C² ≤ C·D_J ≤ D_J² = 9·2S_J`, and adjunction gives `g(C^ν) ≤ 1 + 9S_J`. Each pair of slots lies in at most one packet, so `Σ_J S_J ≤ S` and `min_J S_J ≤ ⌊S/6⌋`.

**Field.** The `K`-conjugates of `C` are distinct components of `D_J` with the same `L`-degree. Their number is the degree of the field of definition over `K` (characteristic zero), so it is at most `3 min_J S_{J,*}/deg_L C`. `E[3]` consists of `x = 0, y = ±4` and `x³ = −64, y = ±4√−3`, all over `Q(ω)`. `E[2]` has `x³ = −16`, so `Q(E[6]) = Q(ω, ∛2)`, of degree 6. The Segre factor 3 and the root bound `8 deg_L C` are the refereed earlier statements.

**Stabiliser.** If `ηC = C`, then `B+ηq` is a translate of `B` containing `C`. The minimal translate is unique, so `(η−1)q ∈ B`. This gives the stated cases:
- order 2: `2q = 0`;
- order 3: `q ∈ ker(1−ω) = F⁷` in any `R`-splitting;
- order 6: `η−1` is a unit, so `q = O`.

So the stabiliser is trivial for a nontorsion offset, a mixed-primary offset, or an offset with a nonflex three-part. The rank-three review proves: nontrivial stabiliser ⇒ every point of `C` has marked rank ≤ 2. PART4 uses exactly that and explicitly says it does not settle rank-two points. **Within scope.**

**What is and is not settled for order-two torsion fibres.**
- Settled: an order-two stabiliser can occur only when `q ∈ (E⁹/B)[2]` (offsets wholly two-torsion). Likewise order three needs `q ∈ F⁷`, and order six needs `q = O`.
- Not settled, as the report says: whether a physical curve in such a fibre actually has a nontrivial stabiliser. In that case root genus ≥ 2 follows only if the action on `C^ν` is free (Riemann–Hurwitz, `g−1 = |H_C|(g_root−1)`).

The root-quotient paragraph is correct: the generic fibre on `C` is the `H_C`-orbit, because other scalar conjugates meet `C` finitely.

The **"Results available"** list matches what parts 1–4 refereed, each at arbitrary norm and offset. The new consequence "a packet with squared word norm `≤ D²/(36 det G)`" follows from `S_J ≤ (Σ_{i∈J} d_i)²/(4 det G)` and `min_J Σ_{i∈J} d_i ≤ 2D/6`.

## 2. §3: the favourable ratio

**Constants.** Take a Gauss-reduced basis of the mark lattice, `a = μ ≤ c`, `|b| ≤ a/2`. Then `det ≥ 3ac/4`, so both inverse diagonals are at most `4/(3μ)`. Cauchy–Schwarz against the dual basis gives `|A_ij|² ≤ 4h/(3μ) < 388/3`, hence `|A_ij| ≤ 11`. The minor bounds:
- `|p_ij| ≤ (2/√3)h/μ`, so `|p_ij| ≤ 112`;
- `S ≤ (9h/2)²/det G ≤ 27(h/μ)² < 254,043`.

From these (`part5_small_checks.py`):
- `deg ≤ 2·254,042 = 508,084`; Segre degree `1,524,252`; root degree `4,064,672`;
- genus `≤ 1 + 9·42,340 = 381,061`;
- field degree `≤ ⌊508,084/27⌋ = 18,817` over `Q(E[6])`, hence `≤ 112,902` absolute.

Hypotheses to carry along: a rational marked rank-two point whose marks generate the lattice; `h` the largest mark height; offsets of exponent dividing six.

**Five occurrences.** I enumerated all 21,147 set partitions of the nine slots into rays, imposing the refereed restrictions: rank two per packet; at least three slopes; the repeated-slope rule; no monochromatic four-arm cross.
- 8,202 partitions are admissible, the same count as PART3's repeat-pattern census.
- The largest ray has **four** slots.

The written argument omits one sub-case: the edge joining the two multiplicity-one packets carries the first ray. Then all four complementary edges are forced into one other ray, and the board has only two slopes, which the refereed three-slope result excludes. The rest of the bound is correct:
- `u ≥ 5`, since a nonzero integer column combination vanishes only on rows of one ray;
- `v ≤ S/5 + 5/4`, so `|A_ij| ≤ 225`;
- the word bound is `⌊254,042/6⌋ = 42,340`.

**Gap witness and cost.** Recomputed independently:
- largest minor 53, `S = 13,520 > 3969`, minors coprime, nine distinct slopes, largest entry 7;
- it **passes** my own circulation test.

`S` is invariant under a change of Eisenstein basis, so no norm-7 presentation exists. The integer caps `|p| ≤ 8`, `S ≤ 1296`, the Eisenstein caps `14`, `3969`, the row counts 960/1,368/1,848, the pivot counts 433/625/733 and the ratios 2.93 and 6.27 all reproduce.

## 3. The exact exclusion at norm ≤ 7

### (a) Unit pivots on `G⁷`

**Hypothesis.** The direction has a packet with a unit-determinant pair, of one of the 16 reference variants. Coefficients have norm ≤ 7. Each slot offset lies in `G = F + E[2]`: offsets in `G⁷` in a splitting, which is the same as slot offsets in `G`, since `G` is an `R`-module.

**Completeness.**
- **Reference shifts.** `⟨−1, [ω]⟩` has four orbits on `G` (`1+2+3+6`), so the shifts `O, T, T₂, T+T₂` suffice.
- **Branches.** The branch constants at mixed shifts come from the exact identity `r(R−τ)/r(R) = r(R−β−α)/r(R−β) · r(R−β)/r(R)`. All three phases are run, so every branch is tested.
- **Labels.** The labels are the unit-pivot boxes. Their enumeration carries the completeness, so I recomputed it from the definition (`part5_pivot_box_check.py`): every ordered unit pair, no symmetry reduction, with and without a reference filter, at `B = 1, 3, 4, 7`. In every case the distinct boxes **coincide** with `pivot_boxes.image_boxes`.

**Could it fail?** Soundness rests on three things, as in part 4:
- smooth witnesses (both logarithmic partial derivatives are tested);
- Hensel lifting at good split primes;
- irreducibility of each reference curve or branch.

For the new shifts the irreducibility is the written divisor-class argument of PART4 §4. Its key input, the class of a third of the radicand's divisor, does not involve the shift. I accept it but did not re-derive it beyond the primary shifts of part 4.

**Replay.** All 62 tests reproduce the stated outcome:
- 61 retain exactly the literal triple and its inverse;
- `repeat+` at `τ = T` retains four triples, all on the pivot slopes, as PART3 states for nonzero flex shifts.

### (b) The full `E[6]` menu

**Orbits.** By Burnside, `⟨−1, [ω]⟩` has `(36+3+3+4+1+1)/6 = 8` orbits on `E[6]`. A Galois conjugation over `Q(ω)` fixes `E[3]` (which is `Q(ω)`-rational) and cycles `E[2]`. It merges the three orbits with nonflex and nonzero two-primary parts. So six representatives are needed: `O, T, T₂, T+T₂, S₃, S₃+T₂`. Checked: `[ω]S₃ = S₃+T`, and `#E(F₇₂₇) = 684 = 36·19`.

**Norm 1.** 94/94 pass (12 kinds × 8 orbits − 2 empty charts). This run uses all eight orbit representatives, so it does not need the field conjugation.

**Norm 7.** The listed runs are `τ ∈ {S₃, S₃+T₂}` with full labels: 6/6 pass. The claim "whole `E[6]⁷` menu" also needs the representatives in `G` with **full** labels. A curve whose reference slot has shift in `G` may have other slots with nonflex shifts, and the listed `--group mixed` runs never test those labels. I ran `--group six --tau 0 --tau 1 --tau 4 --tau 5` for the three references (12 cases, author's code). **All 12 retain exactly the two literal triples.** My independent check agrees for `[π]U−V+τ` at all six representatives (below).

### (c) Nonunit pivots

**Circulation test.** At a physical point all abscissae share one phase, so the real kernel vector gives a circulation with signs `sign(A_i v)`. Every nonzero edge must then lie on a directed cycle. Sweeping the critical directions and the arcs between them in `P¹(R)` is exact. My implementation is independent (strongly connected components, exact integer direction sweep). It gives 260 pass / **252** fail on the signed Latin boards.

**Degree ≥ 30.** With no unit minor, each packet has at least two nonzero minors of square ≥ 4, so `S_J ≥ 8`. The determinant `det G` is a rational integer ≥ `2a²/3`, so `det G ≥ 3`. Then `(Σ_{i∈J} d_i)² ≥ 96`, giving `Σ_{i∈J} d_i ≥ 10` and `D ≥ 30`. With three rays, `S_J ≥ 12` and `Σ_{i∈J} d_i ≥ 12`.

**All-lifts certificate.** This is sound.
- Every component of the pullback surjects onto the reference packet curve.
- A smooth witness lifts by Hensel.
- At `p ∤ d` with the full kernel split, reduction is injective on the kernel, so some lift of every witness lies on each component.
- Taking the union over lifts and the intersection over witnesses is therefore a valid necessary test. "Literal only" then forces the row span `⟨a, b, a−b⟩` of index `d`, which is not saturated.

Other ingredients:
- **Every three-unit packet is covered.** All ordered integer pivots are enumerated with third row `a−b` or `−a−b`. Taking the sum row as `a` covers `a+b`.
- **Determinants.** The hexagon bound (max `|det| = 4`) is confirmed.
- **Offsets.** The cokernel reduction stays inside `G`, and the gcd filter only discards pivots that cannot be saturated.

**Replay.**
- Pivot orbits: 3 at `|det| = 3` and 6 at `|det| = 4` for each three-unit word. The parallel `±2` references have 2, 2 and 1 orbits at `|det| = 2, 3, 4`.
- Tests: `198 + 564 + 56 + 56 = 874`, **all** with the verdict "literal" (none needed the two-slope fallback), and no inconclusive case.

### (d) Independent cross-checks (no shared code)

Each of these follows the binding rule that enumerations carrying a proof are cross-checked against a direct implementation.

1. **Unit-pivot boxes** (`part5_pivot_box_check.py`) at `B = 1, 3, 4, 7`, unconstrained and for three reference filters: identical to the author's list. This is the enumeration behind the completeness of the `G⁷` and `E[6]` certificates.
2. **Full-menu reference check** (`part5_e6_reference_check.py`), at the full norm 7, all six shift representatives. It uses all smooth points of `[1−ω]U − V + τ` over `F₇₂₇` and **all** 11,520 labels (norm ≤ 7, every shift in `E[6]`, up to rotation). The search is exhaustive (pair hashing on three points, every pair covered). **Only the literal triple and its inverse survive**, including the four shifts in `G` that the author's listed runs did not cover.
3. **Nonunit all-lifts check** (`part5_nonunit_lift_check.py`), a sub-case of the nonunit certificate.
   - Setup: pivot `(−2,−1), (−1,1)`, `det = −3`, mixed word; all 14 rows of the no-unit sector, `G` shifts; both cokernel classes × four reference shifts.
   - Test, from the definition: a triple survives if at **every** smooth `F₇₂₇` witness it holds at one of the 9 lifts.
   - Result: only literal triples survive in all 8 cases.
4. **Nonunit pivot orbits** (`part5_small_checks.py`), recomputed by orbit closure rather than a canonical form: `{3: 3, 4: 6}` for both three-unit words, and `{2: 2, 3: 2, 4: 1}` for `±2`.

Part 4's `part4_reference_check.py` covers five primary cases. Not covered by my own code: the branched kinds (`same0–2`, `double+0–2`) at mixed and nonflex shifts; these rest on the author's replay.

## 4. The open list

PART4 §6 and §3 correctly list as open:
- the unrestricted norm-seven target;
- `S_depth + ρ` on the curves;
- stabiliser triviality in torsion fibres (order-two fibres included);
- the full `E[6]⁷` menu outside the three references;
- no-unit parallel ratios `±1`;
- Eisenstein no-unit directions;
- nontorsion offsets.

The Explicit Habegger IV and V bounds are labelled "awaiting review" and "under adversarial review". **Nothing is claimed closed that is not**, apart from the certificate gap in §3(b) above, which is now filled by my runs but not by the report's replay list.

## 5. Edits to `REPORT.md` and `PART3.md`

They match what I refereed.
- **`(2,4)`.** It is now "written proof, independently refereed", and the index-6 table row is `(1,2), (1,3)`, as asked in part 4.
- **Parity step in the `≥ 27` proof.** Correct. A component of degree `e ∈ {1,2}` over the first factor pulls back to one `(0,κ)`-stable component of degree `2e`, or to two translates of degree `e`. So the degrees are `1, 2, 4` and never 3.
- **Floor of 30.** It is scoped to offsets wholly in `F⁷` or wholly in `E[2]⁷`, with degree-form minimum ≥ 3. That is my part-4 statement.

## 6. Findings

**(a) Clear defects:** none.

**(b) Fixable gaps:**
1. **§4, last paragraph.** Add the twelve runs `pivot_certificate.py --group six --kind K --tau 0 --tau 1 --tau 4 --tau 5` for `K ∈ {ramified+, ramified-, double-}` to the certificate and to the replay list. Say "eighteen computations". They pass.
2. **§5, "Thus the whole integer no-unit sector … is empty on the chart in `G`-offset fibres."** Reword to: "Thus at integral norm seven no integer direction without unit minors and with a three-unit local relation carries a physical span-two curve in a `G`-offset fibre." The certificate excludes curves, not points, and its row set is entries in `[−2, 2]`.

**(c) Weak concerns:**
1. **Irreducibility at the new shifts.** For the reference curves at mixed and nonflex shifts it is a written argument that I did not re-derive in full. It is needed for soundness.
2. **Branched kinds.** The branched kinds at mixed and nonflex shifts are covered only by the author's replay.

**(d) Optional:**
1. **§3, five occurrences.** Name the sub-case where the joining edge carries the first ray; it reduces to two slopes.
2. **Floor of 30.** With the `G⁷` certificate, the floor-of-30 deduction in PART3 extends verbatim to `G`-offset fibres, if the author wants it.

## Statements safe to put in the README

- **Refereed (written proof).** For a physical span-two curve with saturated direction of minor sum `S`:
  - `deg_L C ≤ 2S`;
  - the normalisation has genus at most `1 + 9⌊S/6⌋`;
  - over a field containing `Q(ω)` and the offset, `C` has a field of definition of degree at most `2S/deg_L C`;
  - for torsion offsets of exponent dividing six that field is `Q(E[6]) = Q(ω, ∛2)`, of degree 6.
- **Refereed (written proof).** A nontrivial scalar stabiliser `η` forces `[η−1]q = O`. Curves with nontorsion offsets, mixed-primary offsets or a nonflex three-part therefore have trivial stabiliser. *Open:* fibres with offsets wholly two-torsion, wholly flex, or zero.
- **Refereed (written deduction, exact arithmetic).** In the ratio sector `h/μ < 97`, at a rational marked rank-two point the direction has an integer basis with `|A_ij| ≤ 11`. Then:
  - `S < 254,043`;
  - `deg_L C ≤ 508,084`;
  - genus `≤ 381,061`;
  - field degree `≤ 18,817` over `Q(E[6])`, and `≤ 112,902` over `Q`.
- **Refereed (exact certificate, replayed, cross-checked by independent code).** Through entry norm seven, no physical span-two curve has a unit-pivot reference packet of the 16 short types in any offset fibre in `G⁷`, `G = F + E[2]`. The same holds on the full `E[6]⁷` menu:
  - at norm one, for all 12 unit-pivot reference kinds;
  - at norm seven, for the references `U, V, [±π]U−V+τ` and `U, V, −[2]U−V+τ`, **once the twelve runs of finding (b)1 are added** (they pass).
- **Refereed (written proof plus exact certificate).** Consider integer directions with entries in `[−2, 2]` and no unit minor, with a packet whose local word is three units or a parallel ratio `±2`. None carries a physical span-two curve in a `G`-offset fibre. Every integer direction without unit minors has `deg_L ≥ 30`.
- **Reword before use:**
  - "the whole `E[6]⁷` menu" (needs the twelve runs);
  - "empty on the chart" (should be "no physical curve", at integral norm seven).

## Not checked

- Irreducibility of the reference curves at mixed and nonflex shifts beyond the written argument.
- The branched kinds at mixed and nonflex shifts in my own code.
- The Explicit Habegger IV and V height claims cited in §3.
- The separate free-scalar-action theorem.
- The author's `PART5.md` (not part of this review).

## Reproduction

Run from this folder with a Python that has NumPy and SymPy (a local `.venv` is git-ignored). `part5_pivot_box_check.py` needs the directory of the author's `pivot_boxes.py`: use a private copy of `classical/exceptional`. The author's `pivot_certificate.py` writes a temporary directory beside itself, so run it from such a copy too. Running times here:
- small checks: under 1 s;
- full-menu check: about 1 min;
- nonunit check: 3 s;
- box check: 30 s at `B ≤ 4`, about 3 min at `B = 7`;
- author's full replay: about 30 min plus 15 min for the twelve added runs.

```sh
nice -n 19 python3 -B part5_small_checks.py
nice -n 19 python3 -B part5_e6_reference_check.py 700
nice -n 19 python3 -B part5_nonunit_lift_check.py 700
nice -n 19 python3 -B part5_pivot_box_check.py <copy-of-classical/exceptional> 1,3,4,7
# added runs, from the copy:
for k in ramified+ ramified- double-; do
    nice -n 19 python3 -B pivot_certificate.py --group six --kind "$k" --tau 0 --tau 1 --tau 4 --tau 5
done
```
