# Small relations and their loci in families of elliptic twists

**Evidence and scope.** The short-relation and degree bounds, Theorem 5a, the two pair criteria and the counterexamples are independently refereed written proofs. Further reviews cover the grid corollaries, the height-free class counts, the fixed-union criterion, and Theorem 5c with its square constants. The stronger count in Corollary 6 is an application of Heath-Brown’s published Theorem 1. [General referee](../../reviews/general-theorem/REVIEW.md) · [Grid referee](../../reviews/general-theorem/REVIEW-INSTANCES.md) · [Extensions referee](../../reviews/general-theorem/REVIEW-EXTENSIONS.md) · [5c referee](../../reviews/general-theorem/REVIEW-5C.md) · [Stage III summary](SUMMARY.md)

**Abstract.** When the height of a twist class is at least a fixed proportion of the height of the parameter, all dependence among independent marked sections is detected by a fixed finite box of integer relations. We give the box and a quadratic degree bound for each relation divisor. On a chart with bounded finite boundary fibers, we count all points of sufficiently small twist class, independently of any relation. Combining that count with the finite box and classical thinness gives, for each η>0, a finite union of relation divisors and an effective \(O_\eta(T^\eta)\) bound for its dependent complement. In Theorem 5c a fixed isogeny descent field gives an explicit \(T^{\delta+o(1)}\) count for classes of reduced ideal norm at most \(T^\delta\). Smith's exponential rank moments give the endpoint \(O_\delta(T^\delta)\) for quadratic twists. On an arbitrary base even a density-zero exception need not suffice, and the set of small classes can be nonthin on a rational surface. On the two pair surfaces, equality or doubling up to the stated symmetries describes dependence in the indicated large-class sectors. Heath-Brown bounds all cube pairs off the rational lines. Descent and packing bound the remaining dependent triangle pairs. In general the finite union must depend on the exponent. The magic-square root surface admits one qualitative union for all exponents.

**Evidence.** Theorems, propositions and corollaries designated *proved here* are written proofs, with the independent review coverage specified above. Classical inputs are designated *standard* and cited. The polynomial recovery and reduced-class divisibility are also *Lean-verified*. The example identities and integer checks are independently reproducible with the supplied script. The literature comparison concerns the combination in dimension greater than one of an explicit relation union and the \(O_\eta(T^\eta)\) dependent complement, the grid applications, and the explicit criteria on the pair surfaces. [Prior-art audit and access limits](../../literature/novelty-general/REPORT.md)

## 1. Specialization and the finite union

Let \(U\) be a smooth geometrically integral quasi-projective variety of positive dimension over a number field \(k\), embedded in \(\mathbf P^N\), with projective closure \(B\) of degree \(D_B\). All conclusions concern this chart. Passing to a dense open of a parameter variety leaves the rational points of the removed locus outside the theorem. Write \(h_B=h_{\mathbf P^N}|_U,\ H_B=\exp h_B\). Take a nonvanishing regular function \(F\) on \(U\), with inverse regular there, and \(n\ge1\) sections \(P_1,\ldots,P_n\) independent modulo torsion over \(k(U)\). Explicitly, for every nonzero \(a\in\mathbf Z^n\), \(\sum_i[a_i]P_i\) has infinite order in the generic fiber. This is equivalent to injectivity of the induced map from \(\mathbf Z^n\) into the generic Mordell–Weil group modulo torsion. All independence and ranks below are over the integers. For rational points on the rational CM models, conjugating a CM relation gives the same rank criterion as integer dependence, as explained in the preceding Gram paper. Shrink the chart where necessary to evaluate the presentations below. The origin of each twist is the point at infinity. Throughout \(\widehat h\sim h(x)/2\).

| moving equation | fixed equation \(E\) | \(m\) | \(t\) | \(q\) |
|---|---|---:|---|---:|
| \(y^2=x^3+F\) | \(Y^2=X^3+1\) | 6 | \(x^3/F\) | 3 |
| \(y^2=x^3+Fx\) | \(Y^2=X^3+X\) | 4 | \(x^2/F\) | 2 |
| \(F y^2=x^3+Ax+B_0\) | \(Y^2=X^3+AX+B_0\) | 2 | \(x\) | 1 |

The fixed cubic is nonsingular. Over \(w^m=F\), each \(t=X^q\) for the corresponding fixed-curve mark. Use homogeneous coordinates \([1:0]\) for \(t(O)\). The canonical height is invariant under the origin-preserving untwisting isomorphism (*standard*, functoriality of the canonical height).

**Height constants (proved here using the fixed-curve comparison).** Fix \(L,U_E\) such that
\[
 -L\le \widehat h(P)-h(t(P))/(2q)\le U_E .
 \tag{1}
\]
For the first two rows one can take \((L,U_E)=(\log72,\log9)/6\), respectively \((\log32,\log8)/6\). Here and below division of a pair divides both entries. For any fixed short cubic put \(\Phi=(X^4-2AX^2Z^2-8B_0XZ^3+A^2Z^4,4Z(X^3+AXZ^2+B_0Z^3))\). Invert its Sylvester matrix for cubic-coefficient identities \(C_T\Phi_1+D_T\Phi_2=T^7\), \(T=X,Z\). Use coefficient maximum norms at finite places and sums of absolute coefficients at infinity. Let \(u_v\) be the maximum of 1 and the norms of the two quartics, and \(\ell_v\) the maximum of 1 and the norms of the two concatenated coefficient arrays \((C_T,D_T)\). Then \(U_E=\sum n_v\log u_v/6,\ L=\sum n_v\log\ell_v/6\) suffice, for absolute local weights \(n_v\). Indeed \(\log\|\Phi(\xi)\|_v-4\log\|\xi\|_v\in[-\log\ell_v,\log u_v]\) by the identities, and telescoping under doubling supplies the factor \(1/6\). Smoothness makes the resultant nonzero. These constants depend only on the fixed equation and are unchanged by finite field extension. The sharper numerical pairs above have direct proofs on the two charts of the unit sphere. [Fixed-curve comparison and small constants, §§1–2](../gram-formula/REPORT.md)

