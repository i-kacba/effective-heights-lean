# One rank-two axis

**Results, written here.** If the three marks of the step-\(D\) axis of a primitive board have rank two, then the opposite common finite pole depth is \(K_S>0.23\log e\). The dependence of the \(D\)-axis coefficient bound on its own depth \(K_D\) or its own class \(n_D\) persists. The rank-drop locus is thin on the rational root surface. It lies in the images of ten geometrically irreducible degree-nine covers for the specified axis. These results leave the \((2,3)\) sector open.

**Two-axis corollary, written here.** Applying the new depth test twice and iterating the trace estimate forces both rank-two axes to have \(K>0.4\log e\), hence primitive relation norm at most two. The elementary exclusions at this norm then rule out \((2,2)\). The finite input in this proof is the independently reproduced small-center floor. The earlier adversarial review concerns Part 2.

**Exact computation.** Among 176,213 primitive magnitude profiles of sup-norm at most 74, precisely 20,349 pass the projected certificate predicates at every prime through 947. Two implementations of the local test give the same records. This is a finite list of local survivors. [Profile records](single-axis-74.csv.gz) · [Local replay](single_axis.py)

## 1. Opposite depth from one singular Gram matrix

Use the notation of [Part 2, §1](PART2.md#1-coupled-gram-obstruction-to-two-rank-two-axes). Write the nine positive square cells as \(C_{ij}=m+iS+jD\) with \(i,j=-1,0,1\), \(m=e^2>D+S\), and \(\gcd(m,D,S)=1\). Choose \(D,S>0\). Put \(L=\log e\), \(M_i=m+iS\), \(N_j=m+jD\), \(g_i=\gcd(D,M_i)\), and \(g'_j=\gcd(S,N_j)\). The \(D\)-axis marks \(P_i\) have abscissae \(M_i\) on \(E_D:y^2=x^3-D^2x\), and the \(S\)-axis marks \(Q_j\) have abscissae \(N_j\) on \(E_S\). All are rational doubles. Set
\[
 F_D=D/\prod_i g_i=\exp(2K_D),\qquad F_S=S/\prod_j g'_j=\exp(2K_S).
\]
The products of the contents equal their lcms because the contents on each axis are pairwise coprime. Each content is itself a square.

**Refereed inputs.** Write \(h_i=\widehat h(P_i)\), with \(\widehat h\sim h(x)/2\). Then \(h_i\ge\frac12\log(M_i/g_i)\) and \(h_i<\frac12\log((M_i+D)/g_i)<L+\frac12\log2\). The uniform off-diagonal bound, before replacing the transverse step by a power of the center root, is
\[
 |\langle P_i,P_j\rangle|\le b_D
 :=\frac{K_S}{2}+\frac14\log(6m/S)-\frac16\log2\qquad(i\ne j).
 \tag{1}
\]
The independently reproduced central-offset search gives \(L>18\log2\). None of these inputs assumes a rank for the \(S\)-axis. [Gram referee](../../reviews/squares-gram/REVIEW.md) · [Adversarial audit, links (a)–(d)](../../reviews/squares-22/REVIEW.md#1-links-af-one-by-one)

**Written here.** The trace has the lower bound
\[
 \sum_i h_i\ \ge\ T_D:=K_D+\frac12\log\frac{M_-M_0M_+}{D}>2L+K_D .
 \tag{2}
\]
The last inequality uses \(M_->D\), \(M_0=m\), and \(M_+>m\). The crossing divisibility \(g_i g'_j\mid C_{ij}\) gives
\[
 \prod_j g'_j\le \frac{M_i(M_i^2-D^2)}{g_i^3}.
\]
Consequently each \(D\)-axis diagonal satisfies
\[
 \begin{split}
 h_i&\ge\frac{\log S-2K_S-\log(1-(D/M_i)^2)}{6}\\
 &\ge\frac{\log S-2K_S}{6}.
 \end{split}
 \tag{3}
\]
The square-content denominator gives a separate pair bound \(h_i+h_j\ge K_D+\frac12\log(M_iM_j/D)\) for \(i\ne j\). These inequalities retain information even if a single content \(g_i\) is near \(D\).

**Written spectral test.** If a real positive semidefinite Gram \(G\) has diagonals \(h_i>0\) and its off-diagonals have absolute value at most \(b\), then
\[
 v^T Gv\ \ge\ \sum_i (h_i+b)v_i^2-b\Big(\sum_i|v_i|\Big)^2 .
\]
Weighted Cauchy–Schwarz shows \(G\) is positive definite if \(b\sum_i(h_i+b)^{-1}<1\). Thus a rank-two \(D\)-axis satisfies
\[
 b_D\sum_i(h_i+b_D)^{-1}\ge1 .
 \tag{4}
\]
This test can also use diagonal lower bounds in place of exact heights by maximizing the reciprocal sum under (2), (3), the pair inequalities, and the individual upper bounds. For example, for common bounds \(u\le h_i\le H\), \(\sum h_i\ge T\), with \(T-2H<u\) and \(T-2u>H\), the maximum is attained at a permutation of \((u,T-u-H,H)\). The decreasing objective first replaces the trace by \(T\). The convex objective on that plane attains its maximum at a vertex, and the two displayed inequalities identify the vertices. At fixed \(h_i>0\), \(b/(h_i+b)\) increases with \(b\). This gives a board-dependent necessary inequality with explicit entries as well as a uniform test.

To get a uniform constant, both steps satisfy \(\log S,\log D>\frac32L+\frac{149}{100}\log2\). For a central progression with endpoints \(a^2,b^2\), write \(X=(b+a)/2\) and \(Y=(b-a)/2\). The roots on a primitive board are odd because square progressions modulo four are constant along each row and column. Hence \(X,Y\) are positive integers with \(X>Y\), \(X^2+Y^2=e^2\), and step \(2XY\). Since \(X\le e-1\), \(2e-1\le Y^2<e^2/2\). The function \(4z(e^2-z)\) increases up to \(e^2/2\). Thus the squared step is at least \(4(2e-1)(e-1)^2\), which exceeds \(2^{149/50}e^3\) for \(e>2^{18}\). For the last comparison one can use \(4(2-2^{-18})(1-2^{-18})^2>79/10>2^{149/50}\).

Suppose \(K_S\le23L/100\). Divide the Gram by \(L\) and put \(t=(\log2)/L\in(0,1/18)\). By (1) with \(\log_2 6<517/200\), the off-diagonal bound is at most \(b(t)=6/25+(257/2400)t\). By (2) and (3), the trace is at least two, the diagonals are at least \(u(t)=13/75+(149/600)t\), and they are at most \(H(t)=1+t/2\). The vertex rule applies on the entire indicated interval. Put \(v(t)=2-u(t)-H(t)\). The required strict inequality for positive definiteness is equivalent to
\[
 u(t)v(t)H(t)>2b(t)^2(1+b(t)).
 \tag{5}
\]
In fact the general reciprocal test for a triple \(x,y,z\) expands to \(xyz>b^2(x+y+z)+2b^3\). For (5), substituting \(t=s/18\) and expressing the difference in the basis \(\binom3j s^j(1-s)^{3-j}\) gives the coefficients
\[
 \frac{62}{140625},\quad\frac{281}{486000},\quad
 \frac{1462933}{2799360000},\quad\frac{415610647}{1612431360000}.
\]
They are positive, and the basis functions are nonnegative and sum to one on \([0,1]\). This proves \(K_S>23L/100\) using only rank two on \(D\). [Exact coefficient check](one_axis_constants.py)

**Two rank-two axes, written here.** Suppose both depths exceed \(xL\). For the \(D\)-axis, the trace then exceeds \((2+x)L\), and every diagonal exceeds \(xL\) from its own common depth. On either axis the normalized height cap is \(H_0=37/36\). If the opposite depth is at most \(yL\), the normalized off-diagonal cap is \(b=131/1000+y/2\) by (1) and the central-step bound. The same vertex rule now gives the test on diagonals \((x,2-H_0,H_0)\). For
\[
 (x,y)=(23/100,3/10),\quad (3/10,7/20),\quad (7/20,2/5)
\]
the reciprocal test is strict by exact rational arithmetic. It successively gives both \(K_D,K_S>2L/5\). The rank-two lattice bound in §2 gives \(\|c\|_\infty<(2/\sqrt3)(37/36)/(2/5)<3\) on each axis. Reduction at two forces the sum of coefficients to be even. In a primitive row of norm at most two there are then precisely two odd coefficients. The magnitudes \((0,1,1)\) would equate two distinct abscissae, and the magnitudes \((1,1,2)\) are excluded by the signed group-progression argument over \(\mathbf Q_3\) in the prior work. The group-progression identity was re-derived symbolically in the independent local review. [Exact rational inequalities](one_axis_constants.py) · [Group-progression obstruction](REPORT.md#three-preliminary-exclusions-and-previous-checks) · [Independent check of the preliminary exclusions](../../reviews/squares-effective/REVIEW.md#1-what-the-sieve-proves-task-1)


## 2. Step classes, relation coefficients and the opposite lattice

**Refereed coefficient inequality.** Let \(n_T=\operatorname{sf}(T)>0\) for \(T=D,S\), and put \(b_n=4n(6/\gcd(6,n))^2\), \(\kappa(n)=\sqrt{(b_n+1)^2+b_n^2}\), and \(f(n)=\tfrac12\log\kappa(n)\). For either axis lattice the positive canonical minimum is at least \(\max(K_T,f(n_T))\). The \(K_T\) bound uses formal-group closure at the primes of common depth. The \(f\) bound uses the earlier height floor for half-points and multiplication by four. In rank two the primitive integer row \(c\) is unique up to sign, since the group of rational doubles is torsion-free. Put \(H_D=\max_i h_i\). Comparing the area of each pair of marks with the lattice covolume gives
\[
  \|c\|_\infty\le\frac{(2/\sqrt3)H_D}{\max(K_D,f(n_D))}
       <\frac{5.16\,K_S}{\max(K_D,f(n_D))}.
 \tag{6}
\]
The strict cap \(H_D<L+\frac12\log2\) also gives the strict coefficient bound with that latter numerator. The numerical constant in the second comparison is above \((2/\sqrt3)(37/36)/(23/100)\). In particular there is a bound in terms of \(K_S/K_D\) or \(K_S/f(n_D)\). Favourable lower bounds on the **own** denominator in (6) give an absolute menu. [Hermite, minima and upper height review](../../reviews/squares-gram/REVIEW.md#4-claim-4-rank-statements-and-programme-b)

**Step classes and support, written consequences of the prior bounds.** For \(T=D,S\), \(\operatorname{sf}(F_T)=n_T\) because the removed contents are squares. All primes \(2,3\) divide both steps and the middles are units there. Thus \(24\mid F_T\), and parity of exponents gives \(F_T\ge b_{n_T}\) and \(K_T\ge \frac12\log b_{n_T}\). Also \(K_T\le\tfrac12\log T<L\). On the deficient axis the earlier independence cutoff gives \(2e^2>\kappa(n_D)^7\), in particular \(n_D\ll e^{2/7}\). These are upper and lower bounds on different combinations of the scales. In particular high \(K_S\) may come from the square part of \(F_S\).

Let \(S_D=\prod_{p\mid D}p^{v_p(S)}\) and \(\rho=\log(2e^2)/\log\kappa(n_D)>7\). The earlier shared-prime estimate gives \(S_D<9\rho^4/4\): the alternative zero-sum estimate \(128\rho^2/(3\sqrt3)\) is smaller in this range. At a shared prime all the \(N_j\) are units by primitivity, so the part of \(F_S\) supported on \(D\) is exactly \(S_D\). Therefore the part of \(F_S\) coprime to \(D\) satisfies
\[
 F_S^{\perp}=\frac{F_S}{S_D}>\frac{4e^{23/50}}{9\rho^4},
 \qquad
 \gcd(n_D,n_S)\mid S_D .
 \tag{7}
\]
Thus a positive power of the center root must be carried by the transverse common denominator at primes away from \(D\), up to a polylogarithmic factor. If \(F_S^\perp=n^\perp u^2\) and \(n^\perp<e^\alpha\), then \(u>\frac{2}{3\rho^2}e^{23/100-\alpha/2}\). The dependence on split prime support is arithmetic, from the prior relation, and does not use a rank-three hypothesis. [Earlier cutoff and shared-prime bounds](../../reviews/prior-squares/REVIEW.md#44-support-denominators-and-descent-caps)

**Opposite rank three, written here.** If the \(S\)-axis has rank three, its marked covolume is at least \((\max(K_S,f(n_S))/\gamma_3)^{3/2}\), with \(\gamma_3=2^{1/3}\). Hadamard gives the upper bound \((L+\frac12\log2)^{3/2}\). These bounds are compatible. In the shallow \(D\) regime there is a stronger direct check: if \(K_D\le L/20\), then \(G_S\succeq (L/10) I\). Indeed interchange axes in (1)–(3), use the normalized cap \(H_0=37/36\), lower bound \(7/30\) on every \(S\)-axis diagonal, trace at least two, and off-diagonal cap \(4/25\). Apply the reciprocal test to the diagonal triple \((7/30,2-7/30-H_0,H_0)\) after subtracting \(1/10\) from each entry. Its exact upper value is \(628458/703901<1\). This gives a positive definite opposite lattice throughout that shallow regime, compatible with the assumed rank pattern. With distinct principal classes the six-mark joint Gaussian rank is five, beyond the range \(6-s_0=4\), \(s_0=2\). Equal classes require the merged rank instead. With four distinct classes the two diagonal marks contribute separate directions and the eight-mark joint rank is seven, beyond \(8-s_0=6\). Coincident diagonal classes can change that rank and introduce mixed relations. The depth estimate supplies no such mixed relation. [Six-mark index review](../../reviews/squares-index/REVIEW.md#7-safe-statement) · [Eight-mark calculation](../exceptional/REPORT.md#1-six-and-eight-marks) · [Exact spectral check](one_axis_constants.py)

**Unbounded norms in a relaxed model, written here.** Consider only the leading Gram, content and height constraints, with \(\log D/L=\log S/L=9/5\), \(K_D/L=0\) and \(K_S/L=4/5\). For any large integer \(q\) let \(c_q=(q,q+1,q+2)^T\). Take
\[
 G_D/L=\frac{21}{20}\left(I-\frac{c_qc_q^T}{c_q^Tc_q}\right).
\]
Its normalized trace is \(21/10\), the diagonals approach \(7/10\), and its off-diagonals approach \(-7/20\). Choose normalized content logarithms \(\log g_i/L=2(1-(G_D)_{ii}/L)\) summing to \(9/5\), consistent with the leading diagonal and trace formulas. On the other axis, equal content logarithms \(1/15\) give diagonals \(29/30\). The leading real term in \(2G/L\) is \(-1/10\) on both axes because the transverse step exponent is \(9/5\). Use \(G_S/L\) with off-diagonals \(-1/20\), which is positive definite with zero leading finite mass. For \(G_D\), mass \(13/20\) in the all-aligned sign pattern and \(1/20\) in each of the other three gives unsigned mass \(4/5\) and equal signed entries \(-3/5\) in \(2G_D/L\). Their small perturbations give the displayed \(G_D\) exactly in the relaxed model: the three differences of off-diagonal entries and the total mass are independent linear coordinates on the four sign weights, which are all strictly positive at the limit. The class floors can stay sublinear. In fact the minimum of the lattice generated by the projected coordinate vectors is at least \((21/20)L/\|c_q\|_2^2\) by the integer cross product, allowing \(q\asymp L^{1/4}\) with a positive lower bound growing faster than \(\log L\). Hence neither a uniform lower bound for \(K_D/L\) nor a uniform coefficient bound follows from these leading constraints. This model leaves the exact square equations and local divisibility tests as additional arithmetic conditions.

## 3. Thinness on the rational root surface

**Written here, explicit specialization covers.** This makes the division prime and the covering degrees explicit in the general specialization argument. Work on the central-root chart \(U\) of the physical root surface with \(d=D/m\), \(s=S/m\) and \(z_{ij}^2=1+i s+j d\), \(z_{00}=1\). Remove the zero-step and zero-cell loci. On the moving curve \(\mathscr E_d:y^2=x^3-d^2x\) the sections are \(P_i=(1+i s,\prod_j z_{ij})\), the original marks rescaled by the center root. Given \(a\in(\mathbf Z/3)^3\setminus\{0\}\), choose lifts in \(\{0,\pm1\}^3\) and define
\[
 Y_a=\{(u,R):[3]R=\textstyle\sum_i[a_i]P_i(u)\}\longrightarrow U .
 \tag{8}
\]
This is finite étale of degree nine. A primitive rank-two relation \(c\) gives a rational lift to \(Y_{c\bmod3}\), since \(\sum[a_i]P_i=[3]\sum[(a_i-c_i)/3]P_i\). Opposite rows give the same image via negating \(R\). Modulo three the physical marks all reduce to nonidentity points on the smooth additive cusp, because \(3\mid D,S\) and the nine roots are units. Consequently \(c\bmod3\) cannot be supported on one coordinate. The thirteen projective directions of \(\mathbf F_3^3\) therefore reduce to ten.

Here is geometric irreducibility for every nonzero \(a\). Over \(\overline{\mathbf Q}\) the root field has degree \(2^8\) over the value plane: each of the eight distinct cell lines picks out exactly one of the normalized square roots. The step \(d\) has odd order on its zero line and all the cell ratios are units there generically. Thus adjoining \(\sqrt d\) doubles the degree. Denote the resulting field by \(F\). Write \(r=1/d,\ t=s/d\), and regard \(F\) as finite over \(k(r)\) with \(k=\overline{\mathbf Q}(t)\). Trivialize the twist using \(\sqrt d\). The normalized \(i\)-th mark has \(X_i=r+it\), so its coordinate field \(k(P_i)\) is a copy of the function field of \(Y^2=X^3-X\) and has index \(2^8\) in \(F\). The extension obtained by dividing the generic point of that curve by 3 is Galois of degree nine, since the 3-torsion is constant over \(k\). Its degree is coprime to \([F:k(P_i)]\), so the division fiber of \(P_i\) over \(F\) still has full Galois group \(E[3]\).

For \(B\in E(F)\), the Galois cocycle on a third of \(B\) is a homomorphism \(\chi_B:\operatorname{Gal}(\overline F/F)\to E[3]\) because \(E[3]\subset E(F)\). It is additive in \(B\). For any \(a_i\ne0\), flipping a cell-root sign in row \(i\) fixes \(d,\sqrt d\) and the other marks. This gives an automorphism \(\sigma\) of \(F\) fixing the constants. The images of \(\chi_{A_a}\) and \(\chi_{\sigma A_a}\) coincide, from conjugation and the fixed torsion. Their difference is the cocycle of \([2a_i]P_i\), with full image \(E[3]\). Therefore \(\chi_{A_a}\) itself has full image. The cover in (8) is geometrically irreducible even after the indicated quadratic twist trivialization, which proves thinness on \(U\) in the sense of Serre. The set with rank three on the other axis inherits this thinness. [General division-cover construction](../../general/theorem/INSTANCES.md#3-magic-squares-of-squares) · [Root surface and mark dictionary](../REPORT.md#1-marks-and-their-ambient-surface)


## 4. Projected local sieve

**Exact computation.** Write \(q=(\min(|c_-|,|c_+|),|c_0|,\max(|c_-|,|c_+|))\). At each prime \(p\le947\) retain \(q\) if at least one normalized board residue \((m,d,s)\) satisfies \(\operatorname{Allowed}_p(m,d,s,q)\). The negated-ordinate convention and preliminary exclusions are those of Part 2. In particular signs can change independently between places in this test. The opposite axis contributes its square cells to the admissible family list and may have any marked rank. Take the single-axis projection at each place before intersecting the conditions over all primes. The local predicates have the separate independent soundness review cited below. [Certificate definitions](PART2.md#3-first-place-sieve-certificate-and-independent-replay) · [Local-sieve review](../../reviews/squares-effective/REVIEW.md)

**Written shortcut.** The preliminary sum condition forces even coefficient sum. At \(p\equiv1\bmod4\) use the chart \((0,1,0)\), and at \(p\equiv7\bmod8\) use \((1,1,0)\). Here the three reduced abscissae are respectively zero and one on the good model \(E_1\). They give three copies of the same two-torsion point. All nine cells are squares in these charts, including zero residues. Therefore every preliminary profile passes those places. Aside from \(2,3\), only \(p\equiv3\bmod8\) can remove a profile from this projection.

The new depth conclusion restricts the product \(F_S\). It does not impose a lower valuation at a prescribed prime of the sieve. For example, take any \(p\ge5\) with \(2\) a square over \(\mathbf F_p\), and work near \(m=1\), \(D=1-p^{2a}\) for \(a\ge1\). Taking \(v_p(S)>2a\) makes all nine entries \(p\)-adic squares: the column with center \(p^{2a}\) has square unit part, and the other columns have nonzero square residues 1 and 2. The common depth on \(S\) at this prime is \((v_p(S)-2a)\log p/2\), arbitrarily large, while its mod-\(p\) chart remains \((1,1,0)\). This verifies compatibility with the residue predicate and arbitrarily high depth at that place. An exact \(p\)-adic lift of a prescribed group relation would be a stronger requirement. The computation below gives an over-cover at all depths.

| Max norm | Primitive profiles | Survivors | Fraction of primitive profiles |
| ---: | ---: | ---: | ---: |
| 8 | 308 | 27 | 8.77% |
| 10 | 549 | 50 | 9.11% |
| 12 | 908 | 83 | 9.14% |
| 16 | 2,037 | 197 | 9.67% |
| 23 | 5,903 | 614 | 10.40% |
| 40 | 28,658 | 3,078 | 10.74% |
| 56 | 77,219 | 8,626 | 11.17% |
| 74 | 176,213 | 20,349 | 11.55% |

The bound-74 survivors constitute 35.18% of the 57,843 profiles passing the preliminary tests. The last removals are two profiles at \(p=523\) after testing 1,345 families. The smallest survivors are \((1,3,2)\) at norm three, \((1,3,4),(3,1,4)\) at norm four, and \((0,5,1),(1,4,5),(2,3,5),(2,5,3)\) at norm five. The same owner's earlier cross-place character arguments exclude the three surviving rows of norms three and four, by their magnitude shapes \((1,2,3)\) and \((1,3,4)\). With those prior written exclusions, 20,346 profiles remain up to 74, and any rank-two axis must have norm at least five. The fraction in the table measures this finite enumeration, independent of the existence or distribution of boards. [Earlier cross-place restrictions](../../reviews/prior-squares/REVIEW.md#42-minima-and-the-coefficient-lattice)

The compressed CSV lists all normalized rows, with an empty prime field for survivors. For a rejected row it records the first prime and the full chart count, or its named preliminary obstruction with count zero. The replay script evaluates every prime up to the supplied cutoff using either existing arithmetic evaluator. The outputs were byte-identical with elapsed times 181.672 and 225.073 seconds. Local witnesses for these profiles at primes beyond 947 remain outside this computation. [Compressed CSV](single-axis-74.csv.gz) · [Replay script](single_axis.py)

~~~sh
nice -n 19 python3 -B squares/effective/single_axis.py --output squares/effective/single-axis-74.csv.gz
nice -n 19 python3 -B squares/effective/single_axis.py --engine sieve
~~~

## 5. Counting and the remaining curve problem

**Written counting deduction.** The prior bound for all boards with at least one rank-two axis and center root at most \(E\) is \(o(E^{2/7})\). The prior all-height bound for boards having one axis class at most \(Y\) is \(o(Y)\). They provide a smaller tail for a large relation on the specified axis. If \(\|c\|_\infty\ge B+1\), the strict height cap and (6) imply
\[
  \max(K_D,\tfrac12\log n_D)<\frac{2}{\sqrt3(B+1)}
                                 (L+\tfrac12\log 2).
\]
Thus, for each fixed \(B\), this tail up to \(E\) numbers \(o(E^{\,4/(\sqrt3(B+1))})\), using the prior class count at a constant multiple of that power of \(E\). For \(B=74\) its exponent is \(4/(75\sqrt3)<0.0308\). The bound-74 complement lies on the finite relation menu of §4. The shallow \(D\) tail also has \(\max_i\sqrt{g_i}\ge(D/F_D)^{1/6}\), so reducing the coefficient tail requires controlling genuinely large line contents.

When \(n_D=n_S=n\), (7) gives \(n(\log(4n))^4\ll(\log E)^4\). It follows that \(n\ll(\log E/\log\log E)^4\): split at \(n=(\log E)^2\) and use \(\log n\ge2\log\log E\) above the split. The same prior small-class count therefore gives \(o((\log E/\log\log E)^4)\) boards at coincident principal classes up to \(E\). This estimate uses the presence of the deficient \(D\)-axis and does not assume the joint rank is five. [Earlier all-height class and rank-two counts](../../reviews/prior-squares/REVIEW.md#2-established-work-by-topic) · [General theorem and the counted exceptions](../../general/theorem/INSTANCES.md#3-magic-squares-of-squares)

**Fixed menu and Faltings.** For a nonzero row \(c\), the locus of \(\sum[c_i]P_i=O\) on \(U\) is proper: the generic points are independent by changing one cell-root sign on each row, and their normalized abscissae are nonconstant. The zero section of the moving smooth elliptic curve is Cartier. Its pullback along \(\sum[c_i]P_i\) is therefore empty or a divisor on the root chart. A norm bound \(B\) places every primitive board on finitely many root curves. Apply Faltings to the smooth projective normalization over a number field of definition of each geometric component of genus at least two. This leaves only finitely many board points on those components, including the finitely many singular points. The normalization must be taken on the root surface. The auxiliary fixed elliptic curve carries twisted marks over fields that can vary with the point. The sibling report gives exact results for small profiles and a degree-bound procedure for the remaining low-genus relation curves. [Faltings](https://doi.org/10.1007/BF01388432) · [Root components and genera](../exceptional/PART5.md#4-one-axis-profiles-and-the-rank-five-sector)

**Fixed counting exception, deduction from the published low-genus theorem.** Bruin–Thomas–Várilly-Alvarado prove that the projective nine-root surface has only finitely many geometric curves of genus zero or one. Take the union of such components on which the deficient-axis relation holds identically, allowing both orientations if desired. The union is independent of \(B\). For each desired exponent \(\epsilon>0\), choose \(B\) with \(4/(\sqrt3(B+1))<\epsilon\). Off the fixed union the norm-\(\le B\) locus contributes only finitely many points by Faltings and the tail contributes \(O_\epsilon(E^\epsilon)\). One can absorb the genus-one components into this count: after passing to a field of definition and choosing a base point, Mordell–Weil lattice counting in an ample height bounds their points by a power of \(\log E\). Thus the subpower estimate holds outside a fixed finite set of rational relation **curves**. Their admissible rational points remain the obstruction to an unconditional subpower estimate for the whole sector. This is the one-axis specialization of the general fixed-union argument. [Bruin–Thomas–Várilly-Alvarado, Theorem 1.5](https://arxiv.org/abs/1912.08908) · [General square count outside a fixed union](../../general/theorem/INSTANCES.md#4-can-one-use-the-same-finite-union-for-every-exponent) · [Effective low-genus census procedure](../exceptional/PART5.md#2-degree-bound-for-low-genus-curves-with-a-mark-relation)

**Dead end and next test.** The rank-three opposite lattice has positive covolume even when \(K_D/L\) and \((\log n_D)/L\) go to zero. Opposite depth controls the pairings on the deficient axis, while its coefficient denominator still comes from minima on that same axis. The leading signed Gram model realizes arbitrarily large primitive words under these inequalities, and the finite one-axis sieve leaves thousands of local profiles. The prior divisibility \(S\mid B_D(2P_0)B_D([j]P_0)\), where \(B_D(P)\) is the square root of the reduced physical abscissa denominator and \(j\ll\rho^4\), covers the part of \(F_S\) in (7) but allows \(j\) to grow. The next arithmetic test is to compare the large quotient \(F_S^\perp\) from (7) with the exact orders and primitive denominator divisors of those multiples, together with the large row content in the small-\(K_D\) tail. On the finite-menu side, the low-genus census identifies exactly the rational components that still need a separate arithmetic exclusion. [Prior denominator and order bounds](../../reviews/prior-squares/REVIEW.md#44-support-denominators-and-descent-caps) · [Heard, Remark 5.4](https://github.com/rheard/magic-squares-rank-one/blob/main/paper/rank1-exclusion.pdf)

### Reproducing the scalar inequalities

[one_axis_constants.py](one_axis_constants.py) checks (5) with exact rational arithmetic, the shifted test for \(G_S\), and all three two-axis bootstrap steps.

~~~sh
nice -n 19 python3 -B squares/effective/one_axis_constants.py
~~~

