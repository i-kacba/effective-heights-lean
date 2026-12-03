# Squares effective follow-up

## 1. Coupled Gram obstruction to two rank-two axes

**Refereed proof via the bounded-coefficient sieve.** There is no magic square of nine distinct positive squares whose two marked axis subgroups both have rank two. The argument below forces the common finite pole depth on **each** axis to exceed \((\log e)/20\). Section 2 independently supplies the centre floor needed for this proof. The final theorem also treats marked rank one and uses the elementary centre floor and norm-two exclusions. [Analytic audit](../../reviews/squares-22/REVIEW.md) · [Sieve referee](../../reviews/squares-effective/REVIEW.md) · [Final theorem](../THEOREM.md)

### Setup and height conventions

Divide the nine roots by their common gcd. Arrange the entries as \(C_{ij}=m+iS+jD\), for \(i,j=-1,0,1\), where \(m=e^2\) is the central square. A zero cell in a nonnegative board would have opposite cell \(2e^2\), which is a square only for \(e=0\). A zero center forces every opposite pair to vanish, violating distinctness. Reverse the axes to take \(D,S>0\). Distinctness gives \(DS\ne0\) and positivity gives \(m>D+S\). Define the two triples of middles and their content squares by
\[
M_i=m+iS,\quad N_j=m+jD,\qquad
g_i=\gcd(M_i,D),\quad g'_j=\gcd(N_j,S).
\]
Each gcd is the gcd of the three integer squares in its progression and therefore the square of their common root gcd. A progression of square residues modulo four or three is constant, so all roots are prime to six and \(24\mid D,S\).

