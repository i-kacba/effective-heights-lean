# Referee report: coupled packets, Part VI (`classical/coupled-packets/PART6.md`, commit `bfaf5a7` with the pointer repair in `cf0d27e`)

This is a bounded review, done while the attack was being wound down. I read every proof in full and replayed the cheap slices. I recomputed the two last C₃ certificates by an independent route, and I ran one independent completeness check on the current search. The 37 free Δ = 7 leaves and the 10 + 56 leaves sent to Model VI are excluded over ℚ₅ and ℚ₁₁ in refereed reports ([`reviews/rank2-uniform/REVIEW-PART5.md`](../rank2-uniform/REVIEW-PART5.md), [`REVIEW-PART6.md`](../rank2-uniform/REVIEW-PART6.md)), and I did not redo them. My scripts are `part6_census_check.py` and `part6_flex_check.py`, plus a `-DFULLWORD` build of `part4_enum.cpp`. Outputs are in [`out/`](out/).

## Verdict

**No mathematical defect found. The headline bounds hold if the large censuses are complete, and their completeness is independently verified only at small determinants.**

1. **The two torsion predicates are correct.** On a C₃ twist, a repeated packet would give the rational point (−4x, 8s) on y² = x³ + 16, of rank 0 with only abscissa-0 affine points, which contradicts x > 0. On a C₂ twist it gives a rational point (u, v) on u³ + v³ = 2, mapped to y² = x³ − 27, of rank 0 with only (3, 0). That forces B = 1/8, which lies on the rank-one class y² = x³ + 8. I checked the maps symbolically and the ranks with PARI. For the flex descent, I checked f(P + T) = 1/(1 − f(P)) and the cube-class ratio −((y − s)/x)³/(2s) ≡ 4B on 96 rational points. The 𝔽₃-linear test follows.
2. **The exact order-two cubic is correct.** B is a cube in ℚ_p, and parameters on E₁ lie in the line βℚ_p, so the leading slopes are rational. The Part IV exact-centre cubic test applies there. I did not re-implement it. The author's independent Python pass agrees on the 21 exclusions at 5.
3. **Completeness of the censuses (my main judgment).** No lost orbit was found in any comparison:
   - I enumerated every free Δ = 4 orbit independently, admitting all packet words. The current search emits a subset (284 of 497 after rectangle and Part II at 5 and 11). Every orbit it omits fails a refereed Part IV certificate at 5 or 11 under my independent implementation.
   - The C₂ Δ = 3 slice replays: 494 → 316 → 0, with the fast search equal to old search plus repeat removal. C₃ Δ = 3 (152,305 → 93,381 → 87,120 → 2 real → 0 by flex descent) and C₂ Δ = 4 (35,860 → 35,852 → 1,053 → 16 → 0 at 17) replay the table exactly. Both index-two torsion calibrations pass against the definition-level chart (63,976 C₂ and 174,486 C₃ arrays).

   The free Δ = 7 and Δ = 8 censuses, and the tagged Δ = 4 and Δ = 5 censuses, have no independent enumeration. Their completeness rests on the prefix-mask search, tested only at those small slices. The exclusions downstream of these censuses (37, 10 and 56 leaves) are only as complete as the censuses.
4. **The headline bounds follow from the stated inputs.** These are free Δ > 7, actual C₃ Δ > 5 and actual C₂ Δ > 4, and Δ > 8 and C₂ Δ > 5 after the refereed Model VI exclusions. Every final count is a replayed or refereed exclusion. The class-68 ambient certificate is correctly not used.
5. **The two last C₃ leaves are excluded.** I derived every reading from the board by the stated incidence relations and asserted the relations. With multiplication maps interpolated from PARI's group law, I obtain degrees 285 and 266 (gcd constant) and 261 and 219 (gcd constant), as stated.

## Per-claim table

| Claim | Status | Evidence here |
|---|---|---|
| Repeat exclusion on C₂ / C₃ twists | **Correct** | maps and ranks checked |
| Flex descent 𝔽₃ test | **Correct** | translation and cube class checked on 96 points |
| Exact order-two cubic, free marks | **Correct (proof read)** | not re-implemented; author's independent pass agrees |
| Completeness of the censuses | **Independently verified at free Δ = 4 and index two; unverified above** | independent full-word Δ = 4 enumeration; replays at C₂/C₃ Δ = 3 and C₂ Δ = 4 |
| Headline bounds and inputs | **Correct, subject to census completeness** | read; inputs refereed |
| Last two C₃ leaves at Δ = 5 | **Correct** | independent recomputation |

## 1. The torsion predicates

