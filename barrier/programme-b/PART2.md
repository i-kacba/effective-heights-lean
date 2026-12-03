# Can the real and finite exceptions be removed?

**Part I repairs requested by the independent referee.** Section 6 now explains why the root-to-mark map has finite fibres near physical points because the ordinate differences recover the cubes up to scale. Its rank-at-most-four consequence explicitly depends on the earlier attack's surface exclusion, including a geometric input its referee did not re-review. Finiteness via Faltings requires genus at least two on the original projective model. Section 4 now specifies the ranks four through six for which its second enumeration bound is smaller. At rank eight its ceiling is larger, as the referee observed. The referee confirmed the Part I lattice and height inequalities, and the identity audit confirmed the use of inequalities at infinity. [Part I referee](../../reviews/programme-b/REVIEW.md) · [Identity audit](../../reviews/identity-audit/REVIEW.md)

**Theorem, independently refereed.** For nine positive rational cubes with nonzero discriminant and marked rank \(1\le r\le6\), the single comparison \(S\le T\) implies \(h/\mu<2000\), with **no restriction on \(\rho\)**. In fact \(\rho\ge0.9\log H\) by itself implies the same bound. Thus along any sequence with unbounded \(h/\mu\) one must have unbounded \(S/T\). Section 3 controls further finite-excess distributions. Section 4 gives a count with linear main term for all integral multiples of the remaining large-ratio boards. None of these results excludes every finite excess. The existence of a square of nine distinct positive rational cubes is open. [Part II referee](../../reviews/programme-b/REVIEW-PART2.md)

Use natural logarithms and the notation of [Part I](REPORT.md). On a primitive transversal \(D=(a^3-b^3-c^3)^2-4(bc)^3=d s^6\). Maximize \(H=\max(a,b,c)\) over the six transversals, breaking ties by \(s\). Set \(L=\log|d|\), \(F=\log g\) for the gcd of the nine reduced \(x\)-semidenominators, \(S=\log s-F\), \(\rho=\log H-\log|D|/6\), \(T=\max(1,L/6,F)\). The nine marks generate a group with free minimum \(\mu\), maximum marked height \(h\) and \(q=h/\mu\). The rank here is the rank of the marks. We use the refereed inequalities \(h\le\log H+.635,\ L/6<6\mu+1.59,\ K_*\le\mu+.354,\ K_*\ge F\), together with the Prior uniform floor \(\mu>.074\), refereed within the earlier attack. The numerical constants here and Part I's 97 depend on the uniform floor. Rational scaling of all roots has no effect after primitive normalization.

## 1. What the real condition says about entries

**Proved here.** In ordinary semi-magic order retain two rows (or two columns). In the three perpendicular lines multiply their two roots. These three products, divided by their gcd, are \(a,b,c\). Thus \(a^{3/2},b^{3/2},c^{3/2}\) are proportional to the three geometric means of the *cube values* paired between the two rows. Order \(a=H\ge b\ge c>0\), write \(u=(b/a)^{3/2}, v=(c/a)^{3/2}\). The Heron factorization gives
\[
 e^{-6\rho}=|1-u-v|(1+u+v)(1+u-v)(1-u+v).
\]
Since \(1-u+v\ge|1-u-v|\), the largest geometric mean equals the sum of the other two to relative error \(\le e^{-3\rho}\). If \(v\ge\eta>0\), the error is at most \(e^{-6\rho}/\eta\). At the cusp \(v\ll1\), the two large geometric means have ratio \(1+O(v+e^{-3\rho})\). These comparisons concern products of two entries.

Indeed the matrix with rows \((-53,-2,34),(26,-43,38),(22,46,37)\) has mutually orthogonal rows and columns of length 63. Squaring its entries gives nine distinct positive real cube values with every row and column summing to \(63^2\). The three signed pair-products sum to zero, hence every Heron discriminant vanishes. Arbitrarily small generic perturbations within the positive semi-magic affine space maintain separation of all nine entries and make the discriminant nonzero (the polynomial is nonzero, for example on the constant board). Rational cube roots are a separate constraint. A universal factorization by ordinary differences of distinct cell values does not follow from the collapse of two dual intersection points.

**Elementary discriminant bounds, proved here.** For *any* pair \(b,c\) in the same square class, put \(n=2(bc)^{3/2}\in\mathbb Z\). Then \(D=m^2-n^2\), \(m=a^3-b^3-c^3\). For \(D\ne0\), \(|D|\ge 2n-1\) by the gap between consecutive squares. In particular a square product of the two largest coefficients gives \(|D|\ge4(Hb)^{3/2}-1\), of order at least \(H^3\) for \(\rho>1\) since \(2u\ge1-e^{-3\rho}\). The bound uses the actual primitive products of entries.

There is also a divisor directly in terms of **differences**. For each of the three cyclic choices let \(G_c=\gcd((a^3-b^3)^2,c^3)\). Expanding \(D=(a^3-b^3)^2-2c^3(a^3+b^3)+c^6\) gives \(G_c\mid D\). A prime dividing two of these gcds would divide all three coefficients, contradicting primitivity. Hence \(G_aG_bG_c\mid D\), and always \(\rho\le\log H-\frac16\log(G_aG_bG_c)\). The product may be one.

