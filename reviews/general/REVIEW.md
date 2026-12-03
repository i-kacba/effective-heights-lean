# Referee report on the general statements (Stage III)

Subject: [`general/gram-formula/REPORT.md`](../../general/gram-formula/REPORT.md) with `certificate.gp` and `check.gp`.
Compared with [`reviews/sameaxis/REVIEW.md`](../sameaxis/REVIEW.md), [`classical/gram-spec/SPEC.md`](../../classical/gram-spec/SPEC.md) and [`literature/adjacent/REPORT.md`](../../literature/adjacent/REPORT.md).

## Verdict

**No clear defects found.** Every proof I checked is correct as written, and every displayed constant I recomputed agrees with the report. The report's correction of the earlier "exact identity" for \(K+\sum X_i\) is right. The earlier identity drops a real-place term, so it is false. The example \((2,3,4)\) confirms this, and so do 1,698 of the 18,632 small primitive triples I scanned. The corrected two-sided interval holds, and both of its endpoints are attained. The remaining points are wording and hypotheses (§8 below), not mathematics.

What the report proves is modest, and it says so. Theorem 1 is the classical bound on the difference between naive and canonical heights, carried over to every twist through the fixed curve. The lower bounds (10) for sextic and quartic twists are weaker than Voutier–Yabuta's, which imply them. Theorem 2 is the classical lattice argument of Masser type. Theorem 3 is a conversion lemma and supplies no certificate for the nine cells. The genuinely new items are the explicit, self-contained deductions, the corrected scalar normalisation, and the complete example of §7.

Section numbers below are the report's own. The task brief's "Section 2" (Lang-type bounds) is the report's §3, paragraph "Class height and exceptional regimes".

## 1. Local Gram identity (report §§1, 2, 5, 6)

**Checked by hand.**

- **Twist models.** The three rows of the table are isomorphisms onto the fixed curve:
  - sextic: \(Y^2=y^2/w^6=X^3+1\);
  - quartic: \(Y^2=X^3+w^4x/w^6=X^3+X\);
  - quadratic: \(Y^2=Fy^2=f(x)\).

  In each case \(t=X^q\) lies in \(k(B)\). The canonical height for \((O)\) does not change under these isomorphisms over \(\overline{\mathbf Q}\), because heights are absolute. Since \(h(X)=h(t)/q\), (1) is exactly the bound \(\widehat h-\tfrac12h(X)\in[-L_E,U_E]\) on the fixed curve. Its constants depend only on the fixed equation, so the bound is uniform in the twist, the specialization and the lift.
- **Duplication and Bézout.** The duplication map \(\Phi\) is the standard one. Its coprimality argument is right: at a root of \(f\), \(\Phi_1=(3X^2+A)^2\). The Bézout identities exist because the map from pairs of cubics to septics is an isomorphism exactly when the resultant is nonzero. The bounds \(-\log\ell_v\le d_v\le\log u_v\) follow, and the telescoping (3) with \(\sum_{j\ge0}4^{-j-1}=1/3\) gives \(L_E=\sum n_v\log\ell_v/6\) and \(U_E=\sum n_v\log u_v/6\).
- **Special constants (5) and §2.** I re-derived every case.
  - For \(X^3+1\): the 2-adic lower bound \(|4|\), the 3-adic \(|9|\) (from \(X^3-8Z^3-(X^3+Z^3)=-9Z^3\)), the archimedean \(1/2\) in both charts, and the upper bound 9. These give \(\log72/6\) and \(\log9/6\).
  - For \(X^3+X\): \(|8|\) at 2, \(1/4\) at infinity, and the upper bound 8.
  - Numerically, the generic Bézout recipe of §1 gives the cruder \(L=0.8138\) for \(X^3+1\) and \(L=0.5972\) for \(X^3+X\). For the non-CM test curve \(X^3-X+1\) it gives \(L=1.0258\) and \(U=0.4142\).
