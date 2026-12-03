# Coupled packets IV

**Result (exact computation with written certificates).** A positive semi-magic square of nine distinct rational cubes cannot have a torsion-free marked lattice of rank two with \(\Delta\le11\) and every rank-two packet's primitive word of sup-norm at most two. The new input is the additive-rectangle exclusion (12a) of Programme B VI, written and pending independent review at the time of this computation. No determinant bound is needed for the incidence, transverse, or local lifting criteria themselves. The uniform rank-two exclusion remains open here.

The incidence analysis uses the same owner's earlier six-shape theorem and scalene rank-one classification (**Prior**), and the no-exact-opposites theorem (**Lean**, `EffectiveHeights.CubeGrid.mark_ne_neg`). The doubling conclusion uses Part II's refereed arithmetic and the named PARI two-descent rank bounds. The census uses Parts II–III's packet-plane classification and exact sign and local tests. All new exclusions below concern the torsion-free **marked** group. The ambient curve may have torsion. [Previous results and inputs](PART3.md) · [Part II referee](../../reviews/coupled-packets/REVIEW-PART2.md) · [No exact opposites](../../EffectiveHeights/CubeCellMarks.lean#L147)

## 1. Which Cayley certificates extend to arbitrary determinant?

### Distinct labels

**Proved here.** In packet order, regard the nine cells as the edges of \(K_{3,3}\), with its two parts the even and odd packets. Put \(B=16D\ne0\), \(K^2=B\), and \(w(P)=(y(P)+K)/(y(P)-K)\) on \(E_B\). Each edge has one actual signed label, so no sign convention is needed for writing the incidence equations on its nine readings. The character relations forced by the six packet products are precisely
\[
 c_{ij}=a_i-b_j,\qquad a_i,b_j\in\mathbb Z .
\]
The integral quotient is free of rank four. Indeed the four non-tree readings for any spanning tree can be prescribed arbitrarily and the other five are solved for, one leaf at a time, with exponent \(1\) or \(-1\). Equivalently a character supported in \(S\) comes from an integer potential constant on components of \(K_{3,3}\setminus S\). It is nonzero for some such potential exactly when \(S\) contains an edge cut.

No cut uses fewer than three edges. A cut with exactly three edges is a vertex star, and a character of that support has equal absolute coefficients. This gives the following conclusions for all \(\Delta\).

