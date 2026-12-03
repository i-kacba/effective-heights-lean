# Audit of the obstruction page for cubes at rank two

Audited as committed in `a35aab3`: [`barrier/programme-b/OBSTRUCTION.md`](../../barrier/programme-b/OBSTRUCTION.md). I checked each sentence against its linked source, as that source stood on main when the page was written, and against what has landed since.

Sources:

- Coupled Packets V and VI, and `part6_delta7.txt`;
- Gram models IV, V and VI (`classical/rank2-uniform/PART4.md`, `PART5.md`, `PART6.md`);
- Programme B VII and VIII, and my reports on both (`REVIEW-PART7.md`, `REVIEW-PART8.md`);
- the Rank-two Classes and Gram model II and IV referee reports.

**Status of the sources when the page was written (18:19, `a35aab3`):**

| Source | Status at `a35aab3` | Since |
|---|---|---|
| Programme B VII | Refereed | — |
| Programme B VIII | Unrefereed | Refereed in `REVIEW-PART8.md` (no defect; Prior floor to label) |
| Gram model IV (residual tests, 89-adic models) | **Refereed** (`95bec1b`, 17:49) | — |
| Gram model V (\(\mathbb Q_5\) exclusion of the 37 determinant-seven labels) | **Refereed** (`5b7dbc0`, 18:08) | — |
| Gram model VI (\(\mathbb Q_{11}\) exclusion of the 66 frontier labels) | Not yet written | Written proof, **unrefereed** (`5f2998e`, 18:19) |
| Coupled Packets IV, V, VI (census, alternating-cycle family, ledgers) | Unrefereed | Unrefereed (a Part IV review is in progress, not committed) |
| Rank-two Classes (boxes) | Refereed, conditional on Prior rows | — |

## Verdict in one paragraph

> The page is an accurate **status page**, not yet a precise obstruction in the owner's sense. Every claim on it is in its source with the same scope. Its errors are evidence labels that were stale when it was written, two labels that undersell or blur, and frontiers made stale since. It does not yet name one explicit family together with the reason each known mechanism fails on it. Its mechanism table analyses the 29-adic model of the word \(7S_1=13S_2\), which Part VIII now excludes over \(\mathbb Q\) in class 68; the surviving \(10:1\) model at 401 has not been run through the table. The closest thing on the page to the requested family is this: **positive class-68 boards of marked rank two with a \(22\) collision whose rectangle satisfies one of eight explicit words \(bS_1=aS_2\)**. The setting is the sector where that ordinary pair carries mass \(\ge h/120\), with \(h\ge148\), or \(h\ge120\) with the Prior floor 0.354. Each word cuts out an explicit threefold, (3)–(4) of Part VIII, with known real and \(p\)-adic points (worked out for \(10:1\)). That family is explicit and finite, but it covers one twist class and one mass sector only. It is conditional on the earlier attack's modulo-72 rows, and there is not yet a method that decides the rational points of any of its eight threefolds. The page's two other objects play different roles: the alternating-cycle family (14) shows that finite sieves cannot close the problem, and the labels of unbounded determinant beyond the census frontier show where the enumeration stops. Neither belongs to the obstruction family. **Missing for a precise obstruction:** (i) a mechanism-by-mechanism account of the eight-word family, or at least of the \(10:1\) model, including the new 3-adic test; (ii) the \(E_2/E_3\) test at 3 on the eight loci; (iii) any statement for twists other than 68, where no replacement for the modulo-72 rows is known; (iv) the mass that is not concentrated on one ordinary pair, i.e. the complement of the sector; (v) the refined \(23\), \(32\) and \(22+11\) types; (vi) a decision method for a single word threefold.

## Sentence-by-sentence audit

**Paragraph 1, "Open, uniform exclusion".**