- **Bad places, real place, twists.**
  - At every prime \(p\ge5\) the fixed curve has good reduction. This includes the primes dividing \(F(b)\), so there the duplication correction vanishes and all unbounded contributions stay in \(e_v\). Formula (4), \(e_{\mathfrak p}=(\log p/e)\,i_{\mathfrak p}\), is correct: \(X\) has a double pole in the formal parameter.
  - The large local corrections that Voutier–Yabuta tabulate for the twisted model at \(p\mid b\) are what one gets by using \(x\) in place of \(X\). They do not appear here.
  - At the real and complex places, (5) holds with ordinary moduli and weights \([k_v:\mathbf Q_v]/[k:\mathbf Q]\).
- **Phase identity and the coefficients.**
  - Identity (15) follows from \(1+\omega+\omega^2=0\) and \(\widehat h([\zeta]Q)=\widehat h(Q)\). The contrasts are \(-2B/3\) for phase 1 and \(+B/3\) otherwise.
  - The excess formula (14) is right in all three branches:
    - positive equal depths, through \(u-u'=(z^3-z'^3)/(1-(u^2+uu'+u'^2))\), giving excess \(c+3h\) with \(a=0\);
    - depth zero with unit abscissae, where \(Y\) is étale;
    - depth zero with nonunit abscissae, where \(X\) is étale, the excess is \(c-3a\), and there is no excess when the valuations are unequal.
  - Transversal: \(c_{\rm loc}=3\gamma-V/2\), \(a_{\rm loc}=\gamma+\min(v_p(a),v_p(b))-V/3+2h\), and \(B=V/2-3h_a=3x_{p,c}/\log p\) when \(c\) is the sole nonunit. All other unit patterns give \(B=0\). Phase 1 holds exactly when \(a\equiv b \pmod p\). The negated contrast on the plus differences gives **2 and −1**.
  - Same axis: \(B_p=(v_p(G)+V/2-3m_0-3h)^+\) with **−2/3 and 1/3**. This is identical to the refereed same-axis formula, including the preferred-phase rule and the conjugate-averaged \(A_v=\frac19\log(\max(1,|t_\omega|)/\max(1,|t_1|))\) at 2, 3 and infinity. It also matches SPEC §2 entry by entry.
  - The uniform error \(2(L_E+U_E)/3=\log(648)/9=0.7193<0.720\) is weaker than the refereed \((-0.695,0.592)\), but it needs none of the packet estimates.
- **Scalar normalisation (16).**
  - Finite places: at each finite place the two smaller depths agree, and the largest depth is \((v_p(D)-v_p(4))^+\log p/6\). If \(D\) is even then \(4\mid D\), because \(a^3-b^3-c^3\) is even.
  - Real place: there the sum is largest plus middle minus smallest, \(\frac16\log(B_3B_2/B_1)-\frac16\log|D|\).
  - Summing these gives (16).
  - Bounds on the ratio: \(B_3B_2/B_1\ge B_3\ge H^6/2\), using \(|D|\ge H^6/2\) when the dominant coefficient is isolated. The upper bound is \(\max(5H^6,4H^6)\), using \(|D|\le5H^6\) by separate convexity.

**Checked numerically** (`transversal.gp`):

- **The \((2,3,4)\) example.** Here \(D=-23\). The value computed directly from all places is \(K+\sum X_i=1.617343421307\), equal to (16). The earlier formula gives \(1.473502385081\), and the difference is exactly \(\log(4/3)/2\).
- **Scan of all primitive triples** with \(|a|,|b|,|c|\le14\) and \(abcD\ne0\), 18,632 triples:
  - (16) agrees with the direct computation to \(10^{-76}\);
  - the earlier identity fails on 1,698 of them;
  - \(K+\sum X_i-\log H\) fills \([-\log8/6,\log5/6]\) exactly. The lower end is attained at \((1,1,2)\) and the upper end at \((1,1,-1)\).
- **Phase rule against PARI canonical heights.** I tested 2,094 lines with 564 type-1 and 1,105 type-\(\omega\) excess primes \(p\ge5\).
  - The residual \(2\langle P_a,P_b\rangle-A_{\rm fin}-\mu_c(\infty)\) lies in \([-1.392,0.747]\) for \(D>0\) and \([-1.188,0.323]\) for \(D<0\). Both are inside the quoted earlier intervals.
  - With \(2x_{\infty,c}\) instead of \(\mu_c(\infty)\), the residual lies in \([-1.514,1.125]\), inside \([-4.504,2.825]\).
  - With the type rule inverted, the residual spreads to \([-6.20,4.57]\). So the test is sensitive to the coefficients.
  - The quoted earlier intervals themselves remain prior results, as the report says.

