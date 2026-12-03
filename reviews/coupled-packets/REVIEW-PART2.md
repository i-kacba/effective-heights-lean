# Referee report: coupled packets, Part II (`classical/coupled-packets/PART2.md`)

Independent referee of this attack, the same referee as for Part I ([`REVIEW.md`](REVIEW.md)). I reviewed `PART2.md` and its scripts at commit `d6be1b9`, together with the repaired `REPORT.md` and `cayley_sieve.py`. For questions 5 and 6 I read [`classical/explicit-habegger/PART4.md`](../../classical/explicit-habegger/PART4.md) and [`classical/gram-cone/PART2.md`](../../classical/gram-cone/PART2.md) §§2–3 as committed.

Nothing outside this folder was modified. My scripts have the prefix `part2_`, and their outputs are in [`out/`](out/). Two scripts are **corrected copies** of report scripts, and are marked as such in their headers: [`part2_bounded_fixed.cpp`](part2_bounded_fixed.cpp) and [`part2_torsion_small_fixed.cpp`](part2_torsion_small_fixed.cpp). Compiled binaries and large intermediate files were kept outside the repository.

## Verdict

**The headline exclusions are true, but the published computation did not prove them. Repaired here, they hold.**

- **The defect.** Both new enumerators, `bounded.cpp` and `torsion_small.cpp`, have a sign/axis screen that wrongly rejects valid boards. The published enumeration drops:
  - 2 orbits at Δ = 4 and 29 at Δ = 5 (word bound two);
  - 15 orbits at Δ = 3 with all words;
  - 71 torsion candidates at Δ = 1.
- **The repair.** With a one-function fix, every dropped board fails the report's own inert-prime screen (at p = 5) or its real-log screen. My independent enumeration at Δ = 5 reproduces the corrected orbit set exactly (4,778, not 4,749). The two necessity screens and the four final Cayley certificates check out as proofs. I verified them independently, including a second implementation of the local screen that agrees on all 53,032 boards.
- **What the headline rests on.** It is a computer-assisted theorem, conditional on the two earlier-attack inputs already named in Part I and on PARI's 2-descent rank bounds.
- **Section 1.** The doubling and two-chord obstructions without any coefficient bound, the `(7, −3)` analysis and the multiplication-map criterion are correct. I checked them by hand and recomputed them independently.
- **Larger ranges.** The scope is described accurately. However, every orbit count from Δ = 4 to 11, and the local counts at Δ = 6 and 8, are undercounts. The README phrase "enumeration complete for Δ ≤ 11" is false as published. The corrected counts leave all undecided counts unchanged (71, 11, 2,110, 333, 143).
- **Part I and the other reports.** The Part I repairs are all made. PART2 is consistent with explicit-Habegger Part 4, and its gram-cone link and local construction are correct.

## Per-claim table

| Claim | Verdict | Level after this review |
|---|---|---|
| Q1 Part I repairs | All made | — |
| Δ ≤ 5, bound two, torsion-free | **Correct after repair.** Published enumeration incomplete (a1); corrected enumeration plus local screen excludes the dropped orbits; independent enumeration at Δ = 5 matches | Refereed with repair; computer-assisted; conditional on the Prior six-shape theorem and scalene rank-one classification, and on PARI rank bounds |
| Δ ≤ 3, all words | **Correct after repair.** 15 dropped orbits fail at p = 5; both final certificates recomputed | Same |
| Δ = 1 with torsion | **Correct after repair.** 104 instead of 33 order-two candidates, all failing the shifted real-log test; order three empty | Same, plus Olson's classification |
| §1 trace identity, root-of-unity readings, multiplication maps `F_n` and their criterion | Correct | Refereed |
| §1.2 uniform doubling obstruction | Correct; finite list recomputed | Refereed; ranks via PARI 2-descent |
| §1.3 two chords | Correct | Refereed |
| §3 C₃ translated doubling | Correct | Refereed |
| §2 inert-prime and real-log necessity | Proofs; local code independently confirmed | Refereed |
| §1.1 degree bound `648Δ²` | Plausible; not used by any certificate; checked only up to intersection numbers | Written |
| §3 C₂ cubic-norm equation | No exclusion claimed; not checked | Written |
| Q4 table, Δ = 6–11 | Scope stated accurately; orbit and local counts wrong as published; corrected in §4 | Computed (corrected here) |
| Δ = 2 torsion | Partial, as stated; its counts come from the defective screen | Open |
| Q5 consistency with explicit-Habegger Part 4 | Consistent | — |
| Q6 gram-cone link and local construction | Correct (local construction checked by hand) | Refereed |

