# Six gap twists on one cube grid

**Refereed in this attack.** Fix \(0<\delta\le1\). Outside a set of \(O_\varepsilon(Z^{\delta+\varepsilon})\) primitive positive boards with largest root \(z\le Z\), **every** equal-character block among the eighteen gap marks has maximal height divided by its lattice minimum \(<18/\delta\). Consequently the entire saturated relation lattice has a bounded integral basis, at every marked rank and without an anomalous-locus hypothesis. The count already holds for the larger exception in which **any one** of the six cubefree gap classes is \(<z^\delta\). A full-rank block supplies zero relations. The count is purely asymptotic. The explicit packing factor in §4 is $Z^{e(Z)}$, with $e(Z)$ still about 5.2 at $\log Z=10^6$, where the all-board rectangle estimate is stronger. No finiteness or terminal height follows for boards satisfying the moving seven-small inequalities. The finiteness assertion used here requires a fixed absolute cutoff on two gap classes of one axis and rests on the same owner’s earlier Theorem 3.5. [Part III referee, especially §3](../../reviews/programme-b/REVIEW-PART3.md)

## 1. Heights of the three readings of one gap

**Conventions.** Work in additive order \(M_{ij}=P_i-Q_j=c_{ij}^3\), with nine distinct positive rational roots. Clear denominators, divide the roots by their gcd, and sort both axes by increasing cube value. Write \(z=\max c_{ij}\), \(\ell=\log z\). A gap between two rows or two columns has the same positive integer value \(g=y_j^3-x_j^3\) in its three readings. Write \(g=mn^3\) with \(m\) positive cubefree, \(u=\log m\). In each reading set
\[
 k=\gcd(x,y),\quad a=x/k,\quad b=y/k,\quad v=n/k,\qquad b^3-a^3=mv^3.
\]
Here \(k\mid n\), because \(k^3\mid g\). The integers \(a,b,v\) are pairwise coprime and \(m\) is coprime to \(ab\). A board is counted once in sorted additive order; any fixed convention for labelling changes the bounds by an absolute factor.

**Refereed in this attack.** The gap dictionary and torsion calculation are Stage 0 results. The specialization and its height estimates were checked in the [Part III review](../../reviews/programme-b/REVIEW-PART3.md). Send the reading to
\[
 P=\left(-4mav/b^2,\ 4m(2a^3-b^3)/b^3\right)\quad\text{on }E_m:\ Y^2=X^3+16m^2.
\]
On the Fermat curve \(F_m:B^3-A^3=m\) the reading is \((A,B)=(a/v,b/v)\). The displayed map comes from \((s,t)\mapsto(-4st,4(s^3-t^3))\) on \(s^3+t^3=1\), with \(s=a/b,\ t=\sqrt[3]m\,v/b\), then descent to \(E_m\). It has degree three and takes the infinity flex \((1:1:0)\) to the rational flex \(T=(0,4m)\). Subtracting \(T\) gives an isogeny. It multiplies all canonical heights by three; flex translation preserves heights and relations modulo torsion. We work on the image throughout, with \(\widehat h\sim h(X)/2\). Every positive reading is nontorsion by the rational gap-curve torsion calculation. [Gap index, §5](../../stage0/gap-index/REPORT.md) · [Independent referee](../../reviews/gap-index/REVIEW.md)

**Proved here from prior local height bounds.** Every reading satisfies
\[
             \log b-.354 < \widehat h(P) < \log b+.136 \le \ell+.136.                 \tag{1}
\]
Indeed \(t=X^3/(16m^2)=-4a^3(b^3-a^3)/b^6\) belongs to \([-1,0)\), and its reduced denominator is \(b^6/\gcd(4,b^6)\). Its finite depth sum is \(\log b-\mathbf1_{2\mid b}\log(2)/3\). The pointwise 2-adic correction \((2-\max(0,v_2(t)))^+\log(2)/6\) restores exactly the subtracted term. At infinity \(e_\infty=0\). The prior bounds are \(\Xi_3\le0,\ \Xi_\infty\le\log(3/2)/3\) and \(e_\infty+\Xi_\infty+\Xi_3>-.354\) on the positive-coefficient real model. These are pointwise local estimates, including the retained real depth. [Part I, §§2–3](REPORT.md) · [Local specification](../../classical/gram-spec/SPEC.md) · [Height referee](../../reviews/programme-b/REVIEW.md)

**Sharp uniform minima on the two cubic-twist models, proved here by finite exact arithmetic from the pointwise height formula.** The minimum nontorsion height on all \(E_m:Y^2=X^3+16m^2\) is that of \((20,120)\) at \(m=20\), approximately \(0.29670520\) and rigorously \(>.2965\). On the source Fermat curves \(F_m\), with their origin heights, the minimum is that of the reading \((A,B)=(1,2)\) at \(m=7\), approximately \(0.14904596\) and rigorously \(>.1489\). The latter gives a **height floor of .4467 on every nontorsion word in the image readings**, because their images modulo torsion lie in the same rational degree-three isogeny image. The cell-system floor .074 is unnecessary for either gap bound.

