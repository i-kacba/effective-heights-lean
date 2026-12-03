# Linear sections and function fields of the cube grid

**Arithmetic result.** Fix a rational plane in the space of additive values. If four distinct restricted cell lines are concurrent, only finitely many primitive positive nine-distinct cube grids lie on that plane, at **any** Mordell–Weil rank. Projection from the concurrence first puts the points on a fixed genus-ten curve. Faltings then applies a second time on the finitely many resulting lines. In particular no rational or elliptic root curve on this plane meets the positive distinct chamber.

**Geometric result.** In characteristic zero every real value line, plane and hyperplane meeting that chamber has cube-cover components of general type. On a fixed plane with at most ordinary double and triple intersections and at least eight distinct cell lines, there are only finitely many rational and elliptic root curves, even away from the real chamber. Over an algebraic closure of characteristic 5, separable rational curves of unbounded image degree instead have Zariski-dense union in the fourfold.

**Evidence.** Written proofs below, with exact finite checks where indicated. Independent review and Lean verification of the new statements are pending. The line obstruction, the characteristic-zero quartic and the ambient general-type calculation were obtained in the same owner's earlier attacks. The line obstruction receives a separate exhaustive certificate here. No Mordell–Weil rank computation enters any proof. For comparison, the classical range for nine marks is rank at most \(9-s_0\), with \(s_0=6\) reported in the earlier attack and outside the scope of this computation.

## 1. One pencil gives two applications of Faltings

