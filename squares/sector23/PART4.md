# The three-column descent for the adjacent profile `(0,q,1)`

**Written proof, independently refereed, with exact computational certificates.** For a set of odd positive indices of natural density **at least 99.03216% among odd indices**, neither choice of ordinate signs in the profile `(0,q,±1)` can occur on a magic square of nine distinct integer squares, at any height. Every odd non-Pell index from 3 through 3399 has a prime obstruction at most 487. The next one, **3401**, has strict local points on the three-column descent over the reals and at every prime through **1,000,000**, including both prime divisors of its nonsquare boundary value. Whether it survives at every place is open. The referee also found the non-Pell residue survivors 6161 and 8399 through 200,000. [Independent follow-up](../../reviews/squares-sector23/REVIEW-PART4.md) · [Congruence and density certificate](part4_periods.py) · [Million-prime certificate](part4_extend.py)

**Written proof, independently refereed, with exact computational certificates.** At the Pell index **29**, adjoining the other two columns or adjoining \(i\) gives explicit further factorizations described in §3. For every finite collection of finite torsors unramified at the rational boundary point, the boundary lifts through a choice of twists. This statement concerns local images of these twists. Covers ramified at that point and global Chabauty lie outside its scope. Finite local-image tests on such twists, including finite Mordell–Weil congruences, retain strict local points. A global computation that could still exclude 29 is specified in §3. Neither that exclusion nor the all-prime characterization of the non-Pell indices is proved here. Section 4 gives a different, pointwise target for the signed Gram problem off an elliptic relation curve.

## 1. Uniform prime tests and the index density

**Inputs and notation.** Work in the ordered adjacent placement with the generator in the centre row, modulo reversing the axis. Write \(d=D/m\), \(m=e^2\), and let \(x_q(d)\) be the abscissa of the \(q\)-multiple of a point with abscissa 1 on \(y^2=x^3-d^2x\). The occupied row middles are \(1,x_q\), the missing middle is \(Z=2-x_q\). For \(h=-1,0,1\), use the coprime signed forms from PART3,
\[
   x_q-hd=(1-hd)A_h^2/B^2,\qquad A_h(0)=1,\quad B(0)=q.
\]
For odd \(q\), put \(\pi=\sqrt2,\ K=\mathbf Q(\pi),\ \epsilon=1+\pi,\ \delta=(-1)^{(q-1)/2}\). A board requires \(1\pm d\) to be squares, and in each of the three columns it requires both \(2B^2-A_h^2\) to be a rational square and \((A_h+\pi B)/(\delta\epsilon)\) to be a square in \(K\). The sign of the physical ordinate does not change any abscissa. Even \(q\) is already excluded by the parity of the primitive word. The rank floor and parity have been refereed. The general three-column descent has an independent referee report. [PART3 review](../../reviews/squares-sector23/REVIEW-PART3.md) · [PART4 review](../../reviews/squares-sector23/REVIEW-PART4.md) · [Three-column proof and signed normalizations](PART3.md) · [Refereed height and parity inputs](../../reviews/squares-rank-floor-second/REVIEW.md)

**Written proof, exact local criterion at 7.** Among odd indices the full 7-adic rule is

| \(q\bmod28\) | Solubility of the descended column conditions over \(\mathbf Q_7\) |
|---|---|
| \(\pm1,\pm13\) | Always, in the strict chart |
| \(\pm5\) | Exactly when \(2q^2-1\) is a square in \(\mathbf Q_7\) |
| \(\pm3,\pm7,\pm9,\pm11\) | Impossible |

