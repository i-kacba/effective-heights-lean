# Referee report on the Stage III synthesis (commit `fe76ecc`)

**Subject:** the changes in `git diff 2b46a11 fe76ecc -- general/`:
- [`general/theorem/SUMMARY.md`](../../general/theorem/SUMMARY.md) (new);
- [`THEOREM.md`](../../general/theorem/THEOREM.md) (attributions, Corollary 6 count, curve-base and square-axis precedents);
- [`INSTANCES.md`](../../general/theorem/INSTANCES.md) (§2.1 gap marks, the combined cube conclusion, the squares paragraph);
- [`general/gram-formula/REPORT.md`](../../general/gram-formula/REPORT.md) (status and attributions).

The working tree matches `fe76ecc`. The script `syn_check.py` (output `syn_check.out`) recomputes \(e(Z)\) and the pair thresholds.

## Verdict

**No clear defects found.** Every mathematical statement in the revision is correct and follows from results already refereed. Four sentences in `SUMMARY.md`, the page a reader sees first, omit a caveat or mislocate an attribution. They should be reworded (§6). None of them is false.

1. **Gap-mark instance (INSTANCES §2.1): correct, and proved from refereed results.**
   - The count \(\le6\lfloor Z^\delta\rfloor Z^{e(Z)}\le6Z^{\delta+e(Z)}\) is Programme B Part III (6), refereed in `reviews/programme-b/REVIEW-PART3.md`. The relabelling as the cubic row of Theorem 5c is consistent: \(K=\mathbf Q(\omega)\) gives \(A=6\), \(B=4\), i.e. \(6+4\omega(m)\) (REVIEW-5C).
   - **I recomputed \(e(Z)\) from its definition: \(10.5395\) at \(\log Z=10^3\) and \(5.1930\) at \(10^6\).** This agrees with the text (10.54, 5.19) and with the Part III referee's table at all six tabulated heights.
   - **The combined conclusion is correct:** outside the union of the pure cell and gap word loci, at most \(O_\eta(Z^\eta)\) boards have cell rank \(<9\) or gap rank \(<18\). It is a direct union of (C2)/(C3), refereed in REVIEW-INSTANCES, and Part III §§2, 4, 5. Its gap half is asymptotic with an astronomically large implied constant: by the heuristic \(e\approx72/\log(3\log Z)\), \(e(Z)<\eta/2\) needs \(\log\log Z\) of order \(144/\eta\). The text does not repeat this where the conclusion is stated.
   - **The mixed cell–gap caveat is stated everywhere the combined conclusion is used** (INSTANCES §2.1, SUMMARY, README row).
2. **Corollary 6: correct, with accurate credit.**
   - *Heath-Brown.* I could not open the paper myself: the publisher mirror sits behind a bot check, which I did not bypass. I relied on the wildcard referee's source reading (`reviews/wildcard/REVIEW.md` §1). There Theorem 1 counts all integer vectors of Euclidean length \(\le P\) off rational lines on a nonsingular cubic surface with three coplanar rational lines. The Fermat surface qualifies. The chart excludes the third line (\(D=0\)), and primitive vectors with maximum \(\le T\) have length \(\le2T\). So the \(O_\epsilon(T^{4/3+\epsilon})\) count of all chart points off the equality and interchange lines is correct.
   - *Fujita–Nara*, Acta Arith. 168 (2015), read at the source. Theorem 1.5: for positive cube-free \(m\), with \(C_m(\mathbf Q)\) torsion-free for \(m>2\), two integral points with \(P_1\ne\pm P_2\) can be put into a system of generators. Corollary 3.4 gives independence. **The credit is accurate.**
   - *What remains.* The signed rational chart (summands with denominators after scaling to the cube-free class) and the explicit equality-or-doubling criterion in the class-height sector. Neither is stated more strongly than proved.
3. **Corollary 7: both regimes correct and consistently quoted.**
   - \(h\ge32\), \(\log|d|\ge h/2\): dependence iff (12), equality or doubling up to the four symmetries. Margin \(0.650\); threshold \(26.80\).
   - \(h\ge16\), \(\log|d|\ge h\): only equality up to symmetries. Margin \(0.383\); threshold \(12.94\).
   - SUMMARY quotes only the first regime, correctly. THEOREM keeps both.