The repeat normalisation is the Part V one, refereed in that review. For C₃, s² = ¼ − x³ gives (8s)² = (−4x)³ + 16. For C₂, r³ = x³ − ¼ gives u³ + v³ = 2 with u = 2x and v = −2r. Then (6/(u + v), 9(u − v)/(u + v)) satisfies y² = x³ − 27 identically on that cubic. u + v ≠ 0 since u³ + v³ ≠ 0.

PARI bounds:

| Curve | rank | torsion | Role |
|---|---:|---:|:---|
| y² = x³ + 16 | 0 | 3 | rules out a repeated packet on C₃ twists |
| y² = x³ − 27 | 0 | 2 | forces u = v = 1 on C₂ twists |
| y² = x³ + 8 | 1 | 2 | the resulting class B = 1/8 has rank one, so no marked rank two |
| y² = x³ + 1 | 0 | 6 | needed rank-zero class |
| y² = x³ − 432 | 0 | 3 | needed rank-zero class |

The flex descent is the 3-isogeny descent map normalised at the flex. Two points deserve mention:

- If 4B is a cube and B is a square, B lies in the class of 16.
- Otherwise a prime ℓ with v_ℓ(4B) ≢ 0 mod 3 gives a homomorphism to 𝔽₃ with T ↦ 1. The six packet products then force one (u, v) for all packets.

## 2. The exact order-two cubic

The small order-two image needs B to be a cube in ℚ_p. In the good case this holds because cubing permutes units; in the bad case the sextic valuation is 3. With β⁶ = B and β² ∈ ℚ_p, the formal parameter −βx/y lies in βℚ_p, and the logarithm keeps that line, since β⁶ ∈ ℚ_p. So one rescaling makes both basis slopes rational. At a finite pair over (−1, 0) the trace is Y₁ + Y₂ to first order, so the Jacobian row is 3(z₁ + z₂). The rank-two and unit-pivot rank-one arguments are those of Part IV, which I refereed. The code was not re-implemented here.

## 3. Completeness of the censuses

**Independent check at free Δ = 4, all words** ([output](out/part6_census_check.txt)). `part4_enum.cpp -DFULLWORD` is my independent enumerator, with packet words of any size admitted without sign data and everything else as in my Part IV review. It gives 1,641,132 orbits. Applying the additive rectangle test and my own Part II inert screen at 5 and 11 (`part6_census_check.py`) keeps 497. The current `part5_search.cpp 4 1 --no-lift` gives 284 orbits. These are rekeyed by the 36 pairwise determinants in the actual coordinates the search emits.

- All 284 are in my set.
- The 213 others pass Part II at both primes. Under my independent Part IV engine (`part4_lifts_check.py`), 211 fail at both 5 and 11, and 2 fail at one of the two primes.

So the search's prefix masks are stronger than Part II but drop nothing that a refereed certificate does not also exclude. This is the free branch of the code that produced the Δ = 7 and 8 censuses, including its canonical-pivot cut at nonadjacent pivots and its long-word handling.