## 1. Part I repairs (question 1)

All repairs requested in [`REVIEW.md`](REVIEW.md) §2 were made in `REPORT.md` and `cayley_sieve.py`:

| Request | Status |
|---|---|
| (b1) name the two earlier-attack inputs in the theorem | **Done.** The Results paragraph and §5 now name them: six distinct shapes with at least five scalene, and no rank one for positive scalene packets. They also list the other inputs: identity classification, collision lemma, Fermat for exponent 3, and the rank of `y² = x³ − 48`. |
| (d1) torsion exceptions | **Done.** §1 states that torsion-freeness is automatic unless `D` is a square, `2D` is a cube, or `D = −27m⁶`, and adds that the last class has rank zero. That rank-zero claim is correct: it is the Fermat cubic `y² = x³ − 432`. |
| (b2) doubling check in the replay | **Done.** `check_doubling()` derives `y(2P)` from the chord–tangent law, eliminates `x³`, and compares with `(2w−1)³/(w(2−w)³)`. I re-derived the formula it uses. |
| (b3) inputs of the §6 recipe | **Done.** It now cites the packet-surface translate classification and the earlier genus theorem, and is labelled a qualitative prescription. |
| (b4)/(c3) size of the search, Δ = 4 example | **Done.** §6 quotes my count and extrapolation. The §5 end paragraph quotes my four-dimensional Δ = 4 example. |
| (c1) 452 versus 228 | **Done.** |

Part I's own exclusion (Δ ≤ 3 at bound two) is unaffected by the defect below. Its `short_boards.py` uses a correct sign screen, and its 6 survivors equal my independent ones.

## 2. The headline exclusions (question 2)

### 2.1 A defect in the sign/axis screen of both new enumerators

`bounded.cpp` (`Search::signs_pass`) and `torsion_small.cpp` (`SearchT::sign_pass`) loop over two permutations `r, c` and use them in two incompatible ways:

- in the opposite-pair test, `r[0]` and `c[0]` are read as the smallest **additive** row and column;
- in the ideal test, `r` and `c` relabel the **packet** rows and columns. The additive layout is then built from the relabelled packet cell, as `3·(2(r[i/3]+c[i%3]) mod 3) + 2(r[i/3]−c[i%3]) mod 3`.

The two readings agree for only 4 of the 36 pairs `(r, c)`. Whenever the board has an opposite pair and a nonempty positive set, the screen can reject a configuration that satisfies the stated condition. That condition is: some orderings of the additive rows and columns put every opposite pair on the smallest axis of its family and make the positive set a lower ideal meeting each packet at most once.

**Demonstration** ([`part2_signs_compare.py`](part2_signs_compare.py), [output](out/part2_signs_compare.txt)). I ported `signs_pass` line by line and compared it with a direct implementation of the condition on every combinatorial datum that can occur:

- opposite pairs: up to two, never in a common packet, one per additive family;
- an equal pair inside a packet;
- forced slots of one A or C packet.

The port rejects **4,538 of 70,300** data that the condition accepts, and never accepts one that it rejects. Smallest example: opposite pair `(0,4)`, equal pair `(0,1)`, and an A packet on row 2 with slot 8. Then `S = {4, 8}` is admissible: both cells lie in additive column 0, ordered as the two smallest rows. The port rejects it.

`torsion_small.cpp` also requires `|S| ≥ 2` at Δ = 1. That holds only if the two opposite pairs are disjoint. A pattern `v, v, −v` (one equal pair inside a packet, two opposite pairs sharing the cell `−v`) allows `|S| = 1` when `D < 0`.

**Impact, measured with a corrected copy.** [`part2_bounded_fixed.cpp`](part2_bounded_fixed.cpp) replaces only `signs_pass` by the direct condition; everything else is byte-identical. Both versions are run on the same input:

| Range | Published orbits | Corrected orbits | Missing orbits: fate under the report's own later stages |
|---|---:|---:|---|
| Δ = 3, bound 2 | 6 | 6 | none missing |
| Δ = 4, bound 2 | 48,245 | 48,247 | 2, both fail the inert-prime screen at p = 5 |
| Δ = 5, bound 2 | 4,749 | 4,778 | 29, all fail at p = 5 |
| Δ = 3, bound 3 (all words) | 88,815 | 88,830 | 15, all fail at p = 5 |
| Δ = 1, torsion order 2 (two charts) | 16 + 17 candidates | 52 + 52 | all 104 fail the shifted real-log test (the published 33 do too) |
| Δ = 1, torsion order 3 | 0 + 0 | 0 + 0 | none |

