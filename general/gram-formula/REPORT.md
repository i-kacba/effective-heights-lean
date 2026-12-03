# Gram matrices and short relations on twists of a fixed elliptic curve

**Status.** The Gram formula, height comparisons, short-relation bounds and the pencil in §7 are independently refereed written deductions. Section 6 identifies which cube constants come from the same owner’s earlier attacks. The exact certificate in §7 locates the dependent rational parameters \(t=\pm1\) on \(t\ne0,\infty\). Its numerical height check is separate. [Independent referee](../../reviews/general/REVIEW.md) · [Stage III statements and prior art](../theorem/SUMMARY.md)

## 1. The local Gram identity

Let \(k\) be a number field, \(B/k\) a geometrically integral quasi-projective variety with a specified projective embedding, and \(F\in k(B)^\times\). Use a chart \(U\) where \(F\) is regular and invertible and the listed rational sections are defined. Use the following three models, in characteristic zero. In the last row \(f(X)=X^3+AX+B_0\) is separable, after a fixed choice of short model. The notation \(x,y\) refers to a point on the moving model. The table gives its coordinates on the fixed curve at a lift \(w^m=F\), and a function \(t=X^q\) on the base.

| moving model | fixed model \(E\) | \(m\) | \((X,Y)\) | \(q\) | \(t\) |
|---|---|---:|---|---:|---|
| \(y^2=x^3+F\) | \(Y^2=X^3+1\) | 6 | \((x/w^2,y/w^3)\) | 3 | \(x^3/F\) |
| \(y^2=x^3+Fx\) | \(Y^2=X^3+X\) | 4 | \((x/w^2,y/w^3)\) | 2 | \(x^2/F\) |
| \(F y^2=f(x)\) | \(Y^2=f(X)\) | 2 | \((x,wy)\) | 1 | \(x\) |

