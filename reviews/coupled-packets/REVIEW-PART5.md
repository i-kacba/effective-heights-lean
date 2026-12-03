# Referee report: coupled packets, Part V (`classical/coupled-packets/PART5.md`, commit `4d3fc0d`)

This is a bounded review, done while the attack was being wound down. I read every proof in full, replayed the slices that fit in a few minutes, recomputed one algebraic certificate by an independent route, and ran one independent completeness check. Heavy re-enumerations I did not run are listed in §8. I was read-only on the author's folder. My scripts are `part5_identities.py` and, shared with Part VI, `part6_census_check.py`. Outputs are in [`out/`](out/).

## Verdict

**The main theorem holds, with one evidence gap and no defect found.** On every twist, a positive semi-magic square of nine distinct rational cubes with a torsion-free marked group of rank two has Δ > 6, for arbitrary packet words.

- **The replay is exact.** At the commit, Δ = 4 gives 5 outputs, all removed at 11. Δ = 5 gives 486 outputs: 317 removed at 11, 165 by the real test, 1 by an equal-sum pair, 1 at 17 and 2 at 29. Δ = 6 gives 7,692 outputs with the stage counts of the §4 table. The algebraic stage reproduces the 41-orbit ledger `part5_delta6.txt` byte for byte. All four certificate scripts pass.
- **Independent checks.**
  - I recomputed the nine-distinct Δ = 6 certificate from the board itself, with multiplication maps interpolated exactly from PARI's group law. I get degree 264, irreducible factors of degrees 78 and 186.
  - The chord ordinate eliminant, the repeated-packet normalisation, the two-torsion translation maps and the Fermat-cubic inputs check symbolically or numerically.
  - The admissible twist classes in the ledger, B = −16/27 and 64/729, are the sextic classes of −432 and 1, both of rank 0.
- **Evidence gap: completeness with long words at Δ = 5, 6.** PART5's own full-word comparator at Δ = 4 was stopped unfinished. I enumerated all free Δ = 4 boards independently, with no word bound. The search emits a subset of my set, and every orbit it drops fails a refereed Part IV certificate at 5 or 11 (Part VI review, §3). At Δ = 5 and 6, completeness with long words rests on the search code alone.
- **The word-two extension through Δ = 13** rests on Part IV (refereed, Δ ≤ 11) and the Δ = 12, 13 slices. I did not replay those two slices.
- **The torsion partial result (C₂, Δ = 3)** holds, but the shipped command gives different counts from the prose (F1). Part VI supersedes it.

## Per-claim table

| Claim | Status | Evidence here |
|---|---|---|
| Δ ≤ 6, free marked group, arbitrary words | **Correct** | full replay at Δ = 4, 5, 6; ledger identical; four certificate scripts; one certificate recomputed independently; Δ = 4 completeness checked independently |
| Word bound two through Δ = 13 | **Plausible, not replayed** | Part IV refereed for Δ ≤ 11; Δ = 12, 13 slices not run |
| C₂ at Δ = 3 excluded | **Correct, counts differ from prose** | shipped command: 494 outputs, all excluded at 11 |
| §1 cofactor word bound, torsion reduction, tag gauge | **Correct** | read |
| §1 pair uniqueness and one-direction elimination | **Correct** | translation maps and twist classes checked; (12a) now refereed |
| §2 singleton norm test | **Correct as a bound; not used by the census** | read; Fermat nonvanishing inputs checked |
| §3 repeated-mark and cross-direction eliminations | **Correct** | identities checked symbolically; three relayed records replayed, one recomputed |

## 1. Removing the word bound, and the torsion reduction

- **Cofactor word bound.** The primitive relation of a rank-two packet is the cofactor triple divided by its gcd, so every entry is at most Δ in absolute value.
- **Torsion classification and repeated-label chord branch.** These are correct:
  - two-torsion exactly when B is a cube;
  - three-torsion from the flex when B is a square, or from the class −432;
  - B = −3s² rules out a marked C₃ at positive rank;
  - with two-torsion, B = −3s² = −r³ forces B = −27a⁶, a rank-zero class.
- **Gauge action.** The action of the lift gauge on the tags is free because the labels generate ℤ².

## 2. The 41 algebraic leaves and their certificates

The ledger has 21 extended one-direction multiplication maps, 6 repeated-mark normalisations and 14 cross-direction ordinate identities. These follow 11 equal-sum Cayley pairs and 1 earlier multiple map. Each kind is sound.

- **One-direction maps.** The translation by T = (r, 0) on y² = x³ − r³ is X ↦ (X + 2)/(X − 1), y ↦ −3y/(X − 1)². I checked it on 14 rational points. For the free case, `part5_cayley.py` keeps linear factors and even quadratics in Y. It discards a root only when PARI bounds the rank of its twist class by one, which is sound for a marked rank-two group. The two classes that arise are −432 and 1, both rank zero.
- **Repeated-mark normalisation.** The trace of (R, R, J) gives 2y_R·y_J = x_R³ − 2y_R², so x_J³ = x_R⁶/(2y_R)². Hence 2y_R is a cube, and R = (x, ½), J = (x², x³ − ½), B = ¼ − x³ satisfy every equation. I verified this symbolically.
- **Cross-direction identity.** For a chord y = mx + b I recomputed e₁ = m³ + 3b, e₂ = 3b², e₃ = b³ − Bm³ and the eliminant 27(e₃ + Be₁)² = e₂(e₂ + 9B)².
- **The three relayed records.** All three replay as stated:
  - repeated record: degree 195, factors 1, 1, 3, 62, 128, with torsion roots ½ and 1;
  - last repeat: 190 → 62, 128; 212 → 1, 1, 1, 69, 140 with root 0; trace gcd constant;
  - nine-distinct record: 264 → 78, 186.

  For the nine-distinct record I derived the readings w(A + 2V) = 1/(u₁u₅), w(3V) = u₃ and w(−A − 5V) = u₁u₅u₆ from the last row and middle column of the board. I built F₃ and F₅ by exact interpolation and F₆ = F₂ ∘ F₃, then substituted into the eliminant in the normalisation y = KY. I obtained the same degree-264 numerator, with no factor of degree ≤ 2 ([output](out/part5_identities.txt)).