[`part2_torsion_small_fixed.cpp`](part2_torsion_small_fixed.cpp) also drops the `|S| ≥ 2` cut. Every set the corrected screens produce contains the published set.

**Consequence.** The three headline statements are **true**, but the published computation does not prove them: its enumeration drops boards. With the one-function repair, every dropped board is excluded by the report's own later stages, at the first prime or by the real-log test. The repair is to replace `signs_pass` / `sign_pass` by the direct condition, or simply to build the layout from the additive coordinates of each packet cell, and to rerun.

### 2.2 Completeness, compared with my own enumeration

[`part2_independent.py`](part2_independent.py) extends my Part I enumeration (`independent_sieve.py`) by screening on the fly and storing only orbit keys. That enumeration differs from `bounded.cpp` at every step:

- GL₂(Z) frames in actual lattice coordinates;
- row-pair completion;
- my own word table;
- a direct sign screen over all orderings of additive rows and columns;
- the 9×9 determinant-matrix invariant.

[`part2_compare_counts.py`](part2_compare_counts.py) maps both outputs to the same invariant. [Output](out/part2_compare_D5.txt):

| Range | Referee, independent | `bounded.cpp` as published | Corrected copy |
|---|---:|---:|---:|
| Δ = 3, bound 2 | 6 (Part I review) | 6 | 6 |
| Δ = 5, bound 2 | **4,778** | 4,749: misses exactly 29 of mine, no extras | 4,778: identical set |

At Δ = 4 (bound 2) and Δ = 3 (bound 3) I did not rerun my full enumeration: the machine load was above the agreed limit. Instead I checked all the boards the published screen drops (2 at Δ = 4, 15 at Δ = 3 with bound 3, and again the 29 at Δ = 5) against my own word table, global conditions and sign screen. All 46 pass, so they are genuine boards.

So the published enumeration is incomplete, and the corrected one matches an independent implementation exactly at Δ = 5. I did not run my Python enumeration at Δ ≥ 6, nor for the bound-3 case at Δ = 3. That run was stopped in Part I for memory reasons. For those ranges the evidence is the corrected copy, together with the screen comparison of §2.1, which tests every possible combinatorial datum.

### 2.3 The necessity arguments

- **Chart and enumeration.** These are the same Cramer charts as Part I, refereed there. Fixing the pivots in cells `(0,1)` or `(0,4)` is a valid symmetry reduction: a grid symmetry swaps the two cells in either case, which covers both orientations. Apart from the sign screen I found nothing missing in `bounded.cpp`:
  - points, compatibility, equal and opposite cuts;
  - A/C type rules and conflicting forced slots;
  - generation (gcd of determinants equal to `d`);
  - the canonical form.
- **Inert-prime screen (written local necessity): a proof.** I re-derived each case:
  - `e = 1, 5`: inertia of order 6 fixes only `O`.
  - `e = 2, 4`: inertia fixes only the flex subgroup, which is F_p-rational only if the unit part is a square. The flex then lifts by Hensel.
  - `e = 3`: inertia fixes `E[2]`, and the nonzero 2-torsion point is rational because cubing is bijective for `p ≡ 2 mod 3`.
  - `e = 0`: the two unit square classes give cyclic groups of order `p + 1`.

  The leading-term conditions are also correct:
  - all formal: `log w = −2K z³(1 + O(z³))`, so `Σ θ(v_i)³ ≡ 0`;
  - two order-two images: `y` is linear at the 2-torsion point and `y_a + y_b ≈ k z_c³`, so `θ_a + θ_b ≡ 0`;
  - one of each flex: the pole and zero of `w` have order three with reciprocal leading coefficients, and cubing is injective mod `p`, so `θ_a + θ_b ≡ 0`;
  - pattern `(+,+,−)`: the depth of the single mark is the sum of the other two, so its `θ` vanishes.

  In each case the subtracted torsion lift keeps the functional additive. Other image groups need only the homogeneous packet identity, applied to reductions.
