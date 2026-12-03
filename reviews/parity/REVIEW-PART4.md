# Referee report: `exotic/parity/PART4.md` (class table for `0 < |d| ≤ 3000`, direct low-rank tests)

Subject: commit `47cc820` — `PART4.md`, `cube-class-table-3000.csv`, `cube-class-ranks-3000.jsonl`, `cube_part4.py`, `packet_prefilter.cpp`, the updated `cube_class_search.py` and `cube_class_ranks.gp`, and the repaired `PART3.md`. The working tree matched the commit throughout.

## Verdict

**Correct, with one labelling defect and one point of status to make precise.**

- **What is solid.** The 5,900-class enumeration, the ranks and torsion, the new rank-one argument, every finite search I replayed, the C++ prefilter, the headline `Z > 5·10¹³` and both statements about the counted exception all check out. I found no square anywhere. Every replayed row reproduces the committed CSV field for field, apart from times. My own implementations agree on independent samples.
- **Labelling defect.** The 79 rows without a generator are labelled "certified rank one". `ellrank` returns `[1, 1]` there without a point. That lower bound comes from the conjectural evenness of `dim Sha[2]`, as PARI's documentation explains. Unconditionally only rank ≤ 1 is certified. The exclusion of these rows is unaffected: rank 0 is excluded by torsion, and rank 1 by the Prior classification.
- **Status to make precise.** The new rank-one argument removes the Prior *classification*, not all Prior input. It rests on the earlier attack's diagonal and transversal Gram intervals, which were refereed there and whose constants were re-certified here, and on the uniform floor 0.074 (Prior, replayed here). PART4 says so ("including their stated Prior provenance"). The README must say it too.
- **The headline `Z > 5·10¹³` needs neither.** It uses only the Prior classification for the 79 rows. The rank-one rows contribute their Gram-free finite cutoffs, which are at least 396.

## 1. PART3 repairs

| Repair | Done? |
|---|---|
| Coates–Wiles citation for "`L(E,1) ≠ 0` implies rank 0" | Yes. Cited with its DOI, and the certificate label is renamed `rigorous_modular_L1_and_Coates_Wiles` |
| The 733 rank-zero rows relabelled as unconditional | Yes. New status `excluded_rank_zero_torsion`, with the elementary argument written out. PART4 §1 gives a cleaner proof than mine: the torsion order divides 6 (reduction at primes `p ≡ 2 mod 3`, where `#E(F_p) = p + 1`, and Dirichlet), so the nonzero-ordinate torsion points form at most two `±` pairs, while the aligned packet needs three distinct positive abscissae. I checked this proof |

## 2. Per-claim table

Levels of evidence: **R** = replay of the author's code; **I** = independent re-implementation; **H** = checked by hand; **S** = source checked.