The cover is a \(\mu_m\)-torsor on \(U\), possibly disconnected. Calling it cyclic refers to the geometric deck action, or to a connected component over a field containing the roots of unity with its actual deck group. The resulting maps \(f_i:U'\to E\) are equivariant for the automorphism in the table induced by \(w\mapsto\zeta w\). On a smooth projective resolution of a geometric component, rational maps to \(E\) extend by the extension theorem for maps to abelian varieties. After subtracting a constant they factor through its Albanese. The induced homomorphisms intertwine the deck action on the Albanese with its action on \(E\) (use the component stabilizer if necessary). Over a splitting field this is the corresponding character part, or its conjugate pair over \(\mathbf Q\) up to isogeny. No elliptic factor of the Albanese of \(B\) is assumed. The local proof only uses the maps on the cover.

Fix a finite list of marks \(P_i\). Enlarge it to include the differences \(P_i-P_j\) or the sums \(P_i+P_j\). More generally use any finite list of integral or endomorphism combinations. Enlarge the constant field to \(k_0\) to define the indicated endomorphisms when necessary. These commute with the deck action in the cases here, so their boundary functions \(t_R\) belong to \(k_0(B)\). For an identically zero group element use height and local proxy zero throughout. At a specialization with a nonconstant combination equal to \(O\), use the same zero convention, or remove that explicitly described coincidence locus. Exclude base points of chosen rational coordinate presentations or use a regular chart for them. All formulas involving intersections require the evaluated section to differ from \(O\).

Use \(|p|_v=p^{-1}\), ordinary real and complex modulus, and weights \(n_v=[k_v:\mathbf Q_v]/[k:\mathbf Q]\) (at infinity the denominator field is \(\mathbf R\)). Write \(h\) for the absolute logarithmic projective height and normalize \(\widehat h\sim h(X)/2\). The pairing has \(\langle P,P\rangle=\widehat h(P)\). For \(R\ne O\) put
\[
 e_v(R)=\frac{\log\max(1,|t_R(b)|_v)}{2q}.
\]
Initially take places of \(k_0\). Summing over \(k\) means grouping all places above each \(v\), with the corresponding local relative weights. For \(k\)-sections and ordinary sums and differences one can take \(k_0=k\).

**Standard height comparison.** Untwisting preserves the canonical height, and polarization recovers the Gram entries from heights of points and their differences. Rubin–Silverberg already make the fixed-curve comparison for quadratic twists in the proof of Proposition 4. Voutier–Yabuta compute the local heights on the sextic and quartic models. Theorem 1 specifies fixed-model error bounds for the three chosen invariant coordinates. [Silverman, VIII.9](https://doi.org/10.1007/978-0-387-09494-6) · [Rubin–Silverberg](https://arxiv.org/abs/math/9912249) · [Voutier–Yabuta, sextic](https://arxiv.org/abs/1305.6560v4) · [Quartic](https://arxiv.org/abs/1104.4645)

**Theorem 1.** There are explicit \(L_E,U_E\ge0\), depending only on the chosen fixed equation, such that for every specialization, twist and lift
\[
 \widehat h(R)=\sum_v n_v e_v(R)+\epsilon(R),\qquad -L_E\le\epsilon(R)\le U_E.
 \tag{1}
\]
The canonical height on the left can be taken on the twist or on \(E\). Thus a good-place Gram entry, weighted in the final sum by \(n_v\), is
\[
 g_{ii,v}=e_v(P_i),\qquad
 2g_{ij,v}=e_v(P_i)+e_v(P_j)-e_v(P_i-P_j).
 \tag{2}
\]
For \(i\ne j\) the error on **twice** the pairing in (2) belongs to \([-2L_E-U_E,2U_E+L_E]\). Alternatively use \(e_v(P_i+P_j)-e_v(P_i)-e_v(P_j)\) and negate that error interval. Both proxies apply at every place. All unbounded contributions, including those at primes dividing \(F(b)\), are retained.

**Proof and general constants.** The isomorphisms in the table preserve \(O\) and its symmetric polarization. The absolute canonical height on \(E\) is \(\frac12\lim_{j\to\infty}4^{-j}h(X([2^j]R))\), with \(X(O)=\infty\). On the fixed short equation \(Y^2=X^3+AX+B_0\), duplication on the projective line is given by the coprime binary quartics
\[
 \Phi=(X^4-2AX^2Z^2-8B_0XZ^3+A^2Z^4,\;4Z(X^3+AXZ^2+B_0Z^3)).
\]
Coprimality follows from separability. At a finite zero of the second, the first is \((3X^2+A)^2\) in the affine chart, nonzero by separability. At infinity the first is 1. For a sup norm write
\[
 d_v(\xi)=\log\|\Phi(\xi)\|_v-4\log\|\xi\|_v .
\]
This is homogeneous of degree zero. Compute two Bézout identities \(T^7=C_T\Phi_1+D_T\Phi_2\), \(T=X,Z\), by inverting the degree-seven Sylvester matrix. \(C_T,D_T\) are cubics. Use the maximum absolute coefficient of an array at finite places and the sum of absolute coefficients at infinity. Let \(u_v\) be the maximum of 1 and the two quartic norms, and \(\ell_v\) the maximum of 1 and the norms of the two arrays consisting of all coefficients of \((C_T,D_T)\). Then
\[
 -\log\ell_v\le d_v(\xi)\le\log u_v .
\]
Indeed, normalize \(\|\xi\|_v=1\) by scaling with a coordinate of maximal absolute value. Its seventh power has norm 1. These estimates also work in every local extension. The constants are \(L_E=\sum n_v\log\ell_v/6,\ U_E=\sum n_v\log u_v/6\). Outside infinity, coefficient denominators and primes where the resultant is a nonunit, both bounding constants may be taken to be 1 on an integral model. One can equivalently specify as good every integral prime with smooth reduction and unit 2.

Telescoping the global projective heights gives the exact correction
\[
 \epsilon(R)=\tfrac12\sum_v n_v\sum_{j\ge0}4^{-j-1}d_v(\Phi^j(X(R):1)).
 \tag{3}
\]
Evaluate upstairs if necessary. Only a fixed finite set of places contributes. The local weights over a base place add to its weight. After \(N\) terms the global tail is in \(4^{-N}[-L_E,U_E]\). Use homogeneous input when an iterate is infinity. For \(R=O\) the correction also vanishes since \(\Phi(1,0)=(1,0)\). Now \(h(X)=h(t_R)/q\). This proves (1). Polarization proves (2). This proof uses standard duplication and canonical-height facts in place of a Tate-series computation. Standard Néron local heights also decompose the canonical height. Choices of local constants can redistribute bounded terms. [Silverman, *The Arithmetic of Elliptic Curves*, Chapters III, VII, VIII](https://doi.org/10.1007/978-0-387-09494-6)

**Divisors.** At a good finite place let \(K\) contain \(b'\) and the maps, let \(\mathfrak p\mid p\), let \(e=e(\mathfrak p/p)\), and let \(s:\operatorname{Spec}\mathcal O_{K,\mathfrak p}\to\mathcal B'\) be the point on a proper graph model carrying the maps to the smooth elliptic model. Such a model is obtained by taking the closure of their simultaneous graph after compactification and spreading out. Alternatively composition with the individual sections into the elliptic model suffices. For \(D_R=f_R^*(O)\) an effective Cartier divisor when the image is not contained in \(O\), put \(i_{\mathfrak p}(s,D_R)=\operatorname{ord}_{\mathfrak p}s^*D_R\). For a horizontal nonzero value,
\[
 e_{\mathfrak p}(R)=(\log p/e)\, i_{\mathfrak p}(s,D_R).
 \tag{4}
\]
Away from \(O\), \(X\) is integral. At \(O\), \(X\) has pole order two with unit leading term in the formal parameter \(-X/Y\). This proves (4), including after ramification. Formula (2) now gives the requested intersection numbers, with \(D_{ij}= (f_i-f_j)^*(O)\). Replace \(f_j\) by \([\zeta]f_j\) for rotated differences. No normal-crossings assumption enters (1)–(4). A normal-crossings chart, if used, expresses intersection with a divisor as the multiplicity-weighted sum of valuations of its local equations. At the finitely many places of bad model behavior use (1), even at a point of very large depth.

For strict descent of rotated terms to boundary functions over \(k\), form the monic product of \(T-t_R^\sigma\) over all \(d=[k_0:k]\) embeddings, allowing repeated roots. Its coefficients are rational functions over \(k\). The average of the rotated proxies over a place is its logarithmic Mahler measure divided by \(2qd\). At a finite place Gauss's lemma identifies that measure with the log of the coefficient sup norm. At infinity that log differs from the logarithmic Mahler measure by at most \(\max(d\log2,\frac12\log(d+1))\), via the elementary symmetric functions and Jensen's inequality applied to the squared boundary modulus on the unit circle. This gives another finite list on \(B/k\) with an explicit extra error if desired.

## 2. Small universal constants for the special fixed equations

For \(Y^2=X^3+1\) take
\[
 L_E=\log(72)/6,\qquad U_E=\log(9)/6 .
 \tag{5}
\]
Here \(\Phi=(X(X^3-8Z^3),4Z(X^3+Z^3))\). At \(p=2\), on the sup-unit sphere, either \(X\) is a unit and the first coordinate is a unit, or \(Z\) is a unit and the second has norm \(|4|\). At \(p=3\) only the unit-unit case could contract by more than zero. \(X^3-8Z^3\) and \(X^3+Z^3\) differ by \(9Z^3\), giving lower bound \(|9|\). At infinity the upper bound is 9. On \(|Z|=1\) write \(x=X/Z\). If \(|x^3+1|\ge1/2\) the second coordinate has modulus at least 2. Otherwise \(|x|>2^{-1/3}\) and \(|x^3-8|>8\). On \(|X|=1\) write \(s=(Z/X)^3\). If \(|1-8s|<1/2\) then \(1/16<|s|<3/16\) and \(4|s|^{1/3}|1+s|>1/2\). This proves the lower bound \(1/2\) in both charts, hence (5), even over complex and ramified extensions.

For \(Y^2=X^3+X\) take \(L_E=\log(32)/6,\ U_E=\log(8)/6\). Here \(\Phi=((X^2-Z^2)^2,4XZ(X^2+Z^2))\). By symmetry use the chart where the unit coordinate is 1 and the other is \(z\). At 2, if \(|1-z^2|\ge |2|\) the first coordinate has norm at least \(|2|^2\). Otherwise \(|z|=1,\ |1+z^2|=|2|\). This gives a lower bound \(|2|^3\). The upper bound at infinity is 8. If \(|1-z^2|\ge1/2\) the first coordinate has modulus at least \(1/4\). Otherwise \(|z|>1/\sqrt2\) and \(|1+z^2|>3/2\). Other primes have good reduction.


## 3. Stage III. A pointwise specialization theorem

Use the embedding height \(h_B\) on the base. Suppose each \(t_i\) is presented on the admitted chart by two homogeneous forms of degree \(d_i\) in the embedding, with no simultaneous zero at the points under consideration. Let \(c_i\) be the sum of the weighted logs of the maximum of 1 and the two coefficient norms from §1. Then
\[
 H(b)=\max_i\{(d_i h_B(b)+c_i)/(2q)+U_E\}
 \quad\text{satisfies}\quad \max_i\widehat h(P_i(b))\le H(b).
 \tag{6}
\]
Indeed evaluate the forms on homogeneous coordinates at each place and sum. Cancellation can only improve this upper bound. Multiple charts can be combined by taking a maximum. One may substitute any stronger verified bound.

Let \(\Lambda=\langle P_1(b),\ldots,P_n(b)\rangle/\mathrm{tors}\), with its positive definite height norm \(\|P\|^2=\widehat h(P)\), and let \(r\) be its integral rank. For \(0<r<n\) suppose \(\|P\|^2\ge M(b)>0\) for every nonzero vector of \(\Lambda\). In particular one may take a Lang-type bound \(c_1\mathcal D([F(b)])-c_2\) wherever positive, or its maximum with a uniform floor. Put \(s=n-r\), and let \(\gamma_r\) be Hermite's constant in the convention \(\lambda_1^2\le\gamma_r\,\mathrm{covol}(\Lambda)^{2/r}\). An explicit substitution in all dimensions is \(\gamma_r\le4\,\mathrm{vol}(B_r(1))^{-2/r}\) by Minkowski's convex body theorem.

**Standard short-relation method.** Masser’s Theorem E uses a height upper bound and a positive height minimum to control integral relations. Barroero–Capuano apply it in the proof of Lemma 6.1. The determinant argument below keeps the marked rank explicit and distinguishes the saturated lattice modulo torsion from the exact kernel. [Masser, chapter record](https://doi.org/10.1017/CBO9780511897184.016) · [Barroero–Capuano](https://arxiv.org/abs/1412.3252)

**Theorem 2.** There are \(s\) independent relations modulo torsion, spanning the rational relation space, with integer coefficients of modulus at most
\[
 D_*=\left(\frac{\gamma_r H(b)}{M(b)}\right)^{r/2}.
 \tag{7}
\]
The entire saturated relation lattice has an integral basis with coefficients of modulus at most \(sD_*\). For the exact kernel of the map into \(E_{F(b)}(k)\) there is an integral basis with bound \(s\,|T|D_*\), where \(T\) is the torsion subgroup of the subgroup generated by the marks. Alternatively multiply the \(s\) short independent relations by the torsion exponent to get independent exact relations. The distinction matters in using a finite list of subgroups or torsion translates. The zero-rank case gives the standard basis modulo torsion and torsion orders for independent exact relations. At full rank the relation lattice is zero.

**Proof.** Choose \(r\) marks of largest nonzero parallelotope volume, generating \(\Lambda_I\). Their index \(D=[\Lambda:\Lambda_I]\) is their volume divided by the covolume of \(\Lambda\). Hadamard gives volume at most \(H^{r/2}\). Hermite gives covolume at least \((M/\gamma_r)^{r/2}\). Each other mark \(P_j\) has pivot coordinates \(a_{ij}/D\) with \(a_{ij}\in\mathbf Z\), since \(D\Lambda\subset\Lambda_I\). Replacing pivot \(i\) by \(P_j\) shows \(|a_{ij}|\le D\) by maximal volume and Cramer's rule. The relations with a single \(D\) at their nonpivot position are independent. This proves (7).

Projection onto the nonpivot coordinates identifies the saturated kernel with the kernel of \(\mathbf Z^s\to\Lambda/\Lambda_I\). The latter has index \(D\) because the nonpivots generate the quotient. A column Hermite normal form basis for an index-\(D\) sublattice of \(\mathbf Z^s\) has all entries of modulus at most \(D\) (the pivot product is \(D\) and the other reduced entries are bounded by pivots). On lifting a basis vector, each forced pivot coefficient is a sum of at most \(s\) terms, each of modulus at most \(D\), by the preceding coordinate bound. For exact relations do the same in the full marked group \(G\). The pivot subgroup \(G_I\) maps isomorphically to \(\Lambda_I\), giving \([G:G_I]=D|T|\). The real pivot-coordinate ratios are the same. This gives the last bound.

**Class height and exceptional regimes.** For a fixed number field put
\[
 \tau_m([F])=\min_{z\in k^\times}h(Fz^m).
\]
Northcott makes this minimum attainable and computable by finite enumeration up to \(h(F)\) and an \(m\)-th-power test in \(k\). For any nontorsion rational point in the twist fiber, one can represent its class by the corresponding function below in \(k^\times/k^{\times m}\).
\[
 R_6(t)=\frac{t^2}{(t+1)^3},\qquad R_4(t)=\frac{t}{(t+1)^2},
 \qquad R_2(t)=t^3+At+B_0 .
 \tag{8}
\]
In each of the first two equations, \(F=(y/x)^m R_m(t)\). The excluded cases \(x=0\) or \(y=0\) give torsion (at \(x=0\) on a sextic twist the point is a flex). In the quadratic case \(F=R_2(t)/y^2\). Zeros give 2-torsion. In all cases \(O\) is already excluded. Homogenize numerator and denominator of \(R_m\) to \(d=3,2,3\) respectively. Let \(c\) be their coefficient upper constant as in (6). From \(\tau_m\le h(R_m(t))\le d\,h(t)+c\), (1) gives the unconditional floor
\[
 \widehat h(P)\ \ge\ (\tau_m-c)/(2qd)-L_E .
 \tag{9}
\]
The class and field here must match the group in which the minimum is taken.

Over \(\mathbf Q\) one often knows the signed \(m\)-power-free integral representative \(d_0\) of the class. In each of the first two cases \(t=a/b\) in lowest terms gives the integral representative \(a^2 b(a+b)^3\) or \(ab(a+b)^2\). The identities follow by multiplying (8) by a sixth or fourth power. In the quadratic case take \(A,B_0\in\mathbf Z\) after a fixed rescaling and use \(b(a^3+Aab^2+B_0b^3)\). In each case \(|d_0|\) divides the modulus of that nonzero integer. Bounding it by its homogeneous degree and coefficient norm gives three explicit lower bounds.
\[
\begin{array}{c|l}
m& \text{lower bound on }\widehat h(P)\\\hline
6&(\log|d_0|-3\log2)/36 -L_E\\
4&(\log|d_0|-2\log2)/16 -L_E\\
2&(\log|d_0|-\log(1+|A|+|B_0|))/8 -L_E .
\end{array}
\tag{10}
\]
**Standard slopes.** The sextic slope \(1/36\) is the worst case of Voutier–Yabuta, Theorem 1.2(d). Their quartic Theorem 1.2 gives \(1/16\). Le Boudec, §2.2, deduces the quadratic slope \(1/8\) from his Lemma 3 (positive squarefree \(d\)) in the normalization \(\widehat h\sim h(x)/2\). Compare Silverman (1984), Theorem 6, for twists in general. Equations (8)–(10) give a common elementary proof with sufficient additive constants. The published CM estimates can be sharper according to sign, residue or Tamagawa type. [Sextic](https://arxiv.org/abs/1305.6560v4) · [Quartic](https://arxiv.org/abs/1104.4645) · [Quadratic](https://arxiv.org/abs/1404.7738) · [Silverman (1984), Theorem 6](https://doi.org/10.1215/S0012-7094-84-05118-4)

For completeness there is an explicit, usually very small, positive floor \(\delta\) covering all classes. Set \(d_{\rm abs}=m[k:\mathbf Q]\), \(h_0=2(1+L_E)\), \(C=\lceil 2^{d_{\rm abs}}\exp(d_{\rm abs}h_0)\rceil\), and
\[
 N=1+2\sum_{j=1}^{d_{\rm abs}}j(2C+1)^{j+1},\qquad \delta=N^{-2}.
\]
The untwisted point and all its multiples have coordinates in a field of degree at most \(d_{\rm abs}\). Height at most 1 implies \(h(X)\le h_0\). The primitive integral minimal polynomial of a degree-\(j\) abscissa of that height has coefficients bounded by \(2^j\exp(jh_0)\), by its Mahler measure and the elementary symmetric functions. Thus \(N\) bounds the total number of possibilities for points of height at most 1, including \(O\). If a nontorsion point had height at most \(N^{-2}\), its multiples \(0,\ldots,N\) would give \(N+1\) such points. The very same count bounds \(|T|\), since all torsion heights are zero and the untwisting maps are injective on the fiber. Take the maximum of \(\delta\) and any applicable lower bounds, or a separately certified common formal-group floor. The use of a fixed field is essential here.

For specified \(\eta>0\), define an explicit exceptional regime by \(\mathcal D([F(b)])<\eta h_B(b)\), where \(\mathcal D\) is \(\tau_m\) in (9) or \(\log|d_0|\) in (10). Outside it, if \(M\ge c_1\mathcal D-c_2\) and \(H\le a h_B+c_0\) with nonnegative constants, \(h_B\ge\max(1,2c_2/(c_1\eta))\) implies \(H/M\le2(a+c_0)/(c_1\eta)\). Below that cutoff use \(\delta\). Consequently only finitely many saturated relation lattices occur there, with an explicit box containing a basis for each, and a finite torsion offset list over bounded degree. This arithmetic regime can be Zariski dense. It is different from the geometric anomalous locus of §4. This conclusion bounds coefficients of a choice of relations. It gives no height bound on a positive-dimensional relation locus without further geometry or arithmetic. Constants are absolute in the specialization point and the twist, for the stated fixed field, equation, presentation and \(\eta\).

**CM rank.** For an order \(\mathcal O=\mathbf Z+\mathbf Z\theta\) of endomorphisms, adjoin its field of definition to \(k\) and apply the result to the \(2n\) marks \(P_i,[\theta]P_i\) over that field. Their free integral rank is \(2r\) when the \(\mathcal O\)-rank of the original marks is \(r\), and \(\widehat h([\theta]P)=\deg(\theta)\widehat h(P)\). Pair integer coefficients to obtain \(\mathcal O\)-relations. A maximal independent subset over \(\mathrm{Frac}(\mathcal O)\) has \(n-r\) members. This also supplies an additive generating set without assuming the relation module is free over \(\mathcal O\). Use (9) and the adjusted field degree if the minimum is taken over the enlarged field. For rational points on the two rational CM twist families, conjugation gives \(\sum(a_i+b_i\theta)P_i\) torsion only if both integer sums are torsion. To see this, subtract the conjugate relation and use that \(\theta-\bar\theta\) is an isogeny. Here the ordinary rational rank is already the marked CM rank and the relations can be chosen over \(\mathbf Z\) up to torsion.

**Specialization on a curve (standard).** Under Silverman’s zero-trace hypothesis the specialized canonical heights, divided by a degree-one base height, converge to the generic heights. Failure of injectivity has bounded base height, hence only finitely many rational exceptions. Stewart–Top, Lemma 1, use this on nonsplit twist pencils. Rubin–Silverberg, Proposition 2.3, specialize independent sections on their parameter curves with only finitely many exceptions. Section 7 identifies the exceptional values on one particular pencil. [Silverman, Theorems B–C](https://doi.org/10.1515/crll.1983.342.197) · [Stewart–Top](https://pure.rug.nl/ws/files/15661651/1995JAmMathSocStewart.pdf) · [Rubin–Silverberg](https://www.math.uci.edu/~krubin/preprints/rank4.pdf)

**Higher-dimensional specialization (standard precedents).** Néron–Serre gives thinness of failure of injectivity. Masser (1989) gives a quantitative almost-all theorem as reported by Wong. The 1989 paper remains unread in full, so the comparison uses the publisher’s abstract and Wong’s formulation. Formula (7) instead bounds word coefficients at an individual dependent specialization once its height ratio is known. The finite-union counting statement requires the additional fiber hypotheses of Theorem 5a. [Néron, Ch. IV §1, Theorem 6](https://www.numdam.org/item/BSMF_1952__80__101_0/) · [Serre, §11.1](https://page-one.springer.com/pdf/preview/10.1007/978-3-663-14060-3_11) · [Masser (1989)](https://doi.org/10.1090/S0002-9947-1989-0974783-6) · [Wong, Introduction](https://arxiv.org/abs/1409.3255) · [Theorem 5a](../theorem/THEOREM.md#31-all-three-twists-over-every-fixed-number-field)


## 4. Stage I. The exact test on the leading matrices

Write \(W\) for the closure of the marked image of the cover in \(E^n\), on an irreducible component under consideration. For an index \(0\le s\le n\), remove every irreducible positive-dimensional \(Y\subset W\) contained in a coset of an abelian subvariety of dimension \(a\) with \(\dim Y>s+a-n\). Denote the complement by \(W^{\mathrm{oa},[s]}\). Let \(s_0\) be the least index with nonempty such open. This index depends on the embedding. For a point of geometric endomorphism rank at most \(n-s_0\), its coordinates belong to an algebraic subgroup of codimension at least \(s_0\). Indeed, take independent endomorphism relations modulo torsion and multiply through to kill torsion. Habegger's bounded-height theorem applies to these points in \(W^{\mathrm{oa},[s_0]}\). Rémond studies exceptional subsets and bounded height for intersections with subgroups as well. This qualitative conclusion is about image height. Converting it to the height of a base point requires a separate height comparison in the reverse direction to (6). In particular a free base factor ignored by all the sections can have arbitrary height. For the nine-cell application the separate Stage 0 report recomputes \(s_0=6\) by a written proof with exact finite checks, awaiting independent review. This gives rank at most 3 on the ordinary locus. [Stage 0 index calculation](../../classical/geometry/REPORT.md) · [Habegger (2009), definition and bounded-height theorem](https://doi.org/10.1007/s00222-008-0170-6) · [Rémond (2009), *Intersection de sous-groupes et de sous-variétés III*](https://doi.org/10.4171/CMH/183)

Here is a precise additional hypothesis sufficient for an **explicit** conclusion. Fix the presentation open. Specify a geometric exceptional subset \(Z\), for example the pullback of a separately computed anomalous locus, together with the undefined charts. Fix real symmetric matrices \(A_1,\ldots,A_m\), a finite family of compact sets \(\mathcal C_j\) in the simplex of weights, and numbers \(a>0,\ b_0,B_{\rm pat}\ge0\). For every admitted point one must establish, with explicit nonnegative weights \(w_\nu\),
\[
 \left\|\sum_v n_v g_v-\sum_{\nu}w_\nu A_\nu\right\|_{\rm op}\le B_{\rm pat},
 \qquad T=\sum_\nu w_\nu\ge a h_B-b_0,\qquad
 (w_\nu/T)_\nu\in\bigcup_j\mathcal C_j\quad(T>0).
 \tag{11}
\]
Local patterns can be weighted by valuations of boundary equations, with subdivisions by their ordering, residues or place. The essential global input is the restriction on *simultaneously realized* masses. If each local remainder is bounded separately, the sum of those bounds must be finite. A uniform positive error at arbitrarily many primes would not suffice. Equation (1) gives a separate bound \(B_{\rm ht}\) on \(\|G-\sum n_v g_v\|_{\rm op}\), e.g. the largest row sum using (1)–(2). Let \(B_*=B_{\rm ht}+B_{\rm pat}\).

For integral rank \(r_*\) define \(\mathcal P_{r_*}\) to consist of positive semidefinite real symmetric matrices of rank at most \(r_*\). For the geometric CM condition over general \(k\) use the doubled real Gram matrix and \(r_*=2(n-s_0)\), or the equivalent Hermitian formulation. Using just \(n\) original marks is justified when \(r_*=n-s_0\) bounds their integral rank. For \(r_*<N\) in dimension \(N\) the exact distance in operator norm is
\[
 d_{r_*}(A)=\max\{0,-\lambda_N(A),\lambda_{r_*+1}(A)\},\qquad
 \lambda_1\ge\cdots\ge\lambda_N .
 \tag{12}
\]
Indeed Weyl's eigenvalue bound gives the lower inequality, and retaining the largest \(r_*\) positive eigenvalues, setting the others to zero, attains it.

**Theorem 3.** If the certificate supplies \(\delta>0\) with
\[
 \min_{j,\ c\in\mathcal C_j} d_{r_*}\!\left(\sum c_\nu A_\nu\right)\ge\delta ,
 \quad\text{then}\quad
 h_B(b)\le (b_0+B_*/\delta)/a
 \tag{13}
\]
for every admitted specialization with Gram rank at most \(r_*\). For \(T>0\) compare \(G/T\in\mathcal P_{r_*}\) to the normalized leading matrix using (11). The distance is at most \(B_*/T\). The case \(T=0\) is immediate. Compactness makes disjointness of the normalized image from \(\mathcal P_{r_*}\) equivalent to strict separation. It is necessary and sufficient for this *uniform positive-gap certificate on the supplied data*. Intersection with the cone need not produce any arithmetic point or disprove bounded height. Positive semidefiniteness of each individual \(A_\nu\) is unnecessary. When they are all positive semidefinite the kernel of a positive-weight sum is the intersection of its active kernels, giving a shorter rank test if the allowed supports and faces are known.

For rational or real algebraic inputs given by polynomial inequalities, disjointness and a rational lower bound can in principle be certified by real quantifier elimination using principal minors for positivity, rank minors, and norm constraints \(-dI\preceq A-P\preceq dI\). Compact polytopes may encode normalized cones or the convex hull of all local matrices, but a larger convex hull can lose the separation. A finite union retains distinctions imposed by global compatibility. To construct an arithmetic exceptional set, specify the allowed regions in (11) and exclude points whose computed weights lie outside them, or explicitly remove a neighborhood where \(d_{r_*}<\delta\). That last definition alone gives no control over the size or Zariski closure of the excluded set. An explicit geometric excluded set requires the additional lemma that outside that set all weights satisfy (11) and (13). Neither SNC nor equivariant Albanese maps prove this lemma. For the nine cells no general separation certificate is supplied here. The examples below do not settle that problem.

## 5. A phase calculation on the fixed sextic curve

This calculation explains two different numerical-looking lists of coefficients. Everything here is local at a prime above \(p\ge5\). Normalize the additive valuation \(v(p)=1\) and work in a field containing the necessary roots. On \(Y^2=X^3+1\) let \(P=(X,Y), Q=(X',Y')\), with nonzero abscissae and \(Y\ne Y'\), and \([\zeta](X,Y)=(\zeta X,Y)\), \(\zeta^3=1\). Write \(h=\max(0,-v(X)/2)\), \(h'\) similarly, and let \(d_\zeta\) be the depth of \(P-[\zeta]Q\) in the same valuation units.

For \(h\ne h'\) all three \(d_\zeta\) agree. For equal depths put \(a=\min(v(X),v(X'))+2h\), \(c=v(Y-Y')\). There is at most one deeper phase. Its extra depth above the other two is
\[
 B=(c-3a+3h)^+.
 \tag{14}
\]
When positive its label is the reduction of \(X/X'\), a cube root of unity.

**Proof.** Unequal pole depths either reduce to distinct points (one is \(O\)), or formal subtraction has valuation the smaller depth. For \(h=h'>0\) let \(z=-X/Y,\ u=-1/Y\). Then \(u=z^3+u^3\), \(v(z)=h,\ v(u)=3h\). Subtracting these equations gives \(v(u-u')=\sum_{\zeta}v(z-\zeta z')=c+6h\), since \(1-(u^2+uu'+u'^2)\) is a unit. Each summand is at least \(h\), and at most one can exceed \(h\) because the three reduced phases are distinct. Formal subtraction gives exactly \(v(z-\zeta z')\) because the formal difference factors as \((z-\zeta z')\) times a unit. Hence the bonus is \(c+3h\). In the preferred phase \(u/u'\equiv1\), so its label is \(X/X'\) on residues. For \(h=h'=0\) and \(c=0\) all differences have depth zero. For \(c>0\) and one unit abscissa, the equation gives two unit abscissae and a unique phase of equal reductions. The coordinate \(Y\) is étale there since \(3X^2\) is a unit, so that one depth is \(c\). If \(a>0\), equal reduced ordinates imply \(Y+Y'\) is a unit, and \(X\) is étale since \(2Y\) is a unit. The depths are now \(v(X-\zeta X')\). Their sum is \(c\) by the curve equation. All are at least \(a\). A strict excess occurs for at most one, giving (14) and its asserted label. The étale-coordinate statements follow by translating a residue disk to the formal group, where a parameter with unit derivative preserves valuation of differences there.

For \(R_\zeta=P-[\zeta]Q\), the identity \(1+\omega+\omega^2=0\) and invariance under the automorphism give
\[
 2\langle P,Q\rangle=(\widehat h(R_\omega)+\widehat h(R_{\omega^2})-2\widehat h(R_1))/3 .
 \tag{15}
\]
Expansion by polarization proves (15) over any number field. Use (1) on its three terms. The common local baseline cancels. Its good-place coefficient in \(2\langle P,Q\rangle\) is \(-2B/3\) for phase 1 and \(+B/3\) otherwise, times \(\log p\). For \(P+[\zeta]Q\) the contrast is negated. At 2, 3 and infinity use the exact depth contrast and (3), without inferring the good-prime pattern. Coincidences can always be evaluated by (1)–(2). With (5) the error on (15) after keeping all raw depth contrasts has modulus at most \(2(L_E+U_E)/3<0.720\), including complex and split places.


## 6. The cube specializations

The models, marks and the previous place-specific refinements in this section are credited to the same owner's earlier attacks. The good-prime coefficient computations below follow directly from (14)–(15). We also give a correction to an intermediate scalar identity. The sharper quoted error intervals were checked in the earlier internal referee report. They have not been independently refereed in this project.

**One transversal.** For a primitive integral triple \((a,b,c)\), \(abcD\ne0\), put \(D=(a^3-b^3-c^3)^2-4b^3c^3\). Take the three cyclic marks \(P_a=(4bc,4(a^3-b^3-c^3))\) on \(y^2=x^3+16D\). Direct substitution gives \(t(P_a)=4b^3c^3/D\). Define \(e_{v,i}=\log^+|t(P_i)|_v/6,\ k_v=\min_i e_{v,i},\ x_{v,i}=e_{v,i}-k_v,\ K=\sum k_v,\ X_i=\sum_v x_{v,i}\). Then (1) gives \(\widehat h(P_i)=K+X_i+\epsilon_i\), with general constants (5). The earlier sharper safe intervals are \([-0.5216,0.36621]\) for \(D>0\) and \([-0.50571,0.36621]\) for \(D<0\).

For \(p\ge5\), write \(V=v_p(D)\), \(\gamma=v_p(c)\), and let \(h_a,h_b,h_c\) be the three depths in units of \(\log p\). For the pair \(P_a,-P_b\) the ordinate difference on the twist is \(-8c^3\). On the fixed curve the quantities in (14) are \(c_{\rm loc}=3\gamma-V/2\) and \(a_{\rm loc}=\gamma+\min(v_p(a),v_p(b))-V/3+2h\) when the two depths equal \(h\). If at most one coefficient is a nonunit and \(c\) is the nonunit, then \(a,b\) are units,
\[
 h_a=h_b=(V-3\gamma)^+/6,\quad h_c=V/6,\quad B=V/2-3h_a=3x_{p,c}/\log p .
\]
This includes \(V=0\). For three units, \(h_a=h_b=h_c=V/6\) and \(B=0\). With a sole nonunit at \(a\) or \(b\), a positive \(V\) gives unequal pair depths and no bonus, while at \(V=0,\gamma=0\) (14) gives zero. With two nonunits \(V=0\) and (14) gives zero as well. If the bonus is positive, \(a^3\equiv b^3\bmod p\) and the phase is 1 precisely when \(a\equiv b\bmod p\), since the ratio of abscissae is \(b/a\). Apply the negative of (15) to the plus differences. Its two possible coefficients on \(x_{p,c}\) are **2 and −1**, independently of \(v_p(D)\).

For comparison with the compressed all-place packet formula, the chord calculation gives
\[
 N_c=(a^2+ab+b^2)^2-c^3(a+b),\qquad x(P_a+P_b)=4N_c/c^2.
\]
Indeed the slope from the two displayed marks is, up to sign, \(2(a^2+ab+b^2)/c\). At \(a=b\) the tangent gives the same formula. In the exceptional vertical case the specialized group law is used (under the stated nonzero conditions \(a=b\) gives ordinate \(-4c^3\ne0\)). For a local norm define
\[
 6\mu_c(v)=\log\|(4N_c^3,c^6D)\|_v-
 \log\|(4b^3c^3,D)\|_v-\log\|(4a^3c^3,D)\|_v.
\]
The product formula identifies the sum of these local quantities with the sum of the plus proxies from §1, even though choices of representatives change individual summands. Let \(A_{\rm fin}\) sum \(2x_{p,c}\) or \(-x_{p,c}\) at \(p\ge5\) as above, and \(2x_{p,c}\) at 2 and 3. The earlier finite/real estimates give
\[
 2\langle P_a,P_b\rangle-A_{\rm fin}-\mu_c(\infty)
 \ \in\
 \begin{cases}[-1.616,1.092]&D>0,\\{}[-1.600,1.060]&D<0.\end{cases}
\]
With \(2x_{\infty,c}\) in place of \(\mu_c(\infty)\), the earlier safe interval is \([-4.504,2.825]\). These refinements use additional inequalities at 2, 3 and the real place. If one keeps the three uncompressed phase contrasts there instead, (5) and (15) already give a proven absolute error less than 0.720 without any of those packet estimates. Only equal choices of local leading terms have comparable remainders.

**Scalar normalization correction.** Write \(H=\max(|a|,|b|,|c|)\), and sort \(B_i=\max(|D|,4|a_j a_k|^3)\) as \(B_1\le B_2\le B_3\) in this paragraph only. At a finite prime the two smaller depths agree. Three units give three equal depths, two nonunits force \(V=0\), and for a sole nonunit the two equal product valuations are the larger two. For every \(p\mid D\) at least two coefficients are units, giving maximal depth \((v_p(D)-v_p(4))^+\log(p)/6\). If \(D\) is even primitivity gives exactly two odd coefficients, and \(4\mid D\). The sum of finite maximal depths is therefore \(\log|D|/6-\mathbf1_{2\mid D}\log(2)/3\). At the real place the middle and smallest depth need not agree. The correct exact formula is
\[
 K+\sum_iX_i=\frac16\log(B_3B_2/B_1)-\mathbf1_{2\mid D}\frac{\log2}{3}.
 \tag{16}
\]
The formula with just \(B_3\) omits \(\log(B_2/B_1)/6\). At \((2,3,4)\), \(D=-23\) and the omitted term is \(\log(4/3)/2>0\). Consequently the previously stated interval holds.
\[
 \log H-\log(8)/6\ \le K+\sum_iX_i\le\log H+\log(5)/6.
\]
For its lower bound, either the second largest coefficient magnitude is at least \(H/2\), so \(4\max|a_ja_k|^3\ge H^6/2\), or the discriminant formula with the dominant cube isolated gives \(|D|\ge ((3/4)^2-1/16)H^6\). For the upper bound put \(A\ge B\ge C>0\) for the sorted coefficient magnitudes. If the middle product \(4A^3C^3\le|D|\), the ratio \(B_2/B_1=1\). Otherwise \(B_3B_2/B_1\le (4A^3B^3)(4A^3C^3)/(4B^3C^3)=4H^6\). To prove \(|D|\le5H^6\), scale the three cubes to \([-1,1]\), use separate convexity for the upper bound at vertices, and the discriminant form for the lower bound \(-4\).

**Same-axis pair.** This example uses the cell identities of the same owner's earlier work. Their interpretation for a full grid was initially reported without independent review. Write two cell points \(Z=(4u,4L)\), \(Z'=(4u',4L')\) on \(y^2=x^3+16D\), with \(L-L'=2G\). On a common axis \(G=T(B-A)\), where \(A,B,T\) are the two distinguished cube *values* and the third one. For example, with same-row neighboring rows shifted from \((A,B,T)\) by \(r,s\), their ordinate factors are \(rs-AB+G,\ rs-AB-G\), by expansion of the cell formulas. Transposition gives the same identity for columns. Assume \(uu'G\ne0\). Let \(V=v_p(D)\), \(m_0=\min(v_p(u),v_p(u'))\), \(h=(V-3v_p(u))^+/6\), and \(h'\) similarly. On the fixed curve \(c_{\rm loc}=v_p(G)-V/2\) and \(a_{\rm loc}=m_0-V/3+2h\). Accordingly (14) is zero for unequal depths and otherwise gives exactly
\[
 B_p=(v_p(G)+V/2-3m_0-3h)^+ .
\]
Use the **difference** contrast (15). A positive bonus contributes **\(-2B_p/3\)** when \(u/u'\equiv1\bmod p\), **\(B_p/3\)** otherwise, times \(\log p\). The baseline cancels. Average conjugate places after adjoining \(\omega\). At 2, 3 and infinity keep the direct contrast from (15). After conjugate averaging it is \(\frac19\log(\max(1,|t_\omega|)/\max(1,|t_1|))\) at a unique place, \(t_\zeta=t(Z-[\zeta]Z')\). The remainder is at most 0.720 in modulus by (5), comparable with the earlier unrefereed interval \((-0.695,0.592)\). This independently derives both good-place coefficients from the fixed-curve argument. It does not certify the sharper asymmetric interval.

## 7. A complete non-packet example

**Theorem 4 (written proof with an exact finite certificate).** For \(t\in\mathbf Q^\times\), take
\[
 (t^6+1)y^2=x^3+1,\qquad P=(t^2,1),\qquad Q=(t^{-2},t^{-3}).
\]
The two marks are dependent modulo torsion exactly for \(t=1,-1\). The free rank is 1 at each of these two points and 2 everywhere else. This is the marked rank, irrespective of the ambient Mordell–Weil rank. By conjugation as in §3 the same classification holds for geometric CM rank.

**Proof.** On \(w^2=t^6+1\) the marks become \((t^2,w)\) and \((t^{-2},w/t^3)\). The involution \(t\mapsto-t,\ w\mapsto w\) fixes \(P\) and negates \(Q\). Since each map is nonconstant, the marked image curve cannot lie in a translate of a proper abelian subvariety of \(E^2\). Indeed any constant endomorphism combination and its transform force twice the \(Q\) term to be constant, and then the \(P\) term too. Thus \(s_0=1\) here. On \(t\ne0,\pm1\), the addition law gives
\[
 x(P+Q)=p(t)/q_0(t),\quad x(P-Q)=p(-t)/q_0(-t),\quad
 p=-2t^3-3t^2-2t,\quad q_0=t^4+2t^3+2t^2+2t+1 .
\]
For example subtract \(t^2+t^{-2}\) from \((t^6+1)(t^{-3}-1)^2/(t^{-2}-t^2)^2\) and cancel. The two maps have degree 4. We give their precise height bounds. Homogenize \(p,q_0\) to degree 4. In the ordered basis \(P, tP,t^2P,t^3P,Q_0,tQ_0,t^2Q_0,t^3Q_0\) before homogenization (here \(P=p,Q_0=q_0\) designate polynomials only), linear combinations equal to \(1\) and \(t^7\) have respective coefficient vectors
\[
 (2,4/3,5/3,4/3,1,2,8/3,0),\qquad
 (4/3,5/3,4/3,2,0,8/3,2,1).
\]
Polynomial multiplication verifies both identities. Their coefficient sums are 12 and their only denominator is 3. The coordinate upper norm at infinity is 8. The argument of §1 now gives
\[
 -\log36\le h(x(P\pm Q))-4h(t)\le\log8 .
\]
Put \(L=\log72/6,\ U=\log9/6\). Since \(h(t^{\pm2})/2=h(t)\), both diagonal Gram entries are at least \(h(t)-L\). Polarization by both sums gives
\[
 |\langle P,Q\rangle|\le \big(\tfrac12\log288+L+U\big)/4.
\]
Dependence forces the smaller diagonal to be at most this bound, by strict diagonal dominance. Thus \(h(t)\le C=L+(\frac12\log288+L+U)/4\). Exactly \(e^{24C}=72^5\,9\,288^3<6^{24}\), so both parts of the reduced fraction have magnitude at most 5. This is a one-matrix instance of §4 with leading matrix \(h(t)I_2\).

Sign reversal changes only the sign of \(Q\). Inversion interchanges the marks under the rational isomorphism taking twist ordinate \(y\) to \(t^3y\) at parameter \(1/t\). It remains to check nine reduced fractions \(t=a/b\) with \(1\le b<a\le5\). For \(R=P,Q,S=P+Q,D=P-Q\) let \(H_R\) be the multiplicative height of the rational abscissa of its double on the **fixed** model. It is computed by applying \((x^4-8x)/(4(x^3+1))\) to the four displayed abscissae. Put \(H_0=\min(H_P,H_Q)\), \(I=\min(H_S,H_D)\), \(J=\max(H_S,H_D)\). The nine exact integer comparisons
\[
 H_0^{12}I^3>72^5\,9\,J^3
\]
imply strict diagonal dominance. Apply (5) to the doubles, bound each diagonal below by \((\log H_0/2-L)/4\), and the pairing in modulus by \((\log(J/I)/2+L+U)/16\). The finite loop in the certificate evaluates these inequalities including equality checks on the rational inputs. At \(t=1\) the marks coincide and \(x(2P)=-7/8\). \(8^3>72\) proves \(\widehat h(P)>0\) by (5). At \(-1\) they are opposites. [Exact integer certificate](certificate.gp)

**Numerical check (separate evidence).** PARI/GP 2.17.4 checked nine specializations, 36 points total, on the rational model \(y'^2=x'^3+(t^6+1)^3\), where \(x'=Fx,\ y'=F^2y\). It independently computed the two point sums and canonical heights, using half of PARI's bilinear normalization. The boundary sum with six local duplication corrections at 2, 3 and infinity differed from the canonical height by at most \(6.70\cdot10^{-5}\) in this sample, below the proven tail allowance \((\log72)/(6\cdot4^6)<1.741\cdot10^{-4}\). The largest corrected pairing discrepancy was \(1.32\cdot10^{-5}\) rounded up. The script also checks the finite divisor contribution from the denominator prime by prime. [Numerical check](check.gp)

Run each check from this directory.

~~~sh
nice -n 19 gp -fq certificate.gp </dev/null
nice -n 19 gp -fq check.gp </dev/null
~~~

## 8. Lean targets and remaining inputs

The following are proposed statements. This report supplies no Lean verification.

1. For the three rational functions (8), clearing denominators in the curve equation gives the displayed \(m\)-power identities, and over \(\mathbf Q\) the reduced integral class divides the corresponding integer binary form. For the binary quartics in §7, the two displayed coefficient vectors give the monomials \(X^7,Z^7\). The nine integer inequalities and \(8^3>72\), \(72^5\,9\,288^3<6^{24}\) are closed finite goals.
2. Let a degree-four projective self-map have step discrepancy in \([-\ell,u]\) on an orbit. For its limit normalized by one half, the omitted tail after \(j\) terms lies in \(4^{-j}[-\ell/6,u/6]\). Local-to-global weights over extensions add, and bounded per-entry errors give a maximum-row-sum operator bound.
3. For vectors \(p,q\) in a real inner-product space and an orthogonal operator \(\omega\) with \(I+\omega+\omega^2=0\), expand (15). A three-depth vector with one excess \(B\) has the two stated contrast coefficients. Over a valued field of residue characteristic \(>3\), three separated cube-root phases have at most one strict excess above the minimum when the two inputs have equal valuation.
4. For a finite full generating list of norm at most \(\sqrt H\) in a rank-\(r\) Euclidean lattice of squared minimum at least \(M\), maximal-volume pivots have index at most \((\gamma_rH/M)^{r/2}\). Prove the Cramer coefficient, saturation, Hermite-normal-form and finite-torsion refinements of Theorem 2 with exactly the three distinct bounds stated there.
5. For a real symmetric matrix \(A\) and \(0\le r<N\), distance in spectral norm from \(A\) to the PSD rank-\(\le r\) cone is (12). With a certified deficit \(\delta\), mass estimate \(T\ge a h-b_0\) and error \(B_*\), deduce \(h\le(b_0+B_*/\delta)/a\). The \(2\times2\) strict diagonal-dominance instance recovers §7.

Named arithmetic or geometric inputs for a modular formalization include the product formula and absolute heights under field extension, the canonical height as the duplication limit with torsion kernel and quadratic polarization, its compatibility with polarized isomorphisms and isogenies, Mordell–Weil discreteness over the fixed number field, formal parameter theory on a good integral model, and the geometric definitions/theorem of Habegger when making the comparison in §4. Hermite's inequality or Minkowski's theorem and the real spectral theorem can be separate named inputs. Voutier–Yabuta is needed only to import its sharper constants. For a claimed effective height cap on a new higher-dimensional embedding, the outstanding family-specific proof is precisely (11) and positive separation (13) on the specified ordinary locus, together with the anomalous-index computation when identifying it with the classical range.

