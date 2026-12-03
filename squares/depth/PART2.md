# Depth, part 2: the missing input made precise, and the words of norm at most ten

**Outcome.** (1) A conditional theorem with an explicit threshold: *if the common-divisor hypothesis \(G(\kappa)\) of §1.1 holds for one \(\kappa<0.9959\), then every primitive magic square of nine distinct squares with \(\log e>L_0\) has both axes of rank three* (Theorem C, proved here, unrefereed). Uniformity in the quadratic twist is needed, exactly in the form "constant at most \(\kappa\log n+O(1)\)". No unconditional result of that kind exists in the literature the referee and I could find, and one honest attempt to get it from complex multiplication stops for a reason stated in §1.7. (2) Theorem A, applied word by word to the 32 residual words of norm at most ten, **excludes none of them at every height**; it gives the exact valuations \(v_2(S)\), \(v_3(S)\), the phases of 2 and 3, the empty and bounded phases and the possible central orders of each word (§2). (3) The corrections to the first report required by its referee are made in [REPORT.md](REPORT.md) and listed in §0.

Labels as in the first report. Everything in §§1–2 is **unrefereed** unless a review is cited.

## 0. Corrections to the first report

All are applied in [REPORT.md](REPORT.md) by rewriting the affected statements. [Review](../../reviews/squares-depth/REVIEW.md)

| # | Defect found by the referee | Correction | Check |
| --- | --- | --- | --- |
| 1 | Corollary 1.2 claimed "depth of \([C]P_0\ge s+v_p(\Delta)\)" for \(v_p(\Delta)\le s+v_p(\Sigma f')\). False: a quartic term enters at \(4s\). | The range is \(v_p(\Delta)\le v_p(\Sigma)+\min(s+v_p(f'),3s)\) (referee, by the formal logarithm). Proposition 1(d) now gives the next order of the secant parameters, with quartic coefficient \(q_4\equiv-1/(8y_0^3)\) modulo \(f'\). | Prop. 1(d) modulo \(p^{5s}\) on 888 boards over \(\mathbf Z_p\) (106,560 coefficient pairs); the referee's two boards over \(\mathbf Z_{59}\) rebuilt from the referee's data (\(v(\Delta)=4\) and \(\Delta=0\)): depth 4 in both, where the first version predicted 5 and 7. [part2_range.gp](part2_range.gp) · [output](part2_range.out) |
| 2 | "Complete content of a relation" omitted precision and hypotheses. | Corollary 1.3 is now a converse at finite precision \(s\le K\le3s\) on the aligned branch; an exact relation says more; the results concern the content-adjusted step \(F_S\) only; the 9,668 numerically solved boards are a check, not a lifting theorem. | text |
| 3 | Kernel of reduction defined by \(v_p(z)>0\); dyadic end-to-end difference. | \(E^{(r)}=\{O\}\cup\{v_p(x)\le-2r\}\) on the stated integral model; at 2 the centre-to-end differences have depth \(s-1\), the end-to-end difference depth \(s\). | text |
| 4 | The semidefinite checker capped its short-vector box at 400 without reporting truncation. | The basis is Lagrange-reduced before enumeration, the box is complete, truncation is counted and reported as a separate verdict. | re-run on all 20,349 survivors: 20,349 feasible, 0 infeasible, 0 undecided, 0 truncated (largest box needed 167, cap 400) |
| 5 | The family table was described as the slack of the board inequality and as bounded. | It is the unit-part slack on two rational rows; values 20.10 to 24.21 for odd \(3\le q\le23\); not bounded (27.18 at \(q=53\), referee). | text |
| – | "Vacuous" and "cannot" in the opening and §3. | Replaced by the referee's narrower verdict: the trivial comparison cannot cut a mark in its height range; the size models gave no numerical exclusion on their stated sets; no impossibility theorem for depth arguments follows. | text |

Item 2 of this part (§2) uses only statements outside the disputed range: the congruence modulo \(p^{2s}\) for \(C\ne0\), the cubic congruence for \(C=0\) at 3 (which the referee confirmed), and the dyadic valuations (refereed).

## 1. The common-divisor hypothesis

### 1.1 Statement

For squarefree \(n\ge1\) let \(E_n:y^2=x^3-n^2x\). For \(R\in E_n(\mathbf Q)\setminus\{O\}\) write \(x(R)=a/b^2\) in lowest terms, \(b=B(R)\ge1\). For two such points let
\[
 g_n(R,R')=\prod_{p\nmid2n}p^{\min(v_p(B(R)),\,v_p(B(R')))}
