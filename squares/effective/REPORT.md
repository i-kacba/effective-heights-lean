# Bounded relations on the two square axes

**Refereed exact finite theorem.** There is no magic square of nine distinct positive squares with marked ranks \((2,2)\) and primitive relation max norms at most **40** on both axes. Both axes may have the same quadratic twist class. The sector has joint Gaussian rank at most \(4\) for six marks, and exactly \(4\) for distinct classes. The certificate uses simultaneous reductions of a board and its two relations. Characteristic-zero computations below give explicit relation curves and a smaller independent intersection census. [Sieve referee](../../reviews/squares-effective/REVIEW.md) · [Final theorem](../THEOREM.md)

## Relation coefficients and the favourable regime

Write the board as \(m+iS+jD\) with \(m=e^2>|D|+|S|\). Use positive step magnitudes when computing heights and use signed steps when reversing endpoints. The three marks on \(E_D:y^2=x^3-D^2x\) have abscissae \(M_i=m+iS\). They are doubles of rational points on the same curve. On the squarefree model \(E_n\) with \(|D|=nk^2\), the entire rational torsion group consists of the four points of order dividing two. If a double is torsion then its half is torsion, so the double is \(O\). Thus the marked subgroup is torsion-free. In rank two its integer relation kernel is saturated of rank one. Its primitive row \(\lambda=(\lambda_-,\lambda_0,\lambda_+)\) is unique up to sign, and any relation modulo torsion is an exact relation in the group. A change of point signs changes the corresponding coefficient signs. [Heard, Lemma 2.1](https://github.com/rheard/magic-squares-rank-one/blob/main/paper/rank1-exclusion.pdf)

Let \(g_i=\gcd(|D|,M_i)\) and \(K^{\rm fin}=\tfrac12\log(|D|/\operatorname{lcm}_i g_i)\). The axis height calculation and lattice argument give
\[
H=\tfrac12\max_i\log\frac{M_i+|D|}{g_i},\qquad
\mu_0=\max\{4L_{\rm VY}(n),\tfrac12\log K_n,K^{\rm fin}\},
\qquad
\|\lambda\|_\infty<\frac{2H}{\sqrt3\,\mu_0}.
\]
Here \(L_{\rm VY}(n)=\frac18\log n+\frac9{16}\log 2\) for odd \(n\), and \(\frac18\log n+\frac5{16}\log 2\) for even \(n\). The bound of the same owner's earlier attack uses \(K_n=\sqrt{(b_n+1)^2+b_n^2}\), \(b_n=4n(6/\gcd(6,n))^2\). The factors of four in the Lang floors come from halving the marked subgroup. The remaining minimum \(K^{\rm fin}\) comes from formal-group closure at every prime with a common pole. For the coefficient bound, choose a pair of maximum area in the height metric. The three signed minors divided by their common integer content give the primitive relation. The covolume of the generated rank-two lattice is at least \(\sqrt3\,\mu_0/2\) by Hermite, while each numerator area is strictly less than \(H\). Thus the integer bound \(B(e,n,K^{\rm fin})\) is the ceiling of the displayed upper bound minus one. [Axis height proof and normalization](../REPORT.md#4-rank-and-programme-b) · [Voutier–Yabuta, Lemma 2.2](https://arxiv.org/abs/1009.0872)

Call an axis favourable at \(\delta>0\) when
\[
\max\{\tfrac12\log n,K^{\rm fin}\}\ge\delta\log e.
\]
Equivalently \(n\ge e^{2\delta}\) or \(|D|/\operatorname{lcm}_i g_i\ge e^{2\delta}\). Positivity gives \(H<\log e+\tfrac12\log 2\). Without any height threshold from the earlier attack one can use \(e\ge19\). Indeed all primitive roots are odd and prime to three, so the ninth distinct positive root is at least \(25\). All cells are less than \(2e^2\). This gives \(B_{\rm fav}=\lceil 1.291/\delta\rceil-1\), rounded outward. With the earlier rank-two cutoff \(2e^2>K_n^7\), \(b_n\ge24\) gives the sharper \(B_{\rm fav}=\lceil 1.188/\delta\rceil-1\). The exact constant before outward rounding is
\[
\frac2{\sqrt3}\left(1+\frac{\log 2}{7\log\sqrt{1201}-\log 2}\right)<1.188.
\]
When favourability comes from the step class alone, the positive additive term of \(4L_{\rm VY}\) absorbs the \(\frac12\log 2\) in \(H\). In the only possible range \(0<\delta<1\) this gives \(B_{\rm class}=\lceil 2/(\sqrt3\delta)\rceil-1\). [Earlier cutoff and evidence scope](../../reviews/prior-squares/REVIEW.md#43-local-terms-from-the-integral-physical-model)

| \(\delta\) | Either test, elementary height floor | Either test, earlier rank-two floor | Step class alone |
| ---: | ---: | ---: | ---: |
| \(1/50\) | 64 | 59 | 57 |
| \(1/40\) | 51 | 47 | 46 |
| \(1/35\) | 45 | 41 | 40 |
| \(1/34\) | 43 | 40 | 39 |
| \(1/32\) | 41 | 38 | 36 |
| \(1/31\) | 40 | 36 | 35 |
| \(1/30\) | 38 | 35 | 34 |
| \(1/24\) | 30 | 28 | 27 |
| \(1/20\) | 25 | 23 | 23 |
| \(1/16\) | 20 | 19 | 18 |
| \(1/12\) | 15 | 14 | 13 |
| \(1/10\) | 12 | 11 | 11 |
| \(1/8\) | 10 | 9 | 9 |
| \(1/5\) | 6 | 5 | 5 |
| \(1/4\) | 5 | 4 | 4 |

## Exact local sieve

**Written reduction.** Primitivity gives \(\gcd(m,D,S)=1\). Any progression of square residues modulo four or modulo three is constant. Thus the roots are odd and prime to three, and \(24\mid D,S\). At every prime \(p\equiv3\bmod4\) the center is a unit. If \(p\mid m\), opposite cells have negatives of each other's residues, and \(-1\) nonsquare forces all nine residues to vanish, contradicting primitivity. At every odd prime with unit center normalize \(m=1\) by scaling with the square \(e^{-2}\) in abscissae and \(e^{-3}\) in ordinates. When the center vanishes modulo a prime \(p\equiv1\bmod4\), the pair of steps is nonzero and any nonzero step residue is a square because it is itself a cell residue. Normalize \(D=1\) if nonzero, or \(S=1\) otherwise. Testing all pairs \(d,s\) in the resulting residue chart covers all primitive boards.

If \(p\nmid D\), reduce the three points in the smooth elliptic group and test \(\sum_i[\lambda_i]\bar P_i=O\) directly. Candidate ordinates are the roots of \(\bar M_i(\bar M_i^2-\bar D^2)\). If \(p\mid D\) and all three \(M_i\) are units, use the additive cusp with coordinate \(\tau=-x/y\). If \(p\mid D\) and a middle \(M_i\) vanishes, at most one does. Put \(c^2=\gcd(|D|,M_i)\), the square of that line's root content. Scale by \(x/c^2,y/c^3\). The other two points become poles, while the point on line \(i\) reduces to a finite smooth point. If \(p\mid D/c^2\), that point has order \(p\) on the cusp. Otherwise it is a finite double in good reduction, so its order is a nontrivial divisor of \(\#E_{D/c^2}(\mathbf F_p)/4\). There are at most two such cardinalities, indexed by the square class of \(D/c^2\bmod p\). This gives a necessary order-divisibility test on \(|\lambda_i|\) even in the singular branch, without guessing a lift.

If \(p\mid S\), all the marks on that axis have equal abscissa modulo \(p\). For any smooth common finite reduction with unit ordinate, choose signs so the ordinates agree modulo \(p\), or modulo four at \(p=2\). Here and below choose coefficients accordingly. Write \(C=\lambda_-+\lambda_0+\lambda_+\), \(\Delta=\lambda_+-\lambda_-\), and \(s_p=v_p(S)\). The secant \(P_i-P_0\) has slope \((y_i+y_0)/(iS)\). For odd \(p\) its formal parameter is \(iS/(2y_0)\bmod p^{2s_p}\). At two it is \(iS/(2y_0)\bmod 2^{2s_p-3}\), because \(v_2(y_i+y_0)=1\), \(v_2(y_i-y_0)\ge s_p-1\), and the secant parameter differs from inverse slope by a term of valuation at least \(3(s_p-1)\). Formal addition then gives
\[
C=0\Longrightarrow
\begin{cases}
p^{s_p}\mid\Delta & (p\text{ odd}),\\
2^{s_p-2}\mid\Delta & (p=2).
\end{cases}
\]
If also \(p\mid D\), the smooth cusp law holds mod \(p^2\) and \([p]P_0\) has exact formal depth one. Multiplying further by \(p\) raises positive depth by one, since the formal series is \(pT+O(T^3)\). Thus \(p^{s_p}\mid C\) at shared odd primes and \(2^{s_p-1}\mid C\) at two. At a good prime the script uses only the first-digit \(C=0\) implication and the actual reduced group equation. At two the cusp law holds modulo \(64\); the unit ordinates mod \(64\) come from the square roots of their squares mod \(128\), which reduce to exactly two opposite choices. At three the cusp law holds modulo \(9\).

Each axis profile is a primitive triple of nonnegative magnitudes, with the left endpoint magnitude at most the right one. Independently reversing the two additive axes permits this restriction. Each local test allows independent signs on the endpoints relative to the center, enlarging the possible set safely. A residue pair \((d,s)\) supplies a Cartesian product of allowed profiles for the first axis and the transpose for the second. Taking the union over residue pairs and the intersection over places gives a necessary joint condition. This is a finite calculation in ordinary integers and finite fields, including when both axes have the same twist class.

### Three preliminary exclusions and previous checks

- The magnitudes \((0,1,1)\) would identify the abscissae of two distinct marks.
- For \((1,1,2)\) write the oriented points as \(P-Q,P,P+Q\) with distinct finite abscissae and \(P,Q\) doubles. Put \(u=x(P),v=x(Q),z=v/u,k=D/u\). Then \(z\) is a nonzero rational square, and \(1\pm k\) squares force \(v_3(k)>0\). The chord formulas give \(z(3-k^2)=1+k^2\) if the group midpoint is also the abscissa midpoint, yielding \(v_3(z)=-1\). If a group endpoint is the abscissa midpoint, the formulas give \([z(3-k^2)-(1+k^2)]^2=36z(1-k^2)(z^2-k^2)\). For integral \(z\) at three the valuations are zero and positive. For \(h=v_3(z)\le-2\) even they are \(2h+2\) and \(3h+2\). This reproduces the signed group-progression obstruction. [MagicNumbers, *All orderings of an elliptic group progression*](https://labs.ofertiber.com/magic-square/research.html?doc=research%2Fvaluation-complement-20260909%2FGROUP_PROGRESSION.md)
- For \((1,2,3)\), the order argument on a line of nontrivial root content forces content one for coefficient \(1\). A prime dividing the content of the line of magnitude \(3\) is at least five. Its reduction has order three, hence is good and satisfies \(3x^4-6d^2x^2-d^4=0\bmod p\). Then \((d^2+3x^2)^2=12x^4\) and \(p\equiv\pm1\bmod12\). The residue character \(\chi_{12}\) of each physical ordinate equals that of its line content: a primitive progression is parametrized by \(w=r^2+s^2,\ x,y=|r^2-s^2\pm2rs|\), and its signed product with \(w\) is \(1\bmod12\) for coprime \(r,s\) of opposite parity, with \(r\) taken odd. This follows by reduction mod \(3,4\), and \(\chi_{12}(-1)=1\). The relative orientations at two and three therefore agree between the lines of magnitudes one and three. The script exhausts the remaining sign cases: at three all signs must agree, since a zero sum has endpoint difference indivisible by three, and then the simultaneous orientations at two cannot give a sum divisible by four. This reproduces the same owner's earlier result.

The script separately reproduces the earlier exclusions of \((1,2,5)\) and \((3,4,5)\) without assuming a relation on the other axis. Modulo \(19\) the former requires middle coefficient \(1\) and fails modulo \(9\). The latter requires middle coefficient \(4\) or \(5\) and fails modulo \(43\). The joint certificate then handles the other profiles simultaneously. All preliminary exclusions apply at every height. [Earlier local results and Lean scope](../../reviews/prior-squares/REVIEW.md#43-local-terms-from-the-integral-physical-model)

### Certificate outcome

**Exact certificate.** At bound \(40\), the program reaches zero after \(p=587\). It reports the following counts of surviving ordered profile pairs at selected places.

| Last constraint | Pairs |
| --- | ---: |
| \(64\) | 51,380,224 |
| \(9\) | 28,249,225 |
| \(19\) | 7,394,300 |
| \(43\) | 2,895,838 |
| \(307\) | 646 |
| \(499\) | 20 |
| \(523\) | 12 |
| \(563\) | 4 |
| \(571\) | 2 |
| \(587\) | 0 |

`sieve.py` records every prime used. The result holds on the whole primitive-board locus, including anomalous points, and the reductions do not assume the two step classes are distinct.

**Favourable corollary.** For a putative \((2,2)\) board, both axes cannot be favourable at \(\delta\ge1.188/41\) using the prior seventh-power cutoff, or at \(\delta\ge1.291/41\) using only the elementary center floor. For the class-only test the threshold is \(2/(41\sqrt3)\). In particular \(\delta=3/100\) works with the earlier cutoff. At least one axis must then have both \(n<e^{3/50}\) and \(|D|/\operatorname{lcm}_i g_i<e^{3/50}\). At any height at least one primitive relation has a coefficient of magnitude at least \(41\).

~~~sh
nice -n 19 python3 -B squares/effective/sieve.py 40
~~~

The implemented procedure is finite and exact. The result is a statement about rational primitive boards with the two marked relations. Over \(\overline{\mathbf Q}\) the relation curves need not have empty intersection.

## Characteristic-zero relation curves and intersections

For each \(k\ge1\) let \(x([k]P)=A_k(X)/B_k(X)\) in lowest terms on \(E:Y^2=X^3-X\), with homogeneous versions of common degree \(k^2\). Use \([1:0]\) for \(k=0\). These are computed by PARI's division polynomials. On the rational center chart \(d=D/m,s=S/m\), substitute \([1+i s:d]\) for the \(i\)-th axis abscissa. Let \([a:A],[b:B],[c:C]\) be the three resulting abscissae after applying the three multiples. The Kummer equation is
\[
(a b C+a B c+A b c+A B C)^2-4(a B C+A b C+A B c)abc=0 .
\]
For three finite abscissae the equation is equivalent over an algebraic closure to a sign choice with zero sum. A line \(Y=\ell X+v\) through those points has intersection polynomial \(X^3-\ell^2X^2-(1+2\ell v)X-v^2\). Eliminating \(\ell,v\) from its three symmetric coefficients gives the formula, and conversely those coefficients admit a choice of \(\ell,v\), including the repeated-root cases. If exactly one coordinate is infinite, the equation is equality of the other abscissae. It fails when exactly two are infinite and holds when all three are infinite. Physical doubles of positive distinct abscissae are nontorsion, so nonzero multipliers never specialize to infinity on a physical board.

This gives an equation for the base image \(C_\lambda\). Factor it over \(\mathbf Q\) and remove the factors supported on \(d=0\), \(s=0\), cell zeros, or repeated cells on \(d=\pm s,d=\pm2s,2d=\pm s\). For a pair replace \((d,s)\) by \((s,d)\) in the second equation. The script reports any shared factor explicitly. The residual rational intersections are determined completely by a resultant in \(s\), all its rational roots \(d\), and the gcd of the two specialized polynomials in \(s\). This procedure needs no approximation to complex roots. Eligibility for a primitive board is an exact rational square test of all nine positive distinct numbers \(1+i s+j d\). Clearing root denominators and dividing their gcd gives the primitive representative. A point on only one projected curve can have ordinates over distinct fields and is not certified to realize the rational relation.

**Exact computations.** Before any local profile pruning, there are 12 primitive magnitude profiles through norm two up to endpoint reversal. The following table gives all their nonboundary factors. Each listed factor is absolutely irreducible. The search through projective height \(24\) in the nonzero distinct base chart found no rational points on these factors, allowing both signs of the steps.

| Profiles | Degree and multiplicity | Geometric genus |
| --- | --- | ---: |
| \((0,0,1),(0,1,0),(0,1,1),(1,0,1)\) | none | — |
| \((0,1,2),(0,2,1),(1,0,2)\) | \(4\), multiplicity \(2\) | 0 |
| \((1,1,1)\) | \(4\), multiplicity \(1\) | 1 |
| \((1,1,2)\) | \(9\), multiplicity \(1\) | 4 |
| \((1,2,1)\) | \(8\), multiplicity \(1\) | 3 |
| \((1,2,2),(2,1,2)\) | \(16\), multiplicity \(1\) | 9 |

The 78 unordered pairs of these profiles have no isolated open rational intersection. The sole common nonboundary factor occurs for \((1,1,1)\) against itself.

The 28 unordered pairs through norm three that pass the initial mod-\(2\) and mod-\(3\) profile test have no open rational intersection and no common nonboundary factor. This is a characteristic-zero check independent of the later local-prime eliminations. The sign-unrestricted base search through height \(24\) also found no open rational point on any of these factors. For norm four the table covers every profile passing those initial tests. The rational-point search in the positive distinct base chart through projective height \(32\) gives the empty list for each profile. This is a finite-height search, independent of the exact intersection check.

| Ordered magnitudes with endpoints up to reversal | Nonboundary \(\mathbf Q\)-factor degree | Genus where computed |
| --- | ---: | ---: |
| \((0,1,1),(1,0,1)\) | none | — |
| \((1,1,2)\) | 9 | 4 |
| \((1,2,1)\) | 8 | 3 |
| \((1,2,3),(1,3,2),(2,1,3)\) | 25 | 16 |
| \((1,1,4),(1,4,1)\) | 34 | 21 |
| \((1,3,4),(1,4,3),(3,1,4)\) | 49 | — |

Every nonboundary factor in the second table has multiplicity one. Absolute irreducibility was also checked for the five factors through norm three. A dash in the genus column for a nonempty curve indicates no completed exact genus calculation. The norm-four pair run did not finish in the local time cap, so its counts are excluded from the complete census.

As a control involving a common component, the \((1,1,1)\) profile gives the same quartic on both axes. With \(r=1/d,\ t=s/d\), its equation is \(3r^4-6r^2(t^2+1)-(t^2-1)^2=0\). This agrees with the quartic identified in the exceptional-curve track. Its relation profile has odd coefficient sum, so it is absent from the physical calculation already at two.

The characteristic-zero checks use `curves.py` with cypari2 and python-flint. The optional genus and absolute-factor checks also use Singular.

~~~sh
nice -n 19 python -B squares/effective/curves.py --mode all --bound 2 --height 24 --base-box --intersect --singular Singular --absolute
nice -n 19 python -B squares/effective/curves.py --bound 3 --height 24 --base-box --intersect
nice -n 19 python -B squares/effective/curves.py --bound 4 --height 32
nice -n 19 python -B squares/effective/curves.py --select 1,1,2 1,2,1 1,2,3 1,3,2 2,1,3 1,1,4 1,4,1 --singular Singular --absolute --singular-timeout 90
~~~

The `--equations` option prints the exact plane factors. For larger bounds the degree before removing factors is at most \(2\sum_i\lambda_i^2\). Computing all genera and all unrestricted characteristic-zero intersections through the full modular threshold would require many large elimination jobs. The local certificate already excludes every physical lift in that range. The next characteristic-zero job should restrict to the first surviving profile pairs at the specified local prime cap. Stage the two Python scripts together as slot inputs and run `curves.py --select a,b,c d,e,f --intersect` for one surviving pair per job. For the first unfinished degree-34 and degree-49 pair, the slot command is `../../env/bin/python -B ../../inputs/curves.py --select 1,1,4 1,3,4 --intersect`. This uses PARI and python-flint and prints exact rational intersections and common factors. A genus calculation uses Singular and is a separate step. Larger jobs should retain factored equations and stop before expanding all pair combinations. [Independent exceptional-curve track](../exceptional/)

## Remaining regime and the eight-mark variant

**Prior written results.** For primitive center root at most \(E\), the same owner's earlier attack bounds the number of boards with a rank-two axis by \(o(E^{2/7})\). Its support theorem forces each step of a \((2,2)\) board to have a squared prime factor absent from the other, and gives height bounds under additional support or denominator restrictions. They leave the center unbounded in the general small-class, small-common-depth regime. The unresolved regime after this certificate requires at least one axis whose step class and common pole scale are both small relative to \(e\). For example the cutoff at \(\delta=3/100\) forces \(|D|/\operatorname{lcm}_i g_i<e^{3/50}\) on at least one axis. A nontrivial central square progression has \(|D|>e^{3/2}\). Write its roots as \(e-u,e,e+v\) with \(u,v>0\). Then \(u>v\), \(u^2+v^2=2e(u-v)\), and \(|D|=u(2e-u)>eu\ge e^{3/2}\). Hence \(\operatorname{lcm}_i g_i>e^{36/25}\), so the largest line root content \(\max_i\sqrt{g_i}\) exceeds \(e^{6/25}\). An unconditional exclusion requires a constraint on this large-content regime or a bound on the remaining intersections.

One further residue constraint follows by coupling the two axes. Suppose \(p\ge5\) divides the content of line \(i\) of the \(D\)-step axis, with content valuation \(u\). Primitivity gives \(p\nmid S\). Put \(z=-iS\) and let \(T=(z,0)\in E_S[2]\). All three opposite marks reduce to \(T\). If \(G=f'_S(z)\), \(f_S(x)=x^3-S^2x\), then translation by \(T\) gives \(x'=z+G/(x-z)\) and \(y'=-Gy/(x-z)^2\). Therefore the formal parameters of the translated marks, divided by \(p^u\), are congruent to the three roots of the \(i\)-th line divided by \(p^u\), up to signs and a common nonzero factor. Indeed on every opposite line the other two square roots multiply to a unit with square \(G\bmod p\). Since the opposite relation has even coefficient sum, translation by \(T\) preserves the relation. Its leading digit gives a signed linear equation among the three roots of the scaled line modulo \(p\). This imposes simultaneously the conic \(a^2+c^2=2b^2\), that linear equation, and the order-divisibility condition on \((b^2,abc)\) from the singular-branch test. This is a written extra constraint for future coefficient pairs. The stated cutoff does not assume it. [Prior review](../../reviews/prior-squares/REVIEW.md#44-support-denominators-and-descent-caps)

**Outline for eight marks.** The exceptional-curve track independently obtained \(s_0=2\) by a written proof. Thus the classical range on the ordinary open is joint Gaussian rank at most \(8-s_0=6\). With four distinct step classes the two diagonal marks are nontorsion and this is exactly the two-rank-two axis condition. The certificate then applies directly. When classes coincide, group all marks of each step class on one rational twist. The Gaussian rank equals the sum of ranks of the rational blocks. Total rank at most six yields at least two independent integer relations, possibly involving diagonal and opposite-axis marks. In a block with \(N\) marks and rank \(r\), the maximum-volume argument gives \(N-r\) independent relations with max norms at most \((\gamma_r H/\mu)^{r/2}\). The same Lang floor for doubles applies there and the common-pole minimum is taken over every point of the block. The diagonal marks also satisfy \(H<\log e+\tfrac12\log 2\). With a favourable bound on the deficient blocks this gives finite relation families. Multi-point addition on the eight-mark cover then replaces the ternary Kummer equation. Exact elimination must retain common components and the twist-class equalities. The present finite certificate treats the two separate rank-two axis relations only. [Refereed six-mark statement](../../reviews/squares-index/REVIEW.md#7-safe-statement) · [Eight-mark index](../exceptional/REPORT.md#1-six-and-eight-marks)

## Lean candidates

1. A primitive board modulo an odd prime has one of the normalized square residue arrays used by the sieve. If a step vanishes along with one middle, dividing by the squared line content sends the other marks to the formal group and forces the finite smooth point's order to divide that coefficient.
2. On the smooth cusp modulo \(64\) and \(9\), the additive parameter and aligned secants give the stated divisibility of \(C,\Delta\) under the exact depth hypotheses. For good odd reduction and vanishing \(C\), the first secant digit gives \(p\mid\Delta\).
3. Given the elementary prime predicates, verify the empty joint bit-matrix with a finite Lean enumeration. Treat the signed small-profile exclusions as named lemmas.
4. Prove the ternary Kummer identity by polynomial expansion and the homogeneous infinity cases by substitution. For the rank-two lattice, isolate the determinant identity yielding the primitive relation and the ceiling-minus-one bound from a strict inequality.

5. Derive the first formal digit after translation by \((z,0)\) and link it to the three roots of the opposite line after dividing its content.

The new statements in this report are written or checked in exact external arithmetic as indicated. They have not been kernel-checked here.

