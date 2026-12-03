# Closing referee report on the depth size model

**Verdict.** I sign the universal feasibility theorem for the leading-order model actually defined in Parts 1–3. One candidate simultaneously satisfies the strongest linear relaxation and every combined lattice inequality. This covers all 14,560 full-support residual words and requires neither a board nor irreducibility. The full reduced value curve has the degree, side divisors and vertex multiplicities of Theorem 1. A reducedness argument missing from its proof is supplied below. I also sign the two explicit bounds under irreducibility over \(\mathbf Q\), with the three pointwise conclusions stated in §3.3. The unrestricted pointwise claim in the opening about the lattice floor goes beyond the proof. [Part 4](../../squares/depth/PART4.md)

## The five repairs to Part 3

1. Part 3 now distinguishes a value-curve point from a board and requires the positive, distinct, nine-square chart. It identifies the single nonboundary factor on the computed words and refers to Part 4 for the full curve.
2. The torsion-distance assertion now requires a good unit prime prime to the signed sum. The \(13\)-adic example, branch units and finite-precision limitations are included.
3. Parts 2 and 3 now allow shared \(7\) with all cells units for 235. Part 3 also allows shared \(5\) and retains the partial-content exception \(v_5(K)=5<6\) for 253. In the short “Atoms” list in §1.6, the finite torsion-abscissa test for a row-content prime still needs full row depth: the same 253 example has \(v_5(M_0/D)=-1\).
4. The mass calculation now requires \(K_S\) and the signed real contributions in addition to the mark heights. The fixed-word asymptotics retain the real corrections. The \(D^{70/73}\) shorthand in §1.6 should still be read at zero leading deficit.
5. The conclusion now leaves the signed digits, simultaneous prime factors and square-cell lift open. One sentence in §2.4 still suggests that both dyadic and **triadic** digits follow from leading coefficients. For 235 the constant and evaluation give \(v_3(S)\le1\) once \(3\mid D\) is used. Identification of the signed phase at 3 uses the separate local argument. The five substantive repairs are in place. [Part 3](../../squares/depth/PART3.md) · [Part 2, §2](../../squares/depth/PART2.md#22-the-table) · [Previous review](REVIEW-PART3.md)

## The universal witness

A **board word** here means a primitive signed integer triple with all coordinates nonzero, even sum, and ordered magnitudes different from \((1,2,1)\). The definition is combinatorial. I checked it directly for all 14,560 distinct full-support triples in the residual table. The theorem has no norm cutoff. The two-support sector is outside its definition. [Input list](../../squares/profiles/residual-74.csv.gz)

**Correct the quantifier on row 7.** The level-3 LP applies its phase mark and Hermite rows only when \(|C_\epsilon|>2\). At \(C_\epsilon=0\) the displayed row 7 literally demands \(K_D\le0\), inconsistent with the proposed \(K_D=(4-z)/n>0\). For instance 235 has \(K_D=3/73\) and one zero phase. At \(|C|=2\) the two bounds would be redundant. With the earlier definition the witness covers the kernel and signed pairing equations, variable bounds, real terms, opposite-depth bounds, the coordinate and trace bounds, the content row, pair positivity and Hermite rows, empty phases, nonempty-phase mark and Hermite rows, positive semidefiniteness, and **every** nonzero quotient-lattice class with all its applicable phase masses added. The SDP includes a zero phase in a membership sum when \(\epsilon\cdot v=0\), with zero mass. At \(r_{ij}=0\) all allowed real sign patterns give the same witness. [LP](../../squares/depth/phase_lp.py) · [SDP](../../squares/depth/phase_sdp.py)

For the proof use the effective divisor \(X=(f)_0-zE_\sigma\) on the connected surface \(A_c\). Each coordinate has a double pole along \(B_i\). The three pole divisors have no common component. Thus
\[
 X\cdot B_v=2|c\times v|^2-z(\sigma\cdot v)^2=n\,v^{\mathsf T}Gv .
\]
The first equality follows from the integer determinants of the homomorphisms on \(E^2\), with self-intersection zero for parallel kernels. The second follows by expanding the four signed masses at the candidate. A nonzero class modulo \(\mathbf Zc\) gives a smooth, possibly disconnected kernel \(B_v\). None of its components is in \(X\). Indeed their directions have integer coordinates \(w_i\). On such a translate cancellation of the double poles of the three abscissae forces identical pole sets: two endpoint terms cannot cancel each other, and cancellation of just an endpoint with the middle would require an integer square ratio of 2. Constant coordinates cannot supply a missing pole. The three equal pole sets give equal \(|w_i|\) and the signed diagonal already removed from \(X\).

At the origin the local intersection contributes at least \(4-z\). At each non-two-torsion phase point with \(C_\epsilon\mid\epsilon\cdot v\), it contributes at least one. Distinct signed triples remain distinct on the surface even if their plane images coincide. Their total gives exactly the required lower bound. This proof works for a divisor with multiplicities and does not rely on Theorem 2. The quadratic form is positive on the quotient since it is at least \((2-3/W)|c\times v|^2/n\). Apply planar Hermite to the quotient lattice and to \(\epsilon\cdot v\equiv0\bmod C_\epsilon\), of index \(|C_\epsilon|\). Specializing the lattice inequality to \(v=C_\epsilon e_i\) gives the mark row. The remaining linear restrictions follow from the displayed candidate by substitution. This proves feasibility beyond the finite tests.

## The full value curve

The proper object is the **reduced image of the whole residual divisor**, with the diagonal removed when \(z=1\). On the nonboundary chart this tests whether a relation holds for some choice of signs. Generically the only identification is simultaneous negation. Any other sign change persisting on a component would force one coordinate to be torsion and constant. The remaining two vary along an integer-direction translate, already excluded. “Two-to-one” is a generic degree statement and includes the possibility that negation exchanges two components.

**A reducedness detail is needed.** The pole count in §1.3 counts the divisor cycle, while the degree claimed is that of its reduced image. Generic two-to-one on supports alone cannot remove a multiplicity of the zero divisor. Here is a check in characteristic zero. On a repeated component \(df|_{A_c}\) would vanish identically. Away from the poles and two-torsion points the invariant differentials would give
\[
 (y_-,-2y_0,y_+)\ \parallel\ (c_-,c_0,c_+).
\]
Write \(x=x_0,\ s=x_+-x_0,\ U(x)=x^3-x\). The function \(x\) is nonconstant by the translate argument. Consequently \(U(x-s)=aU(x)\) and \(U(x+s)=bU(x)\) for constants \(a,b\). Addition yields \(s^2=k(x^2-1)\) with \(k=(a+b-2)/6\). The case \(k=0\) gives the removed diagonal, simple by \(\Delta\ne0\). Otherwise subtraction gives
\[
 2s\big((3+k)x^2-(1+k)\big)=(b-a)x(x^2-1).
\]
The bracket cannot vanish identically. This puts \(s\) in \(\mathbf C(x)\), contradicting that \(k(x^2-1)\) has simple zeros and is its square. Thus \(X\) is generically reduced on every component. As a divisor on a smooth surface it has multiplicity one throughout the cycle.

I checked the boundary count in §§1.1–1.3. At the all-origin point the residual multiplicity is \(4-z\), including tangent directions counted with multiplicity at a repeated root of the cusp quartic. At the \(W-3\) other two-pole points the two branches are smooth with different tangents. The pole degree of \(S/D\) upstairs is \(2(4-z)+4(W-3)=2n\). There is no base point of this pencil on the plane curve because the zero direction at the origin has been removed. This gives degree \(n=2W-2-z\). Complex multiplication by \(i\) induces \(D\mapsto-D\), and the nonzero \(m^n\) coefficient fixes the sign. On \(S=0\) the non-two-torsion phase orbits contribute the division polynomials, with repeats allowed, and each two-torsion vertex has intersection \(2-z\). On \(D=0\) the tangent directions give the primitive cusp polynomial and the row vertices have multiplicities \(2(c_i^2-1)\). On \(m=0\) the Gaussian kernels give the squared abscissa factor. The extra two powers of \(D\) for even \(c_0\) come from \(\tau=(0,0)\) at the middle two-pole vertex. In Lemma C(b) the use of \(y(P_+)\ne0\) is justified: \(x(P_+)=\pm1\) would give the two different endpoint two-torsion points, whose combination cannot equal \(c_0T\) with these parities. The side orders at the six vertices are the ordinary multiplicities since the indicated side has minimum order on each branch.

I sign the three side divisibilities for the full curve. This closes the missing exhaustion for that definition. It gives no general identification with the single largest Kummer factor. The separate factorizations give irreducibility over \(\mathbf Q\) for the 17 listed words. [Structure replay](../../squares/depth/part4_structure.py) · [Factorizations](../../squares/depth/part4_structure.out)

## The explicit constants

**Theorem 2 passes under \(\mathrm{Irr}(c)\).** I checked Habegger's Theorem 1 at the source. Its hypotheses are absolute irreducibility and positive partial degrees. For an irreducible rational polynomial its conjugate absolute factors have the same bidegree \((p/r,q/r)\). The projective factor-height bound in Lemma 2.1 and division of Habegger's inequality by \(r\) give the asserted rational version. Singular points are allowed. The six dehomogenizations and linear shears preserve rational irreducibility and give \(p=n\), \(q=n-b_i\) or \(n-b'\), all positive. Their coefficient norm is at most \(2^n\|F_c\|_1\). These estimates fit inside \(\eta_c\), including the rational-factor allowance. [Habegger, Theorem 1](https://arxiv.org/pdf/1608.04206)

Primitivity, \(\gcd(D,S)\mid F_c(1,0,0)\), and the bound on \(\max(D,S)/m\) yield \(2L-\log\|F_c\|_1\le h(S/D)\le2L\). The positive chart makes the six rational projection heights exactly the stated logarithms. Completing the quadratic inequality for the larger normalized height gives \(5\sqrt{2n\eta_c L}+25n\eta_c\), with another \(n\eta_c\) sufficient to replace \(h(S/D)\) by \(2L\). This verifies \(E_c(L)\). Keep the written real corrections for the contents.

**Theorem 3(b) passes for its three displayed families.** One has \(0<\sigma_c\le1\), and at the proposed cutoff \(E_c(L)/L\le0.1\sigma_c+26\sigma_c^2/5000<\sigma_c/5\). For the Hermite slack the error is at most \((3/2+1/(\sqrt3|c_k|))E\), since \(M_-M_+>mD\). The coordinate-floor slack costs at most \(2E\); the \(6h_i-\sum\log g'_j\) slack costs at most \(6E\), using \(\prod J_j/m^3=1-(D/m)^2<1\). These give the claimed margins. The thresholds \(4.064\cdot10^9\) and \(3.872\cdot10^9\) for the two triangles are rounded values of **\(\log e\)** at the cutoff. The formal hypotheses and the pause summary identify irreducibility. The opening's “rows that involve only mark heights and contents” should say “the three families in §3.3,” including the stated exception for the coordinate floor. Here \(h_i\) is half the naive projection height on a chart point. Conversion to the canonical mark estimates stated for boards uses the separate height comparison for board doubles.

## Floor words and state at the pause

The 188 residual words give equality with the **bare** lattice floor at the candidate. For \(z=0\) this requires \(|c\times v|^2=2\), equivalent to two equal magnitudes: a unit pair with signs gives an integral vector perpendicular to \(c\), and every such perpendicular vector is \(c\times v\) by primitivity. For \(z=1,\ W>6\) the scaled lower bound \(4-6/W>3\) rules it out. At \(W=6\) only **two** of the three orderings of \((1,1,2)\) are board words. To justify the assertion about *all* row-8 equalities, a positive contributing phase forces \(\sum v_i\) even. Then all three nonzero diagonal two-torsion points also lie on \(B_v\cap X\), in addition to the points counted in the proof. This makes the row strict.

In §3.4 the elementary mark inequality for the naive height holds at every chart point. The cited canonical lattice floor for arbitrary combinations is established for **boards**. The opening's “every point” and the suggestion that all arithmetic height is supplied by the primes of \(D_K\) should be narrowed. Intersection support at the origin is a geometric statement. It does not evaluate every local height of an individual specialization. The conditional Theorem C, the open even-multiple case and the absence of an exclusion of either triangle survive the pause. The equal-height orthogonality discussion in §4 is stated for \(z=0\) on an irreducible curve and for the aligned pair; keep those qualifiers on its bounded-height inference.

One ancillary numerical argument in the pause summary should be omitted. For a residual divisor with \(z=1\), \(X^2=8W-12\), since each \(B_i\cdot E_\sigma=1\). For a split into two summands of self-intersection at least two, the indicated Hodge argument gives \(Y_1\cdot Y_2\ge\sqrt{2X^2}-2\). The stated \(4\sqrt W-2\) uses the \(z=0\) value. Lemma A also only needs and treats integer-direction elliptic translates for the main proofs. A general Hodge argument excluding all elliptic components has to treat CM directions as well. Neither issue affects Theorems 1–3 as signed above.

## Verification and limits

All seven reviewed text, source and output files matched revision ca4e79d. Both author replays finished. The 17 factorizations, constants, division-polynomial norms through 74 and quartic discriminant agreed, apart from timing and memory counters. The profile output matched exactly. Its 22,844-word count covers the linear checks. Its lattice loop only uses words of maximum entry 12, vectors in \([-3,3]^3\), and individual phases with signed dot product zero. It does not replay the full combined congruence row on 22,844 words. I independently checked every combined lattice row on all 188 ordered board words through entry 8 using the earlier referee's complete short-vector replay. The 188 in this small test is a separate count from the 188 floor words in the residual list.

From the repository root, with cypari2 and python-flint for the structure replay:

~~~sh
scratch="$(mktemp -d)"
nice -n 19 python3 -B squares/depth/part4_structure.py > "$scratch/structure.out"
nice -n 19 python3 -B squares/depth/part4_profile.py --bound 40 > "$scratch/profile.out"
cmp "$scratch/profile.out" squares/depth/part4_profile.out
~~~

I did not replay the 14,560-word all-vector certificate already checked in the previous review, attempt any further factorizations, or search for boards or even multiples. No computation is pending.

## Verdict and statements safe to quote

- **Refereed written proof.** Every board word admits one simultaneous witness for the earlier leading-order LP and all-vector lattice relaxation. No combination of those model inequalities excludes a full-support residual word. Finite-height arithmetic, the square-cell lift and phases at an actual point remain separate questions.
- **Refereed written proof with the reducedness argument above.** The whole reduced value curve has degree \(2W-2-z\), is even in \(D\), and has the stated side divisors and vertex multiplicities. The three side divisibilities follow for every word. **Exact computation** gives rational irreducibility for 17 words.
- **Conditional on rational irreducibility.** The explicit \(E_c(L)\) controls six projection heights. The three families in §3.3 hold with their stated margins for \(L\ge5000n\eta_c/\sigma_c^2\). The universal feasibility theorem requires no such hypothesis.

~~~markdown
| II | For every primitive full-support word of even sum except ordered magnitudes (1,2,1), one candidate satisfies the entire specified leading-order LP and every combined lattice inequality. This size model excludes no full-support residual word. The full reduced value curve has degree 2W−2−z and gives three necessary side divisibilities. Under rational irreducibility, verified for 17 words, an explicit height comparison gives margins for the three families in §3.3. Both norm-five square-cell cases remain open. | Independently refereed written proofs, with a reducedness argument in the review. Exact factorizations for 17 words. | Index 2, refereed. These deductions do not use it. | [Depth IV](squares/depth/PART4.md), [closing review](reviews/squares-depth/REVIEW-PART4.md) |
~~~
