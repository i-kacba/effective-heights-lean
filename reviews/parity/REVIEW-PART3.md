# Referee report: `exotic/parity/PART3.md` (class table for squares of cubes, `0 < |d| ≤ 1000`)

Subject: commit `8bf5768` — `PART3.md`, `cube-class-table.csv`, `cube-class-ranks.jsonl`, `cube_class_ranks.gp`, `cube_class_search.py` — and the repaired `REPORT.md` and `PART2.md`.

## Verdict

**The table and the headline are correct. There is no defect in the mathematics.**

- **Replays.** I replayed the author's whole pipeline from scratch, using the files exactly as committed in `8bf5768`, extracted with `git show`. The working tree already holds the author's uncommitted PART4 edits to both scripts. The rank driver for all 1,968 classes took 24 s, and the search for all classes took 1 min 56 s. Both reproduce every field of the committed files except wall times. An earlier replay with the working-tree scripts gave identical output too; their defaults are unchanged.
- **Independent ranks.** I recomputed every rank, torsion group and root number independently. That run used fresh `ellrank` calls with a different seed and effort, plus `bnfcertify` on freshly built class groups. It agrees in all 1,968 classes.
- **Independent searches.** I re-implemented the bounded search independently: different primes, a tighter ellipse, and saturation checked by a separate route. On a sample of 63 of the 272 searched classes, which includes every rank-three class, the two classes of smallest `h₀` and both classes with torsion, it finds no square.
- **Headline.** `Z > 6,500,000` follows from the classes 229 and 257 (`h₀ = 32`), granting the earlier attack's rank floor.

Two things should change:

1. **Wrong citation for the rank-zero step.** The step from `L(E,1) ≠ 0` to rank 0 links to the Dokchitsers' root-number paper. The right source is Coates–Wiles (1977) for these CM curves, or Kolyvagin's theorem with modularity.
2. **The dependence on the Prior floor is overstated, in the author's favour.** The 733 rank-zero classes need no Prior input at all: an elementary argument excludes them (given below). Only the 963 rank-one classes rest on the earlier attack's rank floor.

## 1. Were the earlier repairs made?

| Repair asked for in `REVIEW.md` | Done? | Check |
|---|---|---|
| Replace the wrong-layout proof in REPORT §2 | **Yes, correctly** | The dictionary is now stated in the semi-magic layout `M_ij = L_{1−i−j, i−j+2}`. The proof uses `D(z) = H(yz, zx, xy)` and the simple zero `z₀ = p⁶/(1+p³)²`. By hand, `D'(z₀) = 2p⁶((1−p³)² − 1 − p⁶) = −4p⁹`. The real examples give `D = −3` and `6000`. The cube criterion `3 > 2v_p(3)` holds for every `p`, including 2 and 3 |
| Morgan–Smith citation | Yes | Title now *The Cassels–Tate pairing for finite Galois modules* |
| Label on Heard's theorem | Yes | REPORT §3 and §4 and PART2 §1 say "Heard's unrefereed November 2026 preprint" wherever the axis floor is used |
| Qualifier on "the three residual classes" | Yes | REPORT §2 and PART2 §3 say "the only classes with `0 < |d| ≤ 200` not excluded by the earlier attack (Prior)", and that the height exclusions do not depend on it. The PART2 statement now says "positive square of nine distinct cubes" and gives the `ĥ ~ h(x)/2` normalisation |

## 2. Per-claim table

Levels of evidence: **R** = replay of the author's code; **I** = independent re-implementation; **H** = checked by hand; **S** = source checked.

