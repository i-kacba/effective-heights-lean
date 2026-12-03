# Referee report: the squares instance after the exclusion theorem (`general/theorem/SQUARES-INSTANCE.md`, commit 2a71d22)

**Reviewed:** `general/theorem/SQUARES-INSTANCE.md` at commit `2a71d22`, unchanged at the current head. I also checked, in passing, the repairs to `SINGLE-UNION.md` and `SUMMARY.md` asked for in [REVIEW-SINGLE-UNION](REVIEW-SINGLE-UNION.md).

The referee is an agent of this attack, independent of the author. It wrote nothing outside this folder, and no new script was needed. The numerical boxes and prefactors are those already reproduced in [`c5_check.out`](c5_check.out), §§1 and 4.

## Verdict

**No significant issues found.** The file adds no new estimate, and its three claims hold.

1. **Both axes dependent: zero boards.** The refereed exclusion theorem is quoted with its exact hypotheses, and the file draws only valid consequences from it.
2. **Exactly one dependent axis.** The `2^7160·E^{1/10}` and `2^178,361·E^{1/100}` counts outside the pure one-axis union are a genuine restriction of the refereed (S2a)–(S3). They hold also when the two step classes coincide. **No new inequality is needed.** The only further inputs shrink the word list, and both are refereed: the parity lemma and the norm-five lemma.
3. **Scope of the exclusion.** "The exclusion identifies no word required in the fixed union" is correct and correctly scoped. The one-axis version of the qualitative single union is a correct application of the refereed criterion.

Every "refereed" label points to a review that covers the statement. One citation uses section numbers that the reordering of the theorem file has since changed (optional, (d1)).

**One weak concern.** The opening paragraph and the README row name only ranks `(2,3)` as open. Without Heard's working paper, `(1,3)` is open too. The file's own Scope paragraph says so; the headline should say it as well (c1).

**Earlier repairs.** All points of the previous report are applied correctly:
- the pair-surface sentence, (c1);
- the status line, (c2);
- the SUMMARY bullet, (d5);
- the optional items (d1)–(d4): the citation of Conjectures 3.2 and 4.2, the curve-step clause, "primitive positive … nine distinct", and the robustness remark.