- There is no forced root-of-unity reading, unlabelled equality or proportional pair of nonzero characters. In particular a pair \(P,[2]P\) of actual marks, even up to sign, supplies a Lattès equation on two independent readings. It does not supply the monomial hypothesis of Part II's doubling theorem.
- The target character for a chord pair with sum \(S\) is \(e_P+e_Q+2e_S\), with the appropriate sign attached to each auxiliary negative. With three distinct unoriented labels its coefficient magnitudes are \(1,1,2\), so it is absent. If the support collapses to two or fewer it is absent unless the character is already zero before imposing incidence. The latter case is \(P=Q=-S\), inconsistent with \(P+Q=S\) in the free lattice.
- Let \(I\) be the positions on one free-lattice direction. Some multiplication-map equation of Part II is forced exactly when \(I\) contains a cut. Since a whole star would be a cyclic scalene packet, a minimal possible cut has size four or five. To see the possibilities, if one side of the partition has \(r\) row and \(s\) column vertices, the cut size is \(3(r+s)-2rs\). A side without vertices in one part produces a star, as does its complement in the same situation. The remaining possibilities, up to exchanging sides and parts, are \((r,s)=(1,1)\) or \((1,2)\). The implemented \(F_1,F_2,F_3\) test cannot occupy such a cut. For a four- or five-edge cut, the exact necessary equation is

  \[
  \prod_{(i,j)\in\partial A} F_{|n_{ij}|}(q)^{\operatorname{sgn}(n_{ij})c_{ij}}=1,  \qquad v_{ij}=n_{ij}v,\quad q=w(v),
  \]
  where \(c_{ij}\) is the incidence character of the cut. The nonconstant numerator and its degree bound follow from Part II §1.1. The factor-degree exclusion remains a test on the particular \(n_{ij}\). [Multiplication maps and degree bound](PART2.md#11-equations-for-a-prescribed-configuration)

### One repeated label

**Proved here.** Permute the two packet axes and their vertices so the repeat is in the first two slots of the top row. Number the eight different labels \(v_1,\ldots,v_8\) in the order
\[
 \begin{pmatrix}1&1&2\\3&4&5\\6&7&8\end{pmatrix}.
\]
In additive notation for characters the general solution of the packet equations is
\[
 (a,-2a,b,c,-b-c,-a-b,-a-c,2a+b+c).
\]
This is an integral parametrization of the torus, so there is no torsion in its character quotient. Every individual character is nonzero, no two are equal up to sign, and the sole proportional pair is \(\{1,2\}\). The monomial doubling obstruction covers exactly the two orientations \(v_2=\pm2v_1\) or \(v_1=\pm2v_2\). It applies without further arithmetic on the labels, with Part II's descent inputs. One of the directions, \(v_2=2v_1\), also makes \(w([2]P)=w(P)^{-2}\) directly. No other doubling pair can trigger this incidence-only certificate. [Uniform doubling theorem](PART2.md#12-uniform-doubling-obstruction)

**Proved here, with a finite character replay.** For a common direction \(I\subseteq\{1,\ldots,8\}\), the exact support criterion for multiplication maps is that the indicated vectors in the three coordinates \(a,b,c\) are linearly dependent. The pair circuit is \(12\). The three-element minimal dependencies are \(136,147,158,236,247,258,345,678\), where a string denotes a set of indices. The four-element minimal dependencies are exactly the four-sets containing none of the listed smaller sets. Any larger dependence contains one of these. This gives a finite list of *support shapes*, with arbitrary multiples on each support. When a support is a whole scalene packet, the Prior rank-one theorem removes it. For each of the others the actual existence of a factor of degree at most two remains a test on the multiples.

**Proved here, with a finite character replay.** The only proper signed chord character, up to negation and interchange of the pair, is
\[
 -e_5-e_8+2e_1.
\]
This follows by substituting the eight displayed characters. The identities with pair \((-S,-S)\) fail the group-sum condition. Thus incidence never produces two different chords at the same sum in this no-opposites setting. It does force a single chord if \(v_5+v_8+v_1=0\). The rational line through \(P_5,P_8,P_1\) in this case must be nonvertical. If its intercept is \(b_0\), Part II's chord formula gives
\[
 \left(\frac{b_0+K}{b_0-K}\right)^3=w(P_1)^3.
\]
The formula has no zero or pole here, by the nonzero mark abscissae and finite nonzero readings. The root-of-unity factor cannot be 1. That would give \(b_0=y(P_1)\), hence a horizontal line through \(P_1\) with \(x(P_1)>0\). A horizontal line on a real Mordell curve has only one distinct point. Thus \(\mathbb Q(K)\) contains a primitive cube root of unity and \(B=-3r^2\) for \(r\in\mathbb Q^\times\). At every inert \(p\ge5\), this leaves only the nonsquare good model or the all-formal mode after good normalization. For bad \(B\), its normalized exponent is 2 or 4, so a nonzero reduced rational point would have to be a flex. The nonsquare unit part precludes this. This exclusion of the other local branches is independent of the determinant. [Chord product formula](PART2.md#13-two-chords)

## 2. Global equation and local certificates

**Refereed identity, written application here.** The characteristic-zero identity underlying all local tests is the packet equation
\[
 Y_1Y_2Z_3+Y_1Y_3Z_2+Y_2Y_3Z_1+BZ_1Z_2Z_3=0, \qquad [Y:Z]=[y:1],\quad [Y:Z](O)=[1:0].
\]
It is equivalent on the physical chart to the Cayley product. Two versions of its first variation are
\[
 (y_i+y_j)(y_i+y_k)=x_i^3, \qquad d\log w=-6K\,\omega/x,quad \omega=dx/(2y).
\]
The first follows by expanding the product using the trace equation. The second follows from \(dy=3x^2\omega\). At \(O\), \(w-1\) has order three. At the two flexes the divisor of \(w\) is \(3[(0,-K)]-3[(0,K)]\). The all-formal initial equation is therefore \(\sum \theta(v_i)^3=0\). An opposite finite nonflex pair has the same ordinate derivative \(3x^2\) at both residues and gives a linear equation. Orders at flexes give signed sums of depths equal to zero along packets. These are reductions of the displayed identities on the **same** packet. They do not give the squares theorem's placewise control across perpendicular axes. The local counterexample to that stronger type of identity is already refereed. [Packet dictionary](../../reviews/coupled-packets/REVIEW.md#11-the-dictionary-behind-every-cut-check_dictionarypy) · [Squares coupling](../../squares/THEOREM.md#finite-pairings) · [Cube counterexample](../../reviews/programme-b/REVIEW-PART5.md)

**Proved here, transverse exclusion, any \(\Delta\).** Suppose a packet has labels \(P,Q,R\) with \(P+Q=[b]W\) and \(R=[c]W\), where \(W\) is a primitive direction of the generated lattice, \(\det(P,W)\ne0\), and \(c\ne0\). At an inert \(p\ge5\) suppose \(p\nmid b\). In any putative local mode with \(W\) formal, the packet product is impossible if \(P\) is nonformal, or if both are formal with \(v(z(P))<v(z(W))\). The proof is the exact identity
\[
 \frac{w(P-[b]W)}{w(P)}=w([c]W).
\]
Normalize to the good equation with constant term 1 over the local extension. Write \(t=z(W)\). The right side differs from 1 to order at least \(3v(t)\). At a finite nonflex the derivative \(d\log w/d\ell=-6/x\) is a unit, so the left side differs from 1 to order \(v(t)\). At \(O\) with smaller depth it differs to order \(2v(z(P))+v(t)\), by the integral formal law and the first cubic term. At a flex replace \(w\) by its inverse if needed, and take \(u=x/(y+1)^{2/3}\) at \((0,1)\). It has a unit derivative, and \(u^3=w^{-1}\). At a rational flex residue \(y_{\rm raw}^2/B\equiv1\), so \(B\) is a square in the base local field. The unit cube roots for \(y+1\) exist there, and the two normalized \(x\)-coordinates have rational local ratio. Hence the ratio of the two \(u\)'s is in \(\mathbb Q_p\), and its cube being \(1\bmod p\) forces the ratio to be \(1\bmod p\). The valuation of its difference from 1 is at least \(3v(t)\). This contradicts the unit derivative and \(v(u(P))>0\). These arguments use nontorsion points and nonzero formal parameters. The proof does not require the other five packets to be degenerate. [Part III's two special cases](PART3.md#22-the-two-remaining-determinants-six-arrays) · [Formal group facts, Silverman IV.1–3](https://doi.org/10.1007/978-0-387-09494-6)

**Proved here, exact boundary shapes.** The rank-one specializations \(v_i\mapsto[\ell(v_i)]X\), for primitive integral linear \(\ell\), that satisfy the six equations identically in \(X\) are exactly the following projected arrays. The support is one alternating four-cycle or six-cycle of \(K_{3,3}\), with labels \(1,-1\) alternating, and labels 0 elsewhere. Indeed the greatest-absolute-multiple divisor argument of Part II §1.1 says every nonzero multiplicity must be cancelled by its negative in a packet. Since a packet has three slots, it projects to \((0,k,-k)\) or \((0,0,0)\). The nonzero support then has degree two at every active vertex, hence is a union of even cycles. Two disjoint cycles would need eight vertices. The magnitude is constant along its sole cycle and equals one, because the nine labels generate their lattice and \(\ell\) is primitive. This describes the rank-one boundaries through the identity used by the local comparison. A residue solution can have torsion translates or modular coincidences even without an exact identity boundary of the lattice.

**Proved here, good second residue and isolated lifts.** For each good-model residue pair at inert \(p\ge5\), choose the two unique prime-to-\(p\) torsion lifts modulo \(p^2\). If the two parameters of the formal perturbations are \(ps,pt\), the six trace equations modulo \(p^2\), divided by \(p\), are six affine linear equations in \((s,t)\in\mathbb F_p^2\). At a finite residue the ordinate variation is \(3x^2\) times the label's linear form in \(s,t\); at \(O\) the reciprocal ordinate contributes no derivative. Inconsistency excludes that residue disc. If the base lifts are exact torsion points of \(y^2=x^3+1\) satisfying the six equations and a two-by-two Jacobian minor is a unit, two-variable Hensel uniqueness excludes every free rank-two lift. This extends the order-two lifting mechanism of Part III without using any determinant bound. The square-unit model is isomorphic to \(y^2=x^3+1\) locally, since cubing permutes the units at inert primes. [Part III torsion lifting](PART3.md#3-torsion-at-determinant-two) · [Direct lift replay](check_part4.py)

**Proved here, cubic jets at singular torsion centres.** Number the rational order-six subgroup on \(y^2=x^3+1\) by successive multiples of \(G=(2,3)\), so labels 2 and 4 are the flexes. The sorted packet footprints are \(000,015,024,033,124,224,234,244,245\), by exact substitution in the trace. All finite triples contain both flexes. In an exact torsion disc the ordinate of a finite mark perturbed by formal parameter \(z\) is
\[
 y+3x^2 z+6xy z^2+(4y^2+6x^3)z^3+O(z^4).
\]
This follows from \(dy/d\ell=3x^2,\ dx/d\ell=2y\), where the invariant parameter \(\ell=z+O(z^7)\) through the order needed. At \(O\) use the reciprocal ordinate \(-z^3+O(z^9)\). Finite triples containing both flexes have no linear or quadratic terms, since the finite flex ordinates are constant through degree two and opposite. The only possible nonzero Jacobian rows are the label sums at the two finite slots in \(015\) and \(033\), multiplied by \(12\) and \(3\), respectively. In \(015\) the quadratic is proportional to the difference of the squares of the two slot parameters. It vanishes on the kernel of the row over \(\mathbb Q\). In \(033\) the quadratic is identically zero. Thus additional quadratic tests at these exact singular centres give no exclusion.

If \(J=0\) integrally, the nonzero projective leading slope must be a common root of all six homogeneous trace cubics modulo \(p\). If \(J\) has rank one over \(\mathbb Q\) and a row \(J_i\) has a \(p\)-unit entry \(J_{ik}\), use the kernel of \(J_i\bmod p\) as the only possible first slope. Write \(r\) for the minimum positive depth of the two formal parameters and let \(h\) denote their linear combination given by \(J_i\). The \(i\)-th trace gives \(v(h)\ge2r\). Its quadratic contains \(h\) as a factor, so the same equation improves this to \(v(h)\ge3r\). Subtract \(J_{jk}/J_{ik}\) times the \(i\)-th trace from the \(j\)-th trace. Its quadratic now has order at least \(4r\), and its cubic on the first slope must vanish modulo \(p\). One failure excludes the disc. The replay uses this only on rational order-six centres satisfying the six exact traces. For higher-order disc analysis the global source remains the trace, with integral formal group translation. [Cubic calculation and finite checks](part4_boundary.py) · [Independent ordinate check](check_part4.py)

**Proved here, equal-depth flex exclusion.** Consider a packet reducing entirely to flexes of both signs. The minority-sign mark must have depth equal to the sum of the two majority depths, where depth is measured by moving off the respective flex torsion lift. This is the valuation of the same packet product, since \(w\) has a triple zero or pole at each flex. Suppose the minor and one major label are \([m]W,[n]W\) for a common primitive direction \(W\) with \(v_p(m)=v_p(n)\). They have equal depth. In fact the flex reduction of \(W\) lifts to rational local torsion, and the formal displacement of either multiple is its indicated multiple of the displacement of \(W\). Removing the common power of \(p\) leaves unit multipliers, which preserve depth. The other major depth is positive, a contradiction. This applies in both the good-flex and bad-flex cases and has no \(\Delta\) restriction.

**Refereed elsewhere, determinant-free tests.** For any fixed \(p\) the original inert-prime obstruction is precisely that no basis residue and first slope passes its finite footprint tests. Its dependence on the generated-basis labels is through reduction modulo \(p(p+1)\); the small order-two and order-three cases are included since \(6\mid p+1\). The real elliptic-log obstruction is precisely emptiness of the finitely many strict polygons indexed by additive order, sign masks, and period offsets for those labels. Both are uniform predicates on the integer board. The real test uses inequalities and does not impose the exact real Cayley equations. [Proofs and replay](PART2.md#2-bounded-exact-computation)

## 3. Additive rectangles and what they remove

**Programme B VI, written proof pending review.** For any additive rectangle the diagonal sums differ as actual elliptic points. In packet coordinates each additive rectangle character is a four-edge cut of the type \((1,1)\) from §1, so the two diagonal Cayley products agree. For example, the rectangle with additive rows and columns 0 and 1 is the difference of packet column 0 and packet row 2. The real pair-uniqueness result of Programme B VI then excludes equal sums, since neither sum is \(O\) and identifying the unordered pairs would equate marks on a common additive axis. This application uses arbitrary common pair product. The older two-chord test uses the specific product \(w(S)^{-2}\) and is absent on these four-edge supports. The sieve checks the exact additive rectangle equation, with torsion offsets if the labels encode actual points modulo a chosen order. [Programme B VI, §5](../../barrier/programme-b/PART6.md#5-an-exact-cross-axis-exclusion) · [Exact predicate](part4_rectangles.py)

**Proved here, check of the earlier metric family.** In Part III §4 the second coordinates at \((1,1),(2,2),(1,2),(2,1)\) are \(5N,9N,6N,8N\). Thus the family fails (12a) in the torsion-free marked group. Even with offsets, rows 1 and 2 have identical free differences in all three columns. With torsion of order at most two, two actual differences must agree, which again fails (12a). With order three, offsets \(\tau_{ij}=[ij]T\) avoid all rectangle cancellations because \((i-k)(j-l)\not\equiv0\bmod3\). This verifies only the rectangle predicate. The powers-of-two family in Programme B VI passes the rectangle and the stated metric inequalities. Its termwise congruences to actual local reductions are not established there. [Original lattice family](PART3.md#4-what-would-cover-the-uniform-target) · [Replacement metric family](../../barrier/programme-b/PART6.md#5-an-exact-cross-axis-exclusion)

## 4. Certificate census

**Exact computation.** The range is torsion-free marked lattice and word bound two throughout. The following tables use *first* failure in the replay order. The earlier inert tests also try \(29,41,47,53,59,71\); those primes remove no additional orbit in these blocks. “Order three” means Part III's nonflex order-three refinement. Its \(\Delta=10\) block runs before the real and Cayley tests. The standalone rectangle count can be applied directly after combinatorial enumeration. It overlaps the other cuts and is displayed separately.

| \(\Delta\) | Combinatorial orbits | Rectangle failures alone | Inert 5 | Inert 11 | Inert 17 | Inert 23 | Real log | Doubling | Multiple-map | Order three, by prime |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---|
| 1–3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| 4 | 11,938 | 2,304 | 11,812 | 98 | 0 | 0 | 28 | 0 | 0 | — |
| 5 | 1,134 | 170 | 1,120 | 13 | 0 | 0 | 1 | 0 | 0 | — |
| 6 | 120,817 | 19,282 | 116,264 | 856 | 3 | 0 | 3,667 | 0 | 2 | 5 · 23 |
| 7 | 27,274 | 3,377 | 26,409 | 249 | 0 | 0 | 609 | 1 | 0 | 5 · 6 |
| 8 | 1,874,172 | 229,681 | 1,807,654 | 11,242 | 52 | 6 | 53,796 | 56 | 5 | 5 · 477, 11 · 38, 17 · 15 |
| 9 | 89,116 | 12,134 | 79,130 | 615 | 5 | 0 | 9,070 | 0 | 22 | 5 · 199, 11 · 14, 17 · 3 |
| 10 | 1,660,003 | 169,469 | 1,598,322 | 10,630 | 36 | 2 | 21,413 | 23 | 0 | 5 · 26,261, 11 · 2,356, 17 · 93, 41 · 4 |
| 11 | 160,388 | 14,972 | 155,444 | 1,325 | 8 | 0 | 3,489 | 0 | 2 | 5 · 52, 11 · 3, 17 · 1 |

Here \(p\cdot n\) in the last column means \(n\) first failures at \(p\). There are zero first failures by two chords, root of unity or unlabelled equality. The next table starts with the leaves of the right-hand stages above. “Local lifts” combines the new direction test, the single-chord twist restriction, the second residue test, and the rank-two torsion Jacobian. A rejecting prime may require several of them to discharge its various possible footprints. The per-orbit ledger records these jointly. Recording which certificate rejects each footprint avoids attributing the elimination of a whole local disc to one test when another is also needed.

| \(\Delta\) | Before new tests | Local lifts, \(p=5,11\) | Cubic lifts, \(p=5,11\) | Rectangles after cubic | Last flex-depth exclusions at 5 | Undecided |
|---:|---:|:---|:---|---:|---:|---:|
| 6 | 2 | 2, 0 | 0, 0 | 0 | 0 | 0 |
| 7 | 0 | 0, 0 | 0, 0 | 0 | 0 | 0 |
| 8 | 831 | 518, 0 | 307, 0 | 6 | 0 | 0 |
| 9 | 58 | 41, 0 | 16, 0 | 1 | 0 | 0 |
| 10 | 863 | 490, 4 | 362, 2 | 3 | 2 | 0 |
| 11 | 64 | 39, 1 | 21, 0 | 3 | 0 | 0 |

Without the single-chord twist restriction the “Local lifts” counts at 5 for \(\Delta=8,9,10,11\) would be \(512,39,460,36\), respectively, with the same four and one first failures at 11 in the last two relevant blocks. The determinant-six entries are also the two Part III transverse boards at 11. The general transverse test removes them already at 5. The six remaining \(\Delta=8\) cases before rectangles consist of four small flex modes and two nonsquare good models at 5. At \(\Delta=9,10,11\) all nine remaining cases before rectangles have only the small flex mode at 5. [Orbit ledger](part4_census.py) · [Local footprints](part4_boundary.py) · [Residual descriptions](part4_shapes.py)

**Exact computation and written proof, final two.** After cubic and (12a) the only surviving arrays, in generated bases, are
\[
\begin{pmatrix}(2,-2)&(2,-2)&(0,-5)\\(1,0)&(0,4)&(-1,-2)\\(0,1)&(0,2)&(-2,6)\end{pmatrix},\qquad
\begin{pmatrix}(1,0)&(1,0)&(10,10)\\(-8,-8)&(0,1)&(4,3)\\(-4,-4)&(-2,-2)&(-9,-8)\end{pmatrix}.
\]
At \(p=5\) their only admissible basis reductions are the flex maps given by \((1,2)\) and \((1,1)\) modulo three, respectively, and their inverses. In the first board the third row starts with the minority and a majority, of coefficients \(1,2\) on the same direction. In the second board the third row starts with a majority and the minority, of coefficients \(-4,-2\). Each pair has equal depth. The flex contradiction from §2 excludes both.

**Independent algebraic certificate, suggested by the Programme B author and replayed here.** Put \(V=(0,1)\) in the first array and \(V=(-2,-2)\) in the second, and read the repeated first mark as \(R\). In both arrays there are packets \((R,R,-5V)\) and \((R,4V,2V)\). Their products give \(w(R)^2=w(5V)\) and \(w(R)w(4V)w(2V)=1\). Eliminating \(w(R)\) yields
\[
 w(5V)w(4V)^2w(2V)^2=1.
\]
Use \(Y=y(V)/K\), which has degree at most two over \(\mathbb Q\). Our replay constructs \(y(2V)/K\) and \(y(4V)/K\) by two tangent doublings, and \(y(5V)/K\) by the chord through \(V,4V\) on \(y^2=x^3+1\). Exact cancellation gives a primitive numerator of degree 48, irreducible by both SymPy factorization and PARI's irreducibility test. The denominators in the group formulas are valid at a nontorsion \(V\), and all three Cayley values in the identity are finite and nonzero. This is therefore a second exclusion of the same two arrays, independent of their local depths. It extends to any lattice with these two exact packets. [One-variable replay](part4_multiples10.py)

The degree-48 numerator has leading coefficient 269, and its reduction modulo 5 is coprime to \(Y^{25}-Y\). The leading term survives reduction, so Gauss's lemma precludes any rational factor of degree one or two independently of a claim about full irreducibility. The modular check uses only the numerator and arithmetic in \(\mathbb F_5[Y]\). The two proofs agree with the Programme B author's census of the last leaves.

## 5. The determinant-free complement

**Proved here, finite predicates and their scope.** The incidence part of the complement is exact: avoid a repeated doubling pair, use the single-chord twist restriction when its word is zero, and apply the multiple-map test on precisely the cut or dependent supports of §1. The additive-rectangle exclusion then rules out nine four-slot exact equalities, independently of \(\Delta\). The local predicates in §2 depend both on these integer directions and on a choice of residue model and footprint. A candidate remains at a prime if at least one of its footprints survives every applicable test there. Exact torus dimension three or four, a packet type, or a zero minor alone does not determine that set. The determinant-four array in the Part I referee report is a concrete witness: it passes the combinatorial cuts with four Cayley parameters. It has no monomial doubling or two-chord character and reduces to a rejection at \(p=5\). The smallest determinant with any leaves after the older real and Cayley tests in the strict no-opposites word-bound-two replay is six. Those two use the transverse criterion. The smallest with a leaf after the cubic stage is eight and after the rectangle stage is ten. These are minima in the replayed ranges. [Determinant-four witness](../../reviews/coupled-packets/REVIEW.md#16-section-6-size-of-the-remaining-search-count_growthpy-find_delta4py)

**Proved here, an unbounded family passing any prescribed finite set of current tests.** This statement concerns integer configurations, with no bound on their primitive packet words. Fix any finite set \(\mathcal P\) of inert primes and any required finite precision for the trace congruences. Take an alternating signed four-cycle \(\varepsilon_i\in\{0,\pm1\}\) in packet order, zero off its support, and pin a positive cycle edge to \(U=(1,0)\), an off-cycle edge to \(V=(0,1)\). For all other slots require \(v_i\equiv(\varepsilon_i,0)\bmod M\), where \(M\) is a multiple of \(6\prod_{p\in\mathcal P}p^k\) for the desired \(k\ge2\). The two pinned slots are unchanged. At each selected prime use the good square model and the basis footprint \((G,O)\) where \(G=(2,3)\). The projected packets are exactly \((G,-G,O)\) or \((O,O,O)\). Thus every homogeneous trace congruence has the constant torsion solution, and the Jacobian vanishes modulo \(p\). If its integral rank is zero, the cubic homogeneous trace has the common direction \((1:0)\) modulo \(p\), since along that direction the given projected packets continue to cancel to degree three. If its integral rank is positive, the unit-pivot cubic test does not apply. This exhibits survivors of the tests at each prescribed prime even at higher fixed congruence precision. A common negative twist sign is compatible with these finitely many square-unit conditions by CRT on \(B\).

For the real inequality stage, choose desired logarithms \(m_i/L\) strictly between \(-1/2\) and 0, strictly increasing along each ordered additive axis, with \(L\) a sufficiently large prime coprime to \(M\). Give the pinned basis points those logarithms and impose the resulting linear congruence modulo \(L\) at each other slot so the desired logarithm is achieved. These congruences are solvable since the first pinned numerator is nonzero modulo \(L\). The separate Cayley-order inequalities also have a solution, by choosing Cayley angles \(-1/3+\epsilon(a_i+b_j)\) in additive order with ordered zero-sum triples \(a_i,b_j\) and sufficiently small positive \(\epsilon\). Each packet angle sum is \(-1\).

Inside the resulting full-rank congruence cosets choose an affine family with generic growth directions for the seven unpinned labels. This can be done by taking \(v_i=b_i+NML g_i\) with integral \(g_i\). Outside a finite union of proper polynomial zero sets in the seven independent \(g_i\), the arrays, for all sufficiently large \(N\), have no parallel pair, no exact rectangle equality, no transverse packet direction \(\det(v_P+v_Q,v_R)=0\), and no packet word in any prescribed finite list. These polynomial conditions are proper even with the two pins, as the remaining labels can be moved independently and the pins are independent. There is then no Cayley character forcing doubling, chords or a one-variable multiplication relation. The pins give \(\mu=1\) for the Euclidean form and force \(\Delta\) to grow. If imposing the scalar \(h/q<100\) tests on both axes, choose rational growth vectors near \((i,j)\) at the unpinned additive positions \((i,j)\) and clear denominators by one positive factor. In each axis family some extreme-end pair has neither endpoint pinned. This gives both squared diameters at least \(3\) times the squared overall growth scale, while the largest squared norm is at most \(10\) times the same scale for large \(N\). Both diameter floors hold.

This gives an unbounded complement to fixed finite-prime characteristic tests together with the exact lattice and real inequalities used here. It does not show simultaneous survival at every inert prime or impose the actual rational packet traces at a nontorsion tuple. No configuration is known here to meet those stronger demands. The new bounded exclusion relies on actual residue and lifting arithmetic beyond the metric inequalities. [Metric setting](PART3.md#4-what-would-cover-the-uniform-target) · [Real Cayley-order replay](cayley_order.py)

## 6. Replay and status

**Exact computation, with independent checks.** Below use `PYTHON` for a Python executable with SymPy and cypari2. This replay separates optional early rectangle counting from the first-failure census. The commands can be run one determinant at a time. The determinant-five orbit set is cross-checked against the independent enumerator of Part II. At \(p=5\), all 1,134 keys agree in the old inert screen, the new lift engine and direct finite point arithmetic. The exact set of 170 determinant-five rectangle failures agrees between the C++ test and an independent additive-difference calculation. A separate exact chord-coordinate test checks the cubic expansion modulo \(5^4\), and the independent modulo-25 arithmetic covers both good lift tables. An initial local C++ sample peaked at about 12 MiB, and the Python lift sample through 71 at about 82 MiB. The compute slot was busy for the attempted pilot, and the computations were run locally.

```sh
cd classical/coupled-packets
scratch="$(mktemp -d)"
primes='5 11 17 23 29 41 47 53 59 71'
nice -n 19 c++ -O3 -std=c++17 -DCUBEGRID_NO_OPPOSITES bounded.cpp -o "$scratch/bounded"
nice -n 19 c++ -O3 -std=c++17 local_screen.cpp -o "$scratch/local"
nice -n 19 c++ -O3 -std=c++17 formal_boundary.cpp -o "$scratch/refine"

for d in 4 5 6 7 8 9 10 11; do
  nice -n 19 "$scratch/bounded" "$d" 2 "$d" > "$scratch/boards-$d"
  nice -n 19 "$scratch/local" "$d" --ledger $primes \
    < "$scratch/boards-$d" > "$scratch/ledger-$d"
  nice -n 19 "$scratch/local" "$d" --rectangle-census < "$scratch/boards-$d"
  nice -n 19 awk '/^\(/ && /\tpass$/ {sub(/\tpass$/, ""); print} /^delta /' \
    "$scratch/ledger-$d" > "$scratch/local-$d"
  real_input="$scratch/local-$d"
  if [ "$d" -eq 10 ]; then
    nice -n 19 "$scratch/refine" "$d" $primes < "$real_input" \
      > "$scratch/early-$d" 2> "$scratch/refine-$d.log"
    echo "delta $d" >> "$scratch/early-$d"
    real_input="$scratch/early-$d"
  fi
  nice -n 19 "$PYTHON" -B real_log_screen.py < "$real_input" > "$scratch/real-$d"
  nice -n 19 "$PYTHON" -B multiples_cayley.py --all --witnesses \
    < "$scratch/real-$d" > "$scratch/cayley-$d"
  nice -n 19 sed -n 's/ undecided .*//p' "$scratch/cayley-$d" > "$scratch/tail-$d"
  if [ "$d" -ne 10 ]; then
    nice -n 19 "$scratch/refine" "$d" $primes < "$scratch/tail-$d" \
      > "$scratch/refined-$d" 2> "$scratch/refine-$d.log"
    tail_input="$scratch/refined-$d"
  else
    tail_input="$scratch/tail-$d"
  fi

  nice -n 19 "$PYTHON" -B part4_boundary.py --no-cubic $primes \
    < "$tail_input" > "$scratch/lifts-$d"
  nice -n 19 sed -n 's/ open .*//p' "$scratch/lifts-$d" > "$scratch/cubic-in-$d"
  nice -n 19 "$PYTHON" -B part4_boundary.py $primes \
    < "$scratch/cubic-in-$d" > "$scratch/cubic-$d"
  nice -n 19 awk '/\) open /' "$scratch/cubic-$d" > "$scratch/rect-in-$d"
  nice -n 19 "$PYTHON" -B part4_rectangles.py < "$scratch/rect-in-$d" > "$scratch/rect-$d"
  nice -n 19 sed -n 's/ open .*//p' "$scratch/rect-$d" > "$scratch/flex-in-$d"
  nice -n 19 "$PYTHON" -B part4_boundary.py --flex $primes \
    < "$scratch/flex-in-$d" > "$scratch/flex-$d"
  nice -n 19 "$PYTHON" -B part4_census.py "$d" "$scratch/ledger-$d" \
    --cayley "$scratch/cayley-$d" --refine "$scratch/refine-$d.log" \
    --stage lift "$scratch/lifts-$d" --stage cubic "$scratch/cubic-$d" \
    --stage rectangle "$scratch/rect-$d" --stage flex "$scratch/flex-$d" \
    --emit > "$scratch/certificates-$d"
  tail -1 "$scratch/certificates-$d"
done

nice -n 19 "$scratch/local" 5 --rectangle-census --witnesses \
  < "$scratch/boards-5" > "$scratch/rectangle-keys-5"
nice -n 19 "$PYTHON" -B check_part4.py "$scratch/rectangle-keys-5" < "$scratch/ledger-5"
nice -n 19 "$PYTHON" -B check_part3_enumeration.py ordinary \
  ../../reviews/coupled-packets/out/part2_independent_D5.keys "$scratch/boards-5"
nice -n 19 "$PYTHON" -B part4_multiples10.py < "$scratch/flex-in-10"
```

**Lean candidates.** For the incidence matrix on \(K_{3,3}\), characterize supported integer characters by constant potentials on connected components. Check the eight character columns, their proportional and chord relations, and the nine additive rectangle characters. For the six-element rational torsion table, check the nine sorted trace triples, the Jacobian row formulas and the cubic trace formulas. At \(\Delta=10\) check the packet pairs \((R,R,-5V),(R,4V,2V)\) in both arrays, the numerator obtained by exact rational-function substitution, and the mod-5 gcd with \(Y^{25}-Y\). The equal-depth flex certificate needs only the formal unit-multiplication identity and the divisor of \(w\).
