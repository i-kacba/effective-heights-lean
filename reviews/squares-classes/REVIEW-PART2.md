# Referee report, part 2: review of the author's `squares/classes/PART2.md` (step classes and centre bounds)

**Reviewed** (commit `c5cd702`): [`squares/classes/PART2.md`](../../squares/classes/PART2.md), with:
- the scripts `higher_ranks.gp`, `higher_ranks.py`, `rank_derivatives.py`, `centre_bounds.py`, `higher_near.py`;
- the data files `ranks-5000.jsonl`, `rank-one-derivatives.jsonl`, `step-classes-5000.csv`, `centre-bounds.csv`, `search-rank3-80.out`, `part2-checks.out`;
- the changes to `join.cpp` and `search.py` in that commit.

This is an adversarial review by the same referee as [`REVIEW.md`](REVIEW.md) (Part I), independent of the author. My scripts have the prefix `part2_`. Their outputs are in [`checks-part2.out`](checks-part2.out) and the replay in [`checks-part2-replay.out`](checks-part2-replay.out). I ran the author's programs from a private copy of the commit.

## Verdict

**The corollary of §1 is correct and its numbers are right.** I tried to break each step and could not. The class floors 1254 and 34 are **unconditional**:
- below 1254, the only classes whose rank bound needs more than 2-descent are the 13 found by the author, settled by `L′(E,1) > 0` and Gross–Zagier–Kolyvagin;
- below 34, the only such class is `n = 17`.

The author's pipeline settles `n = 17` only through PARI's Cassels pairing. I closed it independently by Tunnell (`A = 16 ≠ 2B = 8`).

**Two findings must be fixed before §1 is announced anywhere.**

1. **Credit (fixable, important for an outside announcement).** The half "both step classes have Mordell–Weil rank at least two", and with it the floor 34, is already in the literature:
   - **R. Heard**, *Magic squares of squares and elliptic divisibility sequences: the rank-one case* (working paper, dated November 5, 2026), Theorem 1.1 and Corollary 1.2, p. 2. The corollary says "n = sqf(d) is a congruent number with rank E_n(Q) ≥ 2 … Its elements up to 150 are 34, 41, 65, 137, 138, 145".
   - It was asserted earlier by **Cilleruelo–Granville**, *Lattice points on circles, squares in arithmetic progressions and sumsets of squares* (arXiv math/0608109, 2006; CRM Proc. Lecture Notes 43, AMS 2007), §8. There the justification cites Bremner–Silverman–Tzanakis, an integral-points theorem that does not apply to these rational doubles.

   PART2 credits Heard only with "a separate marked rank-one exclusion". **New** here, as far as I can find, is the other half: one step class has rank **at least three**, hence class ≥ 1254. It comes from the project's two-axis theorem. So do the size consequences.
2. **Scope of the table through 5000 (fixable).** In the author's pipeline, 424 rows get their rank from PARI's Cassels correction with no independent check. I closed 420 of them:
   - 331 rank-zero rows by Tunnell;
   - 89 rank-one rows by `L′(E,1) > 0`.

   The four rows `n = 1513, 2329, 3026, 4633` (2-Selmer bound 4, rank 2, root number +1) still rest on PARI's Cassels–Tate computation alone. So "exactly seven rank-three classes through 5000" (and the counts 241 / 7) are certified modulo that computation for four rows. **The floors 1254 and 34 do not depend on them.**

Everything else checks:
- **Size consequences.** 552, 5016, `e ≥ 75 → 85`, and largest root ≥ 114 all recompute.
- **Centre-bound table.** It reproduces byte for byte. My PARI recomputation gives exponents 1 to 17 above the author's rigorous lower bounds; extremes 357,282 at `n = 210` and 2,872,428 at `n = 761`.
- **Rank-three search.** It is sound, and the radius-80 certificate replays exactly: all seven per-class lines are identical. My own direct enumeration agrees exactly on all seven classes (42 comparisons at radii 2 and 3).
- **Changes to `join.cpp` and `search.py`.** They do not alter anything Part I certified. Rank-two labels, order and output are unchanged; the 195 radius-4 comparisons and the class-34 radius-512 certificate line are identical with the new binary.