Here and below strict points concern \(q>1\). By the residue table of PART3 the first line has a surviving reverse boundary with nonzero raw and unit residues. Take \(1-d=t^2\) with \(t\) small and nonzero. The last line has no residue disc. In the middle line the only possible disc is \(d\in7\mathbf Z_7\). Set \(D_0=2q^2-1\). The regular even function \(x_q(d)\) gives \(Z=D_0/q^2+O(d^2)\) with integral coefficients there, since \(7\nmid B(0)\). If \(v_7(d)<v_7(D_0)\), then \(v_7(Z)>v_7(d)\), and \(Z-d,Z+d\) have opposite leading units. Both cannot be squares since \(-1\) is a nonsquare. Thus \(v_7(d)\ge v_7(D_0)>0\). Now \(Z/(D_0/q^2)\equiv1\pmod7\), so the required middle square forces \(D_0\) square in \(\mathbf Q_7\). Conversely at zero the two normalized split factors have product \(D_0\), and the nonvanishing one is a square unit by the residue table. If \(D_0\) is square, both are squares. All three columns specialize identically and openness gives strict points. The perturbations avoid a finite set of divisions and collisions since \(x_q(0)=1/q^2\ne1\) and the two independent grid steps have nonconstant ratio. [Residue table and disc proof](PART3.md#3-excluded-profiles-and-the-boundary-that-survives)

**Written proof, density at 7.** On each fixed \(q\equiv\pm5\bmod28\) disc, \(q\mapsto 2q^2-1\) maps bijectively and measure-preservingly onto \(7\mathbf Z_7\), by Hensel lifting and its unit derivative. The conditional probability of an even positive valuation and a square leading unit is \(\tfrac12\sum_{j\ge1}6/7^{2j}=1/16\). Thus the full 7-adic survival density among odd \(q\) is \(33/112\). Congruence densities converge to these measures because the undecided set with \(v_7(D_0)\ge n\) tends to zero. As an independent finite control the replay computes \(x_q\) directly on the physical curve modulo 343. For each representative \(1\le q<4\cdot343\) in the two exceptional classes it tests the three raw squares throughout the zero disc up to the first witness or exhaustion, comparing the result with \(D_0\) being square modulo 343. [Prime-power replay](part4_periods.py)

**Written proof, finite rule at any odd prime.** The following rule uses residue squares, including zero, so failure excludes at every height. Indeed the base squares \(1\pm d\) give exactly the integral residues \(d=0\), \(d=\pm1\) when 2 is square, and those for which both shifts are nonzero squares. A pole needs \(-1\) square by their ratio. Reflection \(d\mapsto-d\) exchanges the outer columns. At \(d=0\) check the pair \((u,v)=(1,q)\) with sign \(\delta\). At \(d=\pm1\) when 2 is a square, or infinity when \(-1\) is a square, check the reversed pair \((q,1)\) with sign \(+1\). In both cases the tests on the pair are
\[
  2v^2-u^2\in\mathrm{Sq}_p,\qquad
  (u+tv)/(\mathrm{sign}\,(1+t))\in\mathrm{Sq}_p\quad(t^2=2\bmod p).
\]
The two unlisted columns on a reverse chart are automatically squares by the signed translation formulas; at infinity the three numerators and denominator are \((1,\delta q,1;\delta)\). At inert primes there is no split test. A nonzero residue in the quadratic residue field is a square exactly when its norm is a square in the prime field (Euler's criterion). Write \(B_p^\delta\subset\mathbf F_p\) for indices passing a boundary. [Homogeneous division evaluations](part3_discs.py)

For generic \(d\ne0,\pm1\) with \(1\pm d\) square, let \(r_d\) be the order of \(R=(1,\sqrt{1-d^2})\) on the physical curve over \(\mathbf F_p\). Let \(M_p=\mathrm{lcm}(4,\{2r_d\}_d)\). The generic pass set is periodic modulo \(M_p\); denote its odd residue classes by \(G_p\). The complete necessary residue rule is
\[
             q\bmod M_p\in G_p\quad\text{or}\quad q\bmod p\in B_p^{\delta_q}.       \tag{1}
\]
Here is the periodicity argument, including at a pole of a multiple. On \(Y^2=X^3-X\) set \(X=1/d\), and take the normalized projective abscissae \((a,b)=(\phi_m,\psi_m^2)\), \((c,e)=(\phi_{m+1},\psi_{m+1}^2)\), where here \(m=(q-1)/2\). The signed column pairs, up to a common square, are
\[
 B=ae-bc,\qquad A_h=\frac{(a-hb)(c-he)-(3h^2-1)be}{X-h}.
\]
The first identity is the odd division recurrence. The second follows from differential addition for the shifted coordinate \(z=X-h\), where \(z(P+Q)z(P-Q)=((z(P)z(Q)-(3h^2-1))/(z(P)-z(Q)))^2\). The leading terms at \(X=\infty\) fix the positive numerator sign; clearing the common \(d^{(q^2-1)/2}\) changes neither square class. The replay uses the polynomial identity after clearing denominators, including at coincident multiple abscissae.

For a finite multiple \([n]R\), the projective pair is represented by \((x([n]R)/d,1)\) times a square for odd \(n\), or times \(d\) times a square for even \(n\). Indeed \(Y^2=(1-d^2)/d^3\) has square class \(d\), and an even division polynomial contains the factor \(2Y\). At a pole use \((1,0)\); the scales are then \(d\) for odd \(n\) and 1 for even \(n\), modulo squares. This follows from \(\omega_n^2=\phi_n^3\) at the pole, with \(\omega_n\) odd in \(Y\) for odd \(n\) and even otherwise. The pair for \(n=0\) is \((1,0)\). Replacing \(m\) by \(m+r_d\) preserves both abscissae. If parity changes, both scales change by \(d\); all the displayed bilinear forms change by a common square. Keeping \(q\bmod4\) retains the unit sign. This proves (1).

**Exact computation with two implementations.** Examples of (1) are listed below. Signs index the two boundary sets. All sets are written in least nonnegative residues.

| \(p\) | \(M_p\) | \(G_p\) | \(B_p^+\) | \(B_p^-\) |
|---:|---:|---|---|---|
| 11 | 12 | 1,5,7,11 | 1,4,5,6,7,10 | same |
| 13 | 20 | 1,5,9,11,15,19 | 0,1,3,4,5,8,9,10,12 | same |
| 17 | 20 | 1,9,11,19 | 0,1,5,6,11,12,16 | same |
| 31 | 16 | 1,7,9,15 | 0,1,4,5,6,8,11,12,14,20,23,24,25,29,30 | 0,1,2,6,7,8,11,17,19,20,23,25,26,27,30 |

**Exact computation, density certificate.** Intersect (1) for the 33 odd primes through 151 other than 109 and 149. The surviving fraction among odd indices is
\[
 \frac{79404845200765574803072}{5640482801091953277107645}.
\]
Replacing the 7-residue rule by the full 7-adic rule reduces it to
\[
 \frac{4962802825047848425192}{512771163735632116100695}
       =0.00967839686789896\ldots .                                            \tag{2}
\]
For reproducibility, condition on each odd class modulo 302400. Every remaining prime in a period in this menu is one of 11,13,17,19,29. For each such prime sum over its residues, applying its own test and all tests whose period depends on it. At each other prime outside the base the number of admissible residues is \(p\) if the generic alternative holds and \(|B_p^\delta|\) otherwise. Multiply these independent counts and sum over the base. The base contains only one power of 7, so the conditional factor \(1/16\) applies unchanged. An affine group-law implementation enumerates the base via its conic parametrization. The independent division-polynomial implementation checks every generic class and every boundary class at all 33 primes. The count is repeated after absorbing 13 into the base, and independently by exhaustive enumeration of the whole CRT period for a smaller prime menu. Equation (2) is an upper bound on the upper natural density of indices realized by boards. Density one for the exclusions remains open. [Exact CRT and both local computations](part4_periods.py)

## 2. First non-Pell survivor through one million

**Exact computation with independent cross-check.** Every odd \(3\le q\le3401\) except \(5,29,169,985,3401\) is excluded already modulo a prime at most 5000. The first four are Pell indices and pass at every place by the rational boundary. For each excluded index the replay checks all discs at a witnessing prime using independently evaluated division polynomials, including both signs of \(d\) and infinity. The first search instead uses a differential-addition ladder to produce adjacent pairs. [Ladder search](part4_sieve.py) · [Direct check at every excluding prime](part4_extend.py) · [Pell-boundary proof](PART3.md#3-excluded-profiles-and-the-boundary-that-survives)

**Exact computation with Hensel witnesses.** Here a strict local point has \(1\pm d\) and all three \(2B^2-A_h^2\) nonzero squares over the completion, all three normalized unit quotients nonzero squares over its tensor product with \(\mathbf Q(\sqrt2)\), and distinct nonzero cells. For \(q=3401\) the non-Pell value is \(D_0=23133601=359\cdot64439\). At its prime factors the open generic discs \(d=8\bmod359\) and \(d=120\bmod64439\) work. Among all 78,497 odd primes through one million, the replay uses the zero disc 29,396 times, the disc at 1 another 7,366 times, infinity 4,834 times and other discs 36,901 times. In each case all three raw and normalized unit radicands are **nonzero squares** in their respective residue fields. The divided forms are checked again with the signed division recurrence at each individual witness. At generic discs both base entries are square units. On the chart at 1 take \(1-d=t^2\); at infinity take \(d=t^{-2}\) when \(-1\) is square and clear the homogeneous forms by their common square scale. On each chart openness allows a strict perturbation avoiding the finitely many characteristic-zero poles, branch points and cell collisions, including when \(B\) vanishes in the residue field. At a nonsplit place the residue-field norm criterion above and Hensel lift the units. These are local points on the descended column equations, beyond a pass allowing singular zero residues. [Per-prime recurrence checks and independent prime list](part4_extend.py)

**Written proof, remaining small places.** At 2 take \(d\) near zero. Since \(3401\equiv1\bmod8\), \(D_0\equiv1\bmod8\) is a square, and \((1+3401\pi)/\epsilon\) differs from 1 by an element of \(\pi\)-adic valuation at least 7, greater than \(2v_\pi(2)=4\). It is a square by Hensel. At the real place all three raw values are positive near zero, both embeddings of the normalized factors are positive and the missing middle limits to \(2-1/q^2>0\). Small positive \(d\) gives nine distinct positive entries in that real neighborhood. This proves the claimed finite range of local solubility.

**Open, all primes.** The genus of the geometrically connected full descent cover in the profile report gives a sufficient large-good-prime bound \(p+1-2g\sqrt p>256h\), with \(h\) the number of discarded base values and \(g=192(q^2-1)-63\). At 3401, \(g=2,220,825,537\); even the scale \(4g^2\) is about \(1.97\cdot10^{19}\). The intervening primes and the bad primes remain. More generally, no fixed finite menu can characterize Pell indices, by the congruence construction in PART3. Neither (2) nor the 3401 certificate proves an exception to the conjectured all-place implication. [Hasse–Weil argument](../profiles/PART3.md) · [Fixed-menu limitation](PART3.md#3-excluded-profiles-and-the-boundary-that-survives)

## 3. Second descent at the Pell index 29

**Written proof, starting point.** Put \(T=d^2\). The middle forms \(A_0=A(T), B=B(T)\) have degree 210 in \(T\); the rational quotient \(H:Y^2=2B(T)^2-A(T)^2\) has genus 209. The unit descent \(V^2=(A(T)+\pi B(T))/\epsilon\) over \(K\) has genus 104. At zero \(H\) has the two rational points \((0,\pm41)\), and the unit factor is a square with the explicit lift
\[
        (1+29\pi)/(1+\pi)=57-28\pi=(7-2\pi)^2 .
\]
This works in all three columns. Over \(K\) write \(g_{h,\pm}=(A_h\pm\pi B)/(1\pm\pi)\), and put \(K'=K(i)\). Taking both conjugates realizes the unit descent with rational parameter. [Genus and Pell proofs](../tail/REPORT.md) · [Normalization and boundary check](part4_pell.py)

**Written proof with factor-degree certificates.** Over both \(K\) and \(K'\), the polynomial \(A(T)+\pi B(T)\) is irreducible of degree 210, and \(A_1(d)+\pi B(d^2)\) is irreducible of degree 420. The conjugates and the other shifted column follow by symmetry. For the middle polynomial the reductions at \(17,\pi\mapsto\pm6\) have factor degrees \((7,203)\) and \((1,12,22,75,100)\). The only common subset sums are 0 and 210. For the shifted polynomial the lists at \((17,6),(17,-6),(41,17),(41,-17)\) are respectively
\[
 (5,6,11,16,18,364),\quad(6,7,10,19,41,61,84,192),\quad
 (11,17,33,359),\quad(1,1,7,18,22,38,115,218).
\]
Here only 0 and 420 survive. All four reductions retain degree, are squarefree and have degree-one residue field in \(K'\) since both primes split completely. An actual factor over \(K'\) would reduce with degree preserved at each such place after locally making the full polynomial monic. At \((17,-6)\) the middle polynomial has the simple root \(T=3\), a nonsquare. Hensel embeds its root field into \(\mathbf Q_{17}\) with nonsquare \(T\), so \(A(d^2)+\pi B(d^2)\) is also irreducible, of degree 420 in \(d\). The replay constructs the polynomials first from integral division polynomials and independently from the multiplication map in PARI and uniquely signed polynomial square roots. It checks every factor-degree list again by \(\gcd(f,X^{p^j}-X)\). [Exact certificates](part4_pell.py)

**Written proof with residue certificates, further factorization on the base conic.** Adjoin \(\sqrt{1-d},\sqrt{1+d}\), giving the rational parameter \(d=4t(1-t^2)/(1+t^2)^2\) of degree 4. In the root field of \(g_{1,+}\) we have \(x_q=2-d\), whence \((1+d)A_{-1}^2/B^2=2\). Thus \(1+d\) is square in that field. The unit \(1-d\) is nonsquare, witnessed by the simple root \(d=4\) at \((41,-17)\). The pullback of this degree-420 branch divisor therefore splits over either field into **two irreducible factors of degree 840** on the \(t\)-line. They are distinguished by \(\sqrt{1+d}\,A_{-1}=\pm\pi B\), with \(\sqrt{1+d}\) now a rational function of \(t\); taking gcds of the cleared functions gives the factors. Reflection gives the factorization at the other shifted column. At the middle branch, the simple roots \(d=8,33\) at \((41,17)\) give independent quadratic characters on \(1-d,1+d\). Thus the middle divisor pulls back to **one** irreducible factor of degree 1680. These statements also hold after adjoining \(i\). For the degree count, at an unramified branch divisor of degree 420, adjoining two square roots of residue-class rank \(r\) yields \(2^{2-r}\) primes of degree \(420\cdot2^r\). None of these divisors lies over \(t=\infty\), which maps to \(d=0\). [Simple-root and character checks](part4_pell.py)

In the preceding gcd one can take \(\sqrt{1+d}=(1+2t-t^2)/(1+t^2)\), with the other sign giving the other factor.

**Written proof with residue certificates, imposing the other columns simultaneously.** Over \(K(d)\) choose one branch polynomial \(g_{h,+}\). Adjoin square roots of the other seven radicands (the two base factors and the five remaining normalized factors). Their global square-class rank is seven, since each has a simple zero away from the others. Squarefreeness, full degree and pairwise coprimality of all eight polynomials are certified together at \((17,6)\). The cover is unramified at the chosen zero divisor. Its decomposition there is

| Chosen degree-420 divisor | Residue square-class rank of the seven, over \(K\) / \(K'\) | Number of primes above it, over \(K\) / \(K'\) |
|---|---|---|
| Middle | 7 / 6 | 1 / 2 |
| Shifted | 5 / 5 | 4 / 4 |

Each prime has degree \(420\cdot2^r\) over the constant field when the indicated rank is \(r\). To see the lower bounds, order the radicands as \(1-d,1+d,g_{-1,+},g_{-1,-},g_{0,+},g_{0,-},g_{1,+},g_{1,-}\), skipping the chosen zero, with the first entry bit 0. For a simple root over a split residue prime, Hensel gives an embedding of the branch field into the local field. For a product of the seven units to be a square, its mask must pair evenly with the mask of nonsquare residues there. For the middle branch the six rows at completely split primes have masks \(81,26,66,91,87,59\), leaving kernel \(\{0,111\}\). The row \((31,\pi\mapsto8,d=3)\) has mask 37 and eliminates 111 over \(K\). The shifted rows have masks \(125,61,84,24,77\), leaving \(\{0,2,60,62\}\) even over \(K'\).

For the matching upper bounds use the identity at a zero of \(g_{h,+}\),
\[
        g_{j,+}g_{j,-}=B^2 (h-j)d/(1-jd),\qquad j\ne h.
\]
It follows from \(x_q=2-hd\). At the middle branch, mask 111 is \(-1\) times a square and hence becomes square over \(K'\). At the shifted branch, mask 2 is \(1+d\), already square, and mask 60 is \(2/(1+d)\) times a square. Their product gives 62. These account for the entire kernels. This calculation identifies the further splitting provided by the other columns and by the Gaussian extension. It supplies no prime obstruction to the lifted boundary or determination of strict rational points. [All character triples, second calculation of every mask and Frobenius checks](part4_pell.py)

**Written proof, limit of finite descent and finite Mordell–Weil sieves.** Let \(B_*\) be a rational smooth boundary lift at \(d=0\) of the physical root curve for a Pell index. For any finite collection of finite torsors étale there (twists use the fibre torsor and its inner form when the group is noncommutative), twist each by its fibre class at \(B_*\); the fibre of the twist at \(B_*\) has a rational point. Their fibre product is étale there and has a rational point over \(B_*\). By the local inverse function theorem, its local image contains a neighborhood of \(B_*\) at every place. The strict chart meets each neighborhood (on the physical side at infinity). For torsors over \(K\) on a quotient one can pull back to the root curve and impose conjugate conditions by restriction of scalars over the same base; the same rational fibre argument applies. The smooth component through the rational lift is geometrically integral: the geometric component through that point is unique and Galois-invariant. Outside finitely many places it has good reduction; the Hasse–Weil bound eventually exceeds the number of boundary points, providing strict integral local points there as well. Hence these finite adelic lifting tests cannot exclude the strict chart. Likewise a Mordell–Weil sieve using finitely many continuous reductions to finite quotients retains the class of \(B_*\) and a neighborhood with the same reductions at all inspected places. This argument covers local-image obstructions, including further étale factorizations with twists. It makes no prediction about the rational points of a twist or the zeros of a global Chabauty integral.

**Conditional finite target at 29.** The displayed model of \(H\) has good reduction at 3: its degree-420 right side remains squarefree of full degree modulo 3. Every physical \(T=d^2\) lies in \(9\mathbf Z_3\) by the primitive step conditions. It lies on a disc of \((0,\pm41)\). It suffices to certify a differential
\[
      \omega=\sum_{j=0}^{208} b_j T^j\frac{dT}{2Y},\qquad
      b_j\in\mathbf Z_3,\quad b_0\in\mathbf Z_3^\times ,
\]
annihilating the logarithms of \(J(H)(\mathbf Q)\). On either disc its expansion has integral coefficients and unit constant term. For \(T\ne0\) in the disc the first term of its integral from the boundary has valuation \(v_3(T)\); term \(n\ge2\) has valuation at least \(n v_3(T)-v_3(n)>v_3(T)\). A rational point on that disc must therefore have \(T=0\). The missing input is a certified rational Mordell–Weil span and such an annihilator, or another global point bound. No rank computation at genus 209 is claimed. At \(q=5\) the curve author's independently refereed genus-five calculation does supply the corresponding annihilator despite a rational Pell boundary. [Reduction certificate](part4_pell.py) · [Genus-five calculation](../profile-curves/PART2.md)

## 4. Numerical kernel away from an elliptic relation curve

**Status and inputs.** Fix a primitive frame and its square contents, the algebraic real marks with a chosen orientation, and the actual real Néron terms. The finite signed assignments consist of whole prime powers on both axes with the prescribed coupling and dyadic terms. On a geometric relation (possibly torsion), the rigidity proof of PART3 makes the strict frame a genuine board when the signs agree with the relation. Off the relation curve a positive semidefinite candidate \(G\) need not be the canonical Gram of the algebraic marks. For a kernel word \(c\), PART3 proves \([\ell(U)]=0\) and vanishing of the polar pairings in \(\mathbf R/\log\overline{\mathbf Q}_{>0}^{\times}\), with \(U=\sum c_i P_i\) on the normalized real curve. There is no established implication from these conditions to torsion of \(U\). [Exact finite sign test](PART2.md#4-exact-feasible-region-of-the-single-sign-gram-model) · [Rigidity and archimedean obstruction](PART3.md#1-what-the-exact-signed-equations-force)

**Written proof, a finite list of explicit algebraic targets for a fixed flagship word.** Write the word \(qP+Q\), absorbing its sign into the orientation of \(Q\) and its Gram edges. Put \(\mathcal Q(v)=v^{\mathsf T}Gv,\ S_n=nP+Q\), and \(w_P=\exp(\ell(P)-h_P)=\sqrt{g_P/D}\), similarly for \(Q\). Write \(F=2G_{PQ}-R_{PQ}\) for the finite signed sum on that edge. Use normalized abscissae \(X=x/D\). Set
\[
 W_0=w_Q,\qquad W_1=\frac{w_Pw_Q\exp(-F)}{\sqrt{|X(P)-X(Q)|}},\qquad
 W_{n+1}=\frac{W_n^2 w_P^2}{W_{n-1}|X(S_n)-X(P)|}.
\]
These are positive real algebraic numbers computable by group law and rational prime powers. The formulas apply off a geometric dependence, where all abscissae used are finite and distinct in each difference. They give exactly
\[
      W_n=\exp\{\ell(S_n)-\mathcal Q(n e_P+e_Q)\}.
\]
For \(n=1\), add the Néron parallelogram formula to \(\ell(P+Q)-\ell(P-Q)=2R_{PQ}\) and divide by two. For the recurrence subtract the quadratic-form parallelogram from the Néron parallelogram at \((S_n,P)\); the latter has the correction \(-\log|X(S_n)-X(P)|\). Exponentiation gives the formula. Thus for an already positive semidefinite full matrix, \(G(q e_P+e_Q)=0\) is equivalent to \(\exp\ell(S_q)=W_q\). For any candidate the PSD, exact rank, lattice minima, depth and opposite-axis conditions still apply. The replay compares the edge normalization and twelve recurrence steps on genuine rational doubles to the exact reduced denominators of their independently computed abscissae; for these doubles \(\exp(2(\ell-\widehat h))=1/\mathrm{den}(X)\). [Exact denominator comparison](part4_kernel.gp) · [Duplication and real normalization](PART2.md)

**Open, decisive computations.** At fixed input, enclose \(\ell(S_q)\) by the certified duplication tail and compare with the finitely many \(\log W_q\). Disjoint intervals for every allowed assignment certify exclusion at that input. An off-graph example needs exact equality for one assignment, proof that \(S_q\) is nontorsion, and verification of the full two-axis constraints; numerical proximity cannot certify it. A universal exclusion would need a uniform separation argument or a complete bound on the rational inputs. The density and boundary arguments of §§1–3 concern geometric relation curves and provide neither.

## Replay

From this directory, the first two commands use standard Python 3, the third also needs python-flint and cypari2, and the last uses PARI/GP.

```sh
python3 -B part4_periods.py
python3 -B part4_extend.py
python3 -B part4_pell.py
gp -q part4_kernel.gp
```

The second command invokes the ladder search in [part4_sieve.py](part4_sieve.py). Its default prime ceiling is one million. The square tests, congruence counts, division recurrences, residue ranks and polynomial factor-degree assertions use exact arithmetic. The full-prime non-Pell criterion, the exclusion of 29, and the existence of an off-graph numerical-kernel witness remain open here.
