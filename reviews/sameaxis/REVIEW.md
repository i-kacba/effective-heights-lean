# Referee report on same-axis Néron–Tate pairings

## Verdict

The exact same-axis formula, the good-prime excess and its two signs, the closed corrections at 2 and 3, and the proposed uniform error bounds are correct. I also checked the positive real approximation and the spectral consequences. The finite specification in §5 should explicitly retain the extra valuation data needed for the height corrections at 2 and 3. No numerical endpoint is needed in the proof. All referee conclusions below are written proofs or deductions from the independently refereed transversal formula, except where marked numerical.

This reviews *Same-axis Néron–Tate pairings on an additive cube grid* and builds on *The Néron–Tate Gram matrix of the three marks of a line* and its independent referee report, from the same owner's earlier attacks. The error bounds here use the earlier referee's safe transversal estimates.

## 1. Exact formula and the place \(p\ge5\)

Use \(E_D:y^2=x^3+16D\) with \(D\ne0\), \(t=x^3/(16D)\), \(Z=(4u,4L)\), and \(Z'=(4u',4L')\). In the selected row let the entries be \(A,B,T\) and the two other rows be obtained by adding \(r_0,s_0\). Expanding the mark ordinates gives
\[
  L=r_0s_0-AB+G,\qquad L'=r_0s_0-AB-G,\qquad G=T(B-A).
\]
Transposing the array amounts to replacing \((P,Q)\) by \((-Q,-P)\), which preserves the discriminant, the ordinates, and the arm products. The same derivation works for a column. For \(G\ne0\), the difference \(R_\zeta=Z-[\zeta]Z'\) has
\[
 x(R_\zeta)=4N_\zeta/G^2,\quad
 N_\zeta=(u^2+\zeta uu'+\zeta^2u'^2)^2-(u+\zeta u')G^2.
\]
Indeed \(y^2-y'^2=x^3-x'^3\) turns the secant slope into \(2(u^2+\zeta uu'+\zeta^2u'^2)/G\). At equal abscissae, \(G\ne0\) implies opposite ordinates, yielding the tangent with the same slope. Expanding the heights of the three differences and using \(1+[\omega]+[\omega^2]=0\) gives
\[
 2\langle Z,Z'\rangle
   =\tfrac13\big(\widehat h(R_\omega)+\widehat h(R_{\omega^2})-2\widehat h(R_1)\big).
\]
This sign convention is important. The preferred untwisted difference enters with the negative coefficient. If one difference is \(O\), use \(2\widehat h(Z')\) for \(Z=Z'\) or \(-\widehat h(Z')\) for \(Z=[\omega^{\pm1}]Z'\). Points with \(x=0\) are 3-torsion and have zero pairing. These rules cover \(G=0\) on a rational grid. For the zero third entry of the selected axis both arm products vanish, and coincident parallel lines give identical marks.

At \(p\ge5\), pass to a finite local extension containing the cube roots of unity and \(\alpha=(16D)^{1/6}\). The variables \(X=x/\alpha^2,Y=y/\alpha^3\) give the smooth model \(Y^2=X^3+1\). Extend \(v_p\) with \(v_p(p)=1\). The depth in units of \(\log p\) is \(h=(-v_p(X)/2)^+\). This argument applies to the primes dividing the rational sextic class \(d\).

- **Unequal depths.** If both points are formal, formal subtraction has parameter of valuation \(\min(h,h')\), because the term with lower valuation dominates. If one point has finite reduction, translating the formal point gives finite reduction. Thus all three differences have depth \(\min(h,h')\).
- **Equal positive depths.** Put \(z=-X/Y,w=-1/Y,c=v_p(Y-Y')\). Factoring \(w-w'=z^3-z'^3+w^3-w'^3\) gives \(v_p(w-w')=v_p(z^3-z'^3)=c+6h\). When \(c=-3h\) there is no preferred phase and all three depths are \(h\). Otherwise the three factors \(z-\zeta z'\) have valuation \(h\) except for the unique one of valuation \(h+(c+3h)\). These are the depths of the group differences, since the formal subtraction series is \(z-\zeta z'\) times a unit. The preferred phase is the residue of \(X/X'\), since the ratio of the two ordinates reduces to 1 after normalization.
- **Depth zero.** If the ordinates have distinct reductions, all three difference depths are zero. With equal reduced ordinates and unit abscissae, \(Y\) is an étale coordinate at the common reduced point. Exactly one phase matches the abscissae, giving depth \(c\). If the two abscissae are nonunits and the reduced ordinates agree, \(X\) is the local coordinate and the depths are \(v_p(X-\zeta X')\). For \(a=\min(v_p(X),v_p(X'))>0\), their baseline is \(a\), and the preferred phase has extra depth \((c-3a)^+\). This follows by factoring \(X^3-X'^3\) and using that \(Y+Y'\) is a unit. Abscissae of unequal valuation in this branch give no excess.

In the equal-depth cases put \(a=\min(v_p(X),v_p(X'))+2h\), so the excess is \((c+3h-3a)^+\). Substitution gives \(c=v_p(G)-V/2,\ a=m-V/3+2h\), with \(V=v_p(D)\) and \(m=\min(v_p(u),v_p(u'))\). This proves the claimed \(b_p\), including the preferred-phase criterion. For rational points a nontrivial preferred phase requires \(p\equiv1\bmod3\). On a split prime, either nontrivial preferred phase gives the same contribution to the three-term combination. Conjugation identifies the two weighted twisted contributions over \(\mathbb Q(\omega)\). The common depth cancels locally in that combination. For integral grid data \(b_p>0\) forces \(p\mid G\). At positive depth \(b_p=(v_p(G)-3v_p(u)/2)^+\), and at zero depth \(V\le3m\) gives \(b_p\le(v_p(G)-3m/2)^+\).

## 2. Exceptional places and constant verification

Use absolute local weights. On projective \(t=[U:W]\), duplication is
\[
 F(U,W)=(U(U-8W)^3,\ 64W(U+W)^3),\quad
 \Psi_v=\tfrac16\log\frac{\|F(U,W)\|_v}{|64|_v\|(U,W)\|_v^4}.
\]
The product formula and the degree-four telescoping series give the contribution \(e_v+\Xi_v\) to the height of a finite point, with \(e_v=\frac16\log^+|t|_v\) and \(\Xi_v=\sum_{n\ge0}4^{-n-1}\Psi_v(F^nt)\). The homogeneous convention treats an iterate at infinity. At \(p\ge5\) the reductions of the forms have no common zero, so \(\Xi_v=0\) over all finite local extensions. For the rational pair at 2 and 3 the unique place of \(\mathbb Q(\omega)\) has weight one and \(v_p(z)=\frac12v_p(\mathrm N z)\). Thus \(A_p\) in (2) is the exact **depth** contrast, and the corresponding term of (3) supplies the correction. The same distinction applies to infinity.

**At 2.** For \(r=v_2(t)\le0\), the next \(r\) is negative or the point is the pole, and \(\Psi_2/\log2=1\). For \(r\ge2\) one stays in that region and \(\Psi_2=0\). For \(0<r<2\), the next valuation is \(4r-6\), and \(\Psi_2/\log2=(6-4r)^+/6\). The bounded solution of \(4\Xi_v=\Psi_v+\Xi_v\circ F\) is therefore \(\Xi_2/\log2=(2-\max(0,r))^+/6\). At the pole \(\Xi_2=\log2/3\).

**At 3.** Nonunits and units with \(v_3(t+1)=0\) are in the forward-stable zero-correction region. For a unit with \(m=v_3(z)>0\), \(z=t+1\), one has \(\Psi_3/\log3=-\min(m,2)/2\). The next \(z\) equals \((z^2+18z-27)^2/(64z^3)\). The next \(m\) is \(m\) for \(0<m<3/2\), at least \(3/2\) for \(m=3/2\), \(6-3m\) for \(3/2<m<2\), and nonpositive for \(m\ge2\). At \(z=0\), the next point is the projective pole, where \(\Xi_3=0\). These branches, including cancellation at \(m=3/2\), verify \(\Xi_3/\log3=-\min(m,3/2)/6\) in the unit case and zero elsewhere.

**At infinity.** Put \(U_0=\log(3/2)/3,\ L_{\mathbb C}=\log(10/3)/3,\ L_+=(\log2+\frac12\log(11/10))/3\). The upper bound \(\Psi\le3U_0\) follows from \(\|F(t,1)\|\le729\max(1,|t|)^4\). For the complex lower bound, use \(|t+1|\ge7/8\) if \(|t|\le1/8\), and \(|t-8|\ge7\) for \(1/8\le |t|\le1\). For \(1\le |t|\le25/2\), at least one of the distances from \(-1,8\) is at least \(9/2\). The lower of the two resulting bounds on \(\Psi\) is \(\frac12\log(9/(2|t|))-\log2\ge-\log(10/3)\). Above \(25/2\), use \(|t-8|/|t|\ge9/25\). For real \(t\le-1\), the second coordinate branch in the maximum over the two numerator magnitudes gives at least \(-\log2\) by using \(|t-8|/|t|\ge1\). On \([-1,1]\), use \(|t+1|\ge1/4\) for \(t\ge-3/4\), and the term \(|t||t-8|^3\) for the rest. On \([1,88]\) the term \(64|t+1|^3\) gives the decreasing bound \(\frac12\log(t+1)-\frac23\log t\). On \([88,\infty)\) the term \(|t||t-8|^3\) gives an increasing bound with value \(-3L_+\) at 88. The first bound at 88 is larger, as \(64\cdot89^3>88\cdot80^3\). Consequently \(-L_\mathbb C\le\Xi_\mathbb C\le U_0\) and \(-L_+\le\Xi_\mathbb R\le U_0\). The absolute tail after \(n\) archimedean terms is bounded by \(L_\mathbb C4^{-n}\).

The rational-axis remainder in twice the pairing satisfies
\[
 -\tfrac29\log2-\tfrac16\log3-\tfrac23(L_\mathbb C+U_0)
 \le\mathcal R\le
 \tfrac29\log2+\tfrac16\log3+\tfrac23(L_++U_0).
\]
The magnitudes of these endpoints are in the respective rational intervals \((0.6947876243322,0.6947876243323)\) and \((0.5918608390291,0.5918608390292)\). The certificate uses \(z=(x-1)/(x+1)\) for each logarithm and bounds the tail of \(2\sum_{k\ge0}z^{2k+1}/(2k+1)\) by \(2z^{2n+1}/((2n+1)(1-z^2))\). Both endpoints of each interval comparison are computed as fractions. For arbitrary number fields, the same signed combination and absolute place weights give \(|\mathcal R|<0.695\), using \(L_\mathbb C\) at all archimedean places. [Rational certificate](cases.py)

**Positive real approximation.** With scaled abscissae \(a\ge b>0\), ordinates \(y,y'\), and \(\sigma=\operatorname{sgn}D\), write \(e_\zeta=\frac12\log\max(1,|x(R_\zeta)/|16D|^{1/3}|)\). The claimed \(|e_1-e_\omega-b_\infty|\le\log33\) follows in the three branches below.

1. For \(b<4,a\le16\), each squared slope changes by at most \(a+b\le32\) when the chord subtracts \(a+\zeta b\). Each maximum with 1 changes by a factor in \([1/33,33]\), giving the stated contrast error. Here the untwisted squared slope is at least the twisted one since \((a-b)^2\le a^2+ab+b^2\). This yields \(b_\infty\ge0\), including the tangent by continuity.
2. For \(b<4,a>16\), the alternate chord numerator is \(2(\sigma+yy')+\zeta ab(a+\zeta b)\). Its modulus is bounded by \(2+36a^{3/2}+5a^2\), and the denominator is at least \(9a^2/16\). Their ratio is smaller than 32 for \(a>16\). Both depths are in \([0,\frac12\log32]\).
3. For \(b\ge4\), write \(s=\sqrt a,t=\sqrt b,\epsilon=\operatorname{sgn}(yy')\). The cusp comparison is \(x_\zeta^0=\zeta ab/(s-\epsilon\zeta^2t)^2\), of modulus at least \(b/4\). The numerator changes by at most \(4(ab)^{3/2}/b^3\). Relative errors are at most \(16/b^3\) at nonreal phases and \(1/b^3\) at the same-sign real phase. At the opposite-sign real phase, rationalizing \(\sigma+(ab)^{3/2}-\sqrt{(a^3+\sigma)(b^3+\sigma)}\) gives numerator in absolute value \((a^{3/2}-b^{3/2})^2\) and denominator at least \((ab)^{3/2}\). Dividing by \((a-b)^2\) uses the bound \((3/2)\sqrt a\) for the secant of \(x^{3/2}\). The resulting relative error is at most \(18/b^3\), also at the tangent. These relative errors are below \(1/2\), so each depth changes by at most \(\frac12\log2\). The cusp contrast is precisely \(b_\infty\) for the same-sign real phase. For opposite signs it belongs to \([-\log2,0]\) by \(|s+\omega^2t|\ge(s+t)/2\).

Since \(A_\infty=\frac23(e_\omega-e_1)\), this proves \(|A_\infty+2b_\infty/3|\le 2\log(33)/3\). There is no positivity assumption in the exact formula.

## 3. Forty-five entries, compatibility, and consequences

**Entry count and constants.** The nine diagonals are \(K+X_{ij}+\Xi(Z_{ij})\), where \(K\) uses the minimum over the whole grid at each place. The 18 pairs off any common axis use the unique transversal through the pair and its own three-cell minimum. Its pair sum formula, tropical weight, and error estimates are the earlier independently refereed ones. The other 18 entries use the formula above. The exact rounded diagonal interval \([-0.5216,0.36621]\) and transversal twice-pairing interval \([-4.504,2.825]\) follow from that referee's exact logarithmic bounds, certified again by fractions. They imply the looser transversal interval \([-4.51,2.83]\) used in the reviewed report. The exact group-law formulas and coincidence rules apply to degenerate entries. The matrix of leading terms below uses the formulas on their nondegenerate domain.

**Compatible finite patterns.** The six transversal conditions imply that each depth sublevel meets a transversal in 0, 2 or 3 cells. The independent enumeration gives 50 sublevels including the empty sublevel, and 400 chains ending at the full set. The complements of nonempty sublevels are the empty support, any nonempty subset of one axis, a transversal, or a corner and its opposite \(2\times2\) block. Inspecting the equal-depth rook edges gives exactly the candidate lists in §5. In particular a transversal's minimum-depth complement is a six-cycle, and the five-point corner support permits edges of its block only. The complementary four cells give two disjoint edges. [Enumeration](cases.py)

At \(p\ge5\), the excess of an active axis pair is a clipped valuation of the ordinate difference with a common threshold \(3r+3h-V/2\) in a group of fixed \(r\). Ultrametricity gives the threshold partitions and triangle and cycle implications in §5. An active transversal has two unit coefficients for the pair on the primitive transversal, whose cubes have equal residues, and the abscissa ratio inverts that coefficient ratio. This identifies the type-1 equality test with equality of the leading abscissa phases. Grouping by \(r\) and the leading residue of \(u^3\) therefore gives the stated 3-coloring constraint across both sorts of edges. For prescribed cube values, the root-phase action on marks is \(I+J\otimes I+I\otimes J\) over \(\mathbb F_3\). If \(N=J\otimes I+I\otimes J\), then \(N^3=0\) by \(J^2=0\) and commutation. The inverse \(I-N+N^2\) gives all allowed label assignments locally at split primes. The test is a necessary leading-pattern restriction and a local result about choice of roots of an existing local cube-value array.

The finite congruence test handles the simultaneous cube-value constraints. For a root residue \(c\) of valuation \(s\), the lifted additive value \(M\) has \(v_p(c^3-M)\ge N\). With \(N>2(2s+v_p(3))\), Hensel gives a root congruent to \(c\) at precision \(N-2s-v_p(3)\). The precision in §5 implies this inequality and preserves every bounded-precision test in the record. Independent CRT conditions on the five additive values realize any finite collection of these local records over one positive algebraic grid, allowing a chosen place above each prime. The nine auxiliary primes make the cube classes independent by valuation 1 at the designated cell and 0 at the others. Kummer theory and the phase inverse give all required choices of local embeddings. The argument concerns local realizability and an algebraic grid for a finite collection of places.

**Spectral estimates.** Write \(C\) for the true Gram matrix and \(H\) for the report's leading matrix using exact exceptional axis depth contrasts. The four entries of each off-diagonal kind in a row of \(C-H\) give
\[
 \|C-H\|_2\le\|C-H\|_\infty
 <0.522+4(4.51/2)+4(0.695/2)=10.932.
\]
Here the first inequality uses symmetry. This proves \(\lambda_{\min}(H)\ge-10.932\), and \(\lambda_{\min}(H)>10.932\) implies positive definiteness of \(C\), hence rank nine of the span of the nine marks. Writing \(d_i=H_{ii}\), Cauchy–Schwarz gives \(|2H_{ij}|\le2\sqrt{(d_i+0.367)(d_j+0.367)}+0.695\) on an axis. The height of the sum gives \(\sum_{\{i,j\}\subset I}2H_{ij}\ge-\sum_{i\in I}H_{ii}-2.877\) on each axis triple \(I\).

If every transversal excess is zero, all depths on each transversal coincide and the six transversals link all nine cells. The claimed \(H=K I_9+A/2\) and rank criterion then follow directly. An array \(M_{ij}=1+p(3i+j)\) over \(\mathbb Q_p\), with \(p\ge5\), indeed has \(D\equiv-3\bmod p\) and can exhibit axis excess at common depth zero. On real positive distinct grids equal positive depths force equal abscissae and hence equal roots, since the real arm matrix has eigenvalues \(4,1,-2\). If \(D<0\), even equal zero depths would require \(t=-1\) for every mark and force the same contradiction. Thus the regime has \(D>0\) and common real depth zero in the positive distinct setting. At a finite prime of positive common depth all arm valuations agree, so the real arm matrix applied to the vector of root valuations gives the analogous equality. If the axis leading terms vanish as well, \(H=K I_9\) and \(K>10.932\) suffices for rank nine.

**Algebraic unboundedness.** The report's \(M_{ij}=n+3i+j+1\) family works. For sufficiently large \(n\) in the prescribed CRT class, the nine valuations at the auxiliary primes force independent Kummer phases. By Galois invariance, averaging the phase of a single mark in a pairing with another mark gives zero. The quartic \(D(n)\) has leading coefficient \(-3\) and at a zero of a cell the two arm products are in \(\{2,-1\}\) and \(\{18,-9\}\), respectively. Thus \(D(n)\) is coprime to every arm factor. The resultant bounds cancellation in each evaluation of \(t\), and \(\widehat h(Z_{ij})=\frac23\log n+O(1)\). Orthogonality gives unbounded height for each fixed nonzero integer combination over these positive algebraic grids. This proof applies to a varying number field.

## 4. Defects, repair, and limits of evidence

- **Clear defects affecting the main conclusions.** None found.
- **Fixable local-record gap (§5).** The clipped valuations in (2) determine \(A_2,A_3\). To recover the exact height at 2, also keep \(\min(2,\max(0,v_2(t)))\). For example \(t=1,2,4\) have the same depth and give \(\Xi_2/\log2=1/3,1/6,0\). At 3 keep the flag \(v_3(t)=0\), and in that case keep \(\min(v_3(t+1),3/2)\). The units \(t=2,26\) have the same first residue and give \(\Xi_3/\log3=-1/6,-1/4\). Apply these additions to marks, transversal sums and axis differences whenever the exact correction is needed. The test can obtain this finite information from residue computations after clearing the known nonzero denominators in \(t\) and \(t+1\). This gives a precise meaning to the report's “needed unit residues.”
- **Weak concerns and optional remarks.** The author labels the sampled remainder extrema as numerical. I use only the outward analytic interval for subsequent inequalities. The spectral claim uses the exact exceptional depth contrasts and the rational constants. The claims on simultaneous rational realizations and bounded combinations on full positive rational distinct squares remain outside these proofs.

## 5. Independent numerical replay

The deterministic generator uses a fresh table of differences of cubes, selecting seven-cube crosses without reading any archived inputs. It also finds a signed full grid over \(\mathbb Q(\sqrt[3]{1217})\). The PARI script uses actual group subtraction at all three phases, independent absolute place computations, and the rational and cubic PARI height routines. It checks every relevant rational prime dividing \(6DG\) after certifying its factorization. The prime table is untouched.

- 254 seven-cube cross checks include 14 transposed cases. Another 91 rational pairs exercise the intrinsic formula. The tested places include 102 unequal-depth incidences, five with both depths positive, and both preferred types with \(p\mid d\) at zero and at positive depth. Extra tests replay the exact recurrence in ramification degree twelve at 2 and 3, including \(t=-1\).
- The near-discriminant examples approach on both sides, down to \(|D|/\max |M_{ij}|^4<3.574\cdot10^{-18}\). The script tests all real approximation branches, including a mixed-depth case and an exact tangent. These most extreme real cases are used for the real comparison only.
- The fresh signed cubic grid checks all nine diagonals and all 36 off-diagonals. It compares with independent height evaluations via the ordinary difference for axis pairs and the specialized chord and pair sum for transversal pairs. The largest observed absolute discrepancies are below \(9.66\cdot10^{-64}\) for the rational checks and \(6.63\cdot10^{-64}\) for the cubic grid. These are numerical results. The 104-term archimedean truncation allowance per correction is below \(10^{-63}\).

Run in this directory with a PARI/GP binary assigned to the shell variable GP.

~~~sh
nice -n 19 python3 -B cases.py > cases.gp
nice -n 19 "$GP" -fq check.gp < /dev/null > check.out 2>&1
rg '^PASS$' check.out
~~~

[Generator and exact certificates](cases.py) · [Generated cases](cases.gp) · [PARI check](check.gp) · [Output](check.out)

## Safe statements

- **Refereed exact identity.** For the rational same-axis pair with \(uu'G\ne0\), \(2\langle Z,Z'\rangle=-\frac23 B_1+\frac13 B_\omega+A_2+A_3+A_\infty+\mathcal R\). For \(p\ge5\), including \(p\mid d\), the excess is zero for unequal depths and \((v_p(G)+V/2-3m-3h)^+\log p\) for equal depths \(h\), assigned by the leading phase of \(u/u'\). The coincidence and torsion rules above give the other exact entries.
- **Refereed exact exceptional terms and uniform error.** \(A_v=\frac19\log(\max(1,|t_\omega|_v)/\max(1,|t_1|_v))\) for \(v=2,3,\infty\), with the specified absolute valuation. The correction is the difference of the corresponding twisted and real corrections with coefficient \(2/3\). Its exact logarithmic endpoints are in §2 and \(-0.695<\mathcal R<0.592\) for rational pairs. In a general number field the weighted three-difference identity has \(|\mathcal R|<0.695\). On positive real grids \(|A_\infty+2b_\infty/3|\le2\log(33)/3\).
- **Refereed Gram bounds.** The diagonal errors belong to \([-0.5216,0.36621]\) and transversal twice-pairing errors to \([-4.504,2.825]\) for the stated leading terms. With exact exceptional axis depth terms retained, \(\|C-H\|_2<10.932\) and \(\lambda_{\min}(H)\ge-10.932\). In particular \(H=K I_9\) with \(K>10.932\) forces rank nine.
- **Refereed compatibility and algebraic consequence.** The finite sublevel shapes, phase restrictions, specified-record congruence test with the added data at 2 and 3, and the joint algebraic-grid CRT realization hold. The positive algebraic CRT family has diagonal Gram matrix and mark heights \(\frac23\log n+O(1)\). Every fixed nonzero integer combination is unbounded on this family. The fresh sample ranges and replay discrepancies stand as numerical evidence only.