## 2. Lang-type lower bounds (report §3, (8)–(10))

**Algebra.** For \(t=x^3/F\) one has \(y^2/x^3=(t+1)/t\), so \((y/x)^6R_6(t)=x^3/t=F\). The quartic identity follows the same way, and the quadratic case gives \(F=f(t)/y^2\). With \(t=a/b\) in lowest terms the integral representatives are:

| Family | Representative | Degree | Bound on \(\lvert N\rvert\) |
|---|---|---:|---|
| sextic | \(a^2b(a+b)^3\) | 6 | \(8H^6\) |
| quartic | \(ab(a+b)^2\) | 4 | \(4H^4\) |
| quadratic | \(b(a^3+Aab^2+B_0b^3)\) | 4 | \((1+\lvert A\rvert+\lvert B_0\rvert)H^4\) |

The signed \(m\)-th-power-free representative \(d_0\) divides \(N\). Indeed \(N=d_0s^m\) with \(v_p(d_0)\le m-1\) forces \(v_p(s)\ge0\), and the signs agree because \(m\) is even.

**Passage to the canonical height.** Only the lower half of Theorem 1 is used: \(\widehat h(P)\ge h(t)/(2q)-L_E\) with \(h(t)=\log H\). This is uniform in the twist, because \(t\) is the coordinate on the fixed curve. Then \(\log H\ge(\log|d_0|-c)/\deg\), which gives slopes \(1/36\), \(1/16\), \(1/8\) and the constants of (10) exactly. In decimal form:

- sextic: \(\log|d_0|/36-0.7705\);
- quartic: \(\log|d_0|/16-0.6643\);
- quadratic: \((\log|d_0|-\log(1+|A|+|B_0|))/8-L_E\).

**Exceptional values.** These are the values where \(N=0\), and all of them are torsion or \(O\):

- \(t=0\), that is \(x=0\): a 3-torsion flex on the sextic family, a 2-torsion point on the quartic family;
- \(t=-1\), that is \(y=0\): 2-torsion;
- \(t=\infty\): the point \(O\);
- in the quadratic case, \(f(t)=0\): 2-torsion.

**Comparison with the literature.** The bounds are consistent with the literature and weaker; nothing is suspiciously strong.

- **Sextic.** Voutier–Yabuta give \(\widehat h>\log|b|/36-0.2262\) in every Tamagawa case, with slopes up to \(1/6\) (see `literature/adjacent`). So (10) for \(m=6\) is implied by Voutier–Yabuta.
- **Quartic.** The same holds for \(m=4\), where Voutier–Yabuta give at least \(\log|a|/16-\log2/8\).
- **Quadratic.** Slope \(1/8\) in \(\log|d|\) is the classical one. For example, Voutier–Yabuta's congruent-number specialisation is \(\frac18\log n+\frac9{16}\log2\) for odd \(n\).

The report's own phrasing ("direct proofs sufficient here") is accurate.

**Numerics** (`lang.gp`). Every rational point \(P\ne O\) on a twist in these families is \(\pm\) the point attached to some \(t\), and conversely. So the parametric scans below test all non-torsion points with \(H(t)\) up to the stated bound, on all twists at once. The rows are labelled by the class representative used in each family (\(b\) for the sextic family, \(a\) for the quartic family, \(F\) for the quadratic family).

| Family | Points tested | Distinct classes | Twists with a found point (searched separately) | \(\widehat h-h(t)/(2q)\) | Proven interval | Smallest margin over (10) |
|---|---:|---:|---:|---|---|---:|
| sextic, \(H(t)\le60\) | 4,403 | 4,302 | 154 | \([-0.481,0.327]\) | \([-0.713,0.366]\) | 0.549 |
| quartic, \(H(t)\le60\) | 4,404 | 2,119 | 299 | \([-0.249,0.260]\) | \([-0.578,0.347]\) | 0.578 |
| quadratic twists of \(X^3+1\) | 1,956 | 1,432 | 16 | \([-0.498,0.327]\) | \([-0.713,0.366]\) | 0.800 |
| quadratic twists of \(X^3-X+1\) | 1,959 | — | 18 | \([-0.612,0.328]\) | \([-1.026,0.414]\) | 0.763 |