4. **SUMMARY.md, checked line by line (§4).**
   - Every "refereed here" label corresponds to a statement covered by REVIEW, REVIEW-INSTANCES, REVIEW-EXTENSIONS or REVIEW-5C.
   - Every prior-art attribution I could open is accurate:

     | Source | Location checked |
     |---|---|
     | Stewart–Top | Lemma 1, p. 945 |
     | Rubin–Silverberg | Proposition 2.3, and the proof of Proposition 4 |
     | Barroero–Capuano | Masser's Theorem E in the proof of Lemma 6.1 |
     | Dujella | §4, (14) |
     | Smith II | Theorem 1.1 |
     | Fujita–Nara | Theorem 1.5 |
     | Lowry-Duda | §3.1 |
     | Caro–Garcia-Fritz | Theorems 1.2–1.3 |

   - One attribution is slightly mislocated. Le Boudec's slope 1/8 is the consequence stated in §2.2 after his Lemma 3, for positive squarefree \(d\); Lemma 3 is the height comparison. Le Boudec himself credits Silverman (1984), Theorem 6, for such bounds on twists in general.
   - Nothing in SUMMARY is stronger than the theorems. Two caveats present elsewhere are missing there: the slow, numerically large \(o(1)\) in 5c and the asymptotic gap count.
5. **The squares paragraph is correct as quoted.** It now leads with "no magic square of nine distinct positive squares has both principal axes of rank two, at any height or class". The dependencies match `reviews/squares-22/REVIEW.md` and `reviews/squares-effective/REVIEW.md` (now both committed):
   - the coupled Gram proof gives norms \(\le23\), within the refereed norm-40 sieve;
   - the sieve-free proof gives norms \(\le2\), then the \((0,1,1)\)/\((1,1,2)\) exclusions.

   Both proofs rest on the refereed Gram formula for the axis marks, and the result is not formalised. Saying so would complete the citation; see (d3). The class-cutoff comparison is correctly demoted to a cross-check that counts an empty sector.

## 1. Gap-mark instance and the combined conclusion

**Count.**
- **Statement.** For one specified gap, \(N_{\rm one}(Z,Y)\le\lfloor Y\rfloor Z^{e(Z)}\) with \(e(Z)=4\log(3\mathcal N(Z))/\log Z\).
- **Inputs.**
  - the packing envelope \(\mathcal N\), with floor \(M_+(u)=\max(0.2965,u/9-0.496)\) and torsion \(\le6\);
  - the rank bound \(6+4\omega(m)\);
  - the four-reading inverse: three readings plus one perpendicular reading determine at most one sorted board, each image point having at most three preimages.
- **Status.** All of this is Part III §4, refereed there. Summing over six gaps with \(Y=Z^\delta\) gives \(6\lfloor Z^\delta\rfloor Z^{e(Z)}\).

**\(e(Z)\).** `syn_check.py` scans all primorials with \(\log m\le3\log Z\). For fixed \(\omega\) the term is largest at the smallest \(m\), as both the text and the Part III referee state.

| \(\log Z\) | 10 | \(10^2\) | \(10^3\) | \(10^4\) | \(10^5\) | \(10^6\) |
|---|---:|---:|---:|---:|---:|---:|
| worst \(\omega\) | 12 | 66 | 438 | 3,269 | 26,072 | 216,942 |
| \(e(Z)\) | 35.07 | 16.34 | **10.54** | 7.83 | 6.24 | **5.19** |

**Relation bases.**
- **Statement.** Off the exception every merged equal-class block has \(h/\mu<18/\delta\), hence a relation basis of sup norm \(\le\lfloor(18\gamma_k/\delta)^{k/2}\rfloor\). Multiplying by six gives exact words.
- **Loci.** The loci are proper by the refereed generic independence.
- **Status.** Part III §§2, 5, refereed.

**Combined conclusion.**
- **Steps.**
  - Use (C3)'s cutoff for the cell class and \(\delta=\min(1,\eta/2)\) for the gaps.
  - The cell exception is (C2), which is \(O_\eta(Z^\eta)\) with the explicit constant of REVIEW-EXTENSIONS.
  - The gap exception is \(6Z^{\eta/2+e(Z)}=O_\eta(Z^\eta)\), because \(e(Z)\to0\).
  - Off both exceptions, a cell rank below nine lies on a (C3) locus, and a gap rank below eighteen gives a deficient block, hence a gap word locus.
- **Verdict.** Correct.
- **Size of the implied constant.**
  - It is finite but astronomically large, roughly \(\exp(e^{1440})\) at \(\eta=0.1\) under the heuristic \(e\approx72/\log(3\log Z)\).
  - INSTANCES §2.1 says the gap count is asymptotic, and so does the README row. The combining paragraph and SUMMARY do not; see §6.

**Mixed relations.** Separate full cell rank and full gap rank still allow a cell–gap relation when the characters coincide. This is stated in INSTANCES §2.1, in SUMMARY ("Joint rank also requires mixed words at character collisions") and in the README row.