**Replays** (current code, author's commands):

- C₂ Δ = 3: 494 old-search outputs, 316 after the repeat cut, 316 after the stronger lift at 5, 0 after 11. The fast search emits the same 316 arrays.
- C₃ Δ = 3: 152,305 → 93,381 → 93,381 → 87,120 → 2 real → 0 by flex descent; the search took 744 s here.
- Index-two calibrations: the definition-level torsion chart of Part III against the current search with `--calibration`, checked by `part5_check.py`. 63,976 C₂ and 174,486 C₃ arrays pass.
- C₂ Δ = 4: 35,860 → 35,852 at 5 → 1,053 at 11 → 16 real → 0 at 17, as in the table. C₃ Δ = 4 was stopped unfinished at the wind-down, after 5.4 CPU minutes in the search; it would have replayed 250,512 → 195,857 → 1 → 0 at 17.

**Not replayed or independently enumerated:**

- the free Δ = 7 census (1,292,368 early orbits, 63,161 after the stronger lift);
- free Δ = 8 (459,827);
- C₂ Δ = 5 (574,353, over 17 CPU minutes);
- C₃ Δ = 5 (4,037,659).

The shipped ledgers `part6_delta7.txt`, `part6_delta8.txt` and `part6_delta5_C2.txt` are the inputs to the refereed ℚ₅ and ℚ₁₁ exclusions. Their completeness is the open evidential point.

**Assessment.** The prefix intersection is argued to equal testing every third index. The canonical-pivot cut is sound by symmetry. The torsion predicates used at the prefix are proven above. I found no reason to doubt completeness, but independent confirmation stops at free Δ = 4 and the index-two torsion calibrations; the Δ = 3 and 4 torsion slices are replays of the author's code.

## 4. The headline bounds and their inputs

- **Free Δ > 7.** Part V (Δ ≤ 6) plus the Δ = 7 census, whose 37 leaves are excluded over ℚ₅ in a refereed report.
- **C₃ Δ > 5.** Part III for Δ ≤ 2 with any torsion, plus Δ = 3, 4 and 5 here with 0 undecided, the last two by §5.
- **C₂ Δ > 4.** Δ = 3 and 4 here.
- **After Model VI** (refereed), free Δ > 8 and C₂ Δ > 5.

The inputs are Prior, Lean `mark_ne_neg`, Olson, the PARI rank bounds above and in Parts II–V, and (12a) (refereed). The class-68 ambient exclusion is an external unverified certificate and the text correctly does not use it.

## 5. The two last C₃ leaves at Δ = 5

`part6_flex_check.py` asserts the slot relations on both records:

- Z₁ = 5V, Z₇ = −4V + tT and Z₈ = −3V + tT;
- Z₂ = Z₆ − T in the first record and Z₃ = Z₄ − T in the second;
- the sums Z₃ − Z₇ − Z₂ = O, and Z₀ + Z₄ − V = O or Z₀ + Z₆ − V = O.

It derives every reading from the row and column products and the translation f(P ± T). F₃ and F₅ are interpolated exactly from PARI, and F₄ = F₂ ∘ F₂. The chord-ordinate eliminant gives degrees 285 and 266 for record 1 and 261 and 219 for record 2, each pair with constant gcd ([output](out/part6_flex_check.txt)). The author's `part6_flex.py` replays the same numbers. `part6_flex.gp` could not be run, since no GP binary is installed here.

## 6. Findings

- **F1 (evidence gap, not a defect).** The completeness of the free Δ = 7, 8 and tagged Δ = 4, 5 censuses is not independently checked. This is the only thing between the refereed late exclusions and the headline bounds. The cheapest strengthening would be an independent full-word enumeration at free Δ = 5 or 6, or a tagged one at Δ = 3, compared as in §3.
- No other issue. The bounds are stated with their inputs, and the unverified class-68 certificate is not used.

## 7. README

**Paste-ready row:**

> | I | Rank 2, exact exclusion, sixth report. For a positive semi-magic square of nine distinct rational cubes with marked rank two and arbitrary packet words: `Δ ≥ 8` for a free marked group, `Δ ≥ 6` for actual `C₃`, `Δ ≥ 5` for actual `C₂`. With the refereed `ℚ₁₁` exclusions of Model VI: `Δ ≥ 9` free and `Δ ≥ 6` for `C₂`. New exact inputs: repeated marks are impossible on `C₂`/`C₃` twists at rank two, a flex-descent `𝔽₃` test, an exact order-two cubic | **Refereed, subject to census completeness** (computer-assisted; independent full-word completeness check at free `Δ = 4`, index-two calibrations, replays at `Δ = 3, 4`; the free `Δ = 7, 8` and tagged `Δ = 4, 5` censuses not independently enumerated) | not used | [`classical/coupled-packets/PART6.md`](classical/coupled-packets/PART6.md), [`reviews/coupled-packets/REVIEW-PART6.md`](reviews/coupled-packets/REVIEW-PART6.md) |

**Statements safe to put in the README, with evidence level:**

1. On a twist with actual marked `C₂` or `C₃` torsion, no packet has a repeated mark when the marked rank is two. **Written proof with PARI rank bounds, refereed.**
2. On a square twist outside the class of 16, the flex-descent class gives an `𝔽₃`-linear condition that one `(u, v)` must satisfy on all six packets. **Written proof, refereed.**
3. Free marked rank two forces `Δ ≥ 8` (`Δ ≥ 9` with Model VI). Actual `C₃` forces `Δ ≥ 6`, and actual `C₂` forces `Δ ≥ 5` (`Δ ≥ 6` with Model VI). **Computer-assisted, refereed, subject to the completeness of the search censuses,** which is independently confirmed only at free `Δ = 4` and in the index-two torsion calibrations.
4. The two last `C₃, Δ = 5` leaves are excluded by two chord-ordinate polynomials with constant gcd. **Exact computation, independently recomputed.**

## 8. Reproduction

From `classical/coupled-packets` at `bfaf5a7`/`cf0d27e`: the §4 block for Δ = 3, the calibration and Δ = 4. `part6_flex.gp` needs a GP binary, which this machine lacks. From `reviews/coupled-packets`:

~~~sh
c++ -O2 -std=c++17 -DFULLWORD part4_enum.cpp -o $BIN/fullenum
$BIN/fullenum enum 4 > $BIN/full-4.txt
python3 -B part6_census_check.py < $BIN/full-4.txt > $BIN/mine-4    # Part II at 5, 11 + rectangle
$BIN/search 4 1 --no-lift | grep '^(' | $BIN/fullenum key 1 | sort > $BIN/theirs-4
$PYTHON -B part6_flex_check.py
~~~
