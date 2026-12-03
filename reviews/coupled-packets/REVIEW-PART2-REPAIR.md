# Referee confirmation: repair of coupled packets, Part II (commit `8cb35da`)

Follow-up to [`REVIEW-PART2.md`](REVIEW-PART2.md). Nothing outside this folder was modified.

**Outcome: the repair is confirmed.**

- Both screens now implement the direct condition.
- Every corrected count in PART2 equals mine.
- The Δ = 5 orbit set equals my independent one.
- The audit of the other searches is right.
- PART2 states the repair, the inputs and the scope accurately, and adds no new claim.

The README row can drop "with a repair pending"; suggested wording is in §5.

## 1. The new screens are the direct condition: confirmed

- **`bounded.cpp`, `Search::signs_pass`.** The body is identical to my corrected copy [`part2_bounded_fixed.cpp`](part2_bounded_fixed.cpp). The permutations are orderings of the additive rows and columns, and the cell at ordered position `(s,t)` is the packet cell `(2(a+b), 2(a−b)) mod 3` with `(a,b) = (r_s, c_t)`. The opposite-pair test reads the same orderings. The only other change is an `#ifndef` guard around `main` for the test driver.
- **`torsion_small.cpp`, `SearchT::sign_pass`.** It has the same layout fix as [`part2_torsion_small_fixed.cpp`](part2_torsion_small_fixed.cpp), and the `|S| ≥ 2` cut is removed. Its remaining extra cuts are valid:
  - an equal pair must be negative (`y_a + y_b = −8c³`);
  - two lifts of one free label carry opposite signs.
- **Exhaustive comparison, run now.**
  - The author's `check_sign_screen.py` on the two compiled screens gives **70,300 patterns, 11,953 accepted, 0 mismatches** for each screen.
  - Independently, [`part2_repair_check.py`](part2_repair_check.py) feeds my own enumeration of the data to the same compiled production screens and compares with my direct implementation from `part2_signs_compare.py`. Result: **0 mismatches** for both screens ([output](out/part2_repair_check.txt)).

## 2. Corrected counts: confirmed

**Re-derived now** from the committed code:

| Item | Result |
|---|---|
| `bounded 5 2` | 0, 0, 6, **48,247**, **4,778** orbits for Δ = 1, …, 5 |
| `bounded 3 3 3` | **88,830** orbits |
| `local_screen` on Δ ≤ 5 | 468 → **283** at Δ = 4, 44 → **19** at Δ = 5; hence **47,964** local rejections at Δ = 4 |
| `torsion_small`, Δ = 1 | **52 + 52** order-two candidates, 0 + 0 order-three |
| `torsion_real.py` on those 104 | **0** survivors |
| Δ ≤ 5 orbit lines | byte-identical to my corrected copy's output |
| Δ = 5 orbit set vs my 4,778 independent keys (`part2_compare_counts.py`) | **4,778, none missing on either side** |

**Compared with my earlier corrected runs** (not rerun; these are the runs in `REVIEW-PART2.md` §4 and [`out/part2_replay_counts.txt`](out/part2_replay_counts.txt)):

| Δ | Grid orbits | Pass local | Pass real | Undecided |
|---:|---:|---:|---:|---:|
| 6 | 200,720 ✓ | 6,753 ✓ | 95 ✓ | 71 ✓ |
| 7 | 36,884 ✓ | 965 ✓ | 13 ✓ | 11 ✓ |
| 8 | 2,519,329 ✓ | 89,234 ✓ | 2,400 ✓ | 2,110 ✓ |
| 9 | 109,893 ✓ | 10,583 ✓ | 358 ✓ | 333 ✓ |
| 10 | 1,965,508 ✓ | 65,434 ✓ | — | — |
| 11 | 182,414 ✓ | 4,607 ✓ | 148 ✓ | 143 ✓ |

As before, the Δ = 6 and 7 real and Cayley columns were recomputed in full. The Δ = 8, 9 and 11 columns follow from equality of the local-survivor sets, plus the single extra Δ = 8 local board, which fails the real-log test. At Δ = 3 with all words, the corrected `276 → 60 → 2` agrees with my earlier run: the 15 restored orbits all fail at p = 5. The partial Δ = 2 torsion counts are marked superseded, with no claim made.

## 3. REPORT.md and packet-rank2 never used the defective screen: confirmed

