# The Marked Ranks of Magic Squares of Squares

Preprint by Kacper Bąk (version of 5 December 2026). Source: `main.tex`; compiled: `main.pdf` (33 pages).
Posted as [aiXiv:2612.02222](https://aixiv.online/abs/2612.02222), version 1, received 2026-12-05 11:49:56 UTC.
The state of the repository corresponding to this version is tagged `ranks-preprint-aixiv-1`. The PDF on aiXiv is
`main.pdf` at that tag, and the source archive there (SHA-256
`66c18004fedec7ff828f89e2a3e3f5455153ff7b5e693ff35872d8376b998d43`, the content hash of the aiXiv record) holds
`main.tex` and `refs.bib` as they are at that tag. The text was written from the reports and referee reports as they are at commit
`e2048a5d2c2c2d3e58ccafe228f57f439cce897a`, and then corrected after two referee readings and a citation audit
(see "Status").

## What the paper is

A 3×3 magic square of nine distinct integer squares, if one exists, has entries `m + iS + jD`,
`(i, j) ∈ {−1, 0, 1}²`. By Robertson's correspondence it gives three rational points `P_i` with abscissae
`m − S, m, m + S` on the congruent number curve `E_D : y² = x³ − D²x`, and, exchanging the two steps, three points
`Q_j` with abscissae `m − D, m, m + D` on `E_S`. The paper proves restrictions on the ranks of the two subgroups
`Λ_D = ⟨P_i⟩` and `Λ_S = ⟨Q_j⟩` (the "marked ranks"):

| statement | content | status |
|---|---|---|
| Theorem A | `Λ_D` and `Λ_S` do not both have rank at most two: one of the two triples is linearly independent | written proof, refereed twice by AI systems; no computer search |
| Theorem B | each of `Λ_D`, `Λ_S` has rank at least two; on each axis of a primitive square with central entry `e²` the two marks of largest canonical height have Gram determinant `> (5/48)(log e)²` | written proof, refereed twice by AI systems. The rank statement is not new: it is Theorem 1.1 of a working paper of R. Heard (2026), proved there by primitive divisors. New here: a proof from height inequalities and the determinant bound |
| Corollary 1.1 | the pair of marked ranks is (2,3), (3,2) or (3,3) | follows from A and B |
| Theorem C | if `Λ_D` has rank two (primitive square): the primitive generator `c` of its relation group has `5 ≤ ‖c‖∞ < 0.652·log e + 0.226`, and `‖c‖∞ < 2·sqrt((log e + ½ log 2)/log 1201)` if `c` has a zero entry; `K_S > 0.23·log e`; the Gram matrix of the other axis minus `(log e)/200` times the identity is positive definite | written proof, refereed twice by AI systems |
| Corollary 1.2 | both curves `E_{sf(D)}`, `E_{sf(S)}` have Mordell–Weil rank at least two (Heard), and one of them rank at least three | follows from A and B |
| Proposition 11.1, Corollary 11.2 | every squarefree `1 ≤ n < 1254` has `rank E_n(Q) ≤ 2`; hence the squarefree part of `D` or of `S` is at least 1254 | machine computation (2-descent with PARI/GP; thirteen curves by `L′(E_n, 1) ≠ 0` and Gross–Zagier–Kolyvagin); **one** AI referee pass of the underlying report, and an independent recomputation in the referee reading of the paper |

The number 1254 is not new: Bremner, Silverman and Tzanakis (2000) state, from tables of Wada and Taira, that 1254
is the least positive squarefree `n` for which `E_n` has rank three, and the rank of `E_1254` goes back to Wiman
(1945). What the paper adds is the application to the steps of a magic square, and a separate machine check that
every smaller class has rank at most two.

Heights are canonical heights in Silverman's normalisation (`ĥ ~ ½·h(x)`), with the pairing normalised by
`⟨P, P⟩ = ĥ(P)`. The key step is an exact identity which couples the two curves (Proposition 5.2): at every odd
prime `p`, the absolute difference between the pole depths of `P_i + P_i'` and `P_i − P_i'` is twice the minimum
of the three pole depths on the other curve, those of the `Q_j`. The corresponding summand `A_p` in the
decomposition of `2⟨P_i, P_i'⟩` satisfies `|A_p| = min_j δ_p(Q_j)·log p`.

The paper does not decide whether a magic square of nine distinct squares exists. The rank patterns (2,3), (3,2)
and (3,3) remain.

## Status

**Preprint. The mathematics was produced by AI systems under the author's direction and cross-checked by
independent AI systems of a different model family; nothing in it has been refereed by a human.**

- The proofs of Theorems A, B and C were each refereed twice by independent AI systems of a model family other than
  that of the system which wrote them. The second referee rewrote the whole proof before reading the first
  report (table below).
- The rank computation behind the bound 1254 (Proposition 11.1) had one AI referee pass, with an independent
  recomputation. It is labelled as such in the paper. The referee reading of the paper recomputed the cutoff once
  more with its own code.
- The text of the paper was written by a single AI system from the reports and the two rewritten proofs. It then
  had a first referee reading by an independent AI system of another model family
  (`reviews/ranks-paper/REPORT.md`). That reading confirmed Theorems A, B and C and Corollaries 1.1 and 1.2 as
  stated, recomputed the constants and the rank cutoff with its own code, and listed five errors and ten wording
  corrections, all of which are applied. Two of the errors were mathematical slips: in Lemma 2.1 (the nine values
  of a magic square need not be distinct, so "each occurring in exactly one cell" was wrong) and in the proof of
  Lemma 8.3 (a strict inequality that is only non-strict). Neither affected a later step.
- The same referee system read the corrected text a second time (`reviews/ranks-paper/SECOND-READ.md`). It found
  all fifteen corrections applied, re-checked the four points of the review of the whole project and the exact
  cutoff of Remark 10.8(ii), and listed five further minor corrections: one slip of coordinates in Section 3.1
  (the parametrisation of the kernel of reduction was written in affine coordinates, which are not defined at the
  origin) and four of wording. All five are applied. They were not followed by a further referee reading.
- The citations were audited against the sources by a further AI system
  (`literature/PREPRINT-CITATION-AUDIT.md`): 77 items, 13 corrections. Twelve are applied; the thirteenth, the
  missing tag, was met by creating the tag. The audit found the earlier statement on 1254 quoted above. The
  auditor then checked the applied corrections (last section of the same file): eleven were applied faithfully,
  and for the twelfth, the citation of Robertson, the speaker of a quotation in Section 1.2 had to be named; this
  is done.
- Silverman's book (the source of the three external inputs E1 to E3) was not available to the AI systems which
  wrote and refereed the proofs; they quoted its statements as cited in the literature. The citation audit then
  checked these statements in the second edition of the book. Section 12 of the paper says so.
- Only parts of the proof of Theorem A are formalised in Lean, in two bodies of code which have never been compiled
  together. The audited Lean 4.36.0 library (`EffectiveHeights/SquaresRankTwo/`, under CI) proves the elementary
  arithmetic of the square and the exclusion of relations with coefficients at most 2; the analytic half enters
  its assembly as one named hypothesis. The same library proves `congruent_canonical_height` using Tau Ceti: on
  the congruent number curves, half of the canonical height formalised there is the doubling limit, is a quadratic
  form and vanishes exactly on torsion. A standalone assembly (`squares/lean/AssemblyPoleHeight.lean`) was
  kernel-checked with Lean 4.33.1 under two named hypotheses, `CongruentHeightSpec` and
  `CongruentPoleFiltration`; this is the recorded result of the system which wrote it, and no independent referee
  report covers the standalone assembly. Theorem A is not formally verified. Theorems B and C are not formalised.

Section 12 of the paper ("Provenance and verification") says exactly which checks exist for which statement.

## Files

| file | content |
|---|---|
| `main.tex`, `refs.bib` | source (class `amsart`, standard packages) |
| `main.pdf` | compiled paper |
| `constants.py` | recomputes every numerical constant of Sections 6, 9 and 10 of the paper (and the elementary facts of Lemmas 2.8 and 2.9) in exact arithmetic: comparisons of integers and of rational numbers, with rational enclosures of `log 2`, `log 1201` and `√3`. Python 3, standard library only. |
| `aixiv.json`, `aixiv/` | metadata for posting the paper on aiXiv (https://aixiv.online): category, licence, the AI-use declaration with the models used, and the process, harness, verification and negative-results notes shown next to the paper there. No agent sessions were attached (`aixiv/harness.md` says why). The abstract in `aixiv/abstract.txt` is the abstract of the paper with its macros expanded. |

The assertions in `constants.py` check the stated values; they do not compare them with the typeset text.

## How to reproduce

From the repository root:

```sh
python3 papers/marked-ranks/constants.py      # under a second; ends with "all 31 checks passed"
```

The script stops with an `AssertionError` if a value differs from the expected one. The scripts of the referee
reading of the paper (`reviews/ranks-paper/`, Python 3 only) and of the earlier referee reports (Python 3 and
PARI/GP) are documented at the end of each report listed below.

To compile the paper (from this folder):

```sh
tectonic main.tex        # or: pdflatex main && bibtex main && pdflatex main && pdflatex main
```

## Where the underlying reports and referee reports are

| statement | report | independent referee reports |
|---|---|---|
| Theorem A (Sections 2 to 8) | `squares/THEOREM.md`, Sections 1 and 2 | first: `reviews/squares-theorem/REVIEW.md` (and `REVIEW-REORDERED.md`); second, with a rewritten proof: `reviews/squares-theorem-second/REVIEW.md`, `reviews/squares-theorem-second/PROOF-REWRITTEN.md` |
| Theorem B (Section 9) | `squares/sector23/PART2.md`, Section 1 | first: `reviews/squares-sector23/REVIEW-PART2.md`; second, with a rewritten proof: `reviews/squares-rank-floor-second/REVIEW.md`, `reviews/squares-rank-floor-second/PROOF-REWRITTEN.md` |
| a second proof of rank at least two on each axis (without the determinant bound) | `squares/classes/REPORT.md`, Section 1 | `reviews/squares-classes/REVIEW.md` |
| Theorem C (Section 10) | `squares/sector23/PART2.md`, Sections 2 and 3; `squares/THEOREM.md`, Sections 3 and 5 | the same two pairs of reports as for Theorems A and B |
| Corollary 1.2, Proposition 11.1, Corollary 11.2 (Section 11) | `squares/classes/PART2.md`, Sections 1 and 2 | `reviews/squares-classes/REVIEW-PART2.md` (one pass); the bound 1254 is used again in `reviews/squares-classes/REVIEW-PART3.md`; the cutoff recomputed in `reviews/ranks-paper/REPORT.md` |
| earlier forms of Theorem A (with a centre search and a sieve; not used) | `squares/effective/PART2.md`, `squares/effective/PART3.md` | `reviews/squares-22/`, `reviews/squares-effective/REVIEW.md` |
| the text of the paper | `papers/marked-ranks/main.tex` | `reviews/ranks-paper/REPORT.md` (first reading: five errors and ten wording corrections, all applied); `reviews/ranks-paper/SECOND-READ.md` (second reading of the corrected text: five further minor corrections, all applied and not read again) |
| citations | `papers/marked-ranks/refs.bib` (each entry names the source against which it was checked) | `literature/PREPRINT-CITATION-AUDIT.md` (77 items, 13 corrections; twelve applied, the thirteenth met by creating the tag; its last section checks the applied corrections) |
| literature and novelty | `literature/novelty-squares/REPORT.md`, `literature/novelty-squares/ADDENDUM.md`, `docs/prior-work-squares.md` | — |
| Lean | `EffectiveHeights/SquaresRankTwo/` (audited library, Lean 4.36.0), `squares/lean/` (standalone assembly, Lean 4.33.1, not in the library), `docs/LEAN-STATE.md` | statements and axioms of the cited library declarations checked in `reviews/squares-theorem-second/REVIEW.md`, Section 5; no independent referee report covers the standalone assembly |
