# Exact one-axis profile restrictions in the mixed-rank sector

**Outcome.** The strengthened sieve leaves **14,663 profiles of norm at most 74**, with exactly three at norm five, \((0,5,1),(2,3,5),(2,5,3)\). The extra zero-sum digit at 3 alone removes 177 of the 20,349 original survivors, including \((1,4,5)\). Every residual word has an explicitly certified good prime at which exact local nine-square families realize ranks \((2,3)\) at arbitrarily large common opposite depth. An infinite Pell subfamily even has exact mixed-rank local points at every completion. The target independence theorem remains open. The census is exact with the replay and independent sample below. The local-family argument is proved here and awaits independent review. [Residual data](residual-74.csv.gz) · [Exclusions](removed-74.csv.gz) · [Counts by norm](counts-74.csv) · [Replay](replay-74.out) · [Independent replay](crosscheck.out)

## 1. Scope and original family

**Refereed elsewhere.** Normalize a primitive board to additive cells \(m+iS+jD\), with \(m=e^2>D+S\). The three marks \(P_i\) on the deficient step \(D\) have abscissae \(m+iS\) on \(E_D:y^2=x^3-D^2x\) and ordinates equal to the row-root products. The opposite marks use \(E_S\). Both triples are made of rational doubles. At least one axis has rank three, and Heard's marked rank-one exclusion leaves rank two as the deficient case. Write a primitive relation using the magnitude profile \(q=(a,b,c)\), \(0\le a\le c\), and realign its signs locally. Its norm is \(\max(q)\). The reviewed inputs are \(24\mid D,S\), the nonzero local smooth cusp at 2 and 3, \(e\ge65\), the norm-five floor, \(K_S>0.23\log e\), the marked-lattice height bounds, and the original local predicates. The referee of the mixed-sector count gives a subpower count and excludes rational components of fixed exact words in the positive distinct board chart. This supplies no effective height cap. [Standalone theorem](../THEOREM.md) · [Standalone review](../../reviews/squares-theorem/REVIEW.md) · [Heard, Theorem 1.1](https://github.com/rheard/magic-squares-rank-one/blob/main/paper/rank1-exclusion.pdf) · [Counting review](../../reviews/squares-sector23/REVIEW.md)