## 2. Corollary 6 and its prior art

**Count.** The new count replaces my earlier \(O(T^{3/2+\epsilon})\) by Heath-Brown's \(O(T^{4/3+\epsilon})\). It counts **all** chart points off the equality and interchange lines, not only the dependent ones. The hypotheses of Theorem 1 are met: the form is nonsingular with three coplanar rational lines; all integer vectors are counted, so primitivity is harmless; and the box becomes a ball of radius \(2T\).

**Source.** I could not open the paper myself. The ICM mirror returns a bot challenge and I did not bypass it. The wildcard referee reports reading pp. 17–19 at the source; I rely on that reading.

**Fujita–Nara.** Read at the source.
- *Conventions.* \(C_m:x^3+y^3=m\) with \(m\) positive and cube-free; \(-P\) is the interchange \((y,x)\).
- *Theorem 1.5.* Two integral points with \(P_1\ne\pm P_2\) can be in a system of generators, so their span is saturated. Corollary 3.4 gives independence.
- *Torsion-freeness.* "Recall we assume \(m>2\), and so \(C_m(\mathbf Q)\) is torsion-free." For \(m\le2\) there are no two distinct unordered integral representations, so SUMMARY's omission of \(m>2\) is harmless.
- *Verdict.* THEOREM's paragraph "Cube-free integral representations (standard)" and SUMMARY's sentence are accurate. The remaining claim, explicit tests on signed rational representations including the doubling graphs, is what Corollary 6 proves.

## 3. Corollary 7

Both regimes were verified in `REVIEW.md` and are rechecked in `syn_check.out`:

| Regime | Margin | First positive at \(h>\) |
|---|---:|---:|
| \(h\ge32\), \(\log\lvert d\rvert\ge h/2\) | \(0.6498\) | \(26.80\) |
| \(h\ge16\), \(\log\lvert d\rvert\ge h\) | \(0.3827\) | \(12.94\) |

- The first regime gives (12), equality or doubling modulo \(\mathcal A\).
- The second gives \(z\in\mathcal A(x)\) only: four equalities of abscissae.
- SUMMARY quotes the first; the README's older row quotes the second. Both are correct.
- The remainder \(O_\epsilon(T^{1/2+\epsilon})\) is the refereed packing count.
- The new attribution sentence (Gvirtz, §1; Lowry-Duda, §3.1: the eight triangles \((\pm a,\pm b,\pm c)\) are \(\pm P+\epsilon_1T_1+\epsilon_2T_2\)) is accurate for Lowry-Duda, which I checked at the source. I did not open Gvirtz.

## 4. SUMMARY.md, line by line

