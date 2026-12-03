# T5 · Magic squares of squares on congruent-number twists

**Independently refereed.** The six-mark surface has sharp Habegger index \(s_0=2\), giving bounded height up to joint Gaussian rank \(6-s_0=4\) on the ordinary open. For a primitive board the magnitude of an odd-prime off-diagonal term in \(2\langle P_i,P_j\rangle\) equals the minimum pole depth **on the opposite axis**. The four sign patterns at a prime and the dyadic shift are explicit. Programme B bounds relation coefficients using the squarefree step class or common pole depth together with the central root \(e\). [Index review](../reviews/squares-index/REVIEW.md) · [Gram formula review](../reviews/squares-gram/REVIEW.md)

## 1. Marks and their ambient surface

Write \(m=e^2\). Solving the eight magic-sum equations puts the nine cells in the additive array \(L_{ij}=m+iS+jD\), for \(i,j\in\{-1,0,1\}\), with the magic layout
\[
\begin{pmatrix}
m+S&m-S-D&m+D\\
m-S+D&m&m+S-D\\
m-D&m+S+D&m-S
\end{pmatrix}.
\]
All lines sum to \(3m\). Reversing the additive axes and interchanging them permits \(S>D>0\). Positivity then gives \(m>S+D\). A primitive board has \(\gcd(m,D,S)=1\), since a prime dividing the three divides every root. A progression of three square residues mod \(4\) is constant, by inspection of \(0,1\). All nine cells therefore share one residue mod \(4\), and primitivity makes all roots odd. In particular \(8\mid D,S\).

A single square progression \(a^2,c^2,b^2\), with positive step \(D=c^2-a^2=b^2-c^2\), marks \(P=(c^2,acb)\) on \(E_D\colon y^2=x^3-D^2x\). It is a double. For
\[
U=(c+a)(c+b),\qquad V=U(a+b),
\]
\((U,V)\) lies on \(E_D\), and its tangent of slope \(a+b+c\) doubles to \(P\). The three factors \(U,U-D,U+D\) are the products of two of \(a+c,b+c,a+b\). The other ordinate sign gives the negative point and comes from the negative half. Conversely a point in \(2E_D(\mathbf Q)\) with \(x>D\) gives a positive square progression over \(\mathbf Q\), by the standard halving criterion for a cubic with three rational roots. Any finite list of such progressions on one \(E_D\) can be given a common integral step by clearing their root denominators with a common square scale.

