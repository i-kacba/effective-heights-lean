# Rounding orbits and quartic contacts, Part 4

**Result.** With the original height certificates, a sieve to 73 would exclude all 393 boundary orbits. A sharper use of the same rounding boxes reduces that target to **25**. The referee found 65 orbits, including the three coordinate pairs, with an elementary bound \(\log e\le10.65\). The original sections supply height control beyond this elementary argument on the other 328. The resulting bounds also put **26** of the other 72 orbits within the existing norm-40 certificate, or **38** within the reported norm-56 runs. Boundary sections now give height bounds for 455 orbits with the original quotients and for nine more with a larger rounding radius. Of these 464 orbits, 399 gain height control beyond the elementary argument. The final orbit \((222,222)\) has unbounded-height algebraic points on the known quartic \(J_0\). None of these quartic points gives a primitive rational board. The status of the quartic search is given below. [Independent referee](../../reviews/squares-exceptional/REVIEW-PART3.md#4-4-boundary-sections-on-393-of-465-orbits)

## 1. Sieve targets and the meaning of coverage

**Refereed inputs.** Write \(L=\log e\) for the center root of a primitive board. For each rank-two axis the marks are rational doubles, span a torsion-free group, and have a primitive relation \(c\) unique up to sign. The Gram referee proves the height floor \(4L_{\rm old}(n)\) on that group and the rank-two lattice inequality
\[
\|c\|_\infty<\frac{2}{\sqrt3}\frac{L+\tfrac12\log2}{4L_{\rm old}(n)},
\qquad
4L_{\rm old}(n)=\tfrac14\log\big((b_n+1)^2+b_n^2\big),
\quad b_n=4n(6/\gcd(6,n))^2 .
\]
The referee's use of Heard's small-class rank computation gives \(4L_{\rm old}(n)>3.3304\) for a rank-two axis. I also computed PARI's descent upper bounds for the 15 squarefree classes with \(b_n<552\), and each is at most one. For \(b_n\ge552\), the displayed logarithm gives \(4L_{\rm old}(n)\ge\tfrac14\log(610513)>3.3304\). Hence \(\|c\|_\infty<0.347(L+0.347)\). The uniform specialization uses this finite rank computation in addition to the refereed inequalities. The norm-40 sieve has an exact certificate. The norm-56 exclusions come from the reported exact runs, with no separate published certificate at 56. Both apply at coincident classes and on anomalous points. [Gram referee, §6(d) and S11–S15](../../reviews/squares-gram/REVIEW.md) · [Finite class upper bounds](small_class_upper.out) · [Norm-40 certificate](../effective/REPORT.md#certificate-outcome) · [Extended exact runs](../effective/PART2.md#4-larger-finite-bounds-and-the-density-question)

**Definition and proof of coverage.** For each axis take \(4c/\|c\|_2\), round to a nearest integer in each slot, and take coordinatewise absolute values. Identify a row with its endpoint reversal, and a pair with its axis exchange. An orbit covers a board if its two rounded rows arise this way. Either choice at a tie gives a valid selector. Independent sign changes on the marks are deck transformations and account for the signs removed from the rows. A nonnegative row \(a\) is reachable as a direction precisely when its box
\[
\max(0,2a_i-1)\le v_i\le 2a_i+1
\]
meets the sphere \(\sum v_i^2=64\). Equality with the extreme squared norms of these boxes never occurs, by reduction modulo eight. Thus each eligible box meets the sphere in a relative open set, and primitive integral directions are dense there. This is a geometric statement about directions. A board also has to realize its two given directions as relations on its marks. The counts are 30 absolute reversal row types and 465 unordered pairs. Taking the primitive rows of any board of marked ranks \((2,2)\) assigns it to at least one of the 465, independently of its height or classes. [Original count and symmetry](PART2.md#1-a-smooth-cover-and-the-quotient-menus)

**Theorem, proved here from the stated inputs.** Suppose a certificate excludes primitive boards of axis ranks \((2,2)\) whose two primitive relations have max norms at most \(N\). For any orbit with an upper bound \(H\) on \(L\), that certificate excludes the orbit whenever
\[
 N\ \ge\ B(H)=\left\lceil 0.347(H+0.347)\right\rceil-1 .
\]
The strict inequality in the coefficient lemma accounts for the ceiling minus one. For the 393 original boundary certificates, take \(H\) from Part 3, with the direct bounds on the three coordinate pairs. The exact counts are as follows. The count at \(B=0\) denotes the three coordinate exclusions, which need no sieve. The full height factors and \(B\) for each orbit are in the CSV.

| Bounds used on the original 393 | \(B\le40\) | \(B\le56\) | Maximum \(B\) |
|---|---:|---:|---:|
| Part 3, with direct coordinate bounds | 225 | 346 | 73 |
| Weighted construction below, taking the better bound | 393 | 393 | 25 |

For the Part 3 line in the table, the exact distribution \((B,\#)\) is
\[
\begin{gathered}
(0,3),(13,6),(15,6),(18,4),(19,6),(20,6),(21,4),(22,13),
(24,6),(25,6),(26,17),(28,6),(29,15),(31,15),(32,21),\\
(33,10),(34,7),(35,10),(36,15),(37,15),(38,16),(39,3),(40,15),
(42,21),(44,10),(45,4),(46,10),(47,15),(48,6),(49,12),\\
(50,4),(51,10),(52,13),(53,10),(54,6),(57,6),(58,6),(60,6),
(61,6),(62,13),(63,4),(73,6).
\end{gathered}
\]
The weighted line gives
\[
\begin{gathered}
(0,3),(3,12),(4,23),(5,54),(6,50),(7,46),(8,30),(9,58),(10,26),
(11,9),(12,12),(13,14),(14,6),(16,6),(17,2),\\
(18,3),(19,12),(21,6),(22,6),(24,9),(25,6).
\end{gathered}
\]
All six weighted \(B=25\) pairs use two row types from \(\{123,132,213\}\), with \(H=(2887/27)\log2\). The arithmetic uses rational upper and lower bounds on \(\log2\) giving the same integer \(B\). The conditional theorem for all 393 is therefore already within the norm-40 certificate. The sibling's independent coupled Gram argument now has a refereed global bound of 23 for every \((2,2)\) board, including all 465 orbits. The independent local-sieve audit verifies the norm-40 theorem. The two refereed inputs exclude the sector without the orbit bound. [Local-sieve audit](../../reviews/squares-effective/REVIEW.md) [Exact targets](orbit_sieve_targets.csv) · [Target script](orbit_sieve_targets.py) · [Weighted certificates](weighted_boundary.out) · [Separate global referee report](../../reviews/squares-22/REVIEW.md)

## 2. Axis weights and obstruction tests

**Proved here.** Put \(H_R=\sum_i\hat h(P_i)\), \(H_C=\sum_j\hat h(Q_j)\), and let \(h_\Phi\) be the sum of the heights of the two rounded combinations. Even without a rank assumption, the rank-free inequality \(h_\Phi\le3(H_R+H_C)/4\) defines a bounded-height set on the admissible chart of each of the original 393 orbits. In fact the effective section from Part 3 gives \(h_\Phi-H_R-H_C\ge-O_\Phi(1)\) off its boundary divisor. This is the lower bound for the Weil height of an effective divisor away from its support. The pair of row pencils recovers the plane, so its plane height is bounded too. In the three coordinate orbits a direct comparison gives the small numerical bounds without using the section. In every original orbit the explicit place estimate of Part 3 gives its recorded numerical bound for primitive board inputs even when only the rank-free inequality is imposed. Thus no original orbit contains an unbounded sequence of selected points. The rank assumption enters the assignment of a board to a selector.

An actual relation direction gives a stronger test, independent for the two axes. Let \(u=c/\|c\|_2\) on one axis, after changing signs to make its entries nonnegative. A rounded row \(a\) has projected squared error \(\|a\|_2^2-(a\cdot u)^2\), since the coefficient of \(u\) contributes zero height. Positive semidefiniteness of the Gram matrix then gives \(\hat h(a\cdot P)\le\epsilon_a H_R\), where \(\epsilon_a\) is any upper bound on this error over the rounding box. To bound it, minimize \(a\cdot v\) in the box with \(\|v\|_2=8\). At an extremum the free coordinates are either proportional to the corresponding \(a_i\), or all their \(a_i\) vanish and the objective is constant on that face. This follows by the multiplier equation on the free-coordinate sphere. The endpoints and zero-dimensional intersections are included. Enumerate the faces, bound the square roots from below by rational numbers, and round each resulting upper error up to a hundredth. [Exact per-row error and orbit output](weighted_boundary.out)

Take rational \(\ell_R>\epsilon_a\) and \(\ell_C>\epsilon_b\). For \(L_\Phi-\ell_R M_R-\ell_C M_C\), use the same divisor construction as in Part 3 with
\[
A_i=a_i^2-\ell_R,\qquad B_j=b_j^2-\ell_C .
\]
Here \(M_R,M_C\) are the sums of origin divisors on the corresponding axes. Clear denominators in the two axis coefficients \(x,y\) and the nine cell coefficients \(n_{ij}\), with \(x\ge c(b)\), \(y\ge c(a)\) as before. The same place comparison, with \(p=\sum n_{ij}\), now gives
\[
\begin{aligned}
2(h_\Phi-\ell_RH_R-\ell_CH_C)&\ge-C\log2,\\
C&=2p+\tfrac53\left(\sum_i(-A_i)^++\sum_j(-B_j)^+\right)
     +\tfrac{13}3(c(a)+c(b)),\\
L&\le\left(1+\frac{C}{2\min(\ell_R-\epsilon_a,\ell_C-\epsilon_b)}\right)\log2 .
\end{aligned}
\]
Indeed the only changed error is the loss from a negative diagonal weight. Its contribution is at most \(\log2\) from the real proximity and \(2\log2/3\) from the canonical comparison, multiplied by that weight's magnitude. The formulas give both a section in a positive multiple of the rational height difference divisor and a height comparison with explicit constants.

**Exact computation.** Set \((\ell_R,\ell_C)=(\epsilon_a,\epsilon_b)+(\delta,\delta)\) with \(\delta\) ranging through positive hundredths in the script. For each choice, let \(T=\sum A_i+\sum B_j\) and \(f_A(x)=x+\sum_i(A_i-x)^+\). At fixed \(x\) the largest admissible \(y\) is \(T-f_A(x)\). The remaining constraints reduce to an interval in \(x\) by writing each \(f\) as a maximum of four affine functions, using the largest sums of \(0,1,2,3\) center loads. Choose the largest feasible \(x\), which minimizes \(p\). This verifies 62 new orbits, with per-orbit witnesses, and sharpens the original 393 targets. Of the 62 new orbits, 26 have \(B\le40\), 38 have \(B\le56\), and 48 have \(B\le73\). With the old 393 that gives 419, 431, and 441 respectively. The 62 bounds vary widely and their largest sieve target is 1720. [Weighted script](weighted_boundary.py) · [Per-orbit boundary witnesses and targets](weighted_boundary.out)

**Geometric obstruction for the original divisor.** Choose the lift of \(J_0\) on which the three signed marks of each axis sum to zero. Each coordinate map on its normalization has degree eight: \(J_0\) avoids all six pencil centers, it has plane degree four, and the lift has degree four over the plane curve. In either axis its degree pairing has diagonal eight and off-diagonal \(-4\), by the relation and the equal degrees. For \(a,b\) nonnegative after choosing the signs of the lift,
\[
(L_\Phi-M)\cdot C
=8\big(\|a\|_2^2+\|b\|_2^2-c(a)-c(b)-6\big).
\]
There are 50 negative cases among the old 72. Every effective representative of any positive multiple in those cases contains that lift, so increasing the multiple cannot produce a boundary-only section for the original divisor. In the other 22, the old construction fails on the pencil-center load constraints even though its combined budget can pay the two axes. This particular test fails even with rational loads. The interval calculation above has integral right sides with slopes in \(\{0,\pm1,\pm2,\pm3\}\), so denominator six suffices whenever it has a rational solution. Testing that scale gives no solution at weights \(1,1\) for any of the 72. The exact list and intersection numbers are in the orbit output. Merely extracting nonnegative multiples of signed unit-sum origin divisors supported over \(J_0\) also fails to fix a negative budget. Each such extraction costs three units of plane degree for at most three units of reduction in the axis loads, by the triangle inequality for the three same-axis coefficients. Allowing individual components of the quartic preimage could give a different construction. [Quartic lift and degree](../../reviews/squares-exceptional/REVIEW.md#3-section-3-the-exact-computations) · [Intersection ledger](weighted_boundary.out)

## 3. Nine larger-radius selectors and the one unbounded orbit

**Exact remaining types after the weighted search.** The ten failures are
\[
\begin{gathered}
(222,222),(222,223),(222,232),(223,223),(223,232),\\
(223,233),(223,323),(232,232),(232,233),(232,323).
\end{gathered}
\]

**Proved here.** Keep the original orbit definition and reround the actual relation directions in the latter nine cases at radius 100. Every entry of either nonnegative unit direction \(\alpha\) is at least \(3/8\), and at most \(\sqrt{23/32}<0.85\). The sum of its entries is at least \(2(3/8)+\sqrt{23/32}>1.59\), since the minimum occurs with two entries at their lower bounds. A radius-100 row \(a'\) therefore has entries at most 85 and
\[
c(a')\ge 100^2 c(\alpha)-100\sum_i\alpha_i-3/8>7225 .
\]
The same holds for \(b'\). At least one of the two original rows has a coefficient 3. On that axis some \(\alpha_i\ge5/8\) and some \(\alpha_j<9/16\) by the unit norm. Their rounded difference is at least six. For any three real numbers with range at least six, one half the sum of the three squared pairwise differences is at least 27. Thus
\[
\|a'\|_2^2+\|b'\|_2^2-c(a')-c(b')\ge27 .
\]
Use weights \(\ell_R=\ell_C=9/2\), \(x=c(b')\), \(y=c(a')\), and allocate the remaining cell budget to any one cell. Both axes already cover every pencil-center load. The squared rounding errors are at most \(3/4\). The new rows have norms less than 101, so \(C\le(13/3)(\|a'\|_2^2+\|b'\|_2^2)<88409\). The height comparison gives \(\log e\le11789\log 2\). This establishes a finite bound in the nine orbits, with a much larger sieve target.

**Proved here.** The orbit \((222,222)\) really can be assigned at arbitrarily large height over the algebraic closure, even to real points with positive distinct cells. Vary rational \(t\) of unbounded height in a small interval around 3 on the positive branch of \(J_0\). The row pencil abscissae recover the parameter and have unbounded height. The column pencil abscissae recover it as well. Choose the real lift with the two unit-sum relations. Each axis is generically of rank two as a collection of maps, by the degree pairing above. The projection to any independent two marks on one axis is a transverse curve in \(E^2\). Its points of rank at most one have bounded height by the bounded height theorem for transverse curves. Two marks on either axis recover the plane, so along a subsequence of unbounded height both specialized axis ranks are exactly two. Each primitive row is then, up to signs, \((1,1,1)\), which rounds to \((2,2,2)\). The congruence \(J_0(m,a,b)\equiv3\bmod144\) excludes primitive rational boards on these lifts directly in the plane. The earlier public collinear-triples result already rules out the signed unit profile on either axis. [MagicNumbers, “Collinear triples”](https://labs.ofertiber.com/magic-square/research.html?doc=research%2Fthree-prime-20260909%2Fgroup-law%2FPROOF.md) The example supplies a concrete obstruction to a field-independent height comparison for the entire rounding orbit. The arithmetic argument in this paragraph covers its points on the exhibited quartic. [Prior \(J_0\) arithmetic](PART3.md#3-known-quartics-arithmetic-and-the-height-theorem) · [Habegger](https://user.math.uzh.ch/habegger/abvar.pdf)

In particular there is now a height bound for every true rounding assignment outside the one last orbit, independently of the classification of other anomalous curves. A bound for the last orbit on primitive boards would need arithmetic information, or a section with extra support and an effective estimate there. Showing merely that its known quartic lift has no primitive board does not produce such a section or a bound on the complement.

## 4. Quartic contact reduction

**Proved here.** In the subspace even in each coordinate, write
\[
F=A r^4+B r^2t^2+C r^2z^2+D t^4+E t^2z^2+G z^4 .
\]
The block argument in Part 3 gives nine possible equal-square-class patterns up to the plane group. Every pattern forbids odd intersections outside the arrangement points on at least one line of each of the types \(r=\pm t\pm z,\ r=\pm t,\ r=\pm z\). Evenness lets us use \(r=t+z,\ r=t,\ r=z\). In the pure row/column partition the line \(r=0\) is also forbidden. Every other pattern forbids both axes \(t=0,z=0\). Thus there are two necessary contact systems, called center and axes in the script.

On \(r=t+z\) the five arrangement parameters in \(t/z\) are \(-2,-1,-1/2,0,\infty\). The restriction must be a product of the linear forms at its odd contacts times the square of a binary form. There are 0, 2, or 4 odd contacts. The linear map from the six coefficients of \(F\) to this restriction has rank five. Normalizing the leading coefficient of the square factor leaves 28 parameter charts in each system. Each other restriction is an even binary quartic. As a quadratic in the squared variables it either has discriminant zero or its two distinct roots lie in the finite set of squared arrangement parameters, including zero and infinity. These conditions are exact necessary equations, even for an irreducible singular quartic, because parity off the arrangement is tested at a single branch or summed over branches. Each finite candidate is then tested with the full six-form Wronskian from Part 3.

**Exact computation and proof for the axes system.** All 28 axes-system charts finished. The isolated quartics passing the contact constraints were either reducible or had rank at least five by the Wronskian. The two positive-dimensional families in the log consist entirely of squares. In the first put \(u=u_0,v=u_1\), so its equation gives \(s=(u/2-v)^2\); the quartic is \((u r^2/2+(1-u/2)t^2+(v-u/2)z^2)^2\). The second family's ideal is \((u k,(s-1/4)k)\) with \(k=u^2-u-s+1/4\). Its zero set is \(k=0\), since \(u=0,s=1/4\) also gives \(k=0\). Its quartic is \((r^2/2-t^2/2+(u-1/2)z^2)^2\). Thus **no even quartic anomaly with a mixed square-class pattern meets the admissible locus**. The qualifications “even” and “mixed” are essential. [Axes log](even_quartics_axes.out)

**Additional pure-block reduction, proved here.** If the two blocks are the pure row and column triples and the plane degree is even, all nine cell-line restrictions are squares up to scalars. At a double crossing of two cell lines the XOR of their two masks cannot be constant on both blocks unless both contacts are even. At a pencil center the three cell-line parities must be equal to make one axis mask constant, and that common parity must be zero to make the other axis mask constant, regardless of the parity on the axis line. At each of the two triple intersections only the pattern with all three cell-line contacts odd is allowed besides the all-even pattern. Each corner cell line has just one such triple intersection. Its even degree forces even total contact there as well. This then gives even total contact on the middle cell line through both triples. These arguments apply branch by branch at a singularity and sum to the restriction multiplicities. Thus the even pure-block system keeps only the three all-square corner charts, and the other restrictions must be squares too.

**Complete even classification, proved here by exact computation and algebra.** All three pure-block charts finished. At a positive-dimensional family the script tests the two three-column Wronskians at \(t=3,5\). An anomalous plane has one relation in each pure block, hence both minors are divisible by \(F\). The specialized remainders provide necessary coefficient equations. Pseudo-division multiplies the equation by powers of the \(r^4\) coefficient \(A\), and the code multiplies the final remainder by \(A\) so a specialization with \(A=0\) stays in the search.

The only family left after the fibre constraints has the template in the pure log. Its printed ideal is
\[
\big((v^2-1)k,(u-v-1)k,(s-1/4)k\big),
\qquad k=(u-2v)^2-4s .
\]
On \(k=0\) the template is again \((u r^2/2+(1-u/2)t^2+(v-u/2)z^2)^2\). The other points are \(v=1,u=2,s=1/4\) and \(v=-1,u=0,s=1/4\). Substitution gives \(J_1/4\) and \(-J_0/4\), respectively. The other charts have only reducible quartics or Wronskian rank at least five. Together with the axes calculation, **the only even geometrically integral quartic projections of admissible anomalous curves are \(J_0,J_1\)**, of which only \(J_0\) meets the positive distinct-entry locus. An irreducible homogeneous quartic invariant under the independent plane sign changes is automatically even: an odd character in a variable would make it divisible by that variable. [Exact even-chart reduction](even_quartics.py) · [Pure-block log](even_quartics_pure.out) · [Known lifts](PART3.md#3-known-quartics-arithmetic-and-the-height-theorem)

**Remaining scope.** This closes the independently sign-invariant quartics. General quartics without that symmetry are unresolved. All five unrestricted coefficient runs, each with a four-minute budget and a 3.5 GiB address-space cap, timed out in the Wronskian entry stage before producing a complete minor. The all-square restriction on nine lines in the pure case applies without evenness and offers a smaller general system. Assign quadratic square roots on the four corner lines, enumerate their sign agreements at the six intersections, then impose the other five line restrictions. This retains full quartic coefficients while imposing contact before forming a Wronskian. [Unrestricted logs 0](quartic_retry_0.out), [1](quartic_retry_1.out), [2](quartic_retry_2.out), [3](quartic_retry_3.out), [4](quartic_retry_4.out) · [Residual-family certificate](even_quartic_certificate.py)

## Reproduction

Run the arithmetic scripts with Python 3 and the quartic scripts with a Sage/passagemath Python with the Singular binding.

~~~sh
nice -n 19 python3 -B orbit_sieve_targets.py
nice -n 19 python3 -B weighted_boundary.py --all
nice -n 19 gp -fq small_class_upper.gp
nice -n 19 "$SAGE_PYTHON" -B even_quartics.py axes
nice -n 19 "$SAGE_PYTHON" -B even_quartics.py center --pure --fibres
nice -n 19 "$SAGE_PYTHON" -B even_quartic_certificate.py
bash retry_quartics.sh "$SAGE_PYTHON" 240 0 1
~~~
