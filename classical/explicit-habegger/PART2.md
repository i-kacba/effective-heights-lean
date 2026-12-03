# Explicit sections for coordinate quotient orbits

**Audit of Part 1.** No correction to [REPORT.md](REPORT.md) was needed in this pass. Its numerical bound is on a dense open, and the unknown arithmetic section power affects the support, with no factor depending on that power in the number. The precise cancellation is as follows. In degree-one origin normalization write \(H=\hat h_M(P)\), \(h_\Phi=\hat h_L(\Phi P)\), \(m=6s\). The graph uses \(A=3\Phi^*L\), \(B=3M\), with Euclidean norms at infinity and sup norms at finite places. Their heights are the absolute spherical heights in the two Segre embeddings. Viada's Proposition 2.1 gives
\[
  |h_{\bar A}-3h_\Phi|\le9s,\qquad |h_{\bar B}-3H|\le81,
\]
since \(4+\log(110592)/4+\log(16)/2<9\) for the integral model \(E_0:y^2=x^3+16\). Arithmetic degrees on models over a number field are divided by its degree. A metric shift by \(\lambda\) multiplies the norms at every infinite place by \(e^{-\lambda}\) and raises the absolute height by \(\lambda\). The explicit estimates of Part 1 give \(A^4-\!4A^3mB>A^4/16\) before the perturbation, and \(\Delta=A_\varepsilon^4-4A_\varepsilon^3B_\varepsilon>2.65\cdot10^{17}\) after it. The permitted shift exceeds the numerical threshold given in (6) of Part 1, less than \(1.331\cdot10^{11}\). In particular \(\lambda=2\cdot10^{11}\log2\) works because \(\log2>2/3\). Yuan supplies some nonzero integral section \(\sigma\) of \(n(A-mB)\) strictly small for the shifted metric. At a point off its support the finite norms of \(\sigma\) on the integral model of the point are at most one. The infinite norms in the unshifted metric are less than \(e^{n\lambda}\). The product formula therefore gives \(n(h_{\bar A}-m h_{\bar B})\ge-n\lambda\). Dividing by \(n\), using the two model comparisons and \(h_\Phi\le3sH\), yields \(H\le[\lambda+9(s+9m)]/[3(m-3s)]\). With \(\log 2<0.6932\) this gives \(2.57\cdot10^9\) and \(2.21\cdot10^9\). The argument uses existence for the dense-open number. Neither \(n\) nor the individual section coefficients were evaluated there. The supports below are constructed directly without arithmetic Siu. [Yuan, Theorem 2.2](https://arxiv.org/abs/math/0612424) · [Viada, Proposition 2.1](https://arxiv.org/abs/1609.04615) · [Part 1 checks](check.py)

**Outcome, written proofs awaiting review.** For \(s=6\) or \(7\), omit a matching of respectively three or two edges of the transversal \(K_{3,3}\), retain the other readings \(I\), and take the rounded coordinate orbit \(\Phi=40\pi_I\). For all physical points satisfying the rounding height inequality \(h_\Phi\le3sH\), including points selected by rounding an annihilator frame, one has
\[
 \begin{array}{c|c|c}
 s& H &2\log Z\\ \hline
 6 & <3.85 & <20\\
 7 & <2.58 & <17.3 .
 \end{array}
\]
The bounds apply to ranks at most \(9-s_0=3\) and at most two, respectively, in these orbits, with \(s_0=6\). The constructed section has power \(n=1\) and boundary support. A direct descent by toric strata also gives a bound for this orbit on the entire ordinary open, including its boundary. No physical curves or points remain to be tested on these supports. The general non-coordinate rounded matrices are still missing a comparable construction.

## 1. The sections and their coefficients

**Proved here.** Index the bipartite graph by edges \((i,j)\) between an even and an odd transversal. Each vertex is a packet, and the three Cayley coordinates at that vertex have product one. On \(E_0\) write \([X:Y:Z]\) for the plane coordinates and write \(D_j\) for the pullback of the origin in coordinate \(j\). The sections \(Z_j,Y_j+4Z_j,Y_j-4Z_j\) of \(3D_j\) cut out the origin and the two flexes with multiplicity three. Let \(T=(0,4)\) and \(-T=(0,-4)\). The Cayley reading \(r=(Y+4Z)/(Y-4Z)\) is a morphism to \(\mathbf P^1\) of degree three and has values \(1,\infty,0\) at \(O,T,-T\).

Take the omitted matching \(J=\{00,11,22\}\) at \(s=6\), or \(J=\{00,11\}\) at \(s=7\). For each omitted \(j\), let \(p_j,q_j\in I\) be the other two slots at the same even vertex. These pairs are disjoint. Write \(p=p_j,q=q_j\). The packet relation gives \(r_j=(r_p r_q)^{-1}\). The difference of the two monomials representing \(r_j\) is
\[
 (Y_p-4Z_p)(Y_q-4Z_q)-(Y_p+4Z_p)(Y_q+4Z_q)
    =-8(Y_pZ_q+Z_pY_q).
\]
Define
\[
 g_j=\frac{Y_pZ_q+Z_pY_q}{Z_j}
 \in H^0(V,3D_p+3D_q-3D_j).
\tag{1}
\]
This section is regular on the whole compact image: where \(Z_j=0\) the ordinate packet equation rewrites (1) as \(- (Y_pY_q+16Z_pZ_q)/Y_j\), and \(Y_j\) is nonzero there. The same identity shows that its zero set on \(V\) is exactly the union of the two opposite-flex loci \((P_p,P_q)=(T,-T),(-T,T)\). For \(Z_j\ne0\), simultaneous vanishing of the two forms in \(p,q\) forces those pairs; if either point is \(O\), the two forms cannot both vanish. For \(Z_j=0\), the expression with denominator \(Y_j\) and the packet equation give the identical test. This checks the support even at compact boundary points.

Let \(k=40\), \(d_i=\#\{j:i\in\{p_j,q_j\}\}\) and \(m=6s\). An explicit section of \(3(L_\Phi-mM)\), under \([k]^*(O)\sim k^2(O)\), is
\[
   S=\prod_{j\in J} g_j^{\,m}\prod_{i\in I}Z_i^{\,k^2-m(1+d_i)} .
\tag{2}
\]
All exponents are positive in the second product. It is nonzero on the physical chart. This already works at \(n=1\) for the integral graph difference \(A-mB=3(L_\Phi-mM)\), so no search for a smaller positive power of that bundle is needed. The supports are Cartier divisors defined by (1)–(2). In the affine trivialization \(Z_i=1\) the numerator is \(\prod_j(y_{p_j}+y_{q_j})^m\). Its projective coefficient height is exactly \(|J|\log\binom m{\lfloor m/2\rfloor}\), since the pairs are disjoint and the coefficient tuple contains 1. These heights are \(68.78642\) and \(54.02321\) as upper decimal roundings.

These choices are the sparse coordinate representatives in the rounded menu, without a search over non-coordinate matrices of comparable norm. For the unscaled coordinate maps, the exact \(S_0,\dots,S_4\) of Part 1 are \((81,216,207,84,12)\) and \((81,252,285,138,24)\). Thus their Siu ratios are \(1/7\) and \(4/23\). If the rounding scale itself can be adapted to this restricted orbit, \(k=12\) is the smallest positive integer with \(k^2\theta>3s+1\) for the corresponding coordinate ratio \(\theta\). With \(m=3s+1\), the same section at \(n=1\) and the height calculation below give \(2\log Z<23\) or \(<20\), respectively. At \(k=40\), the explicit affine numerator of (2) has exactly \((m+1)^{|J|}\) terms, so the pair identities specify the coefficients directly instead of requiring a large Riemann–Roch search.

An actual rational-function presentation relative to \(3\Phi^*L-3mM\), with the pullback origin divisors kept rather than replaced by linearly equivalent divisors, is
\[
  \frac{\prod_j(y_{p_j}+y_{q_j})^m}{\prod_{i\in I}\psi_{40}(x_i,y_i)^3}.
\tag{3}
\]
The usual division polynomial has divisor \([40]^*(O)-1600(O)\). The script computes its polynomial part exactly by the elliptic division recurrences, \(\psi_{40}=2yP_{40}(x)\). The projective heights of the joint numerator and denominator coefficient tuples in (3) are \(20323.95052\) and \(23711.27561\) as upper decimal roundings. The denominator coefficient maximum is \((8\|P_{40}^3\|_\infty)^s\); the tuple is primitive since the numerator contains 1. Equation (3) uses independent \(x_i,y_i\) to specify the representative, with no reduction modulo the elliptic equations. The height bound below uses the smaller monomial Cayley presentation of the same identity. The large coefficient height of the division-polynomial trivialization is thus not a loss in the canonical metric. [Division polynomial convention](https://doi.org/10.1007/978-0-387-09494-6) · [Exact calculation](coordinate_orbits.py)

## 2. The support, including its boundary strata

**Proved here using the compact torus description in the geometry report.** Set-theoretically the support of (2) is the union of
\[
 \bigcup_{i\in I}\{P_i=O\},\qquad
 \bigcup_{j\in J}\{(P_{p_j},P_{q_j})=(T,-T)\ \text{or}\ (-T,T)\}.
\tag{4}
\]
These are explicit equations in the marked embedding. Each irreducible component has dimension three, since (2) is a nonzero section of an invertible sheaf on the integral fourfold. The formulas (1)–(2) also specify the divisors with their multiplicities, without needing a reduced equidimensional approximation. A physical point has every coordinate away from \(O,T,-T\), so no physical curve or point needs to be removed for either of these orbits.

Here are the component types and their anomaly tests. In the statements about span, \(\langle Y\rangle\) denotes the direction of the smallest abelian translate containing \(Y\).

- **Origin components.** On the torus locus, \(r_i=1\) deletes edge \(i\) from the moving graph. The remaining graph \(K_{3,3}-i\) has exactly two two-edge cuts, at the ends of the deleted edge. Each gives a pair of inverse readings, whose elliptic cubic radicands agree and whose marks differ by \(-[\omega]^a\). There are three choices of \(a\) for each pair. The six remaining distinct radicands have private divisors at \(r=1\). This gives nine components per chosen \(i\), each of span six, by independence of the six invariant differential characters. There are no additional origin threefolds in flex boundary strata: for an edge not frozen at a flex, its reading is nonconstant on the torus of that stratum. This follows by projection of the original torus character \(r_i\), which is nontrivial. Thus imposing \(r_i=1\) on such a boundary stratum lowers its dimension. The origin components themselves are not anomalies at \(s=6\) or \(s=7\), since \(3\le s+6-9\).
- **Flex components.** A generic three-dimensional boundary stratum has its flex slots on a single simple four- or six-cycle, with alternating readings \(0,\infty\). Indeed, feasible flex sets support a signed circulation nonzero on every edge, and their strata have dimension \(4\) minus the cycle-space dimension of the flex set. For a threefold that cycle-space dimension is one, so the support is a simple cycle. Our pair conditions select exactly those cycles through the two adjacent edges of some chosen pair, with the appropriate orientation. For a four-cycle contracting the flex edges leaves a triangle with two doubled sides and one single side. It has no two-edge cut, so all five moving characters are nonproportional and have private \(r=1\) divisors. The component is irreducible and has span five. Such a threefold is anomalous at \(s=6\), but not itself anomalous at \(s=7\). For a six-cycle contraction leaves three loops at a single vertex, so the component is a coordinate \(E_0^3\) with span three. It is anomalous at both indices. There are respectively \(12,8\) four- and six-cycle flex components for \(s=6\), and \(8,6\) for \(s=7\); both orientations are counted. The graph counts are exact. [Boundary strata in the geometry report](../geometry/REPORT.md) · [Graph enumeration](coordinate_orbits.py)

The tests above concern each threefold as a whole; they do not assert that every point on a nonanomalous threefold is ordinary. The next descent deals with all its strata without making that inference. In particular (4) differs from the physical span-two or span-three anomaly curves in the companion census. Those curves can meet the physical chart, which (4) cannot. [Companion exceptional-set report](../exceptional/REPORT.md)

**Complete descent for both coordinate orbits on the ordinary open.** Take any point on the compact image and let \(B\) be its exact set of coordinates with reading \(0\) or \(\infty\); retain \(K\), the complementary edges. Include \(B=\varnothing\), and allow \(r_i=1\) for \(i\in K\). A nonempty signed set \(B\) occurs exactly when it supports a circulation with those nonzero signs. After contracting \(B\), the remaining readings lie in the cycle torus of the resulting multigraph, with loops allowed. The elliptic image above this stratum is the full inverse image under the product \(E_0\to\mathbf P^1\) of the Cayley maps. That product is finite flat, so after choosing the fixed elliptic coordinates it is still finite flat over the corresponding torus fibre for the other coordinates. [Compact torus model](../geometry/REPORT.md)

If the omitted moving edges \(J\cap K\) contain a cycle of the contracted multigraph, fixing the \(I\)-coordinates leaves a positive-dimensional fibre through the given point. Its containing coset is of codimension \(s\), so the point is \(s\)-anomalous. The fibres in this case have explicit equations: retain the signed flex specifications on \(B\), fix the selected elliptic readings, and on the contracted graph impose the vertex-product equations and the cubic Cayley lifts for the remaining edges. The fibre dimension is the cycle rank of \(J\cap K\). This description includes curve fibres and their higher-dimensional analogues. No such fibres need testing on the ordinary open.

Otherwise \(J\cap K\) is a forest. Cut one edge \(j\) in that forest, separating its endpoints while keeping all other forest edges uncut. Taking the product of the vertex equations over one side expresses \(r_j\) as a product of the selected moving readings crossing the cut, with exponents \(\pm1\). This works at \(r_i=1\) as well. If the contracted torus is zero-dimensional there is nothing to recover. The finite check lists all feasible unsigned supports \(B\) (50, including the empty support) and minimizes first the maximum repetition of any selected column, then the total number of terms in the decoder. Only supports in which every edge belongs to a cycle need enumeration; each such unsigned support allows some signed circulation by avoiding a finite union of coordinate hyperplanes in its real cycle space. Signs do not affect the load bounds. In the following table the triple records the number of omitted moving readings, the maximum reuse of a retained reading, and the total number of terms.

| Orbit | Feasible forest triples and multiplicities | Nonforest supports |
| --- | --- | --- |
| \(s=6\) | \((0,0,0):18,\ (1,1,2):9,\ (2,2,4):6,\ (3,1,6):1\) | 16 |
| \(s=7\) | \((0,0,0):25,\ (1,1,2):10,\ (2,1,4):1,\ (2,2,4):2\) | 12 |

This uses the equations of the strata, including all lower-dimensional boundary strata and zero-dimensional endpoints. In the forest case no exclusion of any residual points is needed. In the nonforest case the explicit fibre is already part of \(Z_s\). [Exact cut and fibre checks](coordinate_orbits.py)

## 3. Numerical height from the explicit sections

**Proved here.** The function \(r\) has degree three, with pole divisor \(3(T)\) linearly equivalent to \(3(O)\). Doubling on \(E_0\) induces the degree-four map
\[
 [U:V]\longmapsto [V(2U-V)^3:U(2V-U)^3]
\tag{5}
\]
on \(r\). For example substitute \(y/4=(r+1)/(r-1)\) into the short-Weierstrass duplication formula; the two quartics in the ordinate factor as \((Y-1)(Y+3)^3\) and \((Y+1)(Y-3)^3\) for \(Y=y/4\). The equality extends over all branch values. For a pair normalized to sup norm one at a finite place not over 3 the two forms have sup norm one, since they have no common reduction zero. Over 3, use symmetry to set \(|U|=1\), put \(t=V/U\), and when \(t\) is a unit use \((2t-1)+2(2-t)=3\). Thus the output has sup norm between \(|3|^3\) and one. At infinity with \(|U|=1\), the output has sup norm at most 27. If \(|t|\le1/10\) then \(|2t-1|^3\ge0.8^3>1/2\); otherwise \(|t(2-t)^3|\ge |t|(2-|t|)^3>1/2\). The latter minimum on \([1/10,1]\) occurs at an endpoint. This proves an archimedean lower bound \(1/2\) over complex embeddings, without restricting signs of roots. Telescoping the canonical limit with ratio \(1/4\) gives, with \(c_-=\log3+\tfrac13\log2\), \(c_+=\log3\),
\[
 h(r(P))-c_-\ \le\ 3\hat h_O(P)\ \le\ h(r(P))+c_+ .
\tag{6}
\]
The limit is \(3\hat h_O(P)\) by the linear equivalence of the pullback pole divisor. This also handles the torsion boundary points, where \(h(r)=\hat h_O=0\).

For the physical matching orbits the monomial coefficient tuple of \([r_j:1]=[V_pV_q:U_pU_q]\) has height zero. Equations (1)–(2) certify the absence of a common zero on the physical chart; evaluating these monomial pairs yields \(h(r_j)\le h(r_p)+h(r_q)\). From (6) and pair disjointness,
\[
 H\le 2H_I+\frac{|J|}{3}(2c_-+c_+),\qquad
 H_I=\sum_{i\in I}\hat h_O(P_i),\qquad
 H_I\le \frac{3s}{1600}H .
\tag{7}
\]
The second inequality is exactly the original rounding condition for \(\Phi=40\pi_I\), since \([40]\) multiplies the canonical height by \(1600\). The use of monomial pairs is why the large division-polynomial coefficient height in the rational presentation (3) need not enter (7). For an ordinary boundary point with a forest decoder, the same computation gives \(H\le(1+b)H_I+(u c_-+v c_+)/3\), with \(v,b,u\) the triple in §2. All boundary bounds are \(H<2.7\). For example the worst displayed boundary decoder has \((v,b,u)=(2,2,4)\), giving \((4c_-+2c_+)/(3(1-9s/1600))\). This completes the bound on the ordinary open for the two orbits.

**Passage to the root height.** Let \(c_i\) be the nine primitive roots, \(Z=\max|c_i|\), and let \(C\) be the symmetric arms matrix in additive cell order, with an entry 1 at another slot in the same row or column. The normalized abscissae \(w_i=x_i/4\) are the arm monomials up to a common scalar. The elementary identity \(C^2+C=2I+2\mathbf 1\mathbf 1^{\mathsf T}\) gives \([c_i^2]_i=[\prod_{j:(C+I)_{ij}=1}w_j]_i\) projectively. Taking local sup norms therefore gives \(2\log Z\le\sum_i h(w_i)\). On the fixed model \(w_i^3=r_i/(r_i-1)^2\); the homogeneous pair \((U_iV_i,(U_i-V_i)^2)\) has archimedean evaluation bound 4 times the square of the sup norm and the corresponding finite bound 1. Hence
\[
 2\log Z \le 2H+6c_-+6\log2 .
\tag{8}
\]
The script verifies the arms identity and checks the numerical inequalities with rational upper bounds on \(\log2,\log3\). Equations (7)–(8) give \(2\log Z<19.83\) and \(<17.3\) on the two physical orbits. This is below the project benchmark \(27.6\), with no condition on the signed sixth-power-free class. The small number is a statement about these coordinate quotient sectors, and does not apply to a general annihilator frame. [Exact checks](coordinate_orbits.py)

**All coordinate subsets at the same scale.** The same decoder exhausts all \(84\) six-slot and \(36\) seven-slot coordinate selectors at \(Q=40\), not only the matching representatives. On the physical chart every complementary set of two or three edges is a forest. For \(s=6\) the optimal cut loads have \((\text{max reuse},\text{total terms})=(1,6)\) for 48 selectors and \((3,7)\) for 36 selectors; for \(s=7\) every selector has \((1,4)\). Equations (6) and (8) thus give \(2\log Z<21\) and \(<17.3\) for the corresponding rounding sectors. On the full ordinary loci the same finite boundary check gives \(H<4.4\) and \(H<3.07\). The cut binomials yield an \(n=1\) section for all these selectors by the general torus criterion in §5, since the total exponent load at a selected slot is at most three. The component census in §2 describes the two selected matching representatives. [Full coordinate-selector check](coordinate_orbits.py)

## 4. Where the general rounded-menu number comes from

**Evaluated bounds and comparison.** The former \(2.57\cdot10^9\) number is the quotient of a metric shift of about \(1.3863\cdot10^{11}\) by the height gap \(3(36-18)=54\), with an additive correction 55 after division. The shift was set above the ratio in (6) of Part 1. Its numerator bounds a mixed arithmetic intersection by \(43H_{\rm gr}\) plus a metric-ampleness correction. The graph estimate is \(H_{\rm gr}\le 5(2026)^4 D\cdot255258\), where \(D=3^4\cdot472392\). Here \(2026\) comes from an upper bound for the squared norm of the rounded matrix plus one, and \(255258\) comes from the dense Cayley reading height bound and that same norm. Its denominator bounds the positive intersection margin below by \(D(8/81)35^8/32\); the ratio \(4/37\) is used to absorb \(36B\) with room to perturb. The degree \(D\) cancels from this ratio of coarse input bounds. The passage back to \(\log Z\) in Part 1 multiplies \(H\) by \(3/2\) and adds \(27/2\). Equation (8) now gives a smaller transfer, \(\log Z\le H+3(c_-+\log2)\), whenever the physical root dictionary is available.

One can improve the first-layer arithmetic cap without finding a section by optimizing \(Q\), \(m\), and the actual Siu margin instead of using \(1/32\) uniformly. If \(a=Q-\delta_s,\ b=Q+\delta_s,\ R=b^2\), use \(e_*=D\,u_{\min}a^8/81\), where \(u_{\min}=8,21\) for \(s=6,7\), and \(\rho=\theta_s a^8/b^6\). A lower bound on \(\Delta\) with the same perturbation is
\[
 e_*(1-m/\rho)-4D\big[tR^3+(m+t)((R+t)^3-R^3)\big],\qquad t=10^{-6}(R+1).
\]
Using \(Q=75\), \(m=70,89\) gives first-layer \(H\) bounds \(6.23\cdot10^7,\ 2.45\cdot10^7\). For rational marks on a common rational twist, the annihilator has an orthonormal frame over the reals: split each Eisenstein relation into its real and imaginary parts by conjugation before twist normalization. Round this frame to integers, with error squared at most \(9s/4\). Then \(Q=65\), \(m=52,67\) with rational singular-value errors \(15/4,4\) gives \(4.79\cdot10^7,\ 1.85\cdot10^7\). The arithmetic tests use (8) of Part 1 with the displayed tighter inputs, and choose a dyadic metric shift by \(2/3<\log2<0.6932\). These are evaluated first-layer improvements, with an unevaluated descent in both cases. [Exact rational evaluation](coordinate_orbits.py)

**Limits of the estimate.** The numerical scale \(10^7\) is what the improved arithmetic recipe certifies on its first layer. It is not a lower bound for heights or an optimum over all possible certificates. Within the specific graph-height estimate \(5(R+1)^4 D((R+1)45+9(s+9R))\), even replacing the lower bound on the margin by \(R^4D\) leaves a charge of order at least \(75(R+1)\) after division by \(3(m-\delta_{\rm ht}^2)\). That calculation uses \(m/(m-\delta_{\rm ht}^2)>1\). It explains why only optimizing the rounding parameter in that recipe cannot plausibly reach \(27.6\).

An exact LLL-reduced annihilator need not have uniformly bounded entries. For example even a rank-one tuple \((P,NP,\ldots,N^8P)\) has no nonzero relation with uniformly bounded coefficients as \(N\) grows, by considering the highest nonzero power of \(N\). This argument applies separately to the two integral parts of an Eisenstein relation. Using LLL for a shorter point-dependent relation basis therefore requires a new arithmetic slope bound. Real rounding above is a certified improvement without such an input. An invariant diagonal polarization on these transitively permuted nine slots is a scalar multiple of \(M\); other weightings require a new uniform margin and a new transfer to root height, and no improvement is assumed here. Quotienting by symmetries can reduce the list of matrices, but a degree reduction cancels when both graph heights and intersection margins descend and scale by the same covering degree. For a general mixed matrix the line bundle \(L_\Phi\) does not descend to the quotient by independent deck phases.

By contrast (7)–(8) beat \(27.6\) for the actual sparse coordinate orbits. A modest extension is possible without changing the support computations: if \(\Phi_I\) is invertible with least singular value \(a_I\), and the other columns have operator norm \(\nu\), then
\[
   \sqrt{H_I}\le \frac{\sqrt{3s}+\nu}{a_I}\sqrt H
\]
for a point obeying the general rounding inequality. This follows by the triangle inequality in the Hermitian height norm. Substituting it into (7) works for sufficiently small tails. Uniformly reaching \(27.6\) would require an analogue of the small-coefficient Cayley identities for mixed readings, or another arithmetic estimate on the strata where these sparse sectors give no bound. There is no evaluated constant of that size for the full ordinary open.

## 5. General statements and the square surface

**Theorem, written proof.** Let \(V\subset E^N\) be irreducible of dimension \(d\) for a fixed CM elliptic \(E\). Assume there is a projective variety with a generically finite map to \(V\) and a finite group action on it under which the nonzero wedges \(\eta_B=\bigwedge_{j\in B}\eta_j\), \(|B|=d\), of pulled-back invariant coordinate differentials have distinct characters. Use a smooth equivariant model for integration. Let \(e_B\) be the degree of the coordinate projection \(V\to E^B\), interpreted as zero for a nondominant projection. Then
\[
 L_\Phi^{\,i} M^{d-i}\cdot[V]
   =i!(d-i)!\sum_{|B|=d}e_B
      \sum_{\substack{J\subseteq B\\|J|=i}}\sum_{|R|=i}|\det\Phi_{R,J}|^2 .
\tag{9}
\]
For \(s\ge d\), if every \(s\)-set contains a \(d\)-set with \(e_B>0\), the sharp orthonormal minimum of \(L_U^d/(dL_U^{d-1}M)\) is
\[
 \theta_s=\min_{|I|=s}
       \frac{\sum_{B\subseteq I}e_B}
            {\sum_B e_B\binom{|B\cap I|}{d-1}} >0 .
\tag{10}
\]
For matrices with singular values in \([a,b]\), \(\theta_s a^{2d}/b^{2d-2}\) is a uniform lower bound for the same ratio. Formula (9) is proved by integrating \((G+tI)^d\), killing cross-wedges by the group action, dividing out the generic degree of the cover, and extracting coefficients. The identity (2) makes (10) a weighted average over coordinate planes and proves sharpness by choosing a coordinate plane. Loewner comparison proves the last assertion. For such a \(V\), Part 1 gives an explicit computable height bound on the \(s\)-ordinary open by rounding and descent. The distinct-product-character hypothesis is sufficient, and cannot in general be replaced by pairwise distinct one-form characters alone.

There is also a separate coordinate-orbit test for small sections. Suppose the cover has torus readings \(r_i:E\to\mathbf P^1\) written using a basepoint-free pair of sections of \(b(O)\) and totally ramified at \(O\) with \(r_i(O)=1\). If the omitted readings are monomials \(\prod_{i\in I}r_i^{e_{ji}}\) in retained ones, clearing denominators in \(r_j-1\) yields a section of \(b\sum_i|e_{ji}|D_i-bD_j\). To see regularity at \(D_j\), choose the Cayley denominator nonzero locally at \(r_j=1\), and use the exact monomial relation. Away from the zeros and poles of the torus readings and away from \(D_j\), this section is nonzero. Its powers and the origin sections yield a section for a coordinate projection difference whenever the retained coefficients of that difference cover the corresponding loads. The monomial evaluation gives \(h(r_j)\le\sum_i |e_{ji}| h(r_i)\) on that chart. Explicit comparisons between \(h(r_i)/b\) and \(\hat h_O\) then give a bound for which the relevant data are the decoder loads and the fixed elliptic comparison constants. This statement explains the small numbers of §3 without extending them to arbitrary mixed homomorphisms.

**Squares surface, same normalization and a direct orbit check.** For \(T_6\subset E^6\) on \(E:y^2=x^3-x\), the independent sign characters give orthogonal nonzero pairs. Each coordinate pair has degree 16. Thus (9) gives \(L_\Phi^2=32\det(\Phi\Phi^*)\), \(L_\Phi M=80\|\Phi\|_{\rm F}^2\), \(M^2=480\), and (10) gives \(\theta_2=1/10\). For a Gaussian frame rounded at 16 the intervals \([13,19]\) and the squared error 6 give the Siu margin \((1/10)13^4/19^2>7\), consistent with the surface Riemann–Roch construction for \(L_\Phi-7M\). Its smaller menu for two rank-two axes uses two real three-slot rows rounded at 4, with error \(3/4\); the following check uses one coordinate from each axis in that smaller menu. [Squares exceptional-set report, §5.2](../../squares/exceptional/REPORT.md)

Use the two central abscissae \(x_p=r/z,\ x_q=r/t\) in the notation \([r:t:z]=[m:a:b]\) of that report. The other four abscissae are \(x_p(1\pm1/x_q)\) and \(x_q(1\pm1/x_p)\). Write \((U,V)=(x,1)\) as sections of \(2(O)\) for the elliptic abscissa map. Each missing abscissa has a presentation in \(p,q\) of bidegree \((1,1)\), with denominator \(V_pU_q\) or \(V_qU_p\) and numerator \(U_p(U_q\pm V_q)\) or \(U_q(U_p\pm V_p)\). Dividing that denominator by the section \(V_j\) on the missing slot gives a section of \(2D_p+2D_q-2D_j\); switch to the numerator divided by \(U_j\) near \(V_j=0\). Their product times \(V_p^{11} V_q^{11}\) is a section of \(2(L_\Phi-M)\) for \(\Phi=4\pi_{\{p,q\}}\), since \([4]^*(O)\sim16(O)\). It is nonzero on the ordinary physical board chart, where all abscissae are finite and the two central abscissae are positive. As with the cubic construction, the section is specified by the fixed pencil relations before any division-polynomial change of trivialization.

For this orbit the coefficient cost of the missing abscissa pairs is at most \(\log2\) each. For rational normalized abscissae on \(y^2=x^3-x\), duplication uses \([(U^2+V^2)^2:4UV(U^2-V^2)]\). At the real place the first polynomial dominates by the two perfect-square identities, and its maximum is between 1 and 4 for sup-normalized inputs. At odd finite places the map has good reduction. At 2, both primitive inputs odd give a gcd factor exactly 4 at the first iterate; afterward the numerator is odd and the denominator even. The other parity cases give no factor at 2 or a later step. Telescoping gives \(h(x)-\frac12\log2\le2\hat h_O\le h(x)+\frac23\log2\). With \(H_I\) the two central heights, the smaller rounding inequality gives \(H_I\le(3/64)H\), and each missing height is at most \(H_I+\frac43\log2\). Thus \(H<4.84\). Recover \([r:t:z]=[x_p x_q:x_p:x_q]\) from the two central abscissae. For a primitive board with center \(e^2\), \(2\log e=h([r:t:z])\le2H_I+\log2<1.15\). That excludes a physical board in this coordinate orbit, since \(e\) is a positive integer and \(e=1\) cannot be the center of the positive distinct board. It leaves the general two-axis rounded matrices untouched. [Square duplication comparison](../../squares/REPORT.md) · [Orbit arithmetic](coordinate_orbits.py)

**Dead end and next attempt.** For a mixed \(\Phi\), its projected readings are sums on the elliptic curve, so the monomial Cayley decoder of a coordinate projection no longer reconstructs the missing slots. A next step is to use the exact low-degree addition graph for sparse non-coordinate matrices and seek sections by imposing the prescribed pole orders on that graph, using (9)–(10) for bigness and (9) of Part 1 as the gluing equations. The coordinate orbits already settle their own supports and height constants, but they do not supply a cover of the other rounded matrices.

Run the exact coefficient, boundary and numerical checks with `nice -n 19 python -B classical/explicit-habegger/coordinate_orbits.py`.