On \(E_D\) the three marks have \(x(P_i)=M_i=m+iS\). Interchanging \(D,S\) gives the other triple. The axis labels refer to the parallel triples of the additive array. Both additive diagonals also give one mark each, at middle \(m\), on steps \(S-D\) and \(S+D\). Thus the principal model uses six marks on two step models, and the optional model uses eight on four. A square class can occur several times. Here \(D=n k^2\) with squarefree \(n>0\), and \((x,y)\mapsto(x/k^2,y/k^3)\) identifies \(E_D\) with \(E_n\). The latter is a quadratic twist of \(E:y^2=x^3-x\), through
\[
(X,Y)=(x/D,y/D^{3/2}).
\]
Its quartic-twist parameter as a \(j=1728\) model is \(-n^2\), whose ratio with the coefficient \(-1\) is a square. The automorphism \([i](X,Y)=(-X,iY)\) gives the CM over \(\mathbf Q(i)\). Robertson's dictionary is explained in Heard §1. The explicit halving and the two-axis model also occur in the same owner's earlier attack. The projective surface of square roots has independently been described as a complete intersection of six quadrics in \(\mathbf P^8\). [Heard, §1–2](https://github.com/rheard/magic-squares-rank-one/blob/main/paper/rank1-exclusion.pdf) · [Auel–Singer, §2](https://arxiv.org/abs/2609.09351)

Set \(r=m/D,\ t=S/D\) and use \(L_{ij}/D=r+it+j\), where the index \(i\) here is an integer. The six abscissae are
\[
R_i=r+it,\qquad C_j=(r+j)/t.
\]
Let \(T\subset E^6\) be the Zariski closure of all six ordinate choices on this chart. The square classes of the radicands over \(\mathbf C(r,t)\) are the three row products \(\prod_j(r+it+j)\) and the three column products \(t^{-3}\prod_i(r+it+j)\). A square product would have row and column bits \(u_i,v_j\) with \(u_i+v_j=0\) over \(\mathbf F_2\) at each cell line. All six bits would agree, and the order along \(t=0\) forces them all to be zero. Thus the cover is geometrically irreducible of degree \(64\), finite on the chart, and has dimension two. The projective root surface itself is a finite cover of the plane of magic entries by squaring coordinates, also of dimension two.

For the optional diagonal marks, the new abscissae are \(r/(t-1)\) and \(r/(t+1)\), and each new radicand is the product of its three cell factors divided by \((t\mp1)^3\). Valuations along \(t=1,-1\) force the two additional exponent bits to vanish in any square product. Thus this eight-mark cover has degree \(256\), still of dimension two. Neither cover has any identically constant nonzero linear relation on its marked points over \(\mathbf Z[i]\), even with a nonzero constant on the right. Changing only the sign of one ordinate would give \([2\alpha]P=O\) identically on a nonconstant coordinate if its coefficient \(\alpha\) were nonzero. The abscissa progressions, doubling identities, and possible relations after specialization are separate from these identities in the elliptic group.

All normalized marks at a physical board are real. A Gaussian relation among them modulo torsion splits into its real and imaginary integer relations by complex conjugation. Distinct rational quadratic characters of \(\sqrt n\) likewise split the integer relations. Thus the merged Gaussian rank is the sum of the rational marked ranks **after collecting all marks of the same step class into one group**. In the product \(E^3\times E'^3\) the relevant geometry is that of \(E^6\) over \(\overline{\mathbf Q}\), since both factors are isomorphic there. The twists only govern this specialization of the ranks.

## 2. Sharp Habegger index

**Written proof.** A fiber of any one coordinate projection through a point of the surface contains a curve by the dimension theorem. This curve lies in a coset of codimension one, so the index-one ordinary open is empty. At index two, \(T\) itself cannot be anomalous, since it is in no proper coset. A curve of \(T\) is anomalous precisely when it lies in a coset of codimension at least two.

Each pair of abscissae is algebraically independent. Two \(R_i\) recover \(r,t\) by subtraction and two \(C_j\) do so by transposition. A mixed pair recovers \(t=(R_i+j)/(C_j+i)\) and then \(r\). For the extra abscissa \(z=r/(t\pm1)\), substituting \(r=z(t\pm1)\) makes every other coordinate nonconstant in \(t\) for generic \(z\), including the other diagonal. The pullbacks \(\omega_k=dX_k/Y_k\) of an invariant differential therefore have \(\omega_k\wedge\omega_l\ne0\) for \(k\ne l\). Each wedge has a distinct character under the independent sign changes. If \(q_1,q_2\) are independent homomorphisms from the ambient power to \(E\), the pullback of their differential wedge has coefficients the \(2\times2\) minors of their two coefficient rows. At least one minor is nonzero and the distinct characters prevent cancellation. Thus every such \(q=(q_1,q_2)\) is dominant on the surface.

Every codimension-two anomalous curve lies in an exceptional fiber of one of these maps, by Poincaré reducibility in a power of \(E\). Each map has a proper closed locus of positive-dimensional fibers. Over \(\mathbf C\) their countable union cannot cover the surface, and Rémond's openness of the ordinary locus makes its complement a nonempty Zariski open. Equivalently, the hypothesis of Habegger's Corollary 2 holds. This proves \(s_0=2\) in both embeddings. Through any point of that open, the index-one anomalous curves are exactly the curve components of fibers of nonzero homomorphisms to \(E\). There is no curve through that point contained in a coset of codimension two. A generic frozen coordinate in the six-mark model gives an explicit family. Fixing \(R_i=x_0\) leaves the line \(r=x_0-it\). The two remaining row and three column characters stay independent by the six cell-line valuations and the valuation at \(t=0\). The degree-\(32\) cover of this line has six distinct finite cell intersections, \(0\), and infinity as branch points, each with inertia two. Its smooth model has genus \(33\) by Riemann–Hurwitz. A column fiber is the same after transposition. In particular freezing two distinct coordinates cannot sweep the surface by curves. [Habegger, introduction and Cor. 2](https://user.math.uzh.ch/habegger/abvar.pdf)

Habegger's Theorem 1 at \(\varepsilon=0\) gives bounded height on the ordinary open for rank at most \(6-s_0=4\) for the principal model, or at most \(8-s_0=6\) for the eight-mark model. Bounded height there bounds the naive heights of the rational \(R_i\) by §3. Since two recover \((m:S:D)\), this gives finitely many primitive rational boards. The primitive integral representative is unique. The sharp generic index does not settle whether all admissible points lie in the open. The same owner's earlier attack excludes exceptional curves on it with linear or conic base image, and its residual argument excludes those with a two-coordinate relation. Those prior written results have partial Lean checks. The remaining exceptional curves through physical points still need classification. [Habegger, Theorem 1](https://user.math.uzh.ch/habegger/abvar.pdf)

## 3. Exact height and local Gram entries

**Written proof.** Use \(\widehat h\sim h(x)/2\) and \(\langle P,P\rangle=\widehat h(P)\). PARI's one-point \(\texttt{ellheight}\) equals \(2\widehat h\), and its two-point form equals \(2\langle\cdot,\cdot\rangle\). All formulas use \(X=x/D\) and apply to any affine rational point on \(E_D\). For the identity point use \(\widehat h(O)=0\).

For a place \(v\) put \(d_v(P)=\frac12\log^+|X(P)|_v\). For an axis, set \(k_v=\min_i d_v(P_i)\), \(K=\sum_v k_v\), and \(X_i^{\mathrm{ex}}=\sum_v(d_v(P_i)-k_v)\). Write \(a_0=\log(2)/3\). Then
\[
\widehat h(P_i)=K+X_i^{\mathrm{ex}}+\xi(P_i),\qquad
\xi=-\tfrac14\log(2)\,\mathbf1_{v_2(X)=0}+\xi_\infty,\qquad
0\le \xi_\infty\le a_0.
\]
Here \(v_2(0)=+\infty\). For a distinct-abscissa pair set
\[
A_{v,ij}=\tfrac12\big(d_v(P_i+P_j)-d_v(P_i-P_j)\big).
\]
Then the exact symmetric Gram entry is
\[
2\langle P_i,P_j\rangle=\sum_v A_{v,ij}
 +\tfrac12\big(\xi(P_i+P_j)-\xi(P_i-P_j)\big).
\]
The pairing error is bounded in absolute value by \(7\log(2)/24\) for arbitrary rational pairs, or by \(\log(2)/6\) for doubles, whose dyadic corrections vanish. For a same-class cross-axis pair the same general pair formula applies after rescaling to one twist. Equal abscissae give \(Q=\pm P\) and pairings \(\pm\widehat h(P)\). Cross-class pairs pair to zero by Galois invariance and a Galois element reversing one character relative to the other.

To derive the correction, the duplication map in homogeneous \(X\)-coordinates is
\[
F(A,B)=\big((A^2+B^2)^2,\ 4AB(A^2-B^2)\big).
\]
Telescoping the limit of \(4^{-j}h(X(2^jP))/2\) gives a correction at each place by summing \(4^{-j-1}\) times \(\frac12\log(\|F\|_v/\|(A,B)\|_v^4)\). A fixed coordinate rescaling changes \(h\) by at most a constant and hence does not affect the limit. The two forms have no common zero mod odd \(p\), so the local summands vanish there, including at \(p\mid D\). At \(2\), for reduced integral coordinates, the gcd valuation is two exactly when both are odd, and zero otherwise. The new numerator is odd and the denominator even, including the projective case \([1:0]\), so only the first iterate can contribute a dyadic correction. At infinity let \(w=\min(|X|,1/|X|)\), with \(w=0\) at \(0,\infty\). The first form dominates the second in absolute value, by the two square identities \((A^2+B^2)^2\mp4AB(A^2-B^2)=(A^2\mp2AB-B^2)^2\). Thus the archimedean correction is the series
\[
\xi_\infty=\sum_{j\ge0}4^{-j-1}\log(1+w_j^2),\qquad
w_{j+1}=\frac{4w_j(1-w_j^2)}{(1+w_j^2)^2}.
\]
Every summand is between zero and \(4^{-j-1}\log 2\). [Voutier–Yabuta, §2, for the normalization](https://arxiv.org/abs/1009.0872)

### Finite places

Use \(v_p(p)=1\), extended to \(\mathbf Q_p(\sqrt D)\). In the following local table write pole depths in valuation units \(k_i=\max(0,-v_p(X_i))/2\), so \(d_p(P_i)=k_i\log p\), and let \(h=v_p(X_i-X_j)\). The slope \((Y_i\mp Y_j)/(X_i-X_j)\) distinguishes the two entries. A formal parameter at a pole is \(\tau=-X/Y\), of valuation \(k_i\). Formal addition satisfies \(v(\tau(P\pm Q))=v(\tau(P)\pm\tau(Q))\) when both points have positive depth, because the power series factors by the linear term with unit quotient. The identity \(X-1/X=\tau^{-2}\) gives
\[
v(X_i-X_j)=v(\tau_i-\tau_j)+v(\tau_i+\tau_j)-4k
\]
when both poles have depth \(k>0\). Indeed the factor \(1+1/(X_iX_j)\) is a unit.

| Condition at odd \(p\) | Unordered depths of sum and difference | Rule if the depths differ |
| --- | --- | --- |
| Both poles, unequal depths | \(\min(k_i,k_j),\min(k_i,k_j)\) | |
| Both poles, equal depth \(k\) | \(k,h+3k\) | The difference is deeper for \(\tau_i/\tau_j\equiv1\), the sum for \(-1\) |
| Exactly one pole | \(0,0\) | |
| Both integral, \(h=0\) | \(0,0\) | |
| Both integral, \(h>0\), \(Y_i,Y_j\) units | \(0,h\) | The difference is deeper for \(Y_i/Y_j\equiv1\), the sum for \(-1\) |
| Both integral, \(h>0\), above one two-torsion branch | \(q,h-q\), with \(q=\min(v(Y_i),v(Y_j))\) | The difference is deeper for \(Y_i/Y_j\equiv1\), the sum for \(-1\) |

For a mixed integral/pole pair both results are integral, since at odd \(p\) the good model \(E\) reduces the pole to \(O\). For two integral abscissae the sum or difference depth is exactly \(\max(0,h-v(Y_i\mp Y_j))\) by the slope formula. The two ordinate valuation contributions come from
\[
(Y_i-Y_j)(Y_i+Y_j)=(X_i-X_j)(X_i^2+X_i X_j+X_j^2-1).
\]
At a branch \(X_i\equiv X_j\in\{0,\pm1\}\) the second factor is a unit for odd \(p\), so the valuations sum to \(h\) and the smaller is \(q\). Away from a branch the smaller is zero and the larger is at least \(h\). This proves the integral cases. Equal depth of an ordinate or parameter is required only when the sign test affects the output.

For any axis at odd \(p\), the three valuations \(v_p(M_i)\) are either equal or two equal with one larger. This follows by reducing \(m+iS\) after removing \(\min(v_p(m),v_p(S))\). The pole depth multiset is consequently \(\{k,k+x,k+x\}\), allowing \(x=0\). The off-diagonal pattern is more rigid. Put \(d=v_p(D),\ s=v_p(S)\). If \(v_p(m)<\min(d,s)\), all three are poles with common depth, and the excess of the deeper sum/difference over the shallower across each pair is \(w=s-v_p(m)\). If \(s>d\) and \(v_p(m)\ge d\), the three marks are integral with the same reduction abscissa and the common pair excess is
\[
w=\big(s-d-v_p((m/D)^3-m/D)\big)^+ .
\]
In the branch case, below \(h=s-d\) the valuation of the distance from the branch is identical for all marks. At or above \(h\), at most one mark can have valuation \(>h\) and every pair has zero excess. In the remaining cases, equal-depth pole pairs have \(v_p(M_i)=s\) and \(h=-2k\), and integral pairs have distinct reduction abscissae for \(s\le d\). Both give \(w=0\). For \(w>0\) the three normalized parameters or ordinates have signs \(\epsilon_i\in\{\pm1\}\) relative to a reference mark. Thus \(A_{p,ij}=-\epsilon_i\epsilon_j w\log p/2\). There are four sign patterns modulo simultaneous reversal. The rational pairing uses only the two signs of a square root. If CM-rotated sums are also considered, \(\tau([i]P)=i\tau(P)\). Their extra deep pole cancellations require relative residue \(\pm i\), which for a rational relative ratio at an odd prime needs \(p\equiv1\bmod4\). This is separate from the rational sign patterns.

For the exact dyadic term of any distinct-abscissa pair on one twist put
\[
\delta=X_i-X_j,\quad B=(X_i+X_j)(X_iX_j-1),\quad C=2Y_iY_j.
\]
Then \(X(P_i\pm P_j)=(B\mp C)/\delta^2\). In valuation units the depth is \(\max(0,2v_2(\delta)-v_2(B\mp C))/2\). For both poles of equal depth \(k\) the two depths are \(k+1,h+3k-1\). Their parameter ratio is a rational \(2\)-adic unit, so exactly one of its distances to \(1,-1\) has valuation one and the other has valuation at least two. The deeper side is the difference for ratio \(1\bmod4\), the sum for \(-1\bmod4\). On a primitive axis all three depths are \(d/2\) and \(h=s-d\) or \(s-d+1\), because the endpoint pair differs by \(2S\). The coefficients are therefore
\[
A_{2,ij}=-\epsilon_i\epsilon_j\,\frac{s-2+v_2(i-j)}2\log 2.
\]
The endpoint pair has one extra half-unit, which cannot be discarded in an exact formula. More generally the three dyadic valuations \(v_2(M_i)\) are equal if \(v_2(m)<s\). If \(v_2(m)>s\), both endpoints have valuation \(s\). When \(v_2(m)=s\), the middle valuation is \(s\), one endpoint is \(s+1\) and the other is at least \(s+2\). This follows from reducing \(m/2^s\pm S/2^s\bmod4\).

### Coupling of the two axes

Let \(k_{p,D}\) be the minimum pole depth on step \(D\) in valuation units and let \(K_D^{\rm fin}=\sum_p k_{p,D}\log p\). For a primitive board and odd \(p\) the weight \(w\) on the \(D\)-step axis is exactly \(2k_{p,S}\).
When \(p\mid D,S\), primitivity makes \(m\) a unit, giving \(w=s=2k_{p,S}\). If \(p\mid S\), \(p\nmid D\), the \(D\)-axis integral formula has \(h=s\). The three factors \((m+iD)/D\) can have at most one positive valuation. Their product equals \(f(m/D)\) for \(f(X)=X^3-X\), so \(w=(s-\max_i v_p(m+iD))^+=2k_{p,S}\). If \(p\nmid S\), both sides are zero. At \(2\), \(k_{2,S}=s/2\), giving the explicit shift above. Thus the total unsigned finite mass in \(2\langle P_i,P_j\rangle\) is \(K_S^{\rm fin}-(1-\tfrac12 v_2(i-j))\log 2\). The line contents give the common pole depth
\[
K_D^{\rm fin}=\tfrac12\log\frac{D}{\operatorname{lcm}_i\gcd(D,m+iS)}.
\]

### The real place

For the positive choice of ordinates let \(u=X_i>1,\ v=X_j>1\), and use \(B,C,\delta\) from the dyadic formula. Both sum and difference are on the real identity component and have abscissae at least one. The algebraic identity \(B^2-C^2=\delta^2(uv+1)^2\) gives the exact log
\[
A_{\infty,ij}=\tfrac12\log\frac{|\delta|(uv+1)}{B+|C|}.
\]
A sign reversal of one point reverses this term. Since \(0<C\le B\) for the positive signs, replacing \(B+|C|\) by \(B\) incurs an error in \([-\frac12\log 2,0]\) in the displayed term. The log is nonpositive, and it can grow negatively at a real collision, so the exact real term is retained in the Gram formula. The diagonal depth is \(\frac12\log X_i\), and the height correction is bounded by the positive series above.

## 4. Rank and Programme B

**Literature inputs.** Bremner–Silverman–Tzanakis, Theorem 1.1, concerns strictly increasing *integral* abscissae on a squarefree congruent-number model in a rank-one subgroup, allowing torsion, with exceptions for the three finite two-torsion points and four triples with abscissae \((-6,-3,0),(-6,6,18),(0,6,12),(6,12,18)\) on \(E_6\). The primitive-board abscissae \(M_i/k^2\) are nonintegral because \(k\) is even and the \(M_i\) are odd. Heard's working paper Theorem 1.1 does cover both axes. It uses the primitive-divisor theorem for indices at least three for square-abscissa points on the minimal \(j=1728\) model, including Verzobio's correction, and the fact that \(2E_n(\mathbf Q)\) is torsion-free. A cyclic triple of doubles would have three distinct absolute indices on a square-abscissa generator, and a primitive denominator prime of the largest index contradicts the abscissa progression. Heard reports Lean verification modulo the primitive-divisor input and the rational torsion theorem. This argument uses a progression of the **three abscissae**, so arbitrary same-step triples can be cyclic. [Bremner–Silverman–Tzanakis, Eq. 3 and Theorem 1.1](https://www.math.uoc.gr/~tzanakis/Papers/BrSiTz.pdf) · [Heard, Theorem 1.1 and Remarks 5.1, 5.6](https://github.com/rheard/magic-squares-rank-one/blob/main/paper/rank1-exclusion.pdf) · [Voutier–Yabuta, Theorem 1.3](https://arxiv.org/abs/1009.0872) · [Verzobio, Theorem 1.3](https://arxiv.org/abs/2001.09634)

For distinct axis classes, the ordinary low-rank sector \(r\le4\) is exactly rank two on both axes. A single rank-two axis with the other of rank three gives rank five. For coincident classes the merged rank also counts any cross-axis relations, so the two axis ranks alone do not determine the result. The two diagonal marks are individually nontorsion, so with four distinct classes the eight-mark threshold \(r\le6\) again requires two rank-two axes. For any one axis put \(B_{ij}=\sum_v A_{v,ij}\) and \(H_i=\sum_v d_v(P_i)\). Rank deficiency forces at least one inequality
\[
H_i\le \tfrac12\sum_{j\ne i}|B_{ij}|+\tfrac16\log 2.
\]
Otherwise the true Gram is strictly diagonally dominant, using the nonnegative diagonal corrections and the pairing error for doubles. The formula in §3 bounds the finite portion of each row sum by the common depth of the opposite axis. Earlier unpublished work by the same owner gives additional rank-two restrictions, including \(2e^2>K_n^7\), several forbidden relation shapes, and a squared prime factor on each step absent from the other when both axes have rank two. These prior results have partial Lean certificates and are cited here as such.

**Written coefficient bound.** In a real Mordell–Weil lattice with norm squared \(\widehat h\), take \(N\) marked vectors of height at most \(H\) and rank \(r\). Let \(\mu\) be the minimum positive height in their span over \(\mathbf Z\). Choose \(r\) of the vectors with maximal \(r\)-volume, giving the sublattice \(\Lambda_0\) inside the generated lattice \(\Lambda\). The coordinates of any other vector in this basis have absolute values at most one by the maximal volume property. Their denominators divide \(I=[\Lambda:\Lambda_0]\). Multiplication by \(I\) gives \(N-r\) independent relations with every coefficient at most \(I\) in absolute value. Hadamard and Hermite give
\[
I=\frac{\operatorname{covol}(\Lambda_0)}{\operatorname{covol}(\Lambda)}
 \le \left(\frac{\gamma_r H}{\mu}\right)^{r/2}.
\]
For three marks of rank two, divide the one relation by its content to get the primitive generator with max norm at most \(\lfloor(2/\sqrt3)H/\mu\rfloor\). For higher relation rank the bounded vectors determine the saturated relation space, and their index inside its integer lattice can exceed one. In the present setting the marks are doubles, so their subgroups have no rational torsion. Masser's work supplies context for specialization of relations. [Masser, *Specializations of finitely generated subgroups of abelian varieties*](https://doi.org/10.1090/S0002-9947-1989-0974783-6)

On \(E_n\), Voutier–Yabuta give every nontorsion rational \(R\) the lower bound
\[
\widehat h(R)\ \ge\ L_{\rm VY}(n)
 =\tfrac18\log n+\begin{cases}
  \tfrac9{16}\log 2,& n\text{ odd},\\
  \tfrac5{16}\log 2,& n\text{ even}.
 \end{cases}
\]
This substitutes \(a=-n^2\) into their theorem for fourth-power-free \(a\). The same owner's earlier duplication estimate gives the additional floor \(L_{\rm old}(n)=\frac18\log K_n\) with \(b_n=4n(6/\gcd(6,n))^2\) and \(K_n=\sqrt{(b_n+1)^2+b_n^2}\). The point of using the lattice of **doubles** is that \(\mu\) is at least four times either floor. Every combination also retains at least the minimum pole depth at each prime, by closure of the formal group and its depth filtration. Its dyadic correction vanishes. Thus on one axis
\[
\mu\ge \max\{4L_{\rm VY}(n),\ 4L_{\rm old}(n),\ K_D^{\rm fin}\}.
\]
[Voutier–Yabuta, Lemma 2.2 quoting their sharp height estimates](https://arxiv.org/abs/1009.0872) · [Sharp height estimates, Theorem 1.2](https://doi.org/10.1142/S1793042113500176)

For the upper bound write \(X_i=A/B=M_i/D>1\) in lowest terms. On positive \(A>B\), the sum of the raw duplicated numerator and denominator is \((A+B)^4-4AB^2(A+2B)\). Reduction can only decrease the sum and the iterate remains \(>1\). The height limit gives
\[
\widehat h(P_i)<\tfrac12\log(A+B)
=\tfrac12\log\frac{M_i+D}{\gcd(M_i,D)}
<\log e+\tfrac12\log 2 .
\]
The first strict inequality follows by retaining the strict decrease at the first iteration. The primitive rank-two relation \(c\) on this axis therefore satisfies
\[
\|c\|_\infty<\frac{2}{\sqrt3}\frac{\log e+\tfrac12\log 2}{\max\{4L_{\rm VY}(n),4L_{\rm old}(n),K_D^{\rm fin}\}} .
\]
In particular, if \(\log n\ge\eta\log e>0\), or if \(K_D^{\rm fin}\ge\eta\log e>0\), the relation coefficients are uniformly bounded on that axis by the displayed formulas as \(e\) varies over integers \(e\ge2\). Distinct classes need each axis bound separately to bound both axis relations. In the coincident-class case the lattice lemma also applies directly to the merged marked vectors with the class bound and the minimum pole depths taken over all six marks. Without either growth condition the formula gives an effective bound depending on \(e\). Turning a finite coefficient menu into a finiteness statement on the exceptional locus requires analysis of the corresponding intersections. The two quadratic classes and shared rational parameters remain part of that analysis.

## 5. Reproduction and formalization targets

Numerical checks use [validate.gp](validate.gp). It builds same-step rational square progressions from rational doubles, tests structured multiples and random parameters, and adds pairs from independent points. The rank-one controls are pairs of same-step progressions. They do not form completed rational boards. The auxiliary one-point checks use torsion translates of the seed halves. All heights are computed in PARI and compared to the explicit correction series. The script tests the local types at the prime factors it can identify with bounded factorization and verifies the finite sum for complete supports. The raw comparison against the global Weil-height expression uses every place without factorization.

**Numerical evidence.** The run used 2,400 seeded random pairs, 450 structured cyclic pairs, and 18 controls from independent marks on the twists \(34,41\). It also exercised 3,000 primitive odd-prime coupling inputs and 900 pairs on synthetic dyadic axes. These latter checks use only finite-place data. The signed residuals below are PARI's height or pairing minus the leading logarithmic term. The corrected deviations measure the truncation and numerical evaluation of the exact correction series. For the pairing the two series are evaluated at \(P_i+P_j\) and \(P_i-P_j\), giving the observed \(3.2\cdot10^{-69}\) deviation after correction. The closed-form terms in board data for \(2\langle P_i,P_j\rangle\) leave a proved remainder \(|R|\le \log(2)/6\), observed within \(\log(2)/8\). [Independent referee report](../reviews/squares-gram/REVIEW.md#23-calibration-of-that-number)

| Comparison | Count | Observed residual range | Max corrected deviation |
| --- | ---: | --- | ---: |
| \(\widehat h\) on doubles | 5,736 | \([+0.000000013864,+0.173286758068]\) | \(6.428\cdot10^{-69}\) |
| \(\widehat h\) on auxiliary torsion translates of halves | 2,940 | \([-0.171953534802,+0.171704595323]\) | \(6.428\cdot10^{-69}\) |
| \(2\langle P_i,P_j\rangle\) on same-step pairs | 2,868 | \([-0.086592162016,+0.086629230281]\) | \(3.199\cdot10^{-69}\) |

The per-prime checks recorded 21,939 nonzero odd-prime signed entries, including 11,443 at \(p\equiv3\bmod4\). The 123 pairs with complete identified support also passed the full finite sum check. The bounds in §3 are proved bounds. The table gives empirical ranges only.

~~~sh
nice -n 19 gp -q -f squares/validate.gp
~~~

### Lean-ready statements

These are proposed targets. The listed algebraic identities are exact in the PARI check, and none of the new statements is kernel-checked here.

1. For \(a,c,b,D\) in a characteristic-zero field with \(D=c^2-a^2=b^2-c^2\), \(abcD\ne0\), put \(U=(c+a)(c+b),V=U(a+b),\lambda=a+b+c\). Then \(V^2=U^3-D^2U\), \(2V\lambda=3U^2-D^2\), \(\lambda^2-2U=c^2\), and \(\lambda(U-c^2)-V=abc\), assuming \(U,V\ne0\) for the affine tangent.
2. With \(A,B\in\mathbf Z\) coprime, the two homogeneous duplication forms have gcd \(4\) if \(A,B\) are odd and \(1\) otherwise. After division by the gcd the numerator is odd and the denominator is even. For \(A>B>0\) their sum before reduction is \((A+B)^4-4AB^2(A+2B)\). The sup norm over \(\mathbf R\) is always \((A^2+B^2)^2\).
3. For six exponent bits over \(\mathbf F_2\), \(u_i+v_j=0\) for all nine pairs and \(\sum_j v_j=0\) imply all bits vanish. For eight bits impose these same equations and the vanishing of the two diagonal bits. Two separate statements suffice for the wedge calculation. For each \(k<l\) among the eight abscissae of §2, \(\partial(X_k,X_l)/\partial(r,t)\ne0\) in \(\mathbf Q(r,t)\). In a vector space over a field of characteristic different from two, nonzero eigenvectors for an action of \((\mathbf Z/2)^N\) with pairwise distinct characters are linearly independent.
4. For odd prime \(p\) and nonzero integers \(m,D,S\), let \(d=v_p(D), s=v_p(S), r_p=v_p(m)\). Define \(w=s-r_p\) if \(r_p<\min(d,s)\), \(w=(s-d-v_p((m/D)^3-m/D))^+\) if \(s>d\) and \(r_p\ge d\), and \(w=0\) otherwise. Then \(w=(s-\max_{j=-1,0,1}v_p(m+jD))^+\). Use \(v_p(0)=+\infty\) and \((-\infty)^+=0\). This arithmetic lemma isolates the opposite-axis identity from elliptic addition.
5. For \(X_i\ne X_j\) and \(Y_\nu^2=X_\nu^3-X_\nu\), the two secant coordinates in §3 satisfy \((B-C)(B+C)=(X_i-X_j)^2(X_iX_j+1)^2\). On positive real \(X_i,X_j>1\) prove \(0<|C|\le B\). The valuation table then separates into the polynomial identities, the ultrametric minimum cases, and the named formal-group addition hypothesis.

