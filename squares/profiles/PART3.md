# Two-support boundaries beyond norm 74

**Written proof, refereed twice.** The endpoint profile \((1,0,7)\) is impossible at every height. Its Gaussian descent has a second factorisation. One linear factor forces a point with positive abscissa on \(Y^2=X(X^2-10X+125)\), whose rational points are \(O,(0,0)\). This profile has a rational square boundary and strict local points in every completion. The second descent uses global coprimality in \(\mathbf Z[i]\). [Proof and certificate](#4-a-second-descent-excludes-107)

**Exact computation with independent checks / open.** Among all 76,050 canonical placed coprime odd pairs of norm at most 500, 260 pass the first descent through 307 and 233 pass through 5000. The latter consist of 204 direct square boundaries, 21 reversed-only square boundaries, and eight with neither expression square. The square-boundary law therefore fails for these finite cutoffs. The eight are residue survivors, and the all-place square-boundary implication remains open. A uniform theorem on the exact residue tests at \(2,3,5,7\) is given below. [Survivor table](two-support-500.csv) · [Enumeration](boundary-sieve-500.out) · [Independent direct replay](../../reviews/squares-profiles/REVIEW-PART3.md#2-claim-iii-the-replay-and-its-independence)

## 1. First-descent theorem at 2, 3, 5 and 7

**Notation and input from Part 2.** An adjacent pair \((a,b)\) means profile \((0,b,a)\), up to reflection. Thus \(a\) is the outside coefficient and \(b\) the centre coefficient. An endpoint pair \((a,b)\) means \((a,0,b)\) with \(a<b\). All coefficients are distinct positive coprime odd integers. Signs may be absorbed into the ordinates. Put
\[
  D_0=2b^2-a^2,\quad D_1=2a^2-b^2\qquad(\text{adjacent}),\qquad
  D_0=D_1=(a^2+b^2)/2\qquad(\text{endpoints}).
\]
Here \(d=D/x(R)\) with \(R\) the Bézout generator, and \(d=D/m\) in the flagship central-generator case. Define \(\delta_k=(-1)^{(k-1)/2}\). For adjacent placement the dyadic test requires \(a\equiv\pm1\bmod8\) and its unit is \(\delta_b(1+\sqrt2)\). For endpoints it requires \(a,b\equiv\pm1\bmod8\) and its unit is \((1+i)i^\epsilon\), where \(\epsilon=1\) if their residues modulo 8 differ and zero otherwise. The dyadic constraints are necessary for a board. They follow by reducing the primitive square identity at 2 in the corresponding quadratic ring. [Derivations and normalisation](PART2.md#3-three-simultaneous-quadratic-unit-tests) · [Explicit dyadic residues](../sector23/PART3.md#2-signed-square-roots-for-all-three-columns)

**Proved here.** Conditional on passing the dyadic test, the listed criteria are exactly equivalent to passing the first descent residue test at the indicated primes. A square residue may be zero. In the two unit tests \(r\) runs through both specified roots.

| Place | Adjacent | Endpoints |
| --- | --- | --- |
| 3 | \(3\nmid ab\) | \(3\nmid ab\) |
| 5 | \(D_0\) or \(D_1\) is square modulo 5 | \((a+rb)(1+r)r^\epsilon\) is square modulo 5 for \(r=\pm2\) |
| 7 | At least one of \((u,v)=(a,b),(b,a)\) has \(2v^2-u^2\) and \((u+rv)\delta_v(1+r)\) square modulo 7 for \(r=\pm3\) | \(D_0\) is square modulo 7 |

Consequently a failed row of these criteria excludes the entire corresponding congruence class of pairs modulo \(840=8\cdot3\cdot5\cdot7\), in the indicated placement and at every height.

**Proof.** The allowed generator residues \(1\pm d\) leave only \(d=0\) at 3, \(0,\infty\) at 5, and \(0,\pm1\) at 7. At \(d=0\) each saturated pair is \((a,b)\). At \(d=1\), put \(L_n=2^{(n^2-1)/4}\), a nonzero square at 7. The translated numerators equal \(L_n\) in the nonvanishing columns and \(n\delta_n L_n\) in the vanishing column, with denominator \(\delta_n L_n\). In adjacent placement the nonvanishing columns pass because the normalised quotient is, up to \(L_aL_b\), either \(1\) or \((r-1)/(1+r)=(r-1)^2\) for \(r^2=2\). The vanishing column gives the interchanged pair with twist \(\delta_a\), up to the square \(L_aL_b\). For endpoints at 7 only the rational square is tested, since \(-1\) is nonsquare. The vanishing column interchanges the pair and the other two columns have square \(2(1+1)\). Reflection exchanges \(d=1\) and \(d=-1\).

At infinity at 5, the two nonmiddle columns have pair \((\delta_b,\delta_a)\). The middle column has \((b,a)\) times \(\delta_a\delta_b\). For adjacent rows there is no split unit test, and the middle square is \(D_1\). For endpoints the nonmiddle unit factors are square because \(\epsilon\) distinguishes whether \(\delta_a=\delta_b\). For the middle column conjugation, followed by multiplication by \(i\), interchanges \(a,b\) and preserves the two unit tests up to factors \(\pm1\) which are squares modulo 5. On the split Gaussian chart the product of the two unit residues also forces the rational square condition. This exhausts the listed discs. At larger primes the base conic can have additional discs. Testing only these three boundary types at such a prime would be an incomplete exclusion.

**Proved here, limitation on a uniform obstruction.** No fixed finite set of residue primes can force the square-boundary property for unbounded pairs. Choose \(a,b\equiv1\bmod M\), with \(M\) divisible by 8 and all prescribed odd primes. The \(d=0\) residue then gives square values in every rational and split unit equation, in either placement. There are \(\gg_M N^2\) coprime distinct positive pairs in these classes up to \(N\), by the primitive lattice count in §5. Only \(O(N)\) lie on a boundary conic. This also applies if one strengthens a fixed finite set of congruences to require sufficiently high prime powers.

**Proved here using the refereed branch computation in Sector 23 Part 3 §4.** For a fixed pair, sufficiently large primes of good reduction always have discs away from the boundary. Over an algebraic closure, adjoin the two base roots and the two square roots of the conjugate saturated factors in each column. Each column's norm polynomial has \(J=a^2+b^2-2\) simple private roots. These split between two coprime conjugate factors of equal positive degree \(J/2\), giving a disjoint nonempty set of private roots for each factor. [Branch computation review](../../reviews/squares-sector23/REVIEW-PART3.md) The two base classes remain independent by their valuations at \(d=\pm1\). The resulting cover therefore has degree \(256\), with \(3J+3\) branch places and inertia two, where \(J=a^2+b^2-2\). Its genus is \(192J-63\). It has a \(\mathbf Q\)-model by writing a square root of the normalised unit factor in the basis of its quadratic field, so both conjugate square conditions are represented after reduction. For any odd good prime \(p\), Hasse–Weil gives at least \(p+1-2(192J-63)\sqrt p\) points. Removing all points over a finite set of \(h\) parameter values, including branch places and the undesired divisions or degenerate cells, removes at most \(256h\). Whenever the lower bound exceeds \(256h\), a nonboundary disc survives and lifts at \(p\). This explains why choosing a large prime at which both boundary expressions are nonsquares cannot by itself prove exclusion. An all-place proof for a fixed pair could use this estimate together with tests at the remaining primes, including bad primes. It supplies no prime at which an arbitrary pair must fail. [Private roots and tangent analysis](../sector23/PART3.md#4-genus-and-quotients-for-every-coprime-odd-pair)

## 2. Complete norm-500 replay

**Exact computation with certificate and cross-check.** The primary run uses every prime through 307, including 3 because the input has had no profile sieve. It enumerates all \(d\) with \(1\pm d\) square residues and includes infinity when \(-1\) is square. The signed saturated coordinates are evaluated by pointwise division recurrence. Inert primes use the cleared rational squares. Split primes test both embeddings, and the same disc must pass all three columns. The sample checker uses square roots of whole PARI multiplication polynomials through norm 25 and shares the screening loop. It also checks the first large-prime obstructions for the adjacent \((a,b)=(1,79),(79,1)\) by the polynomial method. The referee's direct implementation independently reproduces all first obstructions for the 76,050 placed pairs. [Independent direct implementation](../../reviews/squares-profiles/part3_sieve.py) The large extension replays every survivor without a direct square through 5000. The direct square profiles pass at every prime by the rational boundary, so they require no new search. A blank extension obstruction in the CSV means survival. The table labels the genus using the general written proof in the sector report. [Replay](boundary_sieve.py) · [Sample checker](check_boundary_sieve.py) · [Genus formula and proof](../sector23/PART3.md#4-genus-and-quotients-for-every-coprime-odd-pair)

| Max norm | Placed pairs | Pass through 307 | Pass through 5000 | Unordered pairs with at least one passing placement through 5000 |
| ---: | ---: | ---: | ---: | ---: |
| 25 | 204 | 11 | 11 | 9 |
| 50 | 765 | 23 | 23 | 20 |
| 74 | 1686 | 33 | 33 | 29 |
| 100 | 3009 | 46 | 44 | 39 |
| 200 | 12225 | 95 | 90 | 81 |
| 300 | 27348 | 149 | 138 | 123 |
| 400 | 48546 | 203 | 186 | 167 |
| 500 | 76050 | 260 | 233 | 210 |

**Exact computation.** At norm 500, the 260 consist of 142 adjacent direct squares, 23 adjacent reversed-only squares, 62 endpoint squares, and 33 with neither square. The longer run eliminates 25 of the last 33 and two reversed-only squares. The eight remaining nonsquare exceptions are all adjacent. In the \((a,b)\) notation they are
\[
 (49,241),\ (289,319),\ (271,359),\ (361,241),\
 (361,311),\ (359,439),\ (359,449),\ (31,479).
\]
In particular the smallest apparent failure of the conic description through 307, \((0,79,1)\), fails at 449. Their reversed placements are separately tested. Actual lifts at all places for the eight exceptional profiles remain open. [Full boundary tags and extension primes](two-support-500.csv)

## 3. Boundary families and global constraints

**Proved here, explicit parametrisation.** For relatively prime integers \(r>s>0\) of opposite parity, set
\[
 L=|r^2-s^2-2rs|,\qquad M=r^2+s^2,\qquad H=r^2-s^2+2rs .
\]
They satisfy \(L<M<H\) and \(L^2+H^2=2M^2\). Every primitive nonconstant three-square progression comes from these formulas: taking the half-sum and half-difference of its positive endpoint roots gives the legs of a primitive Pythagorean triple with hypotenuse \(M\). Conversely the standard primitive triple formula gives the displayed roots and both leg choices give the same ordered \(L,M,H\). In particular adjacent direct boundary pairs are \((L,M),(H,M)\), adjacent reversed boundary pairs are \((M,L),(M,H)\), and endpoints are \((L,H)\). No fixed distinct pair has both adjacent boundaries: that would give four distinct rational squares in arithmetic progression, excluded by Fermat's four-square theorem. The software independently generates the primitive triangles and agrees with direct square tests for every tagged pair through 500. [Cross-check](boundary-sieve-check.out) · [Four-square theorem and references](https://arxiv.org/abs/math/0608109)

**Proved here and in the linked reports.** For adjacent direct and endpoint families, \(d=0\) is a rational square boundary with local points of exact ranks \((2,3)\) in the strict chart in every completion. This follows from the logarithm and nonzero derivative computations of Part 2. The same boundary fixes the correct unit class in each column and persists under local perturbation. Each pair has genus \(24(a^2+b^2)-55\) by the uniform rank-five branch computation. The Pell family \((a,b)=(1,q)\) is the subfamily \(2q^2-1=k^2\), with \(q=5,29,169,\ldots\). Its genus is \(24q^2-31\). The tail's spacing and elliptic-gcd conditions are global conditions on a rational point and its primitive scale. They leave the existence of such a point at variable height open in that argument. [Local ranks](PART2.md#4-boundaries-and-what-the-global-tests-still-need) · [Uniform genus](../sector23/PART3.md#4-genus-and-quotients-for-every-coprime-odd-pair) · [Tail](../tail/REPORT.md)

**Proved here, reversed boundaries.** In a reversed adjacent pair the dyadic test keeps only \(M\equiv1\bmod8\), equivalent to the even Pythagorean parameter being divisible by 4. In the real completion and at odd primes split in \(\mathbf Q(\sqrt2)\), the \(d=1\) boundary yields local points because \(1-d\) is a square parameter and the only vanishing column has residual square \(D_1\) after division by \(1-d\). At the real place all three row middles separate to first order in \(1-d\), with distinct slopes from the odd multiples and their reflected combination. Since \(D_1>0\), the cells remain positive for sufficiently small \(1-d>0\). At odd \(p\equiv5\bmod8\), choose the \(t\)-parameter close to a root of \(t^2=-1\), so \(d\) has a pole. The missing middle tends to \(D_1\). Each shifted missing cell divided by the matching generator cell tends to \(1\), so the three cells are squares locally. The field \(\mathbf Q_p(\sqrt2)\) is inert there. A primitive saturated factor is a unit, and a unit in the unramified quadratic extension is a square exactly when its norm is a square, so the unit equations also lift. At 2, the allowed dyadic unit and \(D_0\equiv1\bmod8\) supply local lifts near \(d=0\). For the unit assertion, if \(U+V\sqrt2\) is the normalised unit then \(U\equiv1+2(V/2)^2\bmod8\) with \(V\) even. The norm \(U^2-2V^2\) lies in \(1+8\mathbf Z_2\); the congruence on \(U\) gives \((2-U)^2\equiv U^2-2V^2\bmod32\), so one of its roots satisfies \(z\equiv2-U\bmod16\). Thus \((U+z)/2\equiv1\bmod8\) is a square, and writing \(U=x^2+2y^2,V=2xy\) gives the root. At 3, the primitive progression gives \(3\nmid ab\) and \(D_0\equiv1\bmod3\), permitting the same \(d=0\) chart. The remaining places for a reversed-only profile are \(p\equiv3\bmod8\) above 3. Two of the 23 reversed survivors at 307 fail there before 5000, namely \((137,17)\) at 547 and \((353,497)\) at 1987. Local solubility at all remaining primes for the other 21 is open here. [Split boundary derivation](../sector23/PART3.md#3-excluded-profiles-and-the-boundary-that-survives) · [Extension replay](boundary-sieve-500.out)

**Proved here, ranks on the open local arcs.** Even for reversed-only profiles, the component over the algebraic closure has generic ranks \((2,3)\). The deficient-axis logarithm calculation at \(d=0\) works after adjoining a square root of the nonzero \(Z(0)\). For the opposite axis the limiting point has rational abscissa \(m(0)\), ordinate of degree at most two and nonzero ordinate since \(Z(0)\ne0\) and the two other middles at zero are nonzero. After quadratic twisting it gives a rational point on a congruent-number model. Its double is nonzero and is a rational double, hence nontorsion by the reviewed duplication height floor. The first two derivatives from Part 2 are nonzero, including \(3m(0)^2-S(0)^2\ne0\) by rationality. This rules out any identically vanishing word. Geometric integrality then makes all open local arcs described above available with exact ranks, by avoiding the zeros of countably many nonidentical analytic relations. [Derivative calculation](PART2.md#4-boundaries-and-what-the-global-tests-still-need) · [Reviewed height floor](../../reviews/squares-theorem/REVIEW.md)

**Refereed inputs / open global step.** The exact signed Gram condition uses the prime-power masses and real corrections of the actual integral board. On a given profile the lower bound on the centre and the opposite depth can grow with the unknown primitive scale, with no upper bound from the local boundary. The signed condition's rational factor test excludes nonphysical integral frames with square line contents on the exact relation curve by the written argument in Sector Part 3. Physical rational lifts already satisfy the sign condition. Thus it gives no separate exclusion by boundary conic alone. A second descent can use factors of a saturated unit polynomial to get a new global condition, as the endpoint case below shows. Its proof requires factor-specific arithmetic beyond the raw local squares. Taking just the product of the three reflected cells gives a quotient of the same root curve, and a necessary square condition already implied by the three row roots. A useful further descent on that quotient would need a global restriction on its rational points. [Refereed supplied-height sign test](../../reviews/squares-sector23/REVIEW-PART2.md) · [Refereed exact-curve argument](../sector23/PART3.md#1-what-the-exact-signed-equations-force)

## 4. A second descent excludes \((1,0,7)\)

**Written proof, refereed twice.** The inputs are the board arithmetic, the multiplication formula for 7, \(\operatorname{Res}(A,B)=2^{294}\), the factor identity and its three cofactor values at \(\pi\), and \(E(\mathbf Q)=\{O,(0,0)\}\) on the norm curve. [Board theorem](../THEOREM.md) · [Second referee pass](../../reviews/squares-profiles-second/REVIEW.md#2-result-2-no-relation-of-magnitudes-107)

Take \(R\) to be the outer mark of which the other is \(\pm[7]R\). Its abscissa is an odd square cell on a primitive board, so \(d=D/x(R)=u/v\) in lowest terms has \(8\mid u\), \(v\) odd. Use \(T=d^2\), \(\pi=1+2i\), and \(\bar\pi=1-2i\). Multiplication gives \(x([7]R)/x(R)=(A(T)/B(T))^2\), with \(A(0)=1,B(0)=7\). The centre is the mean of the outer middles, so the homogeneous values of \(A,B\) on \((u^2,v^2)\) satisfy \(A^2+B^2=2W^2\). Both are odd. Their degree-12 resultant is \(2^{294}\), so they are coprime away from 2. In \(\mathbf Z[i]\) their sum \(A+iB\) is \(1+i\) times a unit times a square by conjugate coprimality. The exact identity is
\[
 \frac{A+iB}{-1+i}=-F_1F_2F_3F_4,\qquad
 F_1=T-\pi,\qquad F_2=\bar\pi T-1,
\]
where
\[
 \begin{aligned}
 F_3 &= \bar\pi\big(T^5+(7+6i)T^4-(30+40i)T^3+(38+4i)T^2+(-3+24i)T\big)-1,\\
 F_4 &= T^5+(-45+30i)T^4-(46+72i)T^3+(110+20i)T^2+(-19-8i)T-\pi.
 \end{aligned}
\]
The three other factors take values \(4,1024,1024\pi\) at \(T=\pi\), respectively. The checker expands the polynomial identity from the standard recurrence and independently compares the squared ratio against the PARI multiplication map. The linear factor is also consistent with the endomorphism \([7\pm i]\) on \(y^2=x^3-x\), since a solution of \(x([7]P)=-x(P)\) lies in one of these kernels. [Exact factor certificate](endpoint7_descent.py)

**Proved here.** Write \(d=u/v\) in lowest terms. Homogenise the \(F_j\) at \((u^2,v^2)\). The total multiplier is \(v^{24}\), a square. Outside \(1+i\) and \(\pi\), any prime dividing \(u^2-\pi v^2\) cannot divide another factor by the displayed evaluations. In that case \(v\) is a unit at the prime and evaluation at \(T=\pi\) is valid. Hence the valuation is even, since the total product is a unit times a square. At 2, \(8\mid u\) and \(v\) is odd, so \(u^2-\pi v^2\equiv-\pi\bmod8\). It is a unit.

At \(\pi\) the linear factor has valuation one if \(5\mid u\), since then \(v\) is a unit and \(u^2\) has valuation at least two. If \(5\nmid u\) the linear factor is a unit. At \(\bar\pi\) the general cofactor argument gives even valuation. Thus its global class is \(i^\epsilon\pi^j\), with \(j=0\) or \(1\). A square of an odd-norm Gaussian integer has odd real part and imaginary part divisible by four. Multiplication by \(i\) gives even real part. The residue \(-\pi\bmod8\) therefore rules out \(j=0\), and after dividing by \(\pi\) the residue \(-1\bmod8\) forces \(\epsilon=0\). Taking the norm of the resulting square \((d^2-\pi)/\pi\) shows
\[
 z^2=(d^4-2d^2+5)/5,\qquad (X,Y)=(5d^2,25dz)\in E(\mathbf Q),\qquad
 E:\ Y^2=X(X^2-10X+125).
\]

**Proved here, exact rank and torsion.** The standard 2-isogeny descent maps a nonzero abscissa to its square class, sending \((0,0)\) to the constant coefficient of the quadratic factor. On \(E\) the only possible classes are \(1,5\), since \(X\ge0\), and both occur at \(O,(0,0)\). The dual curve has coefficients \(20,-400\) in the model \(y^2=x(x^2+20x-400)\). Its two-torsion gives class \(-1\), so the only further classes to test up to multiplication by \(-1\) are \(2,5,10\). The associated quartics are
\[
       W^2=b_1 U^4+20U^2V^2-400V^4/b_1,\qquad \gcd(U,V)=1.
\]
For \(b_1=2,10\), odd \(U\) gives a nonsquare modulo 8 for either parity of \(V\), and even \(U\) gives \(8\bmod16\). For \(b_1=5\), dividing the right side by 5 leaves \(U^4+4U^2V^2-16V^4\), which is nonzero modulo 5 for any primitive pair. Both descent images therefore have size two, giving rank zero. Good reduction orders are 2 at 3 and 10 at 7. Injectivity on prime-to-residue-characteristic torsion at these two primes gives \(|E(\mathbf Q)_{\rm tors}|=2\). Thus \(X=0\) for any affine rational point, requiring \(d=0\) and excluding the physical chart. PARI independently gives rank interval \([0,0]\) and torsion order 2, and the replay independently exhausts the quartic residue pairs. [Certificate log](endpoint7-descent.out)

## 5. Density

**Exact computation.** For \(N\le500\) the CSV gives the complete cutoff survivor count as the number of records of norm at most \(N\), with the extension column blank for the 5000 cutoff. The denominator for placed pairs is \(3\#\{a<b\le N:a,b\text{ odd},(a,b)=1\}\). For unplaced pairs project the table to unordered pairs and use a third of that denominator. At 500 the placed rates are \(260/76050=0.342\%\) through 307 and \(233/76050=0.306\%\) through 5000. The unplaced rate through 5000 is \(210/25350=0.828\%\). These are rates for the first descent. The \((1,0,7)\) proof is an additional global exclusion.

**Proved here, asymptotics of the conics.** The denominator is \(3N^2/\pi^2+O(N\log N)\) by Möbius inversion on odd coprime pairs. Primitive opposite-parity lattice points \((r,s)\) have density \(4/\pi^2\). The region \(r>s>0\) with \(M\le N\) has area \(\pi N/8\). The region with \(H\le N\) has area
\[
 \frac N2\int_0^{\pi/4}\frac{d\theta}{\cos2\theta+\sin2\theta}
       =\frac N{2\sqrt2}\log(1+\sqrt2).
\]
For either region the coprime count is the density times the area with \(O(\sqrt N\log N)\) error by Möbius inversion and the lattice boundary estimate. Write \(A=1/(2\pi)\), \(B=\sqrt2\log(1+\sqrt2)/\pi^2\). The direct adjacent families contribute \((A+B)N+O(\sqrt N\log N)\) and the endpoints contribute \(BN+O(\sqrt N\log N)\). For the reversed adjacent families the dyadic condition halves the primitive lattice density, so at most \((A+B)N/2+O(\sqrt N\log N)\) additional pairs can pass.

**Conditional density of the all-place first descent.** If the boundary implication holds at all places, the placed survivor proportion is bounded below by
\[
 \frac{\pi^2(A+2B)}{3N}+O\!\left(\frac{\log N}{N^{3/2}}\right)
\]
from the direct families, and above by the same expression with \(A+2B\) replaced by \(A+2B+(A+B)/2\). This is order \(1/N\), including after forgetting placements up to constant factors. The exact leading coefficient would need a result on reversed-only families at the remaining primes. For every fixed finite cutoff the CRT argument in §1 instead gives positive lower density, even among pairs off the conics. No finite-prime asymptotic thinness follows from the finite table.

## Replay

From this directory, the first command uses Python alone. The verification commands use PARI via \(\mathtt{cypari2}\), \(\mathtt{python\text{-}flint}\), and SymPy.

~~~sh
nice -n 19 python -Bu boundary_sieve.py --write > boundary-sieve-500.out
nice -n 19 python -Bu check_boundary_sieve.py > boundary-sieve-check.out
nice -n 19 python -Bu endpoint7_descent.py > endpoint7-descent.out
~~~