A second bound holds for every positive primitive line of size \(H'\). If its smallest coefficient has \(c^3\le H'/16\) then \(|D|\ge (H')^3\). If its two largest agree then \(|D|=c^3(4(H')^3-c^3)\ge3(H')^3\) without the restriction on \(c\). Otherwise \(a^3-b^3\ge(H')^2\), so \(D\ge(15/16)^2(H')^4-(H')^4/4>(H')^3\) for \(H'\ge2\). Both results improve \(\rho\le\log H\) in explicit shapes, by a positive multiple of \(\log H\). For a nonsquare product the two Heron factors need not be integers. Substituting the integer gap for their individual absolute values would be an error.

**General improvement from a published-on-arXiv bound.** Pasten's Theorem 1.1 (preprint, effective absolute implicit constant) gives \(\log\max(|x|,|y|)\ll |k|^{1/2}\log^4(2|k|)\) for integral \(y^2=x^3+k\), \(k\ne0\). Use \(k=16D,\ x=4ab\ge4H,\ y=4(c^3-a^3-b^3)\). Splitting at \(|D|=\log^2(2H)\) gives \(|D|\gg \log^2(2H)/\log^8\log(3H)\) for large \(H\), hence
\[
 \rho\le \log H-\tfrac13\log\log H+\tfrac43\log\log\log H+O(1).
\]
This unconditional general improvement uses a deep theorem. We have no elementary growing lower bound covering *all* positive nine-distinct boards from differences alone. A route to strengthening the bound would use the three simultaneous integral points on the same curve. [Pasten, Theorem 1.1](https://arxiv.org/abs/2608.23559v2)

## 2. Passing a real depth to a shortest word

**Short representative lemma, proved here.** In Part I's notation choose maximum-volume pivots, with index \(\Delta\) in the free generated group. Put \(c_r=(2r+1)\gamma_r^{r/2}\). A vector of squared norm \(\mu\) has a word representative \(Q\) with
\[
 \|w\|_1\le c_r q^{r/2}.
 \tag{3}
\]
To see this, express the shortest vector as \(\sum y_i v_i\) in the pivots. Replacing pivot \(i\) by that vector and applying Hadamard gives \(|y_i|\le\sqrt\mu h^{(r-1)/2}/(\Delta\,\mathrm{covol}(\Lambda))\le\gamma_r^{r/2}q^{(r-1)/2}/\Delta\). The nonpivots and their negatives generate the finite quotient of order \(\Delta\). A shortest path to the specified coset visits no vertex twice and uses \(t\le\Delta-1\) letters. Each letter has all pivot coordinates of absolute value at most one by maximality. Subtracting these letters leaves an integral pivot combination of length \(\le\sum_i |y_i|+rt\). Add the \(t\) letters back and use \(\Delta\le\gamma_r^{r/2}q^{r/2},\,q\ge1\). Passing from the free vector to this representative in the actual group preserves height. In ranks at most six, \(c_r<61\).

**Real circle estimate, proved here.** On \(E_d:y^2=x^3+16d\), divide \(x,y\) by \((16|d|)^{1/3},(16|d|)^{1/2}\). Write \(Y^2=X^3+\sigma\), \(\sigma=\mathrm{sign}(d)\) and \(e_\infty=\tfrac12\log^+|X|\). The real group is one circle. Its distance to the identity for the invariant arc element \(|dX/(2Y)|\) is
\(\delta(P)=\int_X^\infty du/(2\sqrt{u^3+\sigma})\). This is the shorter arc on either branch. At infinity set \(\delta(O)=0\). For finite points,
\[
 \tfrac12 e^{-e_\infty(P)}\le\delta(P)\le4e^{-e_\infty(P)}.
\]
For \(X\ge2\), compare the integrand with \(u^{-3/2}/(2\sqrt{1\pm1/8})\). For \(X\le2\) the tail from 2 gives the lower bound. On the plus curve the integrals over \([-1,0],[0,1],[1,\infty)\) are at most \(1,1/2,1\) since \(1+u^3\ge1+u\) on the first interval. On the minus curve use \(u^3-1\ge3(u-1)\) on \([1,2]\) and the tail bound. This gives total half-period \(\le5/2\), enough since \(e_\infty\le\frac12\log2\) there.

Put \(b_\infty=\min_i e_\infty(P_i)\). The circle triangle inequality for the word (3) gives \(e_\infty(Q)\ge b_\infty-\log(8c_r q^{r/2})\). Part I gives all common finite contributions \(K_*\) for this same word. In the scale-free duplication formula the total correction to the sum of **all depths**, including the retained real depth, is at least \(-.522\) on every rational nontorsion point: the pointwise bounds in \(t=x^3/(16d)\) are \(\Xi_2\ge0,\ \Xi_3\ge-\log(3)/4\), and \(\Xi_\infty\ge-(\log2+\tfrac12\log(11/10))/3\) for \(D>0\) or \(\Xi_\infty\ge-\log(2)/3\) for \(D<0\). These come from §1 of the earlier attack's Gram referee and have been checked for arbitrary rational points. [Part II referee, §1](../../reviews/programme-b/REVIEW-PART2.md) This gives
\[
 \boxed{\quad \mu\ge K_*+b_\infty-\log(8c_r q^{r/2})-.522 .\quad} \tag{4}
\]
The real neighbourhood alone is not a subgroup: arbitrary multiples can escape it. Restricting to the bounded representative of a shortest class is essential. [Gram specification and earlier referee inputs](../../classical/gram-spec/SPEC.md)

**The extreme real sector, proved here.** On a line of size \(H'\), its maximum real depth is \(e_{\max}=(1/6)\log^+(4(ab)^3/|D_T|)\) in descending coefficient order. If \(e_{\max}>\frac12\log H'+\frac16\log4\), then \(|D_T|<(H')^3\). The elementary bound in §1 implies \(c>(H'/16)^{1/3}\). Comparing the three products and clipping at zero costs at most
\[
 e_{\max}-e_{\min}\le\tfrac12\log(H'/c)\le\tfrac13\log H'+\tfrac16\log16.
\]
On the chosen line the refereed \(\max(|D|,4(ab)^3)\ge H^6/2\) gives \(e_{\max}\ge\rho-\frac16\log2\). Suppose \(\rho\ge .9\log H,\ \log H\ge20\). After one application of the spread bound, all marks on this line have depth greater than \(\tfrac12\log H+\frac16\log4\), since \((.9-1/3-1/2)20>(\log2+\log16+\log4)/6\). The three transversals of the opposite parity each meet this one once and partition the nine cells. Their sizes \(H'\le H\), so a second application gives
\[
 b_\infty\ge\rho-\tfrac23\log H-(\log2+2\log16)/6 \ge (7/27)\rho-1.04 .
\]
Equations (4) and \(h\le(10/9)\rho+.635\) imply
\[
 q \le (30/7)\big[1+(\log488+.522+1.04+3\log q)/.074\big]+.635/.074 .
\]
The right side at 2000 is below 1783 and its derivative is less than one for \(q\ge2000\). At \(\log H<20\) the direct bound is \(q<(20+.635)/.074<279\).

For the complementary real range \(\rho<.9\log H\) the exact identity yields \(\log H<10(L/6+F+S)\). If \(S\le T\) this gives \(q<130+(35.34+.635)/.074<617\), proving the advertised uniform bound 2000. More generally, whenever \(S\le A T\) for \(A\ge0\), all positive boards in ranks at most six have
\[
 q\le\max\{2000,\ 70+60A+(19.44+15.9A+.635)/.074\}.
 \tag{5}
\]
The argument also extends to any fixed positive rank with that rank's \(c_r\) and exponent in (4).

Part I's lattice lemma with the strict \(q<2000\) and \(\gamma_4^4=4,\ \gamma_5^5=8,\ \gamma_6^6=64/3\) gives saturated basis coefficient bounds 8,000,000, 505,964,425 and 36,950,417,228 for relations modulo torsion in ranks four, five and six on \(S\le T\), including \(\rho>T\). The rank-four endpoint is never attained. Multiplying the words by 6 gives exact relations. At rank four the finite curve-and-point union again depends on the prior surface exclusion. Rank five and six require their own dimension theorem.

The same two steps give a sharper asymptotic threshold. If \(\rho\ge(5/6)\log H+1\), after the first step the minimum on the chosen line is greater than \(\tfrac12\log H+\tfrac16\log4\) since \(1>(\log2+\log16+\log4)/6\). After the second, \(b_\infty\ge(1/6)\log H-.04\). Thus \(h\le6 b_\infty+.875\), and (4) gives \(q\le6+[6(\log488+.522)+.875+18\log q]/.074<q\) if \(q\ge3000\), a contradiction. Consequently an unbounded-ratio sequence has \(S/\log H\ge1/6-o(1)\) along its divergent subsequence: \(F+L/6=O(\mu+1)=o(\log H)\) and the displayed real threshold must fail.

**Another shape test, proved here.** On the original board each mark has \(x\) proportional to \(u_i\), the product of its four arm roots in additive coordinates. Write \(z_{\min},Z\) for the smallest and largest roots. For \(\rho>1\),
\[
 b_\infty\ge\rho-(\log2)/6-\tfrac12\log(u_{\max}/u_{\min})
 \ge\rho-(\log2)/6-2\log(Z/z_{\min}).
\]
This follows by comparing \(x\) to the largest marked \(x\) on the chosen line. On the Part I disjoint real sector, \(h\le4\rho+.635\). If \(b_\infty\ge\rho/2\), (4) gives \(q\le8+(8\log488+8\cdot.522+.635+24\log q)/.074\), hence \(q<4000\) by substitution and monotonicity. This covers balanced-root shapes even when both \(\rho/T\) and \(S/T\) are large.


## 3. Which finite patterns give control?

**Common depth after multiplication (proved here).** For \(m\ge1\), compute \(K_m\) exactly as \(K_*\) but with the marks \([m]P_i\). Take the formal depth of \(O\) as infinite when taking a minimum. At least one of the nine has infinite order. The shortest word \(Q\) gives a nontorsion word \([m]Q\) in these marks. Part I applied to it gives
\[
             \mu\ge(K_m-.354)/m^2. \tag{6}
\]
This test works at all ranks, with any of the nine-cell patterns and at bad primes as well. At a good prime \(p\ge5,\ p\nmid d\) the tripling map in the scale-free coordinate is
\[
 t(3P)=\frac{(t^3-96t^2+48t+64)^3}{729\,t^2(t+4)^6}.
\]
It follows from the division polynomials, with poles interpreted projectively. In units of \(\log p\), a pole retains its formal depth. If \(v_p(t)>0\) the new depth is \(v_p(t)/3\). If \(v_p(t+4)>0\) it is \(v_p(t+4)\). These account for both branches of nonidentity 3-torsion. Thus a pole of depth \(x\) together with integral marks all satisfying one of these two tests to depth at least \(x\) contributes at least \(x\log p\) to \(K_3\). A depth-zero mark with generic reduction contributes zero. Analogously any fixed \(m\) can be tested using the exact group law. We do not infer (6) from a floor available for only some words.

**A rank-sensitive determinant test (proved here from the refereed gap principle).** Use good primes \(p\ge5,\ p\nmid d\) only. Fix a tuple of \(r\) independent ordinary words \(W_j\) with sum of absolute coefficients at most \(b\) for each. At each assigned prime require a word of exact formal depth \(i_p\ge1\) and depth at least \(J_p>i_p\) for every \(W_j\). Then
\[
 \sum_p(J_p-i_p)\log p\le \tfrac r2\log(\gamma_r b^2q).
 \tag{7}
\]
For Eisenstein words with sum of complex moduli at most \(b\) the right side is \(r\log(\gamma_r b^2q)\). Use a single place above each \(p\). First apply \([6]\) to the entire generated group. This preserves every positive formal depth at these primes and removes torsion in that group. The shallow point has order \(p^{J_p-i_p}\) modulo the depth-\(J_p\) subgroup by the unramified formal logarithm. This order divides the index of the group generated by the \(r\) deep words. Distinct rational primes supply relatively prime divisors. Hadamard bounds the index above by \((b\sqrt h)^r/\mathrm{covol}(\Lambda)\). Scaling the whole lattice by six cancels in the ratio. This gives (7).

For the CM case the rational basis and its \(\omega\)-multiples give the Eisenstein basis of the free CM group: conjugation separates rational and \(\omega\) components of a torsion relation as in Part I. Consequently its torsion is killed by 6 too. In rational basis coordinates the Hermitian pairing has real Gram matrix because conjugation fixes the basis. Its determinant is the square of the *rational* covolume. Complex Hadamard gives \(|\det W|\le(b\sqrt h)^r/\mathrm{covol}(\Lambda)\). The index is its square. The subgroup argument uses a single embedding into the unramified local field. This is index divisibility, with no duplicating of primes split in the CM field. In a sum of actual local **heights** the weights at a split prime would instead be \(1/2,1/2\). [Refereed gap and matched-sum hypotheses](../../reviews/gramrank2/REVIEW.md) · [Same-axis tests](../../reviews/sameaxis/REVIEW.md)

**Reading a distribution (proved here, conditional on the specified rank tests for that board).** At a pure good prime let the polar marks have the same positive depth \(x\), all the others zero. On each transversal containing exactly one pole, the matched sum of its two nonpoles \(P_a+[\zeta]P_b\) belongs to \(E_{3x}\), with \(\zeta\in\{1,\omega,\omega^2\}\) fixed by the local congruence at the chosen embedding. The pole itself witnesses precise depth \(x\). Choose \(r\) of these sums independent in the **actual** CM marked group. Such a prime contributes \(2x\log p\) to (7), with \(b=2\). The table gives the range where this test can succeed using only those matched sums.

| Pure pole support in additive coordinates | Matched sums | Possible marked ranks covered |
|---|---:|---|
| One cell | 2 | \(r\le2\) |
| Two on one axis | 4 | \(r\le4\) |
| An entire axis | 6 | \(r\le5\) for balanced phases, \(r\le6\) otherwise |
| A transversal | 3 | \(r\le3\) |
| A corner together with the opposite \(2\times2\) block | 4 | \(r\le3\) for balanced phases, \(r\le4\) otherwise |

For the row/column and corner cases the graph of complementary pairs is respectively a six-cycle and a four-cycle. A row for an edge is \(e_i+\zeta e_j\). A tree on \(v\) vertices has \(v-1\) independent rows by leaf elimination. On an even cycle the last row is dependent exactly when multiplying the phase ratios around the cycle gives 1 (balanced). The other listed graphs are forests. This determines symbolic ranks before evaluation. Actual dependencies can lower any rank in the table. At a rank-two singleton, for example, proportionality of the two deep sums is precisely the alternative left by the referee. The nine-cell support classification by itself does not test independence. [Lean support classification](../../EffectiveHeights/INDEX.md)

For mixed depths, use exact \(i_p,J_p\) in (7). Deep single-cell words or same-axis words \(P-[\zeta]P'\) can join the tuple. Compute their depths from the exact \(t(R_\zeta)\) formula of the same-axis referee, or directly from the group law. An identity can never serve as an independent word. A prime with nine poles at different depths is eligible. No uniform error for replacing all mixed primes by pure ones on varying twists was proved in the rank-two review. The common finite term \(K_*\) always survives.


**A varying-twist bound for mixed primes, proved here.** When a packet has marked rank at most two, Part I applied to its three marks gives a *fixed exact* nonzero relation \(n\), \(\max|n_i|\le7q\). Its own height ratio is at most the nine-mark \(q\) since its generated lattice is smaller. In rank two \(6\gamma_2<7\), in rank one \(6\sqrt q\le 7q\), and rank zero admits a word of length 6. Multiplication by 6 removes rational torsion. For a fixed centre \(c\), consider the good primes whose packet formal depths are \((k,k,k+x)\), \(k,x\ge1\). The referee's Theorem 3 gives \(p^x\mid n_a-n_b\) for ordinary phase and unequal coefficients, \(p^{2x}\mid n_c\) for ordinary phase and equal coefficients, and \(p^x\mid n_a^2+n_an_b+n_b^2\) otherwise. In the equal-coefficient branch \(n_c=0\) would give \(n_a=0\) by the exact depth \(k+3x\) of the matched sum. In the last branch \(n_a=n_b=0\) would annihilate the formal nontorsion \(P_c\). Sum only nonempty branches. Thus the sum of \(x\log p\) at this incidence is at most \(\log(2\cdot7q)+\log(3(7q)^2)=\log(2058q^3)\).

In particular, at **all marked ranks** define \(M\) to be the sum of the packet excesses \(x\log p\) over all such dependent-line incidences (at most eighteen). Then \(M\le18\log(2058q^3)\) across varying twists. At a good prime where **all nine** marks have positive depth, any path from a shallowest cell to a deepest cell through transversals charges the total depth gap to the sum of its line spreads. Two transversals suffice: cells sharing an additive axis have a common off-axis neighbour, and cells off-axis share a transversal. If both path lines have rank at most two, its contribution to \(S\) is at most the sum charged to \(M\). In particular all such good all-polar primes are covered at marked rank two, regardless of unequal depths. With zero global minimum this accounts only for actual mixed line excesses. The shallower pure layers still need the other tests. This uses the local divisibilities and an explicit short packet relation rather than assuming a uniform error term in the referee's fixed-lattice statement.

**One explicit sector refinement.** Assign each prime once to one of \(N\) fixed independent tuples of length bound \(b\), and let \(\Psi\) be the sum of the assigned gaps \((J_p-i_p)\log p\). Then \(\Psi\le Nr\log(\gamma_r b^2 q)\) using the weaker CM bound throughout. In the pure matched-sum test one may take \(N\le\binom{54}{r}\), from six transversals, three choices of centre per transversal, three phases in a fixed orientation. If the assigned primes account for a fraction \(\theta>0\) of \(S\) in the Part I excess formula, \(\Psi\ge2\theta S\) since their individual residual is at most \(x\log p\). Thus any mixture of the eligible patterns in the table occupying that fraction suffices, with no assertion about the rest.

More generally fix nonnegative \(A,B,C\), an integer \(m\ge1\), and suppose
\[
                    S\le A T+B K_m+C\Psi. \tag{8}
\]
For \(1\le r\le6\) the ratio on this sector has the following explicit uniform bound, **irrespective of \(\rho\)**:
\[
 \begin{split}
 a_0&=10(7+6A+Bm^2)
  +[10(1.944+1.59A+.354B+CNr\log(\gamma_r b^2))+.635]/.074,\\
 b_0&=10CNr/.074,\qquad
 q\le\max(2000,2a_0+b_0^2).
 \end{split}
\]
Indeed use §2 in the extreme real case. Otherwise \(h\le10(L/6+F+S)+.635\). Substituting (6)–(8) and the Part I floors gives \(q\le a_0+b_0\log q\). Use \(\log q\le\sqrt q\), \(2b_0\sqrt q\le q+b_0^2\). One may add \(D_0 M\) to the right of (8): add \(180D_0\log(2058)/.074\) to \(a_0\) and \(540D_0/.074\) to \(b_0\). The pure fraction test takes \(A=B=0,\ C=1/(2\theta)\). The tripling fraction test takes \(A=C=0,\ B=1/\theta,\ m=3\). Part I's lattice bound applies with these explicit ratio constants. This refinement leaves unaccounted bad-prime excess, nonpoles with unrestricted reduction, and distributions for which the deep words fail the rank tests, to the extent that their residual dominates (8). No unrestricted conclusion by pattern names alone or distinct-entry unbounded-ratio example is established.

## 4. Counting the two exceptions

**Prior estimates, with deductions proved here.** Count labelled positive distinct boards, let \(z\) be the largest root of the primitive representative and \(Z\) the imposed cutoff. The inequalities \(H\le z^2,\ h\le2\log z+.635,\ L<36(\mu+.265)\) are valid for every board. In the raw test \(\rho>T\) one has \(|d|<H^3/s^3\le z^6\). In \(S>T\) one has \(|d|<\sqrt3 H^3/g^3\le\sqrt3 z^6\): use \(s>g|d|^{1/6}\) and \(|D|\le3H^6\). Neither deduction places those sectors inside the cutoff \(Z^{1/4000}\).

For a fixed \(\delta>0\), the intrinsic subsets
\[
 q\ge 72/\delta\qquad\text{or}\qquad
 \max(S,\rho)>(1+12/\delta)T
 \tag{9}
\]
satisfy \(|d|\le C_\delta z^\delta\): for the first use \(L<36h/q+9.54\). For the second use \(\rho\ge-(\log3)/6>-1\), \(S,F\ge0\), \(T\ge1\), in the height identity. Count these subsets in either raw sector, their union, or via Part I's disjoint tie convention. Since (9) is invariant under scaling, the rarity theorem applies at the *intrinsic primitive height* in each dyadic bin. In detail the primitive count below \(B\) is
\[
 O_\delta(B^{\beta(\delta)}\log^{372}(2B)),\quad
 \beta(\delta)=\delta[1+216\log(1+2\sqrt{600/\delta})],
\]
enlarging \(B\) by a constant factor to absorb \(C_\delta\). At \(\delta=1/4000\), \(\beta<.435\). At \(1/1650\), \(\beta<.996\). Hence for example all boards with \(q\ge118800\), or \(\max(S,\rho)>19801T\), make only \(O(Z)\) integral multiples at any marked rank. With \(\delta=1/4000\) the sharper primitive exponent \(<.435\) holds for thresholds \(288000,48001\).

More precisely, for *any* of these fixed scale-invariant subfamilies with \(\beta<1\), the count including multiples is
\[
 cZ+O_\delta(Z^\beta\log^{372}(2Z)), \qquad
 c=\sum_{\text{primitive boards in the subfamily}}1/z .
\]
Partial summation bounds the omitted tail by \(O(Z^{\beta-1}\log^{372}(2Z))\). Rounding down the multiples up to \(Z\) costs at most the primitive count. The constant may be zero. The prior \(O(Z^{1311/1000}\log^{373}(2Z))\) for \(|d|\le Z^{1/4000}\) concerned an ambient cutoff which does vary when \(Z\) changes, explaining the improvement here. [Rarity theorem, §§1–3](../../exotic/rarity/REPORT.md)

**Whole raw sectors.** At marked rank at most two prior qualitative finiteness gives a finite primitive count and \(O(Z)\) integral multiples in each sector. At all ranks the general rectangle bound \(O_\varepsilon(Z^{4/3+\varepsilon})\) applies separately to \(S>T\) and \(\rho>T\). At marked rank at most four, combine the prior large-class finite-system count \(O_\delta(B\log^{12}(2B))\) with the primitive small-class bound for a single fixed \(\delta=1/4000\). This gives \(O(Z\log^{12}(2Z))\) primitive and \(O(Z\log^{13}(2Z))\) including multiples in either entire sector. For the split in each primitive count use \(|d|\gtreqless B^\delta\) at that primitive cutoff, then sum over integer multipliers. In ranks three and four this count uses the earlier surface exclusions in translates of dimensions three and four, both independently re-derived. [Surface referee, Part III](../../reviews/exceptional/REVIEW-PART3.md) The sharper intrinsic estimate above does not. This use of rarity also works outside the two sectors. We have no improved exponent for the *entire* raw sectors in ranks five and six. [Rectangle bound](../../exotic/wildcard/REPORT.md) · [Degree and count inputs](../../exotic/rarity/REPORT.md)

## 5. Numerical deformation test

**Computed, using PARI for the heights.** The box search independently enumerates positive distinct eight-cube additive grids with all cube values (including the missing value) at most \(3000^3\). Choose two complete columns, order their three root pairs by their lower roots, and enumerate three representations of the common positive cube difference. Two of those rows and a second representation of their cross gap specify the third column. Its last value is forced. Interchanging axes accommodates the location of the hole. Canonicalization removes positive scaling, permutations of the additive axes and transpose. The exhaustive search gives 22 primitive shapes, all in the combined Programme A archive. Its 227 primitive shapes give 227 distinct pairs of complete rational packets and no full ninth cube. On the span of their five different marks the maximum measured \(q\) is 1.445798. No shape passes either five-mark exceptional test. Neither these data nor the Part I 399-record archive predicts sector membership for nine rational marks. [Code](sectors.py) · [All measured rows](sector_samples.csv) · [Archive source](../programme-a/archive.csv)

| Sample extremum, five marks | \(h\) | \(\mu\) | \(q\) | \(S\) | \(\rho\) | \(T\) |
|---|---:|---:|---:|---:|---:|---:|
| Largest \(\rho\) and \(\rho/T\) | 10.444776 | 8.478635 | 1.231894 | 1.098612 | 1.676863 | 9.073165 |
| Largest \(S\) and \(S/T\) | 18.010501 | 12.894928 | 1.396712 | 5.303305 | .895073 | 13.164063 |
| Largest \(q\) | 14.301759 | 9.891945 | 1.445798 | 1.386294 | .652604 | 13.680709 |
| Closest to Part I finite repeated shape | 13.068795 | 11.235378 | 1.163183 | 1.098612 | .035240 | 11.958712 |
| Closest to Part I real repeated shape | 19.899861 | 19.570574 | 1.016826 | 0 | .287155 | 19.569698 |

Distances are sup norms of the nine actual positive real cube roots after division by their maximum, minimizing over additive axis permutations and transpose. The closest distances to the row-constant templates \((1/25,1,1)\) and \((1/10464,1/10464,1)\) are .399801 and .034981, respectively. Neither nearest eight-cube shape inherits the exceptional sector. Over the reals the positive repeated plates deform by perturbing the additive row and column offsets and taking positive cube roots. Over each fixed \(\mathbb Q_p\) with nonzero entries, every sufficiently small perturbation of cube values has local cube roots by the inverse function theorem. Neither supplies rational cube roots at all nine cells. No rational deformation of these witnesses to nine distinct cubes was found. The real comparison uses projectively invariant ratios on the chosen packet. The discrete quantities \(d,s,F\) need separate calculation after a perturbation.


**Three-value rational families, proved here.** The two values of a Part I Latin board can be split to three, with the three packet coefficients distinct. These are still repeated-entry boards. In each case place the three roots \(bc,ac,ab\) on constant additive rows, as in Part I.

- For the real sector take \(n=3m^3,\ (a,b,c)=(n-1,n+1,3m)\), \(m\ge2\). The gcd is 1 and direct expansion gives \(D=4-27m^6=4-3n^2\). Thus \(|D|\asymp H^2\), \(\rho\sim(2/3)\log H\), while \(L/6,\log s\le(\log|D|)/6\sim(1/3)\log H\). For all sufficiently large \(m\) these three-value Latin boards belong to the disjoint real sector. This also rules out a universal cubic lower bound \(|D|\gg H^3\) for positive *scalene packets*. It does not refute such a bound restricted to full physical boards.
- For the finite sector let \(p\equiv1\bmod3\) be prime and take \(a^2+ab+b^2=p^3\), \(0<a<b\), \(p\nmid ab\), \(c=p^2\). A generator of a prime above \(p\) in the Eisenstein integers, cubed and rotated by a unit into the sector \(a-b\omega\) with \(a,b>0\), gives this representation. If \(p\) divides either coefficient, the norm equation forces it to divide both, so both primes over \(p\) would divide a unit times the cube of just one of them. Exchange \(a,b\) if necessary. Neither coefficient can vanish or agree with the other since \(p^3\) is neither a square nor three times a square. Both are \(\le p^{3/2}\). Then \(p^3\mid a^3-b^3\), \(p^6\mid D\) and \(0<D<p^{12}\): after division by \(p^{12}\) the normalized expression is \(1-2(a^3+b^3)/p^6+(a^3-b^3)^2/p^{12}\), between \(1-4/p^{3/2}\) and 1. Thus \(p\mid s<p^2,\ p\nmid g,\ F<\log p,\ S\ge\log p,\ L/6<\log p\). Since \(\rho\le-\log(1-4/p^{3/2})/6<1\), this gives the disjoint finite sector.
- In fact the *specific* finite template \((1,1,25)\) is a projective real limit of three-value rational Latin boards within that sector. In the lattice \((\pi^3)\subset\mathbb Z[\omega]\), \(N(\pi)=p\), pick \(a-b\omega\) within \(O(p^{3/2})\) of \(p^2(1-\omega)/25\). This planar lattice is similar to the Eisenstein lattice, with scale \(p^{3/2}\). Adding \(\pi^3\) if necessary avoids \(p\mid a,b\) since \(\pi^3\notin(p)\). Modulo \(p\) on this ideal either both coefficients vanish or both are units. Now \(p^3\mid a^2+ab+b^2,\ a\ne b\), and \(a/p^2,b/p^2\to1/25\). The normalized \(D/p^{12}\) tends to \(1-4/25^3\in(0,1)\). The preceding scale and sector argument applies for large \(p\).
- The *specific* real template \((10464,10464,1)\) cannot be such an accumulation point within the disjoint real sector. Near this board all six projective packet directions have nonzero discriminant and bounded \(\rho\). In that sector \(\log H=L/6+F+S+\rho<4\rho\). Bounded primitive packet size gives only finitely many projective positive boards: the three row-pair packet directions give, for each column pair, all three pairwise products of the row ratios. Positivity recovers each row ratio uniquely. The equal row sums fix the relative row scales. For the *overlapping* test \(\rho>T\) alone, bounded \(\rho\) still forces finitely many \(d\). Conditional on the earlier attack's written fixed-twist Mordell–Lang theorem for physical boards, even this larger sector has no nine-distinct sequence approaching that template. [Review of the earlier fixed-class theorem](../../reviews/prior-cubes/REVIEW.md)

| Three-value Latin packet | Sector | \(h\) | \(\mu\) | \(q\) | \(S\) | \(\rho\) |
|---|---|---:|---:|---:|---:|---:|
| \((23,25,6)\) | Real | 2.906572 | 1.624701 | 1.788988 | 0 | 1.976809 |
| \((3009009002,3009009004,3003)\) | Real | 21.550224 | 14.916122 | 1.444760 | 0 | 14.366816 |
| \((1,18,49)\) | Finite | 2.795900 | .869733 | 3.214663 | 1.945910 | .016951 |
| \((17,36,169)\) | Finite | 4.433256 | 1.607574 | 2.757731 | 3.258097 | .003587 |

The group in this table is generated by the three distinct marks. Sector membership follows from integer inputs. PARI supplies the numerical heights and the Gram matrix for shortest-vector enumeration. The real family approaches the *cusp* direction with two small root values, away from the particular nonsingular real template. None of these constructions supplies even a fourth distinct Latin value.


## 6. What is known for nine distinct entries?

**Membership is open in both cases.** No square of nine distinct positive rational cubes is known at all, so the absence of examples in either sector offers no evidence for its exclusion. Whether either raw test, or their intersection, contains such a board is open. The repeated Latin examples *prove occurrence on the larger space*. Whether a physical board shares their sector membership remains undecided. In particular \(\rho>T,\ S\le T\) is a logically possible physical sector on which §2 proves the explicit ratio bound \(q<2000\) for ranks at most six.

**Universal statements and the missing lemma.** Prior qualitative finiteness of primitive physical boards of marked rank at most two supplies some absolute \(C_2\) with \(q<C_2\), with no numerical value from that finiteness proof. Physical rank one is already excluded by the prior scalene cyclic-packet result: in increasing additive row and column order the three off-diagonal complementary products on the ordered diagonal are strictly ordered, and physical scalene marks are nontorsion. The only possible cyclic scalene packet up to scaling and permutation has mixed signs. For ranks three through six we have no unconditional, all-physical numerical or qualitative uniform \(C_r\) from this argument or the cited physical results. In the covered sectors (5), (8) and the shape test give actual numerical bounds. The known classical height result for marked rank at most \(9-6=3\) is on its specified ordinary locus. [Prior rank-two theorem and rank-three exceptions](../../reviews/prior-cubes/REVIEW.md) · [Refereed prior packet classification](../../reviews/prior-cubes-vectors/DIGEST.md)

The uniform ratio bound has an equivalent formulation locating the outstanding contribution on residual physical boards of ranks three through six: there are absolute \(a,b\ge0\) such that \(S\le a\mu+b\). It suffices to prove it where \(S>T,\ \rho<.9\log H\) and the other stated finite/real tests do not already bound \(q\). In particular primes with nine unequal positive depths cannot simply be left out. Sufficiency follows directly from §2, which gives
\[
 q\le\max(2000,\ 70+10a+(20.075+10b)/.074).
\]
For necessity use the *corrected* scalar interval on the chosen line. Its \(K_T+\sum X_{T,i}\ge\log H-\frac12\log2\), using \(B_{\max}\ge H^6/2\) and \(B_{\rm mid}/B_{\min}\ge1\). On the other hand this sum is at most the sum of all three marks' depths, hence at most \(3h+3(.522)\). Since \(\rho\ge-(\log3)/6\), we have \(S\le3h+2.10\). A uniform ratio bound therefore implies the claimed estimate. An unbounded-ratio sequence would necessarily have \(S/\mu\to\infty\) along a subsequence and lie outside every fixed instance of (8). No such sequence of physical squares is known. [Corrected line identity](../../classical/gram-spec/SPEC.md)

**Lean-verified.** The standalone file constructs a column Hermite basis without assuming that a normal form exists. For a word map into a finite abelian group \(G\), take the order \(d\) of the first generator and recurse modulo its cyclic subgroup. Lift each tail basis vector by a coefficient in \([0,d-1]\). Adjoin \((d,0,\ldots,0)\). This triangular family is independent, spans the full integral kernel, and has column length at most \(|G/\langle f_0\rangle|+d-1\le|G|\). On the maximal-pivot chart, Mathlib's determinant–quotient cardinality theorem gives \(|G|=|\det A|\). Cramer's rule bounds all lifted pivot coefficients by the tail column length. The resulting independent spanning family is an integral basis of the saturated kernel because the target lattice is torsion-free. The final theorem gives the Hermite–Hadamard bound on every coordinate from the explicit Hermite inequality and maximal-pivot replacement inequalities. All three kernel audits use only the standard axioms of Lean/Mathlib. [Standalone proof](HermiteBasis.lean)

Replay from the repository root with PARI/GP available (or set \(\mathrm{GP}\) to its executable).

~~~sh
nice -n 19 python3 -B barrier/programme-b/sectors.py --bound 3000
nice -n 19 lake env lean -j1 barrier/programme-b/HermiteBasis.lean
~~~

