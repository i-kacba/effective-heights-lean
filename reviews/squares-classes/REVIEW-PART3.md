# Referee report: centre bounds by squarefree step class (`squares/classes/PART3.md`)

**Reviewed** (commit `5555337`): [`squares/classes/PART3.md`](../../squares/classes/PART3.md), with `census_20000.gp`, `census_20000.py`,
`census-20000.csv`, `cassels-derivatives-20000.jsonl`, `ranks-20000.jsonl`, `rank3-centre-20000.csv`, `rank3_centre.py`,
`check_rank3_census.py`, `rank3-independent.out`, `axis_search.py`, `axis_join.cpp`, `finite_curve.hpp` and the `axis-*.out` certificates.

This is an adversarial review by a referee independent of the author. My files, all prefixed `part3_`:

| File | Output | What it does |
|---|---|---|
| `part3_make_input.py` | [`part3_input.gp`](part3_input.gp) | Copies the author's tables (the objects under test) into PARI syntax |
| [`part3_census.gp`](part3_census.gp) | [`part3_census.out`](part3_census.out) | My own PARI re-certification of the census |
| [`part3_rank2_points.gp`](part3_rank2_points.gp) | [`part3_rank2_points.out`](part3_rank2_points.out) | Explicit rank-two witnesses via 2-isogenies |
| [`part3_heights.gp`](part3_heights.gp) | [`part3_heights.out`](part3_heights.out) | The 33 centre exponents from PARI heights |
| [`part3_direct.py`](part3_direct.py) | [`part3_direct.out`](part3_direct.out) | Exact enumeration on small boxes; the screen counts recomputed from exact abscissae |
| [`part3_author_prefix.py`](part3_author_prefix.py) | [`part3_author_prefix.out`](part3_author_prefix.out) | Runs the author's unchanged join binary at a shorter key prefix |
| — | [`part3_author_join_r7.out`](part3_author_join_r7.out) | The author's production driver at radius 7, full prefix, for the same five classes |
| — | [`part3_replay_15655.out`](part3_replay_15655.out) | The author's production certificate for the weakest class, replayed |

**The PART2 repairs are done.**
- `PART2.md` §1 now credits Heard (working paper, 2026, Thm 1.1 and Cor. 1.2) for the rank-two half and the floor 34.
- For the four flagged rows `1513, 2329, 3026, 4633`, eclib's second descent gives rank at most two ([`rank3-independent.out`](../../squares/classes/rank3-independent.out), "upper n 2 2"). They no longer rest on PARI's Cassels–Tate pairing alone. eclib is not installed here, so I could not replay that run. PARI's bound and the root numbers (+1) agree.

## Verdict

**No defect found. All four claims hold as stated.** I tried to break each claim and could not.

- **(i) The logic is complete.** The proof uses only the axis whose three marks are independent. That axis lies in a class of rank at least 3, and through 20,000 those are exactly the 33 searched classes. The class of the other axis never enters, so the worry about an axis of marked rank two inside a higher-rank class does not arise. Even if it did, the rank-three searches enumerate every triple of lattice doubles in the box, of any marked rank. The passage from box radii to exponents is correct: my floating-point recomputation of all 33 exponents is never smaller than the table, and exceeds it by at most 2. The minima 30,038 at `n = 15655` and 52,111 at `n = 1254` are confirmed.
- **(ii) The census holds.**
  - The counts 5,227 / 6,055 / 840 / 33, plus five `[0,2]` intervals, make 12,160 rows.
  - PARI's `ell2cover`, a different routine from the `ellrank` behind the census, gives the 2-Selmer rank equal to the census Monsky column on **all 12,160** squarefree `n ≤ 20000`.
  - **All 33 rank-three classes** are re-certified: Selmer rank 3, three points independent modulo `2E + E[2]`, root number −1, and index bound `2 det G/μ³ ≤ 147.6 < 31²` with PARI saturation below it.
  - **All 50 sampled rank-two classes above 5,000** are re-certified. In five of them, PARI's lower bound 2 is witnessed only through a 2-isogenous curve; I carried those points back explicitly.
  - **The five intervals** are confirmed: rank at most 2, root number +1, and Tunnell's equality `A = 2B`, so rank 0 cannot be proved.

  "Unconditional" is accurate; what it rests on is listed in §2 below.