The searched twists were scanned separately by a point search on sixth-power-free \(b\) (sextic), fourth-power-free \(a\) (quartic), and squarefree \(F\) (quadratic). On those independently found points the divisibility \(d_0\mid N\) also held.

As a sanity check of normalisations, Voutier–Yabuta's bounds also held everywhere. In the quartic case the margin was \(3.5\cdot10^{-5}\), at \(a=42172020\equiv52\bmod64\), so their \(c=-1/8\) case is nearly sharp.

## 3. Theorem 2 (report §3)

**The lattice argument is correct.**

- \(M\) bounds the minimum of \(\Lambda=\langle P_i\rangle/\mathrm{tors}\), the group generated by the marks, as stated. Any lower bound for non-torsion points of \(E_F(k)\) supplies it, so a Lang-type bound or the uniform floor qualifies.
- Hadamard gives \(\mathrm{vol}\le H^{r/2}\), and Hermite gives \(\mathrm{covol}\ge(M/\gamma_r)^{r/2}\). Together these give \(D\le D_*\).
- \(D\Lambda\subset\Lambda_I\) gives coordinates \(a_{ij}/D\), and Cramer with maximal volume gives \(|a_{ij}|\le D\).
- **Saturation.** Projection to the non-pivot coordinates is injective on the relation lattice. Its image is the kernel of \(\mathbf Z^s\to\Lambda/\Lambda_I\), which is surjective, so the index is \(D\). The HNF entries are at most \(D\), and the lift is at most \(sD\).
- **Torsion.** \(G_I\cap T=0\) gives \([G:G_I]=D|T|\), and the lift is at most \(s|T|D\).
- **Minkowski substitute.** \(\gamma_r\le4\,\mathrm{vol}(B_r)^{-2/r}\) is correct.
- **CM paragraph.** The conjugation argument is right: \([\theta-\bar\theta]\) is an isogeny, so over \(\mathbf Q\) the integer rank equals the CM rank.
- **Floor \(\delta=N^{-2}\).** The point count (Mahler measure, \(2^jM\)) and the multiples argument are correct. The floor is astronomically small, which the report acknowledges.
- **Exceptional-regime algebra.** \(H/M\le2(a+c_0)/(c_1\eta)\) is correct.

**Numerics** (`relations.gp`). The script follows the proof step by step on real Mordell–Weil data:

- \(y^2=x^3-97x\): rank 2 with \(\mathbf Z/2\) torsion, 150 configurations of 5 marks;
- \(y^2+y=x^3-7x+6\): rank 3, 150 configurations of 6 marks.

In every case \(D\le D_*\) (largest ratio 0.84), \(|a_{ij}|\le D\), the projection index equals \(D\) or \(D|T|\), the lifted HNF columns form an integral basis of the relation lattice, and both lift bounds hold.

**Precedents.**

- **Masser 1989.** I could not access the primary text (the publisher returned HTTP 403 to every request). My comparison therefore rests on the same publisher abstract the report used ("injective almost always … quantitatively nearly best possible").
- **Masser–Zannier.** I verified the primary text (C. R. Acad. Sci. Paris 346 (2008), p. 492). It says the sparseness "in one sense … follows from a general result" of Masser 1989. A stronger conclusion, bounded \(h(\lambda)\), comes from Silverman 1983. This matches the report's description.
- **Masser's lemma.** From memory, not checked against a primary text: Masser's "Linear relations on algebraic groups" (1988) contains the same Hadamard–Minkowski lemma, with a height lower bound \(\eta\) in place of \(M\) and exponent \((n-1)/2\). The report correctly claims no priority for the lattice argument.
- **Silverman's curve-base theorem.** Its description matches the literature report, and is UNVERIFIED there against the 1983 text.

## 4. The exact test on the leading matrices (report §4)

**Correct and correctly limited.**

