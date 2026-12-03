# Diagonals, the opposite axis, and a basis for the first full-support profiles

**Refereed written proofs and exact checks.** A primitive board with any deficient axis has two primitive diagonal progressions. They give a Gaussian factorization of \(D,S\) and two additional unit tests. For \((2,3,5)\) and \((2,5,3)\), the short difference generator \(H\) in the marked lattice satisfies
\[
 B(H)=2\cdot7^\epsilon\prod_j\sqrt{g'_j},\qquad
 B(H)^2=\operatorname{den}x(H).
\]
Here \(\epsilon=1\) exactly when the profile is \((2,3,5)\) and \(7\mid B(H)\). The corresponding normalized pole depths give the exact height identity in §3. In particular both profiles have \(K_S>\tfrac7{12}\log e+\tfrac76K_D\). The two-axis size model with this identity has an explicit feasible point. The diagonal tests remove charts through prime 251, while all relative signs of both profiles survive. No all-height exclusion follows.

## 1. The two diagonal marks

**Prior and refereed inputs.** Write \(m=e^2\), \(m>D+S\), \(D,S>0\), with primitive contents \(g_i=\gcd(m+iS,D)\), \(g'_j=\gcd(m+jD,S)\). The four progressions through \(m\) have positive steps \(D,S,D+S,|S-D|\). Each gives a rational double by the same tangent formula. Earlier work does discuss the diagonal marks. It gives the mixed-direction dyadic parity test and shows that diagonal pole depths cannot bound the opposite axial pairing prime by prime. Those arguments do not give the primitive-diagonal statement below. [Marks and centre](../THEOREM.md#1-board-marks-and-centre) · [Earlier mixed relations](../effective/PART2.md#eight-marks-and-mixed-relations) · [Earlier diagonal-depth obstruction](../sector23/REPORT.md#4-integral-multiples-and-the-other-possible-couplings)

**Written proof, primitive diagonals.** Suppose \(\sum c_iP_i=O\) is a primitive axial relation on \(E_D\). Its sum is even, so exactly two coefficients are odd. If a prime \(p\) divides \(m\) and \(S+D\) or \(S-D\), then \(p\ge5\) and \(p\nmid DS\) by primitivity. The three abscissae \(m+iS\) reduce in some order to \(-D,0,D\), the three distinct nonidentity points of \(E_D[2]\). Good reduction sends the word to the sum of two different nonidentity two-torsion points, which is nonzero. Consequently \(\gcd(m,S+D)=\gcd(m,S-D)=1\). This argument applies to either deficient axis and also to two-support relations. The individual diagonal heights are therefore exactly \(\log e+\xi(m/(D+S))\) and \(\log e+\xi(m/|D-S|)\), by the refereed height formula. [Even coefficient sum](../THEOREM.md#short-relations) · [Height comparison](../THEOREM.md#canonical-heights-and-the-gram-estimates)

**Written proof, Gaussian linkage.** The two-Gaussian parametrization and the example \(e=65\) are classical. MathPages leaves open configurations where the two diagonal representations arise from different factorizations of \(e\). On a deficient axis the primitivity of both diagonals forces the common coprime partition below. [MathPages](https://www.mathpages.com/home/kmath417.htm) · [Rose-Hulman note](https://scholar.rose-hulman.edu/rhumj/vol4/iss1/3/)

With either diagonal pair of endpoint roots \(l,r\), put \(X=(r+l)/2,\ Y=(r-l)/2\) and interchange the legs if necessary. Then \(X^2+Y^2=e^2\), \(2|XY|\) is the corresponding step and \(\gcd(X,Y)=1\). All primes of \(e\) split in \(\mathbb Z[i]\): an inert prime dividing \(e\) would force every opposite offset to vanish modulo that prime and violate primitivity. For a primitive representation, each split prime contributes its entire Gaussian exponent on just one side of the conjugate pair. Comparing the two diagonal representations partitions the primes of \(e\) into the same-side and opposite-side sets. Neither set is empty, because two associated or conjugate representations give the same absolute offset.

Consequently there are Gaussian integers \(A,B\) with coprime norms \(u,v>1\), \(e=uv\), such that the two representations are unit multiples of \((AB)^2\) and \((A\overline B)^2\). Taking imaginary parts of their squares and adding and subtracting gives
\[
 \{D,S\}=\{|\Re(A^4)\Im(B^4)|,\ |\Im(A^4)\Re(B^4)|\}.
\]
This excludes a prime-power centre on a deficient board and gives a parametrization in which the Gaussian factors of the two diagonals use the same prime partition. It does not force any two step classes to coincide. For example \(A=2+i,\ B=3+2i\) gives \(e=65\), steps \(840,2856\), diagonal steps \(3696,2016\), and four distinct squarefree classes \(210,714,231,14\). The four diagonal endpoints are \(23^2,89^2,47^2,79^2\). This example only imposes the squares on the diagonals. [Exact check](untried_lattice.py)

**Written proof, scope of an axis–diagonal Gram pairing.** Two different positive squarefree step classes have no nonzero rational isogeny between their elliptic curves. After untwisting to \(E_1\) a Galois element fixing \(i\) acts by opposite signs on the two twists. It also forces their cross pairing to be zero over the common field, by Galois invariance of the canonical pairing. For a coincident class the chord calculation takes inputs with abscissa difference \((m(\delta-A)+iB\delta)/(A\delta)\), where \(A\) is the axis step, \(B\) the other axis step, and \(\delta\) either positive diagonal step. For \(A=D\) and \(\delta=D+S\) this becomes
\[
 X(P_i)-X(T_\delta)=\frac{S(m+i\delta)}{D\delta}.
\]
The extra cell factor is a square. At odd \(p\mid S\), \(p\nmid D\), with all cells units, the two points are integral with congruent abscissae and unit ordinates. The absolute finite atom of \(2\langle P_i,T_\delta\rangle\) is then \(v_p(S)\log p/2\). At a shared odd prime with \(v_p(D)=v_p(\delta)\) it is \((v_p(S)-v_p(D))\log p/2\), by the two-pole secant formula. Different pole depths give zero. These atoms do not supply a mixed relation. The axial rank assumption concerns the three \(P_i\); there is no corresponding kernel equation involving \(T_\delta\). [Signed pairing formula](../THEOREM.md#canonical-heights-and-the-gram-estimates)

**Written proof, first mixed coupling digit at a good prime.** For either choice of axis, take the signed diagonal step \(\delta=A\pm B\) for this local calculation, since \(E_\delta=E_{-\delta}\). At odd \(p\mid B\), \(p\nmid A\), the ratio \(\delta/A\) is a local square congruent to one. In the unit-cell chart the abscissa difference is \(\pm B(m\pm i\delta)/(A\delta)\) with matching signs. Its valuation is exactly \(v_p(B)\), so the aligned difference of the two marks has that formal depth. Align the three axial marks and the diagonal mark with the central axial mark. Their images in the quotient by the formal subgroup of depth \(v_p(B)\) all agree. For a signed axial relation with coefficient sum \(C\), this yields the condition that \([C]\) of the aligned diagonal mark belongs to that subgroup. It is equivalent to the axial condition on \([C]P_0\) in this chart, which explains why this first mixed digit gives no additional test there. [Formal-depth subgroups](../THEOREM.md#local-group-facts)

**Exact diagonal sieve.** Sign each actual integer root \(1\bmod4\). For each diagonal with endpoint roots \(l,r\) and centre root \(e\), its newly fixed content one gives the necessary square classes
\[
  \frac{l+i r}{1+i}\in\mathbb Q(i)^{*2},
  \qquad
  \frac{a+\sqrt2\,e}{1+\sqrt2}\in\mathbb Q(\sqrt2)^{*2}
          \quad(a=l,r).
\]
These are the signed line-unit identities with the gcd now known. At split primes require both reductions to be squares, retaining zeros. At inert primes the norm is already square. The replay compares the same axial relation screen with and without these diagonal tests at the 38 odd primes through 251 where at least one test splits. It uses signed halves at good reduction, the smooth cusp test on \(D=0\), and the first aligned difference test on \(S=0\) when the centre ordinate is a unit. Per sign orientation the tests discard 257 residue charts for \((2,3,5)\) and 295 for \((2,5,3)\), with the entries taken up to fourth-power scaling. All four orientations survive at every tested prime for both triangles. A literal enumeration on small primes uses repeated addition and enumerates squares directly in the two quadratic algebras. [Signed line proof and canonical halves](../full-support/REPORT.md#2-a-signed-unit-identity-for-any-line) · [Replay](untried_diagonals.py)

**Exact removed chart.** At \(p=17\), \((m,D,S)=(1,3,0)\) has all cell values nonzero squares. The point \(P=(1,14)\) on \(E_3\) satisfies \(2P=(16,5)\), \(3P=-2P\), so has order five. Take identical halves in all rows with \(2H=P\). Their coefficients sum to ten for the all-positive orientation of either triangle, and the half relation holds. The axial relation has a strict \(17\)-adic arc here. At fixed \(D\) its derivative in \(S\) is the nonzero endpoint coefficient difference divided by \(2y(P)\); varying \(D\) keeps the solutions on an analytic arc, with \(S\) not identically zero because a fixed order of the central mark at \(S=0\) fixes its normalized abscissa to a finite torsion set. However the diagonal expression for \(a=2,e=1,\sqrt2=6\bmod17\) is \(6\), nonsquare. Both endpoint and centre sign changes preserve this failure at \(17\): the relevant conjugation and unit factors are squares, including \(-1\). Thus the chart is excluded for an actual primitive board, even with no imposed bound on its height.

**Limit of this test, exact witnesses.** The designated \(13\)-adic hub of \((2,3,5)\) has \(m=1,D=2,S=0\) and centre mark of order five. Use the identical signed root triples \((5,1,-4)\) in all rows. At the two embeddings of \(i\) the first Gaussian quotient is \(4\) or \(10\), both squares, and the other quotient is its conjugate. The real-quadratic test is inert at 13. The same choice extends to the designated strict arc and still passes the diagonal tests. The half relation holds at the torsion hub and remains zero on the arc because it is a two-torsion section there. This is a local witness at that place. Also the earlier simultaneous-odd-denominator chart for \((2,3,5)\) survives the new unit tests at \(7321\), with normalized \((m,D,S)=(571,1,572)\). For \((2,5,3)\) the chart at \(521041\) survives after entry scaling by \(49\). Thus the diagonal tests do not restore the common-factor exclusion required for the two-support descent. [Designated-prime certificates](../profiles/residual-74.csv.gz) · [Hub proof](../../reviews/squares-profiles/REVIEW.md#3-claim-ii-the-designated-prime-families) · [Earlier overlap certificates](../full-support/REPORT.md#1-the-relation-and-the-multiplication-polynomials)

## 2. What the deficient word forces on the opposite pairings

**Written deduction from the signed Gram formula.** Write \(F_D=D/\prod_i g_i\). For a prime \(p\mid F_D\) the odd finite atoms of the \(S\)-axis pairings have common magnitude \(\tfrac12 v_p(F_D)\log p\), with signs of the form \(-\eta_j\eta_k\). This makes the product of the three signs negative. The dyadic atom has the known pair-dependent shifts. The phrase “integer phase factors” means that the entire odd prime power belongs to a single one of the four factors of \(F_D\). Positivity is an inequality on the resulting real height matrix. [Exact phase inversion](../sector23/PART2.md#4-exact-feasible-region-of-the-single-sign-gram-model)

For \((2,3,5)\) the shared odd support of \(D,S\) is contained in \(\{3,5,7\}\). The possible absolute signed sums are \(0,4,6,10\). The zero-sum orientation has endpoint difference of magnitude seven. At a shared prime the depth test gives \(p^{v_p(S)}\mid C\) or, in the zero phase, \(p^{v_p(S)}\mid\Delta\). The same tests at two and three give \(v_2(S)=3\) and \(v_3(S)=1\). For an odd prime dividing \(F_D\) and not \(S\), all the \(M_i\) are units. In fact if \(p\mid g_i\) and \(p\) does not divide \(c_i\), the coefficient and pole-depth estimate forces \(v_p(g_i)=v_p(D)\). The possible exceptions are \(2,3,5\). The first two divide no root, and \(5\) cannot divide the outer content \(g_+\), since the two other middles would have nonzero square residues with ratio two. Thus the cusp equation applies at each unshared odd atom. [Depth and cusp tests](../THEOREM.md#3-further-one-axis-estimates) · [Coefficient-content lemma](../full-support/REPORT.md#3-row-contents-controlled-by-an-individual-coefficient)

Put \(T=S/m\). The cusp parameter is, up to sign, \(1/\sqrt{M_i}\bmod p^{2v_p(D)}\), since the ordinate square is \(M_i(M_i^2-D^2)\). Eliminating the signed reciprocals from \(2/\sqrt{1-T}\), \(3\), \(5/\sqrt{1+T}\) gives
\[
 (9(1-T^2)-4(1+T)-25(1-T))^2-400(1-T^2)
      =T(81T^3-378T^2+1201T-840).
\]
In particular, for \(D_1=\prod_{p\mid F_D,\,p\nmid S,\,p\ {\rm odd}} p^{v_p(F_D)}\),
\[
 D_1^2\mid 81 S^3-378 S^2m+1201 Sm^2-840m^3.
\]
Thus unshared odd phase atoms must be supported on primes admitting the indicated cubic root, with the displayed prime-power precision. This is a specialization of the profile equation and the cusp formula, so the exact profile curve already enforces it. The restriction concerns the magnitudes of the atoms.

There is local freedom in the opposite relative signs even if the deficient half relation and diagonal tests are kept. At either triangle profile, the even coefficient is in the first row. Keep its three row-ordinate signs and all the other row-ordinate signs unchanged by using even root flips in each row. Over a local field the corresponding halves differ by two-torsion translations, and the canonical half relation stays true when the flip masks in the two odd rows agree. The first row can have any even mask \(a\); give the other rows a common even mask \(b\). The column sign changes are exactly \(a\), so they realize all four relative phases. At primes \(p\equiv5\bmod8\), take \(b\) to be the reversed mask \(a\), so that the two endpoints of either Gaussian diagonal receive the same flip. At \(p\equiv7\bmod8\), take \(b=0\) to keep the centre sign fixed, since flipping an endpoint in the real-quadratic test only conjugates and multiplies by a square. At \(p\equiv1\bmod8\) both unit tests are invariant under these flips; at \(p\equiv3\bmod8\) both quadratic residue fields are inert. This argument concerns one place with its local roots. It does not realize independent sign choices at several primes on one rational board.

## 3. Small basis matrices and an exact denominator identity

**Written proof, matrices.** For the word \((2,3,5)\) the rows of an integral coordinate matrix in a basis of the marked lattice form a basis of the integer plane \(2x+3y+5z=0\). Its primitive minors must be the word up to sign, because the three marks generate the lattice. With all entries of magnitude at most two this integer plane has only the multiples of \(u=(1,1,-1)\). At bound three its rows, up to sign, are \(u,2u,3u,v=(-3,2,0),w=(-2,3,-1)=u+v\), and zero. Exactly the three unordered pairs among \(u,v,w\), with arbitrary row order and signs, give the smallest matrices in entry sup norm. Each cross product is the primitive word up to sign. This is a basis choice on the same marked lattice and does not add a rational curve equation. [Replay](untried_lattice.py)

Take the basis from \(u,v\) and orient the word by negating the largest-coefficient mark. In \((2,3,5)\) write the points in order as \((G-3H,G+2H,G)\). In \((2,5,3)\) write them as \((G+3H,G,G-2H)\). The signed progression is the one equation \(x(G-3H)+x(G)-2x(G+2H)=0\), or \(x(G+3H)+x(G-2H)-2x(G)=0\), respectively. Each equation describes its own profile in the new basis on \(E_D^2\). Quotienting by simultaneous inversion gives the corresponding Kummer model. Its projection to \(H\) has degree six on a generic elliptic fibre in \(G\), because the three terms have disjoint double poles there. Untwisting over \(\mathbb Q(\sqrt D)\) makes that elliptic target constant over a varying field. Descending only gives its abscissa line, so the projection supplies no fixed rank-zero elliptic target over \(\mathbb Q\). The arithmetic information comes instead from the denominators of \(H\).

The double condition on \(G,H\) is equivalent to the double condition on the three marks, since each set generates the same subgroup. For a finite double of \((u,v)\) the three quantities \(x(2(u,v)),x(2(u,v))\pm D\) are the squares of \((u^2+D^2)/(2v)\) and \((u^2\pm2Du-D^2)/(2v)\). Conversely the three roots give a rational half by the tangent formula. Thus imposing doubles in basis coordinates imposes exactly the nine root conditions on the progression chart. [Rational half from roots](../THEOREM.md#1-board-marks-and-centre)

**Written proof, denominator and height.** Let \(B(H)>0\) be the root denominator in the original integral model \(E_D\), and suppose \(p\mid B(H)\) with \(k=v_p(B(H))\). In the formal parameter \(z=-x(H)/y(H)\) at \(O\), \(v_p(z)=k\). Translating any integral \(G=(X,Y)\) by \([n]H\) gives the integral expansion
\[
       x(G+[n]H)=X+2nYz+n^2(3X^2-D^2)z^2+O(z^3).
\]
It follows from the secant formulas and the Laurent expansion at infinity. The first two nonconstant terms of the progression equation are therefore
\[
 \begin{cases}
 -14Yz+(3X^2-D^2)z^2 & (2,3,5),\\
 2Yz+13(3X^2-D^2)z^2 & (2,5,3).
 \end{cases}
\]
If \(p\mid D\), the congruence of the three translated abscissae forces \(p\mid S\), hence \(X\) and \(Y\) are units by primitivity. At two all three marks reduce to the same nonzero smooth point on the cusp, so \([3]H\) is formal. The integral combination giving \(H\) has smooth reduction, and multiplication by three acts as the identity on the smooth group over \(\mathbb F_2\). Hence \(H\) is formal at two. The two displayed equations with odd \(Y\) give \(k=1\), since for \(k>1\) the first term has strictly smaller valuation than all the others.

At a good odd prime away from seven in the first case, and at every good odd prime in the second, the coefficient of \(Yz\) is a unit. Thus \(v_p(Y)\ge k\) and \(G\) reduces to a finite two-torsion point \(T\). Near \(T\) use the formal group coordinate after translation by \(T\). If its value for \(G-T\) is \(t\), the ordinate has a unit linear term in \(t\), and \(x(T+U)-x(T)\) has a unit quadratic term. Thus \(v_p(t)\ge k\). The three translated parameters have valuations at least \(k\), and one has valuation exactly \(k\) because the nonzero shifts two and three are coprime. The minimum valuation of the corresponding column cells is \(2k\). At seven in \((2,3,5)\), if \(G\) reduces to \(T\) then \(3X^2-D^2\) is a unit and the equality forces \(v_7(Y)=k-1\). In that case \(k\ge2\) and all three cells in the column have valuation \(2k-2\). If \(Y\) is a unit at seven, including on bad reduction, the first two terms give \(k=1\) whenever \(H\) is formal, and there is no column content at seven. Bad odd primes other than seven in the first case cannot divide \(B(H)\).

Conversely any odd prime of \(g'_j\) is a good prime of \(E_D\), and all three marks reduce to the same two-torsion point in that column. The differences \([2]H,[3]H\) are formal, hence \(H\) is formal by Bézout. Since the three column contents are pairwise coprime, the valuation calculations prove the denominator identity in the opening summary. For instance, for \((2,3,5)\) at a good prime \(p\notin\{2,3,5,7\}\) dividing \(B(H)\), the translated column parameters before squaring have ratios \((-41,29,1)\bmod p\) after rescaling. Indeed the constant in \(t/z\) is \(1/14\); the shifts are \(-3,2,0\). Their squared progression has nonzero step, so \(v_p(S)=2k\). Such primes are absorbed completely by the column content rather than contributing to \(F_S\). [Refereed formal group and height comparison](../THEOREM.md#canonical-heights-and-the-gram-estimates)

For the height identity the normalized \(D\)-pole contribution of \(H\) at \(p\mid D\) is exactly the common contribution to \(K_D\) plus \(v_p(B(H))\log p\). If none of the row contents is divisible by \(p\), all the marks are smooth on the physical cusp, and so is \(H\). Thus \(H\) either has unit physical abscissa or is formal. If a single row consumes \(0<v_p(g_i)<v_p(D)\), it has strictly smaller normalized pole depth than the other rows. Its coefficient in \(H\) is a unit at that prime, and the sum has that smaller depth. If a row consumes all of \(v_p(D)\), its finite reduction on the normalized good model has nonzero order dividing its coefficient magnitude \(2,3\) or \(5\) in the word. Its coefficient magnitude in \(H\) is respectively \(1,1\) or \(2\), coprime to this order. Hence \(H\) has finite reduction there. This uses the integral combinations giving \(H\) above, which have coefficients \((\pm1,\pm1,\pm2)\), with the coefficient two on \(G\). At \(p\nmid D\) dividing by \(D\) leaves the usual root denominator.

Let \(h_-,h_{\rm three},h_{\rm five}\) be the canonical heights of the marks with coefficients \(2,3,5\), respectively. The exact height identity is
\[
 \frac{2h_-+3h_{\rm three}-5h_{\rm five}}{30}
 =\widehat h(H)
 =K_D+\tfrac12\log S-K_S+\log2+\epsilon\log7
       +\tfrac12\log^+ |x(H)/D|+\xi(H).
\]
The left equality follows by expanding the three heights in \(G,H\); the cross terms cancel. By the refereed cap \(h_i<L+\tfrac12\log2\), where \(L=\log e\), and \(h_{\rm five}\ge K_D\), this gives
\[
 K_S>\tfrac12\log S+\tfrac76K_D-\tfrac16 L+\tfrac{11}{12}\log2
     >\tfrac7{12}L+\tfrac76K_D .
\]
This is an all-height coupling of the deficient word to the total opposite content. At individual primes the opposite finite pairings still have the four sign patterns of §2. [Canonical heights and the step floor](../THEOREM.md)

## 4. A feasibility check with both axes and the diagonals

**Exact certificate for a size model.** The new height identity still permits a positive opposite Gram in the leading size model for \((2,3,5)\). All quantities in this paragraph are divided by \(L\). Take step exponents \(\log S/L=2,\ \log D/L=49/25\) and deficient heights \((17/20,17/20,61/172)\). Use the normalized real limiting chart with \(D/m\to0\) and \(S/m\) tending to the positive root of
\[
              2/\sqrt{1-s}-3-5/\sqrt{1+s}=0 .
\]
This equation is the signed leading elliptic logarithm. Its nonzero derivative gives an analytic branch in the real chart, and \(x(H)/D\) is a nonzero constant times \(m/D\) to leading order. Thus the real diagonal heights have leading value one, and the deficient archimedean edge terms divided by \(L\) tend to zero. This uses only the real shape and does not assert rational squares.

The phase masses of signed sums \(10,4,-6\) are the nonnegative values obtained by inverting the three prescribed Gram edges with zero weight on the zero-sum phase. Their sum is \(K_S=209/215\). With the given line heights the deficient depth is \(K_D=149/4300\), and the height of \(H\) is \(71/860\). These satisfy the new exact identity at leading order. In the \((G,H)\) basis the square form is
\[
 \left(\tfrac{61}{172}-\tfrac{71}{3440}\right)x^2
       +\tfrac{71}{860}(y+x/2)^2.
\]
It meets the phase-lattice lower bounds for every lattice vector. The replay verifies them with a finite box since outside it the positive square form already exceeds \(K_D+2K_S\). On the opposite axis take each height \(213/215\), giving the required limiting trace \(2+K_S\). The opposite off-diagonals have absolute value at most \(\tfrac12(K_D+1-\tfrac12\log D/L)\), so strict diagonal dominance holds for every opposite assignment of the finite signs in this model. All cross height bounds hold. This example separates a failure of the size argument from the open exact arithmetic problem: the model has no integral prime assignments or global orientations. [Refereed size model and corrections](../../reviews/squares-depth/REVIEW.md) · [Exact certificate](untried_lattice.py)

## 5. Other routes and what a longer attempt would need

**Open, Gaussian parametrization on the profile.** The same/opposite prime partition of the two diagonal representations is extra integral structure. A next descent would have to use coprimality of \(A,B\) in the profile equation pulled back by the displayed two-variable parametrization. The split diagonal residue tests see only the prescribed unit classes, with the overlap at \(7321\) still present. A product factorization with candidate common divisors supported on the known exceptional primes would be a concrete gain.

**Open, exact opposite phase compatibility.** The pointwise sign freedom respects a single local half relation. An obstruction must couple actual signed roots across primes, or use the real terms with actual phase integers. The cubic divisibility and exact \(B(H)\) formula give constraints to impose in such a search. The size certificate supplies neither the global root signs nor those integers.

**Open, the fixed Kummer curve.** Choosing independent lattice generators gives a small elliptic projection after untwisting and the denominator identity above. The basis change is integral unimodular, so iterating larger coordinate matrices produces the same curve. A rational-point argument would need simultaneous control of the varying twist or a computable quotient and a Mordell–Weil calculation. The rational CM quotient of genus 25 remains the smallest exhibited target for either triangle. [Full-support quotient results](FULL-SUPPORT.md)

The finite tests can be replayed with standard Python.

    nice -n 19 python3 -B squares/fibrations/untried_lattice.py
    nice -n 19 python3 -B squares/fibrations/untried_diagonals.py --max-prime 251

The scan through 251 took about three minutes and used under 22 MiB peak RSS.