- **(iii) The searches are sound.** I read the code line by line. Exact enumeration with my own group law finds **no progression** in the radius-7 box (1,687 sign representatives, every unordered endpoint pair) for five classes: `1254, 4669, 9430, 13317, 15655`. These include both classes with `3 | n` and two even classes. My counts from exact abscissae **equal the author's join counts at every stage** for all five, at prefixes 2 and 4: up to 99,180,103 candidate triples. The production certificate of the weakest class (`15655`, radius 80) replays identically.
- **(iv) Holds.** The per-class bounds and their combination are correct. The rank-two bound `e > 10^{357,282}` was refereed in Part II.

| Claim | Verdict | Level |
|---|---|---|
| (i) a step class `≥ 1254`; `e > 10^30,038` if both classes `≤ 20000`; `e > 10^52,111` if both `≤ 5000`; also non-primitive | **Correct as stated** | Deduction from refereed theorems and the exact certificates of (ii)–(iv) |
| (ii) census 5,227 / 6,055 / 840 / 33 and five `[0,2]`; upper bounds unconditional | **Correct as stated** | Exact computation. Selmer ranks recomputed for all 12,160; the 33, 50 rank-two classes and the five intervals re-certified |
| (ii) the 33 are exactly the classes of rank `≥ 3` through 20,000, with saturated bases | **Correct** | Monsky (all rows) + Cassels corrections, each confirmed by eclib or `L′` (author) + saturation recomputed (referee) |
| (iii) no exact progression in the certified boxes | **Correct** | Exact computation. Code read; independent counts equal to the author's at small radius; one production certificate replayed |
| (iv) per-class exponents; minima 30,038 and 52,111; `10^357,282` for the 53 rank-two classes | **Correct** | Exponents recomputed; rank-two bound from Part II (refereed) |

## 1. Claim (i): the logic

**Which axis carries the argument.** By the refereed two-axis theorem, every magic square of nine distinct squares has an axis with three independent marks. They lie on `E_n(Q)`, where `n` is the squarefree part of that axis's step, so `rank E_n(Q) ≥ 3`. Part II (refereed) excludes every such class below 1254, which gives the first sentence. Suppose both squarefree parts are at most 20,000. The census leaves exactly 33 classes of rank at least three, all of rank exactly three, so the independent axis is in one of them.

**The other axis is never used.** It may be in:
- a rank-two class;
- one of the five `[0,2]` classes;
- one of the 33.

The argument needs none of these cases.

**The question about an axis of marked rank two in a higher-rank class.** It would matter only if the proof needed the other axis. It does not. And for the 33 classes it is covered anyway.
- **Labels.** The join enumerates one sign representative of every nonzero label `(a,b,c)` with `max |·| ≤ R`: `((2R+1)³−1)/2` labels. This count is checked in `axis_join.cpp` and on every certificate line.
- **Triples.** It takes every unordered endpoint pair and every middle other than the two endpoints.
- **No rank filter.** None appears in the join, the large-prime test or the exact confirmation.

So any axis whose step class is one of the 33 has a mark outside the certified box, whatever its marked rank. That is why the per-class bound in the report holds "regardless of whether that axis spans rank two or three". The Part I search covers the 53 rank-two classes through 1,000 in the same way, for marked rank one or two.

