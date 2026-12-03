# Referee report on Theorem 5c and the reworked squares instance (commit `5640572`)

**Subject:**
- [`general/theorem/THEOREM.md`](../../general/theorem/THEOREM.md) §3.3 (Theorem 5c, its families table, the averaged endpoint) and the new §7 paragraph "Precedents for Theorem 5c";
- [`INSTANCES.md`](../../general/theorem/INSTANCES.md) §§1 and 3 (the squares instance: (S2), (S2a), (S3) table, the norm-74 deduction);
- [`instances.py`](../../general/theorem/instances.py).

Version: commit `5640572` (md5 of the three files `78c51692…`, `f68ce92a…`, `71b36392…`). The working tree matches it.

Independent checks: `c5_check.py` and `c5_check.out`, written from the text. `c5_instances_replay.out` is the output of the committed `instances.py`.

## Verdict

**No clear defects and no fixable gaps found.**

1. **Theorem 5c: correct.**
   - *Descent.* Isogeny and dual-isogeny descent run over a fixed field \(K\ni\mu_\ell\), and the rank over \(K\) bounds the rank over \(k\). Units and the class group are those of the fixed \(K\); only \(|S|\) grows, by at most \([K:k]\,\omega_k(\mathfrak d)\). This gives \(R\le A+B\,\omega_k(\mathfrak d)\) with the stated \(A,B\). Checked step by step.
   - *Families.* The table is right:
     - quadratic twists of any \(E\), with \(K=k(E[2])\), or \(K=k\) when there is a rational 2-isogeny;
     - quartic twists, with \(K=k\);
     - cubic twists \(y^2=x^3+b_0\alpha^2\), with \(K=k(\mu_3,\sqrt{b_0})\).
   - *Unrestricted sextic family.* The argument that it admits no fixed \((K,\ell)\) is correct, and it is stated with the right restriction: it says nothing about other methods.
   - *Cross-checks.* For the congruent family the constants give \(A=4\), \(B=2\); for \(y^2=x^3+16m^2\) they give \(A=6\), \(B=4\). These reproduce the known \(4+2\omega\) and Programme B's \(6+4\omega(m)\).
2. **Count (15): correct; the \(o(1)\) is explicit, but it decays only like \(1/\log\log T\).** The text says "\(O(1/\log L)\)" but does not give its size.
   - For the squares instance (three pairs, \(\delta=1/10\)) the excess is 0.93, 0.19, 0.10 and 0.076 at \(\log E=10^3,10^6,10^9,10^{12}\). It stays above \(\delta\) itself up to \(\log E\approx10^9\).
   - This is the same phenomenon the Programme B Part III referee found, though much milder (there \(e\approx5.2\) at \(\log E=10^6\)).
   - **The fully numerical constants** avoid the \(o(1)\) entirely and **are correct**: \(2^{7160}E^{1/10}\) and \(2^{178\,361}E^{1/100}\) for every \(E\ge2\). I recomputed them and they are conservative; the true prefactors are about \(2^{1770}\) and \(2^{31\,600}\).
3. **Smith: the right theorem, applied correctly.** It is *The distribution of \(\ell^\infty\)-Selmer groups in degree \(\ell\) twist families II*, arXiv:2207.05143v2, Theorem 1.1, checked at the source.
   - It holds for **any** abelian variety over **any** number field, with no condition on the 2-torsion field.
   - It sums over all cyclic degree-\(\ell\) extensions of absolute discriminant \(\le H\), so all signs are included.
   - The text's map from classes with \(N\mathfrak d_2\le Y\) to quadratic fields with \(|\Delta|\le|\Delta_k|^2N(4)Y\) is injective and correct.
   - The implied constant is unspecified, and Smith's range condition \(m<c\log\log\log H\) makes it astronomically large. The text says "unspecified prefactor".
