# Referee report: Programme B, Part II

Reviewed, as committed in `5dd7c13` (SHA-256 prefixes): [`barrier/programme-b/PART2.md`](../../barrier/programme-b/PART2.md) `afba630cf4a0`, `HermiteBasis.lean` `240abeb2da5a`, `sectors.py` `8d7cd9506710`, `sector_samples.csv` `34d1d646dd02`, and the repaired [`REPORT.md`](../../barrier/programme-b/REPORT.md) `a5d7a2d4482b`. Background read: the Part I referee report ([`REVIEW.md`](REVIEW.md)), `classical/gram-spec/SPEC.md`, `reviews/gramrank2/REVIEW.md`, `exotic/rarity/REPORT.md` with its referee report, and the earlier attack's Gram referee report (§1 and "Safe inequalities"), which is the primary source of the local correction bounds.

## Verdict

**No clear mathematical defect found.** I checked the main theorem of §2 line by line and recomputed every numerical constant in §§1–4 and 6. All of them hold, mostly with room to spare. The theorem is correct as stated: for nine positive rational cubes with \(D\ne0\) and marked rank \(1\le r\le6\), \(S\le T\) implies \(h/\mu<2000\), and \(\rho\ge0.9\log H\) alone implies it too. The constant depends, as in Part I, on the Prior uniform floor \(0.074\).

Other results:

- Pasten's Theorem 1.1 exists and is quoted exactly. I checked it at the source, arXiv:2608.23559v2. The deduction from it is correct.
- `HermiteBasis.lean` compiles with only the standard axioms.
- `sectors.py` replays to a byte-identical table.
- The §5 families check by exact computation.
- §6 says exactly what is established. **"Exceptional sectors occur only for degenerate squares" is not a theorem.** For nine distinct entries, membership in either sector is open, and PART2 and the README both say so.

Eight wording repairs are listed under (b). None changes a statement.

| Claim | Verdict | Evidence after this review |
|---|---|---|
| §2 short-representative lemma (3), \(c_r<61\) | Correct | Refereed; constants recomputed (\(c_6=60.044\)) |
| §2 real circle estimate, constants \(1/2\) and \(4\) | Correct | Refereed; numerical quadrature gives \(\delta e^{e_\infty}\in[0.947,2.104]\) (plus) and \([1.000,1.215]\) (minus) |
| §2 inequality (4), total correction \(-0.522\) | Correct, citation to be sharpened | Refereed: \(\Xi_2\ge0\) and \(\Xi_3\ge-\frac14\log3\) re-derived independently; \(\Xi_\infty\ge-B_+/3\) checked from the monotone branches. The three bounds are pointwise in \(t\) over every rational point. Total \(-0.521587\) (\(D>0\)), \(-0.505702\) (\(D<0\)). Sanity check on 2,710 non-mark points: minimum \(-0.5052\) |
| §2 extreme real sector, \(b_\infty\ge\frac7{27}\rho-1.04\), \(q<2000\) | Correct | Refereed; \(\mathrm{RHS}(2000)=1782.46\), slope \(173.75/q<1\) |
| §2 complementary range, \(q<617\); formula (5) | Correct | Refereed (\(616.15\)) |
| §2 asymptotic \(5/6\) threshold (\(q<3000\)); \(S/\log H\ge1/6-o(1)\) | Correct | Refereed (\(\mathrm{RHS}(3000)=2509.6\)) |
| §2 shape test (\(q<4000\)) | Correct | Refereed (\(\mathrm{RHS}(4000)=3432.2\)) |
| Coefficient bounds 8,000,000 / 505,964,425 / 36,950,417,228 | Correct; "Part I now bounds" is inaccurate wording, see (b1) | Exact integer arithmetic |
| §1 Heron factorization, elementary bounds, \(G_aG_bG_c\mid D\) | Correct | Refereed; exhaustive check on all primitive positive triples with \(H<120\) |
| §1 orthogonal \(3\times3\) example | Correct | Exact |
| §1 Pasten citation and deduction | Correct | Source checked: Theorem 1.1 verbatim; the deduction is Pasten's own Theorem 1.2. The source is a preprint |
| §3 (6), tripling formula | Correct | Refereed; tripling formula verified exactly on 200 random points |
| §3 (7) and its Eisenstein version | Correct | Refereed (self-contained index argument) |
| §3 matched-sum table, mixed-prime bound \(M\le18\log(2058q^3)\), (8) | Correct | Refereed; conditional on gramrank2 Theorems 2 and 3 (Prior, refereed here in `reviews/gramrank2/`) |
| §4 counting (intrinsic subfamilies, \(O(Z)\) for \(q\ge118{,}800\)) | Correct | Refereed; \(\beta(1/1650)=0.99504\), \(\beta(1/4000)=0.43435\). Inputs: rarity S4 (refereed here) |
| §4 whole raw sectors | Correct with one label repair (b6) | Rank \(\le2\): Prior finiteness. Rank \(\le4\): rarity S3, conditional on two Prior surface exclusions |
| §5 box search and five-mark table | Reproduced | Byte-identical replay; numerical heights |
| §5 three-value families and template statements | Correct; one missing line (b4) | Exact: real family for every \(2\le m\le60\); finite family for all 207 primes \(p\equiv1\bmod3\) below 3000; 284 approximants of \((1,1,25)\) |
| §6 necessary-and-sufficient estimate, open status | Correct; see concern (c1) | Refereed (\(S\le3h+2.0957\)) |
| `HermiteBasis.lean` | Compiles; no `sorry`; standard axioms | Lean, modulo the two hypotheses named in §7 below |
| Part I repairs | Made | See §8 |

