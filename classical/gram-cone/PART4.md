# Coupling the cell, mixed Heron and Fermat marks

**Sector exclusion, proved here with a finite arithmetic certificate; awaiting independent review.** Assume a positive additive rational board of nine distinct cubes, \(D\ne0\), and marked rank at most two. Let \(h=\max\widehat h(Z_{ij})\), and let \(q\) be the largest canonical height of a difference within a row. Then
\[
             \sqrt h\le\sqrt{7q+40}+\tfrac23\sqrt q .
\]
In particular \(q\le h/100\) would imply \(h<50\) and \(q<1/2\). Section 6 excludes \(q<1/2\) for **every** positive rational board of nine distinct cubes, conditional on the earlier attack’s rank-one classification for positive scalene packets and the existence of a scalene packet on each board. Section 6 also uses a finite exact difference enumeration, two-descent on ten explicit curves and a two-prime test. Thus **no marked-rank-at-most-two square lies in \(q\le h/100\)** on either axis. In fact \(h/q\le(\sqrt{87}+2/3)^2<100\). The general rank-two and rank-three height-cap questions remain open.

**Proved here, awaiting independent review.** Each of the six gaps has a mixed Heron mark. At every \(p\ge5\) its pole depth equals the common part of two parallel cell depths plus one third of their preferred-phase excess. The same number works for all three parallel pairs. Globally, all nine cell heights and six mixed heights are within \(1.024\) of distances in a single six-point \(\ell^1\) metric. Its pentagonal inequality excludes **every nonzero row-constant or column-constant rank-two limiting Gram matrix**, including both previous examples irrespective of their local allocations. In rank three only three orthogonal rows of equal norm survive this row-constant test.

## 1. One mixed depth for three cell pairings