- **Part I's `short_boards.py`.** It builds `add_pos = ((r+c)%3, (r−c)%3)` from the actual packet cells and takes ranks as `rows.index(r)`, `cols.index(c)`; that is, the permutations are additive orderings. Packet-row and column permutations occur only in `normalize`, for orbit keys. This is the screen I verified in Part I, and its six survivors match my independent enumeration.
- **The other Part I scripts** contain no grid sign screen: `lattice_sieve.py`, the pair, cross and triple certificates, `parallel_*`, `latin_tangents.py` and `cayley_sieve.py`.
- **`classical/packet-rank2`.** The scripts are `relations.py`, `geometry.py`, `scan.gp`, `small_points.py`, `identities.py` and `height_floor.py`. They work on single packets or relation words and never assemble a 3×3 grid. The only "ideal" there is a Singular ideal.
- **Part II's later stages.** `real_log_screen.py` and `torsion_real.py` use genuine additive templates (`rows.index`), as I noted in `REVIEW-PART2.md` §2.3.

## 4. PART2.md states the repair, inputs and scope accurately: confirmed

**The new and changed text:**

- the Outcomes paragraph, which names the repair and the external inputs: earlier-attack inputs, identity classification, collision lemma, Fermat, Olson, and PARI bounds for 12 twist classes;
- a "Screen repair and independent checks" paragraph;
- an "Audit of the other searches";
- the corrected table and its notes (41 boards added at Δ = 6, one at Δ = 8, all excluded by the real check);
- the Δ = 3 all-word and Δ = 1 torsion paragraphs with the new counts;
- re-measured timings in the cost paragraph (268 s → 533 s at Δ = 8 under load, with the scaled scenarios changed accordingly);
- the Δ = 2 torsion paragraph, reduced to "unfinished; earlier counts superseded";
- an updated replay that includes the screen comparison and my Δ = 5 key comparison.

**Nothing beyond the repair.** I found no new mathematical claim and no widened scope:

- the three headline statements are unchanged;
- the real and algebraic coverage still says Δ ≤ 9 and 11;
- "the full range requires a new argument" is kept.

The only additions are the timings and the replay script, which are not claims.

**One small precision.** The "Proof status" sentence "the referee independently checked … the corrected enumerations against the available independent checks" is accurate if read as: the independent enumeration covered Δ = 5; Δ = 4 and Δ = 3 with all words were covered by checking the restored boards individually; Δ ≥ 6 was not covered independently. Optional sharper wording: "independently enumerated at Δ = 5 and cross-checked elsewhere".

## 5. README wording

The current row can drop "with a repair" and "The repaired files await the referee's confirmation". The descriptive sentence about the defect should read as history, not as an open finding.

For the status cell I consider this safe:

> **Refereed** (computer-assisted; conditional on the two earlier-attack inputs and PARI 2-descent rank bounds; enumerators repaired after review and re-verified: exhaustive screen comparison, independent orbit set at `Δ = 5`)

Suggested replacement for the defect sentence in the statement cell:

> An earlier version of the enumerators dropped admissible boards (2 orbits at `Δ = 4`, 29 at `Δ = 5`, 15 at `Δ = 3` with all words, 71 torsion candidates at `Δ = 1`). The repaired enumerators restore them, all fail the report's later tests, and the corrected `Δ = 5` orbit set equals an independent enumeration.

The rest of the row stays as is. That covers the corrected counts, the undecided orbits 71, 11, 2,110, 333 and 143, unfinished Δ = 2 torsion, and the sector `h/μ < 97` not reached. Keeping "conditional on … PARI rank bounds" in the status matters: the level is computer-assisted with Prior inputs, not unconditional.

## Reproduction

`/usr/bin/time` is not installed on this machine, so none was used.

~~~sh
cd classical/coupled-packets
c++ -std=c++17 -O2 check_sign_screen.cpp -o $BIN/check_bounded
c++ -std=c++17 -O2 -DCHECK_TORSION check_sign_screen.cpp -o $BIN/check_torsion
python3 -B check_sign_screen.py $BIN/check_bounded $BIN/check_torsion
cd ../../reviews/coupled-packets
python3 -B part2_repair_check.py $BIN/check_bounded $BIN/check_torsion
python3 -B part2_compare_counts.py 5 out/part2_independent_D5.keys $BIN/b52.txt   # b52 = bounded 5 2
~~~