## 1. Section 2: the main theorem

**Short-representative lemma (3).** Let the pivots \(v_1,\dots,v_r\) be marks of maximal volume. Then:

- **Pivot coordinates of the shortest vector.** Write the shortest vector as \(z=\sum y_iv_i\). Cramer gives \(|y_i|=\mathrm{vol}(\dots,z,\dots)/(\Delta\,\mathrm{covol})\). Hadamard bounds the numerator by \(\sqrt\mu\,h^{(r-1)/2}\), and Hermite gives \(\mathrm{covol}\ge(\mu/\gamma_r)^{r/2}\). Together, \(|y_i|\le\gamma_r^{r/2}q^{(r-1)/2}/\Delta\).
- **The path argument.** The nonpivots generate \(\Lambda/\langle v_I\rangle\), which has order \(\Delta\). A shortest Cayley-graph path to the coset of \(z\) has at most \(\Delta-1\) letters.
- **Pivot coordinates of the letters.** Each letter has all pivot coordinates in \([-1,1]\), because Cramer's numerators are at most \(\Delta\) for a maximal minor.
- **The integral remainder.** After the letters are subtracted, the remainder is an integral pivot combination. Its coordinates are at most \(|y_i|+t\) in absolute value.
- **The bound.** In total \(\|w\|_1\le\sum|y_i|+(r+1)t\le r\gamma_r^{r/2}q^{(r-1)/2}+(r+1)\gamma_r^{r/2}q^{r/2}\le(2r+1)\gamma_r^{r/2}q^{r/2}\), using \(\Delta\ge1\), \(t\le\Delta-1\), \(\Delta\le(\gamma_rq)^{r/2}\) and \(q\ge1\). The last holds because a nontorsion mark has height at least \(\mu\).

The word evaluates in \(\Gamma\) to a point whose class modulo torsion is \(z\), so its height is \(\mu\). Correct. With \(\gamma_r^r=1,4/3,2,4,8,64/3\), the values of \(c_r\) are \(3, 5.77, 9.90, 18, 31.11, 60.04\).

**Real circle.** Both normalized curves \(Y^2=X^3\pm1\) have connected real locus. The normalized invariant differential is a constant multiple of \(dx/2y\), so \(\delta\) is the quotient metric on \(\mathbb R/\omega\mathbb Z\). This gives the triangle inequality \(\delta(\sum w_iP_i)\le\sum|w_i|\delta(P_i)\). I checked each estimate:

- For \(X\ge2\), the comparison with \(u^{-3/2}/(2\sqrt{1\pm1/8})\) gives a factor in \([0.943,1.069]\).
- The interval bounds \(1,\frac12,1\) on the plus curve are correct, since \(u^3\ge u\) on \([-1,0]\).
- On the minus curve, \(u^3-1\ge3(u-1)\) gives a half-period of at most \(0.577+0.756\).

The half-periods are \(2.1033\) (plus) and \(1.2143\) (minus), both \(\le5/2\). So (4)'s first step, \(e_\infty(Q)\ge b_\infty-\log(8c_rq^{r/2})\), is correct.

**The correction \(-0.522\).** This is the item the brief singled out. The decomposition \(\hat h(Q)=\frac16h(t(Q))+\Xi_2(t)+\Xi_3(t)+\Xi_\infty(t)\) holds for **every** rational point with \(t=x^3/(16D)\), not only for marks:

- telescope the duplication map \(F(U,W)=(U(U-8W)^3,64W(U+W)^3)\);
- \(\Psi_p=0\) for \(p\ge5\), because the resultant of the two forms is a product of powers of 2 and 3;
- \(\frac16h(t)=\sum_pe_p+e_\infty\) by the product formula.

Each \(\Xi_v\) is a function of \(t\) alone. I re-derived the lower bounds as functions on \(\mathbb P^1(\mathbb Q_v)\):

- **At 2.** For primitive \((U,W)\), \(\|F\|_2\le1\) and \(\|F\|_2\ge2^{-6}\), so \(\Psi_2\in[0,\log2]\) and \(\Xi_2\ge0\).
- **At 3.** \(\Psi_3=0\) unless \(t\) is a unit \(\equiv-1\). Then \(\Psi_3=-\frac12\min(v_3(t+1),2)\log3\), and the orbit leaves the class after at most one deep step. Hence \(\Xi_3\ge-\frac14\log3\), attained at \(v_3(t+1)\ge3\). The sampled minimum is exactly \(-1/4\).
- **At infinity.** For \(t\ge-1\), \(\Psi_\infty\) is the maximum of a decreasing and an increasing branch. They cross between 88 and 89, and \(f_2(88)=\frac12\log\frac{10}{11}-\log2=-B_+\) exactly. Hence \(\Xi_\infty\ge-B_+/3\). For \(t\le-1\), \(\Psi_\infty\ge-\log2\). This is the earlier Gram referee's §1; I checked it.

The total is \(\ge-0.521587\) for \(D>0\) and \(\ge-0.505702\) for \(D<0\). It covers every depth, including the retained real one: the real depth \(e_\infty\) is kept and only \(\Xi_\infty\) is bounded. **Inequality (4) is therefore correct.** The finite part uses Part I's \(e_p(Q)\ge(v_p(g)+v_p(16d)/6)\log p\) for nontorsion words (refereed). The cited link (SPEC.md) states the bound only as a per-cell diagonal interval, so the citation should be sharpened; see (b2).

**Extreme real sector.** I checked each step:

- **Maximal depth.** With \(a\ge b\ge c>0\), \(e_{\max}\) belongs to the mark with \(x=4ab\).
- **Small discriminant.** \(e_{\max}>\frac12\log H'+\frac16\log4\) gives \(|D_T|<(ab)^3/H'^3\le H'^3\).
- **Size of \(c\).** The §1 bound then forces \(c^3>H'/16\). If \(a=b\) then \(|D|\ge3H'^3\); otherwise \(a^3-b^3\ge H'^2\) and \(D\ge\frac{161}{256}H'^4\).
- **Spread.** The spread is \(\le\frac12\log(a/c)\), also after clipping.
- **Chosen line.** \(B_{\max}\ge H^6/2\) (corrected SPEC §3, refereed) gives \(e_{\max}\ge\rho-\frac16\log2\).
- **First application.** It needs \(0.4\log H>\frac16\log8\).
- **Second application.** Three transversals of opposite parity each meet the chosen line in exactly one cell. An even and an odd permutation agree in exactly one place, and the three odd ones are disjoint. Each has size \(H'\le H\), so the second application is legitimate.
- **Common depth.** Cell depths do not depend on the line, because \(t\) is model-invariant and the line marks are the cell points (earlier Gram referee, §5).
- **Constants.** \((\log2+2\log16)/6=1.03972\) and \(1-\frac23\cdot\frac{10}9=\frac7{27}\).
- **Fixed point.** \(q\le(30/7)[1+X/0.074]+0.635/0.074\), with \(X=\log488+0.522+1.04+3\log q\). At \(q=2000\) the right-hand side is \(1782.46\), and its derivative \(173.75/q\) is below one. So \(q<2000\).
- **Small heights.** If \(\log H<20\), then \(q<278.85\).

Correct.

**Complementary range.** \(\rho<0.9\log H\) and \(\log H=L/6+F+S+\rho\) give \(\log H<10(L/6+F+S)\). With \(S\le T\le6\mu+1.59\), \(L/6<6\mu+1.59\) and \(F\le\mu+0.354\):

\[q<130+35.975/0.074=616.15.\]

Formula (5) matches the direct derivation for every \(A\). The bound \(\rho\ge0.9\log H\) uses no condition on \(S\). The rank restriction \(r\le6\) enters only through (4). Both readings of the theorem are correct.

**The \(5/6\) threshold.** Each step checks:

- \(1>\frac16\log128=0.8087\);
- \(b_\infty\ge\frac16\log H-0.0397\);
- \(h\le6b_\infty+0.875\);
- the right-hand side at \(3000\) is \(2509.6\), with slope \(243/q<1\).

If \(q\to\infty\) then \(\log H\to\infty\), since \(q\le(\log H+0.635)/0.074\). Also \(F+L/6\le7\mu+1.944=o(\log H)\). Hence \(S\ge\frac16\log H-o(\log H)\). Correct.

**Shape test.**

- \(x=4u\) on the common model, and \(t\propto u^3\), so the comparison with the largest marked \(x\) is exact; for \(\rho>1\) it needs no clipping.
- \(u_{\max}/u_{\min}\le(Z/z_{\min})^4\).
- In Part I's sector (ii), \(\log H<4\rho\).
- The right-hand side at \(4000\) is \(3432.2\).

Correct. The statement is restricted to Part I's disjoint real sector, as written.

**Coefficient bounds.** \(\lfloor(\gamma_r\cdot2000)^{r/2}\rfloor=8{,}000{,}000\), \(505{,}964{,}425\), \(36{,}950{,}417{,}228\) in exact arithmetic. They depend on:

- the strict bound \(q<2000\), so the rank-4 value 8,000,000 is never attained;
- Part I's lattice lemma (refereed);
- the exact Hermite constants \(\gamma_4^4=4\), \(\gamma_5^5=8\), \(\gamma_6^6=64/3\).

Through \(q<2000\) they inherit every input of §2:

- \(h\le\log H+0.635\) (refereed);
- Voutier–Yabuta (published, checked at the source in Part I);
- the local \(\Xi\) bounds (Prior; pointwise forms re-derived here);
- \(B_{\max}\ge H^6/2\) (refereed);
- the uniform floor \(0.074\) (Prior, refereed only in the earlier attack).

They bound a basis of the saturated lattice of relations **modulo torsion**. Exact relations need a factor 6 (Part I).

## 2. Section 1

- **Heron factorization.** \(D=(A-B-C)(A+B+C)(A-B+C)(A+B-C)\) with \(A=a^{3/2}\), etc. It is correct. \(1-u+v\ge|1-u-v|\) holds because \(u\le1\), and it gives the relative-error statements.
- **Orthogonal example.** Rows and columns are orthogonal of length 63. The nine squares are distinct and every line sums to \(63^2\). For each pair of rows the Heron product of the geometric means vanishes. Off \(D=0\): the function \(D\circ(\text{real cube root})\) is analytic on the convex, hence connected, positive semi-magic cone, and equals \(-3\) at the constant board. So its zero set has empty interior.
- **Gap bound.** \(|D|\ge2n-1\) follows from the gap between consecutive squares, on both sides.
- **Divisor.** \(G_c\mid D\) follows from the expansion. Pairwise coprimality follows from primitivity. Hence \(\rho\le\log H-\frac16\log(G_aG_bG_c)\).
- **Second bound.** It holds, with the constant \(161/256\). All four statements hold exhaustively on every primitive positive triple with \(H<120\) (script).
- **Pasten.** arXiv:2608.23559 is H. Pasten, *Power-saving bounds for Thue–Mahler and Mordell equations* (v1 24 Aug 2026, v2 6 Sep 2026, preprint). Its Theorem 1.1 reads: "Let \(k\) be a non-zero integer. The solutions of \(y^2=x^3+k\) in \(\mathbb Z\) satisfy \(\log\max\{|x|,|y|\}\ll|k|^{1/2}(\log(2|k|))^4\) where the implicit constant is effective and absolute." This is exactly as quoted.
- **The point used.** It is \((4ab,4(c^3-a^3-b^3))\) on \(y^2=x^3+16D\). I checked this from the symmetry of \(D\). Then \(x\ge4H\), and the split at \(|D|=\log^2(2H)\) gives \(|D|\gg\log^2H/(\log\log H)^8\), hence the displayed bound on \(\rho\). Pasten's own Theorem 1.2 states the same gap, \(|x^3-y^2|\gg(\log X)^2/(\log\log X)^8\), and could be cited directly. This bound does not enter the main theorem.

## 3. Sections 3 and 4

**(6) and tripling.**

- **(6).** \([m]Q\) is a nontorsion word in the marks \([m]P_i\), so Part I's floor gives \(m^2\mu\ge K_m-0.354\). For \(D<0\) the sharper \(-\frac13\log2\) also holds.
- **Tripling formula.** \(t(3P)=(t^3-96t^2+48t+64)^3/(729t^2(t+4)^6)\) holds exactly on 200 random rational points.
- **Depths at \(p\ge5\).** \(N(-4)=-12^3\) is a unit there. This gives the new depths \(v_p(t)/3\) and \(v_p(t+4)\).

**(7).** The argument is self-contained and correct:

- \([6]\) kills torsion (Part I) and preserves positive formal depth at \(p\ge5\);
- \(E_i/E_J\) is cyclic of order \(p^{J-i}\) for unramified \(p\ge5\), and a point of exact depth \(i\) generates it;
- the order of the shallow point divides the exponent, hence the order, of \(6\Gamma/\langle6W_j\rangle\);
- distinct primes give coprime factors;
- Hadamard and Hermite bound the index by \((\gamma_rb^2q)^{r/2}\).

In the Eisenstein version the index is \(|\det|^2\) over \(\mathbb Z[\omega]\), with one embedding at split primes, giving \((\gamma_rb^2q)^r\). It is correct. For inert primes the quotient is not cyclic, but the order statement used is still true.

**Matched-sum table.** I recounted each support:

- one cell: 2 sums;
- two cells on one axis: 4;
- a whole axis: 6, forming the cycle \(K_{3,3}\) minus a matching;
- a transversal: 3, from the opposite parity;
- a corner with its block: 4, forming a 4-cycle on \((0,1),(0,2),(1,0),(2,0)\).

The forest and cycle ranks are as stated. The membership \(P_a+[\zeta]P_b\in E_{3x}\) is gramrank2 Theorem 2 / prior §2.4, refereed here in `reviews/gramrank2/`.

**Mixed primes.** Part I's lemma applied to a packet gives a nonzero exact relation:

- rank 2: \(6\gamma_2q'=6.93q'\);
- rank 1: \(6\sqrt{q'}\);
- rank 0: 6.

In each case the bound is \(\le7q\), since \(q'\le q\). The three branches of Theorem 3 (Prior, refereed here with its rank-one caveat, which PART2 respects) give \(\log(14q)+\log(147q^2)=\log(2058q^3)\). Only one of the two \(\zeta=1\) branches can occur for a fixed relation. Both nonvanishing arguments, for \(n_c\) and for the Eisenstein norm, are correct. The charging of an all-polar good prime to at most two line spreads is correct. The two cases are cells off-axis, which share a transversal, and cells on one axis, which reach each other through the cell off both.

**(8) assembly.** \(q\le a_0+b_0\log q\), then \(\log q\le\sqrt q\) gives \(q\le2a_0+b_0^2\). The \(M\) increments \(180D_0\log2058/0.074\) and \(540D_0/0.074\) are right.

**Section 4.**

- **Small class in (9).** \(L<36h/q+9.54\le(72/q)\log z+O(1)\). For the second family, \(\log H\ge(12/\delta)T\ge2L/\delta\), so \(L<\delta\log z\).
- **Raw-sector bounds.** \(|d|<z^6\) and \(|d|<\sqrt3z^6\) hold, the latter using \(|D|\le3H^6\) for positive coefficients.
- **Exponents.** \(\beta(1/1650)=0.99504<0.996\) and \(\beta(1/4000)=0.43435\). The primitive count is rarity S4, refereed here and independent of the surface exclusions.
- **Main term.** Partial summation gives \(cZ+O(Z^\beta\log^{372})\). The claim "\(q\ge118{,}800\Rightarrow O(Z)\) with all multiples, any rank" is correct and unconditional, apart from the shared height inputs.
- **Whole-sector rank-\(\le4\) count.** It combines rarity S3, \(O_\delta(ZL^{12})\) for \(|d|\ge Z^\delta\) (refereed), with S4.

## 4. Section 5

`sectors.py --bound 3000` reproduces `sector_samples.csv` byte for byte, in about 5 s:

- 22 box-search shapes, all already in the archive;
- 227 shapes and 227 packet pairs;
- no full square;
- all 227 in the favourable five-mark sector;
- every extremum in the table.

The search is exhaustive for its box. Two columns give three representations of one difference \(d\). The cross gaps \(x_j^3-x_i^3=y_j^3-y_i^3\) automatically have two representations, so the lookup never misses. All hole positions are covered up to transposition.

Independent recomputation of the four-row three-value table, using my own marks on the non-minimal model and a coefficient-box minimum, gives the same \(h,\mu,q,S,\rho\) to six decimals. Exact checks (`part2_checks.gp`):

- **Real family.** \(D=4-27m^6\) and \(\gcd=1\) for \(2\le m\le60\). Every one of these lies in the disjoint real sector, so "sufficiently large \(m\)" is already true from \(m=2\) on in the checked range.
- **Finite family.** For all 207 primes \(p\equiv1\bmod3\) with \(7\le p<3000\), the cube of a prime of \(\mathbb Z[\omega]\), rotated into \(a-b\omega\) with \(a,b>0\), satisfies:
  - \(a^2+ab+b^2=p^3\), \(p\nmid ab\), \(a\ne b\);
  - \(p\mid s<p^2\), \(p\nmid g\), \(\rho<1\);
  - the board lies in the disjoint finite sector.
- **Approximants of \((1,1,25)\).** 284 of them, for primes in \([1000,200000]\): all in the finite sector, with \(|a/p^2-1/25|\le0.77\,p^{-1/2}\), consistent with the \(O(p^{3/2})\) lattice approximation.
- **Real template.** The argument that \((10464,10464,1)\) is not a limit within the disjoint real sector is correct: \(\log H<4\rho\) with bounded \(\rho\) leaves finitely many boards. The overlapping-sector version is labelled conditional on the earlier fixed-twist theorem, which is right.

## 5. Section 6

- **Sufficiency.** \(q\le\max(2000,70+10a+(20.075+10b)/0.074)\) matches the direct derivation.
- **Necessity.** On the chosen line \(K_T+\sum X_{T,i}\ge\log H-\frac12\log2\) (corrected SPEC §3). The left side is at most the sum of the three marks' full depths, so it is \(\le3h+3(0.522)\) by the same pointwise bound. With \(\rho\ge-\frac16\log3\) and \(L,F\ge0\), this gives \(S\le3h+2.0957\). So \(q\le C\) implies \(S\le3C\mu+2.10\).

The equivalence is correct for ranks \(1\le r\le6\), and necessity holds at every rank.

**What §6 says about the two sectors is accurate.** I found no over-claim:

- Occurrence is proved only on repeated-entry (three-value Latin) boards.
- Membership of a nine-distinct board in either raw test, or in their intersection, is stated to be open.
- \(C_2\) comes from Prior qualitative finiteness, with no value.
- No uniform \(C_r\) is claimed for \(r=3,\dots,6\).

The README row matches. The answer to the external observer's question: **"exceptional sectors occur only for degenerate squares" is NOT a theorem.** For nine distinct entries it is open, and PART2 says exactly this. One clarification is worth adding; see (c2).

The scalene-diagonal argument for physical rank one needs the order in which cell roots increase along both axes. Then \(c_{01}c_{10}<c_{02}c_{20}<c_{12}c_{21}\) strictly. With roots increasing along rows and *columns*, rather than in \(P_i\) and \(Q_j\), the statement is right. See (d2).

## 6. Findings

**(a) Clear defects.** None.

**(b) Wording repairs** (no statement changes):

1. *§2, coefficient paragraph.* "Part I now bounds saturated basis coefficients by 8,000,000, …": `REPORT.md` contains no such numbers. Write instead: "Part I's lattice lemma with \(q<2000\) gives …". Also state the dependence: strict \(q<2000\); \(\gamma_4^4=4\), \(\gamma_5^5=8\), \(\gamma_6^6=64/3\); relations modulo torsion, times 6 for exact relations.
2. *§2, the correction \(-0.522\).* The link goes to SPEC.md, which states only the per-cell diagonal interval. State the three pointwise bounds:
   - \(\Xi_2\ge0\);
   - \(\Xi_3\ge-\frac14\log3\);
   - \(\Xi_\infty\ge-\frac13(\log2+\frac12\log\frac{11}{10})\) for \(D>0\), and \(\ge-\frac13\log2\) for \(D<0\).

   Cite their source: the earlier attack's Gram referee, §1, Prior. This review now checks them; cite it as well.
3. *Notation paragraph.* "We use the refereed inequalities …, \(\mu>.074\)": the floor is **Prior** (refereed only in the earlier attack). The next sentence already notes the dependence; the label should match.
4. *§5, finite family.* "\(p\nmid ab\)" is imposed but not derived for the construction. Add one line: if \(p\mid a\), then \(p\mid b\) and \(\bar\pi\mid\pi^3\), which is impossible because \(p\) splits.
5. *README row for Part II.* The Lean statement uses **two** hypotheses: Hermite's inequality, in the form of a covolume lower bound, and the maximal-pivot (Cramer) inequalities. The README names only the first. See §7.
6. *§4.* "The rank-four estimate depends on the earlier physical surface exclusion": per the rarity referee, ranks 3–4 rest on **two** Prior surface exclusions.
7. *§5 text.* "maximum measured \(q\) is 1.445799": the data give \(1.4457985\), and the table correctly prints 1.445798.
8. *Part I `REPORT.md`, "Evidence" paragraph.* It still says "pending independent review" for the integral-basis strengthening and the assembly. That is stale since the Part I referee report. The Part I referee did not request this, so it is optional.

**(c) Weak concerns.**

1. *§6, equivalence.* The "necessary and sufficient missing estimate" is, because \(S\le3h+2.10\) always holds, a reformulation of the uniform ratio bound, not a reduction to an easier statement. Its value is the localisation: it only needs proving where \(S>T\), \(\rho<0.9\log H\) and the other tests fail. The text does not claim more, but readers should not take it as progress on the bound itself.
2. *§6 and README, open status.* "No nine-distinct example is known in either sector" is true. It carries no evidential weight, however: no semi-magic square of nine distinct positive rational cubes is known at all. Suggested addition: "(no such square is known at all; the cube problem is open)".
3. *All numerical constants of §2–§4.* As in Part I, they rest on the Prior uniform floor \(0.074\). For example, \(616=130+35.975/0.074\), and \(1/0.074\) dominates every fixed point.
4. *§3.* The pattern tests are conditional on rank tests for the given board. The mixed-prime bound rests on gramrank2 Theorems 2–3, which are Prior with a referee here. PART2 labels §3 "proved here", with the conditional status in the text. The README does not list §3, which is appropriate.

**(d) Optional remarks.**

1. Pasten's Theorem 1.2 is precisely the §1 deduction and could be cited instead of re-deriving it.
2. §6, physical rank one: say "order rows and columns so that the cell roots increase along both", rather than "increasing additive row and column order".
3. §1: the sentence "A universal factorization by ordinary differences … does not follow from the collapse of two dual intersection points" asserts nothing checkable. Delete it or make it precise.
4. The real family is in the disjoint real sector for every checked \(m\ge2\), not only for large \(m\).

## 7. `HermiteBasis.lean`

`nice -n 19 lake env lean -j1 barrier/programme-b/HermiteBasis.lean` exits 0 in 52 s, with no warnings. The file contains no `sorry`, `admit`, `axiom` or `native_decide`. All three theorems depend only on `propext`, `Classical.choice`, `Quot.sound`.

What the statements prove:

- **`finiteKernelBasis`** (no hypotheses). For any \(f:\mathrm{Fin}\,n\to G\) into a finite abelian group there are \(n\) \(\mathbb Z\)-independent integer vectors. They lie in the kernel of the word map and span it: every kernel element is an integer combination. Each has \(\ell^1\) norm at most \(|G|\). This is fully formal.
- **`boundedRelationBasis`.** Hypotheses: an integer \(r\times r\) matrix \(A\) with \(\det A\ne0\); integer columns \(V\); and **`hmax`**, that \(|\mathrm{cramer}(A)(V_j)_i|\le|\det A|\) for all \(i,j\). Conclusion: a \(\mathbb Z\)-basis of \(\{(x,z):Ax+Vz=0\}\) with every coordinate at most \(|\det A|\). Uses \(|\mathbb Z^r/A\mathbb Z^r|=|\det A|\) (Mathlib).
- **`geometricRelationBasis`.** Additional hypotheses:
  - a basis \(b\) of an \(r\)-dimensional inner-product space;
  - pivots `piv` with integer coordinate matrix \(A\) in \(b\);
  - column norms \(\le\) `radius`;
  - **`hermite`**: \((\text{shortest}/g)^r\le|\mathrm{vol}(b)|\).

  Conclusion: the same basis, with every coordinate at most \(\mathrm{radius}^r/(\text{shortest}/g)^r=(\gamma_rh/\mu)^{r/2}\).

What is **not** in Lean:

- **The pivot choice.** That a maximal-volume choice satisfies `hmax`. True, but assumed.
- **The meaning of `shortest`.** The theorem never links it to the actual lattice minimum; the whole Hermite content sits in the hypothesis `hermite`, which is the covolume bound itself.
- **Numbers.** The values of \(\gamma_r\), the numbers 8,000,000 etc., and \(q<2000\).
- **Heights.** Torsion, and every height interpretation.
- **Everything in §2–§6.**

PART2's paragraph describes this accurately ("from the explicit Hermite inequality and maximal-pivot replacement inequalities"). The README row names only the Hermite hypothesis; see (b5). The file is standalone and not imported by the library.

## 8. Part I repairs

`git log -p -- barrier/programme-b/REPORT.md` shows one commit after the review (`5dd7c13`) with exactly two edits:

- **(b1) quasi-finiteness.** Done: §6 now says the root-chart-to-mark map has finite fibres near physical points, because ordinate differences recover the cube entries up to scale. The requested citation of the earlier attack's kernel-checked recovery algebra was not added. The reason given is correct, so this is acceptable.
- **(b2) label of the rank-\(\le4\) consequence.** Done in `REPORT.md` §6: "Conditional on the earlier attack's surface exclusion (one of its five geometric inputs was not independently re-reviewed there)". The README row says the same.
- **(d1) rank-8 count.** Done: "For the barrier ranks four through six, a smaller upper bound follows …".
- **(d2), (d3).** Optional; not done. That is acceptable.

## Statements safe to put in the README

> **Programme B, Part II (Refereed; no clear defect).** For a semi-magic square of nine positive rational cubes with \(D\ne0\) whose nine marks span rank \(1\le r\le6\): if \(S\le T\), then \(h/\mu<2000\), with no condition on \(\rho\). Independently, \(\rho\ge0.9\log H\) alone gives \(h/\mu<2000\). More generally \(S\le AT\) gives \(h/\mu\le\max\{2000,\ 70+60A+(20.075+15.9A)/0.074\}\). The saturated relation lattice modulo torsion then has a basis with coefficients at most 8,000,000 (rank 4), 505,964,425 (rank 5), 36,950,417,228 (rank 6); exact relations need a factor 6. Inputs: Voutier–Yabuta (published); the local height corrections and the uniform floor \(0.074\) (Prior, refereed there; the constant 2000 depends on the floor); the corrected line-height interval (refereed here). The integral-basis lemma is kernel-checked standalone, with Hermite's inequality and the maximal-pivot inequalities as named hypotheses.

> **Equivalence (Refereed).** For ranks \(1\)–\(6\), \(h/\mu\) is uniformly bounded on a family of boards if and only if \(S\le a\mu+b\) on it for some absolute \(a,b\). This is a reformulation: \(S\le3h+2.10\) always holds. Along any sequence with \(h/\mu\to\infty\), \(S/\mu\to\infty\) and \(S\ge(\frac16-o(1))\log H\).

> **Counting (Refereed).** Primitive boards with \(h/\mu\ge118{,}800\), together with all their integral multiples, number \(O(Z)\) for largest root \(\le Z\), at every marked rank. This uses the small-class rarity bound and none of the surface exclusions.

> **Exceptional sectors (Refereed).** Each of Part I's two exceptional sectors contains an infinite family of positive semi-magic squares with three distinct values: the real sector contains \((3m^3-1,3m^3+1,3m)\), the finite sector \(a^2+ab+b^2=p^3\), \(c=p^2\). For squares of nine distinct entries, membership in either sector is **open**; that only degenerate squares occur is not a theorem. No square of nine distinct positive rational cubes is known at all.

> **Lower bound for the discriminant (Refereed; uses a preprint).** Pasten's Theorem 1.1 (arXiv:2608.23559v2; checked at the source; effective absolute constant) gives \(\rho\le\log H-\frac13\log\log H+\frac43\log\log\log H+O(1)\) for every positive primitive line.

## Reproduction

From the repository root (PARI/GP 2.17 as `gp`, or set `GP`):

~~~sh
nice -n 19 lake env lean -j1 barrier/programme-b/HermiteBasis.lean        # about 1 min, ~3 GiB
t=$(mktemp); nice -n 19 python3 -B barrier/programme-b/sectors.py --bound 3000 --table "$t"
cmp "$t" barrier/programme-b/sector_samples.csv && rm "$t"                 # identical
nice -n 19 python3 -B reviews/programme-b/part2_constants.py               # about 45 s; output in part2_constants.out
nice -n 19 gp -fq reviews/programme-b/part2_checks.gp < /dev/null          # about 2 s; output in part2_checks.out
~~~

`part2_constants.py` uses only the Python standard library. It covers:

- every constant of §§1–4 and 6;
- quadrature for the circle;
- sampled 2- and 3-adic correction series;
- \(\Psi_\infty\) on a dense grid;
- exact tripling;
- \(B_r\) at \(q<2000\);
- \(\beta(\delta)\);
- an exhaustive check of the §1 bounds for \(H<120\).

`part2_checks.gp` covers:

- the pointwise lower correction on 2,710 rational points that are not marks;
- exact sector membership of both §5 families and of the \((1,1,25)\) approximants;
- an independent recomputation of the §5 three-value table.

Pasten's statement was read from the arXiv PDF of v2.
