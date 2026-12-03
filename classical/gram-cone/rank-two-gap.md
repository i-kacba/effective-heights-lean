# An all-place rank-two estimate away from dependent preferred sums

**Evidence.** Written argument, independently refereed. [Part 1 referee, §3](../../reviews/gram-cone/REVIEW.md) The determinant method originates in the same owner's earlier attacks. The additions here are a single threshold for the entire grid, the extension across finite twist primes and the real place, and the explicit bound in the resulting sector. The proof uses the prior scalar Gram referee's safe intervals and the prior refereed uniform rational nontorsion height floor \(0.074\). It uses neither the same-axis Gram formula nor the problematic unrestricted lower bound for identity words.

On a distinct positive rational cube grid let \(h=\max_c\widehat h(P_c)\). Assume the nine rational marks span rank two modulo torsion. For a finite prime measure depths \(e=(1/6)(-v_p(t))^+\) in valuation units; multiply by \(\log p\) when summing. At infinity take \(e=(1/6)\log^+|t|\). Write \(s_v=\max_c e_v(c)-\min_c e_v(c)\). Set \(S=s_\infty+\sum_p s_p\log p\). At each place with nonconstant depths choose a largest gap \(\Delta_v\) between successive sorted values. Then \(s_v\le8\Delta_v\). A crossing transversal has exactly one mark above the gap; call that mark its pole and its other two marks its low pair. At infinity a gap at most \(\delta=\log(2+\sqrt8)/6\) may simply be discarded into the stated constant.

For a crossing transversal choose the deep sum \(P_a+[\zeta]P_b\) of the low pair, with the phase on an embedding at \(p\) fixed consistently for the whole grid. At infinity and at 2,3 use \(\zeta=1\). Call a place **exceptional** if no two crossing transversals have independent deep sums over \(\mathbf Q(\omega)\) modulo torsion; when the largest gap is tied use a cut admitting independence if available. Ignore constant places and the small real gap in this definition. Set \(B=\sum_{\rm exceptional}s_v\log p\), with weight one at infinity. This is a precisely specified arithmetic condition, not a claim that the exceptional points form a proper algebraic subvariety. It is sufficient for \(B=0\) that any two of the relevant sums from distinct transversals are independent.

Define
\[
 F(h)=8 {54\choose2}\log(27720(1+4000h^2))
       +16\sum_{p=2,3,5,7}{\log p\over p-1}+8\log3+
         16\{\log(12(1+2000000 h))+2\}+6.
\]
Then **\(h\le 2B+F(h)\)**. In particular **\(B=0\) implies \(h<600000\)**. This sector condition can be checked on a supplied square given its lattice and valuations. No positive distinct rational square is known to satisfy it. Above that height an explicit quantity \((h-F(h))/2\) must lie on exceptional places. The exceptional alternatives include places with exact proportionalities, and cannot be dropped. No lower bound is used for a word that is the identity.

### 1. A singular packet bounds the common depth

On any transversal let \(K_T\) sum its minima and let \(X_i\) sum its excesses above those minima. The packet matrices in the [table](patterns.md) have smallest eigenvalue at least \(-1\) per unit of excess. The diagonal error has absolute value at most \(0.5216\), and every off-diagonal error at most \(4.504/2\). The spectral norm of the error is at most \(5.0256\) by row sums. Every packet is singular in rank two, giving
\[
 \sum_v\min_{9}e_v\le K_T\le\sum_iX_i+5.0256\le S+\delta+5.0256 .
\]
Here and below local weights are understood. At finite places two depths tie for the minimum on every transversal. At infinity the second-minus-first defect is at most \(\delta\). The maximum cell height therefore satisfies \(h\le 2S+\delta+5.0256+0.36621<2S+6\). Only the safe inequalities are used, not an exact scalar maximum identity.

### 2. Depth of a preferred sum for every crossing