| Sentence | Source and scope | Label on the page | Correct label / repair |
|---|---|---|---|
| First unfinished slices: free \(\Delta=8\) (10 labels), \(C_2,\Delta=5\) (56 labels), \(C_3,\Delta=6\) "(in progress)" | Coupled Packets VI §2–3. Correct at `a35aab3`. The source says the \(\Delta=6\) torsion searches have "no completed slice", not "in progress" | Open | **Stale.** Gram model VI (unrefereed) excludes all 66 labels over \(\mathbb Q_{11}\), so the frontier is now free \(\Delta=9\), \(C_2,\Delta=6\), \(C_3,\Delta=6\). All of these rest on the unrefereed parent census |
| Word bound two: first unfinished free determinant 14 | Coupled Packets V. Correct | (none) | Unrefereed |
| The free \(\Delta=6\) census of 41 leaves is unrefereed | Coupled Packets V. Correct | Unrefereed | Right |
| Three leaves have refereed eliminants of degrees 195, 264, 190 | Part VII §4 and my report. Correct | Refereed | Right |
| At seven all 37 late leaves fail at 5, including 174 and 447 | Gram model V. Correct; this covers those 37 labels only, and census completeness is a separate input | "await referee" | **Wrong when written:** Gram model V was refereed at `5b7dbc0`, before the page. Say "refereed; completeness of the census unrefereed" |
| Fourteen also fail independent Cayley eliminants | Part VIII §4. Correct | "await referee" | Refereed now (two of fourteen recomputed independently) |
| Both \(C_3,\Delta=5\) leaves fail flex translation | Coupled Packets VI. There were **twelve** algebraic \(C_3,\Delta=5\) leaves; the *last two* fail by a translated mark | "await referee" | Unrefereed. Reword: "the last two of the twelve algebraic \(C_3,\Delta=5\) leaves fail by flex translation" |

**Paragraph 2, "External ledger, unrefereed".**

| Sentence | Check |
|---|---|
| Algebraic stage received 41, 460, 2,361 free labels at 6, 7, 8 | Matches Coupled Packets VI §3 |
| At eight, 229 passed algebra and 219 then failed at 5 | Matches; leaves 10 |
| Row 797 has nine distinct marks | Matches |
| Fivefold increase at 0.34 s/leaf would exceed one hour at nine | \(5\cdot2361\cdot0.34\approx4{,}000\) s. Correct, and stated as conditional on growth |

Label "unrefereed": right. Stale only in the sense that the 10 survivors at 8 are now excluded (unrefereed).

**Paragraph 3, class 68.**

| Sentence | Check | Correct label |
|---|---|---|
| \(bS_1=aS_2\) forces \(9\mid a-b\), or \(243\mid a-b\) at a complementary zero row; excludes \(7S_1=13S_2\) at every height | Part VIII §1. Correct (my report) | **Refereed, conditional on the earlier attack's modulo-72 rows (Prior, refereed there; imported, not re-refereed here)**. The page's "refereed Prior rows" blurs this |
| For \(m_0\ge h/120\), \(h\ge120\): ten ratios, eight after the height floor | Ten: correct. Eight: uses the **Prior** floor 0.354; with the refereed Prior-free 0.677, eight only for \(h\ge148\) | Label 0.354 as Prior, or say \(h\ge148\) |
| All need a nonzero complementary row of a zero-axis board; the list of eight | Correct (modulus 243 and 36 exclude the other placements) | Refereed |

**Paragraph 4, "First unpaid collision type, \(22\)".**

| Sentence | Check | Correct label / repair |
|---|---|---|
| The refereed local model (13:7 at 29 and over \(\mathbb R\)), approximants with packet equations only to precision, fixed kernels fail | Matches my Part VII report | Refereed. **Add:** "its word is excluded over \(\mathbb Q\) in class 68 by Part VIII; the branches remain valid local points" |
| The surviving \(10:1\) word has real and 401-adic grids, approximants satisfy the word and rows and pass both sieve primes; existence of a rational board is open | Part VIII §3. Correct (recomputed) | Refereed now. **Add:** "the approximants satisfy the packet equations only to the requested precision; no mass share is claimed; a rational board would need its two zero-row marks to differ in \(E_2/E_3\) at 3" |

**Mechanism table.**

| Row | Check | Label as committed | Correct label / repair |
|---|---|---|---|
| Diameters, named classes, Gram | Matches Part VII (approximants), Rank-two Classes (boxes, Prior rows), Gram model II referee (witness, Prior floor 0.074) | Proved in VII, refereed / refereed elsewhere | Right. It is about the 13:7 approximants; the 10:1 approximants have the same properties by the same argument |
| Finite inert-prime and real-log sieve | Matches Part VII family (14) | Relying on unrefereed Coupled Packets IV §5 | Right (still unrefereed) |
| Exact sums and Cayley products | Matches Part VII | Proved in VII | Right |
| \(n,3n,6n\), rectangles, Fermat norm | Matches Part VII and my report. "At 29" also holds at 401 for the 10:1 model (eight distinct nonpole reductions, a single pole), which I checked | Refereed | Right. Say "at 29 and at 401" |
| Gap, order and ratio | At 29, \([12]\) misses exponent 15. At 401 the reductions have order 67, which \([12]\) also misses. "Written elsewhere" for the residual | Refereed / **written elsewhere** | **Stale:** Gram model IV was refereed at `95bec1b`, before the page, and its residual is the smaller \(\mathcal R^{**}_\delta\). Say "Refereed elsewhere (Gram model IV)" |