**Remaining inputs, checked.**
- **Marks as lattice doubles.** Each mark is `2Q`, with `Q = Σ a_i G_i + T` and `T ∈ E[2]`, so each mark equals `2Σ a_i G_i`. This needs rank exactly three and a saturated basis, both re-certified in §2.
- **Labels determine marks.** Labels that differ modulo sign give distinct abscissae, by independence.
- **Height cap.** The cap `ĥ(P) < log e + ½ log 2` is stated on `E_D` for the primitive board, and canonical heights are invariant under `E_D ≅ E_n`.
- **Non-primitive squares.** Dividing the roots by their gcd `g` divides `D` and `S` by `g²`. The squarefree parts are unchanged, and `e` can only decrease.

**From box radii to exponents.**
- Cauchy–Schwarz in the `G` inner product gives `v_i² ≤ (G⁻¹)_ii vᵀGv`, so `ĥ(2Σv_iG_i) ≥ 4‖v‖²_∞ det G / max_i C_ii`.
- With `‖v‖_∞ ≥ R+1` and the cap, `log e > 4(R+1)²λ − ½ log 2`.
- The interval arithmetic in `rank3_centre.py` is outward. For `det G` it takes the lower bounds of the positive terms and the upper bounds of the subtracted ones. The minors use upper bounds, and `λ_L = det_L / max(minor_U)`.
- Every table radius equals the largest radius at which that class's certificate completed with zero exact progressions (33 of 33, checked against the `axis-*.out` headers).

**Exponents recomputed** ([`part3_heights.out`](part3_heights.out)). PARI's height is twice the report's normalisation `ĥ ~ h(x)/2`; the script calibrates this factor and finds 2.00004. From PARI's height matrix at 60 digits, my `X_n` equals the table value in 14 rows and exceeds it by 1 or 2 in 19, never less. This is the expected direction against rigorous lower bounds.
- The smallest exponent is 30,038, at 15655.
- Among the seven classes through 5,000 the smallest is 1254: 52,113 in mine, 52,111 in the table.

## 2. Claim (ii): the census

**Tallies** (`census-20000.csv`):
- 5,227 / 6,055 / 840 / 33 exact ranks, plus five `[0,2]` intervals, make 12,160 rows.
- Certificates: 8,597 descent, 3,042 Part II, 506 Tunnell, 15 derivative.
- The rows with upper bound at least three are exactly the 33.
- Monsky nullities: 3,155 / 5,526 / 2,861 with nullity 0 / 1 / 2, then 562 with nullity 3 and 56 with nullity 4.

**Re-certification with my own PARI script** ([`part3_census.out`](part3_census.out), [`part3_rank2_points.out`](part3_rank2_points.out)).

1. **Census-wide Selmer ranks.** I calibrated `#ell2cover(E) − 2` on `n = 1, 5, 34, 1254`. It equals the census Monsky nullity for **all 12,160** squarefree `n ≤ 20000`. `ell2cover` builds the everywhere-locally-soluble 2-coverings directly, independently of the Monsky matrix and of `ellrank`.
2. **The 33 rank-three classes.** For each class:
   - Selmer rank 3, so rank `≤ 3` unconditionally;
   - the three basis points lie on the curve;
   - their Kummer images, together with `E[2]`, have `F_2`-rank 5. This proves independence and 2-saturation;
   - root number −1;
   - the Hermite bound `index² ≤ 2 det G / μ³`, with `μ = log n/8 + (5/16) log 2` from Voutier–Yabuta, is at most 147.6 (`< 31² = 961`), and PARI's `ellsaturation` below that bound leaves the lattice unchanged. The author's Hadamard form of the bound is weaker but also below `31²`.
   - **33 of 33 pass.**
3. **Fifty random rank-two classes above 5,000** (seeded).
   - **Upper bound 2.** In 48, plain 2-descent gives Selmer rank 2. In `12994, 19762`, the Selmer rank is 4 and PARI's Cassels pairing lowers the bound to 2, which eclib confirms (`rank3-independent.out`).
   - **Lower bound 2.** In 45, `ellrank` lists two points whose Kummer images are independent.
   - **The other five.** For `8258, 12809, 13513, 15763, 18562`, `ellrank` reports lower bound 2 but lists only **one** point on `E_n`, at any effort and with 40 random seeds. The second unit of rank comes from a point on a 2-isogenous curve. I found points on the three 2-isogenous curves and mapped them back with the explicit dual isogeny `(X, Y) ↦ (Y²/4X², Y(a² − 4b − X²)/8X²)`, checked on the curve. That gives two independent points on `E_n` in all five; the smallest regulator is 399.
   - **All 50 re-certified.**