\]
be the prime-to-\(2n\) part of \(\gcd(B(R),B(R'))\). Heights are canonical, \(\widehat h\sim h(x)/2\).

> **Hypothesis \(G(\kappa)\).** For every \(\varepsilon>0\) there is \(\gamma(\varepsilon)\ge0\) such that for every squarefree \(n\ge1\) and every two \(\mathbf Z\)-linearly independent rational doubles \(R,R'\in2E_n(\mathbf Q)\),
> \[ \log g_n(R,R')\ \le\ \varepsilon\big(\widehat h(R)+\widehat h(R')\big)+\kappa\log n+\gamma(\varepsilon). \]

Three remarks on the form. (i) There is no exceptional set: for rational points on these curves \(\mathbf Z\)-independence is the same as \(\mathbf Z[i]\)-independence (a Gaussian relation and its complex conjugate give integer relations), which is the only exception in Silverman's conditional theorem for a fixed curve (§1.6). (ii) The constant may grow with the twist, but at most like \(n^{\kappa}\). (iii) Only two values of \(\varepsilon\) are used below.

### 1.2 Theorem C

**Theorem C (proved here; conditional on \(G(\kappa)\)).** Assume \(G(\kappa)\) for some \(\kappa<\kappa_0:=0.46\cdot5\sqrt3/4=0.9959\ldots\). Then there is \(L_0=L_0(\kappa,\gamma)\), explicit below, such that no primitive magic square of nine distinct squares with \(\log e>L_0\) has an axis of rank two. With the refereed theorems (each axis has rank at least two; the two ranks are not both at most two), every such square has both axes of rank three.

**Refereed inputs.** \(e\ge65\). On a rank-two axis with primitive relation \(c\), \(\nu:=\|c\|_\infty\): (R1) \(K_S>0.23L\); (R2) \(\nu\ge5\); (R3) \(\nu<2H/(\sqrt3f(n))\), \(H=L+\tfrac12\log2\), \(n=\operatorname{sf}(D)\), \(f(n)=\tfrac14\log((b_n+1)^2+b_n^2)>\tfrac12\log(4n)\), hence \(\log n<4H/(\sqrt3\nu)\); (R4) \(\nu<0.652L+0.226\); (R5) \(h_i<H\). [Theorem §§3, 5](../THEOREM.md) · [Standalone review](../../reviews/squares-theorem/REVIEW.md) · [Heights report and its review](../../reviews/squares-sector23/REVIEW-PART2.md)

**From the first report (refereed).** Theorem A: \(F_S=\prod_\epsilon N_\epsilon\); a zero phase has \(N_\epsilon\mid4\Delta_\epsilon\), so \(N_\epsilon\le8\nu\); a nonzero phase has \(N_\epsilon=N_\epsilon^{\rm u}N_\epsilon^{\rm b}\) with \(N_\epsilon^{\rm b}\mid2C_\epsilon\), so \(N_\epsilon^{\rm b}\le6\nu\), and at every prime of \(N_\epsilon^{\rm u}\) (odd, prime to \(D\)) the points \(T_\pm^\epsilon\) and \([C_\epsilon]P_i\) have depth at least \(s_p\). Put \(U=\prod_{C_\epsilon\ne0}N_\epsilon^{\rm u}\). Then
\[
 0.46L<2K_S=\log F_S\le4\log(8\nu)+\log U .\tag{C1}
\]

*Proof of Theorem C.* \(E_D\) is isomorphic over \(\mathbf Q\) to \(E_n\) by \(x\mapsto x/k^2\), \(D=nk^2\); canonical heights are unchanged, and at primes not dividing \(2D\) so are the depths. All points below are rational doubles (differences and multiples of the marks, which have rational halves).

*Regime A: \(\nu\ge\nu_A:=\lceil16\kappa/(0.23\sqrt3)\rceil\) (\(=21\) for \(\kappa=\tfrac12\)).* For each nonzero phase, \(T_-^\epsilon,T_+^\epsilon\) are independent (they span a subgroup of finite index \(|C_\epsilon|\) in the rank-two marked lattice) and \(N_\epsilon^{\rm u}\mid g_n(T_-^\epsilon,T_+^\epsilon)\). By \(G(\kappa)\) with \(\varepsilon_A=1/160\),
\[ \log N_\epsilon^{\rm u}\le\varepsilon_A\big(\widehat h(T_-^\epsilon)+\widehat h(T_+^\epsilon)\big)+\kappa\log n+\gamma(\varepsilon_A). \]
By the parallelogram law, \(\sum_{\epsilon}\big(\widehat h(T_-^\epsilon)+\widehat h(T_+^\epsilon)\big)=4(h_-+2h_0+h_+)<16H\), the sum being over all four sign pairs. Summing over the nonzero phases and using (R3),
\[ \log U<0.1H+\frac{16\kappa}{\sqrt3\,\nu}H+4\gamma(\varepsilon_A)\le0.33H+4\gamma(\varepsilon_A). \]
With (C1) and (R4): \(0.13L<0.33\cdot\tfrac12\log2+4\gamma(\varepsilon_A)+4\log(5.3L+2)\). This fails for \(L>L_A\), the largest root of the corresponding equation.

*Regime B: \(5\le\nu<\nu_A\).* Let \(M=\operatorname{lcm}\{|C_\epsilon|:C_\epsilon\ne0\}\le M^*:=(3(\nu_A-1))^4/8\). Choose \(k\) with \(c_k\ne0\) and let \(i,j\) be the other two indices; \(P_i,P_j\) are independent. The points \(U_1=[M]P_i\), \(U_2=[M]P_j\) are independent rational doubles, and for **every** nonzero phase \([M]P_i=[M/C_\epsilon][C_\epsilon]P_i\) has depth at least \(s_p\) at each prime of \(N_\epsilon^{\rm u}\). The \(N_\epsilon\) are coprime, so \(U\mid g_n(U_1,U_2)\): one pair carries all four phase factors. By \(G(\kappa)\) with \(\varepsilon_B=\eta/(8M^{*2})\), \(\eta:=0.46-\tfrac4{5\sqrt3}\kappa>0\),
\[ \log U\le\varepsilon_BM^2(h_i+h_j)+\kappa\log n+\gamma(\varepsilon_B)<\tfrac\eta4H+\frac{4\kappa}{5\sqrt3}H+\gamma(\varepsilon_B), \]
using (R2), (R3). With (C1): \(\tfrac34\eta L<\gamma(\varepsilon_B)+4\log(8\nu_A)+0.2\). This fails for \(L>L_B:=\big(\gamma(\varepsilon_B)+4\log(8\nu_A)+0.2\big)/(0.75\eta)\).

So \(L_0=\max(L_A,L_B,\log65)\). \(\square\)

For \(\kappa=\tfrac12\): \(\nu_A=21\), \(\eta=0.229\), \(M^*=1.62\cdot10^6\), \(\varepsilon_B\approx1.1\cdot10^{-14}\).

### 1.3 What exactly is needed

**Proved here** (consequences of the two regimes).

1. **The threshold \(\kappa_0=0.9959\) is the ratio of two refereed constants**: the depth floor, \(2\cdot0.23\), against norm five with Hermite and the class floor, \(4/(5\sqrt3)=0.4619\). It is decided in regime B at \(\nu=5\). A word of norm \(\nu\) needs only \(\kappa<0.46\sqrt3\nu/4=0.199\,\nu\): norm five needs \(\kappa<0.996\), norm six \(\kappa<1.195\), norm ten \(\kappa<1.99\). If the three residual words of norm five are excluded separately, \(\kappa<1.195\) suffices.
2. **Uniformity over the twists is needed, in exactly this form.** A bound whose constant depends on \(E_n\) in an unspecified way is useless here, because the refereed estimates only give \(\log n<4H/(\sqrt3\nu)\), which allows \(n\) as large as \(e^{0.46}\). What is needed is \(\gamma(E_n)\le\kappa\log n+O(1)\) with \(\kappa<0.199\,\nu\).
3. **A single inequality, without "for every \(\varepsilon\)".** If \(\log g_n\le\theta(\widehat h+\widehat h)+\kappa\log n+\gamma\) holds for one pair \((\theta,\kappa)\) with \(16\theta+\tfrac{16}{5\sqrt3}\kappa<0.46\), that is \(34.8\,\theta+4.02\,\kappa<1\), regime A alone gives the theorem. Examples: \((\theta,\kappa)=(0.028,0)\), \((0,0.248)\), \((0.01,0.16)\). This form needs the hypothesis only for the four pairs \((T_-^\epsilon,T_+^\epsilon)\).
4. **Which pairs.** Only pairs of the two kinds in the proof are used: the aligned differences of the marks, and a common multiple of two marks. Both lie in a rank-two lattice generated by three rational doubles with abscissae in progression.
5. **Dependence on the depth floor.** With a floor \(K_S>xL\) in place of \(0.23\), the threshold is \(\kappa_0=2x\cdot5\sqrt3/4\).

### 1.4 Relation to Vojta's conjecture

**Conditional; derivation written here.** Let \(E_1:y^2=x^3-x\) and \(\widetilde X\) the blow-up of \(E_1\times E_1\) at the origin, with exceptional divisor \(\mathcal E\); \(K_{\widetilde X}=\mathcal E\). Vojta's conjecture for algebraic points of degree at most \(r\), with empty boundary divisor, states: for \(\varepsilon>0\) there is a proper closed \(Z\subset\widetilde X\) with \(h_{K}(P)\le d(P)+\varepsilon h_A(P)+O(1)\) for all \(P\notin Z\) of degree at most \(r\), where \(d(P)=[k(P):\mathbf Q]^{-1}\log|{\rm disc}\,k(P)|\). A pair of rational points \((R,R')\) on \(E_n\) is a point of degree two on \(E_1\times E_1\) (twist by \(\sqrt n\)), with \(d(P)\le\tfrac12\log(4n)\), \(h_A\ll\widehat h(R)+\widehat h(R')\), and \(h_{\mathcal E}(P)\ge\log g_n(R,R')-O(1)\): at a prime not dividing \(2n\) the local height of the exceptional divisor is the minimum of the two depths (Silverman's Example 5), and the remaining local terms are bounded below. So:

> Vojta's conjecture for \(\widetilde X\) and \(r=2\) gives \(G(\tfrac12)\) for all pairs outside an exceptional set \(Z_\varepsilon\).

Since \(\tfrac12<\kappa_0\), the proof of Theorem C applies to every board whose pairs avoid the exceptional sets (four maps in regime A, finitely many in regime B). Each of these maps from the nine-squares surface to \(E_1^2/\pm\) is dominant and generically finite, so the boards it sends into an exceptional set lie on finitely many curves of that surface, on which there are finitely many boards unless the curve has genus at most one (Faltings). Hence:

**Corollary C′ (conditional on Vojta's conjecture for \(\widetilde X\), points of degree at most two).** Outside finitely many curves of geometric genus at most one on the nine-squares surface, all but finitely many primitive magic squares of nine distinct squares have both axes of rank three.

**Caveat on its value.** Conjectures of the same family (Bombieri–Lang for the nine-squares surface, which is of general type) predict more: finitely many magic squares of squares outside finitely many curves of genus at most one. What the present formulation adds is that **one specific inequality on one fixed surface** (the blow-up of \(E_1^2\) at a point, equivalently a statement about rational points of the Kummer surface of \(E_1^2\) relative to the nodal curve over the origin and the branch locus) suffices for the rank statement, with an explicit threshold when no exceptional set is present. The exceptional set in the conditional statement is not determined. [Vojta's conjecture with the discriminant term, as stated in Levin, Conjecture 1](https://arxiv.org/abs/1011.6561) · [Silverman, Example 5 and Theorem 3](https://arxiv.org/abs/math/0407415) · [Bruin–Thomas–Várilly-Alvarado](https://arxiv.org/abs/1912.08908)

### 1.5 Small \(e\)

**Numerical.** Theorem C leaves \(\log e\le L_0\), and \(L_0\) is far beyond any search. The hypothesis needs \(\gamma(1/160)\) at least as large as the largest value of \(\log g_n-\tfrac1{160}(\widehat h+\widehat h)-\tfrac12\log n\) over actual pairs. On the 23 curves \(E_n\), \(n\le400\), for which PARI returns two generators, and the 1,426 independent pairs of doubles with coefficients at most two, that value is \(15.66\) (the common divisors are products of small primes at which many points reduce to the identity; \(1{,}295\) of the pairs have \(g_n>1\); the largest ratio \(\log g_n/(\widehat h+\widehat h)\) is \(0.24\), at heights below 60). With \(\gamma(1/160)\ge15.66\), regime A gives \(L_A\ge737\), that is \(e_0>10^{319}\). The refereed search range is \(e\le2^{18}\). So the conditional theorem is an asymptotic statement; a board of intermediate size would have to be excluded by other means. The probe is not evidence for \(G(\kappa)\) at large height. [part2_gcd.gp](part2_gcd.gp) · [output](part2_gcd.out)

### 1.6 Literature: what is known and what does not exist

**Published statements, checked by me where a source is linked as read, otherwise as reported by the referee.**

- **The conjecture for a fixed curve.** Silverman conjectures, for fixed independent \(P,Q\in E(\mathbf Q)\), \(\log\gcd(D_{nP},D_{nQ})\le\varepsilon n^2+O(1)\) (Conjecture 1(a) of the function-field paper, as reported by the referee). In *Generalized greatest common divisors, divisibility sequences, and Vojta's conjecture for blowups*, Monatsh. Math. 145 (2005), 333–350 (read): **Theorem 3**: if Vojta's conjecture holds for \(E^2\) blown up at \((O,O)\), then for every \(\varepsilon>0\) there is a proper closed \(Z_\varepsilon(E)\subset E^2\), a finite union of translates of proper algebraic subgroups, with \(\gcd(D_P,D_Q)\le(H(P)H(Q))^{\varepsilon}\) for all \((P,Q)\in E^2(\mathbf Q)\setminus Z\); **Example 2**: hence \(\gcd(D_{mP},D_{nQ})\le C\max(D_{mP},D_{nQ})^{\varepsilon}\) for independent \(P,Q\). All constants and exceptional sets depend on the fixed curve; the paper works over one number field and says nothing about uniformity in the curve or about points of bounded degree. [Silverman 2005](https://arxiv.org/abs/math/0407415) · [Silverman 2004](https://arxiv.org/abs/math/0402016)
- **The only unconditional case on a blown-up abelian surface that I found** is degenerate for our purpose: McKinnon, *Vojta's Main Conjecture for blowup surfaces*, Proc. Amer. Math. Soc. 131 (2003), Theorem 2.1 (read), proves Vojta's conjecture with \(D=0\) for split blow-ups of \(C\times C\) when \(C(k)\) is a module of **rank one** over \(\operatorname{End}_k(C)\). For the curves here over \(\mathbf Q(i)\) that means rank one over \(\mathbf Z[i]\), that is \(\operatorname{rank}E_n(\mathbf Q)=1\): every pair of rational points is then dependent, which is the exceptional case of Theorem 3. [McKinnon](https://www.math.uwaterloo.ca/~dmckinno/Papers/Vojta.Main.pdf)
- **Function fields.** Silverman, *Common divisors of elliptic divisibility sequences over function fields*, Manuscripta Math. 114 (2004), 431–446: the analogous boundedness is proved when \(j(E)\) is constant, in characteristic zero (and fails in characteristic \(p\)). Ghioca–Hsia–Tucker, Pacific J. Math. 295 (2018), prove a variant for independent sections of elliptic surfaces. Barroero–Capuano–Turchet extend this to split semiabelian varieties (Theorem 1.3, as reported by the referee). These bound divisors on the base curve; none is a number-field statement. [Ghioca–Hsia–Tucker](https://arxiv.org/abs/1703.01343) · [Barroero–Capuano–Turchet](https://arxiv.org/abs/2205.05562)
- **The multiplicative group, where the bound is a theorem.** Bugeaud–Corvaja–Zannier, Math. Z. 243 (2003), 79–84: \(\gcd(a^n-1,b^n-1)<\exp(\varepsilon n)\) for multiplicatively independent integers and large \(n\); Corvaja–Zannier (Monatsh. Math. 144 (2005)): \(\gcd(u-1,v-1)<\max(|u|,|v|)^{\varepsilon}\) for multiplicatively independent \(S\)-units outside finitely many exceptions (quoted as Theorem 1 in Silverman 2005); Levin, Invent. Math. 215 (2019), 493–533, in any number of variables. The proofs use the Subspace Theorem on \(S\)-unit points. [Bugeaud–Corvaja–Zannier](https://doi.org/10.1007/s00209-002-0449-z) · [Levin](https://doi.org/10.1007/s00222-018-0831-z)
- **Complex multiplication.** Streng's divisibility sequences for CM curves are indexed by ideals of the endomorphism ring and concern one point (strong divisibility, primitive divisors). Barańczuk–Naskręcki–Verzobio (J. Number Theory 2025, Theorem 1.1, as reported by the referee) concerns rank one among the projected coordinates. Neither bounds the common divisor of two independent points. [Streng](https://msp.org/ant/2008/2-2/ant-v2-n2-p04-p.pdf) · [Barańczuk–Naskręcki–Verzobio](https://doi.org/10.1016/j.jnt.2025.06.001)
- **Bounded degree.** Vojta's conjecture with the discriminant term is the standard form for points of bounded degree; Levin shows it cannot be extended to all algebraic points. I found no proved case for a blown-up abelian surface and points of degree two. [Levin, exceptional sets](https://arxiv.org/abs/1011.6561)

**What does not exist, as far as these searches go:** an unconditional bound \(\log\gcd(B(P),B(Q))\le\varepsilon(\widehat h(P)+\widehat h(Q))+O_E(1)\) for independent rational points on any fixed elliptic curve over a number field; any such bound with the constant controlled over quadratic twists; any special result for rational doubles, for a fixed rank-two lattice, or for the CM curves \(E_n\). A search of this kind supports "no known general bound of the required strength", not a claim about every special case.

### 1.7 One attempt to use complex multiplication, and where it stops

**Proved here (the three computations); the conclusion is a dead end with its reason.**

*(i) The Gaussian lattice.* Let \(\Lambda_\epsilon=\mathbf ZT_-+\mathbf ZT_+\). Over \(\mathbf Q(i)\) the group \(\mathbf Z[i]T_-+\mathbf Z[i]T_+\) has rank four and all its points reduce to the identity modulo \(N_\epsilon\). But \([i]\) is an isometry of \(\widehat h\) which commutes with reduction, and complex conjugation fixes \(T_\pm\) and negates \([i]T_\pm\), so \(\langle T,[i]T'\rangle=0\): the Gaussian lattice is the orthogonal sum of two isometric copies of \(\Lambda_\epsilon\). Its minimum, and every packing bound, is that of \(\Lambda_\epsilon\). No gain.

*(ii) An auxiliary-function argument.* Let \(R_1,\dots,R_k\) be distinct points, all in the kernel of reduction modulo \(N\), with \(R_1+\dots+R_k\ne O\). The determinant of a basis of \(L(kO)\) at these points is nonzero, is a rational number whose denominator divides \(\prod B(R_j)^k\), and is divisible by \(N^{k(k-1)/2}\) after clearing it (a Vandermonde factor in the formal parameters). Comparing with its size gives
\[ \tfrac{k(k-1)}2\log N\ \le\ k\sum_{j\le k}\widehat h(R_j)+O_k(1+\log D), \]
that is \(\log N\le\frac2{k-1}\sum_{j\le k}\widehat h(R_j)+\dots\). This is never better than the trivial \(\log N\le\min_j\widehat h(R_j)\), because \(\sum_{j\le k}\widehat h(R_j)\ge k\min\). The method needs many points of small height in one residue class; a finitely generated group has only \(O(X)\) points of height at most \(X\) in rank two (\(O(X^2)\) with the Gaussian copy), not exponentially many.

*(iii) Splitting of primes.* For an inert prime \(p\equiv3\bmod4\) the group of doubles modulo \(p\) is cyclic of order \((p+1)/4\), so a unit prime of phase \(\epsilon\) satisfies \(p\equiv-1\bmod4d\) for a divisor \(d\ge3\) of \(C_\epsilon\); for a split prime the order divides a norm from \(\mathbf Z[i]\). These restrict the residue classes of the primes of each phase, not their size.

*Where it stops.* The multiplicative proofs work because \((a^n,b^n)\) is an \(S\)-unit point and a large common divisor produces a small linear form in \(S\)-units. A multiple of a point of an elliptic curve is not an \(S\)-integral point of anything of bounded height, with or without complex multiplication; the endomorphism \([i]\) preserves both the height and the depth filtration, so it produces no new inequality. The factor \(3m^2-D^2\) of the second digit determines digits of \(S\) modulo \(N_\epsilon^3\); the four phases are coprime, so these congruences are independent and I found no size statement in them. A different use of extra structure does work for two-support words: the unit descents over \(\mathbf Q(\sqrt2)\) and \(\mathbf Q(i)\) of the heights and profile reports, which use the squares of the reflected row and not the common divisor.

## 2. Theorem A word by word: the 32 residual words of norm at most ten

### 2.1 What is computed

**Exact computation** from refereed statements. For a magnitude word \(q=(a,b,c)\) (left, middle, right) the four phases have \(C=b\pm a\pm c\), \(\Delta=\pm c\mp a\), \(\Sigma=\pm c\pm a\). For each word the script lists:

- **the phase of 2 and \(v_2(S)\)**: the phases and the \(s\ge3\) with [\(C\ne0\): \(v_2(\Delta)<s-2\) and \(v_2(C)=s-1+v_2(\Delta)\), or \(v_2(\Delta)\ge s-2\) and \(v_2(C)\ge2s-3\)] or [\(C=0\): middle \(\equiv2\bmod4\), odd endpoints, \(s=v_2(\Delta)+1\)];
- **the phase of 3 and \(v_3(S)\)**: [\(C\ne0\): \(v_3(\Delta)<s\) and \(v_3(C)=s+v_3(\Delta)\), or \(v_3(\Delta)\ge s\) and \(v_3(C)\ge2s\)] or [\(C=0\): \(v_3(\Delta)=s+1\)];
- **the cross-place rigidity** of the theorem's \(\chi_{12}\) argument for coefficients of magnitude 1 or 3, which links the phase of 2 to the phase of 3;
- **a zero phase**: its factor divides \(4\Delta\); the odd part of \(\Delta\) is shown;
- **phases with \(|C|=2\)**: empty (Theorem A.3);
- **the other phases**: the possible orders of the central mark modulo a unit prime, the divisors \(n\ge3\) of \(C\); and \(\sum C_\epsilon^2\) over these phases, the constant of Corollary 2.4.1.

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
| (3,8,5) | 16,10,6,0 | 16; 3, 4 | 6; 1 | 1 | 0 | 6: {3,6}; 10: {5,10}; 16: {4,8,16} | 392 |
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
with \(v_2(S)\) and \(v_3(S)\) as in the table; \(b\) an odd number prime to 3 dividing the product of the odd parts of the nonzero \(C_\epsilon\) and of the zero phase's \(\Delta\); and \(N_\epsilon^{\rm u}\) a product of prime powers \(p^{v_p(S)}\), \(p\nmid6D\), at each of which the central mark has order in the listed set and \(N_\epsilon^{\rm u}\mid B_{|C_\epsilon|}(P_i)\) for all three marks. Three examples:

- \((0,5,1)\): \(v_2(S)=3\) and \(v_3(S)=1\) exactly; every other prime power of \(F_S\) has central order 3, 4 or 6, so \([12]P_0\) reduces to the identity modulo the odd part of \(F_S\) prime to 3 (this is \(x([5]P)-x(P)=-\psi_4\psi_6/\psi_5^2\)).
- \((2,3,5)\): \(v_2(S)=3\) with 2 in the phase \(C=-4\); \(v_3(S)=1\) with 3 in the phase \(C=6\); the zero phase is \(1\) or \(7\) (and if 7 is a unit prime there, \(v_7(S)=1\) and \(7\nmid3m^2-D^2\)); 5 can occur in the bounded part of the phase \(C=10\) to the first power; all other prime powers have central order in \(\{4\}\), \(\{3,6\}\) or \(\{5,10\}\) according to their phase.
- \((1,6,5)\): the phases \(C=2\) and \(C=0\) are empty or bounded, the prime 2 lies in the zero phase with \(v_2(S)=3\), and all the mass \(K_S>0.23L\) sits in the two phases \(C=12\) and \(C=10\).

For every word, Corollary 2.4.1 of the first report then reads \(2K_S\le(\sum C^2)\,h_{\min}+\log(64\cdot10)\), with \(\sum C^2\) from the last column: the smallest mark has \(\widehat h>(0.46L-6.5)/\sum C^2\), for instance \(0.0044L-0.06\) for \((0,5,1)\).

### 2.4 Which words are excluded at every height

**None of the 32 is excluded by Theorem A and the digits.** Every word has at least one consistent choice of the phase of 2, the phase of 3 and the two valuations, and at least one phase with \(|C|\ge4\) to carry the mass. This was to be expected: the 32 had already passed the strengthened sieve, whose tests at 2 and 3 contain these digits. Theorem A constrains the *structure* of \(F_S\) for each word; it produces no contradiction, because the local data of §2.3 are compatible at every prime separately and the global inequality built from them is a comparison of sizes (first report, §3).

**Two-support words.** Three of the 32 have two-support: \((0,5,1)\), \((0,5,7)\), \((1,0,7)\). In the profile report's replay of the three-column unit descents over \(\mathbf Q(\sqrt2)\) and \(\mathbf Q(i)\) all three are among the survivors, each with a square boundary expression (**unrefereed elsewhere**, in progress). So the unit descents exclude none of these three either. The curve report announces an exclusion of \((0,5,1)\) at every height by Chabauty on a genus-five quotient (**unrefereed elsewhere**, pending write-up); nothing here contributes to it or depends on it. [Two-support descent output](../profiles/two-support-descent.out)

**What survives, exactly.** All 32 words, with the data of the table. In Hypothesis \(G(\kappa)\) the word of norm \(\nu\) needs \(\kappa<0.199\,\nu\) (§1.3).

### 2.5 Cross-checks

**Exact computation with an independent implementation.**

- Applied to all 20,349 single-axis survivors, the 3-adic digits remove **177**, the number found by the profile report for the extra zero-sum digit at 3; the 2-adic digits remove none; the rigidity for coefficients of magnitude 1 or 3 removes 10 more. The 187 removed include \((1,4,5)\) and the three words \((1,3,2)\), \((1,3,4)\), \((3,1,4)\) below the norm-five floor. All 14,663 residual words of the strengthened sieve pass.
- The exact sets of \(v_2(S)\), \(v_3(S)\) found here are contained in the caps recorded in the profile report's table and are **strictly smaller for 8 of the 32 words and 3,276 of the 14,663**: the caps there come from \(2^{s-1}\mid C\) and \(3^s\mid C\), the sets here from the second digit \(v_p(C)=s+v_p(\Delta)\) (resp. \(s-1+v_2(\Delta)\)). Example: \((1,0,7)\) has \(v_2(S)=3\) exactly, cap 4.

## 3. Files, reproduction, evidence

~~~sh
nice -n 19 gp -q squares/depth/part2_range.gp < /dev/null      # about 1 min
nice -n 19 gp -q squares/depth/part2_gcd.gp  < /dev/null       # seconds
nice -n 19 python3 -B squares/depth/part2_words.py --all       # seconds; standard library only
~~~

| Claim | Level |
| --- | --- |
| Theorem C and §1.3 | written proof here, unrefereed; inputs refereed (R1–R5, Theorem A) |
| Hypothesis \(G(\kappa)\) | open; conditional on Vojta's conjecture for a blown-up abelian surface and points of degree two, outside an undetermined exceptional set (§1.4, derivation written here, unrefereed) |
| Corollary C′ | conditional; written here, unrefereed |
| §1.5 | numerical |
| §1.6 | literature: statements read by me or reported by the referee, as marked |
| §1.7 | written here, unrefereed; a dead end with its reason |
| §2 table and cross-checks | exact computation from refereed statements; independent agreement with the profile report on the count 177 and on all 14,663 residual words |
| §2.4 on two-support words | relies on unrefereed work in progress elsewhere |

**Open.** Hypothesis \(G(\kappa)\) for any \(\kappa<1\), or any unconditional substitute for the specific pairs of §1.3.4. Exclusion of any of the 32 words (apart from the announced \((0,5,1)\)). A test that uses the digits of one common \(S\) across the four phases.

**Suggested next steps.**

1. Referee Theorem C; it is one page.
2. The hypothesis is a statement about rational points of the Kummer surface of \(E_1\times E_1\); it may be worth asking whether the rational structure peculiar to boards (the halves, the nine squares) confines the pairs \((T_-^\epsilon,T_+^\epsilon)\) to a subvariety on which more is known.
3. For the words of norm five and six, use the exact structure of §2.3 as side conditions in the curve-by-curve work: \(v_2(S)=3\), \(v_3(S)=1\), and the central order of every other prime of \(F_S\).