| Claim | Verdict | Evidence |
|---|---|---|
| 5,900 signed sixth-power-free classes with `0 < |d| ≤ 3000` | Correct | I: enumeration (2,950 magnitudes = 3000 − 46 − 4) |
| Ranks 0 / 1 / 2 / 3 / 4: 2,158 / 2,858 / 796 / 86 / 2 | Correct, except that "rank 1" in the 79 rows without a point means rank ≤ 1 (defect 1) | I: 581 classes, consisting of 400 random, all 32 classes with descent interval `[0,2]`, all 79 rows without a generator, and every rank ≥ 3. I ran fresh `ellrank` and `bnfcertify` on every field factor. Ranks, root numbers and torsion agree in all 581; all fields certified; my raw descent intervals equal the author's |
| 32 intervals `[0,2]` resolved to rank 0 | Correct | R: the author's certificate replays as stated, with 16 classes certified at 32,768 terms and all 32 at 262,144 terms. I: PARI's `lfun` gives `L(E,1) ≥ 6.46`. Theorem: Coates–Wiles |
| Torsion orders | Correct | I: classical description, all 5,900 rows |
| Rank zero: 2,158 rows excluded at every height | Correct, unconditional | H |
| Rank one: 2,779 rows excluded at every height by certified generators, the search over `|n| ≤ 74` and the Gram bounds | Correct, conditional on the earlier attack's Gram intervals and floor | H: §3. I: 107 classes. Worked examples: `d = 3` and `d = −3` |
| Rank one: Gram-free finite cutoffs `h₀ = ⌈75² g₋⌉ − 1` (minimum 396) | Correct | H: every point with `ĥ ≤ h₀` has `|n| ≤ 74` |
| 79 rank-one rows using the Prior classification | Exclusion correct; label inexact | §4 |
| Searched classes of rank ≥ 2: minimum cutoff 64, in 34 rank-three rows | Correct | I: table check. R: 55 sampled rows (all 25 new rows with `h₀ = 64`, 30 random), both rank-four classes and the 9 upgraded weak classes are identical to the CSV. I: 46 classes, 0 grids |
| C++ prefilter equals the Python prefilter | Correct | H: the code does the same loop over unordered pairs with repetition, with 128-bit products. R: 6 classes (ranks 2–3, one with torsion, one keeping 10 points) give identical rows with and without `--helper` |
| Headline `Z > 5·10¹³` for every class with `|d| ≤ 3000`, granting the Prior classification for the 79 rows | Correct | H: `e^{(64 − log(36)/6)/2} = 5.86·10¹³` and `2 log(5·10¹³) + log(36)/6 = 63.68 < 64`; the rank-one rows have cutoffs ≥ 396 independently of the Gram intervals |
| Counted exception at `δ = 1/4096`: covered up to `Z = 3001^4096`; empty up to `Z = 23^4096` | Correct; the second uses the Gram intervals and floor for 19 rank-one classes | H and I: §6 |

## 3. The new rank-one argument

**The packet it uses.** Sort the additive offsets increasingly. The aligned transversal then has coefficient cubes `(u₂+v₃)(u₃+v₂) > (u₁+v₃)(u₃+v₁) > (u₁+v₂)(u₂+v₁)`, comparing factor by factor. This gives a positive packet with three distinct positive abscissae `4bc, 4ca, 4ab`, without the earlier rank floor. I re-derived this.

**Its marks are nontorsion.** In the certified rank-one rows the torsion is trivial, of order 2 (`y = 0`, impossible for a mark by Fermat at exponent 3), or the flex group `{O, ±(0, √16d)}` (`x = 0`, impossible since `x > 0`). The code raises an error for anything else. So `P_i = [n_i]G + T_i` with every `n_i ≠ 0`.

**The Gram bounds.** In the packet notation:

- `h_i = K + X_i + ξ_i`, with `ξ_i ∈ [−0.5216, 0.36621]` (for `D < 0`, `[−0.50571, 0.36621]`).
- `2⟨P_j, P_k⟩ = 2X_i − 3X_i^ω + ρ_i`, with `ρ_i ∈ [−4.504, 2.825]`.
- `K ≥ 0` and `0 ≤ X_i^ω ≤ X_i`.

These are the fields **diagonal** and **transversalError** of `classical/gram-spec/SPEC.md` §4. Their level there is "Prior, refereed there; constants re-certified from that referee's exact logarithmic bounds in `reviews/sameaxis` §3". The floor `g = ĥ(G) ≥ 0.074` is **uniformFloor**: Prior, refereed there, with its finite check replayed in `reviews/rarity`.

**The integer inequalities.** Torsion changes neither heights nor pairings, so `h_i = n_i² g` and `⟨P_j, P_k⟩ = n_j n_k g`. Then:

- **Upper bound:** `2n_j n_k g ≤ 2X_i + ρ_i ≤ 2(n_i² g + 0.522) + 2.825`, so `n_j n_k − n_i² ≤ 1.9345/0.074 = 26.14`.
- **Lower bound:** `2n_j n_k g ≥ −X_i + ρ_i ≥ −n_i² g − 0.522 − 4.504`, so `−2n_j n_k − n_i² ≤ 5.026/0.074 = 67.92`.

Both match PART4.

