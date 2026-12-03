# Geometry of full-support axial relations

**Refereed written proof and exact computations.** For all 29 residual full-support profiles of norm at most ten, the plane curve is geometrically integral and the root curve has 16 geometrically integral components, all defined over \(\mathbb Q\) and isomorphic there. Each component has a rational sign and CM group of order 32. Its smallest quotient genus for that group is the genus of the CM plane quotient. None of the 29 has a genus-at-most-eight quotient by an involution, including involutions outside the exhibited group. The full automorphism groups and quotients by larger subgroups outside the exhibited group remain undetermined.

The genus formula below applies whenever the nonboundary plane curve is geometrically integral, with a critical-point test of degree at most two and two explicit tangent exceptions. One exception occurs in the bounded list. For \((1,10,7)\) the plane, CM and root genera are \(218,108,3505\). For each norm-five triangle they are \(52,25,853\), and the plane degree is 73. [Earlier norm-five calculation](../profile-curves/REPORT.md#2-components-genera-and-fixed-maps) · [Earlier review](../../reviews/squares-profile-curves/REVIEW.md#3-claim-iii-the-triangles-235-and-253)

## 1. Models and formula

**Written proof, notation.** Let \(a,b,c>0\) be primitive magnitudes with even sum and norm at least five. Put \(Q=a^2+b^2+c^2\) and let \(E:y^2=x^3-x\). In the connected kernel \(A=\ker(a,b,c)\subset E^3\) use the signed progression equation
\[
        x(P_-)-2x(P_0)+x(P_+)=0.
\]
Signs of the word can be absorbed into the points. Denote the closure of the finite distinct-abscissa locus by \(\Gamma\) and its normalization by \(C\). Let \(B\) be the normalization of the nonboundary Kummer plane locus and \(U\) the quotient of \(B\) by transverse reflection. In the statements below integrality means that the entire nonboundary plane locus is geometrically integral.

Let \(\beta=1\) if one magnitude equals the sum of the others and zero otherwise. Let \(f=1\) if \(b^2=2(a^2+c^2)\), and let \(p=1\) if \((a,b,c)=(A_0^3,2B_0^3,C_0^3)\) for positive coprime integers with \(A_0^2+C_0^2=2B_0^2\). Both indicators are zero when their conditions fail. Neither exception occurs for \(\beta=1\) in the stated norm range, and they cannot occur together. Let \(h\) count the distinct admissible roots of the quadratic critical test in §2 which actually satisfy the signed relation. Thus \(0\le h\le2\). Under geometric integrality,
\[
\begin{aligned}
 \deg B_{\rm plane} &=2Q-2-\beta,\\
 g(C)&=3Q-5-4f-2p-4h,\\
 g(B)&=(3Q-12+2\beta-2f-2p)/2-2h,\\
 g(U)&=(3Q-18+4\beta)/4-h,\\
 g(\text{root component})&=24Q-63+4\beta-32f-16p-32h .
\end{aligned}
\]
The formulas use the signed-kernel model of the norm-five triangle proof. They include the unbalanced profiles and both types of exceptional tangency. [Signed-kernel precedent](../profile-curves/REPORT.md#2-components-genera-and-fixed-maps)

## 2. Singularities of the signed divisor

**Written proof, divisor and irreducibility criterion.** The divisors \(D_i=\{P_i=O\}\) on \(A\) have self-intersection zero, and \(D_iD_j=n_k^2\) for the remaining magnitude \(n_k\). The latter counts the points of \(E[n_k]\), since the projection to the two polar coordinates is an isogeny. Clearing the progression poles gives class \(2\sum_iD_i\) and self-intersection \(8Q\). No \(D_i\) is a component, because generically along it only one term has a pole. At step zero the abscissae coincide, so a curve there is a signed diagonal. A single such diagonal exists exactly when \(\beta=1\) and has multiplicity one, since the generic differential of the progression is nonzero for norm at least five. It meets \(2\sum D_i\) in six and has self-intersection zero. Thus \(\Gamma^2=8Q-12\beta\).

On the nonboundary plane locus all abscissae move if the plane curve is integral of degree greater than one. The Kummer equation gives opposite ordinate lifts into \(A\). Two inequivalent sign choices, modulo simultaneous reversal, would make one coordinate torsion of fixed order by subtracting the two relations. Hence the generic signed degree is two. A simple branch at the triple pole is fixed by inversion on the normalization, since the differential of inversion is scalar. Such branches exist by the tangent calculation below. On a component preserved by inversion the involution acts nontrivially since its ambient fixed set is finite. Thus that component has degree two over \(B\), proving geometric integrality of \(\Gamma\) when the plane locus is integral. [Plane elimination](../profile-curves/REPORT.md#1-minimal-profiles-and-the-3-adic-exclusion)

**Written proof, poles.** The \(Q-3\) points with exactly two poles are ordinary nodes with two distinct tangents, given by the nondegenerate quadratic in the two polar coordinates. At the triple pole use additive elliptic parameters \((u,v,w)\) with \(au+bv+cw=0\). The tangent polynomial is
\[
   v^2w^2-2u^2w^2+u^2v^2.
\]
The coefficient line meets no coordinate node of this quartic. It has four simple directions in the regular unbalanced case. With a diagonal removed there are three simple residual directions.

For the exceptional case, differentiating \(u^{-2}-2v^{-2}+w^{-2}\) on the coefficient plane shows that a multiple direction requires
\[
a^{2/3}\zeta_1-2^{1/3}b^{2/3}\zeta_2+c^{2/3}\zeta_3=0,\qquad \zeta_i^3=1.
\]
Over \(\mathbb Q(\zeta_3)\) the three radicals are eigenvectors for the cubic Kummer Galois action. Their characters must all agree, since a character represented once cannot cancel in a linear relation. Their ratios are then rational up to cube roots of unity. A rational number which is a cube over \(\mathbb Q(\zeta_3)\) is a rational cube. Reading prime valuations gives \(a:c=A_0^3:C_0^3\) and \(b:a=2B_0^3:A_0^3\) after common scaling. After division by \(\zeta_2\), comparing imaginary and real parts forces the other two roots of unity to equal one. This gives \(A_0^2+C_0^2=2B_0^2\), which also shows the primitive cube triple has no common factor two. Hence the multiple direction is unique. The Hessian of the reciprocal-square form is nondegenerate in three variables. Its restriction to the coefficient plane has the radial line in its radical and has rank one, since a nondegenerate ternary quadratic form has no two-dimensional totally isotropic space. The contact is therefore exactly double.

This cube exception is unbalanced outside norm two. Equality \(2B_0^3=A_0^3+C_0^3\) contradicts strict convexity unless \(A_0=C_0\). If the larger endpoint equals the sum of the other endpoint and centre, put \(z\) equal to the ratio of the smaller to the larger endpoint cube root. Squaring the equality gives \(z^6-3z^4-4z^3-3z^2+1=0\), or \((z+z^{-1}+2)((z+z^{-1})^2-2(z+z^{-1})-2)=0\), which has no positive rational solution. The two tangent exceptions are disjoint by strict convexity of \(x^3\) applied to \(A_0^2,B_0^2,C_0^2\). At the double polar direction the next homogeneous term after clearing is proportional to \(u^2v^2w^2(u^2-2v^2+w^2)\), using \(x(z)=z^{-2}+z^2/5+O(z^6)\). At that direction the last factor is proportional to \(A_0^{-2}-2B_0^{-2}+C_0^{-2}\), which is nonzero by strict convexity of the reciprocal. After the first blowup the local type is a tacnode, with two branches of slopes differing in order two of the radial parameter. This adds two to the ordinary fourfold delta invariant. Inversion fixes both branches there, while CM exchanges them.

**Written proof, finite two-torsion.** The two odd coefficients force their two two-torsion coordinates to agree. The progression then implies that all three agree whenever all are finite and two-torsion. At each finite diagonal point \(T\), with \(e=x(T)\in\{0,1,-1\}\), the tangent form is \(u^2-2v^2+w^2\) restricted to the coefficient plane. Its degeneracy criterion is \(b^2=2(a^2+c^2)\) by the determinant of the restricted diagonal form. Equality in the balanced case requires the primitive magnitudes \((1,2,1)\). Without degeneracy there are two branches in the unbalanced case and one residual branch in the balanced case. A tangent has all three coordinates nonzero. A vanishing coordinate would force the ratio of the other two to be both rational by the relation and one of \(\pm i,\pm\sqrt2,\pm 1/\sqrt2\) by the tangent equation.

In the degenerate case scale the null direction to \((a,-b/2,c)\), with \(a\ne c\). Writing \(x(T+z)=e+Az^2+Bz^4+\cdots\) gives \(A=3e^2-1\), \(B=eA\) by \(x''=6x^2-2\). For \(e=\pm1\), the next form along the null direction is a nonzero multiple of \(a^4+c^4-b^4/8=(a^2-c^2)^2/2\). The analytic type is \(Y^2+X^4=0\), with delta two. For \(e=0\) the quartic term vanishes and the coefficient of \(z^6\) in \(x(T+z)\) is \(1/5\). The null-direction factor is \(a^6+c^6-b^6/32=3(a^2+c^2)(a^2-c^2)^2/4\). The type is \(Y^2+X^6=0\), with delta three. These statements follow by removing the nondegenerate transverse variable via the analytic splitting lemma. The transverse critical section starts in order three for \(e=\pm1\) and order five for \(e=0\), so it does not change the stated leading coefficients. Inversion exchanges the two branches at each of \(e=\pm1\) and fixes the two at \(e=0\). CM exchanges the latter since it multiplies the radial variable by \(i\) and the transverse variable by \(i\), while the branch separation is cubic. The total finite diagonal delta in this case is seven instead of three.

**Written proof, off-diagonal critical test.** At any remaining finite singularity the three ordinates are nonzero and \(w_i y_i\) are proportional to \((a,b,c)\), for \(w=(1,-2,1)\). A finite point of step zero with nonzero ordinates could be critical only for magnitudes proportional to \((1,2,1)\). Write \(M=x(P_0)\), \(s=(x(P_+)-M)/M\), \(V=M^2\). The two squared gradient equations are
\[
\begin{aligned}
 A_-V+B_-&=0 ,&\quad A_-&=b^2(1-s)^3-4a^2,& B_-&=4a^2-b^2(1-s),\\
 A_+V+B_+&=0 ,& A_+&=b^2(1+s)^3-4c^2,& B_+&=4c^2-b^2(1+s).
\end{aligned}
\]
Eliminate \(V\) with \(A_-B_+-A_+B_-\). This is cubic with leading coefficient \(-4b^2Q\), with a factor \(s\). At a nonzero root the first equation cannot have both coefficients zero, so recover \(V\) uniquely where admissible. Discard \(V=0,1\) and check the actual signed relation after reconstructing the ordinates from one common proportionality factor. The four choices of \(M,y_0\) are one CM orbit. This is an exact algebraic test, including when a multiplication pole occurs.

At any point counted by \(h\), locally express the signed relation as a sum of the three elliptic integrals in the abscissae restricted to the progression plane. Its two derivative ideals are locally the displayed gradient equations, since squaring nonzero quantities gives the same local ideal up to units. The Milnor number is the multiplicity of the eliminated admissible root, at most two. The singularity has delta one in either case by the plane \(A_1,A_2\) classification. Thus each surviving critical value adds four to the total delta. It is free for CM and inversion. For the bounded list the replay certifies \(h=0\) using the necessary Kummer polynomial, which avoids reconstructing the ordinates. [Local certificate](full_support_check.py)

## 3. Plane, CM and root genera

**Written proof.** All three projections move on any component of the signed progression with distinct abscissae. If one point were constant, the other two maps to \(E\) on the corresponding elliptic fibre of \(A\) would have the same polar support by the progression. Their isogenies would then have equal degrees, while the relation makes their differential ratio real rational. The ratio would be \(1\) or \(-1\), so their two leading polar coefficients would agree. No two progression weights sum to zero. This also supplies the moving-abscissa condition for the geometric integrality criterion.

Adjunction on \(A\) gives arithmetic genus \(1+4Q-6\beta\). The pair-pole delta sum is \(Q-3\). At the triple pole the delta is \(3\) for the residual balanced cubic and \(6+2p\) otherwise. At affine diagonal points the delta sum is \(0\) in the balanced case and \(3+4f\) otherwise. Subtracting these and \(4h\) gives the genus of \(C\). In the plane map \((m:D:S)=(x(P_0):1:x(P_+)-x(P_0))\) an affine linear coordinate chosen generically has pole order two on each branch over a pair pole and over the triple pole. Even in the polar exception all four triple branches have radial order one. The total degree on \(C\) is \(4(Q-3)+2(4-\beta)\). Dividing by the signed degree two gives the plane degree in §1.

Simultaneous inversion fixes \(16-4\beta-4f\) branches on \(C\). The contribution from pair poles is six, because the even coefficient is the only slot allowing a nonzero two-torsion point while the other two are poles. The triple pole gives \(4-\beta\), and the finite diagonal contributes \(6-3\beta-4f\). The tangent direction at each fixed pair-pole branch moves all three coordinates. If one of the velocities in the pole slots vanished, both would vanish by their quadratic tangent equation. If the remaining finite velocity vanished, the pole ratio would be rational by the relation, whereas the pole tangents give ratios with square \(-1,2,\) or \(1/2\). The fixed-branch count gives \(g(B)\) by Riemann–Hurwitz.

Multiplication by \(i\) induces \(d\mapsto-d\) on \(B\). For a point of \(B\) fixed by this involution, its signed lift must obey \([i]P=\pm P\) simultaneously. Every coordinate must be \(O\) or \(T_0=(0,0)\), as the kernels of \(i-1\) and \(i+1\) agree. There are \(4-\beta-2p\) fixed triple-pole branches, two pair-pole branches with remaining coordinate \(T_0\), and \(2-\beta-2f\) finite diagonal branches. This gives \(g(U)\).

**Written proof, all root components under geometric integrality.** After adjoining the moving twist root, the nine roots are the three triples parametrized by elliptic half-points \(H_i\in E\) with \([2]H_i=P_i\). For one fixed sign word and the level \(\sum_i n_i H_i=O\), this is the pullback of \(C\) to \(A\) by \([2]\). It is connected. Otherwise some index-two isogeny over \(A\) would split its normalized pullback. The pullback of \(\Gamma\) by that isogeny would then have two components exchanged by translation. Their intersection number is \(\Gamma^2/2\) by numerical equivalence. They can intersect only above the singular points of \(\Gamma\), where the total intersection is at most twice its total delta. This contradicts \(\sum\delta<\Gamma^2/4\). Indeed the sum is at most \(Q+8\) in the balanced case and \(Q+18\) otherwise, with \(Q\ge27\). As \([2]\) is étale, the argument counts the intersections at each lifted singularity with the same local delta bound. The deck group of the signed pullback is therefore \(A[2]\) of order 16. [Half-point surface model](../covers/REPORT.md#geometric-model-after-adjoining-the-twist-root)

Descending this pullback by simultaneous inversion leaves a root component \(R\) of degree 16 over \(B\). The other three levels \(\sum_i n_i H_i\in E[2]\) are obtained by translating coordinates by rational two-torsion. These translations commute with simultaneous inversion. The four choices of relative signs of the word likewise act by rational root sign changes. All 16 components are distinct on the generic locus and are \(\mathbb Q\)-isomorphic. Their total degree over \(B\) is 256, the entire degree of the root pullback.

The double cover \(C\to B\) ramifies at its fixed branches. At a triple pole all lifts \(H_i\) are two-torsion, so inversion on the pullback has fixed branches too and the order in \(R\to B\) is one. At any other fixed branch no lift has all \(H_i\) of order two, so the inertia in \(R\to B\) is two. Thus the branch count of the degree-16 cover is \(12-3\beta-4f\). Riemann–Hurwitz gives the root genus of §1.

## 4. The rational automorphism subgroup and all its quotients

**Written proof.** On the component with signed level zero, translations by \(A[2]\) give the sign automorphisms over \(B\). Multiplication by \(i\) on all three half-points induces transverse cell reflection after descent. To see the rational formula, reverse the outer roots in each row and multiply the normalized roots by \(-i\), accounting for the change of \(\sqrt d\). The half-point formula then sends \((x,y)\) to \((-x,iy)\). The original root operation is rational over \(\mathbb Q\). Its square is simultaneous inversion upstairs and is the identity downstairs. Thus the sign and CM subgroup is \(G=A[2]\rtimes C_2\) of order 32, with fixed field \(\mathbb Q(U)\). On the other 15 components one transports it by the rational isomorphisms above. If \(a=c\), endpoint reflection gives a further rational automorphism commuting with the CM operation and preserving the sign subgroup. No bounded residual profile here has \(a=c\).

Here is the inertia list for \(R\to U\). Write \(T_\pm=(\pm1,0)\). For \(T\in E[2]\) let \(P_{\rm diag}(T)=(T,T,T)\) and let \(P_{\rm even}(T)\) have \(T\) in the even slot and \(O\) elsewhere. At a fixed signed tuple \(P\) of CM with some coordinate nonzero choose any \(H\in A[4]\) with \(2H=P\). Then \(H-iH\in A[2]\), and the inertia generator on \(R\) is \((H-iH,i)\), of order four with square \(P\). The choices of \(H\) conjugate this generator by translations. At a signed branch fixed by inversion alone the generator is translation by \(P\). At a simple triple-pole direction the generator is conjugate to the image of \(i\), of order two on \(R\).

| Base branches on \(U\) | Number | Inertia generator |
|---|---:|---|
| Simple triple-pole direction | \(4-\beta-2p\) | \(i\) |
| Even-slot pair poles with \(T_+,T_-\) paired by CM | 2 | translation by \(P_{\rm even}(T_+)\) |
| Even-slot pair poles with \(T_0\) | 2 | \((H-iH,i)\) for \(P_{\rm even}(T_0)\) |
| Finite diagonal with \(T_+,T_-\) paired, if \(f=0\) | \(2-\beta\) | translation by \(P_{\rm diag}(T_+)\) |
| Finite diagonal with \(T_0\), if \(f=0\) | \(2-\beta\) | \((H-iH,i)\) for \(P_{\rm diag}(T_0)\) |
| Two exchanged finite diagonal branches with \(T_0\), if \(f=1\) | 1 | translation by \(P_{\rm diag}(T_0)\) |

A repeated polar direction contributes no inertia on \(R\to U\). Its two normalized branches are exchanged by CM and inversion fixes both their signed lifts and their half-point lifts. At the two finite \(\pm1\) tacnodes in the case \(f=1\), the four branches form one free CM orbit. Off-diagonal critical points also have trivial inertia.

For every subgroup \(J\le G\), put \(n=[G:J]\) and let \(o_J(g)\) be the number of orbits of an inertia generator \(g\) on the cosets of \(J\). Then the complete genus formula for these quotients is
\[
             g(R/J)=1+n(g(U)-1)+\tfrac12\sum_g (n-o_J(g)),
\]
using each branch of the list with its repetition. All these quotients are defined over \(\mathbb Q\). Their least genus is \(g(U)\), attained for \(J=G\), since every quotient still maps to \(U\). In the integral setup \(Q\ge27\) and \(h\le2\) give \(g(U)>8\) uniformly. The replay enumerates every subgroup for the bounded list and gives its genus on demand. On the norm-five cases it independently classifies subgroups by their intersection with \(A[2]\) and checks coset orbit counts by Burnside's formula. [Quotient replay](full_support_quotients.py)

**Written proof, arbitrary involutions.** Suppose \(R\) has a degree-two map to \(Y\) with \(g(Y)<g(U)\). Its field and the field of \(U\) generate the field of \(R\), since a proper compositum would force \(Y\) to map to \(U\). Castelnuovo–Severi gives
\[
                   g(R)\le32g(U)+2g(Y)+31.
\]
The difference \(g(R)-32g(U)\) is 53 in the balanced case, 81 in the regular unbalanced case, 49 at the finite tangent exception and 65 at the polar tangent exception. The off-diagonal correction cancels. Thus a degree-two quotient of genus at most eight is impossible under the same integrality hypothesis, independently of whether it is exhibited by the sign and CM group. The bound concerns the root curve \(R\). Involution quotients of the plane curve \(B\) and the signed curve \(C\), maps of degree at least three from \(R\), descent curves, and small Jacobian factors remain outside this bound. [Castelnuovo–Severi, Stichtenoth §3.11](https://doi.org/10.1007/978-3-540-76878-4)

## 5. Residual profiles through norm ten and replay

**Exact computation and replay scope.** All 29 have absolutely irreducible plane reduction at 101, certified by factorization over \(\mathbb F_{101}\) and a smooth point over that field with the full degree retained. The polar tangents are simple after the balanced diagonal is removed. All have \(h=0\), and exactly \((1,10,7)\) has \(f=1\). The author’s plane equations use the shared module [curves.py](../effective/curves.py). The genus replay is limited to the two norm-five triangles, where the independent chord implementation checks the multiplication maps and the two-torsion and inertia check reorganizes the same genus calculation. The subgroup script uses the \(h=p=0\) formulas. The referee supplies independent equations and checks, including completed numerical monodromy on \((1,5,2)\) and \((1,1,2)\). The displayed CM genus is the least genus of the quotients by the exhibited group in every row. [Independent referee checks](../../reviews/squares-fibrations/REVIEW-FULL-SUPPORT.md)

| Profiles | Plane genus | CM genus | Root genus |
|---|---:|---:|---:|
| \((2,3,5),(2,5,3)\) | 52 | 25 | 853 |
| \((1,6,5)\) | 88 | 43 | 1429 |
| \((1,7,6),(6,1,7)\) | 124 | 61 | 2005 |
| \((2,5,7)\) | 112 | 55 | 1813 |
| \((3,4,7),(3,7,4)\) | 106 | 52 | 1717 |
| \((4,7,7)\) | 165 | 81 | 2673 |
| \((6,5,7)\) | 159 | 78 | 2577 |
| \((1,3,8)\) | 105 | 51 | 1713 |
| \((3,5,8),(3,8,5),(5,3,8)\) | 142 | 70 | 2293 |
| \((1,9,2),(2,1,9)\) | 123 | 60 | 2001 |
| \((4,5,9),(4,9,5),(5,4,9)\) | 178 | 88 | 2869 |
| \((4,7,9),(4,9,7)\) | 213 | 105 | 3441 |
| \((7,2,9)\) | 196 | 97 | 3157 |
| \((7,8,9),(7,9,8)\) | 285 | 141 | 4593 |
| \((1,10,7)\) | 218 | 108 | 3505 |
| \((3,5,10),(5,3,10)\) | 195 | 96 | 3153 |
| \((3,10,7),(7,3,10)\) | 232 | 115 | 3733 |

The root components have no quotient of genus at most eight under the exhibited sign and CM group or under any involution over the algebraic closure. The smallest displayed rational target genus is still 25, for the two norm-five profiles. A determination of all automorphisms would require showing they preserve this cover structure or identifying additional symmetries. The calculations also leave open higher-degree maps to small genus that need not come from automorphisms, and a uniform geometric integrality proof for unbounded words.

Run from the repository root with Python 3, SymPy, cypari2 and python-flint for the first two commands. The subgroup arithmetic uses only the standard library.

    nice -n 19 python3 -B squares/fibrations/full_support_check.py --triangles
    nice -n 19 python3 -B squares/fibrations/full_support_check.py
    nice -n 19 python3 -B squares/fibrations/full_support_quotients.py --profile 2 3 5 --all-subgroups

The combined final replay on the bounded menu took about 24 seconds with peak RSS below 170 MiB.