Here is the certificate. For \(Y^2=X^3+B\) put \(t=X^3/B\), \(H(A/C)=\max(|A|,C)\) in lowest terms. On every rational finite point the local correction satisfies
\[
 -.522 < \widehat h-\tfrac16\log H(t)<.367 .
\]
The three pointwise lower bounds are \(\Xi_2\ge0,\ \Xi_3\ge-\log(3)/4,\ \Xi_\infty\ge-(\log2+\frac12\log(11/10))/3\); the last improves to \(-\log(2)/3\) for \(B<0\). For the upper bound use \(\Xi_2\le\log(2)/3,\ \Xi_3\le0,\ \Xi_\infty\le\log(3/2)/3\). All are functions of the invariant \(t\), valid on the two rational Weierstrass models. If \(\widehat h\le .30\), then \(H(t)\le139\). For the positive model \(1+t\) is a rational square. The Fermat source is isomorphic, with its infinity flex as origin, to \(Y^2=X^3-432m^2\) via \(X=12m/(B_1-A_1),\ Y=36m(B_1+A_1)/(B_1-A_1)\) on a reading \((A_1,B_1)\); thus \(-3(1+t)\) is a rational square there. Exclude \(t=0,-1,8,-4\), which are torsion by their finite duplication orbits and the finite fibres of \(t\). Apply six exact iterations \(t\mapsto t(t-8)^3/[64(t+1)^3]\). If the resulting projective height integer has bit length \(b_6\), the starting height lies between
\[
 \big((b_6-1)\log(2)/6-.522\big)/4096
 \quad\text{and}\quad
 \big(b_6\log(2)/6+.367\big)/4096
\]
where \(.6931<\log2<.6932\) gives rational endpoints.

| Model | Candidates | Small values of \(t\) | Their bit length | Minimum for the others |
|---|---:|---|---:|---:|
| \(+16m^2\), test \(\widehat h\le .30\) | 94 | \(-16/25,5/4,80\) | 10520 | 14441 |
| \(-432m^2\), test \(\widehat h\le .15\) | 57 (same box 139) | \(-28\) | 5287 | 8978 |

In the first row the three readings are the abscissa invariants of \((20,120)\) and its two \(T\)-translates. In the second the point is \((84,756)\) and its negative. Each listed \(t\) fixes \(m\) in the positive cubefree normalization because \(Bt\) is a rational cube. The intervals put these points below the respective test thresholds and above the claimed floors. All other candidates lie above the thresholds, proving the minima. The two decimal height evaluations use PARI; the minimizer and strict lower bounds use integer arithmetic. [Exact certificate](gap_floor.py) · [Local bounds, Part II referee §1](../../reviews/programme-b/REVIEW-PART2.md) · [Earlier pointwise upper bounds](REPORT.md)

**Gap-class slopes, proved here from Voutier–Yabuta.** Write \(u=\log m\). On the positive model every rational nontorsion point has height \(>M_+(u)=\max(.2965,u/9-.496)\). Its sixth-power-free coefficient \(B_0=16m^2/2^{6\mathbf1_{2\mid m}}\) has \(\log B_0\ge2u-\log4\). For \(p>3\) the valuations are \(0,2,4\), so Table 1 gives Tamagawa numbers 1 or 3. If some equals 3, Theorem 1.2(c) gives \(\log B_0/18-(\log2)/3-(\log3)/6-.004>u/9-.496\). If all equal 1, row (a) gives \(>u/3-1.524\), which dominates \(u/9-.496\) from \(u=4.63\) onwards. At \(u=9(.2965+.496)=7.1325\) the line \(u/9-.496\) reaches the uniform floor .2965. The floor suffices up to this point and the linear estimate applies above it.