Let \(P=\mathbf P(k^6/k\mathbf1)=\mathbf P^4\), \(M_{ij}=P_i-Q_j\), and \(X\subset\mathbf P^8\) be the inverse image of the additive value space under coordinatewise cubing. A value point is *physical* here if some real representative has all nine entries positive and pairwise distinct. Cubes in this definition are only needed for arithmetic conclusions. For a linear subspace \(T\) through such a point, identify proportional restricted forms, leaving \(n\) distinct divisors. Over algebraically closed constants of characteristic different from three, each geometric component above \(T\) is birational to the full Kummer cover obtained by adjoining the cube roots of the \(n-1\) ratios to a pivot. Independence follows from the private valuation of each numerator. Proportional repetitions give only constant phase choices. [Kummer theory](https://stacks.math.columbia.edu/tag/09I6)

**Line lemma (earlier result, independent finite proof).** Every line through a physical point meets at least four distinct cell-zero points. To check this, choose a physical vector \(u\) and a second direction \(v\). The number of zero points is the number of slopes \(v_e/u_e\). Even for a complex line, one may replace \(v\) by \(\operatorname{Re}(zv)\) for a scalar \(z\) separating those finitely many slopes. Additivity and the slope partition are preserved. One slope would make the line a point. With two or three real slopes, the two outside directions are linearly independent. In the case of three the middle direction is a positive combination of the outside directions, after normalizing them to be positive at \(u\). Rescale the outside forms to obtain directions \(A,B,A+B\), or just \(A,B\). Each cell equals \(k_e\) times its direction, with \(k_e>0\).

For each labeling the four additive rectangles give eight rational linear equations in the nine \(k_e\), by taking the coefficients of \(A,B\). An identically equal pair of coefficients within a label forces repeated values. Otherwise the script tests simultaneous strict positivity of all coordinate functionals on the kernel by exact Fourier–Motzkin elimination. All 510 surjective two-label and 18,150 surjective three-label assignments are covered, using row/column permutations, transposition and exchange of the two outside directions. Of 12 and 190 orbits respectively, 11 and 181 force a repeat. The remainder have empty positive cone. [Exact certificate](check_lines.py)

For \(b\) distinct zeros on a line each component thus has degree \(3^{b-1}\), inertia three at the \(b\) zeros including the pivot, and genus \(1+3^{b-2}(b-3)\) by Riemann–Hurwitz. A physical line has genus at least ten upstairs. This gives finiteness of primitive physical rational grids on each fixed rational value line by Faltings. At a physical point the cover is étale, so passage to the normalization loses no such points. A finite extension defining the geometric components suffices. [Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B) · [Faltings](https://doi.org/10.1007/BF01388432)

**Fixed-plane theorem.** On a rational value plane with four distinct cell lines through a point \(O\), select four actual cell forms defining them. They span a pencil over \(\mathbf Q\). Their four root coordinates map every physical rational grid to the cube cover of the direction line of this pencil, branched at four distinct points. This fixed curve has genus ten. Its rational points yield finitely many directions, each giving a single rational line through \(O\). The center itself has zero cells. Every direction carrying a physical point satisfies the line lemma, including special directions where some off-pencil zeros coincide. Faltings on each of these finitely many lines proves the assertion. The same projection and two applications of Riemann–Hurwitz exclude every genus-zero or genus-one complex curve meeting the physical chamber on that plane. In a rational value hyperplane, four cell planes through a common line likewise put all physical rational points on a finite union of rational planes. These conclusions concern fixed sections. Neither Faltings application supplies an effective height cutoff.

In fact only finitely many low-genus image curves lie over the entire concurrent plane, including its nonphysical part. On resolving the pencil they must be vertical. The geometric general fiber has genus at least ten, so only finitely many fibers can contain such components. The resolution adds only finitely many exceptional curves.

For example take \(P=(A,2A,C)\), \(Q=(-B,-3B,-2C-B)\). The four northwest cells \(A+B,A+3B,2A+B,2A+3B\) give four different pencil members through \([A:B:C]=[0:0:1]\). At \((5,2,31)\) the nine values are \((7,11,69;12,16,74;33,37,95)\). Both axial shapes vary on this plane. The example verifies the real chamber condition; existence of a physical rational cube grid there is a separate question.

## 2. General type of every physical linear section

Over \(\mathbf C\), resolve an arrangement of \(n\) distinct hyperplanes on \(\mathbf P^d\) by blowing up proper flats in increasing dimension. At a flat of codimension \(r\) on exactly \(m\) hyperplanes, adjoining the projective cube ratios gives inertia of order three along its exceptional divisor. Its inertia vector is the indicator of the containing hyperplanes in \(\mathbf F_3^n/\langle\mathbf1\rangle\). A flag gives nested nonempty proper sets with independent indicators, read on successive set differences and their common exterior. On the normal-crossings charts the normalized cover is consequently smooth, locally an étale extension of a product of coordinate cube covers. If the arrangement is already SNC along a center it may be left untouched. With \(H\) the pulled-back hyperplane class, the canonical divisor upstairs is the pullback of
\[
 B=(2n/3-d-1)H+\sum_F\bigl(r-(2m+1)/3\bigr)E_F.
\]
Indeed at the generic point of the flat the blowup contributes \(r-1\) and the reduced boundary contributes \(2(1-m)/3\). On the maximal model \(E_F\) denotes the strict exceptional divisor. Each strict branch hyperplane has coefficient one in the total-transform calculation at every flat it contains. [Li, wonderful compactification](https://arxiv.org/abs/math/0611412) · [Bauer–Catanese, Hirzebruch–Kummer coverings](https://arxiv.org/abs/1803.02984)

A useful consequence is the following estimate. If \(c\ge0\) satisfies \(cm+r-(2m+1)/3\ge0\) at every blown-up flat, then \(B\) dominates \((2n/3-d-1-cn)H\) up to an effective rational divisor. Subtract \(c\) times the sum of the strict branch hyperplanes to see this. A positive residual coefficient proves bigness.

**Planes.** If the maximum concurrency \(m\) is at least four, projection to the corresponding Kummer direction curve has general-type base. A generic fiber component lies over a line with \(1+n-m\) different zeros. This number is at least four, since the line through the center and any physical point has at most that many zeros and the line lemma applies. Thus the geometric general fibers also have genus at least ten. Resolve the map and take its Stein factorization. The connected base is finite over a curve of general type. Additivity for a base of general type proves the assertion. [Maehara, Corollary 2](https://doi.org/10.1515/crll.1986.364.112)

If every intersection has multiplicity at most three, a triple intersection requires \(n\ge6\) by the same line-lemma count. With a triple, take \(c=1/9\) above to obtain the positive coefficient \((5n-27)/9\). Without a triple, the arrangement is SNC, and any double intersection forces \(n\ge5\), giving \(2n/3-3>0\).

**Hyperplanes.** Here \(n\ge8\). The annihilator of the hyperplane in the five-dimensional space is a line. Each proportional pair yields a nonzero equation on this line. Relations of two pairs sharing a cell would give a dependence among at most three distinct graphic edges. Disjoint pairs would give a four-edge circuit in the ambient graphic arrangement, necessarily a rectangle with coefficients \(\pm1\). Their proportionality constants would have absolute value one, impossible at a positive distinct point.

If four or more distinct planes contain a line, project from it to a genus-at-least-ten Kummer direction curve. Over general directions the fiber components are the just-treated plane covers. To justify the physical hypothesis on the geometric general fiber, take a general real pencil member in the interval of directions met by the open physical chamber. The lattice of incidences of its restricted lines is constant off a finite set of directions, and the plane proof uses only that lattice and the inequalities \(1+n-m\ge4\). These inequalities therefore hold on the geometric generic member. Stein factorization and additivity give general type.

Suppose now that at most three planes contain any line. If some point \(O\) lies on \(m\ge6\) planes, project from \(O\). The \(m\) direction lines in \(\mathbf P^2\) have concurrency at most three. Their full Kummer cover is of general type by the \(c=1/9\) estimate, independently of any sign condition. The geometric general fiber over this direction cover lies over a line with \(1+n-m\ge4\) zeros, again by comparison with a physical line through \(O\). Apply additivity. In the remaining case \(m\le5\) at points and \(m\le3\) along lines. Take \(c=2/15\). The residual coefficient is \((8n-60)/15>0\). This finishes the threefold case. All geometric components have the same birational type up to phases.

Under weak Bombieri–Lang, a positive-dimensional component of the Zariski closure of physical rational grids cannot have a linear value image: by finiteness of the value map it would be a full component over that image. For the ambient fourfold use the general-type calculation below. This rules out a class of exceptional components without asserting a uniform bound along varying linear sections.

**Rational and elliptic curves on a fixed plane without fourfold intersections.** Let \(t_3\) be the number of ordinary triple points, \(N=3^{n-1}\). Blow up just those points. Dividing by \(N\), the canonical square of the smooth cover is \((2n/3-3)^2-t_3/9\). The base has Euler characteristic \(3+t_3\), its reduced total boundary has \(n+t_3\) rational components and \(\binom n2\) double points. Indeed each blown-up triple replaces three pair intersections by three ordinary exceptional intersections. Counting sheets on the three SNC strata gives
\[
 c_2/N=3+t_3-\tfrac43(n+t_3)+\tfrac49\binom n2,\qquad
 (c_1^2-c_2)/N=\tfrac29(n^2-11n+27+t_3).
\]
Bogomolov's theorem now gives finitely many rational and elliptic image curves for each such physical plane whenever the expression is positive. This covers all \(n\ge8\), and \(n=7\) with \(t_3\ge2\). For \(n=9,t_3=0\) the quotient \((c_1^2-c_2)/N\) equals \(2\). This is a geometric finiteness statement about images. It gives no list and imposes no bound on multiple parametrizations. [Roulleau–Rousseau, introduction and Bogomolov's theorem](https://arxiv.org/html/1201.5822#S1)

## 3. Ambient orbifold and its coordinate flats

In \(\mathbf P^4\), \(K+\tfrac23\sum H_{ij}\sim H\). The covering degree is \(3^8\). For log discrepancies the coefficient is \(r-2m/3\), with zero reached at the six points \((r,m)=(4,6)\). For the smooth Kummer model the coefficient in \(B\) is instead \(r-(2m+1)/3\). It is negative only at those six points, with value \(-1/3\). This recovers the earlier general-type calculation: forms of degree \(l\) vanishing to order \(l/3\) at those six points have dimension at least \(\binom{l+4}4-6\binom{l/3+3}4\), with positive leading term. All other exceptional coefficients are nonnegative. One may also apply the equal-weight estimate with \(c=1/18\), giving residual coefficient \(1/2\). This latter estimate holds away from the strict branch and exceptional divisors as a height lower bound \(h_B\ge\tfrac12 h_H-O(1)\).

Here are **all** positive-dimensional proper coordinate flats. The invariant is the Kodaira dimension of a smooth model of each reduced geometric root component. At a zero cell drop its root and merge proportional restrictions among the remaining forms. The surviving arrangement is the simple graph obtained by contracting the zero edges and discarding loops and parallel edges. A block partition into \(b\) connected components gives a flat of dimension \(b-2\). Enumeration of all \(2^9\) edge masks gives the counts below. [Exact enumeration](check_constructions.py)

| Flat | Number | Restricted arrangement | Root component |
|---|---:|---|---|
| One cell zero | 9 | 8 planes, graph of a four-cycle with its hub | General type |
| Two disjoint edges zero | 18 | 6 lines, graph \(K_4\) | General type |
| Two adjacent edges zero | 18 | 5 lines, graph \(K_4\) minus an edge | \(\kappa=0\) |
| Value lines with 3 distinct zeros | 51 | 3 points | Genus 1 |
| Value lines with 2 distinct zeros | 6 | 2 points | Genus 0 |

For the first row the wheel has no four-clique. A rank-three flat has at most five edges and a rank-two flat has at most three, so the \(c=2/15\) proof applies. The six-line arrangement has only double and triple intersections. In the five-line case the two triangles give two triple points. Blowing them up gives \(B=(H-E_1-E_2)/3\), a third of the strict joining line. Its positive integral multiples have fixed support since that curve has self-intersection \(-1\). The same holds for pullback under the finite cover, by taking norms of effective divisors. This proves \(\kappa=0\). There are also 24 point flats. None of these strata contains a physical point. Nonlinear exceptional subvarieties are a separate question.

**What the conjectures say.** On the full wonderful model with reduced boundary \(D\), rational cube grids have all finite boundary contact orders divisible by three at primes of good reduction: locally the Kummer cover has coordinate cube charts, or equivalently the depths of the nested sets of cell valuations are multiples of three. For the reduced boundary, \(N^{(1)}_S(D)\le h_D/3+O(1)\) since at each good finite prime hitting it the total multiplicity is at least three. Enlarge the fixed set \(S\) for the integral model. Truncated Vojta would give \(h_{K+D}\le N^{(1)}_S(D)+\epsilon h_H+O_\epsilon(1)\) away from a proper closed subset, for rational points of degree one and big \(H\) pulled back from value space. Thus \((1/2-\epsilon)h_H\le O_\epsilon(1)\) there by the preceding equal-weight estimate, since \(B=K+2D/3\). The original logarithmic coefficient before correction for flats is \(9-5=4\). The rational discriminant term vanishes. Campana's orbifold conjecture predicts non-density for orbifold rational points of general type. Neither statement specifies an effective constant or enumerates the exceptional set. Ordinary three-term \(abc\) does not give the needed nine-form estimate. The three-exponent signature \((3,3,3)\) has reciprocal sum one, outside the strict hyperbolic range in the Darmon–Granville finiteness theorem. [Vojta, Conjecture 2.3](https://arxiv.org/html/math/9806171) · [Campana, orbifolds and classification](https://arxiv.org/abs/0705.0737) · [Darmon–Granville](https://doi.org/10.1112/blms/27.6.513) · [Pasten, arithmetic partial results](https://arxiv.org/abs/2205.07841)

## 4. Separable polynomial grids over a finite field

**Theorem.** For every odd prime \(p\equiv2\bmod3\), over the **fixed field** \(\mathbf F_{p^2}(T)\) there are polynomial grids with nine generically distinct nonzero entries and separable birational root images of unbounded degree. Over \(\overline{\mathbf F}_p\) the union of such curves, allowing their finite constant fields to vary, is Zariski dense in \(X\).

Choose \(\theta\in\mathbf F_{p^2}^\times\) with \(\theta^p=-\theta\). Let \(q=p^a\) with \(a\) odd and \(d=(q+1)/3\). For three distinct \(u_i\in\mathbf F_q\) and three distinct \(v_j\in\mathbf F_q\), put
\[
 c_{ij}(T)=(T+u_i+\theta v_j)^d .
\]
The shifts are distinct since \(\theta\notin\mathbf F_q\). Writing \(A=T^q+u_i-\theta v_j\), the cube is \(A(T+u_i+\theta v_j)\), hence
\[
 c_{ij}^3=T^{q+1}+(T^q+T)u_i+u_i^2
                  +\theta(T^q-T)v_j-\theta^2v_j^2 .
\]
The first three terms are row terms, the last two are column terms. Both axial shapes move, since the difference quotients of two row gaps and of two column gaps are nonconstant Möbius functions of \(T^q+T\) and \(T^q-T\), respectively. One may fix \(u_i,v_j\in\{0,1,2\}\) for the whole unbounded sequence over \(\mathbf F_{p^2}\).

Homogenizing gives a base-point-free system of degree \(d\). For three distinct shifts \(L_1,L_2,L_3\), set \(z=L_2/L_1\) so \(L_3/L_1=b+cz\), \(bc\ne0\). Both \(z^d\) and \((b+cz)^d\) are in the image field. The extension \(k(z)/k(z^d)\) over algebraically closed constants is cyclic of order \(d\) prime to \(p\). If its automorphism \(z\mapsto\zeta z\) fixes \((b+cz)^d\), comparison in \(b+c\zeta z=\xi(b+cz)\) forces \(\xi=\zeta=1\). Thus the root image is birational to its parameter and has degree \(d\). The same argument applies to the value projection with exponent \(q+1\).

For density evaluate at \(T=0\). On the value side this gives grids \(u_i^2-\theta^2v_j^2\). The union of the fields \(\mathbf F_{p^a}\) over odd \(a\) is an infinite field (use odd least common multiples). Its six-fold Cartesian power is Zariski dense, still after deleting repeated parameters. Coordinate squaring followed by the linear additive-grid map is dominant onto the affine value space. The values of the constructed curves therefore project densely to \(\mathbf P^4\). The root fourfold is irreducible by the independent coordinate-ratio valuations, and its map to \(\mathbf P^4\) is finite. A proper closed subset could not project densely. The argument persists on omitting any finite set of \(a\). Each displayed value curve itself spans at most a projective three-space. The density assertion is geometric, and asserts no rank for the nine specialized elliptic marks.

The Frobenius identity \(L^{q+1}=L^qL\) is what permits the construction in spite of separability. In characteristic zero four distinct pure powers \(L_i^N\) of binary linear forms are linearly independent for \(N\ge3\), by a four-point Vandermonde minor after a coordinate change. Thus even a single all-distinct rectangle of this pure-power form cannot lift with that form preserved. This does not exclude other characteristic-zero root curves. For Fermat geometry in positive characteristic compare Shioda–Katsura; the grid argument above is direct. [Shioda–Katsura, *On Fermat varieties*](https://doi.org/10.2748/tmj/1178229881) · [Exact polynomial checks at \(q=5,125\)](check_constructions.py)

**Characteristic-zero control from the same owner's earlier attacks.** A positive answer over \(\mathbf C[T]\) already follows from the nonsplit quartic over \(\mathbf Q\). An explicit polynomial chart over \(\mathbf Q(i)\) is
\[
 S=1+T+T^2,\quad U=i(S-3(1+T)),\quad V=i(S-3T(1+T)),\quad
 (Y_1,Y_2,Y_3)=(U,V,-U-V).
\]
For each column \(j\) use the three roots \(Y_j^2+2S^2,\ S(S+Y_j),\ S(S-Y_j)\). The conic equation \(U^2+UV+V^2=-3S^2\) underlies the construction. All four rectangle identities are certified by 13 exact evaluations of polynomials of degree at most 12. The nine cubed values at \(T=2\) are nonzero and distinct. The conic has no real projective points. This example and the finite-field families impose no upper bound for generic positive rational integer grids. [Exact Gaussian-integer certificate](check_constructions.py)

## Reproduction and continuations

Run from the repository root with stock Python 3.

~~~sh
nice -n 19 python3 -B exotic/generic/check_lines.py
nice -n 19 python3 -B exotic/generic/check_constructions.py
~~~

1. For a physical plane with no fourfold point and positive second Segre number, compute symmetric differentials and their common zero locus to identify the finite set of rational and elliptic images. The \(n=9,t_3=0\) case is a first test.
2. On a nonlinear value component, search for a pencil in which four cell divisors from distinct fibers have a common fixed part and cube residual factors in the function field. Their projective cube ratios could then factor through the same genus-ten direction curve. Divisor classes and the residual cube constants must be checked on that component.