4. **Squares instance: arithmetic exact.**
   - Cutoffs \(3/40\) and \(3/400\).
   - All 24 strict boxes, including rank two: 30 and 307 at the cutoffs, 23 and 230 at the endpoints.
   - \(\delta_*=4/(75\sqrt3)=0.0307920\), at which the rank-two box is exactly 74.
   - "Principal class" means the squarefree classes of the two principal steps \(D\) (rows) and \(S\) (columns).
   - The dependence on the norm-74 sieve is stated. That sieve's referee report has since concluded "correct, no defects" (untracked in the working tree at the time of this review).
   - **The deduction adds nothing once the coupled Gram argument is accepted.** `reviews/squares-22/REVIEW.md` (also untracked) referees "no magic square of nine distinct positive squares has both axes of rank two". It gives two proofs: coefficients \(\le23\) with no class condition plus the sieve, and a sieve-free one with coefficients \(\le2\). So the class-cutoff deduction and its count \(E^{\delta_*+o(1)}\) concern an empty sector. INSTANCES mentions the coupled argument only as a "stronger all-height exclusion" relying on the sieve, and does not mention the sieve-free proof; see (c2).
5. **Novelty wording: no literature-novelty claim found.** Two phrases could be read that way; see §5.
6. **Replay:** `instances.py` at `5640572` exits 0 and prints exactly the stated constants and boxes.

## 1. Theorem 5c, step by step

**Setting.** \([\alpha]\in k^\times/k^{\times m}\). The reduced ideal is \(\mathfrak d=\prod\mathfrak p^{v_{\mathfrak p}(\alpha)\bmod m}\), with \(x=\log N\mathfrak d\) and \(\omega_k(\mathfrak d)\) the number of prime ideals dividing \(\mathfrak d\). The construction is class-invariant. Over \(\mathbf Q\), \(x=\log|d_{\rm red}|\).