| Claim | Verdict | Evidence |
|---|---|---|
| 1,968 signed sixth-power-free classes with `0 < |d| ≤ 1000` | Correct | I: enumeration by factorisation gives the same set (984 magnitudes = 1000 − 15 − 1) |
| Certified ranks: 733 / 963 / 251 / 21 for ranks 0 / 1 / 2 / 3 | Correct | R: the rank driver replay is identical. I: all 1,968 classes, not only a sample. I used a fresh `ellrank` (effort 1, other seed) and `bnfcertify` on `bnfinit` of every field factor of `Q[x]/(x³+16d)`; all certified. 0 disagreements in `w`, rank or torsion order; parity `r ≡ (1−w)/2` holds in every class |
| Six intervals `[0,2]` (`d = −285, −505, −690, −789, −873, −938`) settled as rank 0 | Correct; the rank-zero theorem needs a better citation | H and R, details below. My independent run also returns `[0,2]` exactly for these six classes, and PARI's `lfun` gives `L(E,1) ≈ 9.54, 8.67, 8.23, 8.05, 7.92, 7.82` |
| Torsion orders: 1,931 trivial, 27 of order 3, 9 of order 2, 1 of order 6 | Correct | I: classical description of the torsion of `y² = x³ + k`, `0` disagreements |
| 1,696 classes of rank ≤ 1 excluded at every height | Correct; for rank 0 it holds even without the Prior floor | H: §3 below |
| 272 bounded classes: index one, certified ellipse, no square | Correct | R: identical output for all 272. I: 63 classes, 0 grids, details below |
| `N(d) = ⌊(h₀ − 3/5)/4.60518⌋` gives `Z > 10^{N(d)}` | Correct | I: every row, with exact rationals |
| Headline `Z > 6,500,000`, granting the Prior floor | Correct | H: §5 |
| Remark on the counted exception of the general theorem | Correct | H: §6 |
| Summary figures (`h₀` ranges, median ellipses 1,524 / 1,265, index maxima 13 / 20, 126 s) | Correct | I: from the table |

### The six rank-zero certificates

**The formula.** For `w = +1`, `L(E,1) = 2 Σ_{n≥1} (a_n/n) e^{−2πn/√N}`; this is the standard split of the Mellin integral at `1/√N`. Since `|a_n| ≤ τ(n)√n ≤ 2n` (Hasse at good primes, `|a_p| ≤ 1` at bad primes, multiplicativity), the tail beyond `M` is at most `2q^{M+1}/(1−q)`.

**The code** (`nonzero_central_value`) bounds everything outwards:

- **`π`:** Machin's formula with alternating series, so the partial sum is a lower bound and the next term gives the upper bound.
- **`√N`:** an integer square root at scale `2^{96}`.
- **`e^{−x}`:** an alternating series. This needs `0 < x < 1`, which holds because every conductor here exceeds `4π²`.
- **The sum:** each term `a_n q^n / n` is rounded outwards in integers, and the tail is added.

The interval is disjoint from 0 by a huge margin (`L(E,1) ≥ 7.8`). The replay reproduced the certificate for all six classes.

**The theorem.** `L(E,1) ≠ 0` implies `E(Q)` finite for these curves by **Coates–Wiles** (Invent. Math. 39, 1977), since `y² = x³ + k` has CM by `Z[ω]`. Kolyvagin (with Gross–Zagier, the nonvanishing of auxiliary twists, and modularity) gives the same. The reference that PART3 links for this step (arXiv 0906.1815, Dokchitser–Dokchitser) is about parity and is not a source for it.

## 3. The 1,696 classes of rank ≤ 1

**The statement used.** It is the earlier attack's classification, refereed there after exact replacement of a floating filter; see `reviews/prior-cubes-vectors/DIGEST.md`, the scalene classification, and `reviews/prior-cubes/REVIEW.md` §§2.3 and 7:

> Let `(a, b, c)` be a primitive integer line with `abcD ≠ 0` whose three marks on `E_d` are nontorsion and have pairwise distinct abscissae. The marks span rank one only for permutations of `(1, −2, −3)` or of its negation, in class 432, where two of the abscissae are negative.

Every positive grid of distinct cubes has a scalene transversal; a proof is below.

**Its level in this attack.** Prior, refereed there. Here the finite parts are kernel-checked in `classical/rank-one`, and the classification itself depends on named hypotheses, four of which are elementary and not yet formalised. The table and PART3 say "Prior, refereed within that attack", which is honest.

**Does rank ≤ 1 of the curve really exclude a square?** Yes, by the following steps.

- **Marked rank ≤ ambient rank.** This is trivial.
- **Marks are nontorsion in every rank-one class.** A mark has `x = 4bc/s² > 0` and `y = ±4(B + C − A)/s³ ≠ 0`; the latter is Euler's theorem for exponent 3. A rational torsion point with `x > 0` and `y ≠ 0` exists only when `16d` is a sixth power (`d = 4`, the point `(8, ±24)`) or `16d = −432u⁶` (`d = −27`, the point `(12, ±36)`). Both of those classes have rank 0, so in every rank-one class all nine marks are nontorsion and the classification applies.
- **A scalene transversal always exists.** This is the earlier argument, which I re-derived. Sort the additive table so that the entries increase along rows and columns. The main diagonal then has the off-transversal coefficients `g₁₂g₂₁ < g₁₃g₃₁ < g₂₃g₃₂`, since every factor increases strictly. It is scalene.
- **Non-scalene packets do not matter.** The argument uses only this one scalene transversal.