**Closing paragraph, "Next arithmetic tests".** Accurate and labelled open:
- the six packets at 2 or 3 on the eight loci;
- the \(E_2/E_3\) condition at 3;
- the missing replacement for the row congruences on other twists;
- the refined \(23\), \(32\), \(22+11\) types.

"The eight class-68 loci" implicitly carries the sector hypothesis from paragraph 3. A parenthesis "(in the mass sector)" would make that explicit.

## Corrections for the author (exact wording)

1. **First paragraph.** Replace the first sentence with:

   > **Open, uniform exclusion.** The bounded census (Coupled Packets V–VI, unrefereed) is complete through free \(\Delta=8\), marked \(C_2\) through \(\Delta=5\) and marked \(C_3\) through \(\Delta=5\): the 10 free \(\Delta=8\) and 56 \(C_2,\Delta=5\) labels it left have a written exclusion over \(\mathbb Q_{11}\) (Gram model VI, unrefereed). The first unfinished slices are free \(\Delta=9\), \(C_2,\Delta=6\) and \(C_3,\Delta=6\); with word bound two the first unfinished free determinant is 14.

   Replace "At seven all 37 late leaves fail at 5, including rows 174 and 447. Fourteen also fail independent Cayley eliminants. Both \(C_3,\Delta=5\) leaves fail flex translation. These later results await referee." with:

   > At seven, all 37 late leaves fail over \(\mathbb Q_5\) (Gram model V, refereed), and fourteen also fail independent Cayley eliminants (Part VIII, refereed). The last two of the twelve algebraic \(C_3,\Delta=5\) leaves fail by flex translation (unrefereed).

2. **Third paragraph.** Replace "**Class 68, written proof awaiting referee, using the refereed Prior rows.**" with:

   > **Class 68, refereed, conditional on the earlier attack's modulo-72 rows (Prior).**

   Replace "the congruence leaves ten ratios and the height floor leaves eight" with:

   > the congruence leaves ten ratios, and the height floor leaves eight for \(h\ge148\) (for \(h\ge120\) with the earlier attack's floor 0.354)

3. **Fourth paragraph.** After "each fixed kernel eventually fails.", add:

   > Part VIII excludes this word over \(\mathbb Q\) in class 68; its branches remain valid local points.

   Replace "**Written proof in VIII.** The surviving \(10:1\) word" with "**Refereed (Part VIII).** The \(10:1\) word". After "pass both published sieve primes.", add:

   > They satisfy the packet equations only to the requested precision, and no mass share is claimed. A rational board with this word would need its two zero-row marks to differ in \(E_2/E_3\) at 3.

4. **Table, row "\(n,3n,6n\), rectangles, Fermat norm".** Replace "occur at 29" with:

   > occur at 29 or, for the \(10:1\) model, at 401

5. **Table, row "Gap, order and ratio".** Replace "\([12]\) misses exponent 15" with:

   > \([12]\) misses the exponent 15 at 29 and the order 67 at 401

   Replace "**Written elsewhere.** The residual \(\mathcal R'_\delta\)" with:

   > **Refereed elsewhere (Gram model IV).** The residual \(\mathcal R^{**}_\delta\subseteq\mathcal R'_\delta\)

6. **Closing paragraph.** Replace "On the eight class-68 loci" with:

   > On the eight class-68 loci of the mass sector

7. **Recommended addition, to make the page an obstruction rather than a status page.** Add a short section, "The obstruction family". It should state the eight-word family above, its hypotheses (class 68, Prior rows, sector, height threshold), and, for the \(10:1\) model, one line per mechanism with the reason it does not apply:

   - no whole pole transversal (Fermat norm);
   - no equal marks ((12c));
   - no four coincident unit reductions (coherent rectangle);
   - zero gap and cell-line depths;
   - order 67 at 401 (\([12]\) residue test);
   - (1) satisfied, with the \(E_2/E_3\) condition open at 3.

   Also say plainly what the family does not cover: other twists, mass spread over several pairs, and refined \(23\), \(32\), \(22+11\).

## What I did not check

- The census completeness and the ledgers of Coupled Packets V–VI.
- Gram model VI (the \(\mathbb Q_{11}\) exclusion), beyond reading its statement.
- The alternating-cycle proof of Coupled Packets IV §5.

Every number quoted on the page was matched against its source. The class-68 and \(10:1\) statements were re-derived in [`REVIEW-PART8.md`](REVIEW-PART8.md).
