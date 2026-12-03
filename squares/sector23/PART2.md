# Both axes have rank at least two. The remaining height and sign conditions

**Written proof, independently refereed twice.** Divide the nine roots of a magic square of distinct integer squares by their gcd and let \(e\) be the resulting central root. Normalize \(\widehat h\sim\tfrac12 h(x)\) and \(\langle P,P\rangle=\widehat h(P)\). On each axis the two marks of largest canonical height have Gram determinant greater than \(5(\log e)^2/48\). In particular **rank one is impossible on either axis**, with no assumption on the other and no primitive-divisor theorem. If an axis has rank two, the opposite Gram has least eigenvalue greater than \((\log e)/200\). The primitive relation on the deficient axis has sup-norm less than \(0.652\log e+0.226\). For a relation supported on two marks the bound improves to \(2\sqrt{(\log e+\tfrac12\log2)/\log1201}\). Rank is invariant under scaling the roots, so the rank conclusions apply before primitivization. These bounds use the elementary class floor \(f(n)\) and the common-depth floor; the Voutier–Yabuta estimate mentioned in §2 is optional. [First referee report](../../reviews/squares-sector23/REVIEW-PART2.md) · [Second referee and rewritten proof of §§1–3](../../reviews/squares-rank-floor-second/REVIEW.md)

**Proved here / open.** Section 4 gives a necessary and sufficient prime-factor test for a profile to fit the signed Gram formula at supplied heights, depths and real terms. Section 5 gives an unbounded family of six-square configurations with actual integer contents and depths, an exact relation \((0,q,-1)\), and a positive definite opposite Gram over \(\overline{\mathbf Q}\). It passes any *prescribed finite* set of local square tests along a subsequence. Section 6 shows exactly where this family fails the stronger single-sign-per-prime test. For a genuine rational board the three reflected entries must be rational squares. Section 7 gives their equations on one explicit curve per two-support profile. **Open:** exclusion of \((2,3)\), including on those curves. The three-support profiles remain as well.

## 1. A two-by-two minor on each axis

**Refereed elsewhere.** Use \(m=e^2>D+S>0,\ (m,D,S)=1\), cells \(C_{ij}=m+iS+jD\) with \(i,j=-1,0,1\), \(M_i=m+iS,\ N_j=m+jD,\ g_i=(M_i,D),\ g'_j=(N_j,S)\). The positive square contents on each axis are pairwise coprime and \(g_i g'_j\mid C_{ij}\). Write \(F_D=D/\prod g_i,\ K_D=\tfrac12\log F_D\), and transpose for \(S\). Set \(L=\log e,\ H=L+\tfrac12\log2\). Use \(\widehat h\sim h(x)/2\), \(G_{ij}=\langle P_i,P_j\rangle,\ h_i=G_{ii}\) on \(E_D:y^2=x^3-D^2x\), and \(k_j=\widehat h(Q_j)\) on \(E_S\). The inputs are \(e\ge65,\ 24\mid D,S,\ h_i<H,\ \sum h_i>2L+K_D\), and
\[
 |G_{ij}|\le K_S/2+\tfrac14\log(6m/S)-\tfrac16\log2.
\]
Every mark is a rational double, and the lattice of rational doubles is torsion-free. These inputs are independent of either marked rank. [Theorem §§1–2 and 5](../THEOREM.md) · [Standalone referee](../../reviews/squares-theorem/REVIEW.md) · [Comparison of the reordered theorem](../../reviews/squares-theorem/REVIEW-REORDERED.md) · [Gram referee](../../reviews/squares-gram/REVIEW.md)

**Proved here.** Substitution of \(K_S\) cancels \(S\). Thus every off-diagonal has absolute value at most
\[
 \tfrac12L+\tfrac14\log6-\tfrac16\log2-\tfrac14\log\prod_jg'_j
 <\tfrac7{12}L .
\]
Indeed \(\tfrac14\log6-\tfrac16\log2=\tfrac1{12}\log54<L/12\) by the primitive centre floor \(e\ge65\). Order the heights \(A\ge B\ge C\). Then \(A>2L/3,\ A<H<4L/3,\ B>(2L-A)/2\). The concave quadratic \(A(2L-A)/2\) is \(4L^2/9\) at both endpoints \(2L/3,4L/3\). Consequently the largest-height pair has
\[
 AB-G_{AB}^2>\big(4/9-49/144\big)L^2=5L^2/48 .
\]
Here \(G_{AB}\) denotes the pairing of the selected marks. Transposition proves the assertion on both axes. With the refereed two-axis theorem the only remaining patterns are \((2,3),(3,2),(3,3)\). Heard's independent rank-one result uses primitive divisors. No assertion from the preceding sector count is needed in this report. [Heard, Theorem 1.1](https://github.com/rheard/magic-squares-rank-one/blob/main/paper/rank1-exclusion.pdf) · [Scope of the earlier argument](../REPORT.md#4-rank-and-programme-b)

