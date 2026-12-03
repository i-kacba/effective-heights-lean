# Audit: uses of the defective scalar identity and of refuted real-place constants

Follow-up to [`reviews/general/REVIEW.md`](../general/REVIEW.md), finding (b)1.

## Outcome

**No report of this attack uses the false equality in a derivation, and no affected constant needs to change.**

- Every height-versus-naive-size comparison is a one- or two-sided inequality, and all are taken from the corrected interval or from routes that avoid the identity.
- No report uses a refuted real-place constant except as an item in the digest's list of refuted values.
- One edit is required: the statements digest still prints the false identity as exact.
- Three edits are optional: status and citation updates.

## Why the error is harmless in one direction

For a primitive transversal, let \(B_{\max}\ge B_{\rm mid}\ge B_{\min}\) be the three quantities \(B_i=\max(|D|,4|a_ja_k|^3)\). The corrected formula, refereed in `reviews/general`, is

\[
K+\textstyle\sum X_i=\tfrac16\log(B_{\max}B_{\rm mid}/B_{\min})-\mathbf 1_{2\mid D}\tfrac{\log 2}{3}.
\]

The earlier formula drops \(\delta_{\rm def}=\frac16\log(B_{\rm mid}/B_{\min})\). This is exactly the real defect: the second-smallest real depth minus the smallest. Therefore

\[
\text{old}\ \le\ K+\textstyle\sum X_i\ \le\ \text{old}+\delta_{\rm def},\qquad
0\le\delta_{\rm def}\le\tfrac16\log(2+\sqrt8)=0.26242\ (D>0),\ \ \le\tfrac16\log4=0.23105\ (D<0).
\]

The two bounds on \(\delta_{\rm def}\) are the earlier referee's suprema, as recorded in the digest.

**Numerical check** (`defect.gp`). I scanned 179,918 primitive lines: the full box \(|a|,|b|,|c|\le14\), plus random lines up to \(10^6\), half of them near a cusp.

- No gap was negative.
- The largest gap was 0.258412 for \(D>0\), at \((-7468,-4454,-4419)\).
- The largest gap was 0.226959 for \(D<0\), at \((47,47,74)\).
- Both maxima are below the suprema.

**Consequences.**

- Any **lower** bound on \(K+\sum X_i\) derived from the old equality remains valid. This covers bounds on \(\log H\) or \(\log Z\) in terms of heights.
- An **upper** bound derived from it would be too small by at most 0.26242. No report derives such an upper bound.
- The stated interval \([\log H-\log8/6,\ \log H+\log5/6]\) is unchanged. Its proof is in `reviews/general`.

## Table

The first column names the file. Column (a) gives where the comparison is used, (b) what kind of comparison it is, (c) whether the conclusion is affected, and (d) the action needed.

