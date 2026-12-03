# Second referee's report on the rank floor (`squares/sector23/PART2.md`, §§1–3)

Reviewed text: `squares/sector23/PART2.md` as found in the working tree (SHA-256 of the file begins `1ab006bdd378`). Its §§1–3 are identical to commit `daed45d`; the later uncommitted edits touch only the status line and §§4–6. The proof rests on `squares/THEOREM.md` (SHA-256 begins `2e4315dced50`). Role: the second, slower pass, by a referee different from the first. I rewrote the whole proof before opening the first referee's report. The rewritten proof is [`PROOF-REWRITTEN.md`](PROOF-REWRITTEN.md).

## Verdict

**The proof is complete and correct.** No step fails, no constant is wrong, and no hypothesis is missing.

> **Theorem.** In every 3×3 magic square of nine distinct integer squares, each of the two axial triples of marks generates a subgroup of rank at least two. For a primitive square with central root \(e\) and \(L=\log e\), the two marks of largest canonical height on either axis have Gram determinant greater than \(5L^2/48\). With the main theorem, the pair of ranks is \((2,3)\), \((3,2)\) or \((3,3)\).

The companions are also correct:

> If one axis of a primitive square has rank two, three things hold. The opposite depth satisfies \(K>0.23L\). The opposite Gram matrix has least eigenvalue greater than \(L/200\). The primitive relation \(c\) on the deficient axis satisfies \(5\le\|c\|_\infty<0.652L+0.226\), and \(\|c\|_\infty<2\sqrt{(L+\frac12\log2)/\log1201}\) if \(c\) has a zero entry.

These use Silverman's normalisation of the canonical height, \(\widehat h\sim\frac12h(x)\), with \(\langle P,P\rangle=\widehat h(P)\). In PARI's normalisation, which is twice this, the statements hold a fortiori; they sharpen to \(5L^2/12\) and \(L/100\).

- **Re-derivation.** I re-derived every step, constant and case from the refereed inequalities of the main theorem. `THEOREM.md` §§3 and 5 contain four inputs that the main theorem's rewritten proof does not, and I re-derived them in full: the class floor \(f(n)\), the aligned coefficient tests, the norm-five lemma, and \(K_S>0.23L\). My derivation agrees with the source in every constant, sign and hypothesis.
- **Gaps.** I filled 16 gaps, each one to four lines long. None needed a new idea (§2).
- **Inputs.** The source says it uses no primitive-divisor theorem and no third-party paper. That is true of these statements. The inputs are textbook facts on canonical heights and formal groups, quadratic reciprocity, Dirichlet's approximation theorem, and the main theorem's lemmas.
- **Tests.** I re-did every numerical comparison in exact integer or rational arithmetic (34 checks). I tested 48,521 exact synthetic envelopes. On genuine data I ran 46,183 checks: pairs of full lines of squares, Bremner's seven-square square, genuine two-support relations, rank-two Mordell–Weil lattices, and the source's own §5 controls. **No failure.**

Level of evidence after this pass: **written proof, independently refereed twice inside the project.** The first referee's report is `reviews/squares-sector23/REVIEW-PART2.md`; this report is the second. The proof is **not Lean-verified and not peer reviewed outside the project.**

## 1. What was done

| File | Content |
| --- | --- |
| [`PROOF-REWRITTEN.md`](PROOF-REWRITTEN.md) | The proof in my own words. It covers Theorem A (rank floor), Theorem B (relation bounds) and Theorem C (spectral margin). It lists each input with its exact form and location, re-derives the local lemmas, and lists the 16 gaps I filled. |
| [`constants_exact.py`](constants_exact.py) → `.out` | Every numerical comparison of the rewritten proof, in exact arithmetic. \(\log2\), \(\log1201\) and \(\sqrt3\) are enclosed in rational intervals. 34 checks. |
| [`rows_norm5.py`](rows_norm5.py) → `.out` | The norm-five case analysis, enumerated with exactly the rules of the rewritten proof. |
| [`envelope.py`](envelope.py) → `.out` | The two scalar deductions (Theorem A Step 3, Theorem C Step 3), tested on exact random and adversarial samples. Also a floating-point estimate of the true minimum eigenvalue over the envelope (diagnostic only). |
| [`genuine.gp`](genuine.gp) → `.out` | The genuine-data tests, written from the rewritten proof (table in §4). |

Order of work:

1. Read the rules, PART2 §§1–3, `THEOREM.md`, and the second review of the main theorem with its rewritten proof.
2. Derive the proof and write `PROOF-REWRITTEN.md`.
3. Write the scripts and run the tests.
4. Only then read the first referee's `REVIEW-PART2.md` and the second proof in `squares/classes/REPORT.md` §1 (§5 below).