**Standard comparison.** Rubin–Silverberg, proof of Proposition 4, already compare the quadratic-twist height to half the invariant abscissa height by untwisting. Formula (1) uses the same fixed-curve argument for all three models. Voutier–Yabuta give the local comparisons on the moving sextic and quartic models. [Rubin–Silverberg](https://arxiv.org/abs/math/9912249) · [Sextic, §§2–3](https://arxiv.org/abs/1305.6560v4) · [Quartic, §§2–3](https://arxiv.org/abs/1104.4645)

Represent each \(t_i\) by a pair of forms of common degree \(d_i\) on \(\mathbf P^N\), without simultaneous zero on the admitted chart. For each place let \(c_{iv}\) be the maximum of 1 and the two coefficient norms just defined. Then
\[
 \widehat h(P_i(b))\le c_3 h_B(b)+c_4,\qquad
 c_3=\max_i\frac{d_i}{2q},\qquad
 c_4=U_E+\max_i\frac{\sum_v n_v\log c_{iv}}{2q}.
 \tag{2}
\]
At \(v\), the log sup norm of the evaluated pair is at most \(d_i\log\|b\|_v+\log c_{iv}\). Summing and applying (1) proves (2). One can take maxima over a specified finite chart list. A different ample height can be used if (2) is established directly for it.

For \(k=\mathbf Q\) let \(d(b)\) be the signed \(m\)-power-free integral representative of \([F(b)]\in\mathbf Q^\times/\mathbf Q^{\times m}\), and put \(x_b=\log|d(b)|\). Write \(t=a/b_1\) with coprime integers and \(b_1>0\). For any nontorsion rational point in the corresponding fiber, the reduced class divides respectively the absolute value of
\[
  a^2b_1(a+b_1)^3,\qquad ab_1(a+b_1)^2,\qquad
  b_1(a^3+Aab_1^2+B_0 b_1^3).
 \tag{3}
\]
For the last row choose an integral short model. To verify (3), the first integer equals \(F(b_1xy/F)^6\), the second equals \(F(b_1y/F)^4\), and the third equals \(F(b_1^2y)^2\), by the curve equations and the definition of \(t\). If a nonzero integer \(N\) equals \(d z^m\) over \(\mathbf Q\) and \(d\) is reduced, then \(v_p(d)\) is the remainder of \(v_p(N)\) modulo \(m\) and \(|d|\mid |N|\). The identities also apply to torsion points when their displayed representatives are nonzero. The omitted points are \(O\), the 2-torsion points with \(y=0\), and for the sextic curve the flexes with \(x=0\). In the quartic case \(x=0\) has \(y=0\).

Thus every nontorsion rational point has \(\widehat h\ge c_1 x_b-c_2\), with the following explicit choices. They follow by bounding each integer in (3) by its archimedean coefficient bound times \(\max(|a|,b_1)^{6,4,4}\), respectively, and using (1).

| \(m\) | \(c_1\) | \(c_2\) |
|---|---:|---:|
| 6 | \(1/36\) | \(L+\log(2)/12\) |
| 4 | \(1/16\) | \(L+\log(2)/8\) |
| 2 | \(1/8\) | \(L+\log(1+|A|+|B_0|)/8\) |

**Standard rational slopes.** The first two slopes are Voutier–Yabuta’s sextic Theorem 1.2(d) and quartic Theorem 1.2. Le Boudec, §2.2, deduces the quadratic slope \(1/8\) from his Lemma 3 (positive squarefree \(d\)), with \(\widehat h\sim h(x)/2\). Compare Silverman (1984), Theorem 6, for twists in general. The binary forms in (3) give a common elementary proof and specify sufficient additive constants. [Sextic](https://arxiv.org/abs/1305.6560v4) · [Quartic](https://arxiv.org/abs/1104.4645) · [Quadratic](https://arxiv.org/abs/1404.7738) · [Silverman (1984), Theorem 6](https://doi.org/10.1215/S0012-7094-84-05118-4)

**Number fields (proved here).** Use \(x_b=\tau_m([F(b)])=\min_{z\in k^\times}h(F(b)z^m)\). The minimum is computable by Northcott enumeration up to \(h(F(b))\) and a power test. The class representatives in the variable \(t\) are \(t^2/(t+1)^3,\ t/(t+1)^2,\ t^3+At+B_0\). Homogenize their numerators and denominators to common degree \(e=3,2,3\) and compute the joint coefficient upper constant \(c\) as in (2). The bound \(x_b\le e h(t)+c\) gives \(c_1=1/(2qe),\ c_2=L+c/(2qe)\). No choice of a principal generator of a power-free ideal is required.

**Theorem 1 (proved here).** For \(\delta>0\) put \(h_0(\delta)=\max(1,2c_2/(c_1\delta))\) and let \(U(\delta)\) consist of \(b\in U(k)\) with \(h_B(b)\ge h_0(\delta)\) and \(x_b\ge\delta h_B(b)\). At a point of marked rank \(0<r<n\) there are \(n-r\) independent words modulo torsion with
\[
 \|\lambda\|_\infty\le C(\delta,r)=
 \left\lfloor\left(\frac{2\gamma_r(c_3+c_4)}{c_1\delta}\right)^{r/2}\right\rfloor .
 \tag{4}
\]
Here \(\gamma_1=1\), and \(\gamma_r\le4\,\operatorname{vol}(B_r(1))^{-2/r}\) may be substituted in every dimension. Rank zero admits the standard unit words. At an individual point one can use the sharper unfloored expression \((\gamma_r(c_3h_B+c_4)/(c_1x_b-c_2))^{r/2}\) when its denominator is positive.

**Standard short-relation method.** Masser’s Theorem E bounds generating relations using the marked heights and a positive height minimum. The application in Barroero–Capuano, proof of Lemma 6.1, supplies this attribution. Here the determinant computation gives (4) in terms of the actual marked rank. [Masser, chapter record](https://doi.org/10.1017/CBO9780511897184.016) · [Barroero–Capuano](https://arxiv.org/abs/1412.3252)

**Proof.** In the free lattice generated by the marks, the maximal squared column norm is at most \(H=c_3h_B+c_4\) and the minimum squared norm is at least \(M=c_1x_b-c_2\ge c_1\delta h_B/2>0\). In coordinates relative to a basis of that lattice choose a nonsingular \(r\)-column minor. Its determinant and all the Cramer replacement minors are bounded in modulus by \(H^{r/2}/(M/\gamma_r)^{r/2}\) by Hadamard and Hermite. Clearing this common denominator produces one independent integral word per nonpivot column. Use \(h_B\ge1\) to obtain (4). These words span the rational relation space. Dividing by the gcd preserves a relation modulo torsion. This is precisely the application of the sibling's Lean theorem with radius \(\sqrt H\), shortest length \(\sqrt M\), and \(g=\sqrt{\gamma_r}\). [Kernel-checked lattice implication with Hermite supplied](../../barrier/programme-b/LatticeLemma.lean) · [Integral-basis refinements](../gram-formula/REPORT.md)

**Theorem 2 (proper closed loci and explicit degree, proved here).** Choose an integer \(e_k\) annihilating the torsion of every rational twist fiber. Over \(\mathbf Q\) one may take \(2520\) by Mazur; the sharper exponents \(6,4,2\) apply respectively to the sextic, quartic and congruent-number models. For the first two, at every good prime \(p\equiv2\bmod3\) or \(p\equiv3\bmod4\), respectively, the group has order \(p+1\) (cubing permutes the field in the first case, and the quadratic-character sum cancels in pairs \(x,-x\) in the second). Reduction injects prime-to-\(p\) torsion. For a prime power \(\ell^a\) not dividing the indicated exponent choose, by the Chinese remainder theorem and Dirichlet's theorem, a good prime \(p\ne\ell\) in the required class with \(p+1\not\equiv0\bmod\ell^a\): for odd \(\ell\) away from the congruence modulus use \(p\equiv1\bmod\ell^a\), for the 3-part in the sextic family use \(p\equiv2\bmod9\), and for the 2-part use \(p\equiv1\bmod4\) (sextic) or \(p\equiv3\bmod8\) (quartic). The congruent-number models have precisely their rational 2-torsion by the classical torsion theorem cited in the square application. [Torsion on the three models](INSTANCES.md) For a fixed number field take \(N\) from the bounded-degree count in §3 of the Gram paper and put \(e_k=\operatorname{lcm}(1,\ldots,N)\). Indeed the torsion of each fiber injects into points of height zero on the fixed curve of degree at most \(m[k:\mathbf Q]\). Their abscissae have height at most \(2L\), giving the explicit count by bounds on their minimal polynomials. For example, with \(D=m[k:\mathbf Q]\), \(A_0=\lceil 2^D\exp(2D(1+L))\rceil\), one may use \(N=1+2\sum_{j=1}^D j(2A_0+1)^{j+1}\). The same count gives the uniform positive floor \(\mu_0=N^{-2}\) on nontorsion heights by considering \(0,P,\ldots,NP\). [Mazur's torsion theorem](https://doi.org/10.1007/BF02684339) · [Bounded-degree floor and count](../gram-formula/REPORT.md)

For a nonzero word put \(Z_\lambda=([e_k]\sum_i[\lambda_i]P_i)^{-1}(O)\subset U\). Its \(k\)-points are exactly the requested torsion-relation locus \(B_\lambda(k)\). It is proper closed, possibly empty, and its reduced projective closure satisfies
\[
 \deg\overline{Z_\lambda}\ \le\
 \frac{D_B e_k^2}{2q}\Big(\sum_i|\lambda_i|\sqrt{d_i}\Big)^2 .
 \tag{5}
\]
It is the rational locus which has a fixed torsion exponent. The geometric union over all torsion orders can be Zariski dense, as for the identity section parametrized by \(B=E\).

**Proof.** Closedness follows from separatedness, and properness from generic independence. Over \(\bar k\) choose a dominating component of the twist cover of degree \(\nu\le m\). On a smooth projective resolution of its graph take the simultaneous morphisms \(\pi\) to \(B\) and \(f_i\) to \(E\), isomorphic to the cover on the smooth admitted open. Such a graph resolution exists in characteristic zero. Write \(H=\pi^*\mathcal O_B(1)\), \(a=\dim B\). For each integer vector \(z\),
\[
 Q(z)=H^{a-1}\cdot(\textstyle\sum_i[z_i]f_i)^*\mathcal O_E(O)
\]
is a nonnegative quadratic form. Nonnegativity follows from nefness, and the parallelogram law from the theorem of the square for the symmetric line bundle on \(E\) (equivalently the theorem of the cube applied to the two maps). This also holds for constant maps by using line bundles. The class \(d_i H-2q f_i^*(O)\) is represented by an effective divisor. The two degree-\(d_i\) forms present the map to \(\mathbf P^1\), their common vanishing on the graph is a fixed divisor, and the pole divisor on \(E\) of \(X^q\) is \(2q(O)\). More explicitly, on each chart where one of the two output coordinates of the resolved map is a unit the corresponding ratio of sections is a regular section of this difference bundle. They glue. Consequently \(Q(e_i)\le d_i\nu D_B/(2q)\). The triangle inequality for the semidefinite form bounds \(Q(e_k\lambda)\) by the right side of (5) times \(\nu\). If the pulled-back section is constant it misses \(O\) by independence and the locus is empty. Otherwise its effective zero divisor has intersection \(Q(e_k\lambda)\) with \(H^{a-1}\). Above \(U\) the cover is finite étale and the zero condition is invariant under the untwisting automorphisms. At the generic point of every component of \(Z_\lambda\), the full degree \(\nu\) therefore contributes, with multiplicity at least one. Pushing forward and discarding effective boundary components proves (5). [The square and cube identities for abelian varieties](https://www.jmilne.org/math/CourseNotes/AV.pdf)

Taking the finite union over primitive words up to sign in (4), for \(0\le r<n\), proves the finite-list statement. For \(r>0\) each point even lies in an intersection of \(n-r\) independent listed loci. Their equations are obtained by group addition and multiplication on the given family or by division polynomials, with the regular group law resolving exceptional coordinate charts. The coefficients, degree bound and equations are effective from the presentation. Determining the rational points of a positive-dimensional relation divisor is a separate problem.


## 2. Thin sets and the obstruction to a universal counting assertion

A subset of \(U(k)\) is *thin* if it is contained in the union of a proper closed subset and the images on \(k\)-points of finitely many generically finite dominant separable covers of degrees at least two with no rational section (use integral covers). We distinguish the set \(\mathrm{Dep}\) of marked rank drops from the set \(\mathrm{Small}_\delta=\{b:x_b<\delta h_B(b)\}\).

**Proposition 3 (standard Néron–Serre specialization theorem, marked version).** The set \(\mathrm{Dep}\) is thin. Colliot-Thélène's Theorem 2.4 states thinness of failure of injectivity for the entire generic Mordell–Weil group of an abelian scheme over a smooth geometrically integral base over a number field. Rationality of the base is unnecessary. A specialized torsion word kills a nonzero generic multiple, so the marked case follows. The following proof also supplies finite covering equations. [Néron, Ch. IV §1, Theorem 6](https://www.numdam.org/item/BSMF_1952__80__101_0/) · [Serre, §11.1](https://page-one.springer.com/pdf/preview/10.1007/978-3-663-14060-3_11) · [Colliot-Thélène, Theorem 2.4](https://arxiv.org/pdf/1906.06670)

Choose a prime \(\ell\nmid e_k\) at which the subgroup generated by the generic marks is injective modulo \(\ell\) in \(E_F(k(U))/\ell E_F(k(U))\). Existence follows because the Mordell–Weil group over a field finitely generated over \(\mathbf Q\) is finitely generated, and only the prime divisors of the finite saturation index and generic torsion can interfere. For each nonzero \(a\in(\mathbf Z/\ell)^n\), choose representatives \(0,\ldots,\ell-1\) and take the finite étale division cover
\[
 [\ell]Q=\sum_i[a_i]P_i .
\]
No component has degree one by the choice of \(\ell\). At a dependent \(b\), divide a nonzero relation modulo torsion by its content, then reduce its coefficients modulo \(\ell\). The specialized torsion point is \(\ell\)-divisible over \(k\) because its order is prime to \(\ell\). Subtracting the \(\ell\)-multiple arising from the lift of the word gives a \(k\)-point of the displayed cover. This proves thinness. A suitable \(\ell\) can be found by testing the finite fiber equations over the explicitly presented function field for a degree-one factor. The rational-point complement of a thin set may itself be empty on a base without the Hilbert property. [Néron (1952)](https://www.numdam.org/item/BSMF_1952__80__101_0/) · [Wong, comparison of Néron, Masser and Silverman](https://arxiv.org/abs/1409.3255)

**Proposition 4 (counterexample, proved here).** For every \(\delta>0\), the small-class set can be nonthin and can contain a positive asymptotic proportion of rational points ordered by height. On \(U=\mathbf G_m^2\) take the Segre height \(H_B(u,v)=H(u)H(v)\), \(F=u^6+1\), and the quadratic-twist marks \((u^2,1),(u^{-2},u^{-3})\). Shrink at the nonrational zeros of \(u^6+1\). Their generic independence follows from the involution \(u\mapsto -u\) on the connected cover \(w^2=u^6+1\), which fixes the first nonconstant map and negates the second. A torsion relation and its transform force both coefficients to vanish. Adding the free coordinate \(v\) preserves independence.

At each fixed \(u\in\mathbf Q^\times\) all but finitely many \(v\) satisfy \(x_b<\delta h_B(u,v)\). This is a nonthin subset of the surface. To see it, suppose that finitely many type-II covers and a proper closed subset contained it. For each cover take the relative algebraic closure of \(\mathbf Q(u)\) in its function field. A nontrivial such extension contributes rational points only over a thin set of \(u\), up to a proper excluded set, by normalization and shrinking the charts. For the other covers the generic \(v\)-fiber is geometrically integral. After removing finitely many \(u\), their restrictions are geometrically integral covers of the \(v\)-line of degree at least two (use generic flatness on finite open charts and geometric integrality of general fibers). Choose a rational \(u\) avoiding all excluded sets by Hilbert irreducibility on the line. In that fiber the original finite union is thin, so cannot contain a cofinite subset of the rational \(v\)-line. This is the fibration argument for Hilbert type. [Bary-Soroker–Fehm–Petersen, proof of Theorem 1.1](https://www.numdam.org/item/10.5802/aif.2899.pdf)

In fact for \(T\to\infty\),
\[
 \liminf\frac{\#\{H_B(b)\le T: |d(b)|<H_B(b)^\delta\}}
                  {\#\{H_B(b)\le T\}}\ \ge\ \min(1,\delta/6).
 \tag{6}
\]
The same lower bound holds with \(T^\delta\) in the numerator. For \(u=a/b_1\) the quadratic class has integral representative \(a^6+b_1^6\), so \(|d|\le2H(u)^6\). Count positive rationals first. Möbius inversion on coprime numerator–denominator pairs gives \(A(Y)=cY^2+O(Y\log(2Y))\), \(c=1/\zeta(2)\), and \(A(j)-A(j-1)\le2j\) for integral \(j\). Partial summation gives \(\sum_{H(u)\le Y}H(u)^{-2}=2c\log Y+O(1)\). For \(0<\alpha<\min(1,\delta/6)\), summing \(A(T/H(u))\) over \(H(u)\le T^\alpha\) now gives \(2c^2\alpha T^2\log T+O(T^2)\). Summing up to \(T\) gives the same expression with \(\alpha=1\). In either case the summed errors are \(O(T\sum_{j\le T}\log(2T/j))=O(T^2)\). Discard \(H_B<T/\log T\) at cost \(o(T^2\log T)\). Every remaining counted pair with \(H(u)\le T^\alpha\) satisfies \(2T^{6\alpha}<H_B^\delta\) eventually. Let \(\alpha\) increase and use sign symmetry to obtain (6). A Veronese re-embedding of sufficiently high degree makes the small-class proportion tend to one for any preassigned \(\delta>0\).

For each fixed reduced class \(d\), its points lift to the fixed equation \(w^m=F/d\). When its cover is geometrically integral of degree \(m>1\), this individual image is thin. Allowing \(d\) to grow gives an infinite union. The arithmetic phrase “close to an \(m\)-th power” here means precisely a small class representative and specifies no archimedean or local distance to a subvariety. Proposition 4 rules out treating that entire union as a universal thin exception with a power-saving count. Proposition 3 alone would allow taking all dependent points as the exception. It gives neither the bounded coefficient box nor a density estimate for an arbitrary height and base.

## 3. A quantitative replacement for families with finite fibers

**Theorem 5 (proved here).** Work over \(\mathbf Q\). Suppose the boundary map \(b\mapsto(t_1,\ldots,t_n)\) has at most \(J\) points in each fiber on the chart. Suppose also that on the represented classes
\[
 r_d=\operatorname{rank}E_d(\mathbf Q)\le A+B\,\omega(|d|),
 \tag{7}
\]
with explicit \(A,B\), where \(\omega\) counts distinct primes and \(\omega(1)=0\). Put \(H=c_3\log T+c_4,\ M_d=\max(\mu_0,c_1\log|d|-c_2)\). For any \(D\ge1,\ T\ge2\) a finite explicit counting bound is
\[
 \#\{b:H_B(b)\le T,\ |d(b)|\le D\}
 \le 2J\,16^n
 \sum_{j=1}^{\lfloor D\rfloor}
 (1+2\sqrt{H/M_j})^{n(A+B\omega(j))}.
 \tag{8}
\]
Here \(M_j=\max(\mu_0,c_1\log j-c_2)\). In particular for fixed \(\delta,\epsilon>0\) the count at \(D=T^\delta\) is \(O_{\delta,\epsilon}(T^{\delta+\epsilon})\), with effective constants depending on the family. If the admitted chart has \(\gg T^\beta\) rational points of height at most \(T\) with \(\beta>\delta\), this gives a power saving in the relative count. Writing \(\mathcal K_\ell\) for the union of division-cover images from Proposition 3, the thin set
\[
 \big(\mathcal K_\ell\cap\mathrm{Small}_\delta\big)\ \cup\
 \{b:h_B(b)<h_0(\delta)\}
\]
then has the same power-saving bound, plus the finite Northcott contribution. Outside it every dependent point lies on the finite explicit union in Theorem 2. The bound (8) even counts all small-class points regardless of dependence.

**Proof.** For a fixed sign and class choose an isomorphism of each moving fiber over \(\mathbf Q\) to its standard twist \(E_d\). The invariant \(t\) is unchanged by the rational rescaling. At most \(J\) base points can give any particular tuple of invariant coordinates. On \(E_d(\mathbf Q)/\mathrm{tors}\), balls of radius \(\sqrt{M_j}/2\) around vectors of norm at most \(\sqrt H\) have disjoint interiors inside the ball of radius \(\sqrt H+\sqrt{M_j}/2\). The resulting volume ratio, times the torsion size (at most 16 by Mazur), gives the point count per mark. The argument includes rank zero. Sum over the two signs to obtain (8).

For effectivity of the power estimate put \(x=\log j,\ L_T=\log T\). There is an explicit \(a_0>0\) with \(M_j\ge a_0(1+x)\), for instance \(\min(c_1/4,\mu_0/(2+2c_2/c_1))\), by splitting at \(x=\max(1,2c_2/c_1)\). Put \(C=2\sqrt{(c_3+c_4/\log2)/a_0}\). For an integer \(P\ge2\), \(\omega(j)\le\pi(P)+x/\log P\). The log of a summand in (8) is at most
\[
 n(A+B\pi(P))\log(1+C\sqrt{L_T})
 +\frac{nBC}{\log P}\sqrt{xL_T}.
\]
Indeed \(\log(1+z)\le z\). For \(x\le\delta L_T\) take \(\log P>2nBC\sqrt\delta/\epsilon\). The second term is at most \(\epsilon L_T/2\), and the first is \(O_P(\log(2+L_T))\) and at most \(\epsilon L_T/2\) beyond an effectively computable threshold. This proves the assertion. The elementary finite sum (8) remains valid well below the asymptotic threshold. The finiteness of the boundary fibers is essential, as Proposition 4 illustrates.


### 3.1. All three twists over every fixed number field

**Theorem 5a (proved here).** Suppose the map to the listed invariant boundary coordinates has finite fibers of uniformly bounded size \(J\) on the chart. For every \(\eta>0\) one can compute a fixed finite union \(Z\) of proper closed relation loci of degrees bounded by (5), and a Serre-thin exception \(V\subset U(k)\), such that
\[
 \mathrm{Dep}\subset Z(k)\cup V,\qquad
 \#\{b\in V:H_B(b)\le T\}=O_\eta(T^\eta).
 \tag{9a}
\]
The order of choices is \(\forall\eta>0\;\exists Z_\eta,V_\eta,C_\eta\;\forall T\ge2\). The coefficient box, the degree bound and the remaining count follow from the twist-class inequalities. Thinness itself is classical by Proposition 3. In general the union must depend on the exponent, as the two pair surfaces in §5.1 show. The square root surface admits one qualitative union for every exponent (Instances §4). The implied constant is effective for the fixed input. In particular any known lower bound \(\gg T^\beta\) for the base gives relative density zero on choosing \(\eta<\beta\). Without such a base lower bound, (9a) is an absolute counting statement. For a generically finite boundary map, restrict to its quasi-finite open in the **source**. The conclusion controls only that open. Positive-dimensional fibers need their own arithmetic hypotheses; the counterexample below exhibits the obstruction. The quasi-finite locus is computable by fiber-dimension tests. A rational fiber bound proved on a specified subset also suffices to count that subset.

**Curve bases (standard).** Under the zero-trace hypothesis, Silverman’s Theorems B–C give bounded height for failure of injectivity on a curve and hence finitely many exceptions of bounded degree by Northcott. Stewart–Top, Lemma 1, use this for nonsplit twist pencils over the rational line. Rubin–Silverberg, Proposition 2.3, specialize independent sections on their parameter curves with only finitely many rational exceptions. In these cases finiteness already includes the small-class parameters where dependence occurs. [Silverman](https://doi.org/10.1515/crll.1983.342.197) · [Stewart–Top, p. 945](https://pure.rug.nl/ws/files/15661651/1995JAmMathSocStewart.pdf) · [Rubin–Silverberg](https://www.math.uci.edu/~krubin/preprints/rank4.pdf)

**Geometric fiber bound (proved here).** Write \(a=\dim B,\ d=\max(1,d_1,\ldots,d_n)\). Fix a target tuple over \(\bar k\) and a fiber finite on the chart. The target coordinate \([u_i:v_i]\) imposes \(v_iF_i-u_iG_i=0\) on the presenting pair \([F_i:G_i]\). Choose a linear form \(l\) nonzero at all chart fiber points; multiply each equation by \(l^{d-d_i}\) to put it in degree \(d\). Every one of these points is isolated locally in their common zero set on \(B\), since the presentations have no base point there and the chart is open. Starting with \(B\), intersect with \(a\) successive generic linear combinations of the equations. At each step retain components already contained in the common zero set and cut every other component properly: over the infinite field \(\bar k\), the finitely many combinations vanishing on any such component form a finite union of proper linear subspaces. Bézout bounds the sum of the reduced component degrees at the next step by \(d\) times the previous sum, including the components retained. After \(a\) steps every positive-dimensional component is contained in the common zero set and therefore misses the isolated chart fiber points. Each of those points survived every intersection and has degree one. This proves \(J_{\rm geom}\le D_B d^a\), regardless of components in the excluded boundary.

**Uniform rank estimate.** Use \(x=\tau_m([\alpha])\) and choose a representative of height \(x\). Let \(K_0=k(E[2],\mu_m)\), choose an integral primitive generator \(\theta\) of this fixed field over \(\mathbf Q\), and set \(D=m[K_0:\mathbf Q]\). For \(L'=K_0(\alpha^{1/m})\) we claim a uniform bound
\[
 \operatorname{rank} E_\alpha(k)\ \le\ \operatorname{rank} E(L')\ \le A'+B'x
 \tag{9b}
\]
with explicit constants. Let \(S_0\) be the rational primes below primes of \(K_0\) above 2 or of bad reduction of the fixed model, including its nonintegral coefficients. Define
\[
 C_0=h(\theta)+\log(2D^2),\qquad
 a_D=D(D-1)(\log2+2C_0),\qquad b_D=2D(D-1)(D+1)/m.
\]
One may take \(A'=2(D(|S_0|+3)+a_D/\log2)\), \(B'=2b_D/\log2\).

Indeed write \(w=\alpha^{1/m}\), so \(h(w)=x/m\). The positive leading coefficient \(c\) of its primitive integral minimal polynomial is at most \(\exp(Dh(w))\). The number \(u=cw\) is integral and has height at most \((D+1)x/m\). Of the integers \(0,\ldots,D^2\), at least one \(j\) makes \(\xi=\theta+ju\) a primitive generator of \(L'\). Indeed each pair of distinct embeddings can forbid at most one \(j\), since the pair \((\theta,u)\) generates \(L'\). Thus \(h(\xi)\le C_0+(D+1)x/m\). Bound each difference of conjugates by twice the product of their moduli truncated below at 1. The discriminant of the integral power basis bounds the field discriminant and gives \(\log|\Delta_{L'}|\le a_D+b_D x\).

All 2-torsion is rational over \(L'\). Away from primes over \(S_0\), the two square classes of the Kummer map of \(E(L')/2E(L')\) are unramified by finite étale division on the good model. For any field \(L'\) of degree at most \(D\) and \(S\) of size at most \(D|S_0|\), the classes with even valuations outside \(S\) have dimension at most \(|S|+D+\log_2 h_{L'}\). Indeed, for \(K=L'\), write \(K(S,2)\) for these square classes. There is an exact sequence
\[
 1\longrightarrow \mathcal O_{K,S}^{\times}/(\mathcal O_{K,S}^{\times})^2
 \longrightarrow K(S,2)\longrightarrow \mathrm{Cl}(\mathcal O_{K,S})[2]\longrightarrow 1 .
\]
The last map sends \(u\) to the ideal class defined by halving its valuations outside \(S\). A principal half-ideal leaves an \(S\)-unit after division by a square, and squaring any representative of a 2-torsion ideal class supplies its preimage. The unit theorem, including roots of unity, gives dimension at most \(D+|S|\) for the kernel. Localization surjects on the full class groups, hence the order of the entire target class group is at most the ordinary class number \(h_K\). This bounds its 2-torsion without requiring that it lift to ordinary 2-torsion. The two Kummer coordinates bound the dimension of \(E(K)/2E(K)\), which in turn bounds the free rank. By Minkowski's bound each ideal class has an integral representative of norm at most \((4/\pi)^{D/2}\sqrt{|\Delta_{L'}|}\). The number of ideals up to \(Y\) is at most \(Y^2\zeta(2)^D\) by the Euler factors of the Dedekind zeta function at 2. Hence \(h_{L'}\le4^D|\Delta_{L'}|\). Applying the square-class bound twice proves (9b). The embedding of the moving fiber into \(E(L')\) only supplies an upper bound on rank. The packing minimum must be taken in \(E_\alpha(k)\), where the lower bound in §1 applies. [Standard Kummer descent](https://doi.org/10.1007/978-0-387-09494-6) · [Minkowski bound and units](https://www.jmilne.org/math/CourseNotes/ANT.pdf)

**Proof of (9a).** Let \(d_k=[k:\mathbf Q],\ U_H=c_3+c_4/\log2,\ x_0=\max(1,2c_2/c_1)\) and \(C=4\sqrt{U_H/c_1}\); use the torsion size bound \(N\) from §1. For \(x>x_0\) the minimum is at least \(c_1x/2\ge(c_1/4)(1+x)\). For \(x\le x_0\) there are only finitely many classes, effectively enumerable as below. Each contributes at most \(JN^n(1+2\sqrt{U_H\log T/\mu_0})^{n(A'+B'x_0)}\) points by packing. This polylogarithmic factor is absorbed effectively in \(T^\eta\) for any \(\eta>0\) (for example by completing the square in \(\sqrt{\log T}\)). Thus \(\mu_0\) enters only a prefactor, independently of the choice of \(\delta\). The number of twist classes of \(x\le\delta\log T\) is \(O_k(T^{d_k(d_k+1)\delta})\) with an effective constant. Assign to each a representative in \(k\) of that height, and count primitive minimal polynomials of degree at most \(d_k\), whose coefficients have modulus at most \(2^{d_k}T^{d_k\delta}\). Each polynomial has at most \(d_k\) roots. Over \(\mathbf Q\) one may instead index by signed \(m\)-power-free integers with \(|d|\le T^\delta\), use \(x=\log|d|\) in the floor, use \(\tau_m\le x\) in (9b), and replace \(d_k(d_k+1)\) by 1.

For each remaining class \(x>x_0\) the logarithm of the number of possible marked tuples is at most
\[
 n\log N+nA'\log(1+C\sqrt{\log T}) + n B' C\sqrt{\delta}\log T .
\]
Fix one model \(E_\alpha/k\) for the class. In its rational free lattice, distinct vectors are at distance at least \(s=\sqrt{c_1(1+x)/4}\). Disjoint open balls of radius \(s/2\) around vectors in the closed ball of radius \(\sqrt H\) fit in a ball of radius \(\sqrt H+s/2\). The volume ratio has exponent \(r_\alpha=\operatorname{rank}E_\alpha(k)\), including exponent zero in rank zero. Each free vector has at most \(N\) point representatives. Take the \(n\)-th power for ordered tuples, using \(r_\alpha\le A'+B'x\), \(\log(1+z)\le z\) and \(x/\sqrt{1+x}\le\sqrt x\). For any fiber of this class choose a \(k\)-isomorphism to this model by rescaling its twist parameter by an \(m\)-th power. All such choices preserve \(t\), even if they give different signs or phases of a mark. Each tuple on the chosen model yields one invariant-coordinate tuple, which has at most \(J\) base preimages. Taking the union over tuples costs this factor \(J\) once per tuple. It suffices to have the fiber bound on the rational subset being counted. Geometric quasi-finiteness guarantees such a bound. [Kernel-checked packing and tuple counting](Packing.lean)

Choose
\[
 0<\delta\le\min\left(1,\frac{\eta}{3d_k(d_k+1)},
                  \left(\frac{\eta}{3(1+nB'C)}\right)^2\right).
\]
By completing the square,
\[
 nA'\log(1+C\sqrt{\log T})\le(\eta/3)\log T+3(nA'C)^2/(4\eta).
\]
This proves an effective \(O_\eta(T^\eta)\) bound for all class-small points in this range. Let \(\mathcal K_\ell\) be the finite union of rational images of the division covers of Proposition 3. Take \(V=(\mathcal K_\ell\cap\mathrm{Small}_\delta)\cup\{h_B<h_0(\delta)\}\), which is defined independently of knowing the rank of the specialized marks. The first set is both thin and bounded by the count just proved, and the second is a finite enumerable set. Theorems 1–2 give \(Z\) explicitly. This proves (9a). Here \(\mathrm{Small}_\delta=\{b:x_b<\delta h_B(b)\}\) is fixed independently of \(T\). Its count up to \(T\) uses the larger cutoff \(x_b\le\delta\log T\). Proposition 3 proves thinness of the intersection by containment in a finite union of division-cover images, independently of that count. No thinness conclusion for the whole small-class set follows from its cardinality. The count uses no dependence hypothesis. Its constants can be very large. For example, for the sextic curve over the rationals, taking the generic descent field of degree bound \(D=12\), two marks, \(\eta=1/2\) and \(U_H=1\), the displayed choice permits \(\delta\) of order \(10^{-12}\); the small-class prefactor still involves the Northcott floor. The grid-specific constants use smaller descent fields and sharper minima. [Numerical inequalities for both grids](INSTANCES.md#1-statement-for-the-readme)

**The role of the fiber assumption (counterexample, proved here).** Even if one allows *any* exceptional set, the relative density-zero version of (9a) fails on arbitrary bases. Use the genuine congruent-pair surface \(S\) in §5. It contains a Zariski-dense set of dependent rational pairs of fixed class 5. Indeed \(G=(-4,6)\) on \(Y^2=X^3-25X\) has infinite order. Its double has nonintegral abscissa \(1681/144\), while rational torsion points of this integral short equation have integral coordinates by Nagell–Lutz. Pairs \(([i]G,[j]G)\) with nonzero \(i,j\) are Zariski dense in the product of two curves. Map to \(S\) by \(x=X_1/5,\ z=X_2/5,\ w=5(Y_1/25)(Y_2/25)\). This dominant map places both marks in the cyclic group on the fixed twist, and \(f(x)=5(Y_1/25)^2\). Thus the asserted dependence and class statements hold.

Embed \(S\) into some \(\mathbf P^N\), form \(S\times\mathbf P^1\), and pull the same generically independent marks back along the first projection. Use the Segre–Veronese height \(H_S(s)^K H(v)\) with \(2K>N+1\). The total number of rational points up to \(T\) is \(O(T^2)\), since \(\sum_s H_S(s)^{-2K}<\infty\) by the elementary count \(O(Y^{N+1})\) on \(\mathbf P^N(\mathbf Q)\). Given any finite union \(Z\) of proper closed subsets of the product, some \(s\) in the Zariski-dense set just constructed has vertical fiber not contained in \(Z\). This follows also from openness of projection of the nonempty complement. Outside finitely many points of that fiber all its rational points are dependent and outside \(Z\), giving \(\gg_Z T^2\). Any exception containing them has positive lower relative density, even though \(\mathrm{Dep}\) is Serre-thin. This disproves the unrestricted density conclusion independently of how “small class” is defined.

### 3.2. Counting a class at every base height

**Geometric input (prior, primary statements checked).** For an irreducible closed \(V\) in a polarized abelian variety \(A/\overline{\mathbf Q}\), its Ueno locus is the union of all translates of positive-dimensional abelian subvarieties contained in \(V\), including translates by nontorsion points. Write \(V^\circ\) for the complement. For a subgroup \(\Gamma\subset A(\overline{\mathbf Q})\) of finite rank \(\rho\), Gao–Ge–Kühne's Theorems 1.1 and 1.1′ give a cover of \(V\cap\Gamma\) by at most \(c(g,\deg_LV)^{1+\rho}\) such cosets allowing dimension zero, and this same bound for \(\#(V^\circ\cap\Gamma)\). Their statement gives existence of \(c\). Rémond's Theorems 1.1–1.2 give the prior explicit-in-the-ambient-variety coset bound. Its numerical form, supplied by Rémond and printed on p. 643 of David–Philippon, applies to a principal polarization defined by a symmetric line bundle \(M\). In their notation put \(g=\dim A\), let \(k_0\) define the polarized pair, and let \(h_\theta(A)\) be the projective height of its origin in the specified \(M^{\otimes16}\) theta embedding (Euclidean norm at infinity). Then
\[
 K(V)=\left(2^{34}[k_0:\mathbf Q]\max(1,h_\theta(A))\,\deg_{M^{\otimes16}}V\right)^{g^{\,5(\dim V+1)^2}}
 \quad\Longrightarrow\quad
 \#(V^\circ\cap\Gamma)\le K(V)^{1+\rho}. \tag{9c}
\]
Indeed every coset meeting \(V^\circ\) in the cover is a singleton. All three sources allow geometric cosets, and the rank counts free generators. The theta height and its defining polarization belong to the fixed ambient variety. Gao–Ge–Kühne also cite the explicit uniform self-product bound of David–Philippon (2007), Theorem 1.13. We use the earlier numerical formula (9c). [Rémond, original Theorems 1.1–1.2](https://www.imj-prg.fr/preprints/247.pdf) · [David–Philippon, pp. 641, 643 and Notation 3.2](https://ems.press/content/serial-article-files/42941) · [Gao–Ge–Kühne, Theorems 1.1 and 1.1′](https://arxiv.org/pdf/2105.15085)

**Square-axis specialization (standard).** For \(X_-+X_+=2X_0\) in \(E^3\), Caro–Garcia-Fritz classify the elliptic curves on the surface (Theorem 1.2) and give the exponential finite-rank count off the Kawamata locus (Theorem 1.3). This directly supplies the qualitative square-axis bound. Rémond’s explicit form gives the numerical constant used for the grids. [Caro–Garcia-Fritz](https://arxiv.org/abs/2310.17592) · [Grid class counts](INSTANCES.md#5-height-free-counts-for-a-prescribed-class)

**Per-class corollary (proved here from the prior theorems).** On the untwisting cover \(U'\) let \(f=(f_1,\ldots,f_n)\) be the tuple of maps to \(E\). In \(A=E^n\) with its product principal polarization take the distinct irreducible components \(V_i\) of the closure of its image. Put \(s=\#\{i\}\), \(K=\max_i K(V_i)\). Fix a class represented by \(\alpha\in k^\times\), a root \(w_\alpha^m=\alpha\), and the corresponding isomorphism \(\iota_\alpha:E_\alpha\to E\) over \(\bar k\). Count the \(b\in U(k)\) of this class admitting a lift with \(w_b=z w_\alpha,\ z\in k^\times\), whose tuple belongs to some \(V_i^\circ\). Their number, with **no height cutoff**, is at most
\[
 J\sum_i K(V_i)^{1+nR_\alpha}\le JsK^{1+nR_\alpha},
 \qquad R_\alpha=\operatorname{rank}E_\alpha(k). \tag{9d}
\]
Here \(J\) bounds the fibers on the subset counted as in Theorem 5a. If every physical point has such a lift, (9d) includes all physical points of the class, dependent or independent. One can equivalently count only lifts outside the Ueno loci of all components containing them.

**Proof.** Write \(F(b)=z^m\alpha\); rescaling by \(z\) takes the rational marks to \(E_\alpha(k)\). The chosen lift has tuple in \(\Gamma_\alpha=(\iota_\alpha E_\alpha(k))^n\) of rank \(nR_\alpha\). Conversely its invariant abscissae recover at most \(J\) base points. Apply (9c) to each component, sum and multiply by \(J\). Counting requires only one admissible lift per base point. The same proof for several curves or twist-character blocks uses the product group, of rank the **sum of the ranks of the factors with multiplicities**. On the two pair surfaces of §§4–5 the image closure is \(E^2\), entirely its own Ueno locus. In particular the class-5 dense family from §3.1 prevents a height-free count there.

**Summation (proved here).** For \(X\ge0\), the minimal-polynomial argument of §3.1 bounds the number of classes with \(x\le X\) by \(C_k e^{D_k X}\), where one may take \(D_k=d_k(d_k+1)\), \(C_k=d_k^2(2^{d_k+1}+1)^{d_k+1}\). For signed rational reduced classes take \(D_k=1,\ C_k=2\). By (9b) and (9d), all admissible points of all these classes at **all** heights number at most
\[
 JsC_k K^{1+nA'}\exp\!\big((D_k+nB'\log K)X\big). \tag{9e}
\]
In particular a cutoff \(X=\delta\log T\) with \(\delta\le\eta/(D_k+nB'\log K)\) gives a \(T^\eta\) bound without truncating the heights of the points in those classes. This strengthens the packing step only where the geometric hypothesis applies. Over \(\mathbf Q\), if (7) holds, summing up to \(|d|\le Y\) instead gives \(O_\epsilon(Y^{1+\epsilon})\) at all heights: split \(\omega(j)\le\pi(P)+\log j/\log P\) with \(\log P>nB\log K/\epsilon\). This estimate and its constant are effective using (9c). For Theorem 5a's thin exception, the bounded-base-height part \(\{h_B<h_0(\delta)\}\) still contributes its separate finite Northcott term. The fixed-sextic use of uniform Mordell–Lang and the fixed-step square analogue already occur in the same owner's earlier attacks. The arithmetic steps here identify the subgroup, fiber cost, class sum and explicit polarization constants in this general framework. [Earlier cube theorem and review](../../reviews/prior-cubes-vectors/DIGEST.md) · [Earlier square result and status](../../reviews/prior-squares/REVIEW.md) · [Numerical specialization](INSTANCES.md#5-height-free-counts-for-a-prescribed-class)

### 3.3. Fixed descent fields and the exponent of the small-class count

**Theorem 5c (independently refereed deduction).** The rank input is fixed-field isogeny descent, as in Dujella’s prime-support and class-group estimate, §4, (14). The quadratic endpoint below uses Smith, Part II, Theorem 1.1. [Dujella](https://arxiv.org/abs/2312.03655) · [Smith](https://arxiv.org/abs/2207.05143) · [5c referee](../../reviews/general-theorem/REVIEW-5C.md)

Retain the chart, finite fiber bound \(J\), independent sections and invariant coordinates of Theorem 5a. Let \(d=[k:\mathbf Q]\). Index twists by a parameter \([\alpha]\in k^\times/k^{\times m}\), and define its reduced integral ideal, log size and prime support count by
\[
 \mathfrak d=\prod_{\mathfrak p}\mathfrak p^{\,v_{\mathfrak p}(\alpha)\bmod m},
 \qquad x=\log N_{k/\mathbf Q}\mathfrak d,\qquad
 \omega_k(\mathfrak d)=\#\{\mathfrak p:\mathfrak p\mid\mathfrak d\}.
 \tag{13}
\]
Remainders lie in \(\{0,\ldots,m-1\}\). For \(k=\mathbf Q\), \(x=\log|d_{\rm red}|\) for the signed reduced integer. The number field convention uses the unnormalized log ideal norm.

Assume that a fixed number field \(K\supset k\) contains \(\mu_\ell\) for a prime \(\ell\), and that every twist \(C_\alpha\) over \(K\) has a \(K\)-rational cyclic isogeny of degree \(\ell\) whose kernel and dual kernel have all their points over \(K\). Assume \(C_\alpha\) and its quotient have good reduction outside a fixed finite set \(S_0\) of primes of \(K\) containing those over \(\ell\), together with primes above \(\mathfrak d\). Define
\[
 A=2\big(r_1(K)+r_2(K)+|S_0|+\dim_{\mathbf F_\ell}{\rm Cl}(K)[\ell]\big),\qquad
 B=2[K:k].
\]
Then \(R_\alpha=\operatorname{rank}C_\alpha(k)\le A+B\omega_k(\mathfrak d)\). Thus \(\max(A,B)\) works as the constant multiplying \(1+\omega_k(\mathfrak d)\). Here \(r_1,r_2\) are the numbers of real places and conjugate pairs of complex places. All quantities are fixed number-field data. One may replace the class-group dimension by \(\log h_K/\log\ell\), using the explicit class-number bound of §3.1. The accompanying script evaluates \(A,B,u_m\) from signatures, group invariants and the fixed prime count. [Exact constants](instances.py)

Use \(H\le c_3 h_B+c_4\) for the maximum marked canonical height. Write \(M\ge c x-c'\), \(c>0,\ c'\ge0\), for the class floor on *every* nontorsion rational point. In the three original models (1)–(3) supply these constants: over \(\mathbf Q\) take the constants of §1 for the reduced integer. Over \(k\) take \(c=c_1/(md),\ c'=c_2\) from the \(\tau_m\) comparison of §1. Indeed, writing the fractional principal ideal of a representative as \(\mathfrak a/\mathfrak b\) in lowest terms, \(N\mathfrak a,N\mathfrak b\le\exp(d h(\alpha))\), by the finite-place sums for \(\alpha^{-1},\alpha\). The reduced ideal divides \(\mathfrak a\mathfrak b^{m-1}\), hence \(x\le md\,\tau_m\). Combine the class floor with the uniform positive floor \(\mu_0\) from §1. Put
\[
 x_0=\max(1,2c'/c),\quad a=\min(c/4,\mu_0/(1+x_0)),\quad
 U=c_3+c_4/\log2,\quad C=2\sqrt{U/a}.
\]
Thus \(M\ge a(1+x)\), also for subgroups generated by the marks. A direct better floor may replace \(a\).

For every \(\delta>0\), \(T\ge2,\ L=\log T\), and \(H_B(b)\le T\), each dependent specialization with \(x\ge\delta L\) and marked rank \(0<r<n\) has \(n-r\) independent integral words modulo torsion with
\[
 \|\lambda\|_\infty\le\left\lfloor(\gamma_r U/(a\delta))^{r/2}\right\rfloor . \tag{14}
\]
If also \(\delta L\ge2c'/c\), the smaller ratio \(2U/(c\delta)\) suffices. Rank zero admits coordinate unit words. Take their finite union as in Theorem 2 with the same degree bound. The first box also works intrinsically for \(x\ge\delta\max(\log2,h_B(b))\), by taking \(L=\max(\log2,h_B(b))\). The remaining dependent points form a subset of the fixed thin set obtained by intersecting the complementary intrinsic class condition with Proposition 3's covers.

For the whole small-class sector let \(P=\max(2,\lfloor\sqrt L\rfloor)\), let \(N\) bound rational torsion cardinalities as in §1, and put \(u_m=\#(\mathcal O_k^\times/\mathcal O_k^{\times m})\#{\rm Cl}(k)[m]\). Explicitly, with cyclic class-group invariants \(h_i\), this is \(m^{r_1(k)+r_2(k)-1}\gcd(m,|\mu(k)|)\prod_i\gcd(m,h_i)\). Then
\[
\begin{split}
 \#\{b\in U(k):H_B(b)\le T,\ x\le\delta L\}
 &\le Ju_m N^n\,T^\delta(1+\delta L)^{d-1}
       (1+C\sqrt L)^{n(A+Bd P)}\\
 &\quad{}\cdot\exp\!\left(
   \frac{n Bd\,\delta\log(1+C/\sqrt\delta)}{\log P}\,L\right).
                                                        \tag{15}
\end{split}
\]
In particular the exponent is \(\delta+o(1)\). Explicitly the excess is the logarithm of the factors after division by \(T^\delta\), divided by \(L\). For fixed \(\delta\) it is \(O(1/\log L)\) as \(L\to\infty\). The tuple bound per class is uniform \(T^{o(1)}\) even if no cutoff on \(x\) was imposed: a nontorsion point of height \(\le UL\) forces \(x\le UL/a\), while the all-torsion tuples contribute at most \(N^n\). Uniformly for \(1\le Y\le T^{\delta_0}\) with \(\delta_0>0\) fixed, the same proof counts \(N\mathfrak d\le Y\) by \(O_{\epsilon,\delta_0}(YT^\epsilon)\) for every \(\epsilon>0\): use cutoff \(Y\) in the ideal count and the uniform \(\delta_0\) bound per tuple. Formula (15) counts all small-class points regardless of dependence.

**Computed scale of the error.** On the square instance, using its three-pair version of (15) at \(\delta=0.1\), the excess above \(\delta\) is approximately \(0.93,0.19,0.10,0.076\) at \(\log E=10^3,10^6,10^9,10^{12}\), respectively. The referee evaluated the displayed envelope. These figures measure the upper bound’s exponent. [5c referee, §2](../../reviews/general-theorem/REVIEW-5C.md) · [Square envelope](INSTANCES.md#3-magic-squares-of-squares)

**Proof.** Work in \(C_\alpha(K)\), whose rank bounds the rank over \(k\). Both isogeny connecting homomorphisms embed their cokernels into the cubic, quadratic or more generally \(\ell\)-power Kummer classes over \(K\) with valuations divisible by \(\ell\) outside \(S=S_0\cup\{\mathfrak P:\mathfrak P\mid\mathfrak d\}\). Indeed each kernel identifies with \(\mu_\ell\) and the good division torsors away from \(\ell\) are étale. The unit/ideal sequence in §3.1 with exponent \(\ell\) bounds either dimension by \(r_1(K)+r_2(K)+|S|+\dim{\rm Cl}(K)[\ell]\) since \(\mu_\ell\subset K\) (localization is a quotient, hence cannot increase the dimension modulo \(\ell\)). The composition with the dual is \([\ell]\), so the sum of the cokernel dimensions bounds \(\dim C_\alpha(K)/\ell C_\alpha(K)\). Since \(|S|\le|S_0|+[K:k]\omega_k(\mathfrak d)\), this proves the rank estimate. This argument via rank over \(K\) needs no condition on \([K:k]\) modulo \(\ell\). Hermite–Hadamard applied with \(H\le UL,\ M\ge a(1+x)\) gives (14).

At most \(u_m\) twist classes yield a given reduced ideal: two parameters with the same valuation remainders differ by a class with valuations divisible by \(m\), to which the ideal/unit exact sequence applies. For \(Y\ge1\) the number of integral ideals of norm \(\le Y\) is at most \(Y(1+\log Y)^{d-1}\). At a rational prime \(p\) the Dedekind zeta Euler factor is coefficientwise bounded by \((1-p^{-s})^{-d}\) since each residue degree is at least one. Sum the resulting ordered \(d\)-fold divisor count by bounding the last factor by \(Y/(j_1\cdots j_{d-1})\) and the harmonic sums by \(1+\log Y\). This normalization of the class matters: even over \(\mathbf Q\), the quadratic classes of ratios of two distinct primes in \([Y/2,Y]\) include \(\gg(Y/\log Y)^2\) different classes with \(\tau_2\le\log Y\).

Finally \(\omega_k(\mathfrak d)\le d(P+x/\log P)\): at most \(d\) prime ideals lie over each rational prime, and the number of large rational prime divisors of \(N\mathfrak d\) is at most \(x/\log P\). Use (8)'s disjoint-ball argument in \(C_\alpha(k)\) to bound each tuple by \(N^n(1+C\sqrt{L/(1+x)})^{nR_\alpha}\). In the part of the exponent proportional to \(x\), monotonicity of \(x\log(1+C\sqrt{L/x})\) bounds it by \(\delta L\log(1+C/\sqrt\delta)\) times its coefficient (continuously at \(x=0\)). Multiply by the class count and the fiber multiplicity \(J\) to obtain (15). For the height-free count off the Ueno locus in (9d), the same descent gives \(Y^{1+o(1)}\) points at **all** heights for \(N\mathfrak d\le Y\): split the primes as above with \(P=\max(2,\lfloor\sqrt{\log Y}\rfloor)\) in \(JsK(V)^{1+nR_\alpha}\), using the maximum over the image components as in (9d). [Kernel-checked packing implication](Packing.lean) · [Kummer descent, Silverman, Chapter X](https://doi.org/10.1007/978-0-387-09494-6)

**Families (proved here from their torsion actions).**

| Family over fixed \(k\) | Choice of fixed descent data |
|---|---|
| Quadratic twists of **any** fixed \(E/k\) | \([-1]\) acts trivially on \(E[2]\), so \(K=k(E[2])\) works for every twist, with \([K:k]\le6\). If a \(k\)-rational 2-isogeny exists, take \(K=k\): the kernel and its dual of order two are rational. This includes full rational 2-torsion and congruent-number curves. |
| Quartic twists \(y^2=x^3+\alpha x\) | \((0,0)\) supplies a \(k\)-rational 2-isogeny and its dual kernel is rational. Take \(K=k\). |
| Cubic twists \(y^2=x^3+b_0\alpha^2\) of a fixed \(j=0\) model | Index by \([\alpha]\in k^\times/k^{\times3}\) and use (13) with \(m=3\). Take \(K=k(\mu_3,\sqrt{b_0})\); \(1-\omega\) has kernel \(O,(0,\pm\sqrt{b_0}\alpha)\), and its dual is associate over \(K\). The sextic floor of §1 applies since \(\tau_6([b_0\alpha^2])\ge2\tau_3([\alpha])-h(b_0)\), by \(h(b_0(\alpha z^3)^2)\ge2h(\alpha z^3)-h(b_0)\). For \(b_0=16\) over \(\mathbf Q\), the sharper \(R\le6+4\omega(\alpha_{\rm red})\) and the 18-gap application are in Programme B. |
| General sextic twists \(y^2=x^3+\alpha\) | The canonical rational 3-isogeny has kernel ordinates \(\pm\sqrt\alpha\), and its descent uses varying quadratic class groups. No fixed \(K,\ell\) works for the unrestricted family, as shown below. The general estimate (9b) still applies. A fixed square class gives the preceding row, and a fixed class modulo cubes gives a quadratic twist subfamily. |

For clarity on the unrestricted sextic row, at \(\ell=2\) take a parameter with a valuation one at a prime unramified in any proposed \(K\). The cubic \(X^3+\alpha\) then has no root in \(K\). At odd \(\ell\), even the quadratic subfamily contains a twist by a quadratic extension disjoint over \(K\) from \(K(E[\ell])\): choose a quadratic character ramified at a prime of \(k\) unramified in a normal closure of \(K(E[\ell])/k\). An element acting trivially on the original \(\ell\)-torsion and by \(-1\) on the twist has no nonzero fixed vector. This disproves the fixed *rational-kernel* hypothesis for the full family, without making a claim about rank bounds obtainable by other methods. Quadratic twists themselves use \(\ell=2\).

In each qualifying row include in \(S_0\) the primes above \(m\ell\) and of bad reduction of the fixed equations. Away from this set and the reduced ideal a local power rescaling gives a unit twist; adjoining its root is unramified and preserves good reduction. Its isogenous quotient also has good reduction there. A restriction to an arithmetic set of cubic parameters needs at most one chosen cubic class per point; if the same sextic class has several descriptions, counting all of them is an upper bound. [Quadratic torsion action, Smith, §1.3.1](https://arxiv.org/pdf/2207.05674) · [Cubic twists and isogeny descent, Bhargava–Elkies–Shnidman](https://arxiv.org/abs/1610.05759) · [Programme B Part III](../../barrier/programme-b/PART3.md)

**Averaged endpoint for quadratic twists over any fixed number field (proved here with Smith's prior moment theorem).** For fixed \(\delta>0\), the small-class count of a quadratic twist family in Theorem 5c is \(O_{E,k,\delta}(T^\delta)\). For \(N\mathfrak d\le T^{\delta/2}\) use (15), which gives \(T^{\delta/2+o(1)}\). On \(T^{\delta/2}<N\mathfrak d\le T^\delta\) every tuple count is at most \(JN^n(1+C\sqrt{2/\delta})^{n R_\alpha}\). For each fixed \(b>0\) one has
\[
        \sum_{[\alpha]\in k^\times/k^{\times2},\ N\mathfrak d_2(\alpha)\le Y}
             \exp(bR_\alpha)\ll_{E,k,b} Y .
\]
Indeed each nontrivial class labels a distinct quadratic extension \(L_\alpha=k(\sqrt\alpha)\) and \(R_\alpha\le\operatorname{rank}E(L_\alpha)\). Its relative discriminant divides \((4)\mathfrak d_2(\alpha)\): at each finite prime locally rescale \(\alpha\) to valuation zero or one and use the order generated by its square root. Conversely every odd prime in \(\mathfrak d_2\) ramifies, so \(N\mathfrak d_2\ll_k N\operatorname{disc}(L_\alpha/k)\). Thus the absolutely discriminant-ordered quadratic extensions up to height \(H\) number \(O_k(H)\), by the bounded multiplicity of the reduced ideals and the standard linear ideal count. For the latter, in each ideal class fix an integral inverse representative \(\mathfrak b\). Each integral \(\mathfrak a\) in the class of norm \(\le Y\) has \(\mathfrak a\mathfrak b=(\beta)\). Dirichlet's unit lattice permits a generator whose conjugates all have absolute value \(\le c_k(N\mathfrak b\,Y)^{1/d}\). Counting this box in the fixed lattice \(\mathfrak b\) gives \(O_{\mathfrak b,k}(Y)\) choices. Apply Smith, Part II, Theorem 1.1 at \(\ell=2\), with \(H=|\Delta_k|^2N(4)Y\). His moment range includes every fixed \(b\) for sufficiently large \(H\), and the trivial class and bounded \(Y\) are absorbed in the constant. Take \(b=n\log(1+C\sqrt{2/\delta})\) to obtain the endpoint. Under the Ueno-locus hypothesis of (9d), use the same moment with \(b=n\log\max(2,K_{\rm ML})\), where \(K_{\rm ML}=\max_i K(V_i)\) is the maximum of the component bases in (9d). It then bounds all admissible points on quadratic classes of norm \(\le Y\) by \(O(Y)\) **at all heights**. The fully numerical square bounds below use elementary descent at a slightly smaller cutoff. [Smith, Part II, Theorem 1.1 and Example 3.9](https://arxiv.org/pdf/2207.05143) · [Square constants](INSTANCES.md#1-statement-for-the-readme)

## 4. Two representations of an integer as a sum of two cubes

Let \(S\subset\mathbf P^3\) be the Fermat cubic surface \(a^3+b^3=c^3+e^3\). Use the chart \(e(a^3+b^3)\ne0\) and its ordinary logarithmic projective height \(h\). Put \(D=(a^3+b^3)/e^3\), \(F=-432D^2\), and \(d=\mathrm{red}_6(F)\). On the affine cubic \(s^3+t^3=D\) the origin is \([1:-1:0]\). The two representations \((a/e,b/e),(c/e,1)\) give marks \(P,Q\) on the same sextic twist through
\[
 (s,t)\longmapsto
 (X,Y)=\left(\frac{12D}{s+t},\frac{36D(s-t)}{s+t}\right).
 \tag{9}
\]
Substitution and the inverse \(s=(36D+Y)/(6X),\ t=(36D-Y)/(6X)\) verify the pointed birational isomorphism of smooth elliptic curves. On the cover obtained by adjoining a cube root of \(D\), normalization sends the two representations to two points of \(C_1:s^3+t^3=1\). Conversely a general pair in \(C_1^2\) determines the surface point by projectivizing its four coordinates, with three simultaneous cube-root choices over \(\bar{\mathbf Q}\). Thus the marked maps are independent projections after passing to this cover and identifying the constants. In particular these sections vary in two independent directions.

The first boundary coordinate in the convention of §1 is
\[
 X^3/F=-4(a^2-ab+b^2)/(a+b)^2,
\]
and the second uses \(c,e\). Thus (2) gives \(H\le h/3+A_1\), \(A_1=(\log12+\log9)/6\), and (3) gives \(M\ge \log|d|/36-A_2\), \(A_2=\log72/6+\log2/12\). The boundary map has fiber size at most \(J=12\) on the admitted chart. Each ratio \([a:b],[c:e]\) has at most two values for a fixed boundary coordinate, and the relative scaling of the two pairs has at most three values.

**Corollary 6 (refereed dependence criterion, off-line count from Heath-Brown).** Suppose \(h\ge192\) and \(\log|d|\ge3h/2\). The pair is dependent if and only if the two representations agree up to interchange, or one equals the double of the other up to interchange. For two distinct unordered representations with all four entries positive, the two marks are independent. If \(h\ge40,\ \log|d|\ge4h\), even signed dependent pairs must agree up to interchange. At multiplicative height at most \(T\), Heath-Brown’s Theorem 1 bounds **all** chart points off the equality and interchange lines by \(O_\epsilon(T^{4/3+\epsilon})\). This also bounds the dependent pairs outside the displayed relation curves. The total number of chart points is \(\gg T^2\). This last lower bound includes diagonal representations and makes no counting assertion about the strictly positive distinct chamber alone.

**Cube-free integral representations (standard).** On \(C_m:s^3+t^3=m\) for positive cube-free \(m>2\), Fujita–Nara, Corollary 3.4 and Theorem 1.5, show that two integral representations distinct up to interchange give independent points which extend to a system of generators of \(C_m(\mathbf Q)\). Their span is saturated, with no height threshold. Our criterion concerns signed projective rational pairs: on scaling the common sum to its cube-free representative the summands may acquire denominators. In the two specified class-height sectors it gives explicit tests on those rational representations, including the doubling graphs (10). [Fujita–Nara, pp. 1–2 and Corollary 3.4](https://www.impan.pl/shop/en/publication/transaction/download/product/82023?download.pdf)

**Proof of the finite list.** In the first range
\[
 9M-H\ge h/24-9A_2-A_1>0
\]
(the strict inequality already holds at 192). In the second, \(4M-H\ge h/9-4A_2-A_1>0\). There is no rational torsion except \(O\) in either range. The lower bound from (3) applies even to torsion with \(XY\ne0\) and would force \(\log|d|\le36A_2\). An affine point with \(X=0\) cannot be rational since \(F<0\). For \(Y=0\), \(-F\) is a cube and has square class 3, so its unique sixth-power-free representative is 27. Thus \(d=-27\), excluded. Both marks are affine, so their rank is positive. In rank one \(\gamma_1=1\) and (4) in its pointwise version gives sup norm at most 2, respectively 1. Up to overall sign the primitive sup-norm-two words are the coordinate axes and the slopes \((1,\pm1),(1,\pm2),(2,\pm1)\). The axes have no zero here.

For explicit equations let \(\iota(s,t)=(t,s)\). The doubling map on \(C_D\) is
\[
 \psi(s,t)=
 \left(\frac{-t(2s^3+t^3)}{s^3-t^3},\frac{s(s^3+2t^3)}{s^3-t^3}\right).
 \tag{10}
\]
Indeed inversion interchanges the coordinates. Intersect the tangent \(s^2u+t^2v=D\), parametrized by \((u,v)=(s+t^2z,t-s^2z)\), with \(u^3+v^3=D\). The third intersection gives the two coordinates in (10) in reverse order. Thus the curves are the graphs of identity, \(\iota,\psi,\iota\psi\) and the reverses of the last two. They are actual equations on the original projective coordinates. Homogeneity of (10) gives, for its doubling graph,
\[
 c(a^3-b^3)=-b(2a^3+b^3),\qquad e(a^3-b^3)=a(a^3+2b^3).
\]
Use the analogous swaps and reversals. The case \(s=t\) gives 2-torsion and has already been excluded. Each graph relation implies dependence wherever defined. For unequal positive \(s,t\) the two entries of (10) have opposite signs, proving the positive assertion.

**Proof of the count (standard, Heath-Brown).** Take primitive integral coordinates and set \((W,X,Y,Z)=(a,b,-c,-e)\). This gives Heath-Brown’s nonsingular cubic (1), \(W^3+X^3+Y^3+Z^3=0\). Its rational lines are the three pairwise cancellations in \(W+X+Y+Z=0\). They give equality, interchange and \(a+b=c+e=0\). The last line has \(D=0\) and misses the chart. Thus every point being counted contributes to his \(N^{(0)}(2T)\), since the Euclidean norm of the primitive vector is at most twice its maximum coordinate. His Theorem 1 counts even nonprimitive integer vectors off these lines and gives the asserted exponent. The diagonal line \([a:b:a:b]\) in the chart supplies the total lower bound. [Heath-Brown (1997), pp. 17–19, equation (1) and Theorem 1](https://www.impan.pl/shop/en/publication/transaction/download/product/109531?download.pdf)

**Twist-class calculation (refereed illustration of (8)).** The curve \(Y^2=X^3-432D^2\) has CM by \(\mathbf Z[\omega]\) over \(K=\mathbf Q(\omega)\) and its degree-three endomorphism \(\alpha=1-\omega\) has rational kernel there. The two affine kernel points are \((0,\pm12\sqrt{-3}D)\). The same holds for the reduced coefficient \(d\) by rational isomorphism. Let \(\mathcal S\) consist of primes of \(K\) above \(6d\). The Kummer image of \(E(K)/\alpha E(K)\) in \(H^1(K,E[\alpha])=K^\times/K^{\times3}\) is unramified away from \(\mathcal S\). At such a prime the elliptic model has good reduction, \(\alpha\) is finite étale and the preimage of a section extends to a finite étale torsor. Since \(K\) contains \(\mu_3\) and the residue characteristic is not 3, the valuations of an unramified Kummer class are multiples of 3 there. The Eisenstein integers are a PID with six units, so these classes have dimension at most \(|\mathcal S|+1\) over \(\mathbf F_3\), generated by uniformizers at \(\mathcal S\) and unit classes. The free \(\mathbf Z[\omega]\)-module after quotienting torsion has rank \(r_K/2\) where \(r_K\) is the integral rank. Its quotient by \(\alpha\) has dimension \(r_K/2\) and is an image of \(E(K)/\alpha E(K)\). It follows that
\[
 r_d\le r_K\le 2(|\mathcal S|+1)\le 10+4\omega(|d|).
\]
This is the elementary one-isogeny descent bound, sufficient even with its slack. Apply (8) with \(J=12,n=2,\delta=3/2,A=10,B=4\). The removed points of height \(h<192\) form a finite, explicitly enumerable set. This elementary class count gives the weaker \(O_\epsilon(T^{3/2+\epsilon})\) for dependent pairs off the listed graphs. For explicit Serre-thin covers in Proposition 3 take \(\ell=11\). On the geometric cover \(C_1^2\) a generic division would induce a rational map to the elliptic curve, extending to a morphism. Restriction to each factor would divide \([a_i]\) by 11 in the endomorphism ring, forcing \(11\mid a_i\). Also \(11\nmid2520\). [Standard isogeny descent, Chapter X](https://doi.org/10.1007/978-0-387-09494-6) · [Satgé on cubic Selmer groups](https://doi.org/10.1016/0022-314X(86)90075-2)

For a concrete point of the large-height sector take the prime \(p=2^{521}-1\) and the diagonal pair \((1,p-1),(1,p-1)\) in integer coordinates. The prime has valuation one in \(1+(p-1)^3=p(p^2-3p+3)\) and does not divide \(p-1\). Hence \(p^2\mid |d|\) and the first sector inequality holds. The script certifies primality and the valuations. Section 6 gives a strictly positive, unordered-distinct pair in this sector. The small distinct positive example \(1^3+12^3=9^3+10^3\) checks the charts but lies below the height cutoff. [Symbolic and arithmetic checks](surfaces.gp)

## 5. Pairs of right triangles of the same area

The product Kummer model is standard (Gvirtz, §1), as is the action of sign and rational 2-torsion on the triangle representatives (Lowry-Duda, §3.1). Corollary 7 tests equality or doubling modulo these symmetries on the stated chart. [Gvirtz](https://arxiv.org/abs/1902.02897) · [Lowry-Duda](https://arxiv.org/abs/2002.01024)

Write \(f(x)=x^3-x\). Take the surface \(w^2=f(x)f(z)\) on the affine chart \(f(x)f(z)\ne0\), with
\[
 F=f(x),\qquad P=(x,1),\quad Q=(z,w/f(x))\quad\text{on }Fy^2=X^3-X .
\]
This is the common-sign quotient of \(E^2\), \(E:Y^2=X^3-X\), on this chart. On the quadratic cover the two fixed-curve points are \((x,\sqrt{f(x)}),(z,w/\sqrt{f(x)})\), hence the independent product projections. The invariant boundary map \((x,z)\) has fiber size at most 2. The height \(h=h(x)+h(z)\) is the Segre height of these boundary coordinates, an ample pullback on the finite normalized compactification over \((\mathbf P^1)^2\). Write \(d\) for the signed square-free class of \(F\). On a fixed fiber the substitution gives the congruent-number curve \(Y^2=X^3-d^2X\). A point with \(Y\ne0\) gives a rational right triangle of area \(|d|\) by taking absolute side lengths \((X^2-d^2)/Y,\ 2dX/Y,\ (X^2+d^2)/Y\). Conversely a triangle of area \(|d|\) yields such a point by the usual chord parametrization of the circle, or \(X=|d|(C+A)/B,\ Y=2d^2(C+A)/B^2\) for legs \(A,B\), hypotenuse \(C\). Thus pairs of such triangles supply the surface parameters up to the conventional symmetries.

**Sharper height constants (proved here).** The fixed duplication map is \(((X^2+Z^2)^2,4XZ(X^2-Z^2))\). For a real rational abscissa on the normalized sup-unit sphere the first coordinate is at least 1 and both coordinates have absolute value at most 4. At 2, by symmetry use a unit coordinate 1 and a second coordinate \(u\). If \(|1+u^2|\ge|2|\) the first coordinate is at least \(|2|^2\), and otherwise \(|u|=1,\ |1-u^2|=|2|\). This gives a lower bound \(|2|^3\). All odd primes have good reduction. Consequently (1) holds with \(L=\log8/6,\ U_E=\log4/6\) for rational twist points, whose fixed abscissae are rational. If \(x=a/b\) in lowest terms, \(|d|\mid |ab(a^2-b^2)|\le H(x)^4\), and the same is true for \(z\). Therefore
\[
 M\ge \log|d|/8-L,\qquad
 H\le h/2-\log|d|/8+U_E .
 \tag{11}
\]
The second inequality uses \(\max(h(x),h(z))=h-\min(h(x),h(z))\). For (8) one may simply use \(H=h/2+U_E\).

Define
\[
 \mathcal A(t)=\{t,-1/t,(t+1)/(t-1),(1-t)/(t+1)\},\qquad
 g(t)=\frac{(t^2+1)^2}{4t(t^2-1)} .
\]

**Corollary 7 (proved here).** If \(h\ge32,\ \log|d|\ge h/2\), the pair is dependent exactly when
\[
 z\in\mathcal A(x)\quad \text{or}\quad z\in\mathcal A(g(x))\quad
 \text{or}\quad x\in\mathcal A(g(z))
 \tag{12}
\]
where all functions are read projectively. If \(h\ge16,\ \log|d|\ge h\), only \(z\in\mathcal A(x)\) is possible. Among chart points of multiplicative height at most \(T\), the dependent points outside (12) number \(O_\epsilon(T^{1/2+\epsilon})\). There are \(\gg T\) chart points overall, including the diagonal.

**Proof.** From (11), \(9M-H\ge h/8-9L-U_E>0\) in the first case, and \(4M-H\ge h/8-4L-U_E>0\) in the second. In either range \(\log|d|>8L\). Any rational torsion point with nonzero ordinate would violate the lower bound (3), which is valid at every such point. Hence the rational torsion consists precisely of \(O\) and the three points with abscissae \(0,1,-1\) in the twist model. Both marks are nontorsion on the chart. As in §4 the rank-one words have norm at most 2 or 1. Translation by \((e,0)\), \(e=0,1,-1\), replaces the invariant abscissa \(t\) by \(e+f'(e)/(t-e)\), giving exactly the three nonidentity functions in \(\mathcal A\). Negation leaves \(t\) unchanged, and doubling gives \(g(t)\). Two elliptic points have the same abscissa exactly when they agree up to sign. This proves both implications of (12), also when one of the displayed signs exchanges the two lifts of \(w\). Use the projective charts at removable divisors. In the two large-class ranges a doubled nontorsion point cannot be a point of order two.

For the count, \(Y^2=X(X-d)(X+d)\) has all of \(E[2]\) rational and good reduction outside \(2d\). The two Kummer square classes of a rational point are unramified outside these primes by the same étale argument as in §4. Rational square classes supported there have dimension at most \(1+\omega(2|d|)\), including the sign. Subtracting the rational 2-torsion dimensions gives \(r_d\le2\omega(2|d|)\), and in particular the looser \(4+2\omega(|d|)\) used below. Apply (8) with \(J=2,n=2,\delta=1/2,A=4,B=2\). The diagonal \(z=x,\ w=f(x)\) gives \(\gg T\) points since \(H_B=H(x)^2\). Here again \(\ell=11\) gives explicit division covers, by restriction to the two factors upstairs in \(E^2\). With \(x=z=2^{521}-1\) the valuation of \(f(x)\) at that prime is one, proving the first sector is nonempty at large height. Two nontrivial inputs for the area-34 charts are \((-2,48),(-16,120)\) on \(Y^2=X^3-34^2X\). [Heath-Brown on congruent-number Selmer groups](https://doi.org/10.1007/BF01231285) · [Symbolic checks](surfaces.gp)


<a id="51-the-finite-family-must-vary-with-the-counting-exponent"></a>

### 5.1. In general the finite family must vary with the counting exponent

**Proposition (proved here).** On each surface in §§4–5, for its indicated height and any finite union \(Z\) of proper closed subsets, there is a \(c_Z>0\) such that the dependent points off \(Z\) of height at most \(T\) number \(\gg_Z T^{c_Z}\) for all sufficiently large \(T\).

**Proof.** On \(E^2\) take the graphs of \([m]\) on the first factor, \(m=3,5,7,\ldots\). They are distinct curves. On the congruent-pair surface the quotient by simultaneous negation takes each graph to a rational curve. Explicitly it has first coordinate \(x=x(P)\), second \(x([m]P)\) and third \(y(P)y([m]P)\), all in \(\mathbf Q(x)\). The first coordinate recovers the parameter. Different graphs still have different images because simultaneous negation preserves each graph and the quotient fibers on the chart are its orbits. All image points supplied by this parametrization on the admitted chart have a relation between the two marks. Indeed, on untwisting these are \(P,[m]P\) up to simultaneous sign. The base height along the curve satisfies \(H_B\ll_m H(x)^{1+m^2}\), since \([m]\) induces a degree \(m^2\) map on the abscissa line.

For taxicab pairs use \(C_1:s^3+t^3=1\) with origin \([1:-1:0]\). The map \(C_1^2\dashrightarrow S\) projectivizes \((s,t,s',t')\). Its general fibers are the simultaneous scalings by \(\mu_3\). These fix the origin of \(C_1\) and thus commute with \([m]\). On its graph put \(u=s/t\). The three functions \(s/t,\ s'/t,\ t'/t\) are invariant under these scalings and belong to \(\mathbf Q(u)\). Indeed \(t^3=1/(1+u^3)\), and after adjoining \(\mu_3\) the fixed field is the rational function field in \(u\); descent of constants gives the assertion over \(\mathbf Q\). Thus \([u:1:s'/t:t'/t]\) parametrizes a rational curve birationally, on which the two marked representations are related by \([m]\) after common untwisting. The graph images are again distinct, by the orbit description. Their projective coordinates on the parameter line are forms of degree \(D_m\ge1\) after clearing denominators and base factors. In fact \(D_m\le1+m^2\). On \(C_1\) the poles of \(s,t\) are bounded by its degree-three line-at-infinity divisor \(I\); those of \(s',t'\) are bounded by \([m]^*I\). The four functions therefore define a linear series of degree at most \(3(1+m^2)\). It factors through the quotient map \(u:C_1\to\mathbf P^1\) of degree three, so its moving degree is \(3D_m\). Hence \(H_B\ll_m H(u)^{1+m^2}\). Positive unordered-distinct pairs may also be imposed here: the real point \(s=t=2^{-1/3}\) has order two by the inversion law, so it is fixed by odd \([m]\). Both points stay in the positive arc for \(s/t\) in an interval about 1. Remove the finitely many coincidences up to interchange, which satisfy \([m\pm1]P=O\).

Only finitely many of the irreducible graph images can be components of \(Z\). Choose another one and remove the finitely many boundary and intersection parameters. The elementary coprime numerator–denominator count gives \(\gg Y^2\) rational parameters of height \(\le Y\), also in any fixed nonempty real interval. The parameter is recovered on the indicated chart. Taking \(Y\) to be a sufficiently small fixed multiple of \(T^{1/(1+m^2)}\) works on either surface and gives \(c_Z=2/(1+m^2)\) for any missed graph with that multiplier. This also supplies a counterexample to interchanging the quantifiers in the general quasi-finite theorem. For physical grids the dimensions and geometry differ. The square root surface admits one qualitative finite union for all exponents by algebraic quasi-hyperbolicity and Faltings. On the cube fourfold the fixed-union assertion is open; an explicit count uniform in the shortest relation is available. [Proofs for the grids](INSTANCES.md#4-can-one-use-the-same-finite-union-for-every-exponent)

**Surface criterion for a single union (proved here).** Suppose Theorem 5a holds on the chart \(U\) of a projective surface \(B/k\). Consider the distinct geometric curve components of the closures of **all** the \(Z_\lambda\) from Theorem 2 which meet \(U\), descend to \(k\), and have normalization isomorphic over \(k\) to \(\mathbf P^1\). There exists a finite union of relation loci with \(O_\epsilon(T^\epsilon)\) dependent \(k\)-points outside it for every \(\epsilon>0\) if and only if this set of curves is finite. This is a geometric criterion for existence. Theorem 5a supplies the effective union for each individual exponent.

To prove sufficiency, include one defining relation for every such rational curve in a union \(Z_*\). For fixed \(\epsilon>0\), consider the finitely many components of the explicit \(Z_\epsilon\) outside \(Z_*\). A component with a distinct Galois conjugate has only finitely many \(k\)-points, by intersecting the two curves. For a \(k\)-defined component one may add its finitely many singular points and pass to the normalization. Genus zero without a \(k\)-point contributes nothing there. Genus at least two contributes finitely many points by Faltings. At genus one, if there is a \(k\)-point, use it as origin. The pullback of \(\mathcal O_B(1)\) has positive degree, so the elliptic canonical height is at most \(c(h_B+1)\) on that normalization: a sufficiently large multiple of the pullback minus \((O)\) is ample and its height is bounded below. Packing in the Mordell–Weil lattice of the curve bounds its count by \(O((1+\log T)^{r/2})\) at rank \(r\). Thus every one of the finitely many components contributes \(O_\epsilon(T^\epsilon)\), as does the complement of \(Z_\epsilon\) by (9a).

Conversely, a finite union of proper loci on a surface has only finitely many curve components. On any missed \(k\)-rational curve from the criterion, the normalization map is birational and the pullback hyperplane degree is some \(e\ge1\). Away from finitely many parameters its points are on the admitted chart, satisfy a relation and miss the proposed union. A homogeneous presentation on \(\mathbf P^1_k\) gives \(H_B\ll H(t)^e\); even \(t\in\mathbf P^1(\mathbf Q)\) supplies \(\gg T^{2/e}\) distinct \(k\)-points. This contradicts the all-exponent count. For a subset defined by a physical real chamber, the sufficiency proof still works on restriction; the lower-bound argument on a given curve requires a real interval of admissible parameters. [Faltings](https://doi.org/10.1007/BF01388432) · [Application to the square root surface](INSTANCES.md#4-can-one-use-the-same-finite-union-for-every-exponent)

## 6. Exact nontrivial inputs

**Taxicab pair (proved here with the finite integer tests in the script).** Let \(p=2^{521}-1,\ p'=p+888,\ t=p'/p,\ R=6/5,\ k=R^2,\ K=(k^3-1)/3\). Put
\[
 u=(t+K/t)/2,\quad v=(t-K/t)/(2R),\quad
 (a,b,c,e)=((1+u)/2,(1-u)/2,(k+v)/2,(k-v)/2).
\]
Since \(u^2-kv^2=K\), expansion gives \(D_0=a^3+b^3=c^3+e^3\). Both representations are positive and unordered-distinct. The script certifies primality of \(p,p'\), verifies \(v_p(D_0)=v_{p'}(D_0)=-2\), and reduces the four coordinates to a primitive integral vector of height \(H\) satisfying \(H>2^{300}\) and \(H^3<(pp')^4\). Since \(F=-432D_0^2/e^6\), the two valuations of the reduced class are both 2 modulo 6 and hence exactly 2. Thus \(|d|\ge(pp')^2>H^{3/2}\). Corollary 6 proves that these two marks are independent, with no factorization of \(D_0\) or Mordell–Weil rank computation. [Exact inputs and verification](surfaces.gp)

**Congruent pair (proved here with exact factorization).** Set \(t=10000,\ x=(t^2+2)/(t^2-1),\ z=x+1,\ w=x(x+1)t(x-1)\). The equation \((x-1)(x+2)=t^2(x-1)^2\) gives \(w^2=f(x)f(z)\). In lowest terms
\[
 x=33333334/33333333,\quad z=66666667/33333333,\quad
 H_B=2222222277777778,\quad d=74074075185185174074074 .
\]
The class is the square-free part of \(3(t^2+2)(2t^2+1)(t^2-1)\). Its prime factorization before square-free reduction has exponents \(1,5,1,1,1,1,1,1,1,1\) at \(2,3,11,19,73,101,137,739,1187,66666667\), respectively. Thus \(|d|\ge H_B>2^{48}\), and \(z\) is none of the four elements of \(\mathcal A(x)\). Corollary 7 proves that the two marks are independent. [Exact inputs and verification](surfaces.gp)

## 7. Precedents, scope and reproducibility

**Standard and previously established.** Néron–Serre gives the thin injectivity exception on arbitrary smooth geometrically integral bases, as recorded in Proposition 3. Colliot-Thélène's complementary Theorem 1.1(a)⇒(d) gives a nonthin set of fibers of rank strictly above generic rank when the total space of the positive-relative-dimensional abelian scheme is rational over the number field. Ambient rank can increase while every generic mark specializes independently. Neither conclusion controls the height count of the points outside a prescribed set of marked relations. [Colliot-Thélène, Theorems 1.1 and 2.4](https://arxiv.org/pdf/1906.06670)

Silverman's theorem over a base curve compares the specialized canonical height divided by a degree-one base height with the function-field height at large base height. Positive definiteness on a chosen subgroup then gives injectivity at large height. A higher-dimensional base can have dependent points of unbounded height, but dimension alone does not force that behavior. Masser (1989) proves a quantitative almost-all injectivity result. In the formulation reported by Wong for fixed ground field, the exceptional parameters of Weil height at most \(h\) lie on a hypersurface of degree polynomial in \(h\) which does not contain the base. We checked Masser's publisher abstract and the account in Wong. The 1989 primary full text could not be obtained from the publisher or JSTOR, so we attribute this formulation to Wong and make no claim about Masser's original numerical exponent. [Néron](https://doi.org/10.24033/bsmf.1427) · [Silverman](https://doi.org/10.1515/crll.1983.342.197) · [Masser (1989)](https://doi.org/10.1090/S0002-9947-1989-0974783-6) · [Wong, introduction](https://arxiv.org/abs/1409.3255)

The literature audit found no matching higher-dimensional statement combining an explicit finite union of proper relation loci with an \(O_\eta(T^\eta)\) dependent complement for each prescribed exponent. It also compares the specific grid applications and the explicit pair criteria with their closest precedents. The two pair criteria concern restricted class-height sectors. For the integral cube-free pairs and the count off the lines, the stronger published conclusions are given alongside Corollary 6. [Stage III literature audit](../../literature/novelty-general/REPORT.md)

**Precedents for Theorem 5c (prior, with quantitative comparison).** Bombieri–Zannier obtained a uniform rational-point estimate on elliptic curves with full rational 2-torsion over \(\mathbf Q\), using rank and packing. In the formulation of Naccarato's introduction its exponent is \(C/\sqrt{\log\log B}\) for the naive multiplicative cutoff \(B\) sufficiently large relative to the model. Naccarato, Theorems 1.1 and 2.1, obtains \(B^{C/\log\log B}\) for a rational point of order two, with model threshold, by 2-isogeny descent and a minimum-height estimate. Dujella, Theorem 1.1, gives the canonical-height count of this latter order over fixed \(k\) with a \(k\)-rational point of prime order \(\ell\), for \(\log B\ge\max(h(E),e)\) in her conventions. The order of our one-class estimate in (15) is therefore classical in the applicable torsion cases. The present proof uses the fixed twist-class floor, accounts for the multiplicity of the reduced ideals, and passes to dependent marked tuples on the base via its finite fiber bound. Helfgott–Venkatesh, §1.2 and Corollary 3.11, use angular separation of local slices for \(S\)-integral points in the Mordell–Weil lattice. Our separated-ball count applies to all rational points up to a height cutoff and uses none of that integral repulsion. Heath-Brown's two papers use full 2-descent for congruent-number curves; Part II, Theorem 1, proves every fixed Selmer-size moment in the odd squarefree residue classes. Alpöge, §5.3, extends the exponential-moment bound to even congruent-number classes. Smith, Part II, Theorem 1.1, supplies the endpoint over arbitrary fixed number fields. [Alpöge](https://arxiv.org/abs/1412.1047) No novelty is claimed for the descent, packing, or rank moments. [Bombieri–Zannier](https://doi.org/10.1070/IM2004v068n03ABEH000483) · [Naccarato](https://arxiv.org/pdf/2105.04032) · [Dujella](https://arxiv.org/pdf/2312.03655) · [Helfgott–Venkatesh](https://arxiv.org/pdf/math/0405180) · [Heath-Brown I](https://page-one.springer.com/pdf/preview/10.1007/BF01231285) · [Heath-Brown II](https://page-one.springer.com/pdf/preview/10.1007/BF01231536) · [Smith](https://arxiv.org/pdf/2207.05143)

**Verification.** The standalone Lean file proves the three field identities, a valuation-remainder divisibility lemma for a signed power-free representative, and its three integer-valued corollaries. Each declaration has an axiom audit. The file assumes the curve and coordinate equations, the nonzero factors specified in the statements, and the precise reduced-exponent condition. It needs no roots of unity for these polynomial identities. The separate lattice formalization assumes a positive shortest length, positive Hermite parameter, nonzero pivot determinant and its stated Hermite inequality. Here it is applied only at \(r\ge1,\ M>0\). The geometric, specialization and counting results above are written proofs. Run both checks from the repository root.

~~~sh
nice -n 19 ~/.elan/bin/lake env lean general/theorem/TwistClass.lean
nice -n 19 gp -fq general/theorem/surfaces.gp </dev/null
~~~

[Standalone Lean proofs](TwistClass.lean) · [Independent integer and polynomial checks](surfaces.gp) · [Referee report on the fixed-curve Gram paper](../../reviews/general/REVIEW.md)

