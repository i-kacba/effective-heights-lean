# Second referee reading of *The Marked Ranks of Magic Squares of Squares*

**Minor corrections. Theorems A, B and C and Corollaries 1.1 and 1.2 stand as stated.** All fifteen [first-reading requests](REPORT.md) were applied at the named locations. One coordinate error and four wording corrections remain. None changes a theorem or bound. Line numbers refer to `95bd68b`. [Preprint source](../../papers/marked-ranks/main.tex)

## First-reading corrections

| Item | Applied correctly |
|---|---|
| E1 | Lemma 2.1, line 409, indexes cells by ordered pairs. |
| E2 | Lemma 8.3, lines 1378–1381, allows equality in the second bound. |
| E3 | Remark 5.8, §12 and `aixiv/verification-notes.md:4` distinguish exact chord and valuation tests from finite-precision height comparisons. Sample counts agree. |
| E4 | §12, lines 2077–2080, gives the final exclusions’ scope. See follow-up 2. |
| E5 | Paper, README and aiXiv agree on `ranks-preprint-draft-1`, accepted on the stated arrangement to tag the final corrected text. |
| W1, W2 | Both abstracts give the conditional argument, primitive generator and factor two. README and process summary give the correctly scaled summand. See follow-up 3. |
| W3, W4 | Lines 742–746 put $\tau(O)=0$ and restrict the abscissa formula to finite points. Line 926 uses $\exp(-2K_S)$. |
| W5, W6 | Lemma 9.1 specifies indexing before reflection and the scope of scaling. Remark 10.8(ii) and the script give the exact cutoff. |
| W7, W8 | §§1.6 and 13 specify separate axial independence. §12, README and aiXiv verification notes distinguish the two Lean developments. |
| W9, W10 | §1.3, README and both named aiXiv notes give $1\le n<1254$. §1.4 credits the earlier project sieve and scopes the novelty to the joint exclusion and board application. See follow-up 4. |

## Follow-up corrections

1. **Formal coordinates, §3.1, lines 674–677.** The affine expression divides by $w(0)=0$ at $z=0$. Give the projective parametrisation $z\mapsto(z:-1:w(z))$ for $z\in\mathfrak m$. At zero it gives $O=(0:1:0)$ as required by line 664.
2. **Lean scope, `aixiv/negative-results.md:8`.** Replace “which is true only of the final exclusions” with “although some statements, including the centre floor, apply to every oriented board.” Intermediate results such as `Board.modThree` also assume primitivity. [Board.lean](../../EffectiveHeights/SquaresRankTwo/Board.lean) · [Centre floor](../../EffectiveHeights/SquaresRankTwo/SmallCenterFloor.lean)
3. **Pole depths, abstract, lines 58–61.** My suggested “common pole depth” can imply equal depths. Proposition 5.2(c2) allows unequal values. Write “twice the minimum of the three pole depths on the other curve,” also in `aixiv/abstract.txt:1`, `README.md:33–34` and `aixiv/process-summary.md:8`.
4. **Rank minimum, §1.4, line 250.** Write “least positive squarefree $n$.” Apply the same qualification to the older shorthand for 34 at line 1929. The paper allows signed indices, and $E_{-n}=E_n$.
5. **Attribution, §1.2, lines 133–138.** End the sentence after Robertson’s P3 citation. Begin the next “Bremner remarks that the condition …” to identify the speaker. [Citation audit](../../literature/PREPRINT-CITATION-AUDIT.md)

§12, lines 1999–2022, README and aiXiv accurately report one manuscript reading, five errors, ten wording requests and the independent cutoff computation, subject to item 2. I checked the changes for citation-audit items 1–12. The earlier minimum at **exact** rank three, the separate computation for **all** smaller positive squarefree classes and the deduction for boards agree across the revised texts.

## Checks requested by the meta-review

All four pass across the paper, README and aiXiv.

1. Coincident classes remain allowed. No unconditional exclusion of the whole classical range is claimed.
2. §12 states that the standalone Lean 4.33.1 assembly, outside library CI, was kernel-checked according to its author under `CongruentHeightSpec` and `CongruentPoleFiltration`. The audited Lean 4.36.0 Tau Ceti bridge `congruent_canonical_height` and the assembly have never been compiled together. A remains partially formalised.
3. The once-reviewed profile exclusions remain outside the paper. Proposition 11.1 identifies its one underlying referee pass and the manuscript referee’s further recomputation.
4. Heard (2026) receives credit for the rank floor. The primitive generator satisfies $5\le\|c\|_\infty<0.652\log e+0.226$.

## Recomputation

For $N=12491908613937397178$, direct integer comparison gives $4N^4<1201^{25}<4(N+1)^4$. Thus $N+1$ is the first integer exceeding $1201^{25/4}/\sqrt2$, confirming $1.249190861\ldots\times10^{19}$. The author’s 31 checks passed. All three first-reading scripts reproduced their archived outputs, including the 762-class census and thirteen derivative enclosures. The five principal statements are textually unchanged. All references resolve in the 33-page PDF, and the aiXiv abstract matches. External source checks rely on the citation audit. I did not rebuild Lean.
