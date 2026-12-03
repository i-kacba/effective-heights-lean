# Local solubility of the first full-support profiles

**Written proof with exact certificates, awaiting review.** Both \((2,3,5)\) and \((2,5,3)\) have strict local boards over every completion of \(\mathbf Q\). The genus-853 root components give the good-prime threshold \(p\ge2{,}950{,}013\). The finite certificate covers all 213,455 primes through that threshold and the six larger primes on the sufficient exceptional list. Neither profile is locally excluded. [Finite scan](part8-scan.out) · [Exceptional-prime factorisation](part8-bad.out) · [Exceptional witnesses](part8-bad-witnesses.out)

## 1. The curve and strict lifts

Write the cells as \(m+iS+jD\) for \(i,j\in\{-1,0,1\}\). For each triangle use a genus-853 **root component** \(X\) from the signed relation and adjoining cell roots, mapping with degree 16 to the normalization of the degree-73 plane **value** curve. These 16 root components are geometrically integral over \(\mathbf Q\) and are isomorphic there. An open value point certifies a board only after imposing all the cell-root conditions. On \(m=1\) these are \(z_{ij}^2=1+i s+j d\), with \(d=D/m\), \(s=S/m\). For any lifted strict point on this model the marked ordinates are the products of the chosen row roots. The Kummer relation then gives a choice of their signs with the exact word: the three multiplication abscissae are the abscissae of points whose signed sum is \(O\). This follows by the chord identity on the Kummer line. One may discard the finitely many pole or exceptional abscissae when choosing a point in a local open arc. [Refereed curve model](../../reviews/squares-profile-curves/REVIEW.md#3-claim-iii-the-triangles-235-and-253) · [Value/root distinction](../../reviews/squares-depth/REVIEW-PART3.md)

The search also has a chart with \(D=1\) on the fixed elliptic curve \(E:y^2=x^3-x\). There it checks the actual marked points in order, and all nine numbers \(x(P_i)+j\) in \(\mathbf F_p\). With the coefficient \(-5\) on \(R\), the points in coefficient order \(2,-5,3\) are
\[
  R+3Q,\qquad R,\qquad R-2Q .
\]
They satisfy the signed relation directly. The position order is \((R+3Q,R-2Q,R)\) for 235 and \((R+3Q,R,R-2Q)\) for 253. The progression equation is \(x(P_-)-2x(P_0)+x(P_+)=0\). The primitive relation kernel in \(E^3\) is smooth, and the progression cuts it transversely when the coefficient row and the row \((y(P_-),-2y(P_0),y(P_+))\) are independent. This is the invariant-differential Jacobian test, valid for odd \(p\). A witness with nine distinct nonzero squares and independent rows lifts by smoothness to the signed relation locus over \(\mathbf Z_p\). Unit square roots then lift, and all differences remain nonzero. The central value is a square unit, so dividing by it puts the lift on the primitive central chart.

A fallback uses a smooth residue on the plane chart \(m=1\) **together with nine nonzero square residues**. The nonzero plane gradient gives a local Hensel arc. At odd \(p\) all nine roots continue as analytic units, and the arc can avoid the finitely many intersections of the characteristic-zero curve with the collision lines and the exceptional multiplication loci. This remains a valid lift when two entries coincide modulo \(p\), or \(d\equiv0\bmod p\). An isolated residue with a vanishing cell or a zero plane gradient needs a separate lifting argument. [Earlier strict-disc checks and tangent arc](../profile-curves/PART2.md#5-the-two-remaining-triangles) · [Independent second digits and tangent checks](../../reviews/squares-profile-curves/REVIEW-PART2.md#4-claims-df)

## 2. A good-reduction certificate and the Weil threshold

Let \(F_b(t,u)\) be the bidegree-\((14,6)\) sextic, with \(b=-2\) for 235 and \(b=1\) for 253. Here \(t=1/x(Q)^2\) and \(u=x(R)/x(Q)\). Let \(D_b(t)\) be the degree-54 factor of multiplicity one in the discriminant in \(u\). In characteristic zero the signed cover, its halving pullback and the descended root cover branch only over \(0,1,\infty,D_b=0\) on the \(t\)-line. The geometric normal closure has order supported at \(2,3,5\), by the sextic \(S_6\) cover and the half-point extensions. [Branch and reduction proof](../profile-curves/PART3.md#4-the-simple-factors-of-the-two-root-jacobians) · [Referee](../../reviews/squares-profile-curves/REVIEW-PART3.md#1-claims-iii-what-exactly-is-proved)

A sufficient set of primes to exclude from the good-reduction argument is the support of
\[
 \Delta_b
 =30\,\operatorname{cont}(\operatorname{lc}_u F_b)\,
 \operatorname{cont}(\operatorname{disc}_u F_b)\,
 \operatorname{lc}(D_b)\,D_b(0)\,D_b(1)\,\operatorname{disc}(D_b).
\]
Outside this support the branch sections are disjoint after strict henselization, and the normalized sextic cover is generically separable of degree six along the special base. The base-change curve \(E_Q\) has smooth reduction there. The half-point extensions have no vertical ramification at the generic point either: the marked points extend over the integral trait by properness of the good elliptic model, and multiplication by two is étale. Purity gives étaleness away from the branch sections. At a section, a tame root of its parameter kills horizontal ramification by Abhyankar's lemma, with no vertical ramification. Descent gives the smooth tame root chart. This is the reduction argument of Part 3 applied at each prime passing the displayed integer certificate. In particular the normalization gives a smooth proper model, with the same genus as its generic fibre. Its special fibre stays geometrically connected by proper smooth specialization of connected components, hence geometrically irreducible. The integer \(\Delta_b\) supplies a sufficient exception list, so no assertion about every prime of actual bad reduction is needed.

Delete the nine cell lines, including \(m=0\), and the eight collision lines
\[
 D,\ S,\ D-S,\ D+S,\ D-2S,\ D+2S,\ 2D-S,\ 2D+S=0
\]
where each expression defines its own line. The pullback of a line to the generic root component has degree \(16\cdot73=1168\). The same number bounds the zeros of its specializing section on the smooth special fibre. One way to count is to extend the line bundle of degree 1168 to the smooth model via a horizontal divisor and divide the three plane sections by a common power of the uniformizer so at least one is nonzero on the special fibre. This includes any base points of the specialized sections in the discarded zero sets.

At the generic point of the good special fibre those sections still give the plane coordinates \(m,D,S\) from the three multiplication abscissae, normalized by \(D=1\). Their image cannot lie in any projective line. In fact such a line would give an extra linear equation in the three abscissae and 1. After using the progression equation, it would give \(\alpha x(R)+\beta x(R-2Q)+\gamma=0\) on the degree-six cover of \(E_Q\), with at least one nonzero coefficient. For generic \(Q\), the displayed rational function of \(R\) on \(E\) has two distinct possible pole sections, each of order at most two. If it is nonconstant its zero divisor has degree at most four, contradicting degree six. A nonzero constant cannot vanish either. Thus each specializing line section is nonzero, and the count of discarded geometric points is at most \(17\cdot1168=19{,}856\). On the remaining open chart the cell-root equations are integral and étale at each nonzero square cell. The rational functions giving their roots are integral there, since their squares are regular units and the normalization is normal. A smooth point from the Weil bound therefore supplies a strict local board on lifting.

In particular it suffices that
\[
 p+1-1706\sqrt p>19{,}856 .
\]
The exact integer cutoff for this sufficient inequality is \(p_0=2{,}950{,}013\). With \(M=19{,}856\), it follows by squaring \(p+1-M>0\) and checking \((p+1-M)^2>4\cdot853^2 p\) at \(p_0\) and failure at \(p_0-1\). The expression before squaring is increasing in \(p\) for \(p>853^2\).

## 3. Small places, finite search and checks

**Exact local branches.** The affine degree-73 polynomials \(f_{235},f_{253}\) are even in \(d\). At \((d,s)=(0,0)\), their constant values are \(-840,120\) and their \(s\)-derivatives are \(-34079,769\). Thus at 2, 3 and 5 the derivative is a unit. For \(d\in8\mathbf Z_2,3\mathbf Z_3,5\mathbf Z_5\), respectively, solve for \(s\) in the corresponding zero class. All cells remain units congruent to 1 modulo 8, 3 or 5, so all are squares. Deleting the collision values gives strict arcs. The cases at 2 and 3 are refereed, and 5 uses the same identities.

For the real place and every odd prime with \(2\) square, use \((d,s)=(1,0)\) on the plane curve and solve \(s=z w(z)\), \(z=1-d\). The tangent values of \(w(0)\) are \(-840/841,120/169\). The pairs \(1-w(0),1+w(0)\) are \((41^2,1)/29^2\) and \((7^2,17^2)/13^2\), respectively. For small nonzero square \(z\), the cells in the vanishing column are \(z(1+i w(z))\), while the other six approach 1 or 2. All nine are squares, and the real cells are positive. Each strict arc follows by deleting the collision parameters, using \(w(0)\ne0,\pm1\). This supplies the entire split-\(2\) class even at primes on the exceptional list. [Refereed constant-term and cusp checks](../../reviews/squares-profile-curves/REVIEW.md#3-claim-iii-the-triangles-235-and-253) · [Tangent certificates](../profile-curves/PART2.md#5-the-two-remaining-triangles)

**Earlier cross-checks.** The earlier independent enumeration checked the 31 primes \(7\le p<300\) with \(p\equiv3\bmod4\). It found a smooth all-unit disc for both profiles at all such primes apart from 253 at 7, where the tangent arc gives a strict lift. The verified strict points at \(122201,339841,7321,1310999,521041\) in Sector 23 Part 5 are additional test data on the indicated profiles. These primes are already in the split-\(2\) class. [Earlier enumeration](../profile-curves/PART2.md#5-the-two-remaining-triangles) · [Referee's direct checks](../../reviews/squares-profile-curves/REVIEW-PART2.md) · [Verified larger sample points](../../reviews/squares-sector23/REVIEW-PART5.md#2-claim-2-the-witnesses)

**Finite search.** For \(p\equiv3,5\bmod8\), a degree-six search tries a finite menu of \(x(Q)\) with \(x(Q),x(Q)\pm1\) nonzero squares, and obtains the two ordinate choices up to simultaneous sign. It substitutes \(t=1/x(Q)^2\) in \(F_b(t,u)\) and tries its roots as \(x(R)/x(Q)\). It tests the candidate \(R\)-ordinates by addition, verifies the progression and all nine distinct nonzero squares, and checks smoothness by the signed gradient of §1. The choice of sextic roots proposes candidates; the checks on the actual marks certify each accepted witness independently of the projection. If the fast search misses at a small prime, the fallback tries the entire \(m=1\) chart for a smooth all-unit residue. A failed search is a request for further local analysis, with the offending prime and profile reported. For example, an exact impossibility proof would have to cover the \(m=0\) chart where relevant and all surviving singular or nonunit discs. [Per-prime search](part8_search.py)

The independent replay rebuilds the plane factor by repeated chord addition, compares the full smooth unit-residue sets on eleven small primes by a literal grid search, and checks the signed relation via a separate elliptic group implementation. It also checks the two larger simultaneous witnesses directly. The replay agrees on all 22 small-prime residue sets, verifies the signed sample on the fixed elliptic curve and checks both published test points and the six signed witnesses at the larger exceptional primes. [Independent replay output](part8-check.out) [Independent small-prime checker](part8_check.py)

**Completed coverage.** For each triangle the scan certifies all 213,455 primes through \(p_0\). There were three origin cases and 106,669 tangent cases for each, 14 and 17 smooth unit discs on the plane chart respectively, and 106,769 and 106,766 signed witnesses. The exceptional integers have the following prime divisors above \(p_0\).

| Profile | Prime divisors of \(\Delta_b\) above \(p_0\) |
| --- | --- |
| \((2,3,5)\) | \(10086478417,\ 2758086805876683791,\ 31000427584825798760467126387\) |
| \((2,5,3)\) | \(21697573,\ 42532183118179,\ 167096978811265736834657375427439\) |

Of these, three use the tangent branch and three have signed witnesses with smooth lifts. The retained replay checks primality and reconstructs both integers from their factorizations. The large-prime scan checks both profiles at all six primes. All other primes above the cutoff satisfy the good-reduction criterion for the relevant triangle. [Complete finite scan](part8-scan.out) · [Integer certificates](part8-bad.out) · [Large-prime replay](part8-bad-witnesses.out)

## 4. Cost for further full-support profiles

For \((1,6,5)\) the refereed plane degree is 121 and root genus is 1429. The same 17 lines give a safe deletion bound of \(16\cdot121\cdot17=32{,}912\), hence the threshold \(8{,}233{,}855\) at good primes, from \(p+1-2858\sqrt p>32{,}912\). It also needs its own good-prime certificate and a per-prime model and lift checks. The degree-six shortcut above uses the specific norm-five presentation.

For a general primitive full-support word \((a,b,c)\) of even sum, put \(Q=a^2+b^2+c^2\). When the nonboundary plane curve is geometrically integral, the refereed formulas give plane degree \(2Q-2-\beta\) and root genus \(24Q-63+4\beta-32f-16r-32h\). Here \(\beta\) records a magnitude equal to the sum of the others, \(f\) and \(r\) record the finite and polar tangency exceptions, and \(h\) counts the off-diagonal critical values, at most two. At primes with a smooth geometrically integral model retaining the plane functions, use the same deletion bound \(17\cdot16(2Q-2-\beta)\). The resulting prime threshold grows as \(O(N^4)\) in norm \(N=\max(a,b,c)\) since \(Q\le3N^2\). Using the crude bounds \(g\le394{,}213\), plane degree \(\le32{,}854\) at \(N=74\) gives a sufficient cutoff \(621{,}633{,}429{,}922\). This can be reduced profile by profile. It is far beyond a batch application of the triangle sweep to the roughly 14,500 full-support residue survivors. Geometric integrality and good reductions still need certificates for profiles outside the verified norm-ten geometry list. At a fixed bad prime the remaining question is the existence of strict \(\mathbf Q_p\)-points on actual square charts. Residue survival alone neither certifies existence nor decides those cases. [Refereed genus formula and scope](../../reviews/squares-fibrations/REVIEW-FULL-SUPPORT.md)

The local certificates rule out an exclusion of either triangle by local solubility alone. The refereed Jacobian result already bounds positive-genus targets of maps from a root component over \(\mathbf Q,\mathbf Q(i),\mathbf Q(\sqrt2)\) below by genus 25. This bounds that class of global curve methods. No assertion about all global methods, other fields, or descent curves that are not quotients follows. [Refereed simple factors and quotient scope](../../reviews/squares-profile-curves/REVIEW-PART3.md#1-claims-iii-what-exactly-is-proved)

## State at the pause

- **Proved.** Both triangles have strict local points at every completion. The good-prime tail is covered by §2 and the remaining places by §3.
- **Computed and checked.** The scan covered every prime through \(2{,}950{,}013\). The certified factorizations gave six larger exceptional primes, all covered by the separate replay. The independent small-prime checker and the signed large-prime checks completed. The results are awaiting independent referee review.
- **Open.** The strict rational points on the two profiles. The existing genus-25 rational quotients and their known 43-adic discs are specific global targets. The rank bounds, annihilating functions or a global sieve image needed for such an argument are still missing. The larger-norm cost calculation above was not followed by a new search. [Existing arithmetic targets](../profile-curves/PART3.md#5-the-remaining-global-computation)
- **Replay.** Run from this directory with PARI through cypari2 and python-flint. The exceptional-prime scan consumes the six large primes output by the factorisation.

  ~~~bash
  nice -n 19 python3 -Bu part8_search.py --limit 2950013 > part8-scan.out
  nice -n 19 python3 -Bu part8_bad.py > part8-bad.out
  primes=( $(awk '$4=="prime" && $2+0>2950013 {print $2}' part8-bad.out) )
  nice -n 19 python3 -Bu part8_search.py --start 2950014 --limit 0 --extra "${primes[@]}" > part8-bad-witnesses.out
  nice -n 19 python3 -Bu part8_check.py > part8-check.out
  ~~~