In a finite crossing the two coefficients opposite the low marks are units after primitive normalization, and the coefficient \(c\) opposite the pole has \(\gamma=v_p(c)>0\). Put \(V=v_p(D_T)\) for the primitive line discriminant and \(f_p=v_p(4)\). The pole depth is \(d=(V-f_p)/6>0\) and its excess over the minimum is at most \(\gamma/2\). The abscissa of the preferred sum has the invariant
\[
 t(S)=4N_\zeta^3/(c^6D_T),\qquad
 N_\zeta=(b^2+\zeta ab+\zeta^2a^2)^2-c^3(b+\zeta a).
\]
For \(p\ge5\) choose the local phase so \(b\equiv\zeta a\bmod p\). The first term is a unit. At 2 take \(\zeta=1\) and \(N_1\) is odd. At 3 take \(\zeta=1\) and \(v_3(N_1)=2\), since \(v_3(a^2+ab+b^2)=1\) and \(3\gamma\ge3\). Consequently
\[
 e_v(S)\ge d+2\Delta_v-\mathbf1_{p=3}.
\]
It does not matter whether the primitive sixth-power-free class is divisible by \(p\). The valuation proof only uses the invariant \(t\).

At the real place positive coefficients and a unique pole opposite \(c\) imply \(a\ge b>c>0\) after swapping the low pair. The pole excess over the minimum is at most \((\log(a/c))/2\). The ordinary chord numerator satisfies
\[
 (a^2+ab+b^2)^2-c^3(a+b)\ge a^4 .
\]
The ratio \(t(S)/t(P_c)=(N_1/(abc^2))^3\) is positive and the pole has positive depth, whence \(e_\infty(S)-e_\infty(P_c)\ge\log(a/c)\ge2\Delta_\infty\).

Every nontrivial finite cut has at least two crossing transversals. This follows by inspecting the admissible layer subsets in the [generator table](patterns.md). A real gap \(>\delta\) likewise cannot have a transversal with exactly two high marks, since that would put the second-minus-first defect above \(\delta\). The same inspection applies. For two independent preferred sums choose \(Q\) to be the shallower of their two poles (which may be the same cell). It has exact depth \(d_Q\ge\Delta_v\), and both sums have depth at least \(d_Q+2\Delta_v-\mathbf1_{p=3}\).

### 3. The determinant and finite places

Use any basis of the rank-two lattice generated by the rational marks modulo torsion. Its Euclidean covolume \(A\) in the height metric is at least \((\sqrt3/2)0.074>0.064\) by plane lattice reduction. The two basis lifts remain free over \(R=\mathbf Z[\omega]\) modulo torsion, by subtracting a rational relation from its conjugate. On real rational vectors the CM Hermitian height has real inner products equal to the canonical pairings (conjugation fixes the vectors). The Hermitian covolume in this basis is thus also \(A\). Let \(d_0\in R\) be the coordinate determinant of two independent preferred sums. Hadamard gives \(|d_0|\le4h/A\), since either sum has height at most \(4h\). Thus \(N(d_0)\le4000h^2\).

Let \(t_0=27720\), a multiple of all possible exponents in Mazur's rational torsion theorem (a smaller multiplier works for Mordell curves). Cramer's rule gives
\[
 [t_0N(d_0)]Q \in R S_1+R S_2 .
\]
Indeed the discrepancies from the chosen rational lifts are sums of CM images of rational torsion, killed by \(t_0\). Multiplication by \(\bar d_0\) gives the ordinary integer norm. One such positive integer \(n=t_0N(d_0)\) suffices for every pole \(Q\) and prime attached to this pair. There are at most \(\binom{54}{2}=1431\) pairs, counting three phase choices on each of 18 opposite pairs.

Pass locally to the fixed integral curve \(Y^2=X^3+1\) by adjoining a sixth root of \(16D\). At positive depth, the parameter \(z=-X/Y\) has valuation \(e_v\), with \(v(p)=1\). On the formal subgroup of depth \(>1/(p-1)\) the formal logarithm is isometric, so \(e_v([n]Q)=d_Q+v_p(n)\). Indeed its degree-\(j\) coefficient has valuation at least \(-v_p(j)\) by integration of an integral invariant differential, and \(v_p(j)\le(j-1)/(p-1)\). Addition and the CM unit actions preserve every positive-depth filtration subgroup. These facts apply in the finite extension, even at 2 and 3, since only the neighborhood of infinity of the integral Weierstrass equation is used. If the asserted lower bound on the depths of the sums is nonpositive the corresponding inequality for \(v_p(n)\) is automatic. Otherwise they lie in that subgroup or equal the identity; their independence excludes identities.