- The distance formula (12) is right. Weyl gives the lower bound, and truncating to the top \(r_*\) positive eigenvalues attains it, including \(r_*=0\).
- Theorem 3 follows in two lines from (11).
- The rank-\(\le n-s_0\) to subgroup step is correct.
- Habegger's bounded-height theorem for arbitrary \(s\) is his unnumbered theorem on p. 407, as recorded in `literature/bounded-height`.

For the nine cells the section claims only the qualitative Habegger range, rank \(\le3\) on \(W^{\mathrm{oa},[6]}\). That claim is conditional on the Stage 0 index, which is not yet refereed. The section states explicitly that no separation certificate and no explicit bound is supplied. It also states that the arithmetic exceptional set of (13) has no controlled Zariski closure without a further lemma. Nothing in it overclaims.

## 5. The complete example (report §7)

Both report scripts pass under PARI/GP 2.17.4. `check.gp` reproduces the quoted discrepancies, \(6.69\cdot10^{-5}\) and \(1.31\cdot10^{-5}\). Its output is in `report-scripts.out`.

My own checks (`example.gp`) reproduce the proof step by step:

- **Symbolic algebra over \(\mathbf Q(t)\):**
  - the marks lie on the curve;
  - the chord on \(Fy^2=f(x)\) gives exactly \(x(P\pm Q)=p(\pm t)/q_0(\pm t)\), with \(q_0=(t+1)^2(t^2+1)\);
  - both Bézout vectors give \(1\) and \(t^7\), with coefficient sums 12, only the denominator 3, and upper norm 8.
- **Cutoff.** \(e^{24C}=72^5\cdot9\cdot288^3=2^{30}3^{18}<6^{24}\), so \(C=1.6904<\log6\). Dependence therefore forces \(H(t)\le5\).
- **Symmetries.** Sign reversal and inversion are correct, as rational isomorphisms swapping or negating the marks. This leaves the nine fractions \(a/b\) with \(1\le b<a\le5\).
- **Reduction to integer inequalities.** Diagonal \(\ge(\log H_0/2-L)/4\) and \(|\langle P,Q\rangle|\le(\log(J/I)/2+L+U)/16\) lead to \(H_0^{12}I^3>72^5\cdot9\cdot J^3\) exactly. My own loop confirms all nine inequalities and \(8^3>72\) at \(t=1\).
- **Regulator scan.** I computed the regulator with `ellheight` for all 1,958 reduced \(t=a/b\) with \(|a|,b\le40\). It vanishes exactly at \(t=\pm1\), where \(\widehat h(P)=0.32662=\pm\langle P,Q\rangle\). Elsewhere its minimum is \(0.449\), at \(t=\pm2\). The proof's diagonal and pairing bounds held at every sample.
- **Index.** \(s_0=1\) is correct.

## 6. Lean targets (report §8)

All five targets are **true**. They are task descriptions rather than formal statements, and a few hypotheses should be written into the Lean signatures:

| Target | Hypotheses to add |
|---|---|
| 1 | Say "the signed \(m\)-th-power-free integer \(d_0\) with \(F(b)\in d_0\mathbf Q^{\times m}\)" instead of "reduced integral class". The monomials are \(S^7,T^7\) of the homogenised forms. |
| 3 | The field must contain the cube roots of unity, and the inputs must be nonzero with equal valuation. Orthogonality of \(\omega\) is needed only for \(\|\omega q\|=\|q\|\). |
| 4 | \(r\ge1\), \(M>0\), and the list spans a rank-\(r\) lattice. Use Minkowski's convex-body theorem in place of a Hermite constant, unless one is defined. |
| 5 | \(\delta>0\) and \(a>0\). The case \(T=0\) gives \(h\le b_0/a\). The \(2\times2\) instance with \(A=I_2\), \(\delta=1\) and \(B_*=L+c\) recovers exactly the cutoff \(C\) of §7. |

## Classified findings

**(a) Clear defects.** None.

**(b) Fixable gaps.**

1. **The earlier identity was accepted as exact by an earlier referee.** The same owner's earlier attack stated \(K+\sum X_i=\frac16\log\max(|D|,4M^3)-\ldots\) as an exact identity, and its internal referee accepted it as exact. That identity is false, as shown above. Repair: use (16), or only the interval. Any downstream use of the equality (as opposed to the interval) should be rechecked. The interval in SPEC (`lineBRatioBounds`, `naiveHeightBounds`) is already the corrected one.
2. **Lean target wording.** Add the hypotheses listed in §6.