**Why indices beyond 74 need not be searched.** The case analysis in PART4 is correct:

- all signs equal with `c > a` gives `|n| ≤ 27`;
- the mixed-sign case gives `a ≤ 9`, `s ≤ 34`, `b ≤ 74`.

As an independent check, `part4_index_bound.py` enumerates every nonzero triple with `|n| ≤ 300` satisfying all six inequalities, excluding `n_a = n_b = n_c`. The largest index is **34**, at `(−34, 1, 1)`. The analytic bound already rules out anything beyond 300, so 74 is safe with room to spare.

**Equal indices.** With `n_a = n_b = n_c`, the marks differ only by torsion, so three distinct marks need three distinct torsion offsets. That is impossible for torsion of order ≤ 2. For the flex group the marks are `Q, Q + F, Q − F` with `F = (0, m)`, `m² = 16d`. I derived the chord law by hand: the normalised ordinates are `z`, `(z−3)/(z+1)` and `(−z−3)/(z−1)`. Their pairwise product sum is `−9(z²−1)/(z²−1) = −9`, whereas the packet identity requires `−1`. This was also checked symbolically and numerically on `y² = x³ + 76²` (`part4_hand.out`).

**Sign.** A simultaneous sign change maps the word to `−n` with `G → −G`. The search runs over both signs of `n` and over all torsion offsets, and keeps any triple with three distinct positive abscissae satisfying the exact packet identity. Counting distinct ordinates `a < b < c` can over-count non-scalene triples, which is harmless, but cannot miss a scalene one.

**Is the generator a generator?**

- **Author's check:** `ellsaturation(E, ·, 53)` in the rank driver, plus Hermite in rank one: `I ≤ √(ĥ(G)₊/0.074)`, with a certified upper bound for `ĥ`. The recorded bounds are at most 18 < 53, so `I = 1` in all 2,779 rows.
- **Mine:** a fresh PARI generator, saturated to `⌊√(1.01 ĥ/0.074)⌋ + 2`. In one sampled class PARI's random point was 3 times a generator, and saturation recovered it; this confirms that the step matters.

**Independent check on 107 classes** (`part4_rankone.out`). The sample is all 19 rank-one classes with `|d| < 23`, all 25 rows with torsion of order 2 or 3, the 5 with the largest generator heights (up to `ĥ = 25.9`) and 60 random classes. Two primes below 2³¹ were used, with exact packet tests. The search found 0 positive scalene packets. It found only non-scalene exact packets: `(G,G,G)` on `d = −3`, `(−2G,−2G,G)` on `d = 5`, and `(G, G+T, G+T)` on `d = 32`.

**Worked examples by hand** (`part4_hand.out`):

- **`d = 3`:** `E: y² = x³ + 48`, descent `[1,1]`, class group certified, torsion trivial, `w = −1`. The generator is `G = (1, 7)`, with `ĥ = 0.8829` and index ≤ `√(0.8829/0.074) = 3.45`; saturation to 5 leaves it unchanged. There is no packet of any kind among `nG`, `|n| ≤ 74`.
- **`d = −3`:** `E: y² = x³ − 48`, `G = (4, 4)`, `ĥ = 0.2532`, index ≤ 1.85. The only packets are `(G, G, G)` and `(−G, −G, −G)`, with abscissae `(4, 4, 4)`. This is the line `(1,1,1)`, non-scalene, so there is no square.

## 4. The 79 rows that still use the Prior classification

**Why these rows.** For them `ellrank` gives `[1, 1, 0, []]`: no point at effort 1, nor in the author's effort-12 retries, and `ellheegner` did not finish. My own run gives the same for all 79, and all have `w = −1`. Without a generator the search cannot run, so the d-uniform Prior classification is used instead.

**The label is not exact.** PARI states that `r₁ ≤ R` and that `r₂ − R` is even if and only if `dim Sha[2]` is even, which is conjectural. With no point found, `r₁ = 1` rests on that conjecture. Unconditionally, these rows have rank ≤ 1, and the 2^∞-Selmer corank is 1 by 2-parity. Rank 1 follows if `Sha[2^∞]` is finite, or from Gross–Zagier–Kolyvagin once `L'(E,1) ≠ 0` is certified.

