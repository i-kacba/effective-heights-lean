# Gaussian factors of the four edge cells

**Refereed written proofs and exact checks.** On a deficient primitive board, the Gaussian factor of each edge cell becomes a Gaussian square on dividing out the root content of the line joining its two corners. That content cannot be confined to finitely many primes using the Gaussian parameters and the local profile relation. For \((2,3,5)\) and \((2,5,3)\), however, there is an all-height restriction on a different gcd:
\[
                      \gcd(m^2-D^2,m^2-S^2)=1.
\]
The two Gaussian profile equations are geometrically integral of genus \(1705\), using the existing genus calculation for their root curves. Both profiles remain open.

## 1. Four edge conditions and their twists

**Written proof, building on the primitive diagonals.** Write \(A=a+ib,\ B=c+if\), with primitive coordinates, coprime odd norms \(u,v>1\), and \(m=(uv)^2\). Put
\[
 A^2=U+iV,\quad B^2=W+iZ,\qquad
 D=(U^2-V^2)\,2WZ,\quad S=2UV\,(W^2-Z^2).
\]
Here \(D,S\) may be signed. Reflections make them positive and a transpose exchanges the formulas if necessary. Then each pair of opposite diagonal roots comes from the real and imaginary parts of \((AB)^2\) or \((A\bar B)^2\) by taking their sum and difference. The primitive-diagonal argument is what ensures that the two representations can be compared using the **same coprime partition** \(u v\) of the centre root. [Primitive-diagonal and Gaussian proof](UNTRIED.md#1-the-two-diagonal-marks)

For \(\eta=\pm1\), the four remaining equations are \(r_{D,\eta}^2=F_{D,\eta}\), \(r_{S,\eta}^2=F_{S,\eta}\), where
\[
\begin{aligned}
 F_{D,\eta}=m+\eta D
  &= [U(W+\eta Z)]^2+[V(W-\eta Z)]^2
   =N_{\mathbb Q(i)/\mathbb Q}(W A^2+\eta Z\bar A^2),\\
 F_{S,\eta}=m+\eta S
  &= [W(U+\eta V)]^2+[Z(U-\eta V)]^2
   =N_{\mathbb Q(i)/\mathbb Q}(U B^2+\eta V\bar B^2).
\end{aligned}
\]
The two corners adjoining each edge are \((X+Y)^2,(X-Y)^2\), with \(X,Y\) the displayed real summands before squaring. Their difference is \(4XY\). The identity produces four corner squares and the centre square for any such parameters, independently of the edge square tests.

Over \(\overline{\mathbb Q}\) the two Gaussian factors of each edge polynomial are absolutely irreducible. For instance the equation \(W A^2+\eta Z\bar A^2=0\) over the function field of \((c:f)\) would need \(-\eta Z/W\) to be a square to split in \(A/\bar A\). This function has simple zeros and poles at \(0,\infty,\pm1\). There is no vertical factor because \(W,Z\) have no projective common zero. Thus both \(\mathbb Z[i]\) and \(\mathbb Z[\zeta_8]\) have these same two factors, up to units. Over \(\mathbb Q(\sqrt2)\) they are conjugate, so the edge polynomial is irreducible there. The coefficient of \(a^4c^4\) in each edge polynomial is one, so there is no integer content to remove. The \(\mathbb Z[\sqrt2]\) norm after adjoining an edge root is a separate calculation below.

**Written proof, exact contents.** For \(F_{D,\eta}=X^2+Y^2\) put \(C_{D,\eta}=\gcd(X,Y)>0\). Then
\[
 C_{D,\eta}=\gcd(U,W-\eta Z)\gcd(V,W+\eta Z),\qquad
 C_{D,\eta}^2=\gcd(m+\eta D,S).
\]
The first formula follows from \(\gcd(U,V)=\gcd(W+Z,W-Z)=1\) and oddness of \(W\pm Z\). For the second, \(S=2XY\) and \(X\) is odd. At an odd prime with unequal valuations on \(X,Y\), the sum of squares has valuation twice the smaller valuation. At equal valuations \(k\), \(2XY\) has valuation \(2k\) regardless of cancellation in the sum of squares. Transposition gives the two corresponding formulas for \(F_{S,\eta}\). At a prime of \(C_{D,\eta}\), one of \(W\pm Z\) vanishes, so \(2\) is a square modulo that prime. The same holds for \(C_{S,\eta}\).

The primitive Gaussian pair \((X/C,Y/C)\) has coprime conjugates and odd real part. Its norm is a square precisely when \((X+iY)/C\) is a square in \(\mathbb Z[i]\). Indeed unique factorization leaves a unit, and the odd real part and even imaginary part rule out \(\pm i\). The units \(\pm1\) represent one square class. This gives **one normalized Gaussian square class per edge**, over \(\mathbb Q(i)\) and after extending to \(\mathbb Q(\zeta_8)\). In the real quadratic ring, sign the three stripped roots \(l,r,e_{\rm edge}\) of the line \(1\bmod4\). Then \(l+\sqrt2\,e_{\rm edge}\) and \(r+\sqrt2\,e_{\rm edge}\) each belong to the single unit class \(1+\sqrt2\) times a square. The same norm identity works on the central line, with its own root content. These are the known primitive line-unit identities with the exact contents now supplied by the Gaussian variables. There are no additional unit cases to discard on the stripped equations. [Signed unit identities](../full-support/REPORT.md#2-a-signed-unit-identity-for-any-line)

For the two edges along the same axis the rational gcd is \(\gcd(F_{D,+},F_{D,-})=\gcd(m,D)\). At \(p\mid u\) its valuation is \(\min(2v_p(u),v_p(2WZ))\), since \(U^2-V^2\) is a unit. At \(p\mid v\) it is \(\min(2v_p(v),v_p(U^2-V^2))\). The analogous two formulas hold with \(D,S\) exchanged. At the level of odd Gaussian primes, a common divisor of \(Z_+=W A^2+Z\bar A^2\) and \(Z_-=W A^2-Z\bar A^2\) divides \(A\) and \(Z\), or \(\bar A\) and \(W\), by their sum and difference. A common divisor of \(Z_+\) and \(\bar Z_-\) divides \(v\), by the determinant \(W^2+Z^2=v^2\), and then divides \(U^2-V^2\). The swapped and conjugate forms give the other same-axis pairs. Coprimality of \(u,v\) allocates these divisors to one centre block. It gives no fixed prime set for the block.

For a prime common to edges on different axes, \(p\nmid m\) by primitivity. Normalizing \(m=1\) gives \(D,S\in\{\pm1\}\bmod p\). The edge cells include \(2\), and the corners include \(-1\) and \(3\). Since \(p\ne2,3\), all three being squares forces \(p\equiv1\bmod24\). The Gaussian square condition gives a further restriction in §3.

## 2. The Gaussian profile curves

**Written proof, using the existing root genus.** Let \(T\) be the norm-one torus of \(\mathbb Q(i)\). Normalize all corner roots by the central root \(e\). If the two diagonal pairs are \((l_1,r_1),(l_2,r_2)\), ordered from the top row to the bottom row in the additive grid, set
\[
 \rho=\frac{(1-i)l_1+(1+i)r_1}{2},\qquad
 \sigma=\frac{(1-i)l_2+(1+i)r_2}{2}.
\]
Their norms are one. The two diagonal steps divided by \(m\) are the imaginary parts of \(\rho^2,\sigma^2\), so this is a rational change of coordinates on the centre-and-corner surface. The maps of degree four from each torus coordinate to its diagonal step come from the equation \(z^4-2i\,\delta z^2-1=0\). On the Gaussian parametrization, with \(\alpha=A/\bar A,\ \beta=B/\bar B\), one has \(\rho=\alpha\beta,\ \sigma=\alpha/\beta\). The Gaussian surface therefore maps with degree two to the corner-root surface. It has the explicit model
\[
                   \alpha^2=\rho\sigma,\qquad \beta=\rho/\alpha
                   \quad\text{in }T.
\]
Changing one corner root sign replaces its torus coordinate by \(\pm i\) times its inverse. Thus the two constant classes generated by changing corner signs in this model are \(1,i\) in \(T(\mathbb Q)/T(\mathbb Q)^2\). The model for the second is \(\alpha^2=i\rho\sigma\). They become the same square class over \(\mathbb Q(\zeta_8)\). For the integer convention in which roots are \(1\bmod4\), the primitive-diagonal norm identities give the first model. Indeed the two Gaussian integers before normalization are \(Z_1^2,Z_2^2\) with \(N(Z_j)=e\), so \(\alpha=Z_1Z_2/e\) has norm one. The integer partition of the Gaussian prime factors then gives \(A,B\) with coprime norms.

For either triangle the four corner roots already generate the function field of any one full root component over the degree-73 profile curve. To see this, use its degree-16 sign group from the half-point model. The first row, the even coefficient, can take an arbitrary even flip mask \(a\). The two odd rows take the same even mask \(b\). This is because on each half-point the three root-sign characters are the same in every row: the ratio of a root function under any given two-torsion translation is a constant sign. Normalizing by the centre root, the last row's two corner flips are \(b_++b_0,b_-+b_0\) over \(\mathbb F_2\), which recover the two free bits of \(b\). The first row's two corner flips then recover \(a\). The kernel fixing all four corner ratios is trivial. Since the corner-root map has degree at most sixteen, its profile curve is geometrically integral and birational to the full root component. In particular the edge roots already belong to this function field once the profile equation and the four corner roots hold. The root component genus is \(853\). [Geometry and sign group](FULL-SUPPORT.md#3-plane-cm-and-root-genera) · [First curve review](../../reviews/squares-profile-curves/REVIEW.md#3-claim-iii-the-triangles-235-and-253) · [Triangle Jacobian review](../../reviews/squares-profile-curves/REVIEW-PART3.md)

An explicit plane-parameter pullback is
\[
 F_c\!\left(\frac{(U^2-V^2)2WZ}{u^2v^2},
             \frac{2UV(W^2-Z^2)}{u^2v^2}\right)=0,
\]
where \(F_c(d,s)\) is the degree-73 nonboundary factor obtained from the multiplication abscissae and the three-point Kummer equation. For the other torus twist the two arguments exchange, since multiplying \(\sigma\) by \(i\) negates its diagonal step. Use projective coordinates \((a:b),(c:f)\) and restrict to the open chart of the torus and the nonboundary profile. This model describes the geometric factorization there. [Plane equations](../profile-curves/REPORT.md#1-minimal-profiles-and-the-3-adic-exclusion)

The double cover of the normalized corner curve is étale. Over \(e\ne0\), \(\rho,\sigma\) and their inverses are regular. Above \(e=0\), neither diagonal pair can have both corners zero. Otherwise \(m=0,\ S=\pm D\ne0\), and the signed relation specializes to three different nonidentity two-torsion points. Exactly two coefficients are odd, a contradiction. This specialization uses finite abscissae on \(D\ne0\), so there is no multiplication denominator issue. Consequently at an \(e=0\) place each numerator in \(\rho,\sigma\) or its conjugate is a unit. Their product in each pair has order \(2\operatorname{ord}(e)\). Hence \(\operatorname{ord}(\rho)\) and \(\operatorname{ord}(\sigma)\) are each \(\pm\operatorname{ord}(e)\), and \(\operatorname{ord}(\rho\sigma)\) is even.

The cover is geometrically connected. At the good \(13\)-adic hub \(m=1,D=2,S=0\), choose the identical root triples \((5,1,-4)\bmod13\) in all rows. Their common mark \((1,6)\) has order five on \(E_2\). The half relation holds on the component of level zero, since the all-positive coefficient sum is ten and the half is killed by ten. The derivative of the signed relation in \(S\) is proportional to the endpoint coefficient difference, a unit for both words. In \(D\) the derivative at \(S=0\) is proportional to the coefficient sum, also a unit, as is seen by fixing the twist locally and using central abscissa \(2/D\). Thus the chart has strict \(\mathbb Q_{13}\) points arbitrarily near the hub. In the split embedding \(i=5\bmod13\), the product \(\rho\sigma=1\bmod13\) is square. Flipping one corner and the middle root of the even row preserves the signed word and half level but multiplies the product by \(i\) times a square. This gives a nonsquare on the same component at the same place. A constant quadratic extension would have the same specialization class at both points, so neither the trivial nor any geometrically split constant extension gives this cover. The same proof applies to the \(i\)-twist. The other root components are carried to this one by root signs, which change the product class by at most \(i\). Riemann–Hurwitz now gives genus \(2(853-1)+1=1705\) for each pullback. The even-row sign flip interchanges the two twists as curves over \(\mathbb Q\). [Exact hub replay](gaussian_check.py)

**Written local proofs and open ranks.** Both twists have strict local points at \(13\) by the two hub orientations and at every odd prime with \(\sqrt2\in\mathbb Q_p\) by the family in §4. At \(3\) and \(43\) use the known strict profile discs. The torus is unramified nonsplit there and its reduction has order \(p+1\equiv4\bmod8\), so \(i\) generates the local quotient by squares. The two even-row orientations therefore supply lifts of both classes. At two, take the known chart with \(m=1\) and \(8\mid D,S\). Choose corner signs making the real parts \(X_1,X_2\) of \(\rho,\sigma\) odd. Their imaginary parts \(Y_1,Y_2\) are divisible by four because \(X_j^2+Y_j^2=1\). Since \(2(X_1Y_1+X_2Y_2)=2S\), the imaginary part of \(\rho\sigma\) is divisible by eight. Such a norm-one element with odd real part is a square in \(T(\mathbb Q_2)\): negate it if needed to get real part \(x\equiv1\bmod8\), then \(x^2\equiv1\bmod64\) and \((1+x)/2\) is a \(2\)-adic square, giving the real part of a square root. Negation itself is multiplication by \(i^2\). This gives a lift, and the one-corner flip gives the other class. These local claims transport among the components and twists.

At five choose \(0\ne d\in25\mathbb Z_5\), \(m=1\), and all three ordinates near \(1\). On the smooth cusp chart the additive coordinate of the signed sum, with all coefficients positive, is \(2/\sqrt{1-s}+b+c/\sqrt{1+s}\) modulo \(d^2\). At \(s=0\) it is \(10\bmod25\), and its derivative is \((2-c)/2\bmod5\), a unit for both words. Hensel gives \(v_5(s)=1\) and a vanishing exact sum. All cells are unit squares and the step valuations give distinct entries. The torus splits and \(i\) is a nonsquare unit at five, so the two corner orientations give the two lifts. [Cusp coordinate](../THEOREM.md#3-further-one-axis-estimates)

Over \(\mathbb R\) the circle torus is divisible by two. For both words the limiting signed equation at \(d=0\) is \(2/\sqrt{1-s}-b-c/\sqrt{1+s}=0\), with \((b,c)=(3,5)\) or \((5,3)\). It is strictly increasing with opposite signs at \(s=0\) and \(s\to1^-\). On the positive real component the signed integral from infinity to a point of abscissa \(x\) has magnitude \(\int_x^\infty dt/(2\sqrt{t^3-d^2t})\), with limit \(x^{-1/2}\). Thus the simple root persists for sufficiently small \(d>0\). It gives positive distinct cells and hence real lifts of both classes. The norm and pullback maps split the new Jacobian up to isogeny into the genus-853 Jacobian and a Prym of dimension 852. The genus-52 and genus-25 maps are inherited from the plane profile. Local solubility at the remaining places, the Mordell–Weil ranks and smaller arithmetic quotients from the new Prym remain open here. [Local profile discs](../profile-curves/REPORT.md#1-minimal-profiles-and-the-3-adic-exclusion) · [Real limiting chart](UNTRIED.md#4-a-feasibility-check-with-both-axes-and-the-diagonals)

## 3. Coprimality across the two axis edges

**Written proof with exact computation.** Suppose a prime divides one edge on each axis. By §1, \(p\equiv1\bmod24\). Scale by the unit square \(m\) modulo \(p\), so that the deficient curve is \(y^2=x^3-x\). The three abscissae are \(0,1,2\) when \(S/m=1\), and \(2,1,0\) when \(S/m=-1\). Put \(Q=(2,\sqrt6)\), which exists because \(2m\) and the displayed corners are squares in this chart. If \(S/m=1\), the row reducing to \(x=0\) is even and its contribution vanishes. The row with the other odd coefficient therefore satisfies \([5]Q=(1,0)\) for \(235\), or \([3]Q=(1,0)\) for \(253\). The choice of signs is immaterial for two-torsion. If \(S/m=-1\), the two odd terms instead add to the point \((-1,0)\), so \([2]Q=(-1,0)\). The three torsion tests use
\[
  x([2]Q)+1=\frac{7^2}{24},\qquad
  x([3]Q)-1=\frac{47^2}{23^2},\qquad
  x([5]Q)-1=\frac{(97\cdot239)^2}{52487^2}.
\]
Their reduced denominators cannot give the required finite reductions. The numerators were computed independently by rational chords and division polynomials. Of the primes \(7,47,97,239\), only \(97\) is \(1\bmod24\).

The torus splits at \(97\) and \(i\) is a square in \(\mathbb F_{97}\), so all corner orientations have the same Gaussian test. At the surviving sign \(S=1\), choose \(i=22,\ \sqrt3=10\bmod97\). For \(D=1\) the two diagonal pairs of corner roots are \(22,10\) and \(1,1\). For \(D=-1\) these two pairs exchange, so the Gaussian square test is unchanged. The product \(\rho\sigma=(1+i)(1+\sqrt3)/2=78\bmod97\) is nonsquare. This contradicts either Gaussian twist on a deficient board. The replay independently enumerates the split parameter torus at 97 and finds no pair giving \(D=S=1\). Thus the only candidate crossing prime is removed, proving the displayed gcd for both profiles. The same product test is a necessary condition on any crossing prime \(p\equiv1\bmod24\) for any deficient board. [Independent torsion and crossing checks](gaussian_check.py)

## 4. Variable common factors inside a single edge

**Written proof with explicit local families.** On \(E_1\) near \(T_1=(1,0)\), use \(x(P_i)=1+w_i^2\) and choose \(y_i=w_i\sqrt{(1+w_i^2)(2+w_i^2)}\). At every odd \(p\) where \(2\) is square, this choice gives the three roots of each row for sufficiently small \(w_i\). The logarithm of \(P_i-T_1\) is analytic with a common nonzero linear term in \(w_i\). Set \(w_i=z v_i\) and fix \(v_+\) at its value in the following table. Divide the progression by \(z^2\) and the signed logarithmic relation by \(z\). Their limiting equations are \(v_-^2-2v_0^2+v_+^2=0\) and \(c\cdot v=0\), respectively.
\[
\begin{array}{c|c|c|r}
 \text{profile}&c&(v_-,v_0,v_+)\ \text{at }z=0&v_0^2-v_-^2\\ \hline
 (2,3,5)&(2,3,-5)&(-41,29,1)&-840\\
 (2,5,3)&(2,-5,3)&(-7,-13,-17)&120
\end{array}
\]
The determinants for the two free variables are \(-14,-34\) up to the common nonzero logarithm factor. The implicit function theorem over \(\mathbb Q_p\) gives the analytic lifts, also when the determinant has positive valuation by taking \(z\) sufficiently small. The logarithm is injective on the small formal subgroup and the coefficient sums are even, giving the exact relation. The nonzero step coefficients give distinct cells for small \(z\ne0\).

At the limit \(m=D=1,S=0\), choose the two nonzero corner roots both equal to the selected \(\sqrt2\). Then \(\rho\sigma=1\) there, so the local points lift to the Gaussian torus by taking the square root near one. At any such odd \(p\), the parameter representatives \(A,B\) can be taken with unit norms locally because both torus coordinates are integral units. In the split case use the two components of the quadratic algebra, and in the unramified field case use \(A=\alpha+1\) when that is a unit and \(A=i(\alpha-1)\) otherwise. The roots in the vanishing column have minimum valuation \(v_p(z)\), so the corresponding \(C_{D,-}\) has that valuation. In particular, even **on the exact Gaussian profile** over \(\mathbb Q_p\), this inside-edge gcd can have arbitrarily large prime support as \(p\) varies. For \(p\equiv7\bmod8\), the Gaussian extension is unramified inert and \(v_p(w_0)=v_p(z)\) on these arcs. Thus the raw Gaussian factor of \(m-D=w_0^2\) has valuation \(v_p(z)\). Choosing it odd gives raw square classes at arbitrarily large such primes. The witnesses are local at each prime separately. [Tangent checks](gaussian_check.py)

**Limit and next step.** A fixed exceptional-prime descent on all raw Gaussian factors fails on the local families in §4. Strip the four contents first and keep the new cross-axis coprimality. On the resulting profile curve the stripping has supplied an unramified genus-\(1705\) lift, with no rank-zero quotient exhibited. A further descent would need to couple the stripped square conditions with the actual factorization of \(u,v\) or with the fixed-profile arithmetic. The eight resultant primes in the separate odd-denominator calculation control a different gcd and do not absorb the contents in §4. [Denominator review](../../reviews/squares-full-support/REVIEW.md#3-claim-iii-the-denominator-witnesses)

## 5. Precedents and replay

**Documented precedents.** The two-corner-pair parametrization uses the classical rational parametrization of a Pythagorean triple twice. In this problem Buell §2 already constructs offsets from sum-of-two-squares representations of the centre root. Pierrat–Thiriet–Zimmermann §2 explain why searches may need representations with common factors in the general square problem. Wolird §§1–3 gives the related Gaussian progression–Pythagorean correspondence and uses it on square arrays. These constructions give the appropriate precedents for the formulas. The extra assertion here is that a deficient axis forces **both diagonals primitive**, so the two selected representations can be written with the same partition \(e=N(A)N(B)\) into coprime norms. The exact four Gaussian contents, the degree-two profile pullback, and the cross-axis gcd calculation use this specialization. [Buell](http://www.multimagie.com/Buell.pdf) · [Pierrat–Thiriet–Zimmermann](https://members.loria.fr/PZimmermann/papers/squares.pdf) · [Wolird](https://arxiv.org/abs/2310.12164)

**Exact checks.** The replay obtains the diagonal steps independently by multiplying the two Gaussian Pythagorean parameters, then checks the four factor and gcd formulas on coprime synthetic pairs. It also compares chords with division polynomials, and a corner residue test with enumeration on the split torus. The synthetic checks concern the algebraic identities.

    nice -n 19 python3 -B squares/fibrations/gaussian_check.py