## 3. The census replay

All slices were run with the search at commit `4d3fc0d`, using the Part V filter with primes 17–71:

| Slice | Outputs | Later exclusions | Matches §4 |
|---|---:|:---|:---|
| free Δ = 4 | 5 | 5 at 11 | yes |
| free Δ = 5 | 486 | 317 at 11, 165 real, 1 pair, 1 at 17, 2 at 29 | yes |
| free Δ = 6 | 7,692 | 2,797 at 11, 4,830 real, 11 pairs, 1 multiple map, 5/1/6 at 17/23/29, 41 to algebra | yes; algebra ledger identical |
| C₂, Δ = 3 | 494 | 494 at 11 | conclusion yes, counts no (F1) |

Peak memory was below 250 MB, in the Δ = 6 filter.

**Completeness.** The search intersects local masks while building prefixes, so a coding slip could silently drop an orbit. PART5's own checks are the torsion calibrations and the word-two Δ = 5 comparison. Its full-word Δ = 4 comparator was stopped. My Δ = 4 check (Part VI review, §3) closes that slice independently. Δ = 5 and 6 with words longer than two have no independent enumeration.

## 4. The singleton norm test (§2)

The determinant identity d_j z_i − d_i z_j = det(P_i, P_j) log W is the planar Plücker relation. s_i ≡ −z_i³ holds to the stated precision because ℓ = u + O(u⁷). The trace at O gives Σz_i³ ≡ 0 mod p^{5n}, and the divisibility of N(d₁³ + d₂³ + d₃³) follows.

The nonvanishing input checks:

- #E(𝔽₇) = #E(𝔽₁₃) = 9 for y² = x³ − 432;
- the PARI rank bounds are 0 for y² = x³ − 432 and for y² = x³ + 16.

So the Fermat cubic has only its nine trivial points over ℚ(ω). The mass bound is a statement about the singleton component and is not used by the census. The remark on the Part IV family is consistent with my Part IV review.

## 5. Findings

- **F1 (presentation).** §4 says the C₂, Δ = 3 census had 4,399 orbits, left 39 after lift and real screens, and lost all 39 at 5. The replay command shipped in §5 gives 494 outputs, all excluded at 11. Part VI's table uses 494. The conclusion stands. Either cite the older run as unreproduced or replace the counts.
- **F2 (evidence gap, not a defect).** The full-word completeness at Δ = 5 and 6 has no independent check (§3).

## 6. README

**Paste-ready row:**

> | I | Rank 2, exact exclusion, fifth report. A positive semi-magic square of nine distinct rational cubes with a torsion-free marked group of rank two has `Δ ≥ 7`, with arbitrary packet words, on every twist (ambient torsion allowed). The 41 algebraic leaves at `Δ = 6` are closed by exact one-direction multiplication maps, repeated-mark normalisation and a cross-direction chord-ordinate identity. At word bound two the exclusion extends through `Δ = 13` (with Part IV). Torsion: `C₂` at `Δ = 3` excluded | **Refereed** (computer-assisted; full replay at `Δ ≤ 6`; one certificate recomputed independently; independent full-word completeness check at `Δ = 4` only; `Δ = 12, 13` slices not replayed) | not used | [`classical/coupled-packets/PART5.md`](classical/coupled-packets/PART5.md), [`reviews/coupled-packets/REVIEW-PART5.md`](reviews/coupled-packets/REVIEW-PART5.md) |

**Statements safe to put in the README, with evidence level:**

1. For a positive semi-magic square of nine distinct rational cubes whose cell marks generate a torsion-free group of rank two, `Δ ≥ 7`, whatever the packet words. **Computer-assisted, refereed.** It uses (12a) (refereed), Prior, Lean `mark_ne_neg`, the PARI rank bounds and the Parts II–IV screens. Completeness of the long-word search at `Δ = 5, 6` is not independently checked.
2. A repeated packet `(R, R, J)` forces `R = (x, ½)`, `J = (x², x³ − ½)`, `B = ¼ − x³` up to scaling. **Written proof, refereed.**
3. Three ordinates of a collinear triple satisfy `27(e₃ + Be₁)² = e₂(e₂ + 9B)²`. **Written proof, refereed.**
4. The singleton norm divisibility `p^{2n} | N(d₁³ + d₂³ + d₃³)` holds (`p^{4n}` at inert `p`), and the cube sum is nonzero. **Written proof, refereed;** not used by any census.

## 7. Reproduction

From `classical/coupled-packets` at commit `4d3fc0d` (`part5_search.cpp`, `part5_lift5.hpp`, `local_screen.cpp` of that commit), the §5 commands for `d = 4, 5, 6`, the algebra diff and `search 3 2`. From `reviews/coupled-packets`:

~~~sh
$PYTHON -B part5_identities.py          # identities, Fermat inputs, nine-distinct certificate
~~~

## 8. What I did not check

- The word-two slices Δ = 12 and 13 (621 and 22 outputs). The search was not rerun.
- Independent enumeration at Δ = 5 and 6 with long words.
- An independent recomputation of the 21 one-direction and 6 repeated-mark certificates. The author's scripts were replayed.
- The proof details of the refereed preferred-sum invariant used in §2.