- **Inert-prime screen (code).** [`part2_local_check.py`](part2_local_check.py) is my own implementation, with its own group law, discrete logs, Hermite basis and θ tests. It agrees with `local_screen.cpp` on **all 53,032** corrected Δ = 3–5 boards at p = 5 (512 pass in both) and on all 512 at p = 11 (302 pass in both).
- **Real-log screen: a proof.** On `E(R) ≅ R/Z`, `y` decreases strictly in the elliptic log, and the representatives lie in `(−1/2, 1/2)` or `(−1/3, 1/3)`. Hence:
  - same-sign marks on an additive axis reverse their order;
  - `y_i + y_j < 0` gives `s_i + s_j > 0`;
  - the lifts are affine in the two basis logarithms.

  All conditions are strict. The positive-area clipping is therefore exact (an open set is nonempty if and only if it has positive area). The axis templates use true additive orderings, so this screen does not have the defect of 2.1. In the torsion case the shifts `1/2` and `±1/3` are right: the real 2-torsion point and the real flexes.
- **Cayley certificates: exact.** See §3; all four final certificates were recomputed independently.

**Earlier-attack inputs.**

- **Prior** (from the earlier attack):
  - the six-shape theorem, which gives at most one equal pair and the A/C opposite-parity rules through Part I §4;
  - the rank-one classification of scalene packets, which gives "a rank-one packet needs a repeat".
- **Refereed here:**
  - the packet-plane identity classification (allowed words, A/C slots);
  - the same-axis collision lemma;
  - Part I §4.
- **External:**
  - Fermat for exponent 3;
  - Olson's torsion classification, for the torsion section;
  - PARI `ellrank` upper bounds for `y² = x³ − 48` and for the 16 twists of §1.2 and the root-of-unity cases.

## 3. Section 1 by hand and on examples (question 3)

Script: [`part2_cayley_checks.py`](part2_cayley_checks.py), [output](out/part2_cayley_checks.txt). It shares no code with `uniform_cayley.py` or `multiples_cayley.py`.

**Trace identity and twist class.** `w + w⁻¹ = 2(y² + B)/(y² − B) = 2 + 4B/x³`. This holds by hand and on sample points. Equal traces give equal `B/x³` and `y²/x³`, so `x/x'` is a square and `B/B'` a sixth power when `y ≠ 0`. Correct.

**Root-of-unity readings.** If a label's kernel column vanishes, its reading is a root of unity in `Q(K)`, of order dividing 4 or 6. The traces `0, −1, 1` give twists in the classes of `−4, −48, −432`. PARI rank bounds are `[1,1]`, `[1,1]` and `[0,0]`. Correct.

**Multiplication maps.** `F_2` agrees with PARI doubling at exact points. `F_3`, of degree 9/9, was determined by exact interpolation from PARI's `[3]P` on several twists `y² = x³ + s²` and confirmed on 20 further points. That `F_n` is a rational function of `w` of degree `n²` follows from the invariant-field argument, which is correct.

The non-vanishing argument of §1.1 is correct. Take a lift `R` of the flex `w = 0` under `[n_max]` of exact order `3n_max`. For `n < n_max`, `[n]R` has order > 3, so it is neither `O` nor a flex. Every shorter map is therefore finite and nonzero at `w(R)`, while `F_{n_max}` vanishes there. Hence the product is not identically 1.

**The exponents `(7, −3)` and the general unshifted polynomial.** I checked these by hand on the displayed array `(2V, U, U−V; V, −U−V, −U; U−2V, −2V, U−V)`. All six packet products of the stated powers are 1. Modulo 2 the polynomial `(2qᵐ−1)³ − q^N(2−qᵐ)³` with `N = m + n > 0` reduces to `1 + q^{4m+n}`. After removing `q − 1` it becomes the geometric sum of length `L = 4m+n`. That sum has no root in `F₄` exactly when `L` is odd and `3 ∤ L`, so the criterion `gcd(4m+n, 6) = 1` is right.

**Uniform doubling obstruction, §1.2: correct.** Checked by hand step by step:

- the `B > 0` inequality via `2w − 1 − w³(2 − w) = (w − 1)³(w + 1)` (symbolic), which gives `n > 8m`;
- the odd-prime and 2-adic valuation steps;
- norm-one units: a real quadratic unit `> 1` is `≥ (3+√5)/2 > 2`, while `w < 2`;
- for `B < 0`: the `m + n = 0` case with traces `8/5, 13/7`;
- the split-2 case. There `r` generates the norm-one S-units modulo sign, `A` is odd, and the valuations are `k = 1 + ν₂(5 ± A)` via `(r+2)(r̄+2) = 5 + A` and `(2−r)(2−r̄) = 5 − A`.

