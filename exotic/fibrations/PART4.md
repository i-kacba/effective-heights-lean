# Rational points of the residual genus-four curve

**Proved here, with unconditional computational certificates.** On the smooth projective curve \(C/\mathbf Q\) given by \(h^3=t^6+(t+1)^3-1\), the complete set of rational points is
\[
 (-1,0),\quad(-1/3,-8/9),\quad(0,0),\quad
 (1/3,10/9),\quad(1,2),\quad I.
\]
At \(I\) one has \(h/t^2\to1\). Consequently every positive nine-distinct cube square on the explicit threefold (1) of the first report lies on its **single Ramanujan value line**. Existence of a positive completion on that line remains open. [Arithmetic certificate](residual_points.gp) · [Threefold (1)](REPORT.md#3-a-nonlinear-threefold-with-finite-physical-rational-locus)

## 1. Six covering cubics and their Mordell–Weil ranks

**Refereed.** The factorization and local descent in Part II give five possible classes \(s=(t+1)/t=d z^3\) for \(t(t+1)\ne0\). The quartic descent of Part III lifts each such rational point to \(a z^3+b w^3=c\), with \(z\in\mathbf Q,\ w\in F\), \(a=3d,\ b=-\delta,\ c=\beta\). Here \(F=\mathbf Q(g)\), \(g^4-g^3+g^2+3=0\), and \(\beta=3+3/g\) satisfies \(\beta^4-12\beta^3+57\beta^2-135\beta+162=0\). The six rows below are exhaustive. The last column includes the projective boundaries of the cubics, with \(z\) viewed as a coordinate on \(\mathbf P^1\). [Independent Part II review](../../reviews/fibrations/REVIEW-PART2.md) · [Part III review](../../reviews/fibrations/REVIEW-PART3.md) · [Quartic descent and certified rank upper bounds](PART3.md#3-elliptic-chabauty-on-covers-of-the-residual-genus-four-curve)

| Row | \(d\) | \(\delta\) | Exact rank over \(F\) | All rational \(z\) lifting to the cubic over \(F\) |
|---:|---:|---|---:|---:|
| 1 | 1 | \(3-\beta\) | 2 | \(1\) |
| 2 | 2 | \(6-\beta\) | 3 | \(1\) |
| 3 | 2 | \(-6-\beta\) | 3 | \(-1\) |
| 4 | 4 | \(12-\beta\) | 1 | \(1\) |
| 5 | 36 | \(-\beta\) | 2 | \(0\) |
| 6 | \(1/9\) | \(1/3\) | 2 | \(\infty\) |

**Computed with certificate.** For the short model \(E:H^2=X^3+B^2\) take the integral \(B=4abc/u^3\) specified in the point certificate. The map from the cubic is
\[
 X=-4abzw/u^2,\qquad H=4ab(az^3-bw^3)/u^3.
\]
Its Jacobian is 3-isogenous to \(E\). For each outstanding row the certificate specifies a finite-index subgroup by giving exact abscissae and a sign convention for the ordinates, on \(E\) or its 3-isogenous partner, together with the map back to \(E\). At the inert prime 43 all five reduction groups have order \(3\,418\,779\), prime to 43. The formal logarithms divided by 43, after multiplying into the kernel of reduction, have the indicated full column ranks modulo 43. This proves independence, and the certified upper bounds of Part III give equality. It also proves 43-saturation modulo torsion: evaluation of the logarithm of \(\#E(k)\,P\), divided by 43, is integral on all \(P\in E(F)\), and the witness columns are independent modulo 43. The extra 2-saturation needed in rows 2–3 is proved in §3. Row 4, including its rational parameter, was settled at seven in Part III. [Points, isogenies and saturation](quartic_points.gp) · [Replayed row-4 computation](quartic_disk.gp)

## 2. Three rank-two rows at 43

**Proved here / computed with certificate.** Let \(k=\mathbf F_{43^4}\), \(p=43\). For each finite residue \(z_0\in\mathbf F_p\) the possible \(w\) satisfy \(w^3=(c-a z_0^3)/b\). This right side is nonzero because \(c/a\notin\mathbf F_p\). At infinity use \(q=1/z\) and \(w'=w/z\), with \(w'^3=(c q^3-a)/b\). Each residue root lifts uniquely as an analytic function of the rational parameter on its disk. The three choices of \(w\) have equivalent tests: they multiply \(X\) by a cube root of unity, whose action on the formal logarithm is scalar in \(\mathbf Q_{43}\).

Let \(W\subset k\) be the span modulo \(p\) of the two independent logarithms. For a finite residue image of order \(N\), compute \(L_0=\log(NQ(z_0))/p\bmod p\) and \(L_1\) at \(z_0+p\) on the same lifted branch. At infinity use the formal parameter itself in the chart \(q=0\). For a global point with next digit \(j\) it is necessary that
\[
                   L_0+j(L_1-L_0)\in W.
\]
Indeed \(p\nmid N\), the logarithm on the residue disk is analytic, and the witness columns span the integral reduction of its rational Mordell–Weil subspace. The first-order formula follows in the smooth integral charts from the invariant differential. Equivalently, on a smaller increment of valuation \(h\ge1\) the leading digit changes by the same derivative times the unit increment. A nonzero projected derivative therefore gives at most one admissible parameter in that whole disk. The program performs group multiplication modulo \(43^2\), using \(-X/H\) as formal parameter at infinity. [All residue disks and derivatives](quartic_disks.gp) · [Bruin, Chabauty methods using elliptic curves](https://doi.org/10.1515/crll.2003.076)

| Row | Surviving residues | Allowed next digit, in that order |
|---:|---|---|
| 1 | \(1,6,36\) | \(0,33,9\) |
| 5 | \(0\) | \(0\) |
| 6 | \(\infty\) | \(0\) in \(1/z\) |

Each derivative is transverse, as witnessed by the unique allowed digit. In row 1 the survivors are the three reductions of \(z^3=1\). At their \(p\)-adic lifts, \(w^3=1\), and the elliptic images are CM translates of the global image of \(z=w=1\). Their logarithms belong to the same \(\mathbf Q_p\)-subspace. Uniqueness on the disks gives \(z^3=1\), hence rational \(z=1\). In row 5 the surviving disk contains the actual point \(z=0,w=1\); in row 6 it contains the point \([z:w:v]=[1:1:0]\) in homogeneous coordinates. This proves the three rows at arbitrary height.

## 3. Two rank-three rows at 2 and 11

**Proved here.** Write \(F\otimes\mathbf Q_2=K_1\times K_3\) with \(K_1=\mathbf Q_2\) and \(K_3/\mathbf Q_2\) unramified cubic. Use subscripts 1 and 3 for the two embeddings. Both rows have \(a=6\). The valuations of \((a,b,c)\) at the linear factor are \((1,2,1)\) in row 2 and \((1,8,1)\) in row 3. At the cubic factor they are \((1,0,0)\) in both rows. A negative \(v_2(z)\) is impossible at the cubic factor and a positive one is impossible at the linear factor, by taking valuations modulo three. Neither \(z=0\) nor \(z=\infty\) lifts over this product. Put \(k=(v_2(b_1)-2)/3\), respectively 0 and 2, and \(v=2^k w_1\). The whole local rational-parameter locus is one closed disk \(v\in\mathbf Z_2\):
\[
 e=\frac{b_1}{2^{3k}c_1},\quad s=\frac{b_1}{2^{3k}(c_3-c_1)},\quad
 Z^3=c_1/a,\quad W^3=(c_3-c_1)/b_3,\qquad
 z=Z(1-ev^3)^{1/3},\quad w_3=W(1+sv^3)^{1/3}.
\]
Indeed \(v_2(e)=1,\ v_2(s)=2\). The unit cube roots are unique in both completions (residue unit groups of orders 1 and 7). The equation forces \(v\) integral and every integral \(v\) gives the displayed solution. At the known point \(w_1=1\) the parameter is \(v_*=2^k\).

Let \(\lambda=(\lambda_1,\lambda_3)\) be a primitive scalar functional annihilating the three global logarithms; \(\lambda_3\) acts on the three power-basis coordinates of \(K_3\). On the short model the invariant differential pulls back to
\[
 \omega=\frac{u\,dz}{2b w^2}=-\frac{u\,dw}{2a z^2}.
\]
The scalar integral \(\mathcal A(v)=\int_{v_*}^v\lambda(\omega_1,\omega_3)\) vanishes for every global point. Its derivative, valid on the whole disk, is
\[
 \lambda_1 A(1-ev^3)^{-2/3}
 +\lambda_3\!\left(D v^2(1-ev^3)^{-2/3}(1+sv^3)^{-2/3}\right),
\quad A=-\frac{u_1}{2a\,2^k Z^2},\qquad D=-\frac{u_3Ze}{2b_3 W^2}.
\]

Let \(Q(v)\) denote the elliptic image and \(T=(0,B)\) the point of order three on the short model. Over \(K_j(\sqrt[3]{2B_j})\) for \(j=1,3\), the coordinates \(X'=X/(2B)^{2/3}\), \(Y'=(H-B)/(2B)=az^3/c-1\) give the good model \(Y'^2+Y'=X'^3\). On the entire closed \(v\)-disk, \(Y'_1=-ev^3\) and \(Y'_3+1=az^3/c_3\) reduce to zero, so \(X'\) reduces uniformly to zero in both factors. The image therefore lies in the residue disk of \(T\) over \(K_1\) and of \(-T\) over \(K_3\). Since the logarithm kills torsion, \(\log Q(v)\) is the formal logarithm of \(Q(v)-T\) in the first factor and of \(Q(v)+T\) in the second. In each factor the translated formal parameter is an integral power series in \(v\) with values uniformly in the maximal ideal. Its formal logarithm converges to one analytic function on the closed disk, so the value at \(v_*\) fixes the integration constant on both residue classes modulo 2.

**Computed with certificate and precision bounds.** The cofactors of the three global columns \(\log(2304P_i)\), with \(2304=2^8 3^2\), give \(\lambda\) after removing their common power of two. Those powers have exponents 26 and 24. The script verifies the formal chart \(v_2(X)=-2v_2(t), v_2(H)=-3v_2(t)\), \(t=-X/H\), when evaluating each required logarithm. On the integral short model its logarithm is \(t+O(t^7)\) with coefficient of degree \(j\) in \(j^{-1}\mathbf Z_2\), since the first correction to \(X=t^{-2}(1+O(t^6))\) has order six. For \(v_2(t)\ge2\) the error therefore has valuation at least \(6v_2(t)\). For each local cube root used in the calculation, the script tests the residual of the unit equation, whose derivative is a unit. It retains at most the verified number of digits in every power-basis coordinate. Each computed formal logarithm is truncated to absolute precision 40 after checking the formal tail bound. Torsion images have logarithm zero.

For the derivative series \(v_2(A)=-1,\ v_2(D)=1\) in both rows. The binomial coefficients for exponent \(-2/3\in\mathbf Z_2\) are integral. The \(j\)-th term after integration has valuation at least \(j-1-\lfloor\log_2(3j+3)\rfloor\), also for the convolution of the two factors. The program takes \(0\le j\le36\), so the entire omitted tail and its base-value correction vanish modulo \(2^{18}\). All retained coefficients meet that absolute precision. In **both** rows
\[
                     \mathcal A(v)\equiv v+v^4\pmod2 .
\]
Each of the two residues is a simple root. Hensel on the convergent integral series gives exactly two 2-adic zeros, one of them the known \(v_*\). The other lifts to the residue recorded below. [2-adic factorization, primitive and lifting](quartic_twoadic.gp)

**Proved here, exact 2-saturation.** The norm of \(B\) is 72 in both rows, so \(E(F)[2]=0\). For every nonempty subset of three independent points form its sum \(S\). A half of \(S\) has abscissa satisfying \(x^4-4X_Sx^3-8B^2x-4B^2X_S=0\). Factor this polynomial over \(F\), test the ordinates, and double every candidate. When a half exists, replace one contributing basis point by it and repeat. Row 2 requires one replacement, the half of the sum of the first two points. Row 3 requires none. The final tests on all seven subsets certify odd index in the free group: any relation modulo two in the full group would yield a half, including after an odd-order torsion shift. Thus every rational point has a well-defined coefficient vector modulo 4 relative to the saturated points.

**Computed with certificate.** At the additional root analytically compute \(\log(2304Q)\) and solve in the saturated columns. Replacing the exact root by its residue modulo \(2^{18}\) costs at most an additive \(O(2^{25})\) in each component: the coefficients of the differential on the unit disk have valuation at least \(-1\); on an increment \(2^{18}h\) its \(j\)-th primitive term gains \(18j-v_2(j)\), and multiplication by 2304 adds eight. The script explicitly inserts this error. The three-row linear solve retains 14 and 17 absolute binary digits respectively, more than the two required for the sieve.

| Row | \(v_*\) | Additional \(v\bmod 2^{18}\) | Coefficients mod 4 | Possible \(z\bmod11\) at \(g=5\) | At \(g=3\) |
|---:|---:|---:|---|---|---|
| 2 | 1 | 130644 | \((2,3,0)\) | \(5,6,9\) | \(1,8,10\) |
| 3 | 4 | 170869 | \((0,1,2)\) | \(0,3,\infty\) | \(4,6,7\) |

At both displayed places over 11 the reduction group has exponent 12. Because the global torsion has odd order, multiplication by three kills its reduction in these exponent-12 groups. For a coefficient vector \(\mathbf n\bmod4\) a global \(Q\) must satisfy \(3\bar Q=3\sum n_i\bar P_i\) at each place. The code exhausts the rational \(z\)-line modulo 11 and all local cubic roots, using the infinity chart as well. In each row the two sets are disjoint, excluding the additional 2-adic root at every height. For the positive control, the known-root coset \((0,3,0)\) leaves \(z\bmod 11\) in \(\{1\}\) for row 2 and in \(\{8,10\}\) for row 3, which includes the known residue \(-1\equiv10\pmod{11}\). [Finite-field sieve](quartic_mws.gp)

**Conclusion of the proof.** Rows 1, 5 and 6 give the boundaries \(t=\infty,-1,0\). Rows 2, 3 and 4 give \(t=1,-1/3,1/3\), by \(s=d z^3=(t+1)/t\). Over each affine parameter the rational \(h\) is unique and the listed values satisfy the equation. At infinity \(h/t^2\) is a cube root of unity with one rational choice. The argument uses neither GRH nor finiteness of a Tate–Shafarevich group.

## 4. The threefold, the Ramanujan line and the two cubic-field ranks

**Proved here, using the refereed reduction.** On the threefold \(Y\) of (1), the primitive positive nine-distinct cube grids are exactly the primitive positive nine-distinct completions on the Ramanujan line. Indeed, the first report proves that every such grid has a finite rational parameter \(t\), and that its roots in original positions \(00,20,21,22\) are proportional to \((1,4,t^2,t+1)\), with a positive scale. The rectangle identity supplies \(h\) as a fifth root at the same scale. The parameters \(0,-1\) give a zero cell, and \(-1/3\) gives \(h=-8/9\). At \(1\) the first and third roots coincide. This leaves \(t=1/3\). Conversely the line is the fiber on \(Y\) with these fixed ratios, so every physical completion there is a grid on \(Y\). [Threefold and projection](REPORT.md#3-a-nonlinear-threefold-with-finite-physical-rational-locus) · [Independent review of the reduction](../../reviews/fibrations/REVIEW.md)

**Refereed elsewhere / open.** Normalize the roots in original positions \(00,21,22,10,20\) to \(9,1,12,10,36\). The values in positions \(12,01,11,02\) must then be \(s,s+999,47385-s,46657-s\). All four must be rational cubes, positive and distinct from one another and the five fixed values. Their simultaneous cover of the \(s\)-line has genus 55, so Faltings gives finitely many primitive positive completions. Their existence remains open. If \(s=(N/D)^3\) in lowest terms, each moving root has denominator \(D\) and the primitive grid contains \(36D\). The **Part II referee's independent sieve** excludes every positive completion with \(D\le10^9\). Hence any primitive completion on the entire threefold has largest root \(>3.6\cdot10^{10}\). Rational points above \(s=\infty\) survive reduction at every good prime. A test for local emptiness of the projective curve therefore cannot eliminate this last line. An affine Mordell–Weil sieve would have to distinguish new points from the known points at infinity. [Ramanujan cover](PART2.md#3-the-ramanujan-line) · [Part II review](../../reviews/fibrations/REVIEW-PART2.md) · [Referee's sieve output and extension](../../reviews/fibrations/part2_sieve.out)

**Refereed, computed with certificate / conditional / open.** For the two elliptic quotients of the separate genus-ten problem, Part III gives \(2\le r_{28}\le3\) and \(1\le r_{5957}\le5\) over their respective fields \(\mathbf Q(\sqrt[3]{D})\). The degree-nine two-descent refines the latter to \(1\le r_{5957}\le3\) conditional on the GRH class-group and unit data used there. The exact two ranks remain open here. The first descents leave unmatched Selmer classes, and the degree-nine field certification in Part III’s bounded run did not finish. Distinguishing those classes requires additional independent points or a second-descent pairing. Neither interval enters the genus-four proof. [Cubic-field descents and rank certificates](PART3.md#2-arithmetic-on-the-last-genus-ten-curve) · [Part III review](../../reviews/fibrations/REVIEW-PART3.md)

## 5. Plane theorem for the README

**Refereed (plane theorem) / conditional (arithmetic consequence).** Let \(T\subset\mathbf P^4\) be any plane defined over \(\mathbf Q\) such that its nine restricted cell forms cut out distinct lines, no three concurrent. Let \(S_T\subset\mathbf P^8\) be its inverse image under coordinatewise cubing in the nine cell coordinates. Every irreducible curve on \(S_T\) over \(\overline{\mathbf Q}\) has normalization of genus at least two. The surface is a smooth complete intersection of six cubics with ample canonical class \(K_{S_T}=\mathcal O_{S_T}(9)\), hence is of general type. The curve exclusion alone gives no bound on the number or heights of isolated rational points. Assuming weak Bombieri–Lang, \(S_T(L)\) is finite for every fixed number field \(L\). Indeed, non-density puts the points in a proper closed subset of a surface. Its finitely many curve components have normalizations of genus at least two, so Faltings applies after adjoining their fields of definition, and the singular points form a finite set. This implication gives no effective height bound. [Plane theorem](PART3.md#1-complete-exclusion-on-rational-nine-line-planes) · [Part III review](../../reviews/fibrations/REVIEW-PART3.md) · [Refereed low-index exclusions](../../reviews/fibrations/REVIEW-PART2.md) · [Lang, *Hyperbolic and Diophantine Analysis*](https://doi.org/10.1007/978-1-4612-2116-6_15)

**Refereed geometry and exact source of the inequality.** The six linear equations of the plane in the projective space of values pull back to cubics. The cubing map is finite, so the preimage has the expected dimension two. In a chart with one nonzero cell fixed, at most two lines vanish. Their local equations on \(T\) are independent parameters when both vanish. Taking their cube roots gives smooth local parameters, while the other root extractions are étale. The complete intersection is connected, and adjunction gives the stated canonical class. For the curve exclusion, Part III uses A. Langer, *Logarithmic orbifold Euler numbers of surfaces with applications*, Proc. London Math. Soc. **86** (2003), 358–396, Theorem 0.1 of the linked preprint. On a normal complex projective surface \(X\) with a \(\mathbf Q\)-divisor \(D=\sum a_iD_i\), \(0\le a_i\le1\), if \((X,D)\) is log canonical and a positive multiple of \(K_X+D\) is effective, the theorem gives
\[
                       (K_X+D)^2\le 3e_{\rm orb}(X,D).
\]
For \(X\) smooth and \(D\) reduced with simple normal crossings, the pair is log canonical and \(e_{\rm orb}(X,D)=e_{\rm top}(X\setminus D)\). In the application \(X=W\) is the double cover branched over a smooth elliptic fiber of class \(2nF\). The boundary has 18 smooth rational components and \(9n\) ordinary nodes. For \(n\ge3\), \(K_W+D\) is nef and big, hence has an effective multiple. The inequality becomes \(36n-54\le3(9n-12)\), forcing \(n\le2\). The separately refereed rational-plane argument excludes \(n=1,2\). [Langer, Theorem 0.1 and orbifold Euler number](https://arxiv.org/abs/math/0012180) · [Published paper](https://doi.org/10.1112/S0024611502013874) · [Double cover and intersection calculation](PART3.md#1-complete-exclusion-on-rational-nine-line-planes)

## Reproduction and review status

**Computed with certificate.** From this directory run

```sh
nice -n 19 gp -fq residual_points.gp </dev/null
```

The driver replays the quartic descent, the upper rank bounds and the calculation at 7 before checking the new point witnesses, disks at 43 and 2, and sieve at 11. A complete run has no GP error and ends with “five affine points and one rational point at infinity”. The abscissa search used to find the witnesses is optional. Parts I and II have independent reviews. The genus-four determination in this report is a written proof with reproducible certificates, pending independent review. [Driver](residual_points.gp) · [Witnesses and saturation](quartic_points.gp) · [43-adic disks](quartic_disks.gp) · [2-adic integrals](quartic_twoadic.gp) · [Mordell–Weil sieve at 11](quartic_mws.gp) · [Abscissa search](quartic_search.cpp)