Hence \(2\Delta_p\le v_p(n)+\mathbf1_{p=3}\) whenever \(d_Q>1/(p-1)\). For \(p\ge11\) positive rational mark depths are at least \(1/6>1/(p-1)\). At \(p=2,3,5,7\) the complementary case has \(\Delta_p\le1/(p-1)\). Assign each nonexceptional prime to one pair. Summing \(s_p\le8\Delta_p\) gives
\[
 \sum_{p\ {\rm nonexc}} s_p\log p
 \le 4 {54\choose2}\log(27720(1+4000h^2))
    +8\sum_{p=2,3,5,7}\log(p)/(p-1)+4\log3.
\]
The sum uses \(\sum_p v_p(n)\log p=\log n\) for each fixed pair; no unbounded number of bad-prime constants enters.

### 4. The real place and the height scale

Here both sums are rational, so directly use integer determinants for
\([n]Q=[a]S_1+[b]S_2\), with \(n\ne0\) and \(|n|,|a|,|b|\le L=1+2000000h\), including the multiplier \(t_0\). This follows from the same area bound for two sums or a cell and a sum. On \(Y^2=X^3+\sigma\), \(\sigma=\pm1\), take the real elliptic logarithm modulo its real period \(\Omega\), with differential \(dX/(2Y)\). For \(e\ge2\) the abscissa is \(X=e^{2e}\) for cells and for the selected sums (the chord numerator is positive). The branch of smallest absolute logarithm \(u\) is given by the integral from \(X\) to infinity, and
\[
 \tfrac12\exp(-e)\le |u|\le2\exp(-e),\qquad\Omega\ge1 .
\]
For the period lower bound integrate both branches over \(X\ge2\), using \(\sqrt{X^3+\sigma}\le\sqrt2 X^{3/2}\).

If \(d_Q\le\log(12L)+2\) then \(\Delta_\infty\le\log(12L)+2\). Otherwise the three logs in the integer relation have total absolute value after multiplication at most \(6L e^{-d_Q}<1\), so the period multiple is zero. Consequently
\[
 \tfrac12 e^{-d_Q}\le |n u_Q|
 \le4L e^{-d_Q-2\Delta_\infty}.
\]
This gives the same bound on \(\Delta_\infty\). It also dominates \(\delta\) for a discarded small real gap. Combining the estimates proves the stated formula. At \(h=600000\) the right-hand function \(F\) is \(<518000\); for \(h\ge600000\) its derivative is at most \((16\cdot1431+16)/h<0.039\). For a coarse check of the first comparison the outward upper bounds \(46\) and \(33\) on the first and real logarithms already give \(F(600000)<528000\), enough for the asserted height cap. Direct evaluation gives approximately \(517249.42\).

For \(B=0\), the corrected scalar inequalities give \(\log H_T\le3(h+0.5216)+\log(8)/6<1800002\) for every primitive packet. The **prior** two-line reconstruction, kernel-checked in the earlier cube attack, gives \(Z^3<12(H_1H_2)^6\) for an admissible pair of packet positions of a primitive grid. Thus \(2\log Z<8(1800002)+(2/3)\log12<14400018\). Neither bound reaches \(2\log(10^6)\simeq27.63\). The step converting the root scale uses that prior two-line reconstruction theorem. No cap for an isolated rank-two packet is asserted.

**Remaining obstruction.** A largest-gap layer carrying a proportionality among all its preferred sums can have macroscopic mass. The six-word condition in the [main report](REPORT.md) rules out one concrete allocation on this branch. Checking more places without addressing these exact dependencies will not give a uniform bound.

