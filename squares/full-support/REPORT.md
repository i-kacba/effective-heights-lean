# Global descent for full-support axial relations

**Proved here, awaiting review.** Full support admits quadratic-unit descents when the relation controls a signed line content. A coefficient of magnitude one forces its row content to be one. A prime-power coefficient or a suitable nonsquare conic discriminant fixes some other content characters. These give restrictions at a prime from the allowed prime factors of the content at all places.

**Exact computation with independent checks.** Through prime 251 these restrictions remove residue charts but exclude **no whole profile**. Of the 14,560 full-support residual profiles, 5,695 have a test in this range. All four global coefficient sign choices survive the test schedule on every profile. For both \((2,3,5)\) and \((2,5,3)\), there are good-reduction local charts on which the two odd division denominators share a prime. This prevents carrying the two-support coprimality proof over unchanged. [Per-profile data](residual-descent-251.csv) · [Independent replay](direct.out) · [Denominator witnesses](overlap.out)

## 1. The relation and the multiplication polynomials

**Refereed inputs.** Write a primitive board as \(M_i+jD=m+iS+jD\) for \(i,j=-1,0,1\), with \(m=e^2>D+S\). The roots are odd, \(24\mid D,S\), and \(\gcd(m,D,S)=1\). The marks \(P_i\) on \(E_D:y^2=x^3-D^2x\) are rational doubles. Their group is torsion-free. On a marked-rank-two axis write its primitive signed relation as \(\sum_i c_iP_i=O\). [Board and doubling](../THEOREM.md#1-board-marks-and-centre) · [Rank and primitivity](../effective/REPORT.md) · [Current sector](../OBSTRUCTION.md)

**Proved here.** In a basis of the marked lattice the columns \(v_i\in\mathbb Z^2\) generate \(\mathbb Z^2\), and their signed \(2\)-minors give the primitive relation \(c\), up to a common sign. Full support makes every pair of columns independent. Put \(W_i=[c_i]P_i\). Then the \(W_i\) are nonzero and collinear on \(E_D\), say on \(y=\lambda x+\nu\). For \(h=0,\pm1\), evaluation of the cubic minus the line squared at the 2-torsion section gives
\[
                        \prod_i(x(W_i)-hD)=(\lambda hD+\nu)^2.
\]
Every factor on the left is itself square because \(W_i\) is a rational double. This identity and its homogeneous version account for the ordinate elimination in the plane model. [Plane model](../profile-curves/REPORT.md#1-minimal-profiles-and-the-3-adic-exclusion)

**Proved here.** On \(E_1:y^2=x^3-x\), work with \(X_i=M_i/D\). For odd \(n\), \(R_n(X)-h=(X-h)(A_{n,h}(X)/\psi_n(X))^2\), as in the two-support descent. For even \(n\), the numerator \(\phi_n-h\psi_n^2\) is a square polynomial, and \(\psi_n^2\) is \(X^3-X\) times a square polynomial. For the numerator, the fibres above the finite 2-torsion points have no source 2-torsion when \(n\) is even. Each root in the abscissa has even multiplicity, and the monic square root is Galois-invariant. Thus for either parity \(R_n(X_i)-h\) has rational square class \(D\), wherever finite and nonzero. These are square identities for a single evaluation. They do not give coprimality for evaluations at different \(X_i\). [Two-support division formulas](../sector23/PART3.md#2-signed-square-roots-for-all-three-columns) · [Silverman, *The Arithmetic of Elliptic Curves*, III](https://doi.org/10.1007/978-0-387-09494-6)

**Proof of the obstruction to the two-support argument.** In two supports the two evaluations are \([a]R,[b]R\) on the *same* \(R\), with \((a,b)=1\). When both hit the same torsion target, Bézout forces \(R\) into the branch locus, which can be treated separately. With full support, \([|c_i|]P_i\) and \([|c_j|]P_j\) can both reduce to the target, at different preimages. The third term then reduces to the prescribed negative sum. Bézout does not apply to the two base points.

**Exact witnesses, checked independently.** On \(E_1\) at the following primes the three points in row order have the exact orders \(2,3,5\) or \(2,5,3\), are doubles, and their abscissae are in progression:

| Profile | Prime | Three points modulo the prime |
| --- | ---: | --- |
| \((2,3,5)\) | 7321 | \((7320,0),(571,325),(1143,2400)\) |
| \((2,5,3)\) | 521041 | \((1,0),(23842,251376),(47683,115727)\) |

The two odd division denominators vanish at their respective finite abscissae, away from branch values. The prime search uses exact resultants with the linear progression equation and the possible abscissae of the order-two row. The independent replay uses repeated addition and verifies a half of each point from its three cell roots. [Resultants and specialization](overlap.gp) · [Independent point check](overlap_check.py) · [Witnesses](overlap.out)

**Proved here, local scope.** The two equations given by the elliptic relation and the abscissa progression are smooth at the displayed points. In elliptic parameters the differentials are proportional to \((2,c_0,c_+)\) and \((0,-2y_0,y_+)\), with \(y_0y_+\ne0\). The tangent direction has nonzero coordinates in both odd-order slots. These facts give a \(p\)-adic arc by Hensel and preserve divisibility by two because multiplication by two is étale there. Each odd denominator has a simple zero in its abscissa modulo \(p\). Varying the curve parameter at the next digit to avoid at most two values gives lifts where both evaluated denominators have valuation one. The additional nonzero differential in the order-two slot in the replay lets that point move off 2-torsion. Thus even a coprimality claim for the primitive cross products of the two saturated odd evaluations fails on the local nonzero-cell curve. The witnesses establish failure of local coprimality. [Tangent replay](overlap-check.out)

## 2. A signed unit identity for any line

**Proved here.** For each cell choose the unique signed integer root \(r_{ij}\equiv1\bmod4\). For a row let \(G_i\) be the signed gcd of its three roots with \(G_i\equiv1\bmod4\), and define \(G'_j\) for a column in the same way. Their squares are the usual line contents \(g_i\) and \(g'_j\). Consider a line with signed roots \(L,B,R\) and signed gcd \(G\). Its stripped roots are odd, congruent to 1 modulo 4 and pairwise coprime. Indeed any odd prime dividing two roots in a line with square entries in progression divides the third. There are identities
\[
 \frac{L+\sqrt2 B}{(1+\sqrt2)G},\quad
 \frac{R+\sqrt2 B}{(1+\sqrt2)G}\in\mathbb Q(\sqrt2)^{*2},
 \qquad
 \frac{L+iR}{(1+i)G}\in\mathbb Q(i)^{*2}.
\]

**Proof.** Divide the line by \(G\) in root coordinates. Write \(U\) for an endpoint and \(V\) for the centre. The conjugates of \(U+\sqrt2V\) are coprime, since a common prime divides both stripped roots away from 2 and \(U\) is odd at the prime above 2. The norm is minus the other endpoint squared. In the norm-Euclidean ring \(\mathbb Z[\sqrt2]\) this gives a square times \(\pm(1+\sqrt2)\). The real and irrational coefficients after division by \(1+\sqrt2\) are \(2V-U\equiv1\bmod4\) and \(U-V\equiv0\bmod4\). A square with odd rational coefficient and irrational coefficient divisible by 4 has rational coefficient 1 modulo 4. This fixes the positive unit sign. In \(\mathbb Z[i]\), the two factors for the endpoints are coprime away from \(1+i\), which divides each exactly once. After dividing by \(1+i\), the real part \((L/G+R/G)/2\) is odd and the imaginary part \((R/G-L/G)/2\) is even. The remaining Gaussian unit is a square. [Quadratic-unit method in the two-support case](../sector23/PART3.md#2-signed-square-roots-for-all-three-columns)

**Proved here, canonical halve relation.** Using these signed roots, for row \((L,B,R)\) take \(H=(u,u(L+R))\) with \(u=(L+B)(B+R)\). Then \([2]H=(B^2,LBR)\) by the tangent formula. In the model \(E_{D/4}\) obtained by dividing the coordinates by \(4,8\), these \(H_i\) have odd coordinates, since the sums of two signed roots have valuation one at 2. They reduce to smooth points of the dyadic cusp. The exact relation \(\sum c_i[2]H_i=O\) says \(\sum c_iH_i\in E_{D/4}[2]\). This sum has smooth reduction. All three nonidentity 2-torsion points reduce to the cusp, so
\[
                                \sum c_iH_i=O .
\]
This gives a common global sign convention for the half relation. In particular the 2-Kummer images of the two odd-coefficient halves are equal globally. The Kummer coordinates of a half are products of the two corresponding signed root sums from \((L+B,B+R,L+R)\). [Halving formula](../sector23/REPORT.md) · [Local group facts](../THEOREM.md#local-group-facts)

## 3. Row contents controlled by an individual coefficient

**Proved here.** For each row \(i\) the denominator of \(x([c_i]P_i)/D\) is divisible by \(D\). At \(p\mid D\) put \(d_p=v_p(D)>0\) and use the fixed curve \(E_1\) over \(\mathbb Q_p(\sqrt D)\). At most one \(M_i\) is divisible by \(p\): for odd \(p\) this follows by subtracting two rows and using primitivity, and for \(p=2\) all \(M_i\) are odd. The other rows have positive formal depth \(d_p/2\). The subgroup at that depth is closed under integer linear combinations. The asserted depth holds for each term \([c_i]P_i\), either by its own depth or by expressing it as the negative sum of the other terms. In particular \(g_i=1\) if \(|c_i|=1\).

**Proved here.** For \(p\mid g_i\) with \(p\nmid c_i\), write \(l=v_p(M_i)\). If \(l<d_p\), multiplication by a \(p\)-unit preserves positive formal depth, so \([c_i]P_i\) would have depth \((d_p-l)/2<d_p/2\). Thus \(l\ge d_p\), and \(d_p\) is even because \(g_i\) is square. The change of scale by \(p^{d_p/2}\) gives good reduction on \(E_{D/p^{d_p}}\). The mark then has a finite reduction of nonzero order dividing \(|c_i|\), while its multiple is formal. If \(|c_i|=\ell^k\) for \(\ell\equiv3\bmod4\) prime, this implies \((\ell/p)=1\). At inert primes \(p\equiv3\bmod4\), \(\# E(\mathbb F_p)=p+1\) by pairing \(x\) with \(-x\), hence \(p\equiv-1\bmod\ell\). At split primes the endomorphism \(i\) acts irreducibly on \(E[\ell]\) over \(\mathbb F_\ell\), so a fixed nonzero \(\ell\)-torsion point gives full rational \(\ell\)-torsion. The Weil pairing gives \(p\equiv1\bmod\ell\). Quadratic reciprocity gives the stated splitting in both cases.

**Proved here, residue consequence.** At \(p=\ell\equiv7\bmod8\), if such a row is nonzero modulo \(p\), its signed gcd \(G_i\) is a quadratic residue. Each prime \(q\) in \(|G_i|\) is different from \(p\) and has \((p/q)=1\). Reciprocity gives \((q/p)=(-1/q)\), and \(G_i\equiv1\bmod4\) fixes the sign compensating the product of these symbols. Thus at this prime we may test the line identities in §2 without dividing by the content. The same test applies to the coefficient-one rows at every odd prime where either quadratic field splits, since \(G_i=1\) there.

## 4. A column-content character from the conic discriminant

**Proved here.** Put \(\Delta=2(c_-^2+c_+^2)-c_0^2\). Include in an exceptional set the prime divisors of all nonzero signed sums \(C=\sum_i\pm c_i\), and of the endpoint differences for signed zero-sum rows. Let \(p\) be an odd prime dividing \(G'_j\). It divides \(S\) and \(m+jD\), and does not divide \(D\) by primitivity. Write \(s=v_p(S)\), \(l=v_p(m+jD)\). The three marks reduce to the same 2-torsion point \(T\). Translate by \(T\) and use a signed square root \(u\) of \(x-hD\) as local parameter at \(T=(hD,0)\). The formal logarithm after translation has unit linear term in \(u\). On \(p\mathbb Z_p\), the difference quotient of its higher terms is zero modulo \(p\), by integration of the integral invariant differential.

- If \(l<s\), align the roots with \(u_0\). The first differences then have leading term a common unit times \(iS/(2u_0)\), at depth \(s-l/2\), whereas the central logarithm has depth \(l/2\). The relation forces the signed sum \(C\) to be divisible by \(p\), or, if \(C=0\), forces \(p\) to divide the endpoint difference. Thus \(p\) belongs to the exceptional set in this case.
- If \(l\ge s\), the minimum cell valuation in this column is \(s\), which is even. Divide the three column roots by \(p^{s/2}\). The resulting nonzero vector modulo \(p\) satisfies \(u_-^2+u_+^2=2u_0^2\) and a signed linear equation with magnitudes \(|c_i|\). Its binary discriminant is a square multiple of \(\Delta\). If the middle coefficient vanishes modulo \(p\), eliminate an endpoint instead, giving the same square test. Thus \(\Delta\) is a quadratic residue or zero at \(p\).

Here the translate relation is exact: reduction to \(T\ne O\) makes the coefficient sum even. Also primes \(p\equiv3\bmod8\) cannot divide any root of a primitive board. One zero in an arithmetic line of squares at such a prime propagates across that line, since \(-1\) and \(2\) are both nonsquares, then across the other direction. [Local digit calculation](../depth/REPORT.md) · [Conic calculation](../profiles/REPORT.md#3-whole-board-residues-and-the-odd-prime-tightening)

**Proved here, scheduled column tests.** If the signed squarefree part of \(\Delta\) is \(q>0\) a prime congruent to 1 modulo 4, suppose every unramified exceptional prime outside \(2,3\) either splits in \(\mathbb Q(\sqrt q)\) or is forbidden by the previous paragraph. Include among the exceptions the divisors of the square factor removed from \(\Delta\). For a column nonzero modulo \(q\), every prime dividing its signed gcd splits in \(\mathbb Q(\sqrt q)\), so its gcd is a square modulo \(q\) by reciprocity. This is enough for the line tests at \(q\). If the signed squarefree part is \(-q\) with \(q\equiv7\bmod8\), apply the same argument to the **central column**. Its positive gcd has prime factors congruent to 1 modulo 4, since any such prime divides \(m,S\) and sees \(D,-D\) as unit squares. Thus the sign convention on this gcd is positive, and reciprocity gives the same square character at \(q\). A column that is zero modulo \(q\) is skipped. These are restrictions on quadratic characters rather than assertions that every such gcd is represented by the norm of an algebraic integer.

## 5. Exact tests and a residue exclusion

**Exact computation with independent checks.** The replay reads all 14,560 full-support rows of the published menu through norm 74. Primes run through 251. It schedules the coefficient-one row tests, the restricted prime-power row tests, and the column tests of §4. Modulo a test prime it enumerates all projective representatives up to fourth-power scaling of the entries. Such scaling multiplies roots by a square, preserving the split unit predicates and the sign of each coefficient in the group relation. It tries every allowed set of root signs, tests the exact half relation on good reduction and the smooth mark relation on cusp reduction. A cusp chart containing a singular mark is conservatively retained after the unit tests. On coincident-abscissa unit-ordinate discs it also uses the first formal digit to exclude a zero-sum orientation with nonzero endpoint difference modulo \(p\). The four sign masks use the global convention of §2 and are intersected across all scheduled primes. [Input menu](../profiles/residual-74.csv.gz) · [Replay](descent.py)

Of the 29 full-support rows of norm at most 10, 21 have a scheduled test. On the full menu 5,695 have a test, including 197 with an all-column prime and 175 with a centre-column prime. Every tested profile retains all four signs. The remaining 8,865 rows have no scheduled test. The first-obstruction column is blank on every row. The independent code enumerates literal triples of residues and signed roots, uses repeated group addition and enumerates squares directly in the quadratic algebras. All 780 phase comparisons agree, including 84 with a column restriction. The independent column-schedule check compares the entire input at six small primes. [Full table](residual-descent-251.csv) · [Independent direct code](direct_check.py) · [Direct output](direct.out)

**Exact residue exclusion.** In profile \((6,1,7)\) at \(p=73\), take \((m,D,S)=(3,15,6)\). All nine cells are nonzero squares, and the points \((70,8),(3,3),(9,50)\) satisfy the signed relation. The differentials of the relation and progression are independent, so this is a genuine smooth local chart. The middle row has coefficient one, hence \(G_0=1\) for any rational board. Its left and centre square roots can be read as \(34,21\), and \(32^2=2\bmod73\). Then
\[
                 \frac{34+32\cdot21}{1+32}\equiv59\pmod{73},
\]
a nonsquare. The norm is minus a nonzero square, and \(-1\) is square modulo 73, so swapping either root sign preserves the square character of the quotient. The fixed global row content therefore excludes this chart at every height, although other charts retain the profile. [Direct certificate](direct.out)

## 6. The two smallest full-support profiles

**Proved here, additional all-height restrictions.** In either profile, in the displayed order \(|c_-|=2\). For \(p\mid g_-\), the finite reduction of this mark after rescaling has order two. Translation by that torsion point preserves the depth of the doubled mark, so one of the three left-row cells has valuation at least \(2v_p(D)\). The other two have valuation at least \(v_p(D)\). Consequently \(g_-^2\mid y(P_-)\), or equivalently \(\sqrt{g_-}\) divides the product of the three roots stripped by their row gcd. In particular \(g_-^2\le\sqrt{M_-(M_-^2-D^2)}\), giving \(\widehat h(P_-)\ge(\log M_-)/8\) from the reviewed local height comparison. [Height comparison](../THEOREM.md#canonical-heights-and-the-gram-estimates)

For the row of coefficient three, all content primes split in \(\mathbb Q(\sqrt3)\). In 235 this is the central row, so every content prime is \(1\bmod12\), combining the splitting with \((-1/p)=1\) from the other two row middles. In 253 it is the outer row, so every content prime is \(1\) or \(23\bmod24\), combining with \((2/p)=1\). The signed gcd of this row is itself the norm of an integer of \(\mathbb Q(\sqrt3)\). The class number is one by the Minkowski bound \(\sqrt{12}/2<2\), and the sign of the norm of a generator above \(p\) is fixed by its congruence to a square modulo 3. The sign choice \(G_i\equiv1\bmod4\) is exactly the product of these signs. These restrictions apply at all heights.

**Written proof elsewhere, with independent consistency checks / open.** The genus calculation for each profile gives finitely many primitive rational boards by Faltings. The referee checked the genus argument for consistency and did not re-derive it line by line. The new restrictions do not give a list of those points or exclude the profiles. For these two profiles the column discriminants are respectively \(49\) and \(1\); they give no quadratic character in §4. The coefficients also give no fixed row character at a prime where the line-unit test can use it. A common-factor control linking the two independent evaluations, or a rational-point argument on the existing quotients, remains open. [Genus calculations](../profile-curves/REPORT.md#2-components-genera-and-fixed-maps) · [Referee](../../reviews/squares-profile-curves/REVIEW.md#3-claim-iii-the-triangles-235-and-253) · [Further local discs](../profile-curves/PART2.md) · [General linear-\(x\) relations and finite-rank subgroups](https://arxiv.org/abs/2310.17592)

## Replay

From the repository root with Python 3 and PARI/GP:

```bash
scratch="$(mktemp -d)"
nice -n 19 python3 -B squares/full-support/descent.py --prime 251 > "$scratch/desc.csv"
cmp "$scratch/desc.csv" squares/full-support/residual-descent-251.csv
nice -n 19 python3 -B squares/full-support/direct_check.py > "$scratch/direct.out"
cmp "$scratch/direct.out" squares/full-support/direct.out
nice -n 19 gp -fq < squares/full-support/overlap.gp > "$scratch/overlap.out"
cmp "$scratch/overlap.out" squares/full-support/overlap.out
nice -n 19 python3 -B squares/full-support/overlap_check.py
```