| Item | Verdict | Level |
|---|---|---|
| §1 both step classes have rank ≥ 2; one has rank ≥ 3 | **Correct** | Written deduction from the refereed one-axis floor and the refereed two-axis theorem |
| §1 rank-three class ≥ 1254; other class ≥ 34; common class ≥ 1254 | **Correct, unconditional** | Plus the rank certificate (2-descent, GZK for 13 classes, Tunnell for `n = 17`) |
| §1 sizes 552, 5016, `e ≥ 85`, largest root ≥ 114 | **Correct** | Recomputed; uses Theorem §1 (24 divides the steps, centre floor) |
| §1 literature paragraph | **Needs correction** (finding 1) | — |
| §2 counts 1275 / 1519 / 241 / 7 through 5000 | **Correct**; four rows rest on PARI's Cassels pairing (finding 2) | Replayed; my own census agrees |
| §2 `n = 3805` and the 13 classes by `L′(E,1)` | **Correct** | Arb enclosures replayed; independently recomputed with CM coefficients; PARI `ellL1` agrees |
| §2 rank-three bases saturated | **Correct** | Replayed |
| §3 centre bounds `e > 10^{X_n}` | **Correct** | Exact interval certificate, replayed; recomputed |
| §4 rank-three search and near-board census | **Correct** | Replayed; independent direct enumeration |
| Changes to `join.cpp`, `search.py` | **No effect on Part I** | Regression replay |

## 1. The corollary

**Passage from marked rank to Mordell–Weil rank.**
- On the primitive board, the three marks of the `D`-axis lie in `E_D(Q)`. With `D = n_D k_D²`, the map `(x,y) ↦ (x/k_D², y/k_D³)` is an isomorphism `E_D → E_{n_D}` over Q. So marked rank ≤ `rank E_{n_D}(Q)`.
- **Non-primitive squares.** Dividing the roots by their gcd `g` divides `D, S, m` by `g²`, so the squarefree classes are unchanged.
- **Which step is `D`.** The statement is symmetric in the two axes. The steps are the two positive common differences of the additive layout, the deviations of the two top corners from the centre in the layout of Theorem §1. In Heard's Lucas form they are the diagonal differences `a, b`.

**Dependencies, checked.**
- **Rank ≥ 2 on each axis:** the one-axis floor, refereed twice (Part I §1, my `REVIEW.md` §1; and `sector23/PART2.md` §1). It is also Heard's Theorem 1.1.
- **Rank ≥ 3 on one axis:** the refereed two-axis theorem, directly. The one-axis floor is not needed for it.
- **1254:** the two-axis theorem plus "every squarefree `n < 1254` has rank ≤ 2".
- **34:** the one-axis floor plus "every squarefree `n < 34` has rank ≤ 1".
- **`n_D = n_S`:** both marked subgroups then lie in the same `E_n(Q)`, and the rank-three axis forces rank ≥ 3, so the common class is ≥ 1254, as the report says.

**Is the number 1254 attainable as a step class?** The statement is only a floor. Existence of a board in any class is open, and the report says so.

## 2. The rank certificate

**Below 1254.** `part2_selmer.gp` uses PARI's 2-Selmer bound before the Cassels correction. The squarefree `n < 1254` with bound ≥ 3 are exactly:

```
205, 221, 438, 445, 582, 646, 791, 799, 901, 943, 959, 1158, 1205
```

All have Selmer bound 3 and root number −1. The author obtains the same 13 from Monsky's nullity, with two implementations. For every other `n < 1254`, `rank ≤ 2` follows from 2-descent alone. This is unconditional: the cubic splits over Q, so no class group and no GRH is involved.