| File | (a) Where | (b) Kind | (c) Affected? | (d) Action |
|---|---|---|---|---|
| `classical/gram-spec/GramSpec.lean` | Fields `diagonal` [−0.5216 / −0.50571, 0.36621], `transversalError` [−4.504, 2.825], `lineBRatioBounds` \(M_T^6/2\le B_{\max}B_{\rm mid}/B_{\min}\le5M_T^6\), and `naiveHeightBounds` [log \(M_T\) − log8/6, log \(M_T\) + log5/6]. The consequence `height_le_line_size` follows. | Two-sided inequalities only. No field states the equality. `lineBRatio` already contains the corrected middle term. | No. These are the refereed safe intervals. | None. |
| `classical/gram-spec/SPEC.md` | §3 (corrected formula and interval) and §4 (table of fields). | It states the corrected formula and says explicitly that the earlier identity omitted the real term. Everything downstream uses the interval. | No. | Optional: in the rows `lineBRatioBounds` and `naiveHeightBounds`, cite `reviews/general` as the referee of the corrected proof. |
| `classical/gram-cone/rank-two-gap.md` | §1: \(\sum_iX_i\le S+\delta\) with \(\delta=\log(2+\sqrt8)/6\), and \(h\le2S+\delta+5.0256+0.36621\). §4: \(\log H_T\le3(h+0.5216)+\log8/6\). | Inequalities. §1 charges the real middle-minus-minimum gap to \(\delta\), which is exactly the term the old identity dropped. §4 uses the lower end of the interval. The report says "Only the safe inequalities are used". | No. I checked both steps. | None. |
| `classical/gram-cone/REPORT.md`, `patterns.md`, `row-constant.md` | `patterns.md` error budget \(0.5216+4(4.504/2)+4(0.695/2)+30\delta\), with \(\delta=\log(2+\sqrt8)/6\). Floors use \(-\log3/3\) at 3 and \(-\log(10/3)/3\) at the complex place. "Exact identity" elsewhere means vanishing words, not the scalar formula. | Inequalities with safe constants. | No. | None. |
| `classical/rank2-effective/REPORT.md` | \(h\le2L+2\), with \(L=\log Z\); \(4L\le2\sum h(w_i)\); \(h_2(P_i)\le3\widehat h+3\). These are prior fixed-model comparisons. Voutier–Yabuta \(\mu>\ell/36-2\). | Inequalities. The first three come from the earlier attack's fixed-model inverse, not from the Gram scalar formula. | No. \(h\le2L+2\) also follows from the interval: \(h\le\log M_T+0.635\) with \(M_T\le Z^2\). | Optional: give this one-line derivation and label the other two as Prior. |
| `classical/rank2-effective/PART2.md` | Diagonal \(\ge K+X_i-0.5216\); \(\lvert C_{ij}\rvert\le X_k+2.252\); \(\mu\ge K_{\rm fg}-0.354\). The quantity \(\rho=2L-\log\lvert D\rvert/6\) is a definition. | Inequalities and definitions. | No. | None. |
| `classical/packet-rank2/REPORT.md` | §4: \(h\le\log H+\log5/6+0.36621<\log H+0.63445\), and \(\log H\ge\mu_0\lVert\lambda\rVert_2/\sqrt3-0.63445\). | Upper end of the interval plus the safe diagonal upper bound. This equals Programme B's direct route \(\log(5H^6)/6+\log3/3\). | No. 0.63445 is correct. | None. |
| `classical/explicit-habegger/REPORT.md` | "Scale on physical squares": \(2\log Z\le3\widehat h_M+27\), from the prior fixed-model inverse. | Inequality, and a lower bound on heights, so the defect cannot break it. | No. | Optional: label it as a Prior input, unrefereed here. |
| `barrier/programme-b/REPORT.md` (+ `check.py`, `LatticeLemma.lean`) | §2: \(h(t)\le\log(5H^6)\), and safe diagonal upper bound \(\log3/3\), giving \(h\le\log H+0.63444\). \(\log H=L/6+\log s+\rho\) is a definition. Real floor for \(d>0\) from the referee's §4. | Inequalities. **Confirmed**: it avoids the identity, and its remark on the missing real term and on the surviving interval is correct. | No. | None. |
| `exotic/wildcard/REPORT.md` | Diagonal \([K-0.522,K+X+0.367]\); formal floor \(K_{\rm fg}-0.354\). | Inequalities. There is no comparison with \(Z\). | No. | None. |
| `exotic/rarity/REPORT.md` | §1: \(h\le2\log Z+0.6\le3L\), via \(h(t)\le12\log Z+\log4\) (from \(4u^3\le4Z^{12}\) and \(\lvert D\rvert\le3Z^{12}\)) and correction \(\le0.367\). Large-class \(\mu\ge\log\lvert d\rvert/72\). | Upper bounds computed directly from \(t\), the Programme B route. | No. I re-derived the 0.6. | None. |
| `exotic/rarity/PART2.md` | Primitive packet height \(H\le Z^2\). | Naive size only. | No. | None. |
| `classical/rank-one/PROOF.md` | Diagonal \(\xi_i\ge-0.521588\). Pairings \(-X_i-4.488378\le2\langle P_j,P_k\rangle\le2X_i+2.752168\). | Inequalities. These are the earlier rank-one referee's exact-endpoint sums. Their real part, \(\delta_\infty\in[-2.872521,1.661046]\), is derived with the **corrected** defect bound \(J=2+\sqrt8\). No scalar identity is used. | No. In `reviews/general`, the residual \(2\langle P_a,P_b\rangle-A_{\rm fin}-2x_{\infty,c}\) on 2,094 lines lies in \([-1.514,1.125]\). | None. |
| `stage0/gap-index/REPORT.md`, `classical/geometry/REPORT.md` | Index computations. The geometry rank-one estimate uses Viada's normalisation and \(C(E)\). "Exact identities" there are algebraic. | No Gram scalar comparison. | No. | None. |
| `reviews/prior-cubes-vectors/DIGEST.md` | Line 67, in the "Safe" list: \(K+\sum_iX_i=\tfrac16\log\max(\lvert D\rvert,4M^3)-\ldots\in[\ldots]\). | **Presents the false equality as exact.** The interval on the same line is right. The refuted-endpoint paragraph (line 72) correctly lists 0.260, 0.2596, the \(\delta_\infty\) endpoints, 0.3266, −0.5057 and ±1.5607. It does not list this identity. | The equality is false; the interval survives. | **Required edit**, see below. |