| Claim | Verdict | Level |
|---|---|---|
| No magic square of nine distinct integer squares has both axes dependent (ranks ≤ 2, including 0 and 1, any classes) | Correct as quoted | Refereed ([squares-theorem review](../squares-theorem/REVIEW.md)) |
| One dependent axis: `≤ 2^7160E^{1/10}`, `≤ 2^178,361E^{1/100}` outside `U_ax(δ)`; boxes `B_1 = 5, 16`, `B_2 = 30, 307` | Correct restriction; no new inequality | Refereed here (restriction of refereed counts) |
| Mixed words not needed in that sector | Correct (the sector is defined by the triples' own ranks) | Refereed here |
| `W_{D,c} ∩ W_{S,c'}` has no physical rational point; pure loci of primitive norm ≤ 4 are empty | Correct | Refereed here (direct consequences of refereed lemmas) |
| Exclusion identifies no required word of `Z_*`; one-axis qualitative union from pure words only | Correct | Refereed here (criterion refereed in REVIEW-EXTENSIONS) |
| Restrictions in the sector (`ρ` bound, `K_opp > 0.23 log e`), rank-one specialization | Correctly quoted / correct substitution | Refereed (squares-theorem review §§5, 7); substitution refereed here |
| One-axis sieve: 20,349 of 176,213 profiles through 947 | Correctly quoted | Refereed computation (squares-22 Part 3 review §4) |

## 1. Both axes dependent (item 1)

**The statement.** The theorem (`squares/THEOREM.md`, header) reads: "In any 3×3 magic square of nine distinct integer squares, at least one of the two axial triples … is independent over **Z**". The file quotes it with the right hypotheses.

- **Integer, not only positive.** The theorem's §1 shows that a zero cell is impossible: a zero centre zeroes every cell, and a zero cell off a positive centre forces its opposite to be `2e²`. So "integer squares" and the file's positive chamber agree.
- **Lower ranks.** The referee's verdict, item 4, and claim rows 17–19 confirm ranks 0 (marks nontorsion), 1 and 2.
- **Coincident step classes.** The referee notes (§2): "No cross-axis comparison is made anywhere, so coincident twist classes need no care."
- **No sieve, no search.** README statement 1 of the referee confirms both.

**Consequences in the file, all correct:**
- the count is zero "including on every relation locus";
- `W_{D,c} ∩ W_{S,c'}` has no physical rational point for nonzero words, since such a board would have `r_D, r_S ≤ 2`;
- the earlier Stage III count for this sector, and the comparison of its boxes with the norm-74 sieve, are superseded.

## 2. Exactly one dependent axis (item 2)

**The derivation.** I re-derived it from INSTANCES §3.

1. **Exactness.** The marks are rational doubles in `2E_n(Q)`, which is torsion-free (INSTANCES §3, "Model"; squares-theorem review row 4, Lean `congruent_tangent`). So relations of one triple are exact. Dividing a word by its gcd keeps it a relation, since `g·Q = O` with `Q` a double forces `Q = O`.
2. **(S3) applies to the dependent triple alone.** The ratio bound `h/M₂(n) < 2/δ` is per mark: `ĥ < log e + ½log2` holds for each mark, and `M₂(n) ≥ (1+log n)/2` bounds the whole group `2E_n(Q)`. With `log n ≥ δ log e`:
   `(2log e + log 2)/(1 + δ log e) < 2/δ ⟺ δ log 2 < 2`.
   So the bound holds for any sub-block, in particular for the three marks of one step on their own curve, whatever other marks share the class. Theorem 1 at `r ∈ {1,2}`, with three marks, gives a nonzero word of sup norm below `(2γ_r/δ)^{r/2}`. These are the file's `B_1 = ⌈√(2/δ)⌉−1` and `B_2 = ⌈4/(√3δ)⌉−1`, equal to (S3)'s `B^□_r`.
3. **Shrinking the word list.** Both lemmas are refereed in the squares-theorem review:
   - every exact primitive relation on a physical axis has even coefficient sum (row 26);
   - it has a coefficient of absolute value at least five (row 32; "the statement holds for any exact primitive relation, so it does not need the rank to be exactly two").

   So the primitive form of that word lies in `U_ax(δ)`.
4. **The small-class sector.** A board of the sector outside `U_ax(δ)` therefore has `n_a < e^δ ≤ E^δ` on its dependent axis.

   (S2a) bounds exactly this event for either principal axis in one sum. INSTANCES: "A small principal step supplies a predetermined pair from its own axis"; each pair of marks of one axis recovers the oriented board by (S1). This gives `≤ 2^{3+4⌈log₂a⌉+⌈13a³/4⌉}E^η` with `a = 13, 38`. The exponents are 7,160 and 178,361, as I reproduced in [REVIEW-5C](REVIEW-5C.md) (`c5_check.out` §1).

   The boxes 5/30 and 16/307 are the strict boxes of `c5_check.out` §4.

**Coincident classes.** These play no role. Steps 2–4 use only the dependent triple, its own curve `E_{n_a}` and the pair of its own axis.

**Why mixed words are not needed.** The sector is defined by the triples' own ranks (`r_a ≤ 2` for exactly one `a`). A board in it always has a pure relation on that triple. A board whose six marks are dependent only through a mixed word (equal classes, `r_D = r_S = 3`, intersecting spans) is not in the sector. It stays under the full Stage III count with its larger union, as the Scope paragraph says.

**New inequality?** None. The restriction uses (S2a) and (S3) as refereed, plus the two refereed lemmas above, which remove words but bound nothing.

**Further observations.**
- **General `η`.** The `O_η(E^η)` for every `η` with `δ = min(1, 3η/4)` follows the same way from the `E^{δ+o(1)}` small-class count.
- **"Exactly one" versus "at least one."** Since the exclusion theorem empties the both-dependent sector, "exactly one dependent axis" is the same as "at least one" (optional remark (d2)).

## 3. What the exclusion identifies (item 3)

**The statement is correct and correctly scoped.** The exclusion is a statement about physical rational boards. It can only show that certain loci carry no such board:
- intersections of two pure loci;
- pure loci of primitive norm at most four, by the norm-five lemma.

So it can discard words but never require one. The words of `Z_*` are those of the finitely many curves of genus at most one on the surface (Bruin–Thomas–Várilly-Alvarado), which remain unknown. The file says exactly this.

**The one-axis qualitative union.** The claim that one can choose its words solely from the pure unions is a correct application of the criterion I refereed in [REVIEW-EXTENSIONS](REVIEW-EXTENSIONS.md) §3:
- every low-genus component of some `U_ax(δ)` is a component of a pure locus `W_{a,c}`, and there are finitely many such curves in total;
- for each `δ` the other components are finitely many curves of genus at least two, which carry finitely many rational points by Faltings, plus finitely many points;
- the complement of `U_ax(δ)` is counted in §2 above.

"Which pure words must be retained … remain open" is accurate.

## 4. Labels (item 4)

| Label in the file | Points to | Covers it? |
|---|---|---|
| Opening: "Refereed", exclusion | squares/THEOREM, squares-theorem review §§6–7 | Yes; see (d1) on section numbers |
| Setup (refereed) | INSTANCES §3, squares-theorem review §2 | Yes (marks, doubles, nontorsion) |
| Table row 1, Theorems 5a/5c | THEOREM, REVIEW-INSTANCES, REVIEW-5C | Yes |
| Table row 2, exclusion "regardless of whether the two classes coincide", lower ranks, no sieve | squares-theorem review, verdict and §6 | Yes (coincidence is in its §2) |
| Table row 3 and sector count, "proved here" | INSTANCES (S2a)–(S3), REVIEW-5C | Now refereed here |
| Scope (refereed); Heard "statement only" | INSTANCES character blocks; review §6 | Yes; the review "read its stated result, not its proof" |
| Refereed inputs: rank `≤ 2ω(2n_a)`, recovery by two abscissae, `E^{δ+o(1)}`, Smith | REVIEW-INSTANCES, REVIEW-5C | Yes |
| Parity and norm five ("§§4–5") | squares-theorem review §4 (local), §5 (norm five) | Yes |
| One-axis sieve, 176,213 / 20,349 through 947 | squares-22 REVIEW-PART3 §4 | Yes ("replayed the whole table … 20,349 survivors") |
| Restrictions (refereed): `5 ≤ ‖c‖∞ < 2ρ/√3`, `Σc² < 3ρ²`, `K_opp > 0.23 log e` at `e ≥ 65` | squares/THEOREM §§3, 5; review §§5–7 | Yes. The `ρ` estimate was "read once, lower priority" by that referee (its row 33) |
| Rank-one specialization, "proved here by substitution" | Theorem 1; class floor `f(n)`; ceiling `ρ f(n) = log e + ½log2` | Correct: `(γ₁H/M)^{1/2} < √ρ`, two independent primitive words. Refereed here |
| One union (refereed, unconditional) | REVIEW-EXTENSIONS §3, BTVA Theorem 1.5 | Yes |
| Scope of the count (refereed comparison) | INSTANCES, prior-squares review | Yes, as a comparison; the earlier `o(E^{2/7})` proof is correctly marked as not checked line by line |

## 5. Findings

**(a) Clear defects.** None.

**(b) Fixable gaps.** None.

**(c) Weak concerns**

*(c1) The open rank pair in the headline.* The opening paragraph and the README row say only that existence of a board with axis ranks `(2,3)` is open. Heard's Theorem 1.1, which excludes rank one, is a third-party working paper whose proof no referee here has read. At the project's refereed level `(1,3)` is therefore open as well, as the Scope paragraph already says. Suggested headline wording:

> Existence of a board with axis ranks \((2,3)\), or \((1,3)\) unless Heard's Theorem 1.1 (a third-party working paper, statement read only) is assumed, remains **open**.

**(d) Optional**

*(d1) Section numbers.* "[Squares theorem, §§4–5]" in the opening line no longer matches the reordered theorem file:
- the statement is in the header and the proof in §§1–2;
- §4 is now "Dependencies and formal verification".

Cite "Theorem and §2". The squares-theorem review also uses the pre-reorder numbering, which is worth one note in either file.

*(d2) "Exactly one" versus "at least one."* Add that, by the exclusion theorem, "exactly one dependent axis" equals "at least one dependent principal axis". The count then covers every board with a dependent principal triple.

## Level the README may use

**Refereed** (no significant issue; a restriction of the refereed counts (S2a)–(S3) to one axis triple. It needs no new inequality and holds when the step classes coincide. The word list is shortened by the refereed parity and norm-five lemmas). Existence of a board with axis ranks `(2,3)`, or `(1,3)` without Heard's working paper, is open.