| Line | Label or attribution | Check |
|---|---|---|
| Theorem 5a paragraph | "refereed here"; Néron–Serre; Silverman via Stewart–Top Lemma 1 and Rubin–Silverberg Proposition 2.3 | Label covered (REVIEW). Stewart–Top Lemma 1, p. 945: \(E/\mathbf Q(t)\) not isomorphic to a curve over \(\mathbf Q\); specialisation injective for all but finitely many \(t_0\); "a special case of Theorem C of [Silverman]". Rubin–Silverberg Proposition 2.3(ii): rank \(\ge r\) at all but finitely many rational points of \(C\), via Silverman's Theorem C. Accurate. "Zero-trace" is the right hypothesis for nonconstant twists |
| Theorem 1 row | Masser's Theorem E via Barroero–Capuano; slopes "due to Voutier–Yabuta and Le Boudec" | Barroero–Capuano, proof of Lemma 6.1: "By Theorem E of [Mas88], … generated by vectors with max norm at most \(n^{n-1}\omega(q/\eta)^{(n-1)/2}\)". Accurate. Le Boudec: the slope is stated in §2.2 after Lemma 3, for positive squarefree \(d\), and he cites Silverman (1984) Theorem 6 for the general twist bound. Reword (§6, item 3) |
| Theorem 2 row | square theorem, Milne | Fine |
| Theorem 5c row | "refereed here"; Dujella §4; Smith II Theorem 1.1 | Label covered (REVIEW-5C). Dujella (14): rank \(\le2[K_\ell:k]\,\omega_k(D_{E/k})+2d+\operatorname{rank}{\rm Cl}_{K_\ell}[\ell]\). Accurate. Missing: the size of the \(o(1)\) and "uncomputed constant" (§6, item 2) |
| One class, all heights | Rémond, David–Philippon, Gao–Ge–Kühne, Caro–Garcia-Fritz | Covered (REVIEW-EXTENSIONS) |
| Limits | "positive relative upper density"; \(\gg T^{2/(1+m^2)}\) | Correct. The proof gives positive *lower* density, so "upper" is weaker than proved but true |
| Nine cube cells | "refereed here" | Covered (REVIEW-INSTANCES). The \(\eta\)-dependence of the union is implicit in the header; see (d1) |
| Eighteen gap marks | "refereed elsewhere" | The count and bases are refereed in REVIEW-PART3. "Together the pure menus…" is the combination refereed **here**. The asymptotic caveat is missing (§6, item 1) |
| Square marks | constants; BTVA + Faltings | Covered (REVIEW-5C, REVIEW-EXTENSIONS) |
| Pair criteria | Fujita–Nara; Heath-Brown; \(O(T^{1/2+\epsilon})\) | Accurate (§2; Heath-Brown via the wildcard referee's reading) |

**Gram-formula report.**
- The new status line is covered by `reviews/general/REVIEW.md`.
- "Rubin–Silverberg (2000), proof of Proposition 4" is accurate: they untwist, \(\widehat h_D(x,y)=\widehat h_E(x,\sqrt Dy)\), and use \(|\widehat h_E-\tfrac12h(x)|\) bounded (Silverman VIII.9.3(e)).
- The Le Boudec sentence has the same location issue as SUMMARY.

## 5. The squares paragraph

**Inputs.** `reviews/squares-22/REVIEW.md` referees the statement "no magic square of nine distinct positive squares has both axes of rank two". It gives two proofs with different finite inputs:
- links (a)–(f) give norms \(\le23\), and the sieve at 40 excludes them;
- `squares/effective/PART3.md` §1 gives depths \(>\frac25\log e\), hence norms \(\le2\), and the profiles \((0,1,1)\) and \((1,1,2)\) are excluded.

`reviews/squares-effective/REVIEW.md` referees the sieve at 40 and 74 (no defects). INSTANCES quotes the hypotheses correctly: nine distinct positive squares, both principal axes of exact rank two, any height and any class.

**Not stated.**
- Both proofs rest on the Gram formula of the axis marks (refereed in `reviews/squares-gram/`).
- The squares-22 referee asks for a second human reading of its finite part, including the dyadic case.
- Nothing is formalised.

A short clause would make the citation complete; see (d3).

## 6. Sentences to reword (old → new)

**1. SUMMARY.md, gap bullet.**

Old:
> **Eighteen cube gap marks (refereed elsewhere).** Outside \(\le6Z^{\delta+e(Z)}\) sorted boards, … Together the pure menus detect deficiency of either list up to \(O_\eta(Z^\eta)\).

New:
> **Eighteen cube gap marks (Programme B Part III, refereed there; the combination with the cells refereed in the synthesis report).** Outside \(\le6Z^{\delta+e(Z)}\) sorted boards, … with \(e(Z)\to0\) but \(e\approx10.5\) at \(\log Z=10^3\) and \(5.2\) at \(10^6\), so the bound is asymptotic only. Together the pure menus detect deficiency of either list up to \(O_\eta(Z^\eta)\), with an astronomically large implied constant.

**2. SUMMARY.md, Theorem 5c row.**

Old:
> … with explicit excess \(O(1/\log\log T)\). Quadratic twists give \(O_\delta(T^\delta)\).

New:
> … with explicit excess \(O(1/\log\log T)\), numerically large at moderate heights (about \(0.19\) at \(\log T=10^6\) on the square instance). Quadratic twists give \(O_\delta(T^\delta)\) with an uncomputed constant.

**3. SUMMARY.md, Theorem 1 row**, with the same change in THEOREM.md §1 and the gram-formula report.

Old:
> The rational floor slopes \(1/36,1/16,1/8\) are due to Voutier–Yabuta and Le Boudec.

New:
> The slopes \(1/36\) and \(1/16\) are in Voutier–Yabuta, with sharper constants. The quadratic slope \(1/8\) is noted by Le Boudec, §2.2 (from his Lemma 3, for positive squarefree \(d\)); compare Silverman (1984), Theorem 6, for twists in general.

THEOREM.md / gram-formula:

Old:
> Le Boudec, §2.2, Lemma 3, gives the quadratic slope \(1/8\)

New:
> Le Boudec, §2.2, deduces the quadratic slope \(1/8\) from his Lemma 3 (positive squarefree \(d\))

**4. INSTANCES.md, "Combining the two cube estimates".** After "is \(O_\eta(Z^\eta)\)" add:
> The gap part is asymptotic: its implied constant is finite but astronomically large; heuristically \(e(Z)<\eta/2\) requires \(\log\log Z\) of order \(144/\eta\).

**Optional.**
- (d1) SUMMARY "Nine cube cells": "For every \(\eta>0\), marked rank \(\le8\) outside \(Z_{\rm cube,\eta}\) contributes \(O_\eta(Z^\eta)\)".
- (d2) SUMMARY "Limits": "upper density" → "lower density" (proved).
- (d3) INSTANCES squares paragraph: add "Both proofs rest on the refereed Gram formula for the axis marks; not formalised."

## Classified findings

**(a) Clear defects.** None.

**(b) Fixable gaps.** None in the mathematics. The wording items 1–4 of §6 are required for the summary page, because each omits a caveat or mislocates a credit that the underlying documents state correctly.

**(c) Weak concerns.**

1. **Heath-Brown** was not opened by me (bot wall). I relied on the wildcard referee's reading at the source.
2. **The combined cube conclusion** and every gap statement have content only at astronomically large heights. This is true and stated in INSTANCES §2.1 and the README, but not on the summary page.

**(d) Optional remarks.** See §6.

## Per-claim table

| Claim | Verdict | Level |
|---|---|---|
| Gap-mark count \(\le6Z^{\delta+e(Z)}\), \(e(10^3)=10.54\), \(e(10^6)=5.19\) | Correct; reproduced | Refereed (Part III); recomputed here |
| Gap relation bases off the exception | Correct | Refereed (Part III) |
| Combined cell/gap conclusion with the mixed-relation caveat | Correct; asymptotic | Refereed here (union of refereed results) |
| Corollary 6: criterion, Heath-Brown count, Fujita–Nara credit | Correct; accurate | Refereed; Fujita–Nara checked at source; Heath-Brown via the wildcard referee's source reading |
| Corollary 7, both regimes | Correct; consistently quoted | Refereed |
| SUMMARY.md labels and attributions | Accurate; four rewordings | Checked line by line |
| Squares: no board with both principal axes of rank two | Correctly quoted | Refereed (squares-22, squares-effective); rests on the refereed Gram formula; not formalised |

## Statements safe to put in the README

Each statement is refereed, at the level indicated in the table above.

> **Stage III summary.** For quadratic, quartic and sextic twists over a fixed number field, on a chart with bounded finite fibres, for every \(\eta>0\) dependent points outside an explicit, \(\eta\)-dependent finite union of relation loci number \(O_\eta(T^\eta)\). Thinness is Néron–Serre. On curve bases Silverman's theorem already gives finitely many exceptions. In general the union must depend on \(\eta\). On the magic-square root surface one qualitative union serves every \(\eta\).

> **Cube grids.** For the nine cells: \(O_\eta(Z^\eta)\) outside \(Z_{\rm cube,\eta}\), with explicit constants such as \(2^{716}Z^{1/10}\). For the eighteen gap marks: outside \(\le6Z^{\delta+e(Z)}\) sorted boards every equal-class block has a bounded relation basis, where \(e(Z)\to0\) but \(e=10.54\) at \(\log Z=10^3\) and \(5.19\) at \(10^6\) (asymptotic only). Combined, outside the pure word loci, deficiency of either list occurs on \(O_\eta(Z^\eta)\) boards (asymptotic). Mixed cell–gap relations need Programme B Part IV.

> **Two sums of two cubes.** Heath-Brown's \(O(T^{4/3+\epsilon})\) bounds all points off the rational lines. Fujita–Nara already prove independence and saturation, without a threshold, for distinct unordered integral representations of a positive cube-free integer. Added here: on the signed rational chart, for \(h\ge192\) and \(\log|d|\ge3h/2\), dependence is exactly equality or doubling up to interchange.

> **Two right triangles of equal area.** For \(h\ge32\) and \(\log|d|\ge h/2\), dependence is exactly equality or doubling modulo the four sign/2-torsion symmetries. For \(h\ge16\) and \(\log|d|\ge h\), only equality modulo those symmetries. The dependent remainder off these loci is \(O_\epsilon(T^{1/2+\epsilon})\).

## What I did not check

- The Heath-Brown paper itself (bot-protected mirror).
- Gvirtz.
- Nara, mentioned only in the audit.
- Programme B Part IV (joint rank).
- The proofs inside the cited published theorems.
- The rest of the novelty audit beyond the attributions repeated in SUMMARY and THEOREM.

## Files and reproduction

| File | Content |
|---|---|
| `syn_check.py`, `syn_check.out` | \(e(Z)\) recomputed from its definition at \(\log Z=10,\dots,10^6\); thresholds of Corollaries 6 and 7 |

From this folder:

~~~sh
nice -n 19 python3 -B syn_check.py > syn_check.out
~~~