On the negative model the sixth-power-free coefficient \(B_1=-432m^2/e^6,\ e\mid6\), has \(\log|B_1|\ge2u-\log108\). In the same Tamagawa cases rows (c), (a) give \(>u/9-.693,\ >u/3-2.023\), respectively. Indeed the subtractions in (c) and (a) before scaling are \(2\log(2)/9+\log(3)/4+.004\) and \(\log2+\log(3)/2\). The row-(a) bound dominates the row-(c) line from \(u=5.99\) onwards. At \(u=9(.1489+.693)=7.5771\) the line \(u/9-.693\) reaches the uniform source floor .1489. Use the floor up to this point and the linear estimate above it. Thus every rational nontorsion point on **the source Fermat curve** has height \(>\max(.1489,u/9-.693)\). Applying the isogeny and allowing torsion translates yields for the subgroup generated by any readings of the same class
\[
            \mu>M(u):=\max(.4467,\ u/3-2.080,\ u/9-.496).                            \tag{2}
\]
The coefficient \(-2.080\) rounds down the stronger \(-3(.693)\). This argument uses no geometric Gram or height estimates from the index-ten theorem. [Voutier–Yabuta, Theorem 1.2 and Table 1](https://arxiv.org/abs/1305.6560v4) · [Normalization cautions, gap-index referee](../../reviews/gap-index/REVIEW-PART2.md)

**Proved here.** For any nonempty collection of readings on this same \(E_m\), let \(d_2(w)=w/\gcd(2,w)\) and put
\[
 U=\max_{w_j\in\{a_j,b_j,v_j\}}\gcd_j d_2(w_j),\qquad
 W=\gcd_j d_2(a_jb_jv_j),\qquad V=\max(\log U,\tfrac13\log W).
\]
Its free lattice minimum satisfies
\[
             \mu\ge \max\bigl(M(u),\ \log U-.354,\ (\log W-.354)/3\bigr)
                       \ \ge\ \max(M(u),V-.354).                                    \tag{3}
\]
Translation by \(0,T,-T\) gives abscissae \(-4mav/b^2,\ 4mvb/a^2,\ 4ab/v^2\), respectively. Their reduced square-root denominators are exactly \(d_2(b),d_2(a),d_2(v)\). Choose one translate for each generator; any nontorsion word changes by torsion and retains its height. At each prime dividing their gcd all chosen generators belong to the integral formal subgroup of depth at least the valuation of that gcd. The subgroup property and the pointwise lower correction in Part I §3 give the second term in (3), including at 2 and 3. For the last term apply the degree-three isogeny with kernel \(\langle T\rangle\) to \(Y^2=X^3-432m^2\). Its abscissa is
\[
 \frac{X^3+64m^2}{X^2}=\frac{4(b^6-a^3b^3+a^6)}{(abv)^2}.
\]
The polynomial in parentheses is a unit at every prime of \(abv\): modulo a prime dividing \(v\), \(b^3\equiv a^3\) is a unit. Thus the images have common semidenominator \(W\). Apply the same formal-group bound on the integral negative model to the image of the word and divide its height by three. We used the weaker common subtraction .354 on both signs. The isogeny permits differing flexes at differing primes. [Formal subgroup argument](REPORT.md) · [Isogeny formulas (2)–(3)](https://arxiv.org/abs/1610.05759)

## 2. Seven explicit sector tests and complete relation bases

**Proved here.** Call a gap packet favourable if \(u\ge\delta\ell\) or \(V\ge\delta\ell\); equality counts. The first test gives \(h/\mu<18/\delta\); the second gives \(h/\mu<2.1/\delta\). Indeed \((u+.136)/\max(.4467,u/3-2.080)\) is maximized at \(u=7.5801\), where it is \(7.7161/.4467<18\). For the second test, \(V\le\mu+.354\), so \(\delta h/\mu\le1+(.354+.136)/.4467<2.1\). The same tests and constants apply to a combined block, with \(U,W\) recomputed across all its readings. For a known packet the sharper pointwise bound uses \(\max_j\log b_j+.136\) as numerator and (3) as denominator.

For the nine Heron cell marks let \(D=d s^6\) with signed sixth-power-free \(d\), \(L=\log|d|\), and let \(F\) be the logarithm of the gcd of their nine semidenominators on \(Y^2=X^3+16d\). Declare this system favourable if \(L\ge\delta\ell\) or \(F\ge\delta\ell\). The first test gives \(h/\mu<339/\delta\), using \(h\le2\ell+.635,\ \mu\ge\max(.074,L/36-.265)\). The second gives \(h/\mu<21/\delta\), since \(F\le\mu+.354\) and \(2+(2(.354)+.635)/.074<21\). [Large-cell-class theorem](../../general/theorem/INSTANCES.md) · [Part I referee](../../reviews/programme-b/REVIEW.md)

Thus **every** primitive physical board passes at least one of these seven tests, or satisfies simultaneously
\[
 |d|<z^\delta,\quad F<\delta\ell,\qquad
       m_g<z^\delta,\quad U_g<z^\delta,\quad W_g<z^{3\delta}\quad\text{for all six }g. \tag{4}
\]
This disjunction holds at all ranks. It provides explicit size and depth certificates; it does not assert that a failed test implies a large height ratio. Part II's independent cell criteria also apply, for example \(S\le T\) gives \(h/\mu<2000\) in ranks at most six. Along a sequence where all seven ratios diverge, (4) eventually holds for every fixed \(\delta>0\). [Refereed Part II](../../reviews/programme-b/REVIEW-PART2.md)

**Integral coefficient bounds, proved here using the refereed lattice lemma.** For a rank-\(k\) block of \(N\) markings and a bound \(C\ge h/\mu\) use
\[
 B_k(C)=\lfloor(\gamma_k C)^{k/2}\rfloor .
\]
There are \(N-k\) integral basis vectors of the *whole saturated lattice modulo torsion* with each coefficient of modulus at most \(B_k(C)\). Multiplication by 6 gives independent exact relations, with coefficients at most \(6B_k(C)\). This need not give a basis of the exact kernel. Use \(\gamma_k^k=1,4/3,2,4,8,64/3,64,256\) for \(1\le k\le8\); for every other rank one can use \(B_k(C)\le\lfloor(kC)^{k/2}\rfloor\) by Minkowski applied to a cube. The analogous cell bound uses its own \(C\). [Part I referee](../../reviews/programme-b/REVIEW.md) · [Integral-basis Lean proof](HermiteBasis.lean)

| Selected gap marks | Bounded basis modulo torsion |
|---|---|
| One packet, three marks | Rank 1 gives two words of size \(\le\lfloor\sqrt C\rfloor\); rank 2 gives one of size \(\le\lfloor2C/\sqrt3\rfloor\); rank 3 gives the empty basis. |
| One axis, nine marks | Merge equal \(m\)'s on the axis. Take the union of the block bases extended by zeros. At joint rank \(r\) there are \(9-r\) words, bounded by the maximum \(B_{k}(C_m)\) over deficient blocks. Each such \(k\le\min(5,r-1)\). |
| Both axes, eighteen marks | Merge equal \(m\)'s across both axes. The same prescription gives \(18-r\) words, with \(k\le\min(11,r-1)\) in deficient blocks. When the six classes differ the single-packet bounds suffice for every word. |

For example at \(\delta=1\), if all deficient blocks pass their class test, the bounds are 4 and 20 for an individual packet, at most 3,888 on one axis, and at most 197,944 for all eighteen when \(r\le8\). The rank-unrestricted eighteen-mark ceiling from \(\gamma_{11}\le11\) is \(4,282,117,168,786\). The axis and rank-eight values use respectively \(\gamma_5^5=8\) and \(\gamma_7^7=64\). Six distinct gap classes give the smaller ceiling 20 at every rank.

Here \(C_m\) can always be computed from (1)–(3); the fixed sector ceiling is \(18/\delta\) if all deficient merged blocks are class-favourable, or satisfy their own depth test. The three gaps on one sorted axis obey \(g_{12}+g_{23}=g_{13}\); if they had the same \(m\), Fermat's theorem at exponent three would give a contradiction. Thus at most two packets on each axis have any given class, and some other class contributes rank at least one. This proves the block-size bounds in the table. On a common rational twist, a relation over \(\mathbb Z[\omega]\) splits into its two rational coefficient relations by complex conjugation modulo torsion. The integral bases therefore give Eisenstein bases as well, for the consistent real normalization used here. Distinct oriented cubic characters have independent eigenspaces. The cube-class map from \(\mathbb Q\) into \(\mathbb Q(\omega)\) is injective by the degree-two norm. Inverse nontrivial characters are different even when their fields agree. A favourable packet in a repeated class need not explain all the relations of its merged block. [Refereed rank rule](../../reviews/gap-index/REVIEW.md)

## 3. What simultaneous smallness forces

**Proved here, using one prior Lean inequality.** Let \(C_g=\operatorname{lcm}_j\gcd(x_j,y_j)\), the lcm of the three pairwise contents of a gap. It divides \(n\), and \(\gcd_j v_j=n/C_g\). Taking the \(v_j\)-translate for every point gives
\[
           n\le 2 C_g U_g.
\]
Every gap of a sorted positive integral physical grid satisfies \(z^4<g^3\) (the same owner’s earlier Lean theorem `WholeSquarePrimitiveFiniteness.fourth_lt_cube`, kernel-checked in that attack). For the four gaps with a pair ending at \(z\), also \(g\ge z^3-(z-1)^3>z^2\). Consequently (4) forces, on all six gaps and on those four respectively,
\[
 C_g>\tfrac12 z^{4/9-4\delta/3},\qquad C_g>\tfrac12 z^{2/3-4\delta/3}.
 \tag{5}
\]
Indeed \(n=(g/m)^{1/3}\) and \(m,U_g<z^\delta\). This exhibits the large common factors of *individual pairs* which survive a small common depth of the entire packet. [Prior Lean theorem and provenance](../../reviews/prior-cubes/REVIEW.md)

There is an alternative sufficient test from the same observation. If \(C_g\le z^\kappa\), \(0\le\kappa<4/9\), then
\[
       h_g/\mu_g<23/(1-9\kappa/4).
\]
For a gap incident with \(z\) this improves to \(15/(1-3\kappa/2)\) for \(\kappa<2/3\). To verify both, use \(\ell<A(u+3\log n)\), with \(A=3/4\) or \(1/2\), then \(u<9\mu_g+4.464\) and \(\log n\le\kappa\ell+\mu_g+.354+\log2\). Equation (1) gives
\[
 (1-3A\kappa)h_g/\mu_g
 <12A+[A(4.464+3(.354+\log2))+.136]/.4467 .
\]
The right sides are \(22.074\) and \(14.818\) rounded upwards. These constants apply to that packet; extension to its full equal-class block requires control of the block minimum.

**Proved here; limitation of the Fermat equation.** On an axis the scales obey \(m_{12}n_{12}^3+m_{23}n_{23}^3=m_{13}n_{13}^3\). The projectivization for fixed coefficients is a smooth genus-one curve. It excludes a single common class on the whole axis, but even fixed coefficients can give infinitely many positive primitive scale triples for this equation in isolation. For example \(X^3+Y^3=9Z^3\) has \((1:2:1)\). On \(y^2=x^3-432\cdot9^2\) it gives \((36,\pm108)\) under the usual sum-of-cubes map; its double has \(x=252\), and the tangent slope at the double is nonintegral with denominator \(37\) (indeed \(x(4P)=87948/1369\)). Thus \(P\) is nontorsion by Nagell–Lutz. The real elliptic curve is connected, so multiples return infinitely often to the open positive arc. This example tests only the equation on scales; it supplies no three gap packets or board.

## 4. How many primitive boards can escape?

**Proved here.** Let \(Z\ge2,\ 1\le Y\le Z^3\). The number with \(z\le Z\) and the cubefree class of **one specified gap** at most \(Y\) satisfies
\[
 N_{\rm one}(Z,Y)\ \ll\
       Y\exp\!\left(O\!\left(\frac{\log(2Z)}{\log\log(3Z)}\right)\right)
       \ \ll_\varepsilon\ YZ^\varepsilon .                                         \tag{6}
\]
The asymptotic estimate holds for *some* small gap by a union over six choices. Its finite-height envelope and its comparison with the all-board bound follow below. There is no hypothesis on marked rank, other twists, common depth, or ordinary loci.

**Rank and packing.** Write \(R(m)=\operatorname{rank}E_m(\mathbb Q)\). A sufficient elementary estimate is \(R(m)\le6+4\omega(m)\), where \(\omega\) counts distinct primes. The degree-three isogeny from §1 and its dual compose to \([3]\). Their kernels over \(\mathbb Q\) are the constant group of order 3 and \(\mu_3\) (up to interchanging them), and over \(K=\mathbb Q(\omega)\) both identify with \(\mu_3\). For each rational isogeny cokernel the connecting map into first cohomology and restriction to \(K\) are injective, the latter by restriction–corestriction across degree 2. Away from the primes \(S\) of \(K\) over \(6m\) the models have good reduction and degree three is invertible. Isogeny division is étale there and the Kummer class is unramified, so its valuations are multiples of 3. Each cokernel thus injects into \(K(S,3)\), the classes with those valuation restrictions. The Eisenstein integers are principal and their units modulo cubes have order 3, giving dimension \(1+|S|\). With 2 inert and 3 ramified, \(|S|\le 2+2\omega(m)\). The dimension of \(E_m(\mathbb Q)/3E_m(\mathbb Q)\) is at most the sum of the two cokernel dimensions by the composite-isogeny exact sequence. This proves the claimed rank estimate. The essential feature for these cubic twists is that \(K\) stays fixed. [Isogeny descent and Kummer maps](https://arxiv.org/abs/1610.05759) · [Project descent argument for general sextic twists](../../exotic/rarity/PART2.md)

Put \(t=\log Z\) and define the explicit finite envelope
\[
 {\cal N}(Z)=\max_{\substack{1\le m\le Z^3\\m\ {\rm cubefree}}}
    6\left(1+2\sqrt{(t+.136)/M_+(\log m)}\right)^{6+4\omega(m)} .
\]
The number of possible rational image points for a reading of any given \(m\) is at most \({\cal N}(Z)\). In the ambient free Mordell–Weil lattice the points of height at most \(t+.136\) lie in a Euclidean ball of radius \(\sqrt{t+.136}\); disjoint open balls of radius \(\sqrt{M_+(u)}/2\) about them give the displayed packing bound. Rational torsion has at most six elements. The ambient floor \(M_+\) counts every rational point on the positive model. The stronger \(M\) in (2) covers the degree-three image subgroup and its torsion translates modulo torsion. Each image point has at most three preimages on the Fermat curve. For one specified sorted gap the actual bound below is $\lfloor Y\rfloor Z^{e(Z)}$, where $e(Z)=4\log(3\mathcal N(Z))/t$. The maximum defining $\mathcal N$ can be taken over the primorials (including 1), since $M_+$ is nondecreasing. The referee evaluated this envelope, obtaining $e\simeq10.5$ at $t=10^3$ and $e\simeq5.19$ at $t=10^6$. The estimate $e\approx72/\log(3t)$ suggests $e<1$ only around $t\gtrsim5\cdot10^{30}$; this extrapolation is heuristic. At $Y=Z^\delta$ the envelope beats the all-board exponent only once $e<4/3-\delta$. At the quoted evaluation heights the refereed rectangle bound $O_\varepsilon(Z^{4/3+\varepsilon})$ is stronger. [Envelope evaluation](../../reviews/programme-b/REVIEW-PART3.md) · [Rectangle count](../../reviews/wildcard/REVIEW.md)

Uniformly \(M_+(u)\ge(1+u)/28\), by the two slopes and the crossover \(u=7.1325\). Also \(w!\le m\) for \(w=\omega(m)\), hence \(w=O(1+u/\log(2+u))\) by the last half of the factorial product. For \(u\le\sqrt t\), the logarithm of the packing bound is \(O((1+\sqrt t)\log(2+t))\). For \(\sqrt t<u\le3t\), the rank is \(O((1+u)/\log(2+t))\), while \((1+u)\log(1+c\sqrt{(t+.136)/(1+u)})=O(1+t)\) by \(\log(1+x)\le x\). Both ranges give \(\log{\cal N}(Z)=O(\log(2Z)/\log\log(3Z))\).

**Four readings determine the projective board.** Fix the class of a specified row gap (transpose for a column gap). Choose its three readings on \(F_m\). They give both rows in units of \(n\), since their coordinates are exactly \(x_j/n,y_j/n\). Now the positive perpendicular difference \(\Delta=(x_2/n)^3-(x_1/n)^3\) is known, including its unique positive integer cubefree class \(m'\) in \(\mathbb Q^\times/\mathbb Q^{\times3}\). On an actual board \(m'\le Z^3\). Write \(\Delta=m'v'^3\); the unique positive rational \(v'\) is the scale of that perpendicular packet in the same units. Choose just its reading on the remaining row. Multiplying its two coordinates by \(v'\) recovers the first two roots of that row in units of \(n\); add the already known column difference to obtain the last cube value. Its unique positive cube root and primitive normalization determine at most one board. This bounds the number for one specified gap in sorted order by \(\lfloor Y\rfloor(3{\cal N}(Z))^4\), proving (6).

**Prior fixed-pair theorem, summation proved here.** The same owner's earlier uniformity Theorem 3.5 gives, for any two prescribed gaps on one axis with cubefree classes \(m_1,m_2\), at most \(C^{1+\omega(m_1)+\omega(m_2)}\) projective rational boards with nine distinct nonzero entries, no two summing to zero. This applies to every positive board, including equal-class pairs. The proof uses uniform Mordell–Lang and an all-slope coset exclusion independently refereed in the earlier attack. The absolute \(C\) has no known numerical value from that argument. Summing over \(m_1,m_2\le Y\) gives the height-independent bound
\[
 N_{\rm pair}(Y)\ \ll Y^2(1+\log Y)^{2(k-1)}\ll_\varepsilon Y^{2+\varepsilon},
 \qquad k=\max(2,\lceil C\rceil).
\]
Indeed \(C^{\omega(m)}\le\tau_k(m)\), which counts ordered \(k\)-factorizations. Summing the last factor trivially gives \(\sum_{m\le Y}\tau_k(m)\le Y(1+\log Y)^{k-1}\). [Prior uniformity theorem and review, two fixed gap classes](../../reviews/prior-cubes-vectors/DIGEST.md) · [Gao–Ge–Kühne, Theorem 1.1](https://arxiv.org/abs/2105.15085)

**Consequences, proved here.** With all six \(m_g\le Y\), apply the smaller of the finite envelope in (6) and the fixed-pair bound. With \(Y=Z^\delta\) the count in (4) is \(O_\varepsilon(Z^{\delta+\varepsilon})\); this even covers a larger set ignoring the cell class and every depth test. For a requested exponent \(\eta>0\), take \(\delta=\min(1,\eta/2)\), \(\varepsilon=\eta/2\) to obtain \(O_\eta(Z^\eta)\). These estimates in moving classes are purely asymptotic, with the packing cost just evaluated. They describe different sectors as \(\delta\) varies. With subpower class cutoff \(Y=Z^{o(1)}\), the count is \(Z^{o(1)}\). For each fixed absolute \(Y\) there are finitely many primitive boards by the prior pair theorem. The moving-cutoff results prove sparsity; neither gives finiteness of the union or an explicit terminal height. For the intrinsic condition (4) with fixed \(0<\delta<1\), including all integral multiples gives \(c_\delta Z+O_{\delta,\varepsilon}(Z^{\delta+\varepsilon})\) when \(\delta+\varepsilon<1\), by summing \(\lfloor Z/z\rfloor\) and partial summation; \(c_\delta=\sum 1/z\) over primitive members may vanish.

In particular, remove all boards with at least one \(m_g<z^\delta\). By the purely asymptotic (6), with explicit cost at most six times the one-gap envelope, this costs \(O_\varepsilon(Z^{\delta+\varepsilon})\) primitive boards below \(Z\). On the remainder every merged block passes its class test. The complete axis and eighteen-mark relation bases in §2 are then bounded, even if they arise solely from relations between packets. This sparse-exception conclusion is stronger than the seven-way disjunction, which can certify a single packet of full rank. It applies also to boards in the small sextic cell class sector; relation coefficients on the cell twist itself need their own estimate.

## 5. The word loci and the two different rank conditions

**Proved here, with generic independence from the gap-index referee.** On the finite Kummer cover of the projective root chart, let \(R_e\) denote the normalized image on \(E:Y^2=X^3+16\) of each chosen reading, with consistent real radicals at a positive board. For any nonzero word \(\lambda\) supported on a deficient block the board lies in the projection of
\[
             \bigl\{[6]\textstyle\sum_e[\lambda_e]R_e=O\bigr\}.                       \tag{7}
\]
Group law and division polynomials give its equations. For a fixed finite box of words one may take all conjugate sheets before projecting. The eighteen generic sections are independent up to isogeny, so (7) is proper; on the smooth open where it is attained it is a divisor, being the pullback of a point on an elliptic curve by a nonconstant morphism. The cover is finite on the chart, hence the projected locus is proper as well. A basis of \(N-r\) relations puts the point in their *simultaneous* word locus. Its dimension requires an intersection calculation. In particular one packet projects dominantly onto the three independent Fermat readings: normalize its gap to 1, freely specify those readings away from collisions, then the third row is obtained by one free additive shift and finite root choices. Thus a single packet relation can leave three board parameters. It does not by itself give a curve or a bound on the other twist. [Kummer cover and independence](../../stage0/gap-index/REPORT.md) · [Referee](../../reviews/gap-index/REVIEW.md)

**An explicit exclusion on (7), proved here.** Within a single positive gap, two distinct readings cannot be equal or opposite modulo torsion. First take \(m\ne2\). Rational torsion on the positive model is exactly \(\langle T\rangle\): it has order dividing six, and a rational 2-torsion point would require \(16m^2\) to be a cube, forcing \(m=2\). Both readings have negative \(X\); the other two translates by \(\langle T\rangle\) have positive \(X\) by §1, also after negation. Equality thus requires actual equality, in which case \(Y\) fixes \(a/b\) and that ratio with \(g\) fixes \(x,y\). Opposite points would give \((a_i/b_i)^3+(a_j/b_j)^3=1\), excluded by Fermat. The remaining class \(m=2\) has no positive readings: its curve is rationally isomorphic to \(y^2=x^3+1\), of rank zero. For completeness, translate its 2-torsion to the origin and use 2-isogeny descent on \(y^2=x(x^2-3x+3)\) and its dual \(y^2=x(x^2+6x-3)\). The first descent image has squareclasses \(1,3\) since \(x\ge0\), the class divides 3 and the 2-torsion gives 3. The second contains \(1,-3\) and lies in \(\{\pm1,\pm3\}\). Class \(-1\) would give \(N^2=-U^4+6U^2V^2+3V^4\) with \((U,V)=1\). Reduction modulo 3 forces \(3\mid U\), and reduction modulo 9 then gives \(N^2\equiv3\), impossible. Multiplication by \(-3\) also excludes class 3. The standard 2-isogeny formula gives \(2^{\rm rank}=2\cdot2/4=1\), whereas a positive reading is nontorsion. Thus the two-slot primitive words \((1,\pm1)\) are excluded for every physical packet.

**Stage 0, refereed in this attack.** The gap rank \(r_g\) is the sum of the merged gap block ranks, and is at least two on a positive physical board. The Heron rank \(r_c\) uses the single sextic character of \(d\). There is no established implication in the cited results from \(r_c\le6\) to \(r_g\le8\), or conversely. For the 27 marks,
\[
       \max(r_c,r_g)\le r_{27}\le r_c+r_g .
\]
There is equality on the right if the character of \(d\) differs from every \(m_g^2\) in \(K^\times/K^{\times6}\), \(K=\mathbb Q(\omega)\); if it coincides, take the actual merged rank over \(K\). The extra mixed Heron markings carry classes \(Dg^2\) and enter a different system. With six different cubic gap classes, \(r_g\le8\) forces at least four of the six packets to have rank one, since each has positive rank. The independently refereed classical range is \(r_g\le18-10=8\) on the index-ten gap open, or \(r_{27}\le27-10=17\) on the corresponding joint open. No known physical point has been certified to lie in the index-ten open by the exceptional-set prescription. The basis theorem above uses neither open. Small coefficients and the classical rank/open conditions are separate inputs for applying Programme A or Habegger. [Arithmetic rank comparison](../../stage0/gap-index/PART2.md) · [Refereed index theorem](../../reviews/gap-index/REVIEW.md)

**Limit and next attempt.** A packet alone cannot force an absolute ratio bound, even for six distinct positive entries on two rows. On \(F_7\) take the reading with lower and upper roots \(1,2\), a nontorsion point \(Q\) by the gap torsion calculation. Its multiples are dense on the connected real elliptic curve. Choose one fixed multiple \(jQ\) in the positive arc avoiding the original endpoints, then infinitely many \(kQ\) there with \(k\to\infty\), avoiding the finitely many readings sharing an endpoint with either fixed reading. The six rationals give two rows with common gap 7 before clearing denominators. Their rank is one and their ratio is at least \(k^2\), since the group contains \(Q\); after the isogeny the same assertion holds modulo torsion. Primitive normalization preserves the class and heights. A full board would also require a third row and the perpendicular cube differences. To close the residual, one concrete target is to show that above an absolute height some gap incident with \(z\) has \(C_g\le z^{2/3-\epsilon_0}\) for a fixed explicit \(\epsilon_0>0\), or to bound its \(h_g/\mu_g\) by another local argument. The former would force a favourable ratio by §3; converting that certificate into a nonzero relation would still require deficiency in the chosen system. A separate finiteness target is a fixed finite menu for two classes on one axis, to which the prior uniformity theorem applies.

## 6. The 227 eight-cube near-grids

**Computed.** The census uses all 227 distinct primitive shapes in the Programme A archive. For each shape, the seven rows of the data file give the raw \(D\) or \(g\), its exact signed sixth-power-free or positive cubefree class, the scale, the number of rational marks available, the common denominator data of those marks, their numerical maximum height, and the class/depth flags at \(\delta=1,1/2\). \(R12\) means the gap between the first two rows in the canonical sorted additive shape, and \(C12\) the corresponding column gap. The entry at the missing position is a forced positive integer *value*, so \(z^3\) and all seven classes are exact even when \(z\) is irrational. Comparisons use integer powers. The cell scale is for raw \(D\), which can differ from the primitive packet scale of Part II. The five known cell marks reproduce the class, gcd and heights from that table (the height is imported). [Seven-class census](gap_samples.csv) · [Archive](../programme-a/archive.csv) · [Five-mark table](sector_samples.csv)

| System | Number | Class passes, \(\delta=1\) | Known depth passes, \(\delta=1\) | Class passes, \(\delta=1/2\) | Known depth passes, \(\delta=1/2\) |
|---|---:|---:|---:|---:|---:|
| Cell, 5 of 9 rational marks | 227 | 227 | 0 | 227 | 0 |
| Gap, all 3 rational | 454 | 413 | 0 | 443 | 0 |
| Gap, 2 of 3 rational | 908 | 874 | 0 | 903 | 6 |

The six positive gap classes differ on every archived board. At \(\delta=1\) the numbers of boards with exactly \(3,4,5,6\) class-favourable gaps are \(2,17,35,173\), respectively. At \(1/2\) the corresponding counts for \(4,5,6\) gaps are \(4,8,215\). All six partial-depth passes also pass the class test. For a subset of marks, its gcd and its optimized \(U,W\) are upper bounds for the corresponding quantities after adjoining further marks. The two complete gap packets per shape have genuine three-mark tests; the partial depths describe only their indicated two- or five-mark lattices. None of the 227 shapes is a square of nine rational cubes. Independently of the sector flags, PARI checked the two flex translates, the dual abscissa, the factor of three between the two canonical heights, the interval (1), and the class floor (2) on 2,055 distinct reduced readings. The maximum \(U,W\) on the complete packets were 57 and 111, respectively.

Reproduce from the repository root with PARI/GP available (or set the environment variable GP to its executable).

~~~sh
nice -n 19 python3 -B barrier/programme-b/gap_floor.py
nice -n 19 python3 -B barrier/programme-b/gap_sectors.py
~~~

**Literature and evidence.** The half-height Lang bound, the 3-isogeny descent and uniform Mordell–Lang are published inputs. The earlier uniform bound for two fixed classes already has the \(\omega(m_1)+\omega(m_2)\) dependence over \(\mathbb Q\). The one-small-class count (6) instead uses fixed-field descent, elementary lattice packing and the four-reading reconstruction. Parts I–III and the Stage 0 index and rank calculation have independent project reviews. The local pointwise height inputs, the earlier Lean gap inequality and the fixed-pair theorem retain their indicated provenance. [Part III referee](../../reviews/programme-b/REVIEW-PART3.md) The census is a numerical and exact arithmetic check on near-grids. For moving seven-small classes the existence of even one physical board, let alone infinitely many, remains open. We make no priority claim. [Voutier–Yabuta](https://arxiv.org/abs/1305.6560v4) · [Bhargava–Elkies–Shnidman](https://arxiv.org/abs/1610.05759) · [Gao–Ge–Kühne](https://arxiv.org/abs/2105.15085) · [Project literature audit](../../literature/novelty-audit/REPORT.md)