**Refereed inputs.** Write \(m_{ij}=P_i-Q_j=c_{ij}^3\), \(H(T)=\prod(T-Q_j)-\prod(T-P_i)=sT^2-s_2T+s_3\) and \(D=s_2^2-4ss_3\). On a positive grid \(s=\sum_i(P_i-Q_i)>0\). For any two of the six labels \(a,b\), put \(g=a-b\), \(L=H(a)+H(b)-sg^2\). The identity \(L^2-4H(a)H(b)=Dg^2\) gives the invariant
\[
             t_{ab}=4H(a)H(b)/(Dg^2).
\]
On opposite axes this is the usual cell invariant after cancellation of the shared cell. On the same axis it is the mixed point invariant on \(y^2=x^3+16Dg^2\). In each case its normalized ordinate on \(Y^2=X^3+1\) is \(Y_{ab}=L/(g\sqrt D)\), with \(X^3=t_{ab}=Y_{ab}^2-1\). Canonical heights are invariant under these isomorphisms. [Mixed-mark construction and independent check](../../reviews/gap-index/REVIEW.md#algebraic-identities-a-check_identitiespy) · [Cell normalization](../gram-spec/SPEC.md)

**Local identity, proved here.** Fix columns \(a,b\). Let \(P,Q\) be their cell marks in *any* row, with normalized ordinates \(Y,Y'\), and let \(M_{ab}\) be the mixed mark of these columns. In valuation units put \(e(R)=(-v_p(t(R)))^+/6\). If \(B_p(P,Q)\) denotes the preferred-phase excess \(b_p\) in the same-axis referee, then at every \(p\ge5\), including primes dividing \(D\),
\[
 t(M_{ab})=\frac{t(P)t(Q)}{(Y-Y')^2},\qquad
 \boxed{e(M_{ab})=\min(e(P),e(Q))+B_p(P,Q)/3.}                 \tag{1}
\]
The column version follows by transposition. To see the first identity, let the three cube values in the row be \(A,B,T\). The product of the two cubed arm products is \(T^2 H(a)H(b)\), and \(Y-Y'=\pm2T(B-A)/\sqrt D\). Also \((B-A)^2=(a-b)^2\).

For the second identity let \(u=v_p(t(P)),u'=v_p(t(Q)), w=v_p((Y-Y')^2)\). The left side times six is \((w-u-u')^+\). At unequal depths the larger pole dominates \(Y-Y'\), so this is six times the smaller depth and the bonus is zero. At equal depths \(e\), the local chord calculation in the referee gives \(6B_p=(3w-6\min(u,u')-18e)^+\). If \(u=u'<0\), then \(w\ge u\), which gives (1). For equal nonnegative \(u=u'\) the formula is immediate. If \(u,u'\ge0\) differ, the two ordinates are integral and \((Y-Y')(Y+Y')=t(P)-t(Q)\) implies \(w\le2\min(u,u')\). Both excesses vanish. The proof works over local extensions with \(v_p(p)=1\). [Refereed good-place chord calculation](../../reviews/sameaxis/REVIEW.md#1-exact-formula-and-the-place-pge5)

Put \(d_{p,i}=e(M_{ab})-\min(e(P),e(Q))\). In ordinary pairing units the signed local contribution is \(-d_{p,i}\log p\) if the preferred phase is 1, and \(+d_{p,i}\log(p)/2\) otherwise. Over \(\mathbb Q\) the latter requires \(p\equiv1\bmod3\). For a parallel triple, \(e(M_{ab})\) is common but the three baselines and phases can differ. At the two exceptional finite primes and infinity the exact contrasts from the specification still apply. Section 2 gives an all-place estimate, including these three places.

**Opposite transversal parity, proved here.** Each cell is on one transversal of each parity. Their minima can differ, and the same cell contributes \(e_i-k_T\) or \(e_i-k_{T'}\) to their excesses. A single-pole board has positive transversal pair magnitude while *all six* transversal minima are zero. Arbitrarily large such local examples follow by replacing \(31\) with \(31^n\) in the singleton construction of the earlier table (the leading unit residues persist). Thus an opposite-parity packet minimum cannot bound the pair at that place up to a uniform additive constant. The six transversals use the same nine cells and the same twist. [Local examples and cone proof](patterns.md)

## 2. A global bound from six multiplicative coordinates

**Proved here.** Fix a square root of \(D\). For each label \(a\) put \(u_a=2sa-s_2\) and \(F_a=(u_a-\sqrt D)/(u_a+\sqrt D)\). These are finite and nonzero since \(u_a^2-D=4sH(a)\) and all cells are nonzero. Put \(f(R)=(Y(R)+1)/(Y(R)-1)\). Then
\[
        f(Z_{ab})=F_a/F_b,\qquad
        d_{ab}=\tfrac13 h_{\rm W}(F_a/F_b).
\]
Indeed \(u_au_b-D=2sL\) and \(u_a-u_b=2sg\). Reversing the orientation inverts \(f\). Moreover \(\prod_i F_{P_i}=\prod_j F_{Q_j}\), by evaluating the two monic cubics at the two roots of \(H\), where they agree. With absolute local weights \(n_v\), the product formula gives
\[
          d_{ab}=\tfrac16\sum_v n_v\big|\log|F_a|_v-\log|F_b|_v\big|.       \tag{2}
\]
These simultaneous distances are an \(\ell^1\) pseudometric. The construction permits repeated logarithmic coordinates at a place. The Cayley coordinate and the product-one torus for the nine cell marks occur in the prior work. Here the six same-axis ratios extend the distances to all label pairs. [Prior Cayley description](../coupled-packets/REPORT.md) · [Prior torus and review](../../reviews/gap-index/REVIEW-PART2.md)

**Explicit height comparison, proved here from refereed constants.** Write \(H_R=\widehat h(R)\). For any of these 15 marks,
\[
           H_R-0.599\le \tfrac13 h_{\rm W}(f(R))\le H_R+1.024 .             \tag{3}
\]
Indeed \(t=4f/(f-1)^2\). On homogeneous inputs \((a:b)\) the map has coordinates \(4ab,(a-b)^2\). Their maximum norm equals \(\max(|a|,|b|)^2\) at odd finite places and lies between \(|4|_v\) times that norm and the norm at 2. At infinity it lies between one half and four times the norm, by considering \(\min(|a|,|b|)/\max(|a|,|b|)\) above or below \(1/4\). Hence \(-\log8\le h_{\rm W}(t)-2h_{\rm W}(f)\le\log4\). The independent exceptional-place bounds give \(-.677\le H_R-h_{\rm W}(t)/6\le.367\) over any number field. Use the ordinary complex modulus and absolute degree weights. [Exceptional-place referee](../../reviews/sameaxis/REVIEW.md#2-exceptional-places-and-constant-verification)

**Pair bound, proved here.** For the two parallel cells \(P,Q\) of §1, \(G=\langle P,Q\rangle\), \(J(G)=\max(2G,-G)\), one has
\[
             J(G)-3.38\le d_{ab}\le H_P+H_Q+2.048 .                         \tag{4}
\]
In particular \(J(G)-4.404\le H_{M_{ab}}\le H_P+H_Q+2.647\). This estimate uses all places. The right inequality follows from \(h_{\rm W}(f(P)/f(Q))\le h_{\rm W}(f(P))+h_{\rm W}(f(Q))\) and (3), since the ratio is \(F_a/F_b\) or its inverse.

For the other direction let \(R=P-[\zeta]Q\) on the normalized curve with \(\zeta^3=1\). Distinct ordinates imply \(R\ne O\). The function \(f\) is unchanged by the CM phase. We bound the cancellation in the multiplicative height of the quotient. Locally it is \(\min(\log^+|f(P)|,\log^+|f(Q)|)+\min(\log^+|1/f(P)|,\log^+|1/f(Q)|)\) after summing with absolute weights and applying the product formula. At most one summand is positive at each place. For \(T=(0,1)\), the chord gives \(X(P-T)^3=4f(P)(f(P)-1)\), with the inverse formula for \(P+T\). Write \(e_v(U)=\log^+|X(U)|_v/2\) in logarithmic units. We have \(\log^+|f(P)|_v\le3e_v(P-T)+c_v\), where \(c_v=\log2\) at 2 and infinity and zero elsewhere. At infinity use \(|f-1|\ge |f|/2\) for \(|f|\ge2\). The same estimate holds for \(1/f\) at the opposite flex.

At finite places, two points of positive \(e_v\) lie in nested formal subgroups of the integral model \(Y^2=X^3+1\), also at 2 and 3. Thus \(\min(e_v(U),e_v(V))\le e_v(U-V)\) when \(U-V\ne O\). At infinity the same inequality holds with an extra \((\log8)/2\) on the right. To verify it when both abscissae are large, put \(a=1/X(U), b=1/X(V), t_0=\max(|a|,|b|)\le1/4\). The addition formula gives the quadratic for \(s'=1/X(U\pm V)\)
\[
       (1-4ab(a+b)){s'}^2-2(a+b+2a^2b^2)s'+(a-b)^2=0 .
\]
It extends through tangent cases with \(1/X(O)=0\). The three coefficient bounds are respectively \(\ge7/8,\le(4+1/16)t_0,\le4t_0^2\) in modulus (lower bound for the leading coefficient). The triangle inequality rules out \(|s'|>8t_0\). If an abscissa has modulus below 4, the desired bound follows from \(e_v(U-V)\ge0\). The same flex is subtracted from *both* \(P\) and \([\zeta]Q\), because CM fixes \(T\).

Consequently the total cancellation divided by three is at most \(H_R+.677+2\log(2)/3+\log(8)/2\). By (3),
\[
 d_{ab}\ge H_P+H_Q-H_R-
       (2\cdot.599+.677+2\log(2)/3+\log(8)/2).
\]
The subtraction is less than \(3.38\). The height expansion gives \(H_P+H_Q-H_R=2G\) when \(\zeta=1\). For nonreal phases the two conjugate pairings agree for rational marks on the same rational twist. Their sum is \(-G\), so the height expansion gives \(-G\). This proves (4). Over a number field without that conjugation symmetry the three separate oriented lower bounds remain valid.

## 3. The pentagonal inequality and the rank tests

**Proved here.** For three columns and two distinct rows \(r,s\), (2) gives
\[
 d_{rs}+\sum_{a<b}d_{ab}\le\sum_j(d_{rj}+d_{sj}),                         \tag{5}
\]
where \(a,b,j\) refer to columns. On a two-valued cut, give the three columns coefficient \(+1\) and the two rows coefficient \(-1\). The signed sum of crossing edges is \(k(1-k)\le0\), where \(k\) is the sum of coefficients on one side. Every absolute difference of real coordinates is the integral of the separating threshold cuts. This proves (5) place by place. Equation (5) is the classical pentagonal inequality for a cut metric, here applied to specific algebraic coordinates. [Deza and Laurent, *Geometry of Cuts and Metrics*](https://doi.org/10.1007/978-3-642-04295-9)

Set \(A_i=\sum_j H_{ij}\), \(A=\max_i A_i\). Equations (3)–(5) give the following restriction on the **cell Gram matrix alone**:
\[
 \max_j J(G_{rj,sj})+\sum_{a<b}\max_i J(G_{ia,ib})
            \le A_r+A_s+20 .                                               \tag{6}
\]
The total error is at most \(4(3.38)+6(1.024)=19.664\). Impose its transpose as well. If the largest height of a difference within a row is \(q\), summing \(2G_{ia,ib}\ge H_{ia}+H_{ib}-q\) on a row attaining \(A\) bounds the sum on the left below by \(2A-3q\). Thus every column pairing has modulus at most \(3q+20\), and every row has \(A_i\ge A-3q-20\). For a sharper rank test take the three row centroids \(U_i=\tfrac13\sum_j Z_{ij}\) in the real canonical-height space. Write \(x_i=A-A_i\), \(t=3q+20\). The preceding estimate actually gives \(|G_{rj,sj}|\le t-x_r-x_s\). The variance \(v_i=\tfrac13\sum_j\|Z_{ij}-U_i\|^2=\tfrac19\sum_{a<b}\|Z_{ia}-Z_{ib}\|^2\) is at most \(q/3\). Hence \(\|U_i\|^2=(A-x_i)/3-v_i\), and the pairing of \(U_i,U_k\) differs from the mean of the three parallel column pairings by at most \(\sqrt{v_i v_k}\le q/3\), by Cauchy–Schwarz. In rank at most two this three-centroid Gram is singular. In some row its diagonal is at most the sum of the two absolute off-diagonals, so for the remaining indices \(j,k\),
\[
 \frac{A-x_i}{3}-\frac q3\le2t-2x_i-x_j-x_k+\frac{2q}{3},\qquad A/3\le 2t+q=7q+40.
\]
The largest mark lies within \(2\sqrt q/3\) of its own row centroid by the triangle inequality. Every centroid norm is at most \(\sqrt{A/3}\). This proves the claimed bound. For \(q\le h/100\), \(((14/15)^2-7/100)h\le40\), hence \(h<50\). Along any unbounded rank-two sequence, \(\liminf q/h\ge(\sqrt7+2/3)^{-2}>0.091\), separately on both axes.

Before the finite exclusion of §6, the analytic cap alone gives \(2\log Z<1217\) on the root scale using the prior two-line reconstruction: each primitive transversal has \(\log H_T\le3h+3(.5216)+(\log8)/6\) by the diagonal and naive-height bounds, and \(2\log Z<8\max_T\log H_T+(2/3)\log12\). This remains above the root benchmark \(27.6\). [Prior reconstruction and review](../../reviews/gram-cone/REVIEW.md#3-claim-3-rank-two-gapmd-the-all-place-estimate)

**Schur test in ranks two and three, proved here.** For a supplied triple or four cells, enclose each same-axis pairing by (4), or by (1) with its phase interval and the exceptional contrasts. Enclose the off-axis pairings by the transversal formulas. A positive definite interval box excludes rank at most two or three respectively. It suffices to check positive definiteness at every vertex since the positive definite matrices are convex. Equivalently, on each vertex check a positive definite leading block \(A\) and \(H_{\rm last}-u^{\mathsf T}A^{-1}u>0\). Using the smallest allowed diagonals suffices by monotonicity. The bound (6) also applies without access to any local phases.

**Previous witnesses, proved here.** In any growing-height normalized limit with constant free vectors \(W_i\) along rows, \(q/h\to0\). Use (6) before the centroid rank assumption. Its parallel-pair bound \(t-x_r-x_s\ge0\) gives \(x_i/h\to0\), and \(|G_{rj,sj}|/h\to0\). Thus all row norms are equal and all cross-row pairings vanish. A nonzero such limit therefore has rank exactly three. Equivalently, for the homogeneous inequalities put \(q=0\) directly. The rank-two examples with squared row norms \(1,1,2\) and \(0,1,1\) both fail, for every allocation of local data. This argument also excludes other row-constant rank-two shapes outside their earlier classification. Among the previous row-constant rank-three family only the scalar identity on the three row directions remains. It passes (3)–(6) *homogeneously*: set all three row labels at zero in \(\ell^1\) and take the three column labels \((1,-1,0)/2,(0,1,-1)/2,(-1,0,1)/2\). Each has norm one, each pair has distance two, and their sum is zero. The earlier exact-kernel exclusion of the specified good-prime allocations still applies under its stated hypotheses. [Original classification](row-constant.md) · [Independent reviews of the witnesses and word floors](../../reviews/gram-cone/REVIEW-PARTS-2-3.md)

**Scope of the Schur obstruction, proved here.** The homogeneous bounds (3)–(6) by themselves permit other rank-two arrays. Take the Latin-square arrangement of three unit vectors \(120^\circ\) apart, with cell vector \(w_{i+j\bmod3}\). Give weight \(1/4\) to each of the nine cuts containing one row and one column label. The cross distances are one and the within-axis distances \(3/2\). All axis pairings are \(-1/2\), so (4) and all cut inequalities hold. This is a witness only for these global metric inequalities. Generic geometric independence or the rank of one mixed mark supplies no rank relation between twists. The stronger characteristic-zero grid equations and local hypotheses for this witness are separate questions. The classical cell range is \(r\le9-s_0=3\) on the index-six open. Generic ranks escape that height statement. [Generic-rank comparison](../../reviews/gap-index/REVIEW.md)

## 4. Gap readings and the missing third row

**Proved here on the degree-three image of the Fermat readings.** In a rectangle write the values
\[
 \begin{pmatrix}A&C\\ B&E\end{pmatrix},\qquad
 B-A=E-C=g,\quad C-A=E-B=\delta .
\]
For the two \(g\)-readings use the common image on the positive Mordell model from Programme B. In normalized coordinates \(t_1=-4Ag/B^2,\ t_2=-4Cg/E^2,\ Y_1=2A/B-1,\ Y_2=2C/E-1\). For the perpendicular \(\delta\)-readings choose the flex translate with the gap in the denominator, so their invariants are \(t_-=4AC/\delta^2,\ t_+=4BE/\delta^2\). These flex translates have unchanged canonical height. Write \(e_\pm=\log^+|t_\pm|_p/(6\log p)\). The preferred-phase excess of the two \(g\)-readings satisfies
\[
 \boxed{B_p/3=\min(e_-,e_+)=
       \big(v_p(\delta)-\max_{x\in\{A,B,C,E\}}v_p(x)\big)^+/3},\quad p\ge5.   \tag{7}
\]
Consequently the signed ordinary pairing term has the same two factors \(-1,+1/2\) times this common depth times \(\log p\). On the source Fermat curve the **global** height pairing is one third of the image pairing with consistently chosen flex origins. Formula (7) specifies the local decomposition on the image. [Gap map and isogeny normalization](../../barrier/programme-b/PART3.md) · [Refereed Fermat-mark setup](../../reviews/gap-index/REVIEW.md)

Indeed \(t_1t_2/(Y_1-Y_2)^2=t_-\), so the local calculation of (1) gives \(B_p/3=e_--\min(e_1,e_2)\). Put \(d=v_p(\delta)\). If \(d\le\max(v_p(A),v_p(C))\), then \(e_-=0\) and (7) follows. Otherwise \(v_p(A)=v_p(C)=a<d\), \(3e_- =d-a\), \(3e_1=(v_p(B)-a)^+\), \(3e_2=(v_p(E)-a)^+\). Since \(B,E\) differ by \(\delta\), either their valuations agree below \(d\), or their minimum equals \(d\), or one equals \(d\) and the other exceeds it. Substitution gives (7) in each case.

**Coupling of all three systems, proved here.** For a fixed gap \(g\), denote all three gap-denominator translates by \(t_j^*=4A_j B_j/g^2\), where \(B_j-A_j=g\). Their product gives
\[
               t(M_g)=\frac{g^4}{16D}\prod_{j=1}^3 t_j^*.
\]
This follows by multiplying the six incident entries in §1. It determines the mixed depth used in every parallel cell pairing directly from the three gap readings, the gap and the cell discriminant. It needs the **unclipped valuations** of the three invariants, since a zero can offset a pole. Equation (7) equals the full three-reading perpendicular minimum at exactly those places where the third translated depth is at least the minimum of the two crossed depths.

**Failure of a full opposite-packet identity, proved here.** For \(p=5\), \(t=5^{3n}\), take row shifts \(1,2,t\) and column shifts \(0,t,2t\), and set every cube value equal to the sum of its shifts. The nine entries are distinct and have cube roots in \(\mathbb Q_5\), since their valuations are multiples of three and cubing permutes the units. The \(t\)-gap has three perpendicular translated depths \(n,n,0\). The pairing of the first two readings on the gap between the first two rows thus has magnitude \(n\log5\) (the residue field has no nonreal phase). The third perpendicular reading has integral invariant at all three flex translates. Moreover \(D\equiv4\bmod5\); all nine cell depths and all six mixed depths vanish, as follows directly from their product formulas. No uniform additive constant converts (7) into a bound by the three-reading common depth or by any of these cell or mixed depths. This is a local counterexample with \(n\) arbitrary. On the square-of-squares axes the exact common depth involves the *whole opposite axis*. For cubes only the two crossed readings enter; also, the cell mixed-depth certificate controls one point on a separate twist and gives no formal-group floor on the cell lattice. These differences prevent transfer of the two-axis rank-two coefficient bound 23. The gap height floor and isogeny rank bounds apply on their respective twists. [Squared-grid Gram referee](../../reviews/squares-gram/REVIEW.md) · [Independent coupled-obstruction audit](../../reviews/squares-22/REVIEW.md) · [Gap-rank inputs and limitations](../../barrier/programme-b/PART3.md)

## 5. Replay and scope of the evidence

**Computed.** Run the following from the repository root.

~~~sh
nice -n 19 python3 -B classical/gram-cone/coupled_depths.py
~~~

The script uses the 227 distinct archived eight-cube grids, treating the missing root as its real cubic completion. All \(t\)-invariants used in (1), (2), and (7) are rational even when a mark is defined over the cubic field. It checks the label polynomial identities and (1), (7) with exact rational arithmetic at all primes \(p\ge5\) dividing a cell value or a gap. At other primes their two bonuses are zero by the formulas, including when \(p\mid D\) alone. For each of the two identities there are 114,300 tested edge-place records; respectively 16,992 and 16,852 have positive bonus. Another 72 synthetic \(p\)-adic boards at six primes give 1,296 checks per identity and exhibit the growing missing-third-row discrepancy. These are checks on examples. The identities are proved in §§1 and 4.

**Numerical diagnostics.** The script checks all 60 pentagonal choices per control (13,620 comparisons) and (4) on all 908 rational axial pairs. It computes \(d_{ab}\) by the Mahler measure of the primitive quadratic for \(f,f^{-1}\), which satisfies \(f+f^{-1}=2+4/t\). On each control it tests the three- and four-mark Gram boxes among the five rational marks. It retains the actual transversal pairings, evaluated from rational point subtraction. The first box uses the metric-only axial interval \([-d_{ab}-3.38,(d_{ab}+3.38)/2]\). The second retains the measured exceptional contributions and the forced inert phases, permitting *every* choice at split primes independently via (1). To isolate those exceptional contributions in the replay, subtract the observed good-prime contribution from the actual pairing. The interval extremes then vary each split-prime sign through its full range. With a metric-only axial edge present, the numerical test certifies no triple or quadruple on these controls. All 227 have a successful all-transversal triple. Using mixed depths and retaining the exceptional terms gives a positive definite triple **and** quadruple containing an axial edge on every board.

**Computed with exact intervals.** A second pass encloses the same split-phase boxes in integer ticks of size 0.0001. Apply three rational duplications to each rational mark or difference invariant, take the bit length of the projective height and apply the two-sided correction bounds of §2 divided by 64. The phase budget for a split prime uses an outward logarithm bound from the bit length of its 128th power. The script proves its rational log-two enclosure by the positive atanh series. Sylvester's criterion runs with integer determinants and the lower diagonal endpoints at every vertex, with no floating-point tolerance. All **227 of 227** have a positive definite four-mark box even when all split-prime choices vary independently. This tests the coupled certificate on specified algebraic completions using their measured transversal and exceptional data. The controls themselves already have independently certified rank nine. [Replay script](coupled_depths.py) · [Archive](../../barrier/programme-a/archive.csv) · [Independent rank replay](../../reviews/gram-cone/REVIEW-PARTS-2-3.md)

## 6. Finite rational differences in the small-diameter sector

**Computed with exact intervals.** In the sector \(q\le h/100\) the centroid bound gives \(q<1/2\). Every row consists of three distinct actual points, by the nonzero same-axis ordinate differences. At least one difference in each row is nontorsion: three distinct positive-abscissa rational marks cannot lie in a single torsion coset, as proved and independently reviewed in Part 2. Thus translation by its first mark gives a triple \(O,U,V\) with \(U,V,U-V\ne O\), at least one nontorsion, all of height \(<1/2\). [Torsion-coset proof and audit](../../reviews/gram-cone/REVIEW-PARTS-2-3.md)

The following finite sieve applies to arbitrary rational triples on a Mordell curve. If \(t=a/b\) in lowest terms, the rational lower correction \(-.522\), rounded down from the prior diagonal bound \(-.5216\) and rechecked in the [same-axis review](../../reviews/sameaxis/REVIEW.md), gives \(h_{\rm W}(t)<6(.5+.522)<9\log2\), hence \(|a|,b\le511\). For \(a(a+b)\ne0\), the marked curve is uniquely determined up to rational scaling: the point \((a(a+b),a(a+b)^2)\) has coefficient \(B=a^2b(a+b)^3\). Divide by its sixth-power content to get the signed sixth-power-free model \(y^2=x^3+B_0\) and retain both signs. The point \((x,y)\) with this invariant on any rational model is recovered up to scaling, since \(x=(y/x)^2 t/(1+t)\). Adjoin the rational points at \(t=0,-1\) on each retained model. Omission of a curve containing only torsion points of small height cannot remove the required triple. Iterate duplication at most four times and use rational lower and upper endpoints as in §5. Dropping a point requires its lower endpoint to reach the cutoff. Test all distinct pairs of retained points by the rational chord, requiring their difference also to be retained. The known torsion values \(0,-1,8,-4\) have zero height by duplication. The upper enclosures for other retained points conservatively suffice for the nontorsion test.

Exactly ten sixth-power-free model coefficients survive this necessary test, from 543 models before testing addition:
\[
          -343,\ 8,\ 9,\ 36,\ 80,\ 100,\ 108,\ 297,\ 784,\ 1225.
\]
The least diameter of these triples is bracketed between \(0.2608\) and \(0.2655\), attained within this interval on \(B_0=-343\). The lower endpoint holds for every physical row and column, including those of diameter at least \(1/2\). Already this and the centroid inequality imply \(h/q\le(\sqrt{7+40/.2608}+2/3)^2<178\) in marked rank at most two. [Exact rational enumeration](small_differences.py)

**Eliminating the ten curves (two Prior inputs, computed ranks).** At least five packet triples on a positive board of nine distinct cubes are scalene (Prior, from the same owner’s earlier attack). One scalene packet suffices here. The prior independently reviewed rank-one exclusion for a positive scalene packet with nontorsion marks therefore forces ambient rational rank at least two. PARI/GP 2.17.4 returns identical lower and upper ranks 1 on nine models. The exception is \(B_0=297\), with equal bounds 2 and reported independent points \((-6,9),(12,45)\). The replay runs \(2\)-descent with `ellrankinit` and `ellrank` and checks the descent number-field class and unit data with `bnfcertify`. [Prior scalene and nontorsion inputs](../../reviews/prior-cubes-vectors/DIGEST.md) · [Packet hypotheses and independent review](../../reviews/coupled-packets/REVIEW.md) · [Rank replay](rank_curves.gp) · [PARI elliptic-curve functions](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellrank)

**Two exact local tests on the remaining curve, proved here and computed.** Write every ordered row of points as \((P,P+U,P+V)\) on this same rational model. The difference enumeration leaves twelve ordered choices for \((U,V)\). The choices are global and shared between reductions. Apply primes \(p=5,23\), both of good reduction, both \(2\bmod3\) with 297 nonsquare modulo \(p\). At either prime \(f(P)=(y+\sqrt{297})/(y-\sqrt{297})\) gives a bijection from \(E_{297}(\mathbb F_p)\) to the norm-one group in \(\mathbb F_{p^2}^\times\), taking \(O\) to 1. In fact the ordinate determines a unique abscissa since cubing is bijective, and both flexes with zero or infinite Cayley value are nonrational. Consequently **every rational mark**, including one reducing to infinity, has an evaluable unit Cayley coordinate in the reduction. Rational normalization of the original cell twist preserves all these coordinates up to simultaneous inversion.

For each offset type and every possible start in the finite group, take the three norm-one logarithms \((x,x+a,x+b)\) modulo \(p+1\). The three rows must share the same ordered pair \((a,b)\) by the six-label ratio formula. If their starts have logarithms \(x_1,x_2,x_3\), the transversal product-one identity gives \(x_1+x_2+x_3+a+b=0\). The script enumerates all matches with row order forgotten and all ordered column choices retained. It intersects **unordered triples of global offset types** across the two primes. Target logarithm generators can be chosen independently.

Within a triple, the same offset type and reduced start cannot occur twice. Here is the lift justification, necessary if otherwise coincident rows are retained by a congruence. All twelve types reduce with \(O,U,V\) distinct at both primes, which is checked. On the residue disc of a start \(P\), the map
\[
 P\longmapsto \big(f(P+U)/f(P),\ f(P+V)/f(P)\big)
\]
is injective on its rational \(p\)-adic lifts. In the invariant differential \(dx/(2y)\), \(d\log f=-6\sqrt{297}\,dx/(2yx)\). Thus a component's logarithmic derivative is a unit if \(1/x(P+U)\ne1/x(P)\) in the residue field, with value zero for \(1/x(O)\); the same applies to \(V\). Both equalities cannot hold since the abscissa map has fibres of size at most two and the three reduced points are distinct. There is no rational zero abscissa. One component has unit derivative in a smooth local parameter over the unramified quadratic extension. Its integral power series has differences equal to the parameter difference times a unit on that disc. Hence two lifts with the same two **exact** ratios and same type and start coincide. Physical rows start with distinct marks in the first column by the nonzero ordinate-difference identity. This proves the claimed deletion without assuming that distinct rational rows always reduce distinctly.

There are 24 surviving unordered triples at 5 and zero after intersection at 23. Running the same two primes while allowing reconvergent rows of the same type leaves twelve triples, so the residue-disc argument matters. Thus \(q\ge1/2\) on either axis at every marked rank. With the centroid inequality this gives the stated strict rank-two exclusion, since \(\sqrt{87}<28/3\). At marked rank exactly two, \(h/q<100\) follows from the scalar height comparisons, the census and the two-prime lift test alone, since marked rank excludes the nine rank-one curves. The earlier-attack inputs enter only to exclude marked rank at most one. It awaits independent review. It applies independently of the 227 controls.

~~~sh
nice -n 19 python3 -B classical/gram-cone/small_differences.py
nice -n 19 gp -fq classical/gram-cone/rank_curves.gp
~~~

## 7. Exact interface for the Lean owner

**Proposed field specification.** The current arithmetic bundle has only integer words, so two word coordinates and one new arithmetic depth observable are required. Represent \(w=a+\omega b\) by two functions of type `Cell → ℤ`. Add the following fields to `GramData`, with the arithmetic interpretation given below.

~~~lean
cmNonidentity : (Cell → ℤ) → (Cell → ℤ) → Prop
selectedCMDepth : (Cell → ℤ) → (Cell → ℤ) → ℝ
~~~

For a finite nonidentity word, `selectedCMDepth a b` is the sum over the selected places \(v\mid p\ge5\) of \(n_v d_v(w)\), where each certified logarithmic depth is between 0 and \(e_v(w)\). Use \(n_v=[K_v:\mathbb Q_p]/2\) for \(K=\mathbb Q(\omega)\); count each place once, allowing independent conjugate branches. One may instantiate the sum of the **full** good-prime depths, which dominates every permitted selection. `cmNonidentity` tests the actual point including torsion. Add exactly this field to `GramHypotheses` in the namespace of the current specification.

~~~lean
selectedCMFloor : ∀ a b, d.cmNonidentity a b →
  d.selectedCMDepth a b - (677 / 1000 : ℝ) ≤
    d.combinationHeight a + d.combinationHeight b -
      ∑ i, ∑ j, (a i : ℝ) * d.gram i j * (b j : ℝ)
~~~

The right side equals \(\widehat h(A+[\omega]B)\) because \(A,B\) are rational and conjugate CM pairings agree. Identity inputs are outside this floor; a nonidentity torsion word remains covered. **Refereed elsewhere:** \(0.677\) is the subtraction derived directly from the exceptional corrections and used in the existing standalone Lean theorem. The indicated common-specification field is a proposed interface, uncompiled here. [Gram specification](../gram-spec/GramSpec.lean) · [Checked standalone implication](CommonKernel.lean) · [Referee's constant audit](../../reviews/gram-cone/REVIEW-PARTS-2-3.md)

**Open.** To go beyond (6), the specific remaining question is whether a positive rational distinct-cube board can realize a genuinely non-row-constant binary Gram matrix subject to the label equations, same-axis phases and all word floors. For rank three the equal-orthogonal row limit still requires arithmetic control of the three mixed marks whose normalized heights tend to zero.