4. **The five intervals.**
   - Selmer rank 2 for `7747, 12603, 16147`, and 4 for `9809, 12937`. For the last two, the Cassels pairing lowers the bound to 2, and eclib confirms it.
   - Root number +1 in all five.
   - Tunnell counts `(A, B) = (192, 96), (512, 256), (240, 120), (128, 64), (240, 120)`. So `A = 2B` and `L(E,1) = 0`, and rank 0 cannot be proved unconditionally.
   - These classes have rank at most 2, which is all (i) needs.
5. **The `L′` rows** (numerical check of the author's Arb enclosures). These are the 16 rows with Monsky nullity 3 and no Cassels correction (one below 5,000, 15 above), plus 20 of the 104 Cassels rows that eclib left at 3. All 36 have root number −1 and `L′(E,1) > 0`, the smallest value being 5.96. So rank is 1 by Gross–Zagier–Kolyvagin.

**What "unconditional" rests on.** No hypothesis such as GRH or BSD is used. The class-group step is trivial, since `x³ − n²x` splits over `Q`.

| Input | Used for | Second implementation |
|---|---|---|
| Monsky's formula for the 2-Selmer rank | every bound `≤ 2` from nullity `≤ 2` (11,542 classes) and `≤ 3` for the 33 | PARI's `ell2cover`, all 12,160 rows (referee) |
| PARI's Cassels–Tate pairing on `Sel²` | the 569 rows where it lowers nullity `≥ 3` below 3 | eclib second descent on 465 (author; not replayed here). On the other 104 the bound is not used: root number −1 and `L′ > 0` give rank 1 |
| the same pairing | 1,413 rows with nullity 2 and Sha[2] detected (rank 0) | **none**. This affects only the rank-zero count, not (i) |
| Tunnell (via Waldspurger) with Coates–Wiles | the 506 rank-zero rows certified by Tunnell | not replayed; irrelevant to (i) |
| modularity, Gross–Zagier, Kolyvagin; Arb enclosures of `L′(E_n,1)` | 16 + 104 rows (cutoff) and the 15 + Part II rank-one rows | 36 rows checked numerically (referee) |
| Voutier–Yabuta, Hermite's `γ_3³ = 2`, saturation below 31 | the 33 bases | recomputed (referee); odd primes replayed by the author's independent check |

**For (i), only the rank-three cutoff matters.** It rests on four groups of rows:
- Monsky nullity `≤ 2`: 11,542 rows;
- nullity exactly 3: the 33;
- `L′ > 0`: 16 rows;
- the 569 Cassels rows, each confirmed by a second method (eclib or `L′`).

## 3. Claim (iii): the searches

**Soundness: the code, read line by line.** A triple is discarded only when one of the following tests fails.

1. **2- and 3-adic depth and digits.**
   - All cells are prime to 6, so the three abscissae `(e² + iS)/k²` have equal depth `r = v_p(k)`.
   - Depths of 4 or more are merged into one state, which only weakens the test.
   - The digit is `(log_E/p^r)^{-2}` mod `p^k`, with `k = min(5, 4r + 2v_2(n))` at 2 and `k = 3` at 3. I re-derived `t²x ≡ 1` and `log_E(t)/t ≡ 1` modulo `p^{4r+2v_p(n)}` from `x − n²/x = t⁻²` and the series `Σ(−1)^j C(2j,j) n^{2j} t^{4j+1}/(4j+1)`. Denominators `3 | 4j+1` cost far fewer digits than the degree gains.
   - The logs are computed to `2^9`, and to `3^7` (or `3^8` before division by 3), which covers `r + k ≤ 8`.
   - At `3 | n`, non-formal doubles are smooth cusp points, and the cusp-parameter sum decides formality, as proved in the report.
   - The midpoint at 2 keeps both lifts `s/2` and `s/2 + 2^{k−1}`.
2. **Seven good primes `≡ 3 (mod 8)`.** The abscissae are either all integral or all poles, both by the board (no root is divisible by `p`) and by the progression (`−1` and `2` are nonsquares mod `p`). Poles require all three to be poles. Integral endpoints fix the middle residue.
3. **Large primes.** The midpoint must hold, or the poles must form an allowed pattern: three poles, or two when `p ≢ 3 (mod 8)`. `1000000007 ≡ 7` and `1000000009 ≡ 1 (mod 8)`, so pole pairs are correctly let through.

`multiples()` steps by `2g`, so every key is a residue of the mark itself. With labels up to 160 nothing overflows: codes fit 16 bits, residues 31 bits.

**Independent comparison** ([`part3_direct.out`](part3_direct.out) against [`part3_author_prefix.out`](part3_author_prefix.out)). The production driver always uses all nine key levels; at radius 7 these leave no survivor. I therefore also ran the author's **unchanged** binary at key prefixes 2 and 4, through a harness that builds its input with the author's own `input_row`. My script computes the abscissae exactly, with its own group law. It derives the depth and digit states from `p^{2r}x` directly rather than from logs, and counts the same screens.

| Class | Prefix 2 (2- and 3-adic levels only) | Prefix 4 (+ two good primes) | Large-prime stages | Exact progressions, no screening |
|---:|---:|---:|---|---:|
| 1254 (`2·3·11·19`) | 30,558,593 = 30,558,593 | 156,066 = 156,066 | 0, 0 = 0, 0 | 0 |
| 4669 | 4,112,873 = 4,112,873 | 179,633 = 179,633 | 0, 0 = 0, 0 | 0 |
| 9430 (even) | 3,033,042 = 3,033,042 | 131,898 = 131,898 | 0, 0 = 0, 0 | 0 |
| 13317 (`3·23·193`) | 99,180,103 = 99,180,103 | 4,408,772 = 4,408,772 | 0, 0 = 0, 0 | 0 |
| 15655 | 4,166,749 = 4,166,749 | 561,635 = 561,635 | 0, 0 = 0, 0 | 0 |

Each cell shows the author's count first and mine second. All counts agree at every stage, at radius 7 (1,687 sign representatives, 1,422,141 unordered pairs per class). This checks three things on several hundred million candidate triples: the log-based digit computation, including the cusp branch at `3 | n`; the prefix-tree join; and its completeness. My unscreened exact enumeration finds no progression in any of the five boxes. At the full prefix of nine levels, my counts are `0, 0, 0` for all five classes. This equals the author's production driver at radius 7 ([`part3_author_join_r7.out`](part3_author_join_r7.out)).

**Production replay** ([`part3_replay_15655.out`](part3_replay_15655.out)). The author's driver and binary, run unchanged from a private build, reproduce the certificate line of the weakest class in `axis-extended-80.out` exactly. That line has 2,086,640 labels, 29,661,127 survivors after the nine-level prefix, none after either large prime, and no exact progression. The run takes 20 s, with a peak of 192 MB. This is the class that sets the uniform exponent 30,038.

## 4. Findings by category

**(a) Clear defects.** None.

**(b) Fixable gaps.** None that affect the claims.

**(c) Weak concerns.**
- **eclib not replayed.** For the 465 Cassels rows with root number +1, the rank-three cutoff rests on PARI's Cassels pairing and the author's eclib log. I could check only the PARI side here, plus the census-wide Selmer ranks.
- **1,413 rank-zero rows on one implementation.** These have Selmer rank 2 and rank 0 only by PARI's Cassels pairing. The report says so ("some exact lower-rank counts still use PARI's Cassels computation"). A README phrase such as "certified exact ranks" should not suggest that every row was checked twice.
- **Production certificates.** I replayed one in full (the weakest class) and compared every stage at small radius. The other production boxes rest on the same code.

**(d) Remarks.**
- **Unrecorded rank-two witnesses.** For rank-two rows, PARI's `ellrank` can report lower bound 2 with a single point on `E_n`: 5 of my 50 samples. The census records no witnesses, so these lower bounds can be replayed only through PARI's isogeny descent. Recording two points per rank-two row would make the 840 independently checkable. This does not affect (i).
- **A stronger per-class statement is already proved.** If either step's class is one of the 33, then `e > 10^{X_n}`, whatever the marked rank of that axis. It could be stated as such.
- **The exponents are conservative.** The Cauchy–Schwarz bound is not the lattice minimum outside the box.

## The statement I would sign

> **Theorem.** Let a 3×3 magic square have nine distinct integer squares as entries, with centre `e²` and steps `D, S > 0`. Let `n_D, n_S` be the squarefree parts of `D, S`, and `E_n : y² = x³ − n²x`. Then:
> 1. `max(n_D, n_S) ≥ 1254`.
> 2. If `n_D` or `n_S` is one of the 33 squarefree `n ≤ 20000` with `rank E_n(Q) ≥ 3` (listed in `rank3-centre-20000.csv`), then `e > 10^{X_n}` with the exponent `X_n` of that table, whatever the marked rank of that axis.
> 3. If `n_D` or `n_S` is one of the 53 squarefree `n ≤ 1000` with `rank E_n(Q) = 2`, then `e > 10^{357,282}`.
> 4. Hence, if `n_D, n_S ≤ 20000` then `e > 10^{30,038}`, and if `n_D, n_S ≤ 5000` then `e > 10^{52,111}`.
>
> All four statements hold for primitive and non-primitive squares alike.

**Inputs:**
1. **The two-axis theorem** of `squares/THEOREM.md` (refereed twice).
2. **The one-axis height cap** `ĥ(P_i) < log e + ½ log 2` and the primitive board facts of `squares/THEOREM.md` §§1–2 (refereed).
3. **The Part II rank floor** (refereed): rank at most 2 for every `n < 1254`.
4. **The census through 20,000.**
   - Monsky's formula, cross-checked against `ell2cover` on all rows.
   - PARI's Cassels–Tate corrections, confirmed for the cutoff by eclib's second descent (author's run).
   - `L′(E_n,1) > 0` with Gross–Zagier–Kolyvagin (author's Arb enclosures).
   - Rank exactly three and saturated bases for the 33 (re-certified here).
5. **The box certificates** `axis-*.out` (exact computation; code read; small-radius stages reproduced independently; one production run replayed).
6. **The height intervals** of `rank3-centre-20000.csv` (outward rounding; recomputed here in floating point).
7. **For statement 3:** the Part I radius-512 search and the Part II height bound (refereed).

**What must not be said on its strength:**
- That a magic square of squares does not exist, or that any class is excluded. Each bound applies only to marks inside the searched boxes. Every class remains open beyond its box.
- That `e > 10^{30,038}` holds for every magic square of squares. It needs both squarefree parts at most 20,000, or one of them in the list of 33. A class of rank at least three above 20,000 is unconstrained here.
- That the step classes are bounded. Only the floor 1254 is proved, and it is a lower bound.
- That the census was checked twice on every row. The 1,413 rank-zero rows that use Cassels rest on PARI alone.
- That the five interval classes have rank 0 or 2. Unconditionally they have rank at most 2.
- That the exponents are sharp. They are rigorous lower bounds from a Cauchy–Schwarz estimate.

## Not replayed

These were not replayed, and nothing was left unfinished for lack of memory:
- **eclib second descent.** For the 465 Cassels rows with root number +1, the bound rests on the author's eclib log. eclib is not installed on this machine, and the Sage install here is broken.
- **The `L′` enclosures.** I did not rerun the author's Arb enclosures of `L′(E_n,1)`. I checked 36 of the 120 cutoff rows numerically with PARI.
- **Tunnell-only rank-zero rows.** The 506 Tunnell rows and the 1,413 Cassels-only rank-zero rows were not replayed. Neither affects (i).
- **Production certificates.** Of the 11 production files, only the weakest class (`15655`, radius 80) was replayed. The others share its code, which was validated at small radius.
- **The census itself.** The author's census driver through 20,000 was not rerun. My checks recompute its Selmer column on all rows and re-certify a sample.

## Paste-ready README row

```
| I | Magic squares of squares, centre bounds by squarefree step class. A magic square of nine distinct integer squares has a step with squarefree part at least 1254. If either squarefree part is one of the 33 classes `n ≤ 20,000` of rank at least three, then `e > 10^{X_n}` with the tabulated `X_n` (whatever the marked rank of that axis); if either is one of the 53 rank-two classes through 1,000, `e > 10^357,282`. Hence if neither squarefree part exceeds 20,000, `e > 10^30,038`, and if neither exceeds 5,000, `e > 10^52,111` (also for non-primitive squares). The rank census through 20,000 has 5,227, 6,055, 840 and 33 classes of rank zero, one, two and three, with five classes of rank interval `[0,2]`; all upper bounds are unconditional, and the 33 rank-three classes, each with a saturated basis, are exactly the classes of rank at least three in that range. The searches found no exact progression with all three marks in the certified boxes: marked radius 320 for class 1254, 256 for the other six classes through 5,000, and 160 to 224 for the remaining 26. Marks outside the boxes and classes above 20,000 remain open | **Refereed** (adversarial; no defect). Deduction from the refereed two-axis theorem, height cap and rank floor, with exact certificates. Census: 2-Selmer ranks recomputed for all 12,160 classes with a second PARI routine; the 33 rank-three classes, 50 rank-two classes and the five intervals re-certified; the rank-three cutoff confirmed by eclib second descent or `L′ > 0`. Searches: code read, all screen stages reproduced by independent exact code on five classes, the weakest production certificate replayed. Exponents recomputed | index 2: refereed | [`squares/classes/PART3.md`](squares/classes/PART3.md), [`census`](squares/classes/census-20000.csv), [`centre bounds`](squares/classes/rank3-centre-20000.csv), [`review`](reviews/squares-classes/REVIEW-PART3.md) |
```

## Reproduction

From the repository root, with PARI/GP 2.17, Python 3.10+ and a C++17 compiler. Peak memory is below 1 GB throughout.

```bash
scratch="$(mktemp -d)"
python3 -B reviews/squares-classes/part3_make_input.py
nice -n 19 gp -fq < reviews/squares-classes/part3_heights.gp > "$scratch/heights.out"
nice -n 19 gp -fq < reviews/squares-classes/part3_census.gp > "$scratch/census.out"          # about 2 minutes
nice -n 19 gp -fq < reviews/squares-classes/part3_rank2_points.gp > "$scratch/rank2.out"
nice -n 19 c++ -std=c++17 -O3 squares/classes/axis_join.cpp -o "$scratch/axis"
for pre in 2 4; do
  nice -n 19 python3 -B reviews/squares-classes/part3_author_prefix.py "$scratch/axis" 7 $pre 1254 4669 9430 13317 15655
  nice -n 19 python3 -B reviews/squares-classes/part3_direct.py 7 1254 4669 9430 13317 15655 --prefix $pre
done
nice -n 19 python3 -B reviews/squares-classes/part3_direct.py 7 1254 4669 9430 13317 15655 --prefix 9
nice -n 19 python3 -B squares/classes/axis_search.py "$scratch/axis" 80 --only 15655
```

The `.out` files omit PARI's stack-size warnings.
