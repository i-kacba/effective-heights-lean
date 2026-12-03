# Depth, part 2: the missing input made precise, and the words of norm at most ten

**Outcome.** (1) The common-divisor estimate that the first version of this part assumed for all independent rational doubles is **false for every \(\kappa<1\)**: the referee found an explicit family, replayed here on four members (§1.1). What survives is a conditional theorem with a restricted premise, in the form the referee signs: *if the estimate holds, uniformly, for the specified pairs on deficient axes of boards, with twist coefficient \(\kappa<23\sqrt3/40\), then every primitive magic square of nine distinct squares with \(\log e>L_0\) has both marked triples of rank three* (Theorem C, §1.3). The counter-family contains no board pair: its points and their odd multiples differ from every board pair by a 2-adic invariant (Proposition 1.4, proved here, unrefereed). Under Vojta's conjecture for points of degree two the rank conclusion holds outside finitely many curves of genus at most one, up to finitely many boards (Corollary C′); the counter-family lies on an exceptional curve of that conjecture, identified in §1.5. No unconditional result of the required kind exists in the literature the referee and I could find, and one attempt to get it from complex multiplication stops for a reason stated in §1.9. (2) Theorem A and the cusp digits, applied word by word to the 32 residual words of norm at most ten, **exclude none of them**; they give necessary values of \(v_2(S)\), \(v_3(S)\), the phases of 2 and 3, the empty and bounded phases and the candidate central orders of each word (§2). (3) The corrections required by the two referee reports are made in [REPORT.md](REPORT.md) and in this text, and listed in §0.

**Status.** Refereed. The referee rejected the unrestricted hypothesis, accepted the deduction of Theorem C with the restricted premise and Corollary C′ as a conditional statement, and found two defects in the word table; all are repaired here by rewriting the affected sections. [Review of this part](../../reviews/squares-depth/REVIEW-PART2.md)

Labels as in the first report. A statement is **refereed** where the review is cited at it; Proposition 1.4, the identification of the exceptional curve in §1.5 and the regenerated table of §2 were written after the review and are **unrefereed**.

## 0. Corrections

**To the first report.** All are applied in [REPORT.md](REPORT.md) by rewriting the affected statements. [First review](../../reviews/squares-depth/REVIEW.md)

| # | Defect found by the referee | Correction | Check |
| --- | --- | --- | --- |
| 1 | Corollary 1.2 claimed "depth of \([C]P_0\ge s+v_p(\Delta)\)" for \(v_p(\Delta)\le s+v_p(\Sigma f')\). False: a quartic term enters at \(4s\). | The range is \(v_p(\Delta)\le v_p(\Sigma)+\min(s+v_p(f'),3s)\) (referee, by the formal logarithm). Proposition 1(d) now gives the next order of the secant parameters, with quartic coefficient \(q_4\equiv-1/(8y_0^3)\) modulo \(f'\). | Prop. 1(d) modulo \(p^{5s}\) on 888 parameter cases over \(\mathbf Z_p\) in which the three ordinates exist (106,560 coefficient pairs); in 420 of them all nine cells are squares, the other 468 test the three-mark identity only (referee's count); the referee's two boards over \(\mathbf Z_{59}\) rebuilt from the referee's data (\(v(\Delta)=4\) and \(\Delta=0\)): depth 4 in both, where the first version predicted 5 and 7. [part2_range.gp](part2_range.gp) · [output](part2_range.out) |
| 2 | "Complete content of a relation" omitted precision and hypotheses. | Corollary 1.3 is now a converse at finite precision \(s\le K\le3s\) on the aligned branch; an exact relation says more; the results concern the content-adjusted step \(F_S\) only; the 9,668 numerically solved boards are a check, not a lifting theorem. | text |
| 3 | Kernel of reduction defined by \(v_p(z)>0\); dyadic end-to-end difference. | \(E^{(r)}=\{O\}\cup\{v_p(x)\le-2r\}\) on the stated integral model; at 2 the centre-to-end differences have depth \(s-1\), the end-to-end difference depth \(s\). | text |
| 4 | The semidefinite checker capped its short-vector box at 400 without reporting truncation. | The basis is Lagrange-reduced before enumeration, the box is complete, truncation is counted and reported as a separate verdict. | re-run on all 20,349 survivors: 20,349 feasible, 0 infeasible, 0 undecided, 0 truncated (largest box needed 167, cap 400) |
| 5 | The family table was described as the slack of the board inequality and as bounded. | It is the unit-part slack on two rational rows; values 20.10 to 24.21 for odd \(3\le q\le23\); not bounded (27.18 at \(q=53\), referee). | text |
| – | "Vacuous" and "cannot" in the opening and §3. | Replaced by the referee's narrower verdict: the trivial comparison cannot cut a mark in its height range; the size models gave no numerical exclusion on their stated sets; no impossibility theorem for depth arguments follows. | text |

**After the second review** ([report](../../reviews/squares-depth/REVIEW-PART2.md)).

| # | Defect found by the referee | Correction |
| --- | --- | --- |
| 6 | Hypothesis \(G(\kappa)\) for all independent rational doubles is false for every \(\kappa<1\). | §1 is rewritten around the restricted hypothesis \(G_{\rm board}(\kappa)\); the unrestricted form is stated as false with the counter-family; the remark "no exceptional set" is withdrawn with its reason; the threshold is \(23\sqrt3/40\), and \(\nu_A=\max(6,\cdot)\). |
| 7 | In the word table, \((3,8,5)\) listed \(v_2(S)\in\{3,4\}\); only 4 is possible. | The script now uses the three-term valuation test of the cusp logarithm (minimum attained exactly twice at 2, at least twice at 3) in place of the congruence modulo \(p^{2s}\); the table is regenerated; one entry changes. |
| 8 | "Strictly smaller for 8 of the 32 words." | Seven words, eight fields: \((1,10,7)\) improves at both primes. |
| 9 | \((2,3,5)\): the clause about 7 as a unit prime of the zero phase has an empty antecedent. | Rewritten in §2.3: 7 cannot be a unit prime of any board. |
| 10 | §2.4 claimed compatibility "at every prime separately". | Rewritten: zero exclusions by the implemented tests; no realisation statement. |
| 11 | First report: "false outside" the range; the trivial comparison below \(2L/15\); "does not exclude these two rows". | Rewritten in [REPORT.md](REPORT.md) §§1.2, 3.1, 3.3, 5: "can fail outside"; the sufficient condition is \((C^2-1)\widehat h\ge2L\); on the two rows only the unit-part slack is shown nonnegative, and two rows carry no four-phase assignment. |
| 12 | Literature (then §1.6): three statements quoted second-hand, and the \(S\)-unit statement displayed with ordinary absolute values. | §1.8 restated with the referee's readings of the originals. |
| 13 | Complex multiplication (then §1.7): "every packing bound"; reduction modulo \(N_\epsilon\); basis of \(L(kO)\); order modulo \(p\). | §1.9 restated with these repairs. |

§2 uses the three-term valuations of the cusp logarithm at 2 and 3 and the dyadic valuations, all refereed; none depends on the range corrected in item 1. [Cusp logarithm, profile report §2](../profiles/REPORT.md#2-higher-digits-at-the-two-cusp-places)

## 1. The common-divisor estimate: the form that is false and the form that suffices

### 1.1 Notation, and the unrestricted estimate, which is false

For squarefree \(n\ge1\) let \(E_n:y^2=x^3-n^2x\). For \(R\in E_n(\mathbf Q)\setminus\{O\}\) write \(x(R)=a/b^2\) in lowest terms, \(b=B(R)\ge1\). For two such points let
\[
 g_n(R,R')=\prod_{p\nmid2n}p^{\min(v_p(B(R)),\,v_p(B(R')))}