**Rank 0 is elementary.** If `E_d(Q)` is finite, all nine marks are torsion points with `x > 0` and `y ≠ 0`. So `d ∈ {4, −27}`, and all nine marks share one abscissa. In each packet, `4bc = 4ac = 4ab` forces `A = B = C`.

- Then `D = H(A, A, A) = −3A² < 0`, which excludes `d = 4`.
- For `d = −27`, equal coefficients in all six packets give `M_1j M_2j`, `M_1j M_3j` and `M_2j M_3j` independent of `j`. Hence `M_1j² = (M_1j M_2j)(M_1j M_3j)/(M_2j M_3j)` is independent of `j`, and the first row is constant, contradicting distinctness.

So the 733 rank-zero rows hold unconditionally. Only the 963 rank-one rows use the Prior floor. The table's label `excluded_by_rank_floor_Prior` is honest but overstates the dependence.

## 4. The 272 searched classes

- **Index one, class by class.** Every bounded row carries `basis_certificate = exact_height_index_and_PARIsaturation` with index bound ≤ 20 < 53, and saturation below 53 was done in the rank driver, so the index is 1 in each class, not only the three of PART2. I checked the code:
  - **Hermite's inequality** is applied as `I² ≤ γ_r^r det G / μ^r` with the correct `γ_r^r` table.
  - **`det G` is bounded above** by an upper form that dominates `G`: the matrix difference is diagonally dominant, so `det(upper) ≥ det G`.
  - **`μ`** is the larger of an enumeration floor and the uniform floor 0.074 (Prior; replayed in `reviews/rarity`). The enumeration finds every point with `ĥ ≤ 1/2`, since `h(t) ≤ 6(ĥ + log(72)/6)`, `b⁶ ≤ M` and `|a|³ ≤ 16|d|M`.
  - **Independent check:** I also used the cruder floor 0.074 with PARI saturation to 200, and to 400 for classes 894 and −993. It confirms index one in all 63 sampled classes (`part3_search.out`, `part3_saturation.out`).
- **`h₀` and the ellipse.** The lower form is moved below `G` and the exact LDL recursion enumerates every integer vector under it, together with all torsion translates. With 6 duplications my ellipses are 0.981 to 1.000 times the author's sizes, as expected from tighter intervals.
- **No square lost.** The modular screen rejects a prime on any degenerate reduction and falls back to the full list if all three primes fail. It drops only the identity and bare torsion points with `x ≤ 0`, neither of which can be a mark.
- **My independent run (63 classes).**
  - It finds 58 exact rational packets in 17 classes; 32 of them have all three abscissae positive.
  - No grid is found.
  - Classes 361 and 900 (torsion `Z/3`) are included.
  - All 21 rank-three classes are included; they also carry the weakest bounds (`h₀ = 32` and `48`).
- **`N(d)`** agrees with the formula in every row.

## 5. The headline

The minimum `h₀` among the 272 bounded rows is 32, in the rank-three classes 229 and 257. A primitive square there with `Z ≤ 6.5·10⁶` would have every mark of height at most `2 log Z + log(36)/6 = 31.97 < 32`. That bound uses `4BC ≤ 4Z¹²` and `|D| ≤ 3Z¹²`, valid for either sign of `D`. The square would therefore be in the searched set, which is empty. The precise threshold is `Z > e^{(32 − log(36)/6)/2} = 6.59·10⁶`. All other bounded classes give larger thresholds. Rank-zero classes are empty unconditionally, and rank-one classes are empty given the Prior floor. So the headline holds as stated, "granting the Prior floor", for the primitive square of every class with `|d| ≤ 1000`.

## 6. The remark on the counted exception

The remark is correct.