**The 13 classes and `n = 3805`, by `L′(E,1)`.** The formula `L′(E,1) = 2Σ(a_j/j)E₁(2πj/√N)` (root number −1) and the tail bound (`|a_j| ≤ 2j`) are correct.
- **The author's Arb enclosures** reproduce byte for byte.
- **My independent recomputation** (`part2_lderiv.py`) uses its own coefficients: the CM formula `a_p(E_n) = (n/p)·a_p(E_1)`, calibrated against direct point counts for all `p < 2000`. It is a different library (mpmath) with the same tail bound. All 14 values lie inside the author's intervals and are positive with margin.
- **PARI's `ellL1`** agrees to about `10⁻⁷`.

With modularity (classical for these CM curves) and Gross–Zagier–Kolyvagin, analytic rank one gives Mordell–Weil rank one. This is unconditional.

**Below 34.** The only squarefree `n < 34` with 2-Selmer bound ≥ 2 is `n = 17` (bound 2, root number +1). PARI's Cassels correction gives rank 0, and that is all the author's table uses. My literal signed scan gives Tunnell counts `A = 16`, `B = 4`, so `A ≠ 2B`. Then `L(E_17, 1) ≠ 0` (Tunnell's formula, numerically 2.5438), and rank 0 follows by Coates–Wiles. **So 34 is the smallest class of rank ≥ 2, unconditionally.**

**My own census through 5000** (`part2_ranks.gp`, `ellrank` plus my own Tunnell counts):
- certified counts 1275 / 1518 / 241 / 7, with `n = 3805` open at `[1, 3]`; it is rank one by the derivative, giving 1519;
- first rank two at 34, first rank three at 1254;
- the rank-three list equals the author's.

The author's `higher_ranks.gp → higher_ranks.py` reproduces `ranks-5000.jsonl` and `step-classes-5000.csv` byte for byte.

**Cassels dependence (finding 2).** 424 rows have their rank decided only by PARI's Cassels correction:
- **331 rank-zero rows:** all have Tunnell counts `A ≠ 2B` (`part2_cassels_free.gp`), hence rank 0 unconditionally.
- **89 rank-one rows** (Selmer bound 3, root −1): all have `L′(E,1) > 0` with margin (`part2_lderiv_extra.out`), hence rank 1 by GZK.
- **Four rank-two rows `1513, 2329, 3026, 4633`** (Selmer bound 4, root +1): nothing analytic proves rank ≤ 2 there. This affects only the completeness of the rank-three list through 5000.

As a by-product, **every Cassels-only row with `n ≤ 1000` is now independently closed**. That includes `n = 17` in Part I's table, which my first review had also accepted from PARI.

**Literature on 1254.**
- Dujella, Janfada and Salami (*J. Integer Seq.* 12 (2009), Art. 09.5.8, p. 2) write: "Wiman [26] proved that r(34) = 2, r(1254) = 3 and r(29274) = 4". The reference is A. Wiman, *Acta Math.* 77 (1945) 281–320.
- OEIS [A062693](https://oeis.org/A062693) (rank 3) lists exactly 1254, 2605, 2774, 3502, 4199, 4669, 4895 up to 5000, matching the table. It calls the list "conjectural" (analytic ranks) and cites Nemenzo, *Proc. Japan Acad.* 74A (1998) 29–31, Table IV.
- OEIS [A062695](https://oeis.org/A062695) is the rank-two list (53 terms up to 1000; it matched in Part I).

So the rank `r(1254) = 3` is Wiman's. The minimality of 1254, and of 34 for rank two, is certified **unconditionally** here; the published lists I found rest on analytic ranks.

**Rank-three bases.** Saturation at primes below 31, with the index bound `2U₁U₂U₃/μ³ < 31²` (Hadamard and `γ₃³ = 2`), replays. The bound and its inputs are the Part I ones, which I checked there.

## 3. Size consequences

These are recomputed in `part2_sizes.py`, from my own rank lists and Theorem §1 (primitive board: `24 | D, S`; `m > D + S`; all roots prime to 6; four distinct offsets, each `2XY` with `X² + Y² = e²`).
- **Least step of a class.** It is `n·k(n)²`, with the report's `k(n)`. I confirmed this against a direct search for every squarefree `n ≤ 5000`.
- **Least steps.** Over the classes of rank ≥ 2 the least step is `552 = 138·2²`. Over rank ≥ 3 it is `5016 = 1254·2²`.
- **Centre.** So `D + S ≥ 5568` and `e ≥ 75`. The least `e ≥ 75`, prime to 6, with at least four representations is `85 = 5·17`, with representations (84,13), (77,36), (75,40), (68,51).
- **Largest root.** The largest entry is at least `85² + 5568 = 12793`, so the largest root is at least 114.

At `e = 85` itself no two of the four offsets (2184, 5544, 6000, 6936) sum to a third, so 85 carries no board. The bound is only a necessary condition, and the report says it is weaker than the published centre searches.

## 4. Centre bounds and the rank-three search

**Centre bounds (§3).**
- The entrywise bound `ĥ(2(aA + bB)) ≥ 4·max(a²·det G/G₂₂, b²·det G/G₁₁)` is completing the square. It gives the slope `det G/max(G₁₁, G₂₂)`, which is at least the least eigenvalue I used in Part I, so the author's bound is the stronger one.
- The interval enclosure is sound:
  - seven exact normalised duplications reach a double, where the error lies in `[0, (log 2)/3]`;
  - the logarithm bounds are rigorous;
  - the polarisation interval is directed outwards.
- `centre_bounds.py` reproduces `centre-bounds.csv` byte for byte. My PARI recomputation (`part2_centre.gp`) gives exponents 1 to 17 above the author's, as lower bounds should be.
- The consequence "a board with `e ≤ 10^{357282}` has both step classes above 1000" is correct. Classes of rank ≤ 1 are excluded by Part I (i). The 53 rank-two classes are excluded below that height by the box. There is no class of rank ≥ 3 below 1254.

**Rank-three search (§4).**
- Labels are the sign representatives `(a,b,c) > 0` (lexicographic). The new join's rank-three labels match `((2R+1)³ − 1)/2`. The tests are those of Part I, already checked.
- The search has no dependency filter, so it also covers marked rank two inside a rank-three group.
- **Replay:** the radius-2 controls give 20,607 / 2,561 and 3,253 / 298; the radius-80 certificate (`search-rank3-80.out`) is reproduced exactly, all seven per-class lines identical, at about 15 minutes per class.
- **My direct enumeration** (`part2_rank3_direct.py`: exact rational doubles, own group law, exact progressions by lookup) gives modular candidate sets identical to the join:
  - radius 2: all seven classes, prime sets `{31,59}`, `{59,67}`, `{1013}`, `{1019,43}`; 28 comparisons, 3,694 candidates;
  - radius 3: all seven classes, `{1013}`, `{1019,43}`; 14 comparisons, 17,841 candidates.

  It finds no exact progression in either box.

**Near-board census.** It replays: radius 2 gives 39,711 choices and 28,191 six-square arrays, with none of seven to nine squares. Radius 6 gives 12,647,313 choices, one modular survivor, zero exact.

**The six-square example** checks exactly: steps 180,576 (class 1254) and 127,400 (class 26), six squares, distinct and positive.

## 5. Literature and credit

What I read directly:

| Source | What it contains |
|---|---|
| Bremner, *On squares of squares*, Acta Arith. 88 (1999) 289–297, pp. 290–291 | The doubled-point correspondence, credited to Robertson. The remark that the condition "seems to be a very restrictive condition, certainly when the rank of E(Q) is small". An example on `y² = x(x² − 1254²)`, "which has rank 3", with **ordinary** (not doubled) points. No rank theorem. |
| Cilleruelo–Granville, arXiv math/0608109v1 (2006), §8 | "In [7] it is proved that if there is such an arithmetic progression of rational points then the rank of E_Δ must be at least 2". Here [7] is Bremner–Silverman–Tzanakis, which concerns **integral** points. The ambient rank-two condition, stated with an inapplicable proof. |
| Heard, working paper dated November 5, 2026, Theorem 1.1 and Corollary 1.2, p. 2 | **The rank-two half of §1 and the floor 34**, with a proof (primitive divisors) and Lean checks modulo stated hypotheses. Heard also says "As far as we know, Lemma 3.1 and Theorem 1.1 are new". |
| Dujella–Janfada–Salami (2009); OEIS A062693, A062695 | Wiman's ranks `r(34) = 2`, `r(1254) = 3`; conjectural rank lists matching the table. |

**Not found:** any statement that one step class must have rank ≥ 3, or any class floor of 1254. I did **not** read Robertson (paywalled), Bremner II, Buell or Boyer's survey myself. The project's audit (`literature/novelty-squares/REPORT.md`) covers them and reports no such statement.

## Findings

**(a) Clear defects:** none in the mathematics.

**(b) Fixable gaps:**
1. **Credit (§1 "Literature check").**
   - Replace "Heard gives a separate marked rank-one exclusion in a working paper" with: "Heard (working paper, November 2026, Theorem 1.1 and Corollary 1.2) proves marked rank at least two on each triple and states rank `E_n(Q) ≥ 2` for both step classes, with smallest class 34. Cilleruelo–Granville §8 had asserted the ambient rank condition with a citation to an integral-points theorem."
   - Present the rank-three half and 1254 as the new part.
2. **`n = 17`.** Add Tunnell's counts for `n = 17` (`A = 16 ≠ 2B = 8`) to the certificate. Then the minimality of 34 no longer uses PARI's Cassels correction. §2's sentence "This checks every Cassels correction used for the minimality of 1254" is true for 1254 only.
3. **Through 5000.**
   - State that "unconditional" for every row means: 2-descent, Tunnell or GZK, plus PARI's Cassels–Tate computation for the rows it decides.
   - Either close `1513, 2329, 3026, 4633` by a second implementation (for example a 4-descent elsewhere), or qualify "exactly seven rank-three classes through 5000" accordingly.
   - The other 420 Cassels-only rows are closed by the referee's checks and could be cited.

**(c) Weak concerns:** none. Two optional notes: the bound `e ≥ 85` is far below the published centre searches, as the report says; and 85 itself carries no board.

## Paste-ready README row

| I | Magic squares of nine distinct integer squares, step classes. If `D, S` are the two steps and `n_D, n_S` their squarefree parts, both `E_n : y² = x³ − n²x` have Mordell–Weil rank at least two, and at least one has rank at least three. Hence the class of a rank-three axis is at least 1254 and the other class is at least 34 (a common class is at least 1254). On a primitive square the steps are at least 552 and 5016, the centre root at least 85 and the largest root at least 114. The rank-two half and the floor 34 are due to Heard (working paper, 2026, Thm 1.1 and Cor. 1.2), after an earlier assertion by Cilleruelo–Granville (2006, §8). The rank-three half and the floor 1254 are new here. In the 53 rank-two classes `n ≤ 1000` a board has `e > 10^{357,282}`. No board in the seven rank-three classes through 5000 has all marks at half-coordinate radius ≤ 80. Existence of a board is open | **Refereed** (adversarial; no mathematical defect; credit and scope wording repaired). Written deduction from the refereed two-axis theorem and one-axis rank floor; unconditional rank certificate (2-descent, Tunnell, Gross–Zagier–Kolyvagin; minimality of 1254 and 34 re-certified independently); exact search certificates replayed and cross-checked by direct enumeration | no hypothesis on any anomalous index | [`squares/classes/PART2.md`](squares/classes/PART2.md), [`reviews/squares-classes/REVIEW-PART2.md`](reviews/squares-classes/REVIEW-PART2.md) |

## The statement I would sign

> **Theorem.** Let a 3×3 magic square have nine distinct integer squares as entries, with centre `e²` and steps `D, S > 0`, its two additive common differences. Let `n_D, n_S` be the squarefree parts of `D, S`, and `E_n : y² = x³ − n²x`. Then:
> - `rank E_{n_D}(Q) ≥ 2` and `rank E_{n_S}(Q) ≥ 2`;
> - `max(rank E_{n_D}(Q), rank E_{n_S}(Q)) ≥ 3`.
>
> Consequently the class of an axis with three independent marks is at least 1254, and the other class is at least 34 (if `n_D = n_S`, the common class is at least 1254). If the square is primitive, then:
> - `24` divides `D` and `S`;
> - the two steps are at least 552 and 5016;
> - `e ≥ 85`;
> - the largest root is at least 114.

**Complete list of inputs:**
1. **The one-axis rank floor (refereed).** It is a deduction from the one-axis Gram inequalities of `squares/THEOREM.md` §2, refereed in `reviews/squares-22/REVIEW-PART3.md` §1.1, and was checked twice (Part I §1; `sector23/PART2.md` §1). An independent proof is Heard's Theorem 1.1.
2. **The two-axis theorem** of `squares/THEOREM.md`, refereed in two independent passes.
3. **Theorem §1 of `squares/THEOREM.md`.** It gives the primitive board, `24 | D, S`, `m > D + S`, and the centre floor by representations of `e²`.
4. **The rank certificate.** The 2-Selmer bound by 2-descent (equivalently Monsky's formula), which is unconditional here. Tunnell's theorem in its unconditional direction, for `n = 17`. Modularity (classical for CM curves) with Gross–Zagier and Kolyvagin, for the 13 classes below 1254 with Selmer bound 3. The certified enclosures of `L′(E,1)`, replayed and recomputed independently.
5. **Elementary isomorphisms** `E_D ≅ E_{n_D}` and the invariance of squarefree classes under scaling.

**What must not be said on its strength:**
- That a magic square of squares does or does not exist, or that one has been excluded in any class.
- That the rank-two half or the floor 34 is new. It is Heard's (2026), and was asserted earlier by Cilleruelo–Granville.
- That the classes 1254 or 34 occur. They are lower bounds.
- That the size bounds (`e ≥ 85`, largest root ≥ 114) improve on known searches. They are far weaker.
- That the list of rank-three classes through 5000 is unconditional, unless the four Cassels-only rows are closed.
- That `e > 10^{357,282}` holds for every board. It holds only for boards with a step class among the 53 rank-two classes `n ≤ 1000`.

## Not checked

- Robertson (paywalled), Bremner II, Buell and Boyer's survey, which I did not read myself.
- The refereed theorems used as inputs, which are not re-refereed here.
- The four Cassels-only rank-two rows `1513, 2329, 3026, 4633`.

## Reproduction

The private venv (git-ignored) has python-flint, mpmath, numpy and sympy. PARI/GP 2.17 is needed. Running times here:

```sh
gp -q -s 200000000 part2_ranks.gp            # 256 s; census through 5000
gp -q -s 200000000 part2_selmer.gp           # Selmer bound >= 3 below 1254, >= 2 below 34
gp -q -s 200000000 part2_cassels_free.gp     # Tunnell on the 331 Cassels-only rank-zero rows
gp -q -s 200000000 part2_centre.gp           # centre-bound exponents (reads rank2_bases.gp)
python -B part2_lderiv.py <gp> <rank-one-derivatives.jsonl>                 # 22 s, the 14 classes
python -B part2_lderiv.py <gp> <rank-one-derivatives.jsonl> <list of n>     # 61 s, the 89 rows
python -B part2_rank3_direct.py <ranks-5000.jsonl> <compiled join> 3 1254,2605,2774,3502,4199,4669,4895 1013 1019,43
python3 -B part2_sizes.py
```
