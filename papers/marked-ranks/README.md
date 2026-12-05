# The Marked Ranks of Magic Squares of Squares

Preprint by Kacper Bąk (version of 5 December 2026). Source: `main.tex`; compiled: `main.pdf` (32 pages).
This is a draft: it has not been posted anywhere. The state of the repository corresponding to this version is to be
tagged `ranks-preprint-draft-1`. The text was written from the reports and referee reports as they are at commit
`e2048a5d2c2c2d3e58ccafe228f57f439cce897a`.

## What the paper is

A 3×3 magic square of nine distinct integer squares, if one exists, has entries `m + iS + jD`,
`(i, j) ∈ {−1, 0, 1}²`. By an observation of Robertson it gives three rational points `P_i` with abscissae
`m − S, m, m + S` on the congruent number curve `E_D : y² = x³ − D²x`, and three points `Q_j` with abscissae
`m − D, m, m + D` on `E_S`. The paper proves restrictions on the ranks of the two subgroups `Λ_D = ⟨P_i⟩` and
`Λ_S = ⟨Q_j⟩` (the "marked ranks"):

| statement | content | status |
|---|---|---|
| Theorem A | `Λ_D` and `Λ_S` do not both have rank at most two: one of the two triples is linearly independent | written proof, refereed twice by AI systems; no computer search |
| Theorem B | each of `Λ_D`, `Λ_S` has rank at least two; on each axis of a primitive square with central entry `e²` the two marks of largest canonical height have Gram determinant `> (5/48)(log e)²` | written proof, refereed twice by AI systems. The rank statement is not new: it is Theorem 1.1 of a working paper of R. Heard (2026), proved there by primitive divisors. New here: a proof from height inequalities and the determinant bound |
| Corollary 1.1 | the pair of marked ranks is (2,3), (3,2) or (3,3) | follows from A and B |
| Theorem C | if `Λ_D` has rank two (primitive square): its primitive relation `c` has `5 ≤ ‖c‖∞ < 0.652·log e + 0.226`, and `‖c‖∞ < 2·sqrt((log e + ½ log 2)/log 1201)` if `c` has a zero entry; `K_S > 0.23·log e`; the Gram matrix of the other axis minus `(log e)/200` times the identity is positive definite | written proof, refereed twice by AI systems |
| Corollary 1.2 | both curves `E_{sf(D)}`, `E_{sf(S)}` have Mordell–Weil rank at least two (Heard), and one of them rank at least three | follows from A and B |
| Proposition 11.1, Corollary 11.2 | every squarefree `n < 1254` has `rank E_n(Q) ≤ 2`; hence the squarefree part of `D` or of `S` is at least 1254 | machine computation (2-descent with PARI/GP; thirteen curves by `L′(E_n, 1) ≠ 0` and Gross–Zagier–Kolyvagin); **one** AI referee pass |

Heights are canonical heights in Silverman's normalisation (`ĥ ~ ½·h(x)`), with the pairing normalised by
`⟨P, P⟩ = ĥ(P)`. The key step is an exact identity which couples the two curves: at every odd prime, the local
term of the height pairing of two of the points on one curve equals, in absolute value, the common pole depth of
the three points on the other curve (Proposition 5.2).

The paper does not decide whether a magic square of nine distinct squares exists. The rank patterns (2,3), (3,2)
and (3,3) remain.

## Status

**Preprint (draft). The mathematics was produced by AI systems under the author's direction and cross-checked by
independent AI systems of a different model family; nothing in it has been refereed by a human, and the text of the
paper itself has not yet been read by any referee.**

- The proofs of Theorems A, B and C were each refereed twice by independent AI systems of a model family other than
  that of the system which wrote them. The second referee rewrote the whole proof before reading the first
  report (table below).
- The rank computation behind the bound 1254 (Proposition 11.1) had one AI referee pass, with an independent
  recomputation. It is labelled as such in the paper.
- The text of the paper was written by a single AI system from the reports and the two rewritten proofs. It has
  not yet been read by a referee, and no separate citation audit has been made. The bibliographic data and the
  cited passages were checked by the system which wrote the text against the sources named in `refs.bib`.
- Silverman's book (the source of the three external inputs E1 to E3) was not available to any of the AI systems;
  its statements are quoted as they are cited in the literature. Section 12 of the paper says so.
- Only parts of the proof of Theorem A are formalised in Lean (the elementary arithmetic of the square and the
  exclusion of relations with coefficients at most 2). The analytic half enters the Lean library as one named
  hypothesis. Theorems B and C are not formalised.

Section 12 of the paper ("Provenance and verification") says exactly which checks exist for which statement.

## Files

| file | content |
|---|---|
| `main.tex`, `refs.bib` | source (class `amsart`, standard packages) |
| `main.pdf` | compiled paper |
| `constants.py` | recomputes every numerical constant of Sections 6, 9 and 10 of the paper (and the elementary facts of Lemmas 2.8 and 2.9) in exact arithmetic: comparisons of integers and of rational numbers, with rational enclosures of `log 2`, `log 1201` and `√3`. Python 3, standard library only. |
| `aixiv.json`, `aixiv/` | metadata prepared for posting the paper on aiXiv (https://aixiv.online): category, licence, the AI-use declaration with the models used, and the process, harness, verification and negative-results notes. Nothing has been submitted. The abstract in `aixiv/abstract.txt` is the abstract of the paper with its macros expanded. |

The assertions in `constants.py` check the stated values; they do not compare them with the typeset text.

## How to reproduce

From the repository root:

```sh
python3 papers/marked-ranks/constants.py      # under a second; ends with "all 30 checks passed"
```

The script stops with an `AssertionError` if a value differs from the expected one. The scripts of the referee
reports (Python 3 and PARI/GP) are documented at the end of each report listed below.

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
| Corollary 1.2, Proposition 11.1, Corollary 11.2 (Section 11) | `squares/classes/PART2.md`, Sections 1 and 2 | `reviews/squares-classes/REVIEW-PART2.md` (one pass); the bound 1254 is used again in `reviews/squares-classes/REVIEW-PART3.md` |
| earlier forms of Theorem A (with a centre search and a sieve; not used) | `squares/effective/PART2.md`, `squares/effective/PART3.md` | `reviews/squares-22/`, `reviews/squares-effective/REVIEW.md` |
| the text of the paper | `papers/marked-ranks/main.tex` | none yet |
| citations | `papers/marked-ranks/refs.bib` (each entry names the source against which it was checked) | none yet |
| literature and novelty | `literature/novelty-squares/REPORT.md`, `literature/novelty-squares/ADDENDUM.md`, `docs/prior-work-squares.md` | — |
| Lean | `EffectiveHeights/SquaresRankTwo/` (library), `squares/lean/` (further files, not in the library), `docs/LEAN-STATE.md` | statements and axioms of the cited library declarations checked in `reviews/squares-theorem-second/REVIEW.md`, Section 5 |