- **What the general theorem counts.** By `general/theorem/INSTANCES.md` (C3), a board with `x ≥ δ log z` has its relations in the box. The dependent boards outside (C3) therefore lie in `log|d| < δ log Z` and are counted by (C2). The table covers the whole physical locus, so it applies to the part of that exception with `|d| ≤ 1000`.
- **The per-class count.** Packing in rank `r_d` with floor 0.074 gives `t_d (1 + 2√(h/0.074))^{r_d}` points of height ≤ `h = 2 log Z + 0.6`. The refereed four-point inverse gives the fourth power, and `r_d ≤ 3` gives `O((1 + log Z)⁶)` for the slice.
- **Wording.** It is a bound on all boards in these classes, not only on those outside (C3). The remark's wording allows this.

## Clear defects

1. **PART3, "Exact central-value certificate", citation.** Cite Coates–Wiles (CM curves) or Kolyvagin together with modularity for "`L(E,1) ≠ 0` implies rank 0", not arXiv 0906.1815. The certificate itself is rigorous.

## Weak concerns and optional remarks

- **Rank-zero rows.** Relabel the 733 rank-zero rows as excluded unconditionally, using the elementary argument of §3, and say that only the 963 rank-one rows use the Prior floor. Also add one sentence on why the Prior classification's hypothesis "marks nontorsion" holds in every rank-one class.
- **Packet survivors.** The `packet_survivors` column counts active points, not packets. A one-line explanation in PART3 would prevent misreading.

## Paste-ready README row

> Class table for squares of cubes: all 1,968 signed sixth-power-free classes with `0 < |d| ≤ 1000`, each with a certified rank (PARI `ellrank` with certified class groups; six rank intervals `[0,2]` settled as rank 0 by a rigorous lower bound for `L(E,1)` and Coates–Wiles). In 733 classes the rank is 0 and no positive square of nine distinct cubes exists, by an elementary argument: the marks would be torsion, which is possible only in classes 4 and −27, and there it forces a constant row. In 963 classes the rank is 1 and a square is excluded by the earlier attack's rank floor (Prior; refereed there). In the other 272 classes (ranks 2 and 3, index-one bases certified class by class) a complete search of a certified height ball finds no square, independently of the Prior floor and of all prior class exclusions. Consequence, granting the Prior floor for the rank-one classes: every primitive positive square of nine distinct cubes with `|d| ≤ 1000` has largest root `Z > 6,500,000` (minimum at classes 229 and 257, `h₀ = 32`); the table gives stronger bounds class by class. This also bounds from below the small-class boards in the counted exception of the general theorem, and gives an explicit `O((1 + log Z)⁶)` count of all boards in that slice
>
> Level: **Refereed** (author's pipeline replayed completely; ranks recomputed independently in all classes; searches re-implemented independently on 63 classes including every rank-three class; one citation to repair)

## Reproduction

From the repository root (PARI/GP 2.17.4; numpy only in the git-ignored venv of this folder). The first two commands replay the author's scripts as committed in `8bf5768`. Extract them with `git show 8bf5768:exotic/parity/<file>`, together with `cube_height_search.py` and `exotic/wildcard/grid_search.py`, into a fresh directory `C`:

    CUBE_D_LO=1 CUBE_D_HI=1000 gp -fq C/cube_class_ranks.gp </dev/null > reviews/parity/part3_ranks_committed.jsonl
    (cd C && python3 -B cube_class_search.py --hi 1000 --target 1800 --reuse-part2 \
        --ranks <repo>/reviews/parity/part3_ranks_committed.jsonl > <repo>/reviews/parity/part3_search_committed.csv)
    gp -q reviews/parity/part3_ranks.gp </dev/null > reviews/parity/part3_ranks.out
    python3 -B reviews/parity/part3_table_checks.py
    reviews/parity/.venv/bin/python -B reviews/parity/part3_search.py gp $(cat reviews/parity/part3_sample.txt)
    gp -q reviews/parity/part3_saturation.gp

Outputs:

- the two replays: `part3_ranks_committed.jsonl` (24 s) and `part3_search_committed.csv` (1 min 56 s), each identical to the committed file except wall times;
- independent ranks: `part3_ranks.out` (31 s);
- table checks: `part3_table_checks.out`;
- the independent search: `part3_search.out` (22 s);
- saturation for classes 894 and −993: `part3_saturation.out`.

## Not checked

- The calibration run to 300 and the wall-time figures; the sum of 126 s does match the table.
- The author's own five-class brute-force comparison and the with/without-prefilter control. My independent search replaces both.
- The earlier attack's rank-one classification itself; it is used at its Prior level.
- An independent implementation of the author's enumeration floor. I used the uniform 0.074 floor and saturation instead.