The whole-checkout search found no other occurrence of the old formula or of the refuted values. Outside the digest, I searched for `4M^3`, `max(|D|,4…)`, `Corollary C`, 0.260, 0.2596, 0.743, 0.990, 0.3266, −0.5057 and 1.5607.

## Edits for the authors

1. **Required.** In `reviews/prior-cubes-vectors/DIGEST.md`, replace the bullet at lines 65–69 with the following text, and append one sentence to the refuted paragraph (line 72):

   > For a primitive line, order \(B_i=\max(|D|,4|a_ja_k|^3)\) as \(B_{\max}\ge B_{\rm mid}\ge B_{\min}\). Then \(K+\sum_iX_i=\tfrac16\log(B_{\max}B_{\rm mid}/B_{\min})-\tfrac13(\log2)[2\mid D]\in[\log H-\tfrac16\log8,\log H+\tfrac16\log5]\). Both endpoints are attained, at \((1,1,2)\) and \((1,1,-1)\). Source: corrected in this attack, `general/gram-formula` §6, refereed in `reviews/general`.

   > The identity \(K+\sum_iX_i=\tfrac16\log\max(|D|,4M^3)-\ldots\), stated as exact in the Gram report and accepted by its referee, omits the real defect \(\tfrac16\log(B_{\rm mid}/B_{\min})\in[0,\tfrac16\log(2+\sqrt8)]\). Example: \((2,3,4)\), \(D=-23\), missing \(\tfrac12\log\tfrac43\). The interval is unaffected.

2. **Optional.** In `classical/gram-spec/SPEC.md` §4, rows `lineBRatioBounds` and `naiveHeightBounds`: change "Corrected proof independently checked here" to "refereed in `reviews/general`", and link it.
3. **Optional.** In `classical/rank2-effective/REPORT.md`, "Prior uniform height input": add "\(h\le\log M_T+0.635\le2\log Z+0.635\) by the refereed interval (`classical/gram-spec`)", so that \(h\le2L+2\) no longer rests on an unpublished prior comparison.
4. **Optional.** In `classical/explicit-habegger/REPORT.md` and in `classical/rank2-effective/REPORT.md` (the "\(4L\le2\sum h(w_i)\)" step), label the fixed-model inverse comparison \(2\log Z\le3\widehat h_M+27\) as Prior, not re-checked here. Being a lower bound on heights, it is immune to the defect in any case.

## Evidence level and reproduction

- **Written check, this audit.** Every row of the table: I read the cited step and verified the direction and constant of each inequality. For rank-one, the sharper prior constants were traced to the earlier rank-one referee.
- **Numerical.** The gap scan above.
- **Not covered.** The prior fixed-model inverse comparisons themselves, which are not refereed here.

Reproduce with a PARI/GP binary in `GP`:

~~~sh
nice -n 19 "$GP" -fq defect.gp < /dev/null    # prints PASS
~~~

[`defect.gp`](defect.gp) · [`defect.out`](defect.out)