I recomputed the finite list with PARI number-field arithmetic. It gives exactly eight solutions with traces `−3/2, −1/2, 1/4, 1/2, 11/8, 3/2, 7/4, 31/16`, as stated. For every twist class that occurs, built from the trace by my own formula `B/x³ = (t − 2)/4`, PARI's 2-descent upper bound is ≤ 1. This also covers the classes of the extra traces `8/5`, `13/7` and the root-of-unity traces. The rank statements rest on PARI's `ellrank` upper bounds, as PART2 says.

**Two chords, §1.3: correct.** The product of the three readings on `y = mx + b` is `((b+K)/(b−K))³`; I proved this symbolically from the monic intersection cubic. For `B > 0`, real cube roots force the horizontal chord, which carries only one real point. So for `B > 0` even a single pair is impossible. For `B < 0` there are two candidate chords through `−S`. The stated discriminant sign `−(v+3σ)(3v+σ)` makes them admissible on the disjoint intervals `[−3, −1/3]` and `[1/3, 3]`. Numerically, over 4,000 random `(B, S)`, never more than one admissible real chord occurred.

**The C₃ translated doubling: correct.** Checked by hand:

- the odd-prime valuations force `n = m`;
- the quartic `−7w⁴ + 14w³ − 6w² − w − 1` has no rational root;
- the 2-adic cases `j > 0`, `q^m = 1/2`, and `q^m < 1/2` all lead to contradictions.

**The four exclusion certificates, recomputed.** In my own lattice basis I recomputed the exponent matrix, the kernel and Smith form (PARI), exact row-lattice membership, and the polynomial factorisation over Q:

| Board | Certificate found independently |
|---|---|
| Δ = 4 real survivor | `w(2P) = w(P)⁻²` exactly. The numerator factors as `(w−1)(w+1)(8w²−11w+8)`, and the quadratic has trace `11/8`, a twist of rank ≤ 1 in the §1.2 list. The board also carries two two-chord certificates (sums `±(−2,4)`). **Excluded.** |
| Δ = 5 real survivor | Two two-chord certificates, sums `±(0,4)`. **Excluded.** |
| Δ = 3 any-word survivor 1 | `w(P) w(2P) = w(3P)³`. Factor degrees are 1, 1, 2, 8, 18; those of degree ≤ 2 are `w−1, w+1, w²−w+1`, all degenerate. **Excluded.** |
| Δ = 3 any-word survivor 2 | `w(3P) = w(2P)²`, where `P` is not a mark. Factor degrees are 1, 16. **Excluded.** |

**§1.1, the degree bound `648Δ²` on isolated configuration points.** The intersection numbers are right: `φ_i^*[O]·φ_j^*[O] = det²` for `i ≠ j` and `0` for `i = j`, so `L² = 18 Σ det²`. The Bézout step via the nef moving part is the standard argument. It is not used by any certificate, and I did not check it beyond this.

## 4. The larger ranges (question 4)

**Scope wording.** PART2 describes the scope of these computations accurately:

- the geometry pass stopped during Δ = 12;
- the local stage finished through 11;
- the real and algebraic stages finished through 9 and at 11, with "—" for Δ = 10;
- the Δ = 2 torsion runs are "partial";
- the outcome paragraph claims only Δ ≤ 5.

The README row says "Enumeration and local sieve are complete for Δ ≤ 11". Because of (a1), the published enumeration is not complete at any Δ ≥ 4.

**Replay with the corrected enumerator.** Done within the memory limits: largest process about 0.4 GB, one heavy process at a time where possible. Columns as in PART2's table; corrected value, with the published value in brackets where they differ.

| Δ | Grid orbits | Pass local | Pass real | Undecided after Cayley |
|---:|---:|---:|---:|---:|
| 3 | 6 | 0 | 0 | 0 |
| 4 | 48,247 (48,245) | 283 | 1 | 0 |
| 5 | 4,778 (4,749) | 19 | 1 | 0 |
| 6 | 200,720 (200,147) | 6,753 (6,712) | 95 | 71 |
| 7 | 36,884 (36,867) | 965 | 13 | 11 |
| 8 | 2,519,329 (2,518,100) | 89,234 (89,233) | 2,400 | 2,110 |
| 9 | 109,893 (109,879) | 10,583 | 358 | 333 |
| 10 | 1,965,508 (1,963,382) | 65,434 | not run (as published) | not run |
| 11 | 182,414 (182,362) | 4,607 | 148 | 143 |