**Numerical.** Both top minors pass this test on each of the three six-square controls in §5. Their ranks are computed over a number field. No nine-distinct-square board is available for a direct numerical test.

## 2. Absolute coefficient and profile bounds

**Refereed elsewhere.** In rank two let \(c\) be the primitive kernel generator, \(n=\operatorname{sf}(D)\), \(b_n=4n(6/\gcd(6,n))^2\), \(f(n)=\tfrac14\log((b_n+1)^2+b_n^2)\). The minimum positive height \(\mu\) in the marked lattice satisfies \(\mu\ge\max(K_D,f(n),4L_{\rm VY}(n))\). The covolume comparison gives \(\|c\|_\infty\le 2\max h_i/(\sqrt3\,\mu)\). Every primitive board relation has even coefficient sum, and in rank two its norm is **at least** five. [Height and lattice audit](../../reviews/squares-gram/REVIEW.md) · [Norm-five and duplication floor audit, §5](../../reviews/squares-theorem/REVIEW.md) · [Voutier–Yabuta](https://doi.org/10.1142/S1793042113500176)

**Proved here.** The suggested bound \(1.34L+0.5\) is valid. Four times the half-point Voutier–Yabuta floor is \(\tfrac12\log n+\tfrac54\log2\) for even \(n\), and \(\tfrac12\log n+\tfrac94\log2\) for odd \(n\). Even discarding \(\tfrac12\log n\) gives the coefficients \(8/(5\sqrt3\log2)\) and \(4/(5\sqrt3)\). More directly \(b_n\ge24\): for \(d=\gcd(6,n)\) one has \(b_n=144(n/d)/d\). Hence for **every** rank-two axis
\[
 5\le\|c\|_\infty<\frac{8H}{\sqrt3\log1201}<0.652L+0.226.                 \tag{1}
\]
The rational enclosures give \(8/(\sqrt3\log1201)<0.651370\) and \(4\log2/(\sqrt3\log1201)<0.225748\), certifying both rounded coefficients. [Exact certificate, B3–B4](../../reviews/squares-rank-floor-second/constants_exact.py)

**Proved here, a test depending on the direction of the row.** For any \(z\in\mathbf Z^3\setminus\mathbf Z c\) and real \(t\),
\[
 \max(K_D,f(n))\le\mu\le\widehat h\big(\textstyle\sum z_iP_i\big)
       \le(\max h_i)\,\|z-tc\|_1^2.                                       \tag{2}
\]
The last step is the triangle inequality after passing to the real height space where \(c\) vanishes. For a given \(z\), the minimum in \(t\) is attained at one of the \(z_i/c_i\) with \(c_i\ne0\), by piecewise linearity. In particular a row \(qv+w\) with \(v\notin\mathbf Zc\) requires \(q^2\mu\le (\max h_i)\|w\|_1^2\). If the row has support two, write its coprime nonzero magnitudes as \(a,b\). Up to signs the two points are \([b]R,[a]R\) for a nonzero \(R\) in the generated group, by Bézout. Thus with \(q=\max(a,b)\)
\[
 q^2\max(K_D,f(n))\le q^2\widehat h(R)\le\max h_i<H.                     \tag{3}
\]
More generally \(\gcd(c_i,c_j)^2\mu\le h_k\) for the complementary index \(k\) when the gcd is positive: primitivity and the relation put \(P_k\) in that multiple of the marked lattice.

**Proved here, zero signed sum.** A primitive full-support word admitting a zero signed sum gives a similar improvement \(q^2\mu<4H\). Orient it as \((a,-a-b,b)\); then \(a(P_--P_0)=-b(P_+-P_0)\), with \(\gcd(a,b)=1\). The three differences are, up to sign, \(aW,bW,(a+b)W\) for one nonzero lattice vector \(W\). Every difference has length at most \(2\sqrt{\max h_i}\). This also follows from the affine-line argument in the refereed shared-prime estimate. [Theorem §3 and its review](../../reviews/squares-theorem/REVIEW.md)

**Numerical.** On five triples \(A,B,2A+qB\) of rational doubles on \(E_{34}\), \(3\le q\le7\), the replay verifies the relation, the coefficient floor using \(f(34)\), and all three inverse pairing identities in §4. On the genuine pair in each §5 control it checks (3). Its quadratic dependence on \(q\) is attained in order of magnitude there.

## 3. Crossing heights and the spectrum on the independent axis

**Proved here.** \(\widehat h(P_i)\ge\tfrac12\log(M_i/g_i)\) and its transpose give
\[
 h_i+k_j\ \ge\ \tfrac12\log\frac{M_iN_j}{C_{ij}}\
 \begin{cases}
 \ge L,&ij\ge0,\\
 > L-\tfrac12\log2,&ij<0 .
 \end{cases}                                                              \tag{4}
\]
Indeed \(M_iN_j=mC_{ij}+ijSD\). For \((i,j)=(-1,1)\), \(M_i>D,\ N_j>m,\ C_{ij}=M_i+D<2M_i\); transpose for the other case. The weaker inequality for every pair was already recorded from height reconstruction. [Earlier crossing estimate, §1](../exceptional/PART2.md) · [Height comparison referee](../../reviews/squares-theorem/REVIEW.md)

**Proved here.** If the \(D\)-axis has rank two, then
\[
 K_S>0.23L,\qquad K_D<2H/(5\sqrt3),\qquad G_S\succ (L/200)I_3 .          \tag{5}
\]
The first bound is refereed, the second is the norm-five bound and the lattice minimum. For the third, normalize by \(L\). The opposite diagonal cap is \(13/12\), its lower bound is \(23/100\) from \(K_S\), and its trace exceeds \(2+23/100\). The uniform off-diagonal cap is \(19/125+K_D/(2L)<139/500\) from the refereed step estimate \(\beta(e)\le19/125\) for \(e\ge24\), since \(13/(60\sqrt3)<63/500\). For \(b=139/500\) the reciprocal test \(b\sum_i(d_i+b)^{-1}<1\) ensures positive definiteness with diagonals \(d_i\). After subtracting \(1/200\) from each diagonal the maximum under these bounds occurs at the permutation of
\[
 (u,v,w)=(23/100,\ 11/12,\ 13/12)-(1,1,1)/200.
\]
To see this, reduce the trace to its lower bound and maximize the convex sum at a vertex of the diagonal box on that plane. Two coordinates at the same endpoint would put the third outside the box. Now \(uvw-b^2(u+v+w+2b)=7039161/10^9>0\). This proves the claimed eigenvalue margin on the *entire* one-axis sector. [Refereed spectral and depth inputs](../../reviews/squares-theorem/REVIEW.md) · [Earlier shifted test at smaller own depth](../effective/PART3.md#2-step-classes-relation-coefficients-and-the-opposite-lattice)

**Numerical.** Both complete crossing pairs in Bremner's seven-square configuration (\(e=425\)) obey (4). In the three §5 controls all nine pairs obey (4), and the smallest eigenvalue of \(G_S/L\) is greater than \(0.98\) in each.

**Proved here, limit of this estimate.** A positive lower bound on the opposite spectrum is compatible with \(K_D/L\to0\), as §5 demonstrates with actual contents and algebraic marks.

## 4. Exact feasible region of the single-sign Gram model

**Proved here using the refereed signed formula.** Fix admissible integer input \(e,D,S\), computing the six contents by gcd. Impose \(m>D+S,\ \gcd(m,D,S)=1,\ 24\mid D,S\), distinct cells, square contents, crossing divisibilities and (1)–(5) where applicable. These are inexpensive necessary conditions. What follows describes *exactly the remaining signed-pairing feasibility at specified inputs*, including prime-power granularity. For a relaxation one allows a sign choice at each prime. For rational marks with fixed ordinates their actual residues fix those signs. The arguments in this section use the real height correction; it cannot be replaced by an arbitrary bounded error in an exact test. [Odd and dyadic sign formula, §3](../REPORT.md#3-exact-height-and-local-gram-entries) · [Sign audit](../../reviews/squares-gram/REVIEW.md)

**Refereed elsewhere / convention for this test.** On positive board data the supplied diagonals themselves are \(h_i=\tfrac12\log(M_i/g_i)+\xi(M_i/D)\), where the positive real duplication series has tail at most \(4^{-k}\log(2)/3\) after \(k\) terms. The real signs of the three ordinates are fixed before evaluating the pair corrections. When both systems are tested with a joint restriction on local signs, require the recovered assignments on both sides to form an allowed pair at every shared prime. [Duplication series and pair formulas](../THEOREM.md#canonical-heights-and-the-gram-estimates) · [Referee](../../reviews/squares-gram/REVIEW.md)

**Unrefereed construction / comparison proved here.** The previous leading-order example has kernel \((u,u+1,u+2)\), \(G_D=(21L/20)(I-cc^{\mathsf T}/\|c\|^2)\), \(K_D/L\to0\), \(K_S/L\to4/5\). Taking odd \(u\asymp L^{1/4}\) makes its sum even and its norm fall within (1). Its marked minimum is at least \(21L/(20\|c\|^2)\) by the integer cross product; its limiting cross-height sums are \(7/10+29/30>1\) in units of \(L\). Thus the new size and crossing tests alone leave this full-support example intact. Its four *real* phase weights are not prime-factor certificates. [Original construction](../effective/PART3.md#2-step-classes-relation-coefficients-and-the-opposite-lattice) · [Audit](../../reviews/squares-22/REVIEW-PART3.md)

**Proved here, full support.** For specified diagonals and \(c_1c_2c_3\ne0\), the only possible off-diagonals for \(Gc=0\) are
\[
 2G_{ij}=\frac{c_k^2h_k-c_i^2h_i-c_j^2h_j}{c_i c_j}\quad(\{i,j,k\}=\{1,2,3\}).
                                                                            \tag{6}
\]
This follows by squaring \(c_iP_i+c_jP_j=-c_kP_k\) in the real height space. The resulting Gram has rank two and is positive semidefinite exactly when the three lengths \(|c_i|\sqrt{h_i}\) form a strict triangle: its side vectors give a realization, and collinearity gives equality in a triangle inequality. If \(c_k=0\), require \(c_i^2h_i=c_j^2h_j,\ G_{ij}=-c_i h_i/c_j,\ c_iG_{ik}+c_jG_{jk}=0\), with \(h_i h_k>G_{ik}^2\). These equations characterize the rank-two Gram also in this case.

**Proved here, the four factors.** For each edge subtract from the proposed \(2G_{ij}\) its real contribution \(R_{ij}=A_{\infty,ij}+(\xi(P_i+P_j)-\xi(P_i-P_j))/2\), and its dyadic contribution \(-\epsilon_{2,i}\epsilon_{2,j}(v_2(S)-2+v_2(i-j))\log2/2\), to obtain \(Z_{ij}\). Use the actual formulas from §2 of the theorem with the chosen real ordinates. Put \(N=F_S/2^{v_2(F_S)},\ W=\tfrac12\log N\). For each of the four triples \(\epsilon=(1,\pm1,\pm1)\) form
\[
 N_\epsilon=\exp\!\left[\tfrac12\left(W-\sum_{i<j}\epsilon_i\epsilon_j Z_{ij}\right)\right].       \tag{7}
\]
The necessary and sufficient condition on the **odd** contributions is that these are pairwise coprime positive integers of product \(N\), with each prime assigned to an allowed phase if its local residues are prescribed. Indeed at an odd \(p\) the entire atom \(w_p=v_p(F_S)\log p/2\) contributes \(-\epsilon_i\epsilon_j w_p\) to each edge. The all-ones column and the three pair-product columns are mutually orthogonal in the four phases. Inversion gives \(\tfrac12\log N_\epsilon=(W-\sum\epsilon_i\epsilon_j Z_{ij})/4\). Conversely assigning all the prime powers of \(N_\epsilon\) to that phase recovers every \(Z_{ij}\). With one coefficient zero one can equivalently run through the whole-prime assignments and check the linear condition in place of solving for the free edge. Apply the transposed formula and its spectral test to the opposite axis. This decision criterion is finite in the phase assignments at a given board input; exact comparisons involving the archimedean terms are mathematical conditions, without a claim about a numerical equality oracle.

**Proved here, incorporating all lattice minima.** Complete the primitive \(c\) to a unimodular matrix \((u,v,c)\). The positive binary matrix \(B=(u,v)^{\mathsf T}G(u,v)\) represents the exact marked height on \(\mathbf Z^3/\mathbf Zc\). To impose a minimum \(M_*=\max(K_D,f(n),4L_{\rm VY}(n))\), it suffices to check \(z^{\mathsf T}Bz\ge M_*\) on nonzero integer vectors with \(\|z\|_2^2<M_*/\lambda_{\min}(B)\); all other vectors satisfy it automatically. Use \(G_S\) and its own \(M_*\) in dimension three. This supplies a finite test even for a profile close to a short rational direction, where checking the individual diagonals can miss the shortest lattice vector.

**Exact round-trip computation.** The replay inverts (7) using fourth powers and rational edge products \(\exp(-2Z_{ij})\). Direct assignment of signs to primes in the same file verifies all 256 certificates on \(3^2,5,7^3,11^2\) and 343 further edge triples. Splitting \(3^2\) into two factors of 3 passes the real nonnegativity test and fails the whole-prime test. [Replay](phase_factors.py)

## 5. An unbounded two-support family with genuine depths

**Proved here.** For every finite set of rational primes \(\mathcal P\) there are infinitely many positive integral additive grids with the following properties. Six entries are integer squares, all nine are squares over each \(\mathbf Q_p\) for \(p\in\mathcal P\), and the contents and depths are their actual integer gcd and valuation data. The six algebraic marks have ranks \((2,3)\), the two specified rational marks satisfy \(P_+=qP_0\) for unbounded odd \(q\), and
\[
 L=q^2\widehat h(P_0)+O(1),\qquad K_D=\tfrac12\log4896,\qquad K_S=L+O(1).                         \tag{8}
\]
Only the middle and one outer row are asserted globally square. The heights here use the absolute canonical height on the indicated curves over \(\overline{\mathbf Q}\). In particular (8) demonstrates the limits of the scalar inequalities and of any fixed set of profile primes. It makes no claim that a single \(q\) passes at every prime.

**Proved here, construction.** Set \(x_0=145^2,\ d=4896,\ P=(x_0,127\cdot145\cdot161)\in E_d(\mathbf Q)\). Its progression is \(127^2,145^2,161^2\), and it is a nontorsion double. Fix a sufficiently small closed real interval of positive length for \(X-x_0\), bounded away from zero and contained in \((0,\min(d/3,x_0-d))\); it may be shrunk for §6. Take \(X=x([q]P)=a^2/b^2\) in lowest terms and put
\[
 e=145b,\qquad m=x_0b^2,\qquad D=db^2,\qquad S=(X-x_0)b^2 .
\]
The six cells on the two rows with middles \(x_0 b^2,Xb^2\) are squares because \(P,[q]P\) are rational doubles. Indeed the three reduced abscissa shifts of a rational double are rational squares, and an integral rational square is an integer square. The interval ensures positive distinctness. Given \(\mathcal P\), enlarge it by \(2,3,17\). In each \(\mathbf Q_p\) the numbers \(x_0+jd\) are nonzero squares; being a nonzero square is open. If \([q]P\) is sufficiently close to \(P\), all three \(2x_0-X+jd\) are therefore local squares. At \(2,3,17\) arrange in addition that \(b\) and both outer middles are units and \(24\mid S\). These neighborhoods contain \(P+U_p\) for open subgroups of finite index in the compact \(E_d(\mathbf Q_p)\). Take \(q=1\bmod M\), with \(M\) even and divisible by the orders of \(P\) in those finite quotients. The real identity component is a circle, and \([M]P\) is nontorsion, so this progression visits the chosen real interval infinitely often, also with the ordinate on the positive branch.

**Proved here, exact integer constraints.** Since \((b,S)=1\), \((x_0,d)=1\), and both outer middles are units at \(2,3,17\) as arranged above (the last unit condition fails for \(q\equiv\pm3\pmod{17}\)), the board data are primitive and \(g_-,g_0,g_+=1,b^2,1\). Each \(g'_j\) divides the fixed \(x_0+jd\) and is the gcd of the two genuine square entries in that column. Crossing divisibility follows directly, including in the reflected row. We have \(S\asymp b^2\). The height comparison on the squarefree-class-fixed curve, or directly the uncancelled duplication formula, gives \(\widehat h([q]P)=\log b+O(1)\) on the compact real interval. This proves (8). All prime depths are the actual half-integral valuation multiples of \(\log p\), including at the mandatory shared primes. The shared part of \(S\) has support in \(2,3,17\); the relation on the two genuine rows holds exactly, including its local divisibilities wherever the third row is locally square.

**Proved here, actual Gram ranks over \(\overline{\mathbf Q}\).** Write \(T_x=2x_0-X\), \(A(x)=x(x^2-d^2)\). If \(A(T_x)\) were a rational square, the rational \(X\) would give a point on
\[
                         Y^2=A(X)A(2x_0-X).                                \tag{9}
\]
The six roots \(0,\pm d,2x_0,2x_0\pm d\) are distinct. Its smooth projective model has genus two, so Faltings allows only finitely many rational \(X\). The \(q>0\) give distinct abscissae since \(P\) is nontorsion. Discard these finitely many \(q\). The reflected mark \(T=(T_x,\sqrt{A(T_x)})\) is then sent to \(-T\) by its real quadratic conjugation. Its height pairings with \(P,[q]P\) vanish. Its height is \(L+O(1)\) from \(g_-=1\), so the first Gram has rank two. [Faltings](https://doi.org/10.1007/BF01388432)

**Proved here, opposite Gram.** The three column diagonals are \(L+O(1)\) because \(N_j\asymp b^2,\ g'_j=O(1)\). The normalized input abscissae are rational with odd numerator and even denominator, so the exact duplication series applies even for an algebraic ordinate. Opposite off-diagonals are \(O(1)\). For marks with different ordinate square classes the pairing is zero by a sign-changing Galois conjugation. For equal classes both sum and difference abscissae are rational. At odd primes the valuation proof of the chord formula works in the common quadratic extension: the ratio of equal-depth ordinates (or parameters) is rational, the two signs differ by a unit at odd primes, and orders are measured with \(v_p(p)=1\). Equivalently apply the three cases in the signed formula to these two abscissae. The unsigned odd sum is bounded by the opposite depth \(K_D\), which is constant. At two all the roots are already local, and the dyadic bound applies. At infinity \(D/m=d/x_0\) is fixed, so the archimedean pair bound is \(O(1)\). Thus \(G_S=L I_3+O(1)\) entrywise. In particular the opposite rank is three. The root rationality needed by the original theorem has been used only on the two stated rows and at the prescribed places in this construction.

**Proved here, minimum floors in the same example.** For large \(q\) the deficient marked lattice has the orthogonal basis \(P,T\), so its minimum is \(\widehat h(P)\), already above the three required floors on class 34: \(\widehat h(P)\ge\tfrac12\log 21025,\ F_D=4896,\ b_{34}=1224\). On the opposite side one can additionally arrange \(11^2\mid S\) by closeness at 11. The three fixed \(x_0+jd\) are units there. With \(n=\operatorname{sf}(S)=\operatorname{sf}(F_S)\), the quotient \(F_S/b_n\) is an integer square by \(24\mid F_S\) and the parities at two and three. It is divisible by \(11^2\). Hence \(K_S>f(n),4L_{\rm VY}(n)\). Each \(k_j>K_S\) since \(N_j>S\) and \(g'_j\mid\prod g'_j\). Any coefficient vector of squared Euclidean length at least two has height at least \(2(L-O(1))>K_S\) by the opposite Gram estimate. Thus even imposing all these marked-lattice floors leaves the obstruction of §6.

**Numerical / exact controls.** Three finite examples allow either sign of \(S\) by reflecting the grid. The replay verifies the two rational rows' common elliptic multiple, square contents and crossing products, and checks both scalar Gram caps, (3), (4) and (5). For \(q=7,29,55\), respectively, the triples \((L,K_S/L,\lambda_{\min}(G_S)/L)\) are approximately \((246.600,0.93848,0.98020)\), \((4227.263,0.99643,0.99885)\), and \((15203.327,0.99893,0.99967)\). The reflected row product is a nonsquare in each. These three diagnostic indices need not pass the same sieve primes as the subsequences in the theorem.

## 6. What the unsplit-prime test adds on this family

**Proved here.** Keep \(P_0=P,\ P_+=[q]P\) in their actual orientations and choose one real sign for \(T=P_-\). At an odd prime of \(N\) let \(\eta_p\) be the relative sign of the two rational marks, and \(s_p\) the proposed relative sign of \(T\) to \(P\). The free edge equation left by (6) is \(2G_{-,+}-2qG_{-,0}=0\). With \(B=R_{-,+}-qR_{-,0}+A_{2,-+}-qA_{2,-0}\), it is precisely
\[
 \exp(-2B)=\prod_{\eta=\pm1}\left(\frac{U_\eta^2}{N_\eta}\right)^{q-\eta},
 \qquad N_\eta=\prod_{\eta_p=\eta}p^{v_p(N)},\qquad U_\eta\parallel N_\eta .                     \tag{10}
\]
Here \(U\parallel N\) means a unitary divisor (\(U\mid N,\ (U,N/U)=1\)). Indeed the finite difference for \(p\) equals \(s_p(q-\eta_p)w_p\); taking the primes with \(s_p=+1\) for \(U_\eta\) gives (10). This is an exact profile equation, including unshared primes.

**Proved here.** There is an arithmetic distinction between the two sides. Take the rational function \(f_q\) on \(E_d\) with divisor \(q(P)-([q]P)-(q-1)(O)\), and put \(J_q(T)=f_q(T)/f_q(-T)\). It is independent of the scalar normalization and computable by the chord-and-tangent addition law. For the real terms in (10),
\[
                   -2(R_{-,+}-qR_{-,0})=\log|J_q(T)|.                     \tag{11}
\]
Indeed on \(X=x/d>1\) the archimedean Néron function is \(\ell=\tfrac12\log X+\xi\) up to a constant: the duplication series gives \(\ell(2U)=4\ell(U)-\log|2Y(U)|\) on the normalized curve with \(Y=y/d^{3/2}\). The bounded difference from the normalized Néron function is constant by duplication. Hence \(2R_{T,V}=\ell(T+V)-\ell(T-V)\). The indicated difference for \(V=[q]P,P\) has Néron divisor \((- [q]P)-([q]P)-q((-P)-(P))=\operatorname{div}J_q\), and the Néron function for a principal divisor is \(-\log|J_q|\) up to a constant. Oddness under \(T\mapsto -T\) fixes this constant at zero. The statement extends across the real component where the evaluations are finite. [Silverman, *Advanced Topics*, Chapter VI, §1, local height of the origin](https://doi.org/10.1007/978-1-4612-0851-8) · [Lang, *Fundamentals of Diophantine Geometry*, Chapter 11, Néron functions of principal divisors](https://doi.org/10.1007/978-1-4757-1810-2)

**Proved here.** If \(T_x\in\mathbf Q\) but \(T\) has quadratic ordinate, \(J_q(T)\) is a real number of norm one since conjugation takes \(T\) to \(-T\). The dyadic factor in \(\exp(-2B)\) is a rational power of two with **integral** exponent. Hence (10) would force \(|J_q(T)|\in\mathbf Q\), which forces \(J_q(T)=\pm1\). On the chosen small interval this fails for all sufficiently large \(q\). In fact \(T\) tends to \(P\) on the positive real branch as \(X\downarrow x_0\), so \(\ell(T+P)-\ell(T-P)\) tends to \(-\infty\). Choose the compact interval of §5 where its absolute value exceeds one. Both \(T\pm[q]P\) stay away from \(O\) there because their abscissae before addition are distinct with separation bounded below. Their local height difference is uniformly bounded. Equation (11) then gives \(\log|J_q(T)|\ne0\) for large \(q\). Changing the sign of \(T\) inverts \(J_q\) and gives the same conclusion.

**Consequence, proved here.** Keeping integer pole masses while averaging signs over conjugate places recovers the algebraic Gram in §5. Requiring *one sign per rational prime* and the exact real term excludes that family outside finitely many indices. For rational \(T\), \(J_q(T)\) is already rational, so the preceding conjugation obstruction disappears. The unresolved input is precisely the arithmetic of the reflected row; substituting the algebraic Gram into (7) as though its phases were rational would give an incorrect counterexample.

**Exact computation with certificate and independent cross-check / numerical.** For \(q=7\) the replay evaluates \(J_q(T)\) exactly in the quadratic algebra and verifies norm one and \(J_q(T)\ne\pm1\). An independent exact calculation interpolates a function with a zero of order \(q\) at \(P\) and pole order at most \(q+1\) at \(O\). Its remaining zero is \(-[q]P\), so its ratio at \(T,-T\) must equal \(J_q(T)\); the replay compares the two field elements exactly. It also checks (11) numerically against the real duplication series to \(10^{-44}\). The proof of (11) does not depend on this comparison. [Replay](height_profile.gp)

## 7. Explicit residual curves for all two-support profiles

**Proved here.** Fix coprime positive odd \(a,b\), corresponding to the two nonzero coefficient magnitudes, and the placement of these marks. There is one rational parameter for the primitive pair generator up to square scaling. More precisely \(R\) from (3) is a rational double on \(E_D\); normalize its square abscissa to 1 by scaling the row roots. Its normalized step has the form
\[
 d(t)=4t(1-t^2)/(1+t^2)^2 .
\]
Indeed for the three rational roots \(l,1,r\), the pair \(((r+l)/2,(r-l)/2)\) lies on the rational unit circle and \(d=2((r+l)/2)((r-l)/2)\). Its usual rational parametrization gives the formula, and conversely gives rational \(l,r\) with \(l^2=1-d,\ r^2=1+d\). Take \(R=(1,lr)\) on \(E_d\), and \(x_s(t)=x([s]R)\) by the elliptic addition law.

**Proved here, exact criterion.** The two known middles are \(x_a(t),x_b(t)\); each and its two \(d(t)\)-shifts is a rational square because its mark is a double. For two outer rows put \(Z=(x_a+x_b)/2\); for adjacent rows with \(x_a\) central put \(Z=2x_a-x_b\), interchanging \(a,b\) for the other placement. The entire two-support sector for that profile is the rational square-root cover of the \(t\)-line
\[
             z_{-}^2=Z-d(t),\qquad z_0^2=Z,\qquad z_{+}^2=Z+d(t).         \tag{12}
\]
Restrict to the chart with defined multiples, positive distinct cells and nonzero steps, allowing reflections. Necessity follows from Bézout. Conversely a point on this chart gives nine rational squares in the additive grid; clearing denominators yields an integer magic square in the usual magic layout. Its two marks have the stated relation by construction, its axis has rank exactly two by §1, and its opposite rank is three by the refereed theorem. This is a finite list of placements for each \((a,b)\); a uniform finite menu for all \(e\) is open. For \((0,q,1)\) the central generator can be chosen as in §5. On that slice (9) is a necessary genus-two test independent of \(q\). Finiteness of rational points on a fixed slice does not exclude the rational points of (12) as \(t\) and \(q\) vary.

**Proved here, prime test on (12).** At an odd prime with \(v_p(x_a)<v_p(x_b)\), divide \(Z\) by the square \(x_a\). Its nonzero residue must be a square. Thus \(2\) must be a quadratic residue if \(Z=(x_a+x_b)/2\) or \(Z=2x_a-x_b\), and \(-1\) must be a quadratic residue if \(Z=2x_b-x_a\). Interchange \(a,b\) for the other strict valuation ordering. In the fixed-generator construction, *every* odd prime of \(b\), the root denominator of \(x([q]P)\), must be \(1\bmod4\) for a rational completion. A single prime \(3\bmod4\) in that denominator suffices to discard an index. A general primitive denominator divisor statement does not specify this splitting condition. [Earlier primitive-divisor and rank-one literature](../REPORT.md#4-rank-and-programme-b)

**Open.** For two-support words the missing input is exclusion of rational points on the positive chart of (12) uniformly in the indices. For three-support words, (6)–(7) specify the required depth factors for every proposed profile, but there is no proof that actual square boards always violate one of them. The real Gram matrix over a number field and the finite prime tests in §5 establish neither emptiness nor an unbounded rationally feasible family for the exact model.

**Reproduction.** Run from the repository root with Python 3 and PARI/GP. The proofs use no search for boards or profiles.

~~~sh
nice -n 19 python3 -B squares/sector23/phase_factors.py
nice -n 19 gp -fq squares/sector23/height_profile.gp < /dev/null
~~~