\]
be the part of \(\gcd(B(R),B(R'))\) prime to \(2n\). Heights are canonical, \(\widehat h\sim h(x)/2\). The estimate in question is
\[
 \log g_n(R,R')\ \le\ \varepsilon\big(\widehat h(R)+\widehat h(R')\big)+\kappa\log n+\gamma(\varepsilon).\tag{G}
\]

**The first version of this part assumed (G) for every squarefree \(n\) and every two \(\mathbf Z\)-independent rational doubles \(R,R'\in2E_n(\mathbf Q)\), "with no exceptional set". That statement is false for every \(\kappa<1\) and is withdrawn.** The reason is a family found by the referee. [Referee's report, §1](../../reviews/squares-depth/REVIEW-PART2.md#1-a-family-contradicting-gkappa)

*The counter-family (referee; proof in the review; replayed here).* On \(E_6:y^2=x^3-36x\) over \(\mathbf Q(t)\) put \(F=(t^2+8)(t^2+2)(t^2-4)\). The points
\[
 \big(t^2+2,\ \sqrt F\big),\qquad \big(-2-16/t^2,\ 8\sqrt F/t^3\big)
\]
lie on \(E_6\), so they are rational points \(R_1,R_2\) of its quadratic twist by \(F\). Take \(t=a/b\) in lowest terms with \(a^2+8b^2=u^2\) and \(a^2+2b^2=3v^2\); these \(t\) are the points \(3t^2=X\) on the odd multiples of \((3,27)\) on \(Y^2=X(X+24)(X+6)\), a curve of positive rank. Then \(F=3u^2v^2(a^2-4b^2)/b^6\), the twist is \(E_n\) with \(n=\operatorname{sf}(2|a^2-4b^2|)\le2\max(a,b)^2\), and at every prime \(p\ge5\) of \(uv\) both \(R_1\) and \(R_2\) reduce to points of order two (different ones). So the doubles \(U_i=2R_i\) have a common denominator divisible by \(uv\) up to a factor dividing a power of 6. With \(h=\log\max(|a|,|b|)\):
\[
 \log g_n(U_1,U_2)\ge2h-O(1),\qquad\log n\le2h+O(1),\qquad\widehat h(U_1)+\widehat h(U_2)=8h+O(1),
\]
and the two points are independent for all large \(h\) (their Gram determinant is \(16h^2+O(h)\)). An estimate (G) with coefficients \(\theta\) on the heights and \(\kappa\) on \(\log n\) over all independent doubles therefore needs \(4\theta+\kappa\ge1\).

*What I verified* (**exact arithmetic; heights to 38 digits**). For the multiples \(k=3,5,7,9\) of the generator:

| \(k\) | \(t\) | \(\log n\) | \(\widehat h(U_1)+\widehat h(U_2)\) | \(\log g_n\) | regulator of \((U_1,U_2)\) | \(\log g_n/\log n\) | \(\log g_n-\tfrac1{160}(\widehat h+\widehat h)-\tfrac12\log n\) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 3 | 167/13 | 10.90 | 38.40 | 7.52 | 367.0 | 0.690 | 1.83 |
| 5 | 664777/330443 | 23.06 | 106.55 | 25.91 | 2838.0 | 1.124 | 13.72 |
| 7 | 59381815249/197948239271 | 54.08 | 211.08 | 51.79 | 11138.1 | 0.958 | 23.43 |
| 9 | a quotient of two 19- and 20-digit integers | 88.12 | 348.91 | 84.15 | 30431.5 | 0.955 | 37.91 |

In each: the sections are rational points of \(E_n\), \(uv\) stripped of the primes of \(6nb\) divides \(g_n\), and the regulator is far from zero. The values in the last column at \(k=3,5,9\) agree with the referee's. (\(k=1\) is \(t=1\), \(n=6\), where the two points are dependent; it is not a member. At \(k=7\), \(t<2\) and \(F<0\); the referee's replay skips it, the construction is the same.) [part2_counter.gp](part2_counter.gp) · [output](part2_counter.out) · [Referee's replay](../../reviews/squares-depth/part2_counterfamily.gp)

*Why the earlier justification was wrong.* I had argued that independence over \(\mathbf Z\) is independence over \(\mathbf Z[i]\), which removes the only exception in Silverman's conditional theorem for one curve over one field (translates of subgroups). For varying twists the pairs are points of degree two on \(E_1^2\), and the exceptional set for such points is larger: it contains curves which carry infinitely many quadratic points. The family lies on one (§1.5).

### 1.2 The restricted hypothesis

The proof of Theorem C applies (G) only to pairs coming from a board. The hypothesis is therefore stated for these pairs, in the form the referee signs.

*Board conditions.* A board is a primitive magic square of nine distinct integer squares, written as cells \(m+iS+jD\), \(i,j\in\{-1,0,1\}\): \(m=e^2>D+S>0\), \(\gcd(m,D,S)=1\), \(24\mid D\), \(24\mid S\), all nine roots prime to 6. Its marks on one axis are \(P_i=(M_i,y_i)\in E_D(\mathbf Q)\), \(M_i=m+iS\), \(y_i^2=M_i(M_i-D)(M_i+D)\) a product of three squares; so the abscissae are integers in progression and each mark is a rational double. Write \(D=nk^2\), \(n\) squarefree; \((x,y)\mapsto(x/k^2,y/k^3)\) identifies \(E_D\) with \(E_n\). The axis is *deficient* if the marks have rank two; then they satisfy one primitive relation \(c\), with signed sums \(C_\epsilon=c_0+\epsilon_-c_-+\epsilon_+c_+\) and aligned differences \(T_\pm^\epsilon=\epsilon_\pm P_\pm-P_0\). The same applies to the other axis with \(D\) and \(S\) exchanged.

> **Hypothesis \(G_{\rm board}(\kappa)\)** (\(0\le\kappa\)). For every \(\varepsilon>0\) there is a constant \(\gamma(\varepsilon)\ge0\), the same for all boards and all their deficient axes, such that (G) holds on the squarefree model \(E_n\) for the following pairs \((R,R')\):
>
> - **(A)** \(\big(T_-^\epsilon,\,T_+^\epsilon\big)\) for each sign pair \(\epsilon\) with \(C_\epsilon\ne0\);
> - **(B)** \(\big([M]P_i,\,[M]P_j\big)\), where \(M\) is the least common multiple of the nonzero \(|C_\epsilon|\) and \(i\ne j\) are the two indices other than one index \(k\) with \(c_k\ne0\).

Three remarks. (i) Only two values of \(\varepsilon\) are used, \(\varepsilon_A\) and \(\varepsilon_B\) of the proof. (ii) Every prime that the proof takes from \(g_n\) is prime to \(2D\), so it would suffice to assume (G) for the part of \(g_n\) prime to \(2D\). The difference is real: on \(E_n\) two marks have the common denominator \(\prod p^{v_p(k)}\) over the primes \(p\mid k\), \(p\nmid2nM_iM_j\), so (B) as stated also bounds that part of the square part of \(D\); the proof does not use this. (iii) No board is known, so \(G_{\rm board}\) cannot be tested on an example. It is the exact form of the inequality that the depth argument lacks, and nothing more is claimed for it.

### 1.3 Theorem C

**Theorem C (conditional; deduction refereed).** Assume \(G_{\rm board}(\kappa)\) for some \(0\le\kappa<\kappa_0:=23\sqrt3/40=0.995929\ldots\). Then there is \(L_0=L_0(\kappa,\gamma)\) such that no board with \(\log e>L_0\) has a deficient axis. With the refereed theorems (each axis has rank at least two; the two ranks are not both at most two), every such board has both marked triples of rank three. [Referee's check of the deduction](../../reviews/squares-depth/REVIEW-PART2.md#theorem-c-and-its-vojta-corollary)

**Refereed inputs.** \(e\ge65\). On a deficient axis with primitive relation \(c\), \(\nu:=\|c\|_\infty\): (R1) \(K_S>0.23L\); (R2) \(\nu\ge5\); (R3) \(\nu<2H/(\sqrt3f(n))\), \(H=L+\tfrac12\log2\), \(f(n)>\tfrac12\log(4n)\), hence \(\log n<4H/(\sqrt3\nu)\); (R4) \(\nu<0.652L+0.226\); (R5) \(h_i<H\). [Theorem §§3, 5](../THEOREM.md) · [Standalone review](../../reviews/squares-theorem/REVIEW.md) · [Heights report and its review](../../reviews/squares-sector23/REVIEW-PART2.md)

**From the first report (refereed).** Theorem A: \(F_S=\prod_\epsilon N_\epsilon\); a zero phase has \(N_\epsilon\mid4\Delta_\epsilon\) with \(\Delta_\epsilon\ne0\), so \(N_\epsilon\le8\nu\); a nonzero phase has \(N_\epsilon=N_\epsilon^{\rm u}N_\epsilon^{\rm b}\) with \(N_\epsilon^{\rm b}\mid2C_\epsilon\), so \(N_\epsilon^{\rm b}\le6\nu\), and at every prime of \(N_\epsilon^{\rm u}\) (odd, prime to \(D\)) the points \(T_\pm^\epsilon\) and \([C_\epsilon]P_i\) have depth at least \(s_p\). Put \(U=\prod_{C_\epsilon\ne0}N_\epsilon^{\rm u}\). Then
\[
 0.46L<2K_S=\log F_S\le4\log(8\nu)+\log U .\tag{C1}
\]

*Proof.* The change of model \(E_D\to E_n\) preserves the group, the rational halves, the canonical height, and the depth at every prime not dividing \(2D\); every prime of \(U\) is of this kind. All points below are rational doubles.

*Regime A: \(\nu\ge\nu_A:=\max\big(6,\lceil16\kappa/(0.23\sqrt3)\rceil\big)\)* (\(=21\) for \(\kappa=\tfrac12\)). For each nonzero phase, \(T_-^\epsilon,T_+^\epsilon\) are independent (they span a subgroup of index \(|C_\epsilon|\) in the marked lattice) and \(N_\epsilon^{\rm u}\mid g_n(T_-^\epsilon,T_+^\epsilon)\). By (A) with \(\varepsilon_A=1/160\),
\[ \log N_\epsilon^{\rm u}\le\varepsilon_A\big(\widehat h(T_-^\epsilon)+\widehat h(T_+^\epsilon)\big)+\kappa\log n+\gamma(\varepsilon_A). \]
By the parallelogram law the sum of \(\widehat h(T_-^\epsilon)+\widehat h(T_+^\epsilon)\) over all four sign pairs is \(4(h_-+2h_0+h_+)<16H\). Summing over the nonzero phases and using (R3),
\[ \log U<0.1H+\frac{16\kappa}{\sqrt3\,\nu}H+4\gamma(\varepsilon_A)\le0.33H+4\gamma(\varepsilon_A). \]
With (C1) and (R4): \(0.13L<0.33\cdot\tfrac12\log2+4\gamma(\varepsilon_A)+4\log(5.3L+2)\), which fails for \(L>L_A\), the largest root of the corresponding equation.

*Regime B: \(5\le\nu<\nu_A\).* All \(C_\epsilon\) are even (the phase of 2 has \(2^{s-1}\mid C_\epsilon\) or \(C_\epsilon=0\), and the four sums have the same parity), so \(M\le M_*:=(3(\nu_A-1))^4/8\). Choose \(k\) with \(c_k\ne0\); the other two marks \(P_i,P_j\) are independent. The points \([M]P_i,[M]P_j\) are independent rational doubles, and for every nonzero phase \([M]P_i=[M/C_\epsilon][C_\epsilon]P_i\) has depth at least \(s_p\) at each prime of \(N_\epsilon^{\rm u}\). The \(N_\epsilon\) are coprime, so \(U\mid g_n([M]P_i,[M]P_j)\): one pair carries all the phase factors, and the twist term is paid once. By (B) with \(\varepsilon_B=\eta/(8M_*^2)\), \(\eta:=0.46-\tfrac4{5\sqrt3}\kappa>0\),
\[ \log U\le\varepsilon_BM^2(h_i+h_j)+\kappa\log n+\gamma(\varepsilon_B)<\tfrac\eta4H+\frac{4\kappa}{5\sqrt3}H+\gamma(\varepsilon_B), \]
using (R2), (R3), (R5). With (C1): \(\tfrac34\eta L<\gamma(\varepsilon_B)+4\log(8\nu_A)+0.2\), which fails for \(L>L_B:=\big(\gamma(\varepsilon_B)+4\log(8\nu_A)+0.2\big)/(0.75\eta)\).

So \(L_0=\max(L_A,L_B,\log65)\). Either axis can be the deficient one. \(\square\)

For \(\kappa=\tfrac12\): \(\nu_A=21\), \(\eta=0.229\), \(M_*=1.62\cdot10^6\), \(\varepsilon_B\approx1.1\cdot10^{-14}\). Positivity of \(\eta\) is exactly \(\kappa<23\sqrt3/40\).

### 1.4 The counter-family contains no board pair

If infinitely many members of the family were pairs (A) or (B) of boards, \(G_{\rm board}(\kappa)\) would be false for \(\kappa<1\); a single one would already be a magic square of nine squares. Neither happens for the pairs of the family or their odd multiples, for a reason at the prime 2.

**Proposition 1.4 (proved here, unrefereed).** Let \((U_1,U_2)\) be a member of the family on \(E_n\) (any coprime \(a,b\) with \(a^2+8b^2=u^2\), \(a^2+2b^2=3v^2\)) and let \(r\ge1\) be odd. For no board, no axis of it and no sign is \([r]U_1\) or \([r]U_2\) equal to an aligned difference \(\pm T_\pm^\epsilon\), or to \(\pm[M]P_i\) with \(M\) even. In particular neither \(([r]U_1,[r]U_2)\) nor the pair in the other order is a pair (A) or (B) of any board.

*Proof.* The function \(\xi=x/n\) on \(E_n\) equals \(x/D\) on \(E_D\) and is even, so it does not depend on the model or the sign.

*Family.* If \(a\) were even, \(b\) would be odd and \(3v^2=a^2+2b^2\equiv2\bmod4\), impossible; so \(a\) is odd, and then \(b\) even would give \(3v^2\equiv1\bmod8\), impossible. So \(a,b\) are odd. The duplication formula on \(E_6\) gives
\[
 |\xi(U_1)|=\frac{(t^4+4t^2+40)^2}{24\,|F|},\qquad|\xi(U_2)|=\frac{(5t^4+8t^2+32)^2}{24\,t^2|F|},
\]
and for odd \(a,b\) the numerators, \(t^2\) and \(F\) are 2-adic units: \(v_2(\xi(U_i))=-3\). Here \(n\equiv2\bmod4\), so \(v_2(x(U_i))=-2\) on \(E_n\): \(U_i\) lies in the formal group at 2 with parameter of valuation 1, an odd multiple has the same valuation, and \(v_2(\xi([r]U_i))=-3\).

*Board.* The roots are odd, \(8\mid D\) and \(s:=v_2(S)\ge3\). For an end mark \(P_\pm\), \(y_\pm^2-y_0^2=\pm S\,(3m^2-D^2\pm3mS+S^2)\) has valuation exactly \(s\), and \(y_\pm,y_0\) are odd, so one of \(y_\pm-y_0\), \(y_\pm+y_0\) has valuation 1 and the other \(s-1\). Hence \(x(\epsilon P_\pm-P_0)=\big((\epsilon y_\pm+y_0)/S\big)^2-(2m\pm S)\) has valuation \(2-2s\) or \(-2\), according to the sign \(\epsilon\). In both cases \(v_2(\xi(T_\pm^\epsilon))\le-2-v_2(D)\le-5\). For a mark, \(x(2P_i)=\big((3M_i^2-D^2)/(2y_i)\big)^2-2M_i\) has valuation \(-2\), so \(2P_i\) lies in the formal group with parameter of valuation 1 and \(v_2(x([M]P_i))=-2v_2(M)\) for even \(M\): again \(v_2(\xi)\le-5\).

Since \(-3>-5\), the points cannot agree. In regime B the multiplier \(M\) is even because all \(C_\epsilon\) are. \(\square\)

**Exact computation.** The script confirms \(a,b\) odd, the two closed forms and \(v_2(\xi(U_i))=-3\) on the four members, and the two board valuations on 720 boards over \(\mathbf Z_2\) (2,880 differences, 12,960 even multiples). Independently of the proposition, for each of the four members it solves \(x(P+U_1)+x(P\pm U_2)=2x(P)\) for rational \(P\) exactly (eliminant of degree 10): **there is no rational central point at all**, so the pair is not a pair of aligned differences of any three rational points with abscissae in progression, doubles or not. The same holds for the doubled pair \((2U_1,2U_2)\) at \(k=3,5\). None of the three completions of \(x(U_1),x(U_2)\) to a progression is the abscissa of a rational point. [part2_counter.gp](part2_counter.gp) · [output](part2_counter.out)

**Not proved.** Even multiples \(([2^jr]U_1,[2^jr]U_2)\), \(j\ge1\), also violate the unrestricted estimate and have \(v_2(\xi)=-3-2j\), which a board allows; the proposition does not cover them, and the exact computation covers two of them. A board among them would be a magic square of nine squares lying on an explicit curve of the nine-squares surface (the pull-back of the curve of §1.5); I did not determine the rational points of that curve.

### 1.5 Vojta's conjecture, the exceptional set, and where the counter-family lies

**Conditional; the derivation is checked by the referee.** Let \(E_1:y^2=x^3-x\) and \(\widetilde X\) the blow-up of \(E_1\times E_1\) at the origin, with exceptional divisor \(\mathcal E=K_{\widetilde X}\). Vojta's conjecture for points of degree at most two, with empty boundary: for \(\varepsilon>0\) there is a proper closed \(Z_\varepsilon\subset\widetilde X\) with \(h_K(P)\le d(P)+\varepsilon h_A(P)+O(1)\) for all \(P\notin Z_\varepsilon\) of degree at most two, \(d(P)\) the normalised logarithmic discriminant of the field of \(P\). A pair of rational points on \(E_n\) is a point of degree at most two on \(E_1^2\), with \(d(P)\le\tfrac12\log(4n)\), \(h_A\ll\widehat h(R)+\widehat h(R')+1\), and \(h_{\mathcal E}(P)\ge\log g_n(R,R')-O(1)\): at a prime not dividing \(2n\) the local height of \(\mathcal E\) is the minimum of the two depths. So:

> Vojta's conjecture for \(\widetilde X\) and degree two gives (G) with \(\kappa=\tfrac12\) for all pairs outside an exceptional set \(Z_\varepsilon\). Independence of the two points does not remove \(Z_\varepsilon\).

[Levin, Conjecture 1](https://arxiv.org/abs/1011.6561) · [Silverman, Example 5 and Theorem 3](https://arxiv.org/abs/math/0407415) · [Referee's check](../../reviews/squares-depth/REVIEW-PART2.md#theorem-c-and-its-vojta-corollary)

**Where the counter-family lies (proved here, unrefereed).** Let \(C:w^2=F(t)=(t^2+8)(t^2+2)(t^2-4)\), of genus two. It has two maps of degree two to \(E_6\),
\[
 \phi_1(t,w)=(t^2+2,\ w),\qquad\phi_2(t,w)=(-2-16/t^2,\ 8w/t^3),
\]
so its Jacobian is isogenous to \(E_6\times E_6\), and \(\Gamma=(\phi_1,\phi_2)(C)\subset E_6\times E_6\) is a curve birational to \(C\). The hyperelliptic involution acts as \(-1\) on both factors, so \(\Gamma\) is stable under \(-1\) and its image in the Kummer surface of \(E_6^2\) (which is the Kummer surface of \(E_1^2\), over \(\mathbf Q\)) is the rational curve with parameter \(t\). Its rational points are the pairs \((R_1,R_2)\) on the twists by \(F(t)\). The six Weierstrass points \(t^2=-8,-2,4\) map to three points of \(E[2]^2\), in the coordinate \(\xi\): \(((-1,0),(0,0))\), \(((0,0),(1,0))\), \(((1,0),(-1,0))\), two branches through each. Hence the curve \([2]\Gamma\), which contains the pairs \((U_1,U_2)\), passes through the origin with six branches. On \(\widetilde X\) its strict transform meets \(\mathcal E=K_{\widetilde X}\) with multiplicity at least 6, while the canonical degree of \(C\) is 2. Along the family \(h_{\mathcal E}\ge2h-O(1)\), \(d\le h+O(1)\), \(h_A=O(h)\): Vojta's inequality fails on it for small \(\varepsilon\), so \([2]\Gamma\subset Z_\varepsilon\).

So the family is an instance of the exceptional set and not a counterexample to the conjecture. The mechanism is general: a curve in \(E_1^2\) which is stable under \(-1\), has a quotient with infinitely many rational points, and passes through \(E[2]^2\) gives pairs of doubles with a large common denominator at good primes whenever enough of its branch polynomial is a square. Along the family \(\log g_n=2h+O(1)\) and \(\log n\le2h+O(1)\), so the ratio \(\log g_n/\log n\) is at least \(1-o(1)\); it is \(0.69,1.12,0.96,0.95\) on the four members. I did not classify the exceptional curves, and I do not know how large the ratio can be on another one.

**Corollary C′ (conditional on Vojta's conjecture for \(\widetilde X\), points of degree at most two; refereed as a conditional statement).** Outside finitely many curves of geometric genus at most one on the nine-squares surface, all but finitely many primitive magic squares of nine distinct squares have both marked triples of rank three.

*Proof.* \(\tfrac12<\kappa_0\), so the proof of Theorem C applies to every board none of whose pairs (A), (B) lies in \(Z_{\varepsilon_A}\), \(Z_{\varepsilon_B}\) (enlarged by conjugates and simultaneous negatives). The maps from the nine-squares surface to the Kummer surface, board \(\mapsto\) pair (four of kind (A), finitely many of kind (B) since \(M\le M_*\)), are dominant and generically finite: two abscissae \(m/D+iS/D\) recover the board, multiplication by \(M\) is finite, and for given \((A,B)\ne(O,O)\) the equation \(x(T+A)+x(T+B)=2x(T)\) has finitely many solutions \(T\). So the boards with a pair in an exceptional set lie on finitely many curves, and a curve of geometric genus at least two carries finitely many of them (Faltings). \(\square\) The curves are not specified and nothing is said about boards on them. [Referee's argument for the pull-backs](../../reviews/squares-depth/REVIEW-PART2.md#theorem-c-and-its-vojta-corollary)

**Caveat on its value.** Conjectures of the same family (Bombieri–Lang for the nine-squares surface, which is of general type) predict more: finitely many magic squares of squares outside finitely many curves of genus at most one. What the present formulation adds is that one inequality on one fixed surface suffices for the rank statement. [Bruin–Thomas–Várilly-Alvarado](https://arxiv.org/abs/1912.08908)

### 1.6 What exactly is needed

**Proved here** (consequences of the two regimes; the referee checked the arithmetic and the threshold). All statements concern the pairs (A), (B) of boards.

1. **The threshold \(\kappa_0=23\sqrt3/40\) is the ratio of two refereed constants**: the depth floor, \(2\cdot0.23\), against norm five with Hermite and the class floor, \(4/(5\sqrt3)\). It is decided in regime B at \(\nu=5\). It is a sufficient threshold for this argument; nothing here shows it is necessary. A word of norm \(\nu\) needs only \(\kappa<0.46\sqrt3\,\nu/4=0.1992\,\nu\): \(0.99593\) at norm five, \(1.1951\) at norm six, \(1.99\) at norm ten. If the three residual words of norm five are excluded separately, \(\kappa<1.195\) suffices.
2. **Uniformity over the twists is needed, in this form.** A bound whose constant depends on \(E_n\) in an unspecified way is useless here, because the refereed estimates only give \(\log n<4H/(\sqrt3\nu)\). What suffices is a constant at most \(\kappa\log n+O(1)\) with \(\kappa<0.1992\,\nu\), on the board pairs.
3. **A single inequality.** If \(\log g_n\le\theta(\widehat h+\widehat h)+\kappa\log n+\gamma\) holds on the pairs (A) for one pair \(\theta,\kappa\ge0\) with \(16\theta+\tfrac{16}{5\sqrt3}\kappa<0.46\) (implied by \(34.8\,\theta+4.02\,\kappa<1\)), regime A alone gives the theorem. Examples: \((\theta,\kappa)=(0.028,0)\), \((0,0.248)\), \((0.01,0.16)\). On arbitrary independent doubles every such inequality is false: the counter-family needs \(4\theta+\kappa\ge1\).
4. **The unrestricted estimate for \(\kappa\ge1\)** is not refuted by what is proved about the counter-family (\(\log n\le2h+O(1)\) is only an upper bound) and would suffice for all words of norm at least six when \(1\le\kappa<1.195\). I have no evidence for or against it, and other exceptional curves may refute it.
5. **Dependence on the depth floor.** With a floor \(K_S>xL\) in place of \(0.23\), the threshold is \(\kappa_0=2x\cdot5\sqrt3/4\).

### 1.7 Small \(e\), and the size of the constants

**Numerical.** Theorem C leaves \(\log e\le L_0\), and \(L_0\) depends on \(\gamma(\varepsilon_A)\), \(\gamma(\varepsilon_B)\) for board pairs, about which nothing is known. For arbitrary independent doubles there is **no finite constant at \(\kappa=\tfrac12\)** (§1.1). Even at small height the statistic \(\log g_n-\tfrac1{160}(\widehat h+\widehat h)-\tfrac12\log n\) is large: on the 23 curves \(E_n\), \(n\le400\), for which PARI returns two independent points, and the 1,426 independent pairs of doubles with coefficients at most two, its largest value is \(15.658\) (1,295 of the pairs have \(g_n>1\); the largest ratio \(\log g_n/(\widehat h+\widehat h)\) is \(0.24\)); the referee's controls reach \(42.67\) on 48 pairs. A constant of size \(15.66\) in regime A would give \(L_A>737\), that is \(e>10^{319}\), against a refereed search range \(e\le2^{18}\). These are statistics of arbitrary pairs; the constant on board pairs need not dominate them, and they are not evidence for \(G_{\rm board}\). The conditional theorem is an asymptotic statement. [part2_gcd.gp](part2_gcd.gp) · [output](part2_gcd.out)

### 1.8 Literature: what is known and what does not exist

**Published statements.** Those marked "referee" were checked by the referee in the originals; the others I read.

- **The conjecture for a fixed curve.** Silverman conjectures, for fixed \(E\), fixed independent \(P,Q\in E(\mathbf Q)\) and multipliers \(j\), \(\log\gcd(B_{jP},B_{jQ})\le\varepsilon j^2+O_{\varepsilon,E,P,Q}(1)\) (Conjecture 1(a) of the function-field paper; referee). In *Generalized greatest common divisors, divisibility sequences, and Vojta's conjecture for blowups*, Monatsh. Math. 145 (2005), 333–350: **Theorem 3**: if Vojta's conjecture holds for \(E^2\) blown up at \((O,O)\), then for every \(\varepsilon>0\) there is a proper closed \(Z_\varepsilon(E)\subset E^2\), a finite union of translates of proper algebraic subgroups, with \(\gcd(D_P,D_Q)\le(H(P)H(Q))^{\varepsilon}\) for all \((P,Q)\in E^2(\mathbf Q)\setminus Z\); **Example 2**: hence the estimate for multiples of fixed independent points. All constants and exceptional sets depend on the fixed curve and field. A translate can contain independent pairs, and nothing there is uniform in the curve or concerns points of bounded degree. [Silverman 2005](https://arxiv.org/abs/math/0407415) · [Silverman 2004](https://arxiv.org/abs/math/0402016)
- **The only unconditional case on a blown-up abelian surface that I found** is degenerate for our purpose: McKinnon, *Vojta's Main Conjecture for blowup surfaces*, Proc. Amer. Math. Soc. 131 (2003), Theorem 2.1, proves Vojta's conjecture with \(D=0\) for rational points over a fixed field on split blow-ups of \(C\times C\) when \(C(k)\) has rank one over \(\operatorname{End}_k(C)\) (or rank two with rational CM, as specified there). For the curves here over \(\mathbf Q(i)\) this covers rank one over \(\mathbf Q\), where every pair of rational points is dependent. [McKinnon](https://www.math.uwaterloo.ca/~dmckinno/Papers/Vojta.Main.pdf)
- **Function fields.** Silverman, *Common divisors of elliptic divisibility sequences over function fields*, Manuscripta Math. 114 (2004), 431–446: the analogous boundedness for curves with constant \(j\) over a function field of characteristic zero (Theorem 8; referee). Ghioca–Hsia–Tucker, Pacific J. Math. 295 (2018), Proposition 4.3, bound the gcd divisor on the base curve for independent sections (referee). Barroero–Capuano–Turchet, Theorem 1.3: split semiabelian generic fibres with a Zariski-dense cyclic subgroup (referee). None is a number-field statement. [Ghioca–Hsia–Tucker](https://arxiv.org/abs/1703.01343) · [Barroero–Capuano–Turchet](https://arxiv.org/abs/2205.05562)
- **The multiplicative group, where the bound is a theorem.** Bugeaud–Corvaja–Zannier, Math. Z. 243 (2003), 79–84: \(\gcd(a^j-1,b^j-1)<\exp(\varepsilon j)\) for fixed multiplicatively independent integers \(a,b\ge2\) and large \(j\). Corvaja–Zannier, Monatsh. Math. 144 (2005), Proposition 4: a bound for logarithmic local gcds of \(u-1,v-1\) by \(\varepsilon\) times the global height, for \(S\)-units outside exceptional translates; Silverman's Theorem 1 states it for \(S\)-units in \(\mathbf Z\) (referee). Levin, Invent. Math. 215 (2019), 493–533: polynomial gcds at \(S\)-unit arguments in several variables (abstract only checked, by the referee). The proofs use the Subspace Theorem on \(S\)-unit points. [Bugeaud–Corvaja–Zannier](https://doi.org/10.1007/s00209-002-0449-z) · [Corvaja–Zannier](https://arxiv.org/abs/math/0311030) · [Levin](https://doi.org/10.1007/s00222-018-0831-z)
- **Complex multiplication.** Streng's divisibility sequences for CM curves start from one nontorsion point. Barańczuk–Naskręcki–Verzobio, Theorem 1.1, assumes rank one among the projected coordinates of an isogenous elliptic power (referee). Neither bounds the common divisor of two independent points. [Streng](https://msp.org/ant/2008/2-2/ant-v2-n2-p04-p.pdf) · [Barańczuk–Naskręcki–Verzobio](https://arxiv.org/abs/2309.09699)
- **Bounded degree.** Vojta's conjecture with the discriminant term is the standard form for points of bounded degree, with an exceptional set depending on the degree bound and \(\varepsilon\); Levin shows it cannot be extended to all algebraic points. I found no proved case for a blown-up abelian surface and points of degree two. [Levin, exceptional sets](https://arxiv.org/abs/1011.6561)

**What does not exist, as far as these searches go:** an unconditional bound \(\log\gcd(B(P),B(Q))\le\varepsilon(\widehat h(P)+\widehat h(Q))+O_E(1)\) for independent rational points on a fixed elliptic curve over a number field; any bound controlling the board pairs with the required uniformity. The unrestricted estimate with \(\kappa<1\) is false. A search of this kind does not establish absence for every fixed curve, field or special family.

### 1.9 One attempt to use complex multiplication, and where it stops

**Proved here (the three computations, with the referee's repairs); the conclusion is a dead end with its reason.**

*(i) The Gaussian lattice.* Let \(\Lambda_\epsilon=\mathbf ZT_-+\mathbf ZT_+\) for a nonzero phase. Over \(\mathbf Q(i)\) the group \(\mathbf Z[i]T_-+\mathbf Z[i]T_+\) has rank four and all its points reduce to the identity modulo \(N_\epsilon^{\rm u}\). But \([i]\) is an isometry of \(\widehat h\) which commutes with reduction, and complex conjugation fixes \(T_\pm\) and negates \([i]T_\pm\), so \(\langle T,[i]T'\rangle=0\): the Gaussian lattice is the orthogonal sum of two isometric copies of \(\Lambda_\epsilon\). Its minimum is that of \(\Lambda_\epsilon\), and the Hermite bound in dimension four (\(\sqrt2A\) at planar covolume \(A\)) is weaker than the planar one (\(2A/\sqrt3\)). No gain.

*(ii) An auxiliary-function argument.* Let \(R_1,\dots,R_k\), \(k\ge2\), be distinct finite rational points, all in the kernel of reduction modulo \(N\), with \(R_1+\dots+R_k\ne O\). The determinant of the integral monomial basis of \(L(kO)\) at these points is nonzero (its vanishing would make \(\sum(R_j)-k(O)\) principal), becomes an integer after multiplying row \(j\) by \(B(R_j)^k\), and is then divisible by \(N^{k(k-1)/2}\) (the alternating determinant is divisible by \(\prod_{i<j}(z_i-z_j)\)). Comparing with its size gives
\[ \tfrac{k(k-1)}2\log N\ \le\ k\sum_{j\le k}\widehat h(R_j)+O_k(1+\log D), \]
that is \(\log N\le\frac2{k-1}\sum_{j\le k}\widehat h(R_j)+\dots\). This is never better than the trivial \(\log N\le\min_j\widehat h(R_j)\), because \(\sum_{j\le k}\widehat h(R_j)\ge k\min\). The method needs many points of small height in one residue class; a finitely generated group has only \(O(X)\) points of height at most \(X\) in rank two.

*(iii) Splitting of primes.* For a good inert prime \(p\equiv3\bmod4\) the group of doubles modulo \(p\) is cyclic of order \((p+1)/4\), so a unit prime of a nonzero phase has an order \(d\ge3\) of the central mark modulo \(p\) with \(d\mid C_\epsilon\) and \(p\equiv-1\bmod4d\) (the order modulo \(p^s\) can be larger). For a split prime the order divides the norm of Frobenius minus one. These restrict the residue classes of the primes of each phase, not their size.

*Where it stops.* The multiplicative proofs work because \((a^j,b^j)\) is an \(S\)-unit point and a large common divisor produces a small linear form in \(S\)-units. A multiple of a point of an elliptic curve is not an \(S\)-integral point of anything of bounded height, with or without complex multiplication; the endomorphism \([i]\) preserves both the height and the depth filtration, so it produces no new inequality. On the aligned branch at a good unit prime with \(p\nmid\Delta\), the factor \(3m^2-D^2\) of the second digit determines digits of \(S\) modulo \(N_\epsilon^3\); the four phases are coprime, so these congruences are independent, and independent residue conditions give no statement about the size of a board. A different use of extra structure does work for two-support words: the unit descents over \(\mathbf Q(\sqrt2)\) and \(\mathbf Q(i)\) of the heights and profile reports, which use the squares of the reflected row and not the common divisor.

## 2. Theorem A word by word: the 32 residual words of norm at most ten

### 2.1 What is computed

**Exact computation** from refereed statements. For a magnitude word \(q=(a,b,c)\) (left, middle, right) the four phases have \(C=b\pm a\pm c\), \(\Delta=\pm c\mp a\), \(\Sigma=\pm c\pm a\). For each word the script lists:

- **the phase of 2 and \(v_2(S)\)**, **the phase of 3 and \(v_3(S)\)**: at the two cusp places the relation reads \(C\,L(m)+\Delta\,O+\Sigma\,V=0\) with \(L(m)\) a unit, \(v_2(O)=s-1\), \(v_2(V)=2s-3\), \(v_3(O)=s\), \(v_3(V)=2s+1\) (**refereed elsewhere**: profile report, §2). So among
  \[ v_2(C),\quad s-1+v_2(\Delta),\quad 2s-3+v_2(\Sigma)\qquad(s=v_2(S)\ge3) \]
  the minimum occurs exactly twice (three 2-adic units do not cancel), and among \(v_3(C)\), \(s+v_3(\Delta)\), \(2s+1+v_3(\Sigma)\) (\(s=v_3(S)\ge1\)) at least twice. For \(C=0\) this is \(s=v_2(\Delta)+1\) with middle coefficient \(\equiv2\bmod4\), and \(v_3(\Delta)=s+1\). The first version used only the congruence modulo \(p^{2s}\), which is weaker when \(v_p(\Delta)\) is large;
- **the cross-place rigidity** of the theorem's \(\chi_{12}\) argument for coefficients of magnitude 1 or 3, which links the phase of 2 to the phase of 3;
- **a zero phase**: its factor divides \(4\Delta\); the odd part of \(\Delta\) is shown;
- **phases with \(|C|=2\)**: empty (Theorem A.3);
- **the other phases**: the candidate orders of the central mark modulo a unit prime \(p\), the divisors \(n\ge3\) of \(C\) (necessary conditions; the order modulo \(p^s\) can be larger, and no divisor, prime or valuation listed is claimed to be realised); and \(\sum C_\epsilon^2\) over these phases, the constant of Corollary 2.4.1.

[part2_words.py](part2_words.py) · [output](part2_words.out)

### 2.2 The table

| word | signed sums | 2: phase \(C\); \(v_2(S)\) | 3: phase \(C\); \(v_3(S)\) | zero phase: odd part of \(\Delta\) | empty phases | unit phases \(C\): central orders | \(\sum C^2\) |
|---|---|---|---|---|---:|---|---:|
| (0,5,1) | 6,6,4,4 | 4; 3 | 6; 1 | – | 0 | 4: {4}; 6: {3,6} | 104 |
| (2,3,5) | 10,6,0,−4 | −4; 3 | 6; 1 | 7 | 0 | 4: {4}; 6: {3,6}; 10: {5,10} | 152 |
| (2,5,3) | 10,6,4,0 | 4; 3 | 6; 1 | 1 | 0 | 4: {4}; 6: {3,6}; 10: {5,10} | 152 |
| (1,6,5) | 12,10,2,0 | 0; 3 | 12; 1 | 1 | 1 | 10: {5,10}; 12: {3,4,6,12} | 244 |
| (0,5,7) | 12,12,−2,−2 | 12; 3 | 12; 1 | – | 2 | 12: {3,4,6,12} | 288 |
| (1,0,7) | 8,6,−6,−8 | ±8; 3 | ±6; 1 | – | 0 | 6: {3,6}; 8: {4,8} | 200 |
| (1,7,6) | 14,12,2,0 | 12; 3 | 12; 1 | 5 | 1 | 12: {3,4,6,12}; 14: {7,14} | 340 |
| (2,5,7) | 14,10,0,−4 | −4; 3 | 0; 1 | 9 | 0 | 4: {4}; 10: {5,10}; 14: {7,14} | 312 |
| (3,4,7) | 14,8,0,−6 | 8; 3 | −6; 1 | 5 | 0 | 6: {3,6}; 8: {4,8}; 14: {7,14} | 296 |
| (3,7,4) | 14,8,6,0 | 8; 4 | 6; 1 | 1 | 0 | 6: {3,6}; 8: {4,8}; 14: {7,14} | 296 |
| (4,7,7) | 18,10,4,−4 | ±4; 3 | 18; 1 | – | 0 | 4: {4}; 10: {5,10}; 18: {3,6,9,18} | 456 |
| (6,1,7) | 14,2,0,−12 | −12; 3 | −12; 1 | 13 | 1 | 12: {3,4,6,12}; 14: {7,14} | 340 |
| (6,5,7) | 18,6,4,−8 | 4, −8; 3, 4 | 6, 18; 1, 2 | – | 0 | 4: {4}; 6: {3,6}; 8: {4,8}; 18: {3,6,9,18} | 440 |
| (1,3,8) | 12,10,−4,−6 | −4, 12; 3 | 12; 1 | – | 0 | 4: {4}; 6: {3,6}; 10: {5,10}; 12: {3,4,6,12} | 296 |
| (3,5,8) | 16,10,0,−6 | 16; 5 | −6; 1 | 11 | 0 | 6: {3,6}; 10: {5,10}; 16: {4,8,16} | 392 |
| (3,8,5) | 16,10,6,0 | 16; 4 | 6; 1 | 1 | 0 | 6: {3,6}; 10: {5,10}; 16: {4,8,16} | 392 |
| (5,3,8) | 16,6,0,−10 | 16; 5 | 6; 1 | 13 | 0 | 6: {3,6}; 10: {5,10}; 16: {4,8,16} | 392 |
| (1,9,2) | 12,10,8,6 | 8, 12; 3, 4 | 6, 12; 1 | – | 0 | 6: {3,6}; 8: {4,8}; 10: {5,10}; 12: {3,4,6,12} | 344 |
| (2,1,9) | 12,8,−6,−10 | 8, 12; 3, 4 | −6, 12; 1 | – | 0 | 6: {3,6}; 8: {4,8}; 10: {5,10}; 12: {3,4,6,12} | 344 |
| (4,5,9) | 18,10,0,−8 | −8; 4 | 18; 2 | 13 | 0 | 8: {4,8}; 10: {5,10}; 18: {3,6,9,18} | 488 |
| (4,7,9) | 20,12,2,−6 | 12, 20; 3 | −6, 12; 1 | – | 1 | 6: {3,6}; 12: {3,4,6,12}; 20: {4,5,10,20} | 580 |
| (4,9,5) | 18,10,8,0 | 8; 4 | 18; 2 | 1 | 0 | 8: {4,8}; 10: {5,10}; 18: {3,6,9,18} | 488 |
| (4,9,7) | 20,12,6,−2 | 12, 20; 3 | 6, 12; 1 | – | 1 | 6: {3,6}; 12: {3,4,6,12}; 20: {4,5,10,20} | 580 |
| (5,4,9) | 18,8,0,−10 | 8; 3 | 18; 2 | 7 | 0 | 8: {4,8}; 10: {5,10}; 18: {3,6,9,18} | 488 |
| (7,2,9) | 18,4,0,−14 | 0; 5 | 18; 2 | 1 | 0 | 4: {4}; 14: {7,14}; 18: {3,6,9,18} | 536 |
| (7,8,9) | 24,10,6,−8 | −8, 24; 3 | 6, 24; 1 | – | 0 | 6: {3,6}; 8: {4,8}; 10: {5,10}; 24: {3,4,6,8,12,24} | 776 |
| (7,9,8) | 24,10,8,−6 | 8, 24; 4 | −6, 24; 1 | – | 0 | 6: {3,6}; 8: {4,8}; 10: {5,10}; 24: {3,4,6,8,12,24} | 776 |
| (1,10,7) | 18,16,4,2 | 16; 3 | 18; 1 | – | 1 | 4: {4}; 16: {4,8,16}; 18: {3,6,9,18} | 596 |
| (3,5,10) | 18,12,−2,−8 | −8, 12; 3, 4 | 12, 18; 1, 2 | – | 1 | 8: {4,8}; 12: {3,4,6,12}; 18: {3,6,9,18} | 532 |
| (3,10,7) | 20,14,6,0 | 0; 3 | 6; 1 | 1 | 0 | 6: {3,6}; 14: {7,14}; 20: {4,5,10,20} | 632 |
| (5,3,10) | 18,8,−2,−12 | 8, −12; 3, 4 | −12, 18; 1, 2 | – | 1 | 8: {4,8}; 12: {3,4,6,12}; 18: {3,6,9,18} | 532 |
| (7,3,10) | 20,6,0,−14 | 20; 3 | 6; 1 | 17 | 0 | 6: {3,6}; 14: {7,14}; 20: {4,5,10,20} | 632 |

Where two phases or two values of \(s\) are listed, they are alternatives; the script keeps the consistent pairs.

### 2.3 Reading the table: what each word forces

**Proved here from Theorem A** (refereed) and the digits. For a board with a rank-two axis and one of these words, \(F_S=S/\prod_jg'_j\) factors as
\[
 F_S=2^{v_2(S)}\,3^{v_3(S)}\cdot b\cdot\prod_{\text{unit phases}}N_\epsilon^{\rm u},
\]
with \(v_2(S)\) and \(v_3(S)\) as in the table; \(b\) an odd number prime to 3 dividing the product of the odd parts of the nonzero \(C_\epsilon\) and of the zero phase's \(\Delta\); and \(N_\epsilon^{\rm u}\) a product of prime powers \(p^{v_p(S)}\), \(p\nmid6D\), at each of which the central mark has, modulo \(p\), an order in the listed set, and \(N_\epsilon^{\rm u}\mid B_{|C_\epsilon|}(P_i)\) for all three marks. Three examples:

- \((0,5,1)\): \(v_2(S)=3\) and \(v_3(S)=1\) exactly; every other prime power of \(F_S\) has central order 3, 4 or 6, so \([12]P_0\) reduces to the identity modulo the odd part of \(F_S\) prime to 3 (this is \(x([5]P)-x(P)=-\psi_4\psi_6/\psi_5^2\)).
- \((2,3,5)\): \(v_2(S)=3\) with 2 in the phase \(C=-4\); \(v_3(S)=1\) with 3 in the phase \(C=6\); the zero phase is \(1\) or \(7\); 7 cannot be a *good* unit prime there (three distinct nonzero squares modulo 7 are not in progression; referee), but it can divide both steps with all cells units (referee of Part 3: \(m=1\), \(D=7\), \(S=7u\), \(u\equiv2\bmod7\)); 5 can occur in the bounded part of the phase \(C=10\) to the first power; all other prime powers have central order in \(\{4\}\), \(\{3,6\}\) or \(\{5,10\}\) according to their phase.
- \((1,6,5)\): the phase \(C=2\) is empty, the zero phase carries exactly \(2^3\), and the two phases \(C=12\) and \(C=10\) carry \(\log F_S-3\log2\) between them.

For every word, Corollary 2.4.1 of the first report then reads \(2K_S\le(\sum C^2)\,h_{\min}+\log(64\cdot10)\), with \(\sum C^2\) from the last column: the smallest mark has \(\widehat h>(0.46L-6.5)/\sum C^2\), for instance \(0.0044L-0.06\) for \((0,5,1)\).

### 2.4 Which words are excluded at every height

**The implemented tests exclude none of the 32.** Every word has at least one joint choice of the phase of 2, the phase of 3 and the two valuations, and at least one phase with \(|C|\ge4\) to carry the mass. This was to be expected: the 32 had already passed the strengthened sieve, whose tests at 2 and 3 contain these digits. The table lists necessary conditions on the structure of \(F_S\). It does not show that the full exact data are compatible at every prime, and it does not test whether one and the same opposite step \(S\) can satisfy the conditions of all four phases together; that is the subject of [Part 3](PART3.md).

**Two-support words.** Three of the 32 have two-support: \((0,5,1)\), \((0,5,7)\), \((1,0,7)\). In the profile report's replay of the three-column unit descents over \(\mathbf Q(\sqrt2)\) and \(\mathbf Q(i)\) all three are among the survivors, each with a square boundary expression (**unrefereed elsewhere**, in progress). So the unit descents exclude none of these three either. The curve report announces an exclusion of \((0,5,1)\) at every height by Chabauty on a genus-five quotient (**unrefereed elsewhere**, pending write-up); nothing here contributes to it or depends on it. [Two-support descent output](../profiles/two-support-descent.out)

**What survives, exactly.** All 32 words, with the data of the table. In \(G_{\rm board}(\kappa)\) a word of norm \(\nu\) needs \(\kappa<0.1992\,\nu\) (§1.6).

### 2.5 Cross-checks

**Exact computation with an independent implementation.**

- Applied to all 20,349 single-axis survivors, the three-term tests remove 77 words at 2, 1,005 at 3, 1,079 together, and the rigidity for coefficients of magnitude 1 or 3 removes 10 more: 1,089 in all, among them \((1,4,5)\) and the three words \((1,3,2)\), \((1,3,4)\), \((3,1,4)\) below the norm-five floor. **All 14,663 residual words of the strengthened sieve pass**, as they must, since that sieve contains the same cusp test. (With the weaker congruences of the first version the counts were 0, 177 and 187; the referee's independent implementation reproduced those and all fields of the 32 rows.) [Referee's replay](../../reviews/squares-depth/part2_replay.py)
- The largest admissible \(v_2(S)\), \(v_3(S)\) found here never exceed the caps recorded in the profile report's table and are **strictly smaller for seven of the 32 words** (eight fields: \((1,0,7)\), \((3,4,7)\), \((3,8,5)\), \((4,7,7)\), \((5,4,9)\), \((7,8,9)\) at one prime, \((1,10,7)\) at both) **and for 3,276 of the 14,663**. Example: \((1,0,7)\) has \(v_2(S)=3\) exactly, cap 4.

## 3. Files, reproduction, evidence

~~~sh
nice -n 19 gp -q squares/depth/part2_counter.gp < /dev/null    # about 1 s: counter-family, 2-adic invariant, board tests
nice -n 19 gp -q squares/depth/part2_range.gp < /dev/null      # about 1 min
nice -n 19 gp -q squares/depth/part2_gcd.gp  < /dev/null       # seconds
nice -n 19 python3 -B squares/depth/part2_words.py --all       # seconds; standard library only
~~~

| Claim | Level |
| --- | --- |
| The unrestricted estimate (G) is false for \(\kappa<1\) | written proof by the referee with arithmetic replay ([review](../../reviews/squares-depth/REVIEW-PART2.md)); replayed here on four members; the referee's proof has not itself been reviewed |
| Theorem C with \(G_{\rm board}(\kappa)\), \(\kappa<23\sqrt3/40\); §1.6 | conditional deduction, independently refereed; inputs refereed (R1–R5, Theorem A) |
| \(G_{\rm board}(\kappa)\) | open; untestable on examples, since no board is known |
| Proposition 1.4 (the counter-family and its odd multiples contain no board pair) | written proof here, unrefereed; exact checks on four members and 720 dyadic boards |
| No rational central point for the four members, and for two doubled pairs | exact computation (eliminant of degree 10), unrefereed |
| Even multiples of the family | not covered |
| Estimate with \(\kappa=\tfrac12\) off an exceptional set; Corollary C′ | conditional on Vojta's conjecture for points of degree two; refereed as a conditional statement |
| The counter-family lies on the exceptional curve \([2]\Gamma\) (§1.5) | written proof here, unrefereed |
| §1.7 | numerical; statistics of arbitrary pairs, not of board pairs |
| §1.8 | literature: statements read by me or checked by the referee in the originals, as marked |
| §1.9 | written here, with the referee's repairs; a dead end with its reason |
| §2 table and cross-checks | exact computation from refereed statements; the 32 rows agree with the referee's independent implementation except \((3,8,5)\), corrected as the referee requires; regenerated table unrefereed |
| §2.4 on two-support words | relies on unrefereed work in progress elsewhere |

**Open.** \(G_{\rm board}(\kappa)\) for any \(\kappa<23\sqrt3/40\), or any unconditional substitute on the board pairs. The exceptional set of Vojta's conjecture on the blown-up surface, beyond the one curve identified. Whether an even multiple of a member of the counter-family can come from a board. Exclusion of any of the 32 words. The coupled test with one common \(S\) ([Part 3](PART3.md)).

**Suggested next steps.**

1. Referee Proposition 1.4 and the identification of the exceptional curve; both are short.
2. Classify the curves of \(E_1^2\) stable under \(-1\) with rational quotient through \(E[2]^2\) of small degree, and pull each back to the nine-squares surface: these are the places where a board could carry an abnormally large common divisor.
3. For the words of norm five and six, use the structure of §2.3 as side conditions in the curve-by-curve work.