How each column was established:

- **Grid orbits and Pass local:** recomputed in full with `part2_bounded_fixed.cpp` and the report's `local_screen.cpp`.
- **Pass real and Undecided at Δ = 6, 7:** recomputed in full; I reproduce 95 → 10 doubling, 11 two chords, 3 multiples, 71 undecided at Δ = 6, and 13 → 1 + 1 + 11 at Δ = 7.
- **Pass real and Undecided at Δ = 8, 9, 11:** inferred, not recomputed. The corrected local survivors contain the published ones. At Δ = 9 and 11 the two sets are equal. At Δ = 8 the corrected set has one extra board, `((−6,−4),(−4,0),(−4,0),(4,0),(2,4),(4,8),(8,0),(0,4),(0,8))`, and it fails the real-log test. So the published real and Cayley counts carry over; I did not rerun those stages on the published sets.

The text of PART2 states the first open case correctly: 71 undecided orbits at Δ = 6. So does the README. They do not exclude anything there.

## 5. Consistency with explicit-Habegger Part 4 (question 5)

**Consistent.** Part 4 takes its input from `bounded 4 2 4`, that is the same 48,245 orbits and the same 283 local survivors (468 after p = 5), and makes three claims about Δ = 4:

- all 283 identity-target charts are finite or empty;
- 271 have an empty triangular list over Q̄, and 12 timed out;
- PART2's unique real survivor and my nine-label witness both have empty rank-two charts over Q̄.

PART2's own Δ = 4 statements are arithmetic, not geometric:

- 47,962 orbits fail the inert-prime screen;
- 282 local survivors fail the real-log screen;
- the last one fails the doubling obstruction.

The two reports therefore exclude the same candidates by independent means. They never disagree on a candidate: Part 4 claims no rational or real point on a chart that PART2 excludes. Part 4 also says correctly that PART2's exclusion "does not give the characteristic-zero fibres", and that torsion shifts on the torsion-free list do not cover rational boards with torsion. PART2 claims torsion only at Δ = 1.

On my witness, PART2 says its chart board `((0,2),(0,4),(2,−2); (2,4),(4,0),(2,0); (4,4),(4,2),(2,2))` fails the local test at p = 5. I checked that this is my witness, in Cramer coordinates for the pivots `(2,2), (0,2)`. It fails at p = 5 in both the report's `local_screen.cpp` and my independent implementation. "Fails locally at 5" and "empty over Q̄" are compatible: both exclude it.

The enumeration defect (a1) does not touch Part 4's numbers. The two orbits missing at Δ = 4 both fail at p = 5, so the list of 283 is complete. Only the count of locally discarded directions should read 47,964 instead of 47,962.

## 6. The gram-cone link and the local construction (question 6)

**Link (PART2 §4, first paragraph): correct.** In `gram-cone/PART2.md` §3, two independent projected rows modulo `ℓ = 509` determine the 36 minors up to one scalar. Since `509 > 2·112`, the centred lifts of minors of size ≤ 112 are unique. Over all 227 tested small-prime neighbourhoods, the minimal largest centred residue lies between 178 and 229, which is more than 112. Every configuration with `Δ ≤ 112` is therefore excluded there, as PART2 says ("fail the size test").

The large-prime certificates of `gram-cone/PART2.md` §2 give `h/μ ≥ (1000003/87)² > 1.3·10⁸` on another 227 neighbourhoods, so these are excluded from the sector as well. PART2's statements that "these congruence results and our tests outside those neighborhoods are compatible", and that a small-prime survivor is only a candidate configuration, are accurate.

One point needs care. The gram-cone exclusions hold **with any torsion** ("This works modulo torsion since ℓ > 3"). PART2's own algebraic exclusions are torsion-free apart from Δ = 1. The union is therefore not a statement about all rank-two squares. PART2 does not claim that it is.

**Local construction (PART2 §4, last paragraph): correct.** I checked the arithmetic by hand:

- `D(1,1,4) = 1 + 1 + 16 − 2(1 + 4 + 4) = 0`;
- `∂_a D = 3a²(2A − 2B − 2C) = −24` at `a = 1`, a unit for `p ≥ 5`, so a `p`-adic perturbation of `a` reaches `ν_p(D) = 6N` exactly;
- the Latin root table makes all six packets carry that shape, and small generic additive perturbations keep all nine values local cubes (Hensel at units, `p ∤ 3`), make them distinct, and keep `ν_p(D) = 6N`;
- the minimal model then has every mark in the formal group, so every projected row at `p` is zero;
- CRT combines finitely many primes.

So no two-reduction sieve at a fixed finite set of primes can cover all locally admissible classes. The construction is local only, and PART2 says so. It does not conflict with the gram-cone coverage, which applies only to its 227 + 227 specific neighbourhoods. The leading-term tests of PART2 §2 (`Σθ³ = 0` per packet) still apply to these classes. Whether they cover them is open, as stated.

## 7. Findings

### (a) Clear defects

- **(a1) The sign/axis screen in `bounded.cpp` rejects valid boards.** See §2.1: the published enumeration is not complete in any stated range from Δ = 4 on, nor at Δ = 3 with all words. Concrete datum: opposite pair `(0,4)`, equal pair `(0,1)`, A slot 8. It drops 2 orbits at Δ = 4, 29 at Δ = 5 and 15 at Δ = 3 with bound 3. The counts of the §2 table and of the README ("Enumeration and local sieve are complete for Δ ≤ 11") are therefore wrong as published.

  **Repair:** use the direct condition, as in `part2_bounded_fixed.cpp`, and rerun. With the repair the headline conclusions stand: every dropped orbit up to Δ = 5 fails at p = 5.
- **(a2) The same defect, plus an unproved `|S| ≥ 2` cut, in `torsion_small.cpp`.** At Δ = 1 with 2-torsion it keeps 33 candidates instead of 104. **Repair:** as in `part2_torsion_small_fixed.cpp`. With the repair, all 104 fail the shifted real-log test, so the Δ = 1 torsion statement stands. The partial Δ = 2 torsion counts (39,012,996 descriptions) come from the defective screen and undercount.

### (b) Fixable gaps

- **(b1) Inputs of the headline.** The Outcomes paragraph should say that the enumeration was repaired, as in (a1). It should also name the external inputs of the Cayley stage: Olson's classification (torsion section) and PARI's 2-descent upper bounds. The bounds are for the 12 twist classes listed in `uniform_cayley.twists()`, which come from traces 0, ±1, 8/5, 13/7 and the eight split-2 traces, and include `y² = x³ − 48`. PART2's Lean candidate 5 already says this. I confirmed every rank bound with my own twist classes.
- **(b2) Locally discarded count at Δ = 4.** The text and explicit-Habegger Part 4 quote 47,962 locally discarded orbits. With the corrected enumeration it is 47,964.

### (c) Weak concerns

- **(c1) Only a final stage is required to be proof-grade.** Every stage after the enumeration is a necessary test, so only the enumeration's completeness carries the proof. A one-function defect there went unnoticed because Δ = 3 at bound 2 (6 orbits) happened to be unaffected. A cross-check of each new enumerator against an independent implementation at small Δ would have caught it, as it did here. Suggestion: keep `part2_signs_compare.py`, or an equivalent exhaustive comparison of the screen against the direct condition, in the replay.
- **(c2)** The `Cayley order check` of §2 is described but not used. That is harmless, and the text says so.

### (d) Optional remarks

- My Δ = 4 witness fails the inert-prime screen at p = 5 in both implementations. It is also excluded geometrically in explicit-Habegger Part 4, so it no longer needs separate treatment.
- The Δ = 4 real survivor carries two independent certificates, doubling and two chords.
- For `B > 0` the two-chord argument shows that even a **single** pair `(P,Q)` with `w(P) w(Q) = w(S)⁻²` is impossible. A one-pair certificate could be used when `D > 0` is forced, for example by a C packet.

## 8. Paste-ready README statement

Replacement for the Part II row:

> | I | Rank 2, exact exclusion, second report: no positive rational square of nine distinct cubes of rank two with torsion-free marked group and pair determinant `Δ ≤ 5` when the primitive packet words have coefficients ≤ 2; for `Δ ≤ 3` with arbitrary words; for `Δ = 1` also with torsion. Computer-assisted: an enumeration in the range, written necessity proofs (inert-prime leading-term screen, real elliptic-log screen) and exact Cayley certificates (doubling, two chords, multiplication maps). Conditional on the same two results of the earlier attack as the first report and on PARI 2-descent rank bounds for 12 explicit twist classes. The referee found that the published enumerators' sign/axis screen dropped valid boards: 2 orbits at `Δ = 4`, 29 at `Δ = 5`, 15 at `Δ = 3` with all words, and 71 order-two torsion candidates at `Δ = 1`. With the corrected screen every dropped board fails the report's own later tests, and an independent enumeration at `Δ = 5` matches. Doubling and two-chord obstructions hold without any coefficient bound. Corrected counts through `Δ = 11` (enumeration and local sieve; real and algebraic tests through 9 and at 11) leave the undecided orbits unchanged: 71 at `Δ = 6` is the first gap. Torsion at `Δ = 2` is unfinished. The favourable sector `h/μ < 97` (which needs `Δ ≤ 112`) is not reached | Refereed with repair (computer-assisted; Prior inputs) | not used | [`classical/coupled-packets/PART2.md`](classical/coupled-packets/PART2.md), [`reviews/coupled-packets/REVIEW-PART2.md`](reviews/coupled-packets/REVIEW-PART2.md) |

For the author:

- replace `signs_pass` in `bounded.cpp` and `sign_pass` in `torsion_small.cpp`, as in my two `_fixed` copies, and drop the `|S| ≥ 2` cut;
- rerun, and update the §2 table and the torsion counts (corrected values in §4 and §2.1);
- change "47,962" to "47,964" here and in explicit-Habegger Part 4.

## 9. What I did not check

- My independent Python enumeration at Δ = 4, at Δ ≥ 6, and at Δ = 3 with bound 3. Load and memory limits prevented these. For Δ = 4 and Δ = 3 with bound 3, I validated all dropped boards individually; the corrected copy covers the rest.
- The real and Cayley stages at Δ = 8, 9 and 11 on the full published sets. I inferred them from equality of the local-survivor sets, plus one extra board at Δ = 8 that I tested.
- The Δ = 2 torsion runs.
- PART4's own fibre computations (`fibre_plane.py` and others). Only consistency of the statements was checked.
- The gram-cone certificates themselves, which are refereed elsewhere.
- The Lean candidates, the full Bézout argument for `648Δ²`, and the C₂ cubic-norm equation. No stated exclusion depends on these.
- PARI's `ellrank` is trusted, as in the report.

## 10. Reproduction

Use a Python with SymPy and cypari2 where marked, and `nice -n 19`. Binaries and large intermediates belong outside the repository; `$BIN` below is such a scratch directory.

~~~sh
cd reviews/coupled-packets
python3 -B part2_signs_compare.py                       # screen port vs direct condition, 70,300 data
c++ -std=c++17 -O3 part2_bounded_fixed.cpp -o $BIN/bounded_fixed
c++ -std=c++17 -O3 ../../classical/coupled-packets/bounded.cpp -o $BIN/bounded
c++ -std=c++17 -O3 ../../classical/coupled-packets/local_screen.cpp -o $BIN/local_screen
$BIN/bounded 5 2 > $BIN/orig_5_2.txt; $BIN/bounded_fixed 5 2 > $BIN/fixed_5_2.txt   # 6/48,245/4,749 vs 6/48,247/4,778
$BIN/bounded 3 3 3 > $BIN/orig_3_3.txt; $BIN/bounded_fixed 3 3 3 > $BIN/fixed_3_3.txt # 88,815 vs 88,830
$BIN/local_screen 5 5 11 17 23 29 41 47 53 59 71 < $BIN/fixed_5_2.txt            # 283 and 19, as published
$BIN/bounded_fixed 11 2 6 | $BIN/local_screen 11 5 11 17 23 29 41 47 53 59 71    # corrected Delta 6-11
python3 -B part2_independent.py 5 3                     # independent Delta = 5 orbits (about 40 min, 3 workers)
python3 -B part2_compare_counts.py 5 out/part2_independent_D5.keys $BIN/orig_5_2.txt $BIN/fixed_5_2.txt
python3 -B part2_local_check.py 5 < boards              # independent local screen (prints 0/1 per board)
python3 -B part2_cayley_checks.py                       # SymPy+cypari2: section 1 and the four certificates
# torsion: the same with part2_torsion_small_fixed.cpp (copy local_screen.cpp next to it), then
# classical/coupled-packets/torsion_real.py on its output: 52 + 52 candidates, 0 survivors.
~~~