The marked point \(P_i\) is on \(E_D:y^2=x^3-D^2x\) with \(x=M_i\), and \(Q_j\) on \(E_S\) has \(x=N_j\). The ordinate is a signed product of the three line roots. Each mark is a rational double by the tangent construction or the three-square halving test. The squarefree curve \(E_n\) with \(D=nk^2\) is rationally isomorphic to \(E_D\). Its rational torsion is killed by two, hence \(2E_D(\mathbf Q)\) has no nonzero torsion. All marks and all sums or differences within one axis used below are nonzero doubles, since the mark abscissae are distinct. [Dictionary and halving](../REPORT.md#1-marks-and-their-ambient-surface) · [Heard, Lemma 2.1](https://github.com/rheard/magic-squares-rank-one/blob/main/paper/rank1-exclusion.pdf)

Throughout, \(\hat h\) is the canonical height for the divisor \((O)\), and \(G_{ij}=\langle P_i,P_j\rangle\) with \(\langle P,P\rangle=\hat h(P)\). For \(R\in2E_D(\mathbf Q)\setminus\{O\}\) put \(X=x(R)/D\), and let \(h_{\rm W}(X)\) denote the logarithmic Weil height of the rational number \(X\). The comparison needed here is
\[
\hat h(R)=\tfrac12 h_{\rm W}(X)+\xi_\infty(R),
\qquad 0\le \xi_\infty(R)\le\tfrac13\log 2 .
\tag{1}
\]
In particular the lower comparison has **zero error**. To see the normalization and uniformity directly, the map induced by doubling on normalized abscissae is
\[
[A:B]\longmapsto[(A^2+B^2)^2:4AB(A^2-B^2)] .
\]
For coprime \(A,B\in\mathbf Z\) the two output forms have no common odd prime. Reduction at two removes a factor of four exactly when \(A,B\) are both odd. The reduced numerator is always odd and the denominator even, including the identity \([1:0]\). Thus starting at a nonzero double, every iterate has this latter parity and incurs zero finite correction. At the real place the maximum absolute value of the two forms is \((A^2+B^2)^2\) by the identities \((A^2+B^2)^2\mp 4AB(A^2-B^2)=(A^2\mp2AB-B^2)^2\). Telescoping the canonical height limit adds \(\sum_{\ell\ge0}4^{-\ell-1}\log(1+w_\ell^2)\), where \(w_\ell=\min(|X(2^\ell R)|,|X(2^\ell R)|^{-1})\in[0,1]\). This gives (1) with constants independent of \(D\) and \(n\). Multiplying \(X\) by the fixed twist scale changes the naive height by a bounded amount for a fixed curve, which disappears in the limit. [Height calculation](../REPORT.md#3-exact-height-and-local-gram-entries)

Let \(L=\log e\), and use \(L>12\). The earlier seventh-power cutoff gives this on a putative rank-two axis. In its notation \(2e^2>K_n^7\), with \(b_n=4n(6/\gcd(6,n))^2\ge24\), \(K_n=\sqrt{(b_n+1)^2+b_n^2}\ge\sqrt{1201}\). For explicit arithmetic, \(\log1201=10\log2+\log(1201/1024)>6.93+177/1201>7.06\), using \(\log(1+t)>t/(1+t)\) for \(t>0\), and \(.693<\log2<.7\). Thus \(L>\frac74\log1201-\frac12\log2>12\). The bounds on \(\log2\) follow, for example, from the first three positive terms of \(2\operatorname{artanh}(1/3)\) and the exponential Taylor sum through degree three at \(.7\). [Earlier cutoff and evidence scope](../../reviews/prior-squares/REVIEW.md#43-local-terms-from-the-integral-physical-model)

### Canonical lower bounds from crossing lines

For every pair of crossing lines, \(g_i\) and \(g'_j\) divide \(C_{ij}\). If a prime divided both, it would divide \(D,S,C_{ij}\), hence \(m,D,S\), contradicting primitivity. Their product therefore divides the positive \(C_{ij}\). Because \(M_i>D\) and \(N_j>S\), the Weil heights of the normalized abscissae are exactly \(\log(M_i/g_i)\) and \(\log(N_j/g'_j)\). By (1),
\[
\hat h(P_i)+\hat h(Q_j)\ge \tfrac12\log\frac{M_iN_j}{g_i g'_j}
\ge\tfrac12\log\frac{M_iN_j}{C_{ij}}
>L-\tfrac12\log2.
\tag{2}
\]
The final inequality holds for all nine pairs. The ratio is \(m+ijSD/C_{ij}\). For \(ij\ge0\) it is at least \(m\). If \(i=1,j=-1\), \(C_{ij}>2S\) from \(m>D+S\), so \(SD/C_{ij}<D/2<m/2\); the opposite case uses \(C_{ij}>2D\). These inequalities involve the actual board, not an asymptotic distribution.

The central line on each axis is a nontrivial progression \(a^2,e^2,b^2\) with \(0<a<e<b\). Write \(a=e-u,b=e+v\). Equality of the two differences gives \(u^2+v^2=2e(u-v)\), so \(u>v\), \(u-v\ge1\) and \(u^2>e\). Because \(0<u<e\), its step is \(u(2e-u)>eu>e^{3/2}\). This applies to \(D\) and \(S\). Each \(M_i>D\) and each \(N_j>S\) follows directly from \(m>D+S\). Finally the three \(g_i\) are pairwise coprime. A common prime is at least five and divides \(D\) and \((i-i')S\) for distinct indices, hence also \(S,m\). All \(g_i\) divide \(D\). At most one exceeds \(\sqrt D\), so at least two \(D\)-axis marks have canonical height
\[
\hat h(P_i)\ge\tfrac12\log(M_i/g_i)>\tfrac14\log D>\tfrac38L .
\tag{3}
\]
Interchanging axes proves the same statement for \(Q_j\).

### Upper bound for the off-diagonal entries

For step \(D\) denote the common finite pole depth by
\[
K_D=\sum_p\min_i\tfrac12\log^+|x(P_i)/D|_p
=\tfrac12\log\frac{D}{\operatorname{lcm}_i g_i}.
\]
Define \(K_S\) from \(Q_j\) analogously. In particular every \(D\)-axis diagonal satisfies \(\hat h(P_i)\ge K_D\), by the definition and the nonnegative correction in (1). The pairing convention in the previous report gives
\[
2G_{ij}=\sum_v A_{v,ij}+\tfrac12\bigl(\xi_\infty(P_i+P_j)-\xi_\infty(P_i-P_j)\bigr),\quad
A_{v,ij}=\tfrac14\log\frac{\max(1,|X(P_i+P_j)|_v)}
                               {\max(1,|X(P_i-P_j)|_v)} .
\tag{4}
\]
The last correction has absolute value at most \((\log2)/6\), by (1).

The finite-place identity needed from the coupled Gram formula is
\[
\sum_{p}|A_{p,ij}|=K_S-\left(1-\tfrac12v_2(i-j)\right)\log2
\le K_S-\tfrac12\log2
\quad(i\ne j).
\tag{5}
\]
Here the finite depths and their minimum are taken with \(|p|_p=p^{-1}\). For odd \(p\), the pair magnitude is exactly the minimum pole depth of the opposite axis at \(p\). If \(p\) divides both steps, \(m\) is a unit. The three normalized \(D\)-axis poles have common depth \(v_p(D)/2\) in valuation units, and the difference of the two sum and difference depths is \(v_p(S)\). If \(p\mid S\), \(p\nmid D\), the normalized \(D\)-axis points are integral with coincident abscissae modulo \(p\). The depth difference in the two secants is \((v_p(S)-\max_jv_p(m+jD))^+\), by the ordinate product and simple two-torsion branch computation. Each of these magnitudes must be multiplied by \((\log p)/2\) for \(A_{p,ij}\). The other odd primes have zero magnitude on this axis. At two all marks are poles, the prime \(2\) is shared, and the depth difference is \(v_2(S)-2+v_2(i-j)\). This yields (5), including the correction for the endpoint pair. [Finite-place table and opposite-axis coupling](../REPORT.md#coupling-of-the-two-axes)

At infinity choose positive ordinates for the two marks, which does not change the absolute pairing term. Write \(u=M_i/D>1,\ v=M_j/D>1\), \(\Delta=u-v\), \(B=(u+v)(uv-1)\) and \(C=2Y_iY_j>0\) on \(E:Y^2=X^3-X\). Both sum and difference lie in the real identity component. The identities \(X(P_i\pm P_j)=(B\mp C)/\Delta^2\) and \(B^2-C^2=\Delta^2(uv+1)^2\) give the formula in (4) as
\[
|A_{\infty,ij}|=\tfrac12\log\frac{B+C}{|\Delta|(uv+1)}
\le\tfrac12\log\frac{2(u+v)}{|\Delta|}
<\tfrac12\log\frac{6m}{S}<\tfrac14L+\tfrac12\log6 .
\]
Indeed \(C\le B\), \(uv-1<uv+1\), \(u+v=(2m+(i+j)S)/D<3m/D\), and \(|\Delta|\ge S/D\). The last bound uses \(S>e^{3/2}\). Combining this with (4) and (5) gives
\[
|G_{ij}|\le\tfrac18L+\tfrac12K_S+c,\qquad
c=\tfrac14\log6-\tfrac16\log2<.34 .
\tag{6}
\]
The bound on \(c\) follows from \(\log6<1.8\) (use the exponential Taylor sum through degree six) and \(\log2>.693\). On the \(S\)-axis the same estimate uses \(K_D\).

### Rank-two contradiction and coefficient bound

Suppose \(K_D\le\eta L\), with \(\eta=1/20\). On the \(S\)-axis put
\[
a=\tfrac38L,\qquad b=\left(\tfrac18+\tfrac12\eta\right)L+c .
\]
Its off-diagonal entries have absolute value at most \(b\). By (3) it has two diagonals \(u_0,v_0>a\). With their pairing \(w_0\) the \(2\times2\) leading submatrix is \(A=\bigl(\begin{smallmatrix}u_0&w_0\\w_0&v_0\end{smallmatrix}\bigr)\). For every vector \(z\), \(z^{\rm T}Az\ge(a-b)\|z\|^2\) by \(2|z_1z_2|\le\|z\|^2\). Here \(a-b>0\), since \(b/L<.125+.025+.34/12<.179\). Let \(u_1,v_1\) be the off-diagonal entries of the remaining mark \(Q\), with \(h=\hat h(Q)\). Rank two gives
\[
0=\det G_S=(u_0v_0-w_0^2)h-(v_0u_1^2+u_0v_1^2-2w_0u_1v_1).
\]
Consequently \(h=(u_1,v_1)A^{-1}(u_1,v_1)^{\rm T}\le 2b^2/(a-b)\). The chosen mark therefore satisfies
\[
K_S\le\hat h(Q)\le\frac{2b^2}{a-b}
<\frac{2(.179)^2}{.375-.179}L<.327L.
\tag{7}
\]
The first inequality here is (1) for this same mark, since \(K_S\) is the minimum over the three marks summed over the finite places.

By (2) every \(D\)-axis diagonal exceeds \(L-\tfrac12\log2-.327L>.643L\), because \(L>12\) and \(\log2<.7\). By (6), the sum of absolute off-diagonal entries in every \(D\)-axis row is at most \(K_S+\frac14L+2c<(.327+.25+.68/12)L<.634L\). The Gram is positive definite by strict diagonal dominance, contradicting rank two. The proof uses symmetric assumptions and can start with either axis. Thus
\[
K_D>L/20,\qquad K_S>L/20 .
\tag{8}
\]
In particular it proves common pole depth \(>.03L\) on both axes with no step-class growth hypothesis.

For the coefficient check, every nonzero vector in the group generated by \(P_i\) is a double, and stays in the formal subgroups of depth at least the minimum of the three marks at every finite common pole. Its height is therefore at least \(K_D\) by (1). Write \(\mu\) for the lattice's minimum nonzero canonical height. The strict axis upper bound \(\hat h(P_i)<\frac12\log((M_i+D)/g_i)<L+\frac12\log2\) follows from the real positive duplication sum
\[
(A^2+B^2)^2+4AB(A^2-B^2)=(A+B)^4-4AB^2(A+2B)
\]
for the reduced normalized abscissa \(A/B>1\). Reduction cannot increase the sum, positivity persists under doubling, and the strict decrease in the first iterate survives the limit. On the other axis the argument is identical. If the marked rank is two, the covolume is at least \(\mu/\gamma_2\) with \(\gamma_2=2/\sqrt3\). Each minor of two marks has area at most their product of norms, bounded by the maximum marked height. Dividing the integer minors by their common content to obtain the primitive relation cannot increase their absolute values. Hence for either axis and a bound \(K\ge\eta L\),
\[
\|\lambda\|_\infty<\frac{\gamma_2}{\eta}\left(1+\frac{\log2}{2L}\right).
\]
For \(\eta=.03\) this is \(< (29/25)(1+.7/24)/.03<40\), as required by the original sieve. For (8) the same expression with \(\eta=.05\) is \(<24\), so norm at most **23** suffices. This last calculation uses only \(\mu\ge K\) and no Lang floor.

| Quantity at \(L=12\) | \(\eta=.03\) | \(\eta=.05\) |
| --- | ---: | ---: |
| \(a=3L/8\) | 4.500000 | 4.500000 |
| \(b=(1/8+\eta/2)L+c\) | 2.012415 | 2.132415 |
| \(a-b\) | 2.487585 | 2.367585 |
| \(h_*=2b^2/(a-b)\) | 3.256022 | 3.841210 |
| \(D\)-axis diagonal lower bound \(L-(\log2)/2-h_*\) | 8.397404 | 7.812216 |
| \(D\)-axis row-radius upper bound \(h_*+L/4+2c\) | 6.920853 | 7.506041 |
| Difference of previous two rows | 1.476551 | 0.306175 |
| Hermite coefficient bound \(\gamma_2(L+(\log2)/2)/(\eta L)\) | 39.601653 | 23.760992 |

The table displays rounded values. The inequalities for all \(L>12\) use the rational margins in the proof, with \(c/L<.34/12\) and \((\log2)/(2L)<.7/24\).

**Input and evidence ledger.**

- The normalized diagonal comparison (1), crossing inequality (2), and Schur argument are written above. The opposite-axis mass identity (5) and the real formula are from the track's Gram calculation. Its independent review is complete and confirms these exact identities. [Gram report](../REPORT.md) · [Gram referee report](../../reviews/squares-gram/REVIEW.md)
- The independently refereed norm-40 sieve covers coefficient norms \(\le23\), including at coincident twist classes and on anomalous points. [Effective sieve report](REPORT.md#certificate-outcome) · [Sieve referee](../../reviews/squares-effective/REVIEW.md)
- The earlier seventh-power cutoff is used only for \(L>12\), with a written proof and partial Lean verification reported by the review. The exhaustive central-offset computation in §2 supplies the same floor independently. [Prior squares review](../../reviews/prior-squares/REVIEW.md#42-minima-and-the-coefficient-lattice)
- This sieve proof assumes both ranks are two. Heard records the rational torsion theorem used here to obtain exact primitive relations. The final theorem derives the torsion statement for doubles from their height formula and treats the lower axis ranks directly. [Heard, Lemma 2.1](https://github.com/rheard/magic-squares-rank-one/blob/main/paper/rank1-exclusion.pdf) · [Final theorem](../THEOREM.md#b-ranks-zero-one-and-two)



## 2. Independent small-center floor

**Exact computation.** There is no positive distinct board with central root at most \(2^{18}=262144\). An opposite pair of square roots \(a,b>0\) around \(e^2\) has the same parity, and \(X=(a+b)/2, Y=|a-b|/2\) satisfy \(X^2+Y^2=e^2\). Its positive offset is \(2XY\). Consequently all possible offsets are obtained from Euclid's primitive Pythagorean triples and their integer multiples. An offset set yields a board exactly if there are \(0<S<D\) for which \(D,S,D+S,D-S\) belong to it and are pairwise distinct. Positivity is built into the offset set. The only possible duplicate for two distinct positive steps is \(D-S=S\), which the script skips.

The run used 41,711 primitive triples and 463,317 center-offset pairs at 184,641 centers. It checked 1,169,886 distinct positive step pairs and found no board. Thus \(L>18\log2>12\), providing the height floor in §1 separately from the prior seventh-power cutoff.

~~~sh
nice -n 19 python3 -B squares/effective/center_floor.py
~~~

## 3. First-place sieve certificate and independent replay

The bound-40 gzip contains the first-place rectangles. The bound-74 artifact in §4 records the prime schedule and stage counts. Its full replay recomputes the partition using the same `Allowed` predicate.

**Exact computation.** The compressed certificate gives an obstruction for every ordered pair of primitive signed integer relations with sup-norm at most \(40\), up to explicitly justified profile normalization. The files are [generator](make_certificate.py), [independent checker](check_certificate.py), and [certificate](certificate-40.json.gz). The generator uses the existing finite-group evaluator. The checker uses only the Python standard library and does not import it. In particular it obtains the cusp weights from \(\tau^2=x/(x^2-d^2)\), not from the generator's ordinate routine. It rebuilds the admissible residue arrays by testing all nine entries, and computes finite-group multiples by a separate left-to-right binary walk.

### Scope and file format

For a signed coefficient row \((a,b,c)\), use the profile \((\min(|a|,|c|),|b|,\max(|a|,|c|))\). Negating ordinates allows the sign convention with nonnegative middle coefficient and two independent endpoint signs. Reflecting the physical array across an axis reverses one triple and leaves the other ordered triple's abscissae unchanged after its step sign is reversed. Thus taking the smaller endpoint magnitude first on each axis loses no actual pair of relations. The certificate keeps the axes ordered. A finite check allows any sign orientation on each axis independently, even when the twist classes coincide. This enlarges the admissible set, so a failed check still excludes the given pair.

Before the matrix stages the following obstructions have place witnesses.

| Shape or test | Place | Witness |
| --- | ---: | --- |
| No signed sum is divisible by four | 2 | Four endpoint sign choices on the smooth cusp and formal depth \(v_2(S)-1\ge2\) |
| No signed sum is divisible by three | 3 | Four endpoint sign choices on the smooth cusp |
| Magnitudes \((0,1,1)\) | 2 | In \(\mathbf Q_2\), equality up to sign forces equal abscissae. Distinct rational abscissae remain distinct in this field. |
| Magnitudes \((1,1,2)\) | 3 | The signed group-progression argument over \(\mathbf Q_3\), with two cases for which abscissa is the arithmetic midpoint |

For the last row, the proof in the [previous report](REPORT.md#three-preliminary-exclusions-and-previous-checks) uses only \(3\)-adic square tests, the secant identities and the fact that nonzero doubled abscissae used there are nonzero squares. The latter remains true over \(\mathbf Q_3\) here. A double with zero abscissa would be \((0,0)\), whose halving requires \(D\) and \(-D\) to be squares, impossible over \(\mathbf Q_3\). A zero difference between the two distinct marks is excluded. Thus this witness covers every lift by a local identity, rather than a bounded enumeration. The \((1,2,3)\) profile is **included** in the matrix. The present certificate does not use a coupled-place character exclusion.

After these one-profile obstructions there are 9,115 profiles at bound \(40\), or 83,083,225 ordered profile pairs. Before symmetry and one-profile sieving, the 438,914 signed primitive rows give 192,645,499,396 ordered pairs. A stage consists of a prime, the count of normalized local families, the number visited, and the survivors. The first two primes use the family moduli \(128\) and \(9\). The odd primes \(p\ge5\) use the residue field and the indicated first-digit implications on every lift. Each stage also lists rectangles \((R,C)\) of newly excluded ordered pairs, with row and column sets encoded as hexadecimal bitsets in the published profile numbering. The rectangles of a stage have disjoint row sets. Rectangles from separate stages are disjoint as pair sets. Hence a pair has a unique first-place record. The checker reconstructs that partition, checks the exact family count, and verifies that none of the recorded rectangles contains a compatible pair at **any** family for that prime. It rejects a stage with nonempty erasures and fewer visits than families. A stage with no erasures can stop after establishing compatibility for all live pairs.

The residue families are an explicit over-cover of all reductions of a hypothetical primitive board. At a prime \(p\ge5\) with unit center, \(m=1\) after square scaling. When \(m=0\), at least one of the steps is nonzero and is a square because it is a cell residue. Normalize that step to one. The chart \(m=d=0,s=1\) is included separately. There is no \(m=0\) chart for \(p\equiv3\bmod4\) by the opposite-square test. In each chart enumerate exactly those \((m,d,s)\) whose nine residues \(m+i s+j d\) are square. At \(2\) or \(3\), \(m=1\) and every step residue divisible by \(8\) or \(3\), respectively, is enumerated. The original catalogue and the certificate use different reductions on some intermediate profile pairs because the original catalogue filters the \((1,2,3)\) shape before testing finite places. Both terminate at \(p=587\).

A single-pair lookup independently rechecks just its recorded place. Regenerating the optimized bound-40 artifact reproduced the stored gzip bytes exactly. For a concrete lookup, the pair \((3,16,13),(4,19,5)\) is assigned \(p=523\) and 1,345 normalized families. The independent replay used Python's exact integers and finished in 17.376 seconds locally. Generating the artifact took 65.253 seconds before the subsequent generator optimization. The verifier checks the artifact directly and does not rely on that optimization.

~~~sh
nice -n 19 python3 -B squares/effective/check_certificate.py squares/effective/certificate-40.json.gz
nice -n 19 python3 -B squares/effective/check_certificate.py squares/effective/certificate-40.json.gz --pair 3,16,13 4,19,5
nice -n 19 python3 -B squares/effective/make_certificate.py 40 --output squares/effective/certificate-40.json.gz
~~~

### Singular mark reduction lemma

**Written proof.** Let \(p\ge5\). On a primitive physical board assume \(p\mid D\) and \(p\mid M_i\) for an index \(i\). Let \(u=\tfrac12\min\{v_p(D),v_p(M_i)\}\). This is an integer at least one because \(\gcd(D,M_i)\) is the square of the root gcd of line \(i\). Then \(p\nmid S\), since otherwise \(m=M_i-iS\) would also vanish, contradicting primitivity. In particular the other two middles are units. Scale the points by \((x,y)\mapsto(x/p^{2u},y/p^{3u})\) to \(E_{D/p^{2u}}\). The two unit middles now have negative abscissa valuation and reduce to \(O\). The remaining point is integral and finite. If \(p\mid D/p^{2u}\), its abscissa is a unit by minimality of the chosen valuation, so it reduces to a nonidentity smooth point on the cusp, of order \(p\). If \(p\nmid D/p^{2u}\), reduction is good, and its finite reduction belongs to the subgroup \(2E_{D/p^{2u}}(\mathbf F_p)\) because it was a rational double before and after scaling. This subgroup has cardinality \(\#E_{D/p^{2u}}(\mathbf F_p)/4\), since the good reduced cubic has three distinct rational roots and exactly four points killed by two.

All three points lie in the domain of the smooth reduction homomorphism in the scaled model. Reducing the exact relation now shows that the order of the remaining point divides \(\lambda_i\). A necessary sieve test for this coefficient is thus
\[
p\mid\lambda_i\quad\text{or}\quad
\gcd\!\left(\lambda_i,\#E_t(\mathbf F_p)/4\right)>1
\quad\text{for some }t\in\{1,\nu_p\},
\]
where \(\nu_p\) denotes any nonsquare of \(\mathbf F_p^\times\). These representatives cover the isomorphism types of the unit step model. The test deliberately allows every possible divisibility and does not require the bad reduction to be minimal.

For odd \(p\mid D\) without a singular mark, the smooth cusp reduction is additive with parameter \(-x/y\). For good reduction with all ordinates matched and \(p\mid S\), the zero-sum first digit forces \(p\mid\lambda_+-\lambda_-\). This follows by the same \(P_i-P_0\) secant calculation as in the original sieve proof. The checker only uses this good-prime rule for unit ordinate. When the reductions are the same two-torsion point, it uses the plain group equation. At \(2\) and \(3\) it keeps the full modulus and formal depth bounds proved in the [previous report](REPORT.md#exact-local-sieve). Exact relations reduce because the global subgroup is torsion-free, as explained in §1. The proof uses no geometric ordinary-locus restriction and never equates the two axis groups.



## 4. Larger finite bounds and the density question

**Exact computation.** There is no magic square of nine distinct squares with both marked axes of rank two and both primitive relation rows of sup-norm at most **74**. The table counts ordered pairs after the one-profile obstructions of §3. The last prime is the last in the listed prime schedule. Timings measure elapsed stage generation with one niced process. The bound-74 run was on a second machine.

| Norm bound \(B\) | Ordered pairs | Last prime | Seconds | Sufficient \(\delta\), elementary \(e\ge19\) | Sufficient \(\delta\), §2 floor |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 23 | 3,736,489 | 523 | 5.436 | 0.05380 | 0.04945 |
| 40 | 83,083,225 | 587 | 65.253 | 0.03149 | 0.02895 |
| 50 | 329,168,449 | 683 | 147.382 | 0.02532 | 0.02328 |
| 56 | 639,988,804 | 691 | 236.498 | 0.02265 | 0.02083 |
| 74 | 3,345,812,649 | 947 | 357.663 | 0.01722 | 0.01583 |

Both columns in the table are rounded upward. With the elementary floor use \(1.291/(B+1)\), as in the previous report. With the exact floor \(L>18\log2\), the bound \(\gamma_2(L+\frac12\log2)/(\delta L)\) is strictly below \(37/(18\sqrt3\,\delta)\). Thus \(\delta\ge37/(18\sqrt3(B+1))\) suffices when \(\max\{\tfrac12\log n,K\}\ge\delta L\) holds on each axis. These are comparison thresholds for the favourable sieve, not assumptions of the claim of §1.

~~~sh
nice -n 19 python3 -B squares/effective/make_certificate.py 23
nice -n 19 timeout -k 5s 185s python3 -B squares/effective/make_certificate.py 50 --prime-max 1009
nice -n 19 timeout -k 5s 240s python3 -B squares/effective/make_certificate.py 56 --prime-max 1103
nice -n 19 python3 -B -u squares/effective/make_certificate.py 74 --prime-max 947 --compact-output squares/effective/certificate-74.json
~~~

The generator stops the family scan early only after it has found a compatibility witness for every still-live pair. Its period reduction is confined to the plain good-reduction group test. Each reduced mark is a double by the square-root criterion, so its order divides \(\#2E_d(\mathbf F_p)\) and coefficients can be reduced modulo that integer up to sign. The first-digit branch uses the exact integer test \(C=0\) and retains the original coefficients. One dense matrix of 57,843 bitset rows contains about 399 MiB of bits. The norm-74 run retained the current matrix and stage counts, discarding the historical rectangles.

**Bound-74 stage log and full replay.** For the profile set \(F\), each prime \(p\) defines the compatibility set
\[
U_p=\bigcup_{(m,d,s)\text{ a family at }p}
\{a\in F:\operatorname{Allowed}_p(m,d,s,a)\}\times
\{b\in F:\operatorname{Allowed}_p(m,s,d,b)\}.
\]
The artifact gives the prime sequence \(p_1,\ldots,p_k\), the family and visit counts, and the sizes of \(L_j=L_{j-1}\cap U_{p_j}\) from \(L_0=F^2\). Certification at 74 comes from the **full replay**, which recomputes every intersection with the independent finite predicates of §3 and checks that no pair survives. At \(p=947\), all 3,849 families were checked and both remaining pairs were removed. A single-pair lookup likewise recomputes the first prime \(p_j\) where the pair belongs to \(L_{j-1}\setminus L_j\). The artifact has 118 stages and is 12,529 bytes. [Stage-count log](certificate-74.json) · [Independent replay and lookup](replay_compact.py) · [Sieve referee, §6.3](../../reviews/squares-effective/REVIEW.md#63-certificate-74json-and-replay_compactpy)

~~~sh
nice -n 19 python3 -B squares/effective/replay_compact.py squares/effective/certificate-74.json
nice -n 19 python3 -B squares/effective/replay_compact.py squares/effective/certificate-74.json --pair 3,16,13 4,19,5
~~~

The independent replay used `--rows 0:20000`, `--rows 20000:40000`, and `--rows 40000:57843`. These are half-open ranges in the lexicographic profile list of §3, always tested against every column. All three shards finished with zero survivors in 121.108, 402.567, and 395.191 seconds respectively. The last two ran in parallel. A sharded replay must cover the row range once and sum the per-stage survivor counts. The totals agreed with the stage-count log at all 118 primes in both the original replay and the referee's replay. To compare three files written by redirecting the corresponding commands' standard output, run the following check. [Shard summation script](sum_replay_shards.py)

~~~sh
nice -n 19 python3 -B squares/effective/sum_replay_shards.py squares/effective/certificate-74.json shard-0.log shard-1.log shard-2.log
~~~

**Conditional boundary-orbit consequence.** The boundary-section calculation reports \(\log e\le(913/3)\log 2\) on 393 of the 465 rounding orbits. With the coefficient menu of §5, on each such orbit every primitive row on a rank-two axis satisfies
\[
\|\lambda\|_\infty < .347\big((913/3)\log2+.347\big) < 73.410 < 74 .
\]
The exponential Taylor sum through degree four at \(.694\) exceeds two. Substituting \(\log2<.694\) gives the rational upper bound \(220228061/3000000<73.410\). The integer norm is at most 73. Consequently the norm-74 sieve excludes two rank-two axes on all 393 orbits, conditional on the boundary-section bound and the small-class rank computation used for the coefficient menu. This argument uses no opposite-axis Gram coupling. [Boundary sections and their evidence status](../exceptional/PART3.md#4-explicit-boundary-sections-in-the-split-menu) · [Coefficient menu](#5-residual-scales-and-the-eight-mark-problem)

**Structural criterion, no general density conclusion.** For a fixed pair of primitive rows consider the actual relation locus together with the square-root cover, after removing the degenerate arrays. If it is finite and reduced over \(\mathbf Q\), then at sufficiently good primes the existence of a residue configuration on that locus is the existence of a fixed point of Frobenius on the finite set of geometric points. By Chebotarev, if the Galois action has an element with no fixed point, primes excluding those good configurations have positive density. The hypotheses do real work. A finite permutation action with no rational point can have a fixed point for every group element, as for the union of the three quadratic orbits of a biquadratic extension. A geometrically integral common curve over \(\mathbf Q\) instead has points modulo all sufficiently large good primes by the Weil bound, even after deleting finitely many points. The sieve's residue tests may also retain families whose lifts live only on special fibres. These phenomena prevent deducing an all-bounds sieve theorem from the observed last-prime counts. The coupled Gram argument is a global height restriction on actual boards and does not imply a single-prime obstruction for each larger coefficient pair.

**Written finite-prime limitation.** For any finite set \(T\) of sieve primes, take \(A=576\prod_{p\in T,\,p\ge5}p\) and the primitive profile \(q=(1,A,1)\). The signed row \((-1,A,1)\) has sum \(A\) and passes the preliminary tests. On the family \((1,0,0)\) the three additive weights agree. This row meets the total divisibility rule at both \(2\) and \(3\), since \(64\cdot9\mid A\), and at each \(p\ge5\) in \(T\), since \(p\mid A\). Thus \((q,q)\) survives every place in \(T\). A prime schedule that covers all coefficient bounds by `Allowed` must use unbounded primes.

## 5. Residual scales and the eight-mark problem

**Written consequences of the height and content inequalities.** If one rank-two axis is residual at a fixed \(\delta>0\), then \(n<e^{2\delta}\) and, with \(D=nk^2>e^{3/2}\),
\[
k>e^{3/4-\delta},\qquad \frac{k}{n}>e^{3/4-3\delta},\qquad
\prod_i\sqrt{g_i}>e^{3/4-\delta}.
\]
The third inequality follows from \(D/\operatorname{lcm}_i g_i<e^{2\delta}\) and pairwise coprimality. Thus a shallow common pole condition puts most of the step into three pairwise coprime line-content squares. In this sector the earlier sufficient criterion \(2e^2\le K_n^7\) for independence has already failed. For fixed \(n\), the earlier Faltings argument proves finiteness of primitive boards in that class. It does not make the finite sets uniform in \(n\). The earlier shared-support criterion bounds \(S_D=\prod_{p\mid D}p^{v_p(S)}\) by \(9\rho^4/4\) if all signed sums are nonzero and \(128\rho^2/(3\sqrt3)\) in the zero-sum case, where \(\rho=\log(2e^2)/\log K_n\). In particular all prime support of \(S\) cannot lie in that of \(D\) on a rank-two axis. [Prior support and denominator bounds](../../reviews/prior-squares/REVIEW.md#44-support-denominators-and-descent-caps)

A board-dependent strengthening of the common-depth floor is explicit in the putative two-rank-two case. Put
\[
\beta_D=\tfrac14\log(6m/S)-\tfrac16\log2,\qquad
\beta_S=\tfrac14\log(6m/D)-\tfrac16\log2,
\]
and let \(a_S\) be the second largest of the three lower height bounds \(\frac12\log(N_j/g'_j)\). In (6) one can use \(K_S/2+\beta_D\) for the \(D\)-axis and \(b_S=K_D/2+\beta_S\) for the \(S\)-axis, without replacing the steps by \(e^{3/2}\). Put \(F=L-\frac12\log2-2\beta_D\). If \(F>0\), one necessarily has
\[
\mu_D\ge K_D\ge
\max\!\left\{0,\ \tfrac14\big(\sqrt{F^2+16F a_S}-F\big)-2\beta_S\right\}.
\]
Indeed if \(b_S<a_S\), the Schur argument gives some \(S\)-axis height \(h\le 2b_S^2/(a_S-b_S)\). All \(D\)-axis diagonals exceed \(L-\tfrac12\log2-h\), and their row radii are at most \(K_S+2\beta_D\le h+2\beta_D\). Rank deficiency therefore forces \(2h>F\), whence \(4b_S^2+F b_S-F a_S>0\). Its positive root is below \(a_S\), so the lower bound is automatic when \(b_S\ge a_S\). Interchanging the axes gives the other bound. This uses the board's own data in addition to the uniform \(L/20\) estimate in §1. A prime-by-prime floor from the pole filtrations alone cannot be larger than their minimum over the generators, because at each prime a generator attains that minimum. Individual excesses require the cross-height and Gram argument or an additional constraint on the combination.

**Auxiliary coefficient menu using the reported small-class computation.** The Gram referee combines Heard's rank list for squarefree \(n\le150\) with monotonicity of the earlier height floor in each divisor class of six. This gives \(\mu\ge 4L_{\rm old}(n)>3.3304\) for a rank-two marked axis, and hence \(\|\lambda\|_\infty<0.347(L+0.347)\). In particular \(e\le10^{12}\) gives a norm bound of nine, including for a single residual axis. At \(e\le10^{70}\) the same inequality gives a norm bound of \(56\), so the larger sieve excludes \((2,2)\) in that range conditional on the small-class rank computation, independently of §1. This auxiliary bound uses the reported finite rank computation and is independent of the argument in §1. [Gram referee, §6(d)](../../reviews/squares-gram/REVIEW.md#d-optional-remarks)

**Counting.** The earlier attack bounds the number of boards with any rank-two axis and \(e\le E\) by \(o(E^{2/7})\). Its all-height count for at least one step class \(n\le Y\) is \(o(Y)\). Under that prior result, even a single residual axis at fixed \(\delta\) contributes \(o(E^{2\delta})\) boards up to \(E\). In the \((2,2)\) sector, the claimed argument §1 gives zero boards with a residual axis, and hence zero with both axes residual. Zero for the entire sector also uses the exact sieve. The rational base images in the affine chart \((d,s)\) belong to the image of the dominant degree-two map \((d,u)\mapsto(d,u^2-1)\), so they are thin in that chart. This gives no thinness result relative to the square-root surface itself, and the counting bound by itself is not such a result. [Prior count and evidence scope](../../reviews/prior-squares/REVIEW.md#2-established-work-by-topic)

### Eight marks and mixed relations

**Written scope.** With four distinct positive step classes, the eight-mark joint Gaussian rank is the sum of the two axis ranks plus two, since each diagonal mark is nontorsion in its own character. Hence joint Gaussian rank at most six forces \((2,2)\), and the claim of §1 then gives the exclusion. Coincident classes require the merged marked ranks. A relation with Gaussian coefficients splits into two integer relations by complex conjugation and each integer relation splits by quadratic character. The six-mark sieve therefore does not automatically test the new mixed directions.

At an odd prime where all steps used in one block are units, there is a direct finite-field extension. For a common positive square class choose a reference step \(F\) and test each \(\Delta/F\) for a square in the residue field. If it is square choose \(u^2=\Delta/F\), and scale that mark by \((x/u^2,y/u^3)\) onto \(E_F\). Test the proposed relations in one common group. The lift of a true block has these square ratios. Choose ordinate signs once per mark across all tested rows. Independent per-row signs would be a conservative relaxation. When some step vanishes, valuations and leading units determine the rational scaling before reduction. In particular leaving all such charts unrestricted admits the degenerate \(D\equiv S\equiv0\) families, so that relaxation cannot certify a mixed exclusion by itself.

An exact formal test at two is already available. For marks in one block with positive steps \(\Delta=nk_\Delta^2\), their normalized pole parameters on \(E\) satisfy \(v_2(\tau)=v_2(\Delta)/2\) because all board roots are odd. Moreover \(\tau/\sqrt n\) is rational. For any nonzero integer coefficient \(c\), the leading valuation of \(\tau([c]P)\) is \(v_2(c)+v_2(\Delta)/2\) and its leading term is \(c\tau(P)\). This follows by multiplication by odd units and repeated doubling, since \([2]T=2T+O(T^3)\) on the integral model and every initial depth is at least \(3/2\). Formal addition shows that the least such valuation occurs at least twice, with an even number of occurrences at the least valuation after dividing by the common \(\sqrt n\) and the minimum rational power of two.

As a consequence, there is **no unit-coefficient relation supported on both diagonal marks and one mark from each axis**. If the four marks have one class, then \(v_2(D)=v_2(S)\) is impossible because one diagonal step has valuation exactly one higher than the axial valuations. If the axial valuations differ, both diagonal steps have the smaller valuation, so three marks attain the minimum. If the four marks split into classes, singleton blocks are impossible. In a split into two pairs, the diagonal mark of step \(S+D\) cannot be paired at unit coefficients with any other mark. Its normalized abscissa \(m/(S+D)\) is strictly smaller than every other normalized abscissa: \((m-S)/D>m/(S+D)\), \((m-D)/S>m/(S+D)\), and \(m/(S-D)>m/(S+D)\) after \(S>D\). Equality up to sign would force equal abscissae. The same \(2\)-adic parity argument excludes a unit-coefficient triple with both diagonals and an axial mark whose step has the smaller dyadic valuation. It leaves the larger-valuation axial triple and general coefficient supports. Thus there is a mixed-direction exclusion, while a sieve for every bounded-coefficient joint-rank-six configuration with coincident classes is unfinished. [Eight-mark geometry](../exceptional/REPORT.md#1-six-and-eight-marks)

## 6. Precise Lean targets

1. **Crossing content.** For primitive positive square data \(C_{ij}=m+iS+jD\) with \(m>D+S\), show \(\gcd(g_i,g'_j)=1\), \(g_i g'_j\mid C_{ij}\), and \(2 M_i N_j>m C_{ij}\). For each axis show that at least two of the three \(g_i\) satisfy \(g_i^2\le D\).
2. **Rank-two Schur certificate.** For a real positive semidefinite \(3\times3\) symmetric matrix of rank two with \(G_{11},G_{22}\ge a>b\ge0\) and \(|G_{ij}|\le b\) off the diagonal, prove \(G_{33}\le 2b^2/(a-b)\). Prove the rational inequalities \(2(179/1000)^2/(3/8-179/1000)<327/1000\) and \((29/25)\cdot20(1+7/240)<24\).
3. **Singular mark.** For \(p\ge5\), with primitive board data and \(p\mid\gcd(D,M_i)\), prove exactly one \(M_i\) vanishes modulo \(p\). After scaling by \(p^{2u},p^{3u}\) with \(2u=\min(v_p(D),v_p(M_i))\), give the hypotheses that the other two marks are formal, and the remaining mark is finite smooth. In a reduction homomorphism, prove that the order of its image divides its coefficient when the exact three-term relation is zero. Keep the standard reduction theorem as a named input.
4. **Finite certificate.** Define the finite normalized configurations directly by the nine square residue predicates, and \(\mathrm{Allowed}(p,m,d,s,q)\) by the displayed cusp, finite group, or order-divisibility test. For a disjoint rectangle cover prove \((q,q')\in R_p\Longrightarrow\forall(m,d,s),\ \neg(\mathrm{Allowed}(p,m,d,s,q)\land\mathrm{Allowed}(p,m,s,d,q'))\) over the normalized configurations. For the compact certificate of §4, with \(F=\bigsqcup_i F_i\), prove that iterating intersection with \(U_p\) from each \(F_i\times F\) gives final sets whose union equals the final set obtained from \(F\times F\). All row sets being empty then implies the same finite cover. These finite decisions use the separate arithmetic statement that an actual board satisfies \(\mathrm{Allowed}\).
5. **Eight-mark parity.** If \(\tau_i/\sqrt n\in\mathbf Q_2\) and each \(v_2(\tau_i)\ge3/2\), a nonzero exact formal relation requires even multiplicity of the minimum \(v_2(c_i)+v_2(\tau_i)\). State the doubling leading-term identity and the formal addition estimate as separate hypotheses, then discharge them from the integral \(j=1728\) formal group.

[Existing tangent, secant and odd-depth algebra](../../EffectiveHeights/Squares.lean) · [Existing dyadic duplication gcd and parity](../../EffectiveHeights/SquaresDuplication.lean)