**Exact computation with certificate.** There are 176,213 primitive magnitude profiles through 74. The earlier replay retained 20,349. In norm order with lexicographic ties, the first twenty are
\[
\begin{gathered}
132,\ 134,\ 314,\ 051,\ 145,\ 235,\ 253,\ 165,\ 057,\ 107,\\
176,\ 237,\ 257,\ 347,\ 374,\ 477,\ 527,\ 576,\ 617,\ 657.
\end{gathered}
\]
The first twenty in the residual list are
\[
\begin{gathered}
051,\ 235,\ 253,\ 165,\ 057,\ 107,\ 176,\ 257,\ 347,\ 374,\\
477,\ 617,\ 657,\ 138,\ 358,\ 385,\ 538,\ 192,\ 219,\ 459 .
\end{gathered}
\]
A three-digit entry denotes its ordered magnitudes. The smallest original survivor is \((1,3,2)\). The original table uses four orientations with the middle sign fixed. Every surviving primitive profile has exactly two odd coefficients. Exactly two of its four signed sums, counted with their orientation multiplicities, are divisible by 4. Modulo 3 the survivors have two or three nonzero coefficients. In the first case exactly two orientations give sum zero, and in the second exactly one does. These counts follow by choosing the signs of the nonzero residues with the middle sign fixed. A zero signed sum occurs for 1,689 original profiles and 1,503 residual profiles. The counts with a zero coefficient are 159 and 103, with equal endpoints 30 and 13, and with a square value of \(2(a^2+c^2)-b^2\) 3,105 and 2,730, respectively. The zero-sum criterion is \(2\max(q)=a+b+c\). The CSV records all four ordered sums for each residual profile. [Original table and independent replay](../../reviews/squares-22/REVIEW-PART3.md#4-the-single-axis-sieve) · [Residual data](residual-74.csv.gz)

## 2. Higher digits at the two cusp places

**Proved here, integral cusp logarithm.** Put \(t=x/y\) and \(w=1/y\). For \(p\mid D\) the relation \(w=t^3-D^2tw^2\) converges by contraction on the full integral cusp chart. Solving \(x-D^2/x=t^{-2}\) with \(x=t^{-2}+O(t^2)\) and differentiating gives
\[
 -\frac{dx}{2y}=\frac{dt}{\sqrt{1+4D^2t^4}},\qquad
 \Lambda_D(t)=\sum_{k\ge0}(-1)^k\binom{2k}{k}
                 \frac{D^{2k}t^{4k+1}}{4k+1}.
\]
The second expression is the formal logarithm. The integral formal addition series for \(y^2=x^3-D^2x\) has parameter degree \(4j+1\) in its term with \(D^{2j}\). It converges on the integral disk when \(p\mid D\) and agrees there with the geometric law. For example, the geometric sum is given by the integral secant formula, whose divided differences converge on the same disk. The formal identities with those divided differences then hold there. Thus the logarithm is additive on the integral cusp chart. Since \(2k-v_p(4k+1)\ge k\) for \(p\ge3\), and \(4k+1\) is odd at 2, it suffices to take \(k<n\) modulo \(p^n\). The replay uses \(2^9,3^5\), with one extra root digit at 2, and independently tests additivity on 60 secants. [Reviewed cusp chart](../THEOREM.md#3-further-one-axis-estimates) · [Independent replay](crosscheck.out)

**Proved here, exact valuations.** Align ordinates locally about the central mark and denote the signed word by \((a',b',c')\), with \(C=a'+b'+c'\) and \(\Delta=c'-a'\). Write \(s=v_p(S)\). On the unit-ordinate disk let \(L(x)\) be the cusp logarithm or the local logarithm of \(P(x)-P(m)\) at a good prime, with derivative \(-1/(2y(x))\). Put
\[
 O=\frac{L(m+S)-L(m-S)}2,\qquad
 V=\frac{L(m+S)+L(m-S)-2L(m)}2.
\]
At the cusp places the word gives \(C L(m)+\Delta O+(a'+c')V=0\). For \(f(x)=x^3-D^2x\) the linear coefficient of \(L(m+u)\) is \(-1/(2y_0)\), and its quadratic coefficient is \(f'(m)/(8y_0^3)\). At an odd prime the coefficients before integration are integral, so a term of degree \(n\) evaluated at \(S\) has valuation at least \(ns-v_p(n)\). Therefore \(v_p(O)=s\). At 3, \(v_3(f'(m))=1\), and the even terms from degree four onward have valuation strictly above \(2s+1\). Hence \(v_3(V)=2s+1\).

At 2, \(s\ge3\), \(f'(m)\) is odd and \(v_2(O)=s-1,\ v_2(V)=2s-3\). For the tail, the dyadic valuation of \(\binom{-1/2}{k}\) is \(-2k+\operatorname{popcount}(k)\) for \(k>0\). Including the \(1/2\) and integration gives the bound \(n(s-2)+2-v_2(n)\) for degree \(n\ge2\). It beats the leading valuations for odd \(n\ge3\) and even \(n\ge4\). Also \(L(m)\) is a unit at both cusp places. Thus the minimum of the three term valuations occurs at least twice, with exactly two occurrences at 2 because three unit residues would sum to one.

For \(C=0\) the two finite valuations must agree. At 3,
\[
                 v_3(\Delta)=s+1+v_3(b')=s+1.
\]
Indeed \(3\mid\Delta,b'\) would imply \(3\mid a',c'\), contrary to primitivity. At 2, \(v_2(\Delta)=s-2+v_2(b')\) first forces both endpoints odd. One of \(v_2(a'+c'),v_2(c'-a')\) is then one, forcing \(v_2(b')=1\) and \(v_2(\Delta)=s-1\). The case \(b'=0,\ C=0\) is the excluded two-point equality. At an odd \(p\ge5\) with unit \(y_0\), \(v_p(V)=2s\) if \(f'(m)\) is a unit and \(v_p(V)\ge2s+1\) otherwise. This gives an extra digit at good critical residues \(D^2=3m^2\bmod p\). For shared odd primes \(p\ge5\), \(m\) is a unit and \(p\mid D\), so there is no extra digit there. These conclusions at good primes use formal differences, since \(C=0\) removes the constant term.

**Proved here, sharp local comparisons.** At any shared \(p\ge5\), take \(D=p,\ m=1\), word \((1,-(p+2),p+1)\), and \(S=pu\). After dividing the log equation by \(p^2u\), the reduction is affine linear with nonzero constant and linear coefficients. It has a unit root, giving \(v_p(S)=v_p(\Delta)=1\) with all nine cells local squares. At 2 take \(D=8,\ m=1\), word \((1,-6,5)\), and \(S=8u\). After dividing by \(16\) the equation modulo 2 is \(u+u^2=0\), with unit derivative at \(u=1\). It gives \(v_2(\Delta)=2=s-1\). The Taylor bounds above ensure convergence and higher-term divisibility in both examples.

**Proved here, cross-place sign restriction.** The reviewed \(\chi_{12}\) argument makes coefficients of magnitude \(1,3\) rigid when comparing the aligned signs at 2 and 3. It also applies to \(9,27\). At a prime of the root content of that row the scaled finite mark either has additive order \(p\ge5\), impossible for a power of 3, or has good reduction with order dividing the coefficient. In the latter case its order is divisible by 3. A multiple has order three, and its duplication identity forces \((3/p)=1\). Thus \(\chi_{12}\) of the row root content is one. All rigid coefficients keep their relative signs. [Reviewed content argument](../THEOREM.md#3-further-one-axis-estimates)

## 3. Whole-board residues and the odd-prime tightening

**Refereed elsewhere.** The input projection enumerates all normalized triples \((m,D,S)\) with every one of the nine \(m+iS+jD\) a square residue. In the projective chart modulo an odd prime, either \(m=1\), or \(m=0\) and the first nonzero step is scaled to one by a square. Thus the existence of the opposite ordinates is already represented by nine square conditions. All the cells lift by Hensel on the smooth all-unit charts. The rank of the opposite rational subgroup is a global requirement, and finite reduction alone does not determine it. [Original predicate review](../../reviews/squares-effective/REVIEW.md) · [One-axis projection](../effective/PART3.md#4-projected-local-sieve)

**Proved here, torsion degeneration.** At a good \(p\ge5\), suppose \(S\equiv0\) and the common reduction of the deficient marks is finite 2-torsion. Some column \(j_0\) contains the three vanishing roots \(u_i=\sqrt{m+iS+j_0D}\), and the other roots are units. Put \(T=(-j_0D,0)\), and divide the \(u_i\) by their smallest common power of \(p\). Their reductions form a nonzero vector \(v\) with \(v_-^2-2v_0^2+v_+^2=0\). Near the simple root the leading formal parameter of \(P_i-T\) is a common unit times \(u_i\), absorbing the ordinate signs in those roots. Since \(C\) is even, translating by \(T\) does not alter the relation. Its leading digit therefore gives \(\sum q_i v_i=0\), with the signs absorbed in \(v_i\). A line meets this projective conic over \(\mathbf F_p\) exactly when
\[
                        2(a^2+c^2)-b^2
\]
is a square, with zero allowed. Eliminating \(v_0\) if \(b\ne0\) gives the binary discriminant \(4b^2(2(a^2+c^2)-b^2)\). If \(b=0\) in the field, eliminating an endpoint gives the same square condition.

For \(p\equiv1\bmod4\) there is a collapsed torsion chart \((0,1,0)\). For \(p\equiv7\bmod8\) there is a chart \((1,1,0)\). The original projection accepts all profiles on these charts by parity. The new test retains the cone-compatible profiles there and replays the other charts for the rest. The extra digit at the good critical unit-ordinate residues applies even at \(p\equiv3\bmod8\), where the torsion shortcut is unavailable. A square discriminant gives a structural reason to retain a profile at every torsion-shortcut prime. Other profiles in the list have an allowed alternative chart whenever the shortcut fails. These are residue classes, with exact local families proved separately in §5.

**Exact computation with certificate.** The reviewed norm floor removes three earlier survivors. The small-prime log and sign tests reduce the menu to 18,941. The extra zero-sum digit alone, applied to the original mod-9 predicates before the norm floor and new log computation, removes **177**. The analogous zero-sum refinement at 2 removes no profile by itself on the old dyadic table. In particular \((1,4,5)\) can only use the aligned sum zero at 3. Its endpoint difference then has valuation one, against \(s+1\ge2\). This verifies that exclusion at all heights independently of the reported degree-81 equation. The odd replay removes 4,278 more, at \(5,7,13,101,103,109,149,151,269,277,317\). The list remains 14,663 at prime 947. [Counts by norm](counts-74.csv) · [Log](replay-74.out) · [Independent small-range reconstruction and full triadic count](crosscheck.out)

Selected cumulative counts

| Norm at most | Original survivors | After the small-prime tests | Final |
|---:|---:|---:|---:|
| 5 | 7 | 3 | 3 |
| 8 | 27 | 20 | 17 |
| 12 | 83 | 69 | 56 |
| 23 | 614 | 560 | 459 |
| 40 | 3,078 | 2,863 | 2,256 |
| 56 | 8,626 | 8,030 | 6,241 |
| 74 | 20,349 | 18,941 | 14,663 |

## 4. Effective per-profile size restrictions

**Refereed inputs and proved deduction.** Write \(W=a^2+b^2+c^2\) and \(\rho=H/\mu\) with \(H=\log e+\tfrac12\log2\), where \(\mu\) is the marked lattice minimum. The area bounds give \(N<2\rho/\sqrt3,\ W<3\rho^2\). The reviewed minimum bounds are
\[
 \mu\ge \tfrac14\log\big((b_n+1)^2+b_n^2\big),\qquad
 \mu\ge K_D,\qquad b_n=4n(6/\gcd(6,n))^2,\quad n=\operatorname{sf}(D).
\]
In each compatible parity class for \(v_2(D),v_3(D)\), let \(n_0=2^{v_2(D)\bmod2}3^{v_3(D)\bmod2}\) and \(b_0=4n_0(6/n_0)^2\). This gives \(b_n\ge b_0\). If the residue gives lower \(D\)-valuations \(d_2,d_3\), one has \(\mu\ge\tfrac12\log(2^{d_2}3^{d_3})\). Minimize
\[
 A=\max\big((b_0+1)^2+b_0^2,(2^{d_2}3^{d_3})^2\big)
\]
across the compatible small-prime residue classes. With
\(R=\max(\lfloor1000\sqrt3 N/2\rfloor,\lfloor1000\sqrt{W/3}\rfloor)\),
any board satisfies \((2e^2)^{2000}>A^R\). The CSV records the least integer satisfying this and \(e\ge65\). This is a certified lower bound. It is \(1525\) for each of the three norm-five profiles. For norm 74 the recorded floors range from approximately \(1.54\cdot10^{49}\) to \(2.03\cdot10^{56}\). As a conditional comparison, any estimate \(N\le \alpha\log e+\gamma\) gives \(\log e\ge(N-\gamma)/\alpha\). The query accepts rational parameters, including \(1.34,0.5\). The tentative coefficients do not enter the certificate. Already \(b_n\ge24\) gives \(N<8(\log e+\tfrac12\log2)/(\sqrt3\log1201)\), independently explaining the scale of the strengthened coefficient bound in the parallel height report. [Minimum and area bounds](../THEOREM.md#3-further-one-axis-estimates) · [Review](../../reviews/squares-theorem/REVIEW.md#5-3-dependencies-and-the-two-one-axis-facts)

**Proved here, opposite content split.** Let \(F=S/\prod_j g'_j=\exp(2K_S)>e^{23/50}\). At a shared odd prime the \(F\)-exponent is at most \(v_p(C)\) for nonzero \(C\), or \(v_p(\Delta)\) for zero \(C\), in the locally aligned word. At 2 subtract two from the \(F\)-exponent before charging it to \(C/2\) or \(\Delta\). The same odd-prime budget applies to a good prime dividing \(S\) at a finite torsion reduction. Indeed if \(\beta=v_p(y_0)>0\), there is positive \(F\)-exponent only for \(s>2\beta\), and the exponent is \(s-2\beta\). Translating by the reduced finite 2-torsion point gives depth \(\beta\) for \(2P_0\), while \(P_i-P_0\) have depth \(s-\beta\). For \(C\ne0\) the exact relation bounds \(s-2\beta\) by \(v_p(C)\). For \(C=0\) the first secant term modulo \(p^{2s-3\beta}\) gives \(v_p(\Delta)\ge s-2\beta\). Splitting primes among the four locally aligned words gives the combined bound
\[
        F_{\rm nonunit} \le
        4\prod_{\epsilon}\begin{cases}
                |C_\epsilon/2|& C_\epsilon\ne0,\\
                |\Delta_\epsilon|&C_\epsilon=0 .
                \end{cases}
\]
Here \(F_{\rm nonunit}\) includes shared primes and the good finite-torsion primes. All other contributing primes are good with unit central ordinate, and their full \(p^{v_p(S)}\) contributes. The CSV gives integer lower bounds for \(F\) and for this remaining unit-ordinate product. [Reviewed shared-prime argument](../THEOREM.md#3-further-one-axis-estimates) · [Good-prime secant depths](../../reviews/prior-squares/REVIEW.md#43-local-terms-from-the-integral-physical-model)

## 5. Exact local mixed-rank families for the residual words

**Proved here.** For every retained profile the table specifies a good prime \(p\), a residue \(d\ne0\), a nonzero ordinate \(y\) on \(E_d\) at \(x=1\), and an orientation \((a',b',c')\). All three of \(1-d,1,1+d\) are nonzero squares. The finite-group order of \((1,y)\) divides \(C=a'+b'+c'\), with \(p\nmid C\), and the witnesses have \(\Delta\ne0\) and \(3-d^2\not\equiv0\bmod p\). The orientation is all positive when the endpoint magnitudes differ. For equal endpoint magnitudes the third coefficient is negated. Every order and sign condition is checked independently. The primes here may lie above the sieve cutoff, since they establish existence of local families.

Set \(m=1\) and choose compatible square-root branches near \(D=d,\ S=0\). The parameter of \(\sum c_i'P_i\) at the identity defines a smooth local equation. Normalize the \(D\)-curve to \(E:y^2=x^3-x\) using an analytic choice of \(\sqrt D\) in an extension. The \(D\)-derivative on the special fibre is a unit multiple of \(-C/D^2\), by the invariant differential at the common point of nonzero ordinate. The equation gives an exact \(p\)-adic analytic solution \(D=D(S)\) over \(\mathbf Q_p\) near zero, with
\[
                        D'(0)=D(0)\Delta/C.
\]
The nine roots are analytic over \(\mathbf Q_p\). All entries are distinct at nonzero sufficiently small \(S\), and the opposite common depth is \(v_p(S)\log p/2\).

The opposite rank is generically three on this family. Write \(d_0=D(0)\), \(d_1=D'(0)\) and \(M_j=1+jD(S)\). On the fixed model the formal logarithms of the opposite marks, divided by \(-\sqrt S\), are
\[
                M_j^{-1/2}+\frac{S^2}{10}M_j^{-5/2}+O(S^4).
\]
Indeed the parameter contributes \(S^2/2\) after normalization by \(M_j\). The \(-2z^5/5\) term of the fixed formal log changes this to \(S^2/10\). To compute the determinant of their value, first derivative and second derivative at zero, multiply column \(j\) by \((1+jd_0)^{5/2}\). Subtract \(D''(0)/d_1\) times the first derivative row from the second. The three rows then have entries \((1+jd_0)^2,\ -jd_1(1+jd_0)/2,\ 3j^2d_1^2/4+1/5\). Their determinant is \(-d_1(d_0^2/5+3d_1^2/4)\). It is nonzero because \(d_1/d_0=\Delta/C\) is a nonzero rational, whose square cannot be \(-4/15\).

On the deficient axis subtract the common torsion specialization before taking logarithms. For \(X_i=(1+iS)/D(S)\), their first derivative row is affine in \(i\) with nonzero linear term. Their second derivative row has a nonzero quadratic term from the derivative of \(1/(2Y(X))\) at \(X=1/d_0\). The condition \(3-d^2\ne0\bmod p\) certifies this term. The two rows are independent, with common annihilator the line of the assigned relation. Each extra integer word on either axis would therefore be a nontrivial analytic zero condition. On a smaller closed disk it has finitely many zeros, and countably many extra words cannot exhaust an open subset. Thus the local ranks are exactly \((2,3)\) at some points of every sufficiently large depth at the designated prime. This witness by itself concerns one prime per profile.

**Proved here, exact small-prime families for a subset.** The exact cusp pair field records a sufficient Hensel test for exact local nine-square families at both \(2\) and \(3\). At 3 take an aligned word with \(v_3(C)=s\ge1,\ v_3(\Delta)=0\), and at 2 take \(v_2(C)=s-1\ge2,\ v_2(\Delta)=0\). Fix \(D\) in \(3\mathbf Z_3\) or \(8\mathbf Z_2\) and substitute \(S=p^s u\). Divide the log equation by \(p^{v_p(C)}\). Section 2 gives a nonconstant affine linear function of \(u\) modulo \(p\), with a unit root. Hensel gives an exact solution with every cell a local square. The recorded pair of orientations is also compatible with the rigid signs. The checker records such pairs for 11,072 profiles, including all three at norm five. For profiles without a recorded pair the small-place evidence is the sieve's finite necessary tests.

**Proved here, an infinite family with exact mixed ranks at every place.** For \(k^2-2n^2=-1,\ n>1\), use the profile \((0,n,1)\). The positive solutions include \((k,n)=(7,5),(41,29),(239,169),\ldots\). Let \(R_n(x)=x([n]P)\) on \(y^2=x^3-x\). In the \(m=1\) chart put \(S(D)=D R_n(1/D)-1\), imposing the two-mark relation up to sign. At \(D=0\) the limiting value \(S_0=n^{-2}-1\) gives the rational boundary board with rows \(k^2,n^2,1\) after scaling by \(n^2\). The graph is smooth at zero and the nine square roots there are nonzero rationals. Adjoining them is étale there. Each completion has an open arc of local boards. Nonzero sufficiently small \(D\) gives distinct entries, and at the real place all entries are positive. Endpoint reversal recovers the positive-step convention.

The ranks can be checked with the same logarithms. On the fixed curve \(x=\lambda^{-2}+\lambda^2/5+O(\lambda^6)\) in the invariant log parameter, so
\[
               S(D)=S_0+(n^2-n^{-2})D^2/5+O(D^4).
\]
On the deficient axis the logs of \(P_0,P_-\), divided by their common \(\sqrt D\), have nonconstant ratio. With \(l=2-n^{-2}\), the coefficient of \(D^2\) in the \(P_-\) log divided by the \(P_0\) log is \(l^{-5/2}(n^2+n^{-2}-2)/5\ne0\), by applying \(M^{-1/2}+D^2M^{-5/2}/10\) to \(M=1-S(D)\) and \(M=1\). On the opposite axis the common boundary mark has abscissa \(n^2\) on the constant boundary twist and comes from \(k^2,n^2,1\). It is a nonzero rational double, hence nontorsion in every completion. An identically zero word on this arc must have sum zero. Its first derivative forces endpoint difference zero. Its second derivative forces endpoint sum zero because \(S'(0)=0\) and \(3-S_0^2\ne0\). The countable exceptional-word argument gives local boards of ranks exactly \((2,3)\) arbitrarily close to the boundary at each place. The first two Pell profiles occur in the bound-74 list. The local-point construction is also given in the parallel curve report. [Parallel curve report and descent](../profile-curves/REPORT.md#4-an-infinite-obstruction-to-any-single-place-sieve)

**Related, awaiting independent review.** The height report's fixed-twist slice on \(E_{4896}\) supplies profiles \((0,q,1)\) with \(q\) varying to satisfy any prescribed finite set of primes. Its additional feature is the control of the height and opposite depth on that fixed slice. The Pell result here holds for each listed Pell coefficient at all places separately. The designated-prime families apply to every residual profile and force arbitrarily large depth at the specified good prime. [Fixed-twist construction](../sector23/PART2.md)

**Open global step.** The exact families supply arbitrarily large good-prime contributions to \(F\) even after including the opposite rank condition locally. Height floors still only raise the minimum permitted \(F\). A finite list of projected residue classes at other primes cannot by itself turn these lower bounds into a contradiction. For instance, for fixed finite-precision residue choices and an arbitrarily deep admitted good-prime residue, CRT gives triples satisfying those congruences with \(e\asymp p^{k+1}\) and both steps of order \(e^{3/2}\), while \(p^k>e^{23/50}\) for large \(k\). The CRT representatives need only meet the congruences. Integer square cells and the exact global relation are the missing coupling. In particular no uniform upper bound for the product of these good prime powers in the denominators of the short central multiples follows from the present tests. The subpower count is compatible with a nonempty residual arithmetic locus. [Refereed mixed-sector count](../../reviews/squares-sector23/REVIEW.md) · [Existing denominator obstruction](../../reviews/prior-squares/REVIEW.md#44-support-denominators-and-descent-caps)

## 6. The first curves and the replay

**Proved here given the census.** The smallest residual layer has exactly three curves to test. Write \(X=m/D,\ T=S/D\) and evaluate the division maps on \(y^2=x^3-x\). For \((0,5,1)\) the projected equation is \(x([5]P_0)=X+T\). For \((2,3,5)\) and \((2,5,3)\) let \(u,v,w\) be the multiplied abscissae at \(X-T,X,X+T\) in the indicated order. They satisfy
\[
                    (uv+uw+vw+1)^2=4uvw(u+v+w).
\]
This follows from the three intersections of a line with \(y^2=x^3-x\), including tangent multiplicities. Clear denominators and keep the positive distinct locus where all nine ratios \((m+iS+jD)/m\) are rational squares. This specifies the first three exact-word problems without fixing a twist class. A proof for this layer does not bound the unknown norm tail. The parallel curve report gives a candidate genus-two descent over \(\mathbf Q(\sqrt2)\) for \(051\) and genus-25 quotients for the other two. These parallel results remain outside the certificate here. [Parallel curve report](../profile-curves/REPORT.md)

**Exact computation with certificate.** The residual CSV lists profiles in norm order with lexicographic ties. The small-chart witness stores the orientation number, parity of the \(D\)-valuation and step residues at 2, followed by the same four entries at 3. Orientations are numbered \(0,1,2,3\) for endpoint signs \(++,-+,+-,--\). The failed-cone mask uses the odd-prime order printed by the replay, with zero bits at primes without the old torsion shortcut. A set bit means the profile needed a different chart at that prime. Full necessary residue sets are available by query. The independent replay reconstructs all small-prime survivors through norm 12 by direct integration and root enumeration, cross-checks the odd charts and the conic by its coefficient line at the listed sample primes, and independently verifies all good-prime family witnesses. [Generator and checker](profile_sieve.py) · [Independent implementation](crosscheck.py)

~~~sh
nice -n 19 python -B profile_sieve.py --write
nice -n 19 python -B profile_sieve.py --check
nice -n 19 python -B crosscheck.py
nice -n 19 python -B profile_sieve.py --residues 0 5 1 5
nice -n 19 python -B profile_sieve.py --conditional-height 0 5 1 1.34 0.5
~~~
