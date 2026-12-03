# The two norm-five triangles

**Independently refereed, including the geometric automorphism group in §2.** For either triangle \((2,3,5)\) or \((2,5,3)\), let \(X\) be any of its 16 root components. For each \(k=\mathbf Q,\mathbf Q(i),\mathbf Q(\sqrt2)\), **25 is the minimum positive genus of a curve \(C\) defined over \(k\) admitting a nonconstant map \(X_k\to C\) defined over \(k\)**. The sextic model below attains 25. For maps to arbitrary positive-genus targets over \(\overline{\mathbf Q}\), §2 gives degree bounds. An elliptic map has degree at least 37 and a genus-two map at least 36. The unique pencil of minimum degree has degree 24, and the full geometric automorphism group has order 32 and is defined over \(\mathbf Q\). The referee independently reproduced the sextic, both 25-dimensional constituents, the physical discs at 43 and the seven two-support branch calculations, and replayed the other constituent certificates. [First referee pass](../../reviews/squares-profile-curves/REVIEW-PART3.md#verdict) · [Referee's re-derivation of inertia and homology, including its inputs](../../reviews/squares-profile-curves/REVIEW-PART4.md)

**Open.** Both profiles still have physical residue discs at 43. There is no certified Mordell–Weil rank or global sieve image for either genus-25 Jacobian here. Excluding both triangles would raise the minimum residual sup norm to **six**. Its unique profile up to the menu symmetries is \((1,6,5)\), which also survives the separate full-support tests through 251. This implication uses the Part 2 exclusion of \((0,5,1)\). [Part 2](PART2.md) · [Full-support tests](../full-support/REPORT.md) · [Residual list replay](part3_two.py)

## 1. A sextic model of the genus-25 curve

**Written proof, using the earlier triangle normalization.** Work on \(E:y^2=x^3-x\). After aligning ordinate signs in the balanced relation, write the marked triple as \(R+3Q,R,R-2Q\), with the coefficient 2 on the first marked point, coefficient \(-5\) on the second and coefficient 3 on the third. These coordinates parametrize the entire relation kernel integrally. Indeed \(3Q=P_1-R,\ 2Q=R-P_3\) and subtraction recovers \(Q\). For 235 the positional labels in this order are \(-,+,0\); for 253 they are \(-,0,+\). The signed curve \(C\) is the normalization of the residual divisor after removing \(Q=O\) from
\[
 x(R+3Q)-x(R)+b\bigl(x(R-2Q)-x(R)\bigr)=0,\qquad
 b=-2\ (235),\quad b=1\ (253).
\]
Its projection to \(E_Q\) has degree six, by the three double poles as a function of \(R\) on a generic fibre. Put \(B=C/\{\pm1\}\) and \(U=C/\langle i\rangle\), where all endomorphisms act simultaneously. The earlier normalization gives genera \(109,52,25\) for \(C,B,U\). The plane degree of \(B\) is 73. [Triangle divisor, singularities and fixed points](REPORT.md#2-components-genera-and-fixed-maps) · [Referee's assessment](../../reviews/squares-profile-curves/REVIEW.md)

**Written proof and exact calculation.** Set \(t=1/x(Q)^2,\ u=x(R)/x(Q),\ v=y(R)/y(Q)\). In the normalized abscissa and relative ordinate the elliptic equation is \((1-t)v^2=u^3-tu\), and \(Q\) has coordinates \((1,1)\). Denote the normalized pairs for \(3Q,-2Q\) by \((k,y_k),(l,y_l)\). Put
\[
 n(k)=-u^3+3ku^2-tu-tk,\quad m=n(k)(u-l)^2+b\,n(l)(u-k)^2,\quad
 h=2(1-t)\bigl(y_k(u-l)^2+b y_l(u-k)^2\bigr).
\]
The two addition formulas give \(m=hv\). Taking the primitive numerator after removing the two pole sections from \(m^2-(u^3-tu)h^2/(1-t)\) gives \(F_b(t,u)\) of bidegree \((14,6)\). Its six generic roots and \(v=m/h\) recover the quotient \(U\), since a generic value of \(t\) has precisely the four CM choices of \(Q\). The replay constructs the polynomial exactly and independently obtains it from chord and tangent addition followed by a resultant. [PARI multiplication model](part3_sextic.py) · [Independent resultant](part3_check.py)

**Written proof with exact branch certificates.** The nonconstant factors of \(\operatorname{disc}_u F_b\) have (degree, multiplicity)
\[
 (1,3),(1,4),(2,2),(2,4),(4,2),(21,2),(54,1).
\]
The degree-54 factor \(D_b\) is separable, away from \(0,1,\infty\) and the leading coefficient. Each root gives a single transposition. Modulo 17, the fibres at \(t=12,15\) for 235 and \(t=2,6\) for 253 have cycle types \((6),(5,1)\) respectively. These cycles make the arithmetic group primitive. The geometric group is normal and contains a transposition. The graph of its arithmetic conjugate transpositions is connected by primitivity, so the geometric group is \(S_6\). The base changes to \(E_Q\) and to the \(x(V)\)-line for \(2V=Q\) retain \(S_6\). Both lie in the Galois 2-extension \(E_V\to\mathbf P^1_t\), branched only at \(0,1,\infty\). The only possible common nontrivial 2-quotient of \(S_6\) is sign, which ramifies at the 54 private branch values. On \(E_Q\) these give 216 simple branch values. That is the full Riemann–Hurwitz contribution \(2g(C)-2\), so there is no further branch on the signed elliptic base. [Discriminant and specialization](part3_sextic.py)

## 2. Halving, the unique pencil and its group

**Written proof.** On \(E_W\times E_V\) set \(R=2W,\ Q=2V\), and normalize the inverse image of \(C\), denoted by \(\widetilde X\). For \(e=0,\pm1\),
\[
 f_e(L)=\frac{(x(L)-e)^2-(3e^2-1)}{2y(L)},\qquad f_e(L)^2=x(2L)-e .
\]
Thus all the cell-root ratios are rational on this inverse image and invariant under simultaneous negation. The square-class rank four on \(C\) gives degree at least 16 on any component carrying the ratios. The entire étale base change has degree 16, so it is connected. The quotient \(X=\widetilde X/\{\pm1\}\) contains the root field of degree 16 over \(B\) and has precisely that degree. This gives its model over \(\mathbf Q\). Independent root-sign choices give the other isomorphic components. Translation by \(E[2]_W\times E[2]_V\) acts faithfully on \(X\). Simultaneous CM induces an involution \(\tau\) on \(X\) defined over \(\mathbf Q\), since complex conjugation changes \(i\) to \(-i\). [Square-class rank and geometric connectedness witnesses](REPORT.md#2-components-genera-and-fixed-maps)

**Written argument, independently re-derived by the referee.** The map \(x(V):X\to\mathbf P^1\) has degree 24. Its intermediate \(Y=X/E[2]_W\) has degree six and geometric monodromy \(S_6\). Work over \(\mathbf C\) and take a small disc about one of the \(8\cdot54=432\) points above a root of \(D_b\). It avoids the branch values of \(E_V\to\mathbf P^1_{x(V)}\), so choose one analytic lift \(V\) on this disc. This fixes the simultaneous sign. The six sheets of \(Y\) on the punctured disc then record the six choices of \(R\); the four halves \(2W=R\) of each choice form its packet of sheets of \(X\). On filling in the centre, the simple transposition of §1 gives four ordinary discs and one disc mapping by \(z\mapsto z^2\). Pulling back \([2]:E_W\to E_R\) to each of these five source discs gives four disjoint copies, since the isogeny is étale and the disc is simply connected. Consequently a loop fixes each of the 16 halves on the four ordinary sheets and exchanges the two ramified packets by four disjoint transpositions, one on each copy of the double disc.

Let \(Z\) be any intermediate cover of degree \(h\) over \(x(V)\). Its sheets form blocks of the monodromy group on the 24 points. If one block meets \(j\) packets, all \(j\)-subsets occur. A packet meets at most four blocks, whereas \(\binom5{j-1}>4\) for \(2\le j\le5\). For \(j=6\) every block meets all packets, and transitivity on the 24 sheets gives equal intersection sizes, hence \(h\mid4\). Private inertia acts trivially on these blocks, since each has a point in a fixed packet.

For \(j=6\), base-change \(Z\) to \(E_V\) and normalize. This cover of \(E_V\) remains connected of degree \(h\): it is dominated by the connected normalization \(\widetilde X\) of \(X\times_{\mathbf P^1}E_V\), which recovers the simultaneous sign. On this signed base the only possible ramification is private, by §1 and étaleness of halving. Private inertia fixes every block just considered, so the intermediate cover is everywhere étale.

To see why such a cover cannot have degree 2 or 4, set \(\Lambda=\pi_1(E_R\times E_Q)=\mathbf Z^4\), and let \(L\subset\Lambda\) be the image of \(\pi_1(C)\). The target group is abelian, so this is also the image on first integral homology. Monodromy of the pullback of \([2]\times[2]\) acts on its 16 sheets \(\Lambda/2\Lambda\) by translation by \(L\bmod2\). Connectedness gives transitivity, equivalently \(L+2\Lambda=\Lambda\). A loop downstairs with image \(\lambda\) lifts to a closed loop on \(\widetilde X\) exactly when \(\lambda\in2\Lambda\). In the halved coordinates the lifted image is then \(\lambda/2\). Thus the image upstairs is \(M=(L\cap2\Lambda)/2\). It contains \(L\), since twice any loop image in \(L\) belongs to \(L\cap2\Lambda\). In particular \(M\) still surjects modulo 2. Projecting to \(E_V\) gives surjectivity onto \(\pi_1(E_V)/2\pi_1(E_V)\simeq\mathbf F_2^2\). A connected étale intermediate of even degree \(h\) would correspond to an index-\(h\) sublattice of \(\mathbf Z^2\) containing the projected image. Its finite abelian quotient of even order surjects onto \(\mathbf Z/2\), contradicting that mod-2 surjectivity. Hence \(j=6\) gives only \(h=1\).

For \(j=1\), \(Z\) dominates \(Y\), with \(h=6,12,24\). Each private inertia contributes at least \(h/6\) to the ramification divisor of \(Z\), giving
\[
 g(Z)\ \ge\ 1+35h .
\]

**Written proof.** Take the compositum of any degree-\(m\) pencil and \(x(V)\). Its degrees to the two lines are \(k=mh/24\) and \(h\). For \(m\le24,\ h>1\), Castelnuovo–Severi gives \(g(Z)\le(h-1)(k-1)\le(h-1)^2\), contradicting the preceding bound. Thus \(x(V)\) is the unique pencil of minimum degree, up to target automorphisms. The same argument for a target of genus \(g>0\) gives \(g(Z)\le kg+(h-1)(k-1)\). For \(h=6,12\) this gives \(m\ge864/(g+h-1)\); for \(h=24\) use \(g(X)=853\) to obtain \(m\ge876/(g+23)\). In particular even over \(\overline{\mathbf Q}\) the degree of an elliptic map would be at least 37 and that of a genus-two map at least 36. [Castelnuovo–Severi, Stichtenoth §3.11](https://doi.org/10.1007/978-3-540-76878-4)

**Written proof.** Any automorphism preserves the pencil. At the four values \(x(V)=0,1,-1,\infty\), one has \(Q=O\). Among the six branches on \(C\) three have \(R=O\) and one has \(R\) at each finite 2-torsion point. Negation fixes every such branch. For the first three branches all four halves \(W\) are fixed; for the latter three none is. Thus inertia has six transpositions on 24 sheets, distinguished from the four transpositions at a private value. Away from these and the private points the base change to \(E_V\) is étale and the signed cover unramified. The base image therefore preserves this harmonic four-set, whose projective stabilizer has order eight. Translations on \(V\) and \(\tau\) realize the whole stabilizer. The unique degree-six intermediate is \(Y\), by the packet argument. Its deck group is trivial (the centralizer of \(S_6\) on six letters). The kernel on the pencil therefore consists exactly of translations of \(W\). In particular
\[
 \operatorname{Aut}_{\overline{\mathbf Q}}X=
 (E[2]_W\times E[2]_V)\rtimes\langle\tau\rangle,\qquad |G|=32 .
\]
All of these automorphisms are rational, and \(X/G=U\). Every automorphism quotient maps to \(U\), so its genus is at least 25.

## 3. All automorphism quotients

**Written proof and exact enumeration.** Write \(T_\pm=(\pm1,0)\), \(T_0=(0,0)\) on \(E\). CM swaps \(T_+,T_-\). Let \(w,v\) denote translation by \(T_+\) in the respective coordinates. For the Galois cover \(X\to U\), the nontrivial inertia generators up to conjugacy, counted with their multiplicities on \(U\), are
\[
                    w,\quad 2[v],\quad 3[\tau],\quad w\tau,\quad 2[v\tau].
\]
Here brackets denote branch points of the indicated type. Indeed the three finite diagonal branches over \(Q=O\) on \(C\) and the two node branches over each nonzero \(Q\in E[2],R=O\) are the nine ramified places on \(B\). Negation at halves is translation by \((R,Q)\). The paired \(T_+,T_-\) places give the ordinary inertia types \(w,v\). The three branches at \((O,O)\) give \(\tau\). At the fixed finite diagonal with \(R=T_0\), \(iW-W\) is one of \(T_\pm\), since \((1+i)(i-1)W=-2W=T_0\). This gives inertia of order four \(w\tau\); the fixed node gives \(v\tau\) twice. The ramification contribution is \(3\cdot16+3\cdot16+3\cdot24=168\), giving \(2g(X)-2=32\cdot48+168\).

For every subgroup \(H\), the quotient is the fixed field of \(H\) in the halving model of §2. For \(m=[G:H]\), and \(I(g)\) equal to \(m\) minus the number of cycles on \(G/H\), its genus satisfies
\[
 2g(X/H)-2=48m+I(w)+2I(v)+3I(\tau)+I(w\tau)+2I(v\tau).
\]
The replay enumerates subgroups both by generator closure and by extension of sign subspaces. It independently computes the genus from the fixed points of each individual element of \(H\). Counts below are literal subgroups, prior to identifying conjugate or isomorphic quotients. [Subgroup and inertia replay](part3_groups.py)

| Degree over \(U\) | Genus (number of subgroups) |
|---:|---|
| 1 | 25 (1) |
| 2 | 50 (1), 51 (1), 52 (5) |
| 4 | 102 (2), 103 (1), 104 (8), 105 (6), 106 (14) |
| 8 | 208 (1), 209 (2), 210 (4), 211 (12), 212 (11), 213 (9), 214 (8) |
| 16 | 423 (3), 424 (4), 425 (3), 427 (9) |
| 32 | 853 (1) |


## 4. The simple factors of the two root Jacobians

**Written proof with exact certificates, independently refereed.** For each triangle there are 14 pairwise nonisogenous simple constituents of \(J(X)\) over each of \(\mathbf Q,\mathbf Q(i),\mathbf Q(\sqrt2)\). The following dimensions and multiplicities give the entire dimension 853. In particular **25 is also the least dimension of any nonzero abelian subfactor over these three fields**. For such a field \(k\), a nonconstant \(k\)-morphism to a \(k\)-curve of positive genus \(g\) pulls its Jacobian back with finite kernel into \(J(X)\), so \(g\ge25\) independently of the degree of the map. The calculation does not determine simplicity over arbitrary larger fields.

| Dimension | Distinct simple classes in one triangle | Multiplicity of each in \(J(X)\) |
|---:|---:|---:|
| 25 | 2 | 1 |
| 26 | 1 | 1 |
| 27 | 5 | 1 |
| 52 | 1 | 2 |
| 53 | 1 | 2 |
| 54 | 4 | 2 |

**Written proof, character models.** Write \(s_Q=1/x(Q)\), so \(t=s_Q^2\); \(s_Q\) is distinct from the board's transverse step \(s\). The abelianization of \(G\) has rank three over \(\mathbf F_2\). The seven quadratic characters over \(U\) are the covers with square root
\[
             \sqrt{t^a(1-t)^b u^c},\qquad (a,b,c)\in\{0,1\}^3\setminus\{0\}.
\]
Indeed \(s_Q\) changes sign under \(\tau\); \(f_+(V)f_-(V)/x(Q)\) squares to \(1-t\), and \(f_0(W)/f_0(V)\) squares to \(u\). Here \(f_\pm=f_{\pm1}\). The second expression is invariant under \(\tau\), as is seen directly from the formulas in §2. Translation changes \(f_e\) by the 2-Weil pairing character of \(T_e\), with kernel \(\{O,T_e\}\); this also follows by substituting the 2-torsion translation in the displayed \(f_e\). Consequently the signs on \(w,v,\tau\), written additively, are \(c,b+c,a\). A quadratic cover of \(U\) ramified at \(r\) points contributes an anti-invariant Prym of dimension \(24+r/2\). The table of §3 gives **27** for \(a=1\) and **\(24+c+2(b\mathbin{\mathrm{xor}}c)\)** for \(a=0\). The trivial part is \(J(U)\).

For the remaining constituents first work over \(B\), where the full translation group of order 16 acts. Index its characters by \((e,f)\) with entries in \(\{*,0,1,-1\}\) for the \(W,V\) coordinates, where \(*\) means trivial. The six pairs representing the non-fixed orbits of simultaneous CM are
\[
 (*,1),\ (0,1),\ (1,*),\ (1,0),\ (1,1),\ (1,-1).
\]
The corresponding quadratic covers of \(B\) have a single radical, the product of the applicable factors
\[
    (u-e s_Q)(1-s_Q^2)\quad(e\ne *),\qquad
    (1-f s_Q)(1-s_Q^2)\quad(f\ne *) .
\]
To see this multiply \(f_e(W)\) or \(f_f(V)\) by the odd function \(y(Q)\) before quotienting by negation, and remove the square \(1/s_Q^4\) from its square class. At the nine ramified places on \(B\), a nontrivial \(W\)-character ramifies at two finite diagonals and a nontrivial \(V\)-character at four node branches. Hence the respective anti-invariant dimensions are \(51+\mathbf1_{e\ne *}+2\mathbf1_{f\ne *}\), namely \(53,54,52,54,54,54\). Its other orbit representative gives an isomorphic Prym by the rational automorphism \(\tau\). Rational character idempotents of the translation group followed by the two \(\tau\)-eigenspaces on its fixed characters give the asserted isogeny product. Pullback and norm identify the connected anti-invariant parts with the Pryms up to isogeny. Their dimensions with the indicated multiplicities sum to 853.

**Written proof, good reduction used in the certificates.** The branch values on the \(t\)-line for the signed cover, its halving and all the subcovers used here lie in \(D_b(t)t(t-1)=0,\infty\), by §1 and étaleness of halving. The order of their geometric Galois closure has no prime divisor greater than 5: over \(E_V\) the degree-six group is \(S_6\), and adjoining conjugate halves gives a 2-group extension. The constant CM and sign operations introduce at most a power of two in this construction. At each certificate prime \(p\ge11\), \(D_b\) retains its degree, has simple reduction and avoids \(0,1\). There is no vertical ramification at the generic point of the special base: \(F_b\) is separable of degree six there, all coordinate base changes are separable there, and all adjoined radicals are units. In particular \(F_b(s_Q^2,e s_Q)\) is a nonzero polynomial for all three \(e\) after reduction. The checks use the independent resultant as well. These conditions give good reduction of the normalized covers. For detail, over the strict henselization of \(\mathbf Z_p\) the horizontal branch sections are disjoint. Away from them the finite normalization is étale by purity of the branch locus. At one section, adjoining a prime-to-\(p\) root of its local parameter with order divisible by the ramification index removes the horizontal ramification by the tame Abhyankar lemma and leaves the vertical divisor unramified. Purity on the resulting regular surface now gives an étale cover there too. In strict local coordinates the descended branches are thus tame root charts, smooth over the base DVR. This also identifies the normalized special function fields used in the calculation. [Purity of branch locus](https://stacks.math.columbia.edu/tag/0BMB) · [Abhyankar's lemma](https://stacks.math.columbia.edu/tag/0EXT) · [Reduction checks](part3_check.py)

**Written proof, finite-field test.** On the projective model of bidegree \((M,N)\), the exact sequence of its equation identifies \(H^1(\mathcal O)\) with \(H^2(\mathcal O(-M,-N))\) on \(\mathbf P^1\times\mathbf P^1\). The latter has the Laurent monomial basis \(t^{-i}u^{-j}\) for \(1\le i<M,\ 1\le j<N\). Frobenius raises the Laurent monomial to the \(p\)th power and multiplies by \(F^{p-1}\); transposing the matrix has no effect on its characteristic polynomial. This gives entries \([t^{pi-k}u^{pj-l}]F^{p-1}\). On a finite flat quadratic model \(z^2=L\) the negative summand of the direct image is \(\mathcal O(-l_1,-l_2)\) restricted to the curve, where \(L\) is homogenized to bidegree \((2l_1,2l_2)\). The same formula extends the index bounds to \(M+l_1,N+l_2\) and supplies an additional multiplier \(L^{(p-1)/2}\). In these models \(H^1\) and \(H^2\) of the ambient \(\mathcal O(-l_1,-l_2)\) vanish by the two projective-line cohomology formulas (when \(l_1=2\), \(l_2=1\)). Alternatively, when a radical is a coordinate or a product of two coordinates, replace the relevant coordinates by squares and take the odd exponent block(s) on \(H^1\). For \(t(1-t)\) use \(t=z/(z-1)\) to turn its square class into \(-z\), with \(-1\) a square at all primes used for those characters. These give two presentations of the same normalized Frobenius computation. [Direct powers](part3_cartier.py) · [Linear characters](part3_characters.py) · [Non-fixed orbits](part3_pryms.py) · [Independent cover models](part3_blocks_check.py)

We remove possible contributions from singularities conservatively. If \(g_a\) is the arithmetic genus of a reduced integral model, the normalization exact sequence shows that the extra Frobenius eigenvalues on \(H^1(\mathcal O)\) are zero or roots of unity of order at most \(2g_a\). Indeed the nilpotent part of the local conductor quotient is killed by an iterate of Frobenius. The remaining residue-field differences are subquotients of permutations of the geometric branches over singular points with at least two branches. Their total number is at most \(2\sum\delta\le2g_a\), since \(r\le2(r-1)\le2\delta\) at each such geometric point. Taking a character block preserves this bound since \(p\) is odd. The retained factors are therefore genuine nonzero eigenvalues on the normalized character space. They agree with the nonzero reduction factors of the abelian Frobenius polynomial, by the Hasse–Witt congruence (equivalently the unit-root part on the étale \(p\)-torsion). [Hasse–Witt matrices and the zeta function, Manin](https://doi.org/10.1090/trans2/045/16)

At a split certificate prime, if all retained degrees add to the dimension \(d\) of a constituent, the reduction is ordinary and the dimension of any abelian subfactor must be a subset sum of those degrees. Indeed its reduction and its complement multiply the Frobenius polynomial, and ordinarity makes the nonzero mod-\(p\) factors have degrees equal to the respective dimensions. This argument uses isogeny-invariant Frobenius factors, including when a characteristic-zero isogeny has degree divisible by \(p\). If the calculation retains only \(d-j\) dimensions, allow every integer between 0 and \(j\) in addition to the retained subset sums. This allows for all unobserved roots and all dimension lost to nonordinarity.

All main primes split in both quadratic fields except 11 and 31. At those two primes the residue degree is at most two. If a retained eigenvalue has degree \(n\) over \(\mathbf F_p\), its square has degree \(n\) or \(n/2\), since adjoining the eigenvalue to its square is at most quadratic. Passing to coefficients in \(\mathbf F_{p^2}\) can halve this degree once more. Thus the enlarged subset-sum list may safely split \(n\) into \(\gcd(n,4)\) equal parts. This treats the second iterate of semilinear Frobenius, and includes the split case as well.

**Exact results, independently reproduced.** For \(J(U_{235})\), the retained factors have degrees \(2,8,15\) at 193 and \(4,21\) at 241. The two sets of subset sums intersect only in 0 and 25. For \(J(U_{253})\), the retained polynomial at 257 is irreducible of degree 25. The independent computation translates the chord model, takes coefficients from \(g(z^p)/g(z)\) in the reverse packing order and recovers all 66 coefficients of each arithmetic-genus characteristic polynomial, before discarding singular contributions. [Independent matrix replay](part3_check.py)

For each of the other 13 constituents per triangle, intersecting the subset sums at the following primes gives no proper dimension. A second calculation starts with direct chord elimination and interchanges the quadratic-cover and odd-block presentations. For instance, for \((e,f)=(1,*)\) it shifts \(u\) by \(s_Q\) and makes \(s_Q=(1-z)/(1+z)\), so \(1-s_Q^2=4z/(1+z)^2\); adjoining two coordinate roots and taking their joint odd block recovers the Prym. When the alternate projective model discards a further possible root of unity, the allowance above is included in its sieve. Each implementation alone gives the stated result. [Selected primes and subsets](part3_certificates.py) · [Independent models](part3_blocks_check.py)

| Character or orbit | 235 primes | 253 primes |
|---|---|---|
| 001 | 97, 193 | 97 |
| 010 | 137 | 137 |
| 011 | 73 | 17, 41 |
| 100 | 257, 401 | 41 |
| 101 | 97, 193 | 17 |
| 110 | 193, 337 | 17, 41 |
| 111 | 41, 137 | 89, 113, 257 |
| \((*,1)\) | 137, 193 | 73, 233, 313 |
| \((0,1)\) | 73, 137, 233 | 233 |
| \((1,*)\) | 353, 31 | 281 |
| \((1,0)\) | 137, 193, 11 | 137, 233 |
| \((1,1)\) | 73, 233, 313 | 73, 137 |
| \((1,-1)\) | 41, 73 | 193, 233 |

Within each triangle, Frobenius at 17 and 41 distinguishes all equal-dimensional classes in the table. Both primes split in the two named quadratic fields. At each we retain the degrees of the nonzero Frobenius factors of order greater than 1500, using the same cutoff for every model, larger than every singular contribution bound. For each of the 14 classes the two signatures and the dimension distinguish it from the other 13. Both presentations of every signature agree. All the finite computations in this section are unconditional. [Pairwise separation replay](part3_distinct.py)

## 5. The remaining global computation

**Exact residue computation, independently reproduced.** On the new sextic chart, all primitive physical points specialize to the single indicated smooth residue point in each case.

| Profile | Board chart \((d,s)\bmod43\) | \(U\) chart \((t,u)\bmod43\) | \((F_t,F_u)\bmod43\), replay normalization |
|---|---|---|---|
| 235 | \((0,3)\) | \((0,13)\) | \((2,4)\) |
| 253 | \((20,20),(23,20)\) | \((21,9)\) | \((14,35)\) |

For 235 the reduction on the normalized twist is \(y^2=x^3\) and all three supported marks are in its smooth locus. Its additive parameter is \(\lambda=x/y\). For \(S=R+3Q,T'=R-2Q\), one has \(\lambda_Q=\lambda_S+\lambda_{T'}-2\lambda_R\). Enumerating the signed square roots of \(1/x\) for the three allowed abscissae and keeping \(2\lambda_S-5\lambda_R+3\lambda_{T'}=0\) gives \(\lambda_Q\ne0\) and \(u=(\lambda_Q/\lambda_R)^2=13\). For 253 the twist has good reduction; the same signed equation in the elliptic group yields \(Q=S+T'-2R\) and the table. Independent enumerations start from \((R,Q)\) and regenerate the marks. [Quotient-disc replay](part3_discs.py) · [Physical discs and independent plane check](PART2.md#5-the-two-remaining-triangles)

**Open, precise arithmetic input.** Each \(U\) has a rational base point, for example the image of the branch at \(Q=O,R=T_0\). For classical Chabauty on \(U/\mathbf Q\), one needs a certified rational rank at most 24, generators spanning the free group over \(\mathbf Q\) (or a certified annihilating subspace), and enough 43-adic integrals to exclude physical points in the indicated disc. A rank bound alone would not decide that disc. A Mordell–Weil sieve instead needs the simultaneous reduction image of a certified subgroup, including saturation at the factors of the chosen modulus, and disjointness from the physical images. Neither computation is supplied by the Frobenius factors, which concern reduction and isogeny. No ranks of these 14 rational simple classes are determined here. The signed \(E^2\) factor of rank zero in the first report lies before descent by negation. [Mordell–Weil sieve, Bruin–Stoll](https://doi.org/10.1112/S1461157009000187) · [Other full-support descent and surviving charts](../full-support/REPORT.md)

## 6. The smallest other two-support profiles

**Independently refereed for the seven listed profiles, with direct branch certificates.** In the original list of 33, remove the \((0,q,1)\) shape, identify reflections and order by norm followed by the displayed canonical tuple. The first three are \((0,5,7),(1,0,7),(0,13,7)\). The endpoint case has since been excluded by a separate Gaussian descent. The table therefore includes the next live norm and all of its ties. Let \(a,b\) denote the two generator multipliers appearing in the missing row \(Z=2R_a-R_b\) or \(Z=(R_a+R_b)/2\), with \(R_n=x\circ[n]\) on the fixed elliptic curve. Set \(N=a^2+b^2-2\). [Original 33](../profiles/two-support-74.csv) · [Refereed endpoint exclusion](../../reviews/squares-profiles/REVIEW-PART3.md#verdict)

| Profile | \(N\) | Least positive automorphism-quotient genus over \(\mathbf Q\) | Genus of the separate quadratic descent cover |
|---|---:|---:|---:|
| \((0,5,7)\) | 72 | 17 | 8 |
| \((1,0,7)\) | 48 | 11 | 5 |
| \((0,13,7)\) | 216 | 53 | 26 |
| \((0,7,17)\) | 336 | 83 | 41 |
| \((0,13,17)\) | 456 | 113 | 56 |
| \((0,17,7)\) | 336 | 83 | 41 |
| \((7,0,17)\) | 336 | 83 | 41 |

An equation for the least-genus quotient \(H\) is obtained from \(R_n(x)/x=(A_n(T)/B_n(T))^2,\ T=1/x^2,\ A_n(0)=1,\ B_n(0)=n\). In adjacent placement set \(U_0=A_b B_a,\ V_0=A_a B_b\). Then \(H:Y^2=2V_0^2-U_0^2\); at endpoints use \(2Y^2=U_0^2+V_0^2\). The middle generator-normalized missing cell supplies its square root after multiplication by \(B_aB_b\). The right side has \(N/2\) simple roots, giving \(g(H)=N/4-1\). The quadratic-field descent instead takes a further square root of one norm factor, giving genus \(N/8-1\) and the rational-square parameter condition. The smallest genus of these \(H/\mathbf Q\) is 11. For the three live small adjacent cases with \(N=72,216,336\), the other author's first norm factor is irreducible of degree \(18,54,84\) respectively. No rank or Chabauty determination for those covers is used here. [Middle curves and descent fields](../sector23/PART3.md#4-genus-and-quotients-for-every-coprime-odd-pair) · [Separate factor screen](../profiles/adjacent-factor-74.out) · [Updated second-descent table](../profiles/second-descent-500.csv)

**Written proof of minimality for the listed profiles.** Over the generator \(x\)-line the five sign classes are the two conic classes \((x\pm1)/x\) and the three private classes \((Z+j)/(x+j)\), \(j=0,\pm1\). For each of these seven profiles, write \(Z=F/G\) with the common pole denominator from the odd multiplication maps. Each denominator is a square up to a constant. For \(j=0,\pm1\), the private polynomial \((F+jG)/(x+j)\) has degree at most \(N\) over \(\mathbf Q\). Modulo 65537 the three polynomials retain degree \(N\), are squarefree and pairwise coprime, and are nonzero at \(0,\pm1\). These checks lift by the discriminant and resultant criteria. They give exactly \(N\) private simple branch points per class over \(\overline{\mathbf Q}\), with no branch at infinity since \(N\) is even. On the conic parameter line each of these lifts to four points with its own inertia color, and the degree-eight root cover there has group \((\mathbf Z/2)^3\). Any nontrivial degree-\(h\) intermediate over that line retains at least one such color, and has genus at least \(1+h(N-1)\) by Riemann–Hurwitz. As in §2 this exceeds \((h-1)^2\) for all these \(N\) and \(2\le h\le8\). The conic pencil is unique, so all automorphisms preserve it and permute the colors. [Direct branch checks for all seven profiles](../../reviews/squares-profile-curves/part3_two_ref.py) · [Tail pencil argument](../tail/REPORT.md#2-pencils-automorphisms-and-quotients)

For clarity the finite certificates excluding extra base automorphisms are as follows. In the conic coordinate \(z\) with \(x=2z^2/[i(1-z^4)]\), the visible group is dihedral of order eight, including four conic signs fixing \(x\). Write \(Z=F/G\) using the common pole denominator from the two multiplication maps. The private polynomial is
\[
       P(x)=\prod_{j=-1}^1 (F+jG)/(x+j),\qquad n=\deg P=3N .
\]
A larger finite group containing the visible group would be dihedral with a larger rotation about the same axis, or octahedral. A larger rotation is excluded by a nonzero \(z^4\) coefficient of \((1-z^4)^nP(x(z))/P(0)\), namely \(c=-n-4[x^2]P/P(0)\). In the octahedral group the kernel of the nontrivial color action is \(V_4\) or \(A_4\). It contains the four conic signs, necessarily the normal Klein four in \(S_4\). The induced order-three permutation of \(0,\pm1\) on the \(x\)-line must preserve \(P\). The projective matrix of \(x\mapsto(x+1)/(1-3x)\) cubes to \(-8I\); preservation up to scalar and rationality force \(P(1)/P(0)=2^n\) since \(n\) is even. The inverse gives the same test. [Finite subgroup argument](../tail/REPORT.md#2-pencils-automorphisms-and-quotients)

| Profile in table order | \(c\bmod65537\) | \(P(1)/P(0)\bmod65537\) | \(2^n\bmod65537\) |
|---|---:|---:|---:|
| \((0,5,7)\) | 541 | 4096 | 65281 |
| \((1,0,7)\) | 12637 | 256 | 65536 |
| \((0,13,7)\) | 33758 | 16 | 256 |
| \((0,7,17)\) | 51575 | 65281 | 65536 |
| \((0,13,17)\) | 20254 | 4096 | 65281 |
| \((0,17,7)\) | 48123 | 65281 | 65536 |
| \((7,0,17)\) | 65009 | 65281 | 65536 |

These nonvanishings certify the characteristic-zero assertions. One calculation uses multiplication polynomials, another interpolates each Kummer map from affine addition and recomputes the two invariants. The full geometric group on each listed curve is therefore the five signs and reflection, of order 64, defined over \(\mathbf Q\). For a subgroup take the quotient by its sign part first, leaving degree \(h\) over \(x\). If only conic characters survive, that quotient and all further quotients are rational. Otherwise a private color survives, giving genus at least \(1+h(N/4-1)\). A remaining reflection fixes at most \(2h\) points (over \(0,\infty\)), so even after dividing by it the genus is at least \(1+h(N-8)/8\ge N/4-1\). This proves the claimed minimum, achieved by \(H\). As with the triangles, an automorphism-quotient calculation by itself does not classify arbitrary Jacobian factors. [Multiplication-polynomial certificates](part3_two.py) · [Independent pointwise interpolation](part3_two_check.py)

## Replay

From this directory, with Python, cypari2, python-flint and SymPy available, run the following sequentially. The certificates select specific primes; the optional broader scans in the helper modules are unnecessary for reproduction.

~~~sh
nice -n 19 python -B part3_sextic.py
nice -n 19 python -B part3_check.py
nice -n 19 python -B part3_groups.py
nice -n 19 python -B part3_certificates.py
nice -n 19 python -B part3_certificates.py --check
nice -n 19 python -B part3_distinct.py
nice -n 19 python -B part3_discs.py
nice -n 19 python -B part3_two.py
nice -n 19 python -B part3_two_check.py
~~~