**Which descent.** Let \(\varphi:C_\alpha\to C'_\alpha\) be a \(K\)-rational \(\ell\)-isogeny whose kernel and dual kernel consist of \(K\)-points, with \(\mu_\ell\subset K\).
- Both kernels are then trivial Galois modules, isomorphic to \(\mu_\ell\).
- So the two Kummer maps send \(C'(K)/\varphi C(K)\) and \(C(K)/\hat\varphi C'(K)\) into \(K^\times/K^{\times\ell}\).
- These are the \(\varphi\)- and \(\hat\varphi\)-Selmer images, used here only through their ramification. At primes outside \(S=S_0\cup\{\mathfrak P\mid\mathfrak d\}\) both curves have good reduction and the residue characteristic differs from \(\ell\), so the classes have valuations \(\equiv0\bmod\ell\).
- Since \(\hat\varphi\varphi=[\ell]\), \(\dim C(K)/\ell C(K)\) is at most the sum of the two cokernel dimensions, and this bounds \(\operatorname{rank}C(K)\ge\operatorname{rank}C(k)\).
- Working over \(K\) removes any need for \([K:k]\) to be prime to \(\ell\), as the text notes.

**The fixed field.** \(\dim K(S,\ell)\le r_1(K)+r_2(K)+|S|+\dim{\rm Cl}(K)[\ell]\).
- The units modulo \(\ell\)-th powers contribute \(r_1+r_2-1+|S|+1\), the \(+1\) because \(\mu_\ell\subset K\).
- The \(S\)-class group is a quotient of \({\rm Cl}(K)\), so its \(\ell\)-rank is at most that of \({\rm Cl}(K)\).
- Every term except \(|S|\) belongs to the **fixed** field \(K\). This is exactly where "fixed" matters: in the unrestricted sextic family the kernel field \(K(\sqrt\alpha)\) moves, and its class-group term with it.
- \(|S|\le|S_0|+[K:k]\,\omega_k(\mathfrak d)\).

So \(R_\alpha\le2(r_1+r_2+|S_0|+\dim{\rm Cl}(K)[\ell])+2[K:k]\,\omega_k(\mathfrak d)=A+B\,\omega_k(\mathfrak d)\). **Correct.**

**Good reduction away from \(S_0\cup\mathfrak d\).** At \(\mathfrak p\notin S_0\) with \(\mathfrak p\nmid\mathfrak d\), the parameter is locally a unit times an \(m\)-th power. The twist becomes trivial over an unramified extension, and good reduction descends (Néron–Ogg–Shafarevich). The isogenous curve has good reduction too. **Correct.**

**Families.**

| Family | \(K\), \(\ell\) | Check |
|---|---|---|
| Quadratic twists of any \(E/k\) | \(k(E[2])\), 2 | \([-1]\) is trivial on \(E[2]\), so \(E_\alpha[2]\cong E[2]\) for every \(\alpha\). Over \(K\) every 2-torsion point gives a 2-isogeny whose dual kernel \(\varphi(E[2])\) is rational. With a \(k\)-rational 2-isogeny the dual kernel is also \(k\)-rational, so \(K=k\) (full 2-torsion, congruent curves). Correct |
| Quartic \(y^2=x^3+\alpha x\) | \(k\), 2 | The kernel \((0,0)\) is rational; the dual is \(y^2=x^3-4\alpha x\) with kernel \((0,0)\). Correct |
| Cubic \(y^2=x^3+b_0\alpha^2\) | \(k(\mu_3,\sqrt{b_0})\), 3 | The kernel of \(1-\omega\) is \((0,\pm\alpha\sqrt{b_0})\in K\), and the dual is associate. The floor transfers through \(\tau_6([b_0\alpha^2])\ge2\tau_3([\alpha])-h(b_0)\). For \(b_0=16\) over \(\mathbf Q\), \(K=\mathbf Q(\omega)\), \(|S_0|=2\) and \({\rm Cl}=1\) give \(A=6\), \(B=4\), Programme B's \(6+4\omega(m)\). Correct |
| Unrestricted sextic \(y^2=x^3+\alpha\) | none | At \(\ell=2\), a valuation-one prime unramified in \(K\) makes \(X^3+\alpha\) Eisenstein, so it has no root in \(K\). At odd \(\ell\), a quadratic subtwist by a character disjoint from \(K(E[\ell])\) lets \(-1\) act on its \(\ell\)-torsion with no fixed vector. Correct, and correctly limited to this hypothesis |

**Class floor over \(k\).** For a representative \(\alpha\) of minimal height, \(\mathfrak d\mid\mathfrak a\mathfrak b^{m-1}\) and \(N\mathfrak a,N\mathfrak b\le e^{dh(\alpha)}\). So \(x\le md\,\tau_m\), and \(M\ge c_1x/(md)-c_2\). **Correct.** Theorem 5c keeps the floor \(a\) involving \(\mu_0\). The \(x_0\)-split used in the proof of (9a) would remove it; see (d2).

**Count (15).** Each factor checks:
- \(u_m\), the number of classes per reduced ideal, is the kernel of the valuation-remainder map: units mod \(m\)-th powers times \({\rm Cl}(k)[m]\). For \(k=\mathbf Q\), \(u_2=2\) (the signs).
- Ideals of norm \(\le Y\) number at most \(Y(1+\log Y)^{d-1}\) (comparison with \(\zeta(s)^d\)).
- \(\omega_k(\mathfrak d)\le d(P+x/\log P)\).
- Each class contributes \(N^n(1+C\sqrt{L/(1+x)})^{nR_\alpha}\) with \(C=2\sqrt{U/a}\). The part of the exponent linear in \(x\) is bounded by monotonicity of \(x\log(1+C\sqrt{L/x})\).
- The fibre multiplicity contributes \(J\).

All checked. The remark on \(\tau_2\) versus the ideal norm (ratios of primes) is correct and to the point.

## 2. The \(o(1)\): explicit, but slow

**Size.** The excess in (15) is

\[
\frac{\log(Ju_mN^n)+(d-1)\log(1+\delta L)+n(A+BdP)\log(1+C\sqrt L)}{L}+\frac{nBd\,\delta\log(1+C/\sqrt\delta)}{\log P},
\qquad P=\lfloor\sqrt L\rfloor .
\]

It is therefore \(\asymp2nBd\,\delta\log(1+C/\sqrt\delta)/\log L\): explicit, as claimed, and \(O(1/\log L)\), as stated. The text does not give its size.

**Squares instance.** For the three-pair formula of INSTANCES §3 (`c5_check.out` §6):

| \(\delta\) | \(\log E=10^3\) | \(10^6\) | \(10^9\) | \(10^{12}\) | \(10^{20}\) | \(10^{30}\) |
|---|---:|---:|---:|---:|---:|---:|
| 0.1 | 0.926 | 0.185 | 0.102 | 0.076 | 0.045 | 0.030 |
| 0.075 | 0.862 | 0.153 | 0.081 | 0.060 | 0.036 | 0.024 |
| 0.01 | 0.665 | 0.055 | 0.016 | 0.011 | 0.006 | 0.004 |

**Comparison with Programme B.** Same kind as Programme B Part III's \(Z^{e(Z)}\), \(e\approx72/\log(3\log Z)\) (5.2 at \(\log Z=10^6\)), but one to two orders of magnitude smaller here:
- \(R_n\le2(1+\omega_{\rm odd}(n))\) has small coefficients;
- only two marks are packed per class;
- the base is \(1+4\sqrt{L/(1+x)}\).

It is still comparable to \(\delta\) until \(\log E\approx10^9\). For other families of Theorem 5c it scales with \(nBd\).

**The numerical constants have no such term.** (S2a) spends the slack \(\eta-\delta=\eta/4\) through a convergent Euler product. I rechecked it:

**The pointwise inequality.** \(E^{-\eta}P_n(L)\le n^{-4/3}a^{4(1+\omega_{\rm odd}(n))}\).
- Below \(L_0=(x+2)/\delta\): the squared term is \(\le10/\delta\), and \(e^{-\eta L}\le n^{-s}\) because \(x\le\delta L\).
- Above \(L_0\): the logarithmic derivative is \(\le2(1+w)/L\le\eta\), using \(n\ge3\cdot5^{w-1}\).
- On a grid it holds with margin \(\ge1.95\) in logarithm.

**The Euler product.** \(\prod_{p\ \rm odd}(1+a^4p^{-4/3})\le\exp(\pi a^3/\sqrt2)\).
- The comparison \(f(j)\le\frac12\int_{j-2}^jf\) holds because \(f\) is decreasing.
- \(\int_0^\infty\log(1+At^{-s})\,dt=\pi A^{1/s}/\sin(\pi/s)\).
- \(\pi/(\sqrt2\log2)=3.205<13/4\) and \(3(1+2^{-4/3})\le8\).

**Constants.**
- \(\eta=1/10\): \(a=13\), exponent \(3+16+7141=7160\).
- \(\eta=1/100\): \(a=38\), exponent \(3+24+178\,334=178\,361\).

Both are exact. Evaluating the product over primes up to \(2\cdot10^6\) gives true prefactors of about \(2^{1766}\) and \(2^{31\,552}\).

**Pairs.** "Only three pairs" is right. A shared small class either involves a principal step, whose own axis pair is then used, or is shared by the two diagonals only, which matters in the eight-mark problem alone.

## 3. Smith's theorem, at the source

**The source.** A. Smith, *The distribution of \(\ell^\infty\)-Selmer groups in degree \(\ell\) twist families II*, arXiv:2207.05143v2, **Theorem 1.1**:

> Take ℓ to be a rational prime, take F to be a number field, and take A to be an abelian variety over F. For any H > 0, take X(H) to be the set of cyclic degree ℓ extensions K of F for which the absolute discriminant of K is at most H. Then there are real numbers c, C > 0 depending on A/F and ℓ so, for any m > 0 and H > C satisfying m < c·log log log H, we have Σ_{K∈X(H)} exp(m·rank(A/K)) ≤ exp(Cm²)·#X(H).

Example 3.9 derives it from his Theorem 2.6 and records \(\operatorname{rank}(A/K)=\operatorname{rank}(A/F)+\operatorname{rank}(A^\chi/F)\) for \(\ell=2\).

**Hypotheses.** None on \(A\) beyond being an abelian variety over a number field. There is no condition on the 2-torsion field, the isogenies or CM. So both the general quadratic-twist row and the congruent curve \(y^2=x^3-x\) (CM, full 2-torsion) are covered.

**Family.** \(X(H)\) contains every quadratic extension, so all signs are included.
- The map \([\alpha]\mapsto k(\sqrt\alpha)\) is injective on nontrivial classes.
- \({\rm disc}(L_\alpha/k)\mid(4)\mathfrak d_2(\alpha)\), so \(|\Delta_{L_\alpha}|\le|\Delta_k|^2N(4)\,N\mathfrak d_2\).
- \(R_\alpha\le\operatorname{rank}E(L_\alpha)\).
- \(\#X(H)=O_k(H)\) through the linear ideal count.

**Range.** For fixed \(b\), Smith's inequality holds once \(H>\max(C,\exp\exp\exp(b/c))\). The bounded range is a finite sum absorbed into the constant. So \(\sum_{N\mathfrak d_2\le Y}e^{bR_\alpha}\ll_{E,k,b}Y\) is correct, with an unspecified constant.

**Uses.**
- The averaged endpoint \(O_{E,k,\delta}(T^\delta)\): the range \(N\mathfrak d\le T^{\delta/2}\) by (15); the range \((T^{\delta/2},T^\delta]\) with \(b=n\log(1+C\sqrt{2/\delta})\).
- The squares \(O_\delta(E^\delta)\).
- The all-height \(O(Y)\) per class under the Ueno hypothesis, with the huge but fixed \(b\) coming from (M1).

All three are correct. The text calls the constant "uncomputed" or "unspecified", which is accurate.

## 4. Squares instance: boxes, threshold, sieve

**Boxes.** \(B^\square_r(\delta)=\lceil(2\gamma_r/\delta)^{r/2}\rceil-1\) is the largest integer below \((2\gamma_r/\delta)^{r/2}\). The script's `hermite_bound(…, strict=True)` computes exactly that. All 24 table entries are confirmed, and so are the earlier-cutoff values 46 and 461.

**Block size.** "Eight marks need at most six (block rank)" is correct: if all four steps shared a class, \(S/D\pm1\) and \(S/D\) would be three squares in progression with difference 1, i.e. a nontorsion point on \(E_1\), contradicting Fermat. Blocks therefore have \(\le7\) marks.

**Threshold.** Box \(\le74\) iff \(2\gamma_2/\delta\le75\) iff \(\delta\ge4/(75\sqrt3)=0.0307920\). Numerically the box is 75 at \(\delta=0.030792\) and 74 at \(0.030793\). "Principal class" means the squarefree parts of the two principal steps.

**Deduction.** If both principal classes are \(\ge e^{\delta_*}\) and both axes have rank two, each axis triple has a primitive relation of norm \(\le74\), and the norm-74 certificate excludes the pair. This is correct, **conditional on the certificate**, which the text says.

**Status of the sieve.** The INSTANCES wording "audit … in progress" was accurate when written. The sieve's review (`reviews/squares-effective/REVIEW.md`, untracked) now reports the 40 and 74 theorems correct, with an independent checker.

**Relation to the coupled Gram argument.** `reviews/squares-22/REVIEW.md` (untracked) referees:
- links (a)–(f): every \((2,2)\) board has both relation norms \(\le23\), at every height and with no class condition;
- the conclusion "no magic square of nine distinct positive squares has both axes of rank two", by two proofs, one of them **sieve-free** (PART3 §1: depths \(>\tfrac25\log e\), coefficients \(\le2\)).

Once those are accepted:
- the class-cutoff deduction, "one principal class \(<e^{0.0308}\)", adds nothing;
- the count \(E^{\delta_*+o(1)}\) and the \(o(E^{\delta_*})\) refinement bound an empty set.

Their only residual value is as a cross-check with different inputs: Voutier–Yabuta and the duplication bound in place of the Gram formula. Even then they still need the sieve.

## 5. Novelty wording (flags only)

- THEOREM.md: "No priority claim is made for the specialization method, the two surfaces or the rank estimates", and §7: "No novelty is claimed for the descent, packing, or rank moments". Clear.
- THEOREM.md §7, "Precedents for Theorem 5c": "the order of our one-class estimate in (15) is therefore classical in the applicable torsion cases", citing Bombieri–Zannier, Naccarato and M. Dujella. The two arXiv citations were checked against their abstracts: Naccarato is the sole author; Marta Dujella is the sole author, so "her conventions" is right. The next sentence, "The present proof uses the fixed twist-class floor, accounts for the multiplicity of the reduced ideals, and passes to dependent marked tuples on the base…", describes differences and **could be read as an implicit novelty claim** for the family/base version. The commissioned audit should check that point.
- INSTANCES.md: the heading "Small-class count (**new** deduction …)" and §1's "These sharpenings are proved here" are provenance labels inside the project, but "new" may read as a literature claim. "Deduction here" would be neutral.
- No sentence in either file claims that a result is new to the literature.

## Per-claim table

| Claim | Verdict | Level |
|---|---|---|
| Theorem 5c rank bound \(R\le A+B\omega_k(\mathfrak d)\) | Correct | Refereed (written proof, standard descent) |
| Families table, including the sextic non-example | Correct | Refereed |
| Count (15), exponent \(\delta+o(1)\) with explicit \(O(1/\log L)\) excess | Correct; excess practically large at moderate heights | Refereed |
| Averaged endpoint \(O_\delta(T^\delta)\) for quadratic twists | Correct; constant unspecified | Refereed; Smith II Thm 1.1 (published, checked at the source) |
| Squares (S2) and the three-pair reduction | Correct | Refereed |
| (S2a): \(2^{7160}E^{1/10}\), \(2^{178\,361}E^{1/100}\) for all \(E\ge2\) | Correct, conservative | Refereed; exact recomputation |
| Strict box table; 30, 307, 23, 230; block size \(\le7\) | Correct | Refereed; exact recomputation |
| \(\delta_*=4/(75\sqrt3)\) and the norm-74 deduction | Correct arithmetic | Conditional on the norm-74 certificate (now reported correct by its referee); superseded by the refereed two-axis exclusion |

## Classified findings

**(a) Clear defects.** None.

**(b) Fixable gaps.** None.

**(c) Weak concerns.**

1. **The \(o(1)\) in (15) and in INSTANCES §1 ("with an explicit error") is explicit but large until very large heights.** For the squares instance it is about 0.19 at \(\log E=10^6\) and still about 0.08 at \(10^{12}\); for other families it scales with \(nBd\). A sentence giving its size, or pointing to the Euler-product method of (S2a) as the numerical form, would prevent "\(T^{\delta+o(1)}\)" being read as a practical bound.
2. **The squares paragraph "Simultaneous rank-two sieve" now counts an empty sector.** The coupled Gram argument (refereed, untracked report) excludes both axes of rank two at all heights, including by a sieve-free proof. The paragraph should say so first and present the class-cutoff route as a superseded cross-check. Its description of the sieve audit as "in progress" should be updated: the sieve review now reports the 40 and 74 theorems correct.

**(d) Optional remarks.**

1. **"New deduction".** Reword to "deduction here"; see §5.
2. **The floor \(a\) in Theorem 5c.** It could use the \(x_0\)-split of the (9a) proof, as \(a=c_1/4\) above \(x_0\), so that \(\mu_0\) appears only in a prefactor.
3. **Euler-product method.** The (S2a) method applies to any Theorem 5c family over \(\mathbf Q\) with \(R\le A+B\omega\). It gives \(T^\eta\) with an explicit prefactor for each \(\eta>\delta\), which is a cleaner numerical form than \(T^{\delta+o(1)}\).

## Statements safe for the README

Each statement is a written proof, refereed here, unless marked otherwise.

> **Theorem 5c (fixed descent fields).** If all twists in the family have an \(\ell\)-isogeny whose kernel and dual kernel are rational over one fixed field \(K\ni\mu_\ell\), then \(\operatorname{rank}\le A+B\,\omega_k(\mathfrak d)\), with \(A=2(r_1(K)+r_2(K)+|S_0|+\dim{\rm Cl}(K)[\ell])\) and \(B=2[K:k]\). Here \(\mathfrak d\) is the reduced ideal of the twist class. This covers quadratic twists of any elliptic curve (\(K=k(E[2])\)), quartic twists, and cubic twists \(y^2=x^3+b_0\alpha^2\). It does not cover the unrestricted sextic family. Consequently, base points of height \(\le T\) with reduced class norm \(\le T^\delta\) number at most \(T^{\delta+o(1)}\), with an explicit error of order \(1/\log\log T\). The error is numerically large at moderate heights, about \(0.19\) in the exponent at \(\log T=10^6\) for the squares instance. For quadratic twists the count is \(O_\delta(T^\delta)\) by Smith's exponential rank moments (Part II, Theorem 1.1, any abelian variety over any number field), with an uncomputed constant.

> **Squares of squares, numerical.** Primitive positive dependent boards in the oriented chamber outside the explicit unions number at most \(2^{7160}E^{1/10}\) (class cutoff \(3/40\), rank-two box 30) and \(2^{178\,361}E^{1/100}\) (cutoff \(3/400\), box 307), for every central-root cutoff \(E\ge2\). The same holds for all boards with a shared class below the cutoff.

> **Both axes of rank two** (*conditional on the norm-74 sieve certificate, reported correct by its referee*). In a magic square of squares with both axes of rank two, at least one principal step class is below \(e^{4/(75\sqrt3)}\approx e^{0.0308}\). This is superseded by the refereed exclusion of the whole \((2,2)\) sector (coupled Gram argument, including a sieve-free proof).

## What I did not check

- The proofs of Smith's theorem, Bhargava–Elkies–Shnidman, Bombieri–Zannier, Naccarato, Dujella, Helfgott–Venkatesh and Heath-Brown. For Naccarato and Dujella I checked only the abstracts; for the others, nothing beyond the citation.
- The norm-74 certificate and the coupled Gram argument. I relied on their two referee reports, both untracked at the time of this review.
- The squares-instance geometry paragraphs (cover \(W\), degrees, thin set), which are unchanged since the previous review.
- The literature question whether (15) for marked sections on a base is new. That is left to the commissioned audit.

## Files and reproduction

| File | Content |
|---|---|
| `c5_check.py`, `c5_check.out` | (S2a) constants and its three elementary comparisons; the pointwise inequality on a grid; actual Euler-product size; all 24 strict boxes; \(\delta_*\); size of the \(o(1)\); Theorem 5c constants for two families |
| `c5_instances_replay.out` | Output of `instances.py` at commit `5640572` |

From this folder, then from the repository root:

~~~sh
nice -n 19 python3 -B c5_check.py > c5_check.out
git show 5640572:general/theorem/instances.py | nice -n 19 python3 -B - > reviews/general-theorem/c5_instances_replay.out
~~~