**The exclusion is unaffected.** If the rank is 0, the torsion argument applies. If it is 1, the Prior classification applies: its hypotheses hold because rank-one marks are nontorsion and the torsion is trivial in all 79 rows.

**The PART3 table.** The same remark applies to the five classes within `|d| ≤ 1000` (`−390, −466, −782, −817, −998`), which PART3 counted among its 963 rank-one rows.

## 5. Searched classes of rank ≥ 2

- **Index one, class by class.** The certified index bounds are at most 24. My cruder bound with the 0.074 floor reaches 803 in rank four. Saturation to 900 leaves both rank-four bases unchanged (`part4_saturation.out`).
- **Ellipses.** My ellipses are 0.977 to 1.000 times the author's, from tighter intervals.
- **No squares.** The 9 upgraded classes (heights 256 and 384, 16,723 to 29,755 points), the two rank-four classes (`h₀ = 96`) and 35 further classes all give 0 grids. The exact packets that do occur (`part4_search.out`) are completed by the refereed grid search to no grid.
- **Minimum and passage to `Z`.** The minimum cutoff 64 occurs in 34 rank-three rows: 25 new rows and the 9 rows carried over from PART3. The passage to `Z` is the refereed comparison `ĥ ≤ 2 log Z + log(36)/6`, valid for either sign of `D`.

## 6. The counted exception at `δ = 1/4096`

Both statements are correct, with the status noted.

- **"Covered up to `3001^4096`".** 3001 is prime. For `Z < 3001^4096` every class with `|d| ≤ Z^δ` has `|d| ≤ 3000`. Dependent boards outside (C3) have `|d| < z^δ` for their own `z`, by (C3), so they are covered up to and including `Z = 3001^4096`. "Covered" means the class has a row: ranks 0 and 1 are excluded at every height, while ranks ≥ 2 carry only finite cutoffs. PART4 says this.
- **"Empty up to `23^4096`".** The 44 classes with `|d| ≤ 22` have rank 0 (25 classes) or rank 1 (19 classes). All 19 rank-one classes are `excluded_rank_one_index74` with a certified generator, and none is a Prior row. The smallest class of rank ≥ 2 is `−23` (rank 2). So a board outside (C3) with `z ≤ 23^4096` has `|d| < 23` and cannot exist.
- **What this uses.** The torsion argument (unconditional) for the 25 rank-zero classes. For the 19 rank-one classes, the earlier attack's Gram intervals and floor, but not its classification. I re-checked all 19 classes independently. "Without the Prior classification" is accurate; "without Prior input" would not be.

## Clear defects

1. **`PART4.md` §1 and the CSV.** The 79 rows `excluded_rank_one_classification_Prior` are said to have "certified rank one". In fact they have certified rank ≤ 1, and rank one only under finiteness of `Sha[2^∞]`. Relabel them. The exclusion is unchanged, and five PART3 rows carry the same label.

## Weak concerns and optional remarks

- **Status of the rank-one rows.** In the README and abstract, say "using the earlier attack's Gram intervals (refereed there, constants re-certified here) and the uniform floor 0.074 (replayed here) in place of its classification". Then the dependence is stated exactly.
- **The index bound is not sharp.** The full system of six inequalities gives `|n| ≤ 34`. Searching to 74 is correct; a sentence noting the margin would help.
- **Rank one by Gross–Zagier–Kolyvagin.** A rigorous `L'(E,1) ≠ 0` certificate, analogous to the `L(E,1)` certificate, would make rank one unconditional in the 79 rows, though not the exclusion, which already holds.

## Paste-ready README row