Step 4 led to one correction in my own text: the sharpness remark after Theorem A (§5, item 3).

## 2. Gaps I had to fill

All 16 are listed with their size in [`PROOF-REWRITTEN.md`, §6](PROOF-REWRITTEN.md#6-gaps-i-had-to-fill). These are the ones a reader would most likely stumble on:

- **Where the centre floor enters** (item 1).
  - Theorem A uses it once, as \(e>54\). PART2 writes "\(6\log2<L\)", which means \(e>64\), without naming the floor.
  - A positive determinant alone needs only \(e>\sqrt{54}\).
  - Theorem B uses no floor.
  - Theorem C uses \(e\ge65\) in five places, listed in its remarks.
- **The two decimal constants of (1)** (item 8). The source gives no certificate, and the margins are about 0.1 %. I verified both with rational enclosures:
  - \(8/(\sqrt3\log1201)=0.651369\ldots<0.652\);
  - \(4\log2/(\sqrt3\log1201)=0.225747\ldots<0.226\).
- **Non-primitive squares** (item 4). Scaling leaves heights, pairings and relation vectors unchanged, not only ranks.
  - In Theorems A and C, \(L\) must be that of the primitive square. With the log of a non-primitive centre root, the determinant bound can fail.
  - Theorem B's upper bounds hold with either.
- **The class floor and the content lemma in the non-minimal case** (items 7 and 12). These are small additions to the arguments of `THEOREM.md` §3.

## 3. Discrepancies with the source

**In mathematics: none.** Every constant came out the same in my derivation:

- \(\frac1{12}\log54\) in the pair cap; \(\frac49\), \(\frac{49}{144}\), \(\frac5{48}\);
- \(b_n\ge24\) and \(1201\);
- \(\frac{13}{12}\), \(\frac{19}{125}\), \(\frac{63}{500}\), \(\frac{139}{500}\);
- the vertex \((\frac{23}{100},\frac{11}{12},\frac{13}{12})-\frac1{200}\) and the value \(7039161/10^9\);
- the four Bernstein coefficients of the \(0.23\) step.

**In wording.** The suggested repairs below leave correctness unaffected:

- **W1. Normalisation.** The headline gives a Gram determinant and an eigenvalue without fixing the height normalisation. Add "\(\widehat h\sim\frac12h(x)\), \(\langle P,P\rangle=\widehat h(P)\)". Both statements remain true, and become weaker, in the doubled normalisation.
- **W2. The third-party floor in §2.** The displayed floor \(\mu\ge\max(K_D,f(n),4L_{\rm VY}(n))\) contains a third-party input (Voutier–Yabuta), while the statements use only \(K_D\) and \(f(n)\). Say so where "no third-party paper" is claimed.
- **W3. Certificate for 0.652 and 0.226.** Add one line: \(0.652\sqrt3\log1201>8\) and \(0.226\sqrt3\log1201>4\log2\), with the enclosures, or point to a replay.
- **W4. "\(6\log2<L\)".** Add "by the centre floor \(e\ge65\)", or use \(e>54\), which is all the step needs.
- **W5. In (5),** the phrase "the second is the norm-five bound and the lattice minimum" refers to the common-depth floor \(\mu\ge K_D\), not to \(f(n)\).
- **W6. The input list of §1** writes the pairing bound with "\(\le\)". The theorem proves it strict. This is harmless.
- **W7 (optional addition).** PART2 does not state two immediate corollaries. Both are exact-checked (B5, B7):
  - an axis of rank two forces \(e\ge1525\);
  - a two-support relation forces \(e>1.2\cdot10^{19}\).

## 4. Numerical tests

All scripts end with `ALL PASS`. The outputs are in the `.out` files.

| Test | Data | Result |
| --- | --- | --- |
| Every numerical comparison | the Appendix of `PROOF-REWRITTEN.md` | 34 exact checks |
| Norm-five rules | all primitive rows of sup-norm ≤ 7 | Nothing of sup-norm ≤ 4 survives. At sup-norm 5, 42 rows in 7 magnitude shapes survive; at 6, two shapes. Two-support rows first survive at 5, with shape \((0,1,5)\). |
| Theorem A deduction | 24,238 exact admissible synthetic samples | The top-pair determinant is always \(>5/48\). The infimum \(5/48\) of the relaxed envelope is approached. |
| Theorem C deduction | 24,283 exact admissible samples | \(G-I/200\) is always positive definite (exact minors). The least eigenvalue over the envelope is about \(0.01094\) (floating point). |
| Class floor (Lemma 3.2) | 3,852 rational points and their doubles on \(E_n\), \(n\le400\) squarefree | \(4\widehat h\ge f(n)\). \(B_1\ge b_n\) and \(A_1\ge B_1+1\). \(\widehat h(\text{double})\ge f(n)\), with least ratio \(1.0000384\) (\(n=210\)), so the floor is nearly attained. |
| Covolume relation bound (Lemma 3.3) | 4,001 triples of doubles spanning rank-two lattices, on 23 curves | Minor identity holds; \(\Delta\ge\frac34\mu^2\); \(\mu\ge f(n)\); \(\|c\|_\infty\le2\max h/(\sqrt3\mu)\), with largest ratio \(0.830\). |
| Theorem A on Gram matrices over \(\overline{\mathbf Q}\) | 99 board-like orientations of the 133 primitive pairs of full lines among all progressions of squares with middle root ≤ 60,000; 98 have \(e\ge65\) | Every input holds. The pairing reaches at most \(0.940\) of its bound and \(0.857\) of \(7L/12\). The top-pair determinant\(/L^2\) is at least \(0.701\) on the \(D\)-axis and \(0.857\) on the \(S\)-axis. |
| Bremner's square (\(e=425\), seven squares) | the only configuration in that list with seven or more square cells | Inputs hold. Determinant\(/L^2\) is \(1.044\) (\(D\)) and \(1.060\) (\(S\)). \(K_D/L=0.712\), \(K_S/L=0.878\). The crossing inequality (4) holds on both full crossing pairs. |
| Genuine two-support relations | 242 pairs of marks that are multiples of one rational point (\(n\le400\)), giving 35 board-like orientations, all with \(e\ge65\) | Parity holds on all 242. 70 aligned coefficient tests at shared primes pass. All 35 relations that meet the norm-five hypotheses have norm exactly 5. \(q<2\sqrt{H/\log1201}\), with largest ratio \(0.9956\), so this bound is nearly attained. \(K_S/L\ge0.872\); \(K_D<2H/(5\sqrt3)\); \(\lambda_{\min}(G_S)/L\ge0.960\). |
| PART2 §5 controls | \(q=7,29\), rebuilt from \(P=(145^2,127\cdot145\cdot161)\) on \(E_{4896}\) | \((L,K_S/L,\lambda_{\min}/L)=(246.600236,0.938476,0.980196)\) and \((4227.262853,0.996433,0.998849)\), as printed in PART2. \(K_D=\frac12\log4896\). Top-pair determinant\(/L^2\ge0.961\). |
| Side claim (not used): Voutier–Yabuta values in PART2 §2 | the same 3,852 doubles | No double lies below \(\frac12\log n+\frac54\log2\) (\(n\) even) or \(\frac12\log n+\frac94\log2\) (\(n\) odd). Least ratio \(1.000122\). |

**What "genuine" means here.** No board with three marks on one axis is known; it would be a magic square of squares. The test data are therefore configurations of two full parallel lines of squares. The third mark sits at a rational abscissa and in general has a quadratic ordinate.

Every input that Theorem A uses holds for the Gram matrix of such a configuration over \(\overline{\mathbf Q}\):

- The height window and trace bounds need only that the abscissa is rational with odd numerator and even denominator. The proofs of Lemmas 3.2 and 3.4 of the main theorem's rewritten proof ([`../squares-theorem-second/PROOF-REWRITTEN.md`](../squares-theorem-second/PROOF-REWRITTEN.md), cited below as [MR]) use nothing else.
- The third mark is orthogonal to the rational ones by Galois conjugation.

So Theorem A must hold on these Gram matrices. This tests its deduction, not only its inputs.

When the two full lines come from multiples of one rational point, the first axis carries a two-support relation and has a Gram matrix of rank two over \(\overline{\mathbf Q}\). That is the model situation of Theorem C. These configurations are not boards, because the third row is not squares. Theorem C was tested on them only where its inputs (step bound, norm-five hypotheses) actually hold; they held on all 35.

## 5. Comparison with the first referee and with the second proof

**First referee** (`reviews/squares-sector23/REVIEW-PART2.md`, on `daed45d`), read after my derivation and tests.

*Agreement.* We reach the same verdict on §§1–3 and the same constants. Where our work overlaps, we also agree on:

- the margins \(0.651369\) and \(0.225747\);
- the certificate \(7039161/10^9\);
- the threshold \(e>54\) for \(7L/12\) and \(e\ge8\) for a positive determinant (mine: \(e>\sqrt{54}\));
- the corollaries \(e\ge1525\) and \(e>1.2\cdot10^{19}\), which we found independently;
- the envelope eigenvalue \(0.0109\);
- the reproduction of the §5 controls to all printed digits;
- the Voutier–Yabuta sanity check, with least ratio \(1.00012\) at \(n=210\) in both;
- the largest pairing ratio to \(7L/12\): \(0.856\) there, \(0.857\) here, on different data sets.

*Every point where we differ.*

1. **Depth of re-derivation.** The first referee re-derived the class floor and took the norm-five lemma, \(K_S>0.23L\) and the covolume bound from their earlier report. I re-derived all of these in full. There is no difference in content.
2. **Tests of claim (i).** The first referee used a conditional test: pairs of lines, under the premise \(A+2B>2L\) (35 frames). I built full \(3\times3\) Gram matrices over \(\overline{\mathbf Q}\) with an algebraic third mark (§4). These satisfy every input of the deduction with no premise.
   - For the same reason I would soften their weak concern (c)5. The six-square controls of PART2 §1 are not boards, but they satisfy every input that the §1 deduction uses. They are therefore legitimate tests of the deduction, though not of the theorem's hypothesis.
3. **Sharpness of \(5/48\).** Their figure, \(0.1085L^2\) at \(e=65\) with the exact cap, is right.
   - My first draft said the bound is "sharp for the envelope". That is true only after Step 1 is relaxed to the cap \(7L/12\).
   - I corrected my remark (PROOF-REWRITTEN, Theorem A, remark (iii); exact check A6 gives \(0.10847\)).
4. **A one-character point in their report.** They write "diagonal cap \(13/12\) (true exactly when \(e\ge64\))". At \(e=64\) the cap holds with equality (\(H/L=13/12\)); the strict inequality needs \(e\ge65\). This is irrelevant, because every board has \(e\ge65\).
5. **Wording points.**
   - My W1 (normalisation), W2 (the Voutier–Yabuta floor in the floor list), W3 (certificate) and W5 (which floor (5) uses) are not in their report.
   - Their (c)3 (the "suggested bound \(1.34L+0.5\)" refers outside the file) is not in mine; I agree with it.
   - Their findings on §§4–6 ((b)1, (c)1, (c)2, (c)4) are outside my scope. The current working-tree diff of PART2 shows them repaired.
6. **Voutier–Yabuta.** The first referee read the paper's statement and normalisation; I did not. My check of those values is numerical only, and agrees with theirs.

There is no point of mathematical disagreement.

**Second proof** (`squares/classes/REPORT.md` §1, SHA-256 begins `3040a0c6066f`), re-derived here; it is under separate review.

- **The argument.** It uses the same inputs and the same ordering step, \(2L/3<x<4L/3\), \(y>(2L-x)/2\), \(xy>4L^2/9\). Then:
  - It caps the pairing by \(\frac12L+\frac14\log6-\frac16\log2<\frac23L\), valid for \(e>6^{3/2}/2=\sqrt{54}\).
  - In rank one, Cauchy–Schwarz holds with equality, so \(|\langle P_a,P_b\rangle|=\sqrt{h_ah_b}>\frac23L\). This is a contradiction.
- **What it gives.** It proves only the exclusion of rank one, with no quantitative minor, and needs only \(e>\sqrt{54}\). PART2's sharper cap \(7L/12\) gives the determinant bound. The second proof says this correctly.
- **Its corollary.** Every step class of Mordell–Weil rank 0 or 1 is excluded. This is correct, because \(\Lambda_D\subset E_D(\mathbf Q)\).
- **Verdict.** Correct; no disagreement with PART2 or with my derivation.

## 6. What I could not check

- **Silverman's book itself.** As for the main theorem, the external facts are quoted with the statement numbers used in [MR]: the canonical height is a quadratic form; the formal group of an integral Weierstrass model; reduction at good primes. These statements depend on them exactly as the main theorem does.
- **A board with a rank-two axis.** None is known, so Theorems B and C were tested on two-line configurations, not on boards.
- **The Voutier–Yabuta paper.** Its values are quoted in PART2 §2, and the statements do not use them. I did not read it; my check is numerical only.
- **PART2 §§4–7** are outside this review.
- **Novelty** was not assessed.

## 7. What may be said outside the repository

**The statement I stand behind.**

> Let nine pairwise distinct integer squares form a 3×3 magic square, with entries \(m+iS+jD\) (\(i,j\in\{-1,0,1\}\), \(m\) the centre). Let \(P_i\) be the rational points with abscissae \(m+iS\) on \(y^2=x^3-D^2x\), and \(Q_j\) those with abscissae \(m+jD\) on \(y^2=x^3-S^2x\). Then each of the subgroups \(\langle P_{-1},P_0,P_1\rangle\) and \(\langle Q_{-1},Q_0,Q_1\rangle\) has rank at least two. In particular both curves have Mordell–Weil rank at least two. Together with the theorem that one of the subgroups has rank three, the pair of ranks is \((2,3)\), \((3,2)\) or \((3,3)\).
>
> Quantitatively, divide the roots by their gcd, let \(e\) be the new central root and \(L=\log e\). Use the canonical height \(\widehat h=\frac12\lim4^{-n}h(x(2^nP))\), with \(\langle P,P\rangle=\widehat h(P)\). On each axis, the two marks of largest canonical height have Gram determinant greater than \(\frac5{48}L^2\). Suppose one axis has rank two. Then its primitive relation \(c\in\mathbf Z^3\) satisfies \(5\le\|c\|_\infty<0.652L+0.226\), and \(\|c\|_\infty<2\sqrt{(L+\frac12\log2)/\log1201}\) if \(c\) has a zero entry. The Gram matrix of the three marks on the other axis has least eigenvalue greater than \(L/200\).

**Its inputs, completely.**

1. The Néron–Tate canonical height on an elliptic curve over \(\mathbf Q\) is a quadratic form with a \(\mathbf Z\)-bilinear pairing, and it vanishes on torsion (Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., VIII.9.1, 9.3(a)–(c)).
2. The formal group of a Weierstrass equation with integral coefficients, minimal or not, over the integers of a finite extension of \(\mathbf Q_p\), and its identification with the points with \(v(x)<0\) (Silverman IV.1–IV.3 and the proof of VII.2.2). Reduction at a prime of good reduction is a homomorphism with that kernel (VII.2.1).
3. Dirichlet's approximation theorem; unique factorisation in \(\mathbf Z[i]\); quadratic reciprocity for \((3/p)\).
4. The main theorem's lemmas, in the form proved in `reviews/squares-theorem-second/PROOF-REWRITTEN.md` (twice refereed). Also the class floor, coefficient tests, norm-five lemma and opposite-depth bound of `squares/THEOREM.md` §§3, 5 (twice refereed, and re-derived in full here).
5. Finitely many comparisons of explicit integers and rationals, and rational enclosures of \(\log2\), \(\log1201\) and \(\sqrt3\) (`constants_exact.py`).

Nothing else is used: no primitive-divisor theorem, no third-party research paper, no computer search.

**How to describe its status.** "A written proof by the project, checked by two independent referee passes inside the project. The second pass included a complete rewrite and exact numerical tests on the available configurations of squares. It rests on the project's main theorem, which was refereed twice in the same way. It is not formally verified and has not been peer reviewed outside the project."

**What must not be said on its strength.**

- That no magic square of nine distinct squares exists, or that the sector \((2,3)\) is excluded. Both remain open.
- That the marked ranks are \((3,3)\), or that rank two is impossible on an axis. Only rank one is excluded.
- That the bounds are "Lean-verified" or "formally verified".
- That the determinant and eigenvalue bounds hold with the logarithm of a non-primitive centre root, or in a halved height normalisation.
- That the result is new, unless a literature search supports it; this report does not assess novelty. In particular, according to `squares/THEOREM.md`, Heard's working paper excludes rank one by a different route (primitive divisors); I did not read it. This proof is independent of it; it does not replace a published result.

## 8. Reproduction

From this folder, with Python 3 (standard library only) and PARI/GP 2.15 or later (`ellrank` is used):

```bash
python3 constants_exact.py   # under a second
python3 rows_norm5.py        # under a second
python3 envelope.py          # about 10 s
gp -q genuine.gp             # about 20 s; 800 MB PARI stack, peak resident memory under 100 MB
```

No process is left running.

## Levels of evidence of the claims in this report

| Claim | Level |
| --- | --- |
| Theorem A (rank floor, determinant bound) | written proof, independently refereed (two passes) |
| Theorem B (relation bounds) | written proof, independently refereed (two passes) |
| Theorem C (opposite depth and eigenvalue margin) | written proof, independently refereed (two passes) |
| Corollaries: a rank-two axis needs \(e\ge1525\); a two-support relation needs \(e>1.2\cdot10^{19}\); both step classes have Mordell–Weil rank \(\ge2\) | one line each from the above; exact checks; found independently by both referees (the first two) |
| Second proof of the rank-one exclusion (`squares/classes/REPORT.md` §1) | re-derived here, correct (its own review is separate) |
| Voutier–Yabuta values in PART2 §2 | not checked against the paper; numerically consistent on 3,852 doubles |
| Existence of a magic square of nine distinct squares; exclusion of \((2,3)\) | open |