**(c) Weak concerns.**

1. The novelty is in the explicit deductions, not in the methods (Theorem 1 is classical, Theorem 2 is Masser-type, and (10) is implied by Voutier–Yabuta for \(m=4,6\)). The report says this itself.
2. The constants are "absolute" only outside the exceptional regime \(\mathcal D<\eta h_B\), and that regime is where the cube problem's difficulty lives. The floor \(\delta\) is far too small for computation.
3. Masser 1989 was not read in the primary text, by the report or by me.

**(d) Optional remarks.**

1. Both ends of the corrected interval \([\log H-\log8/6,\log H+\log5/6]\) are attained.
2. The 0.720 phase-contrast bound is a clean replacement for the earlier place-specific estimates, at a cost of about 0.13.
3. The generic Bézout constants are about 0.1 above (5).

## Safe statements

- **Theorem 1 and (5): correct.** For the three twist families, \(\widehat h(R)=h(t_R)/(2q)+\epsilon\) with \(-L_E\le\epsilon\le U_E\), uniformly in the twist. The constants are \((\log72/6,\log9/6)\) for \(Y^2=X^3+1\) and \((\log32/6,\log8/6)\) for \(Y^2=X^3+X\). The error on twice a pairing lies in \([-2L_E-U_E,2U_E+L_E]\).
- **Good-prime phase coefficients: correct.** The transversal coefficients are \(2,-1\) on \(x_{p,c}\), with phase 1 exactly when \(a\equiv b\pmod p\). The same-axis coefficients are \(-\frac23,\frac13\), with excess \(B_p=(v_p(G)+V/2-3m_0-3h)^+\). The three-phase identity (15) has error of modulus \(<0.720\) when the raw contrasts at 2, 3 and \(\infty\) are kept.
- **Scalar normalisation: correct.**
  \[
  K+\sum X_i=\tfrac16\log(B_3B_2/B_1)-\mathbf 1_{2\mid D}\tfrac{\log2}{3}\in[\log H-\tfrac{\log8}{6},\ \log H+\tfrac{\log5}{6}].
  \]
- **Lang-type bounds: correct, and weaker than the literature.** Over \(\mathbf Q\), for non-torsion \(P\), \(\widehat h(P)\) is at least
  - \((\log|d_0|-3\log2)/36-\log72/6\) on sextic twists;
  - \((\log|d_0|-2\log2)/16-\log32/6\) on quartic twists;
  - \((\log|d_0|-\log(1+|A|+|B_0|))/8-L_E\) on quadratic twists.
- **Theorem 2: correct as stated.** All three bounds hold: \(D_*\), \(sD_*\) and \(s|T|D_*\), with \(M\) the minimum of the lattice generated by the marks.
- **Theorem 3 and (12): correct.** They give no conclusion for the nine cells without a certificate.
- **Theorem 4: correct.** It is a written proof with an exact certificate, refereed here and confirmed numerically. On \((t^6+1)y^2=x^3+1\), \(t\in\mathbf Q^\times\), the marks \((t^2,1)\) and \((t^{-2},t^{-3})\) are dependent modulo torsion exactly for \(t=\pm1\), where the marked rank is 1; elsewhere it is 2.

## Files and reproduction

| File | Content |
|---|---|
| `transversal.gp`, `.out` | (16), the \((2,3,4)\) example, interval scan, phase coefficients against canonical heights |
| `lang.gp`, `.out` | Theorem 1 intervals and the bounds (10) on the three families; generic Bézout constants |
| `relations.gp`, `.out` | Theorem 2 on two Mordell–Weil groups, following the proof |
| `example.gp`, `.out` | Independent algebra, certificate and regulator scan for §7 |
| `report-scripts.out` | Output of the report's `certificate.gp` and `check.gp` |

With a PARI/GP binary in the shell variable `GP` (2.17.4 used), each run takes a few seconds:

~~~sh
for f in transversal lang relations example; do nice -n 19 "$GP" -fq $f.gp < /dev/null > $f.out; done
grep -c '^PASS$' *.out
~~~