> Class table for squares of cubes, `0 < |d| ≤ 3000`: all 5,900 signed sixth-power-free classes. Ranks 0 / 1 / 2 / 3 / 4 occur 2,158 / 2,858 / 796 / 86 / 2 times. Ranks are certified by PARI 2-descent with certified class groups. Thirty-two descent intervals `[0,2]` are settled by a rigorous lower bound for `L(E,1)` and Coates–Wiles. In 79 rows no point was found and only rank ≤ 1 is certified. Rank 0 (2,158 classes): no positive square of nine distinct cubes, unconditionally (torsion). Rank one with a certified generator (2,779 classes): an exact search over `nG + T`, `|n| ≤ 74`, finds no positive scalene packet. This gives a finite height cutoff with no further input. It gives exclusion at every height using the earlier attack's diagonal and transversal Gram intervals (refereed there, constants re-certified here) and the floor 0.074 (replayed here), but not its packet classification. The 79 rows without a generator use the earlier attack's classification (Prior). Ranks 2–4 (884 classes): complete searches of certified height balls find no square. The least cutoff is 64. Hence, granting the Prior classification for those 79 rows, every primitive positive square of nine distinct cubes with `|d| ≤ 3000` has `Z > 5·10¹³`. For the counted exception of the general theorem at `δ = 1/4096`, the table covers every class up to `Z = 3001^4096`. The exception is empty up to `Z = 23^4096`: the 44 classes with `|d| < 23` have rank ≤ 1 and are excluded at every height, by torsion or by the rank-one search with the Gram intervals, without the Prior classification
>
> Level: **Refereed** (enumeration, ranks on 581 sampled classes, the rank-one argument by hand and on 107 classes, searches on 46 classes and the C++ prefilter checked independently; 71 distinct search rows replayed identically; one labelling repair)

## Reproduction

From the repository root (PARI/GP 2.17.4; numpy only in the git-ignored venv of this folder; the C++ helper is compiled into that venv):

    python3 -B reviews/parity/part4_table_checks.py
    gp -q reviews/parity/part4_ranks.gp            # run inside reviews/parity (reads part4_rank_sample.gp)
    python3 -B reviews/parity/part4_central.py gp
    python3 -B reviews/parity/part4_index_bound.py
    gp -q reviews/parity/part4_hand.gp
    reviews/parity/.venv/bin/python -B reviews/parity/part4_rankone.py gp $(cat reviews/parity/part4_rankone_sample.txt)
    reviews/parity/.venv/bin/python -B reviews/parity/part4_search.py gp $(cat reviews/parity/part4_indep_sample.txt)
    gp -q reviews/parity/part4_saturation.gp
    c++ -O3 -std=c++17 exotic/parity/packet_prefilter.cpp -o reviews/parity/.venv/bin/packet-prefilter
    (cd exotic/parity && python3 -B cube_part4.py --ranks cube-class-ranks-3000.jsonl --base cube-class-table.csv \
        --helper ../../reviews/parity/.venv/bin/packet-prefilter --classes $(cat ../../reviews/parity/part4_search_sample.txt))
    python3 -B reviews/parity/part4_compare.py reviews/parity/part4_replay_*.csv

The weak-class replay adds `--weak-only --hi 1000`, and the Python-prefilter comparison omits `--helper`.

Outputs:

- table checks: `part4_table_checks.out`;
- ranks: `part4_ranks.out` and `part4_ranks_compare.out`;
- central values: `part4_central.out`;
- index bound: `part4_index_bound.out`;
- worked examples: `part4_hand.out`;
- rank-one check: `part4_rankone.out` and `part4_rankone_summary.out`;
- independent search: `part4_search.out` and `part4_search_summary.out`;
- saturation: `part4_saturation.out`;
- replays: `part4_replay_{sample,rank4,weak,cpp,python}.csv`.

## Not checked

- The full 5,900-row run. I replayed 71 distinct search rows (the 55 sampled rows of rank 2–3, both rank-four classes, the 9 upgraded weak classes, and 6 classes for the C++/Python comparison, one of which overlaps the 55), ranks for 581 classes, and all 32 central values.
- The 2,672 rank-one rows outside my sample of 107.
- The effort-12 and Heegner retries.
- The earlier attack's proofs of the Gram intervals themselves, used at their stated level.
