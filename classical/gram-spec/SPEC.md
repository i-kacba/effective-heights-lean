# Gram specification for the nine cube-grid marks

[GramSpec.lean](GramSpec.lean) is the common numerical interface. The arithmetic statements below are named hypotheses in Lean. Consequences proved from them have a separate axiom audit.

## 1. Grid, marks, and places

Use additive coordinates \(M_{ij}=P_i-Q_j=c_{ij}^3\), \(0\le i,j<3\), with rational \(c_{ij}\). For the bundle assume \(D\ne0\), all \(c_{ij}\ne0\), and distinct \(P_i\) and distinct \(Q_j\). This includes a nondegenerate positive rational grid with nine distinct cells. Signed roots are allowed. Clearing denominators by a common scaling of the roots induces an isomorphism of the marked curves.

Put \(s_m=e_m(P)-e_m(Q)\), where \(e_m\) is the elementary symmetric polynomial, and set \(D=s_2^2-4s_1s_3\). For a cell \(i,j\), the four arms are the two other entries in its row and the two other entries in its column. Let \(u_{ij}\) be the product of those four roots, and let \(B_{ij}\) and \(C_{ij}\) be the products of the cube values on the row and column arms. Put
\[
 L_{ij}=B_{ij}+C_{ij}-s_1 M_{ij},\qquad
 Z_{ij}=(4u_{ij},4L_{ij})\in E_D(\mathbb Q),\qquad E_D:y^2=x^3+16D.
\]
Write \(D=d s^6\) with \(d\) a signed sixth-power-free integer and \(s>0\) rational. The model \(y^2=x^3+16d\) is reached by dividing the coordinates by \(s^2,s^3\). Normalize \(\widehat h\sim h(x)/2\) and \(\langle Z,Z\rangle=\widehat h(Z)\).

For a finite point \(Z\), write \(t(Z)=x(Z)^3/(16D)\) and \(e_v(Z)=\tfrac16\log\max(1,|t(Z)|_v)\). Use \(|p|_p=p^{-1}\) and ordinary real and complex modulus. Over a number field \(L\) weight a place \(v\) over \(w\) by \([L_v:\mathbb Q_w]/[L:\mathbb Q]\), taking \(\mathbb Q_w=\mathbb R\) at infinity. Over \(\mathbb Q\) all weights are one. Define
\[
 k_v=\min_{i,j}e_v(Z_{ij}),\qquad K=\sum_v k_v,\qquad
 X_i=\sum_v(e_v(Z_i)-k_v),\qquad
 K_{\rm fg}=\sum_{\substack{p\ge5\\ k_p/\log p>v_p(d)/6}}k_p,
\]
where a single subscript \(i\) may denote any cell. On the sixth-power-free model the strict inequality in the last sum means all nine marks lie in the formal group at \(p\). It may hold at a prime dividing \(d\). For a transversal \(T\), take the minima over its three cells to define \(k_{T,v},K_T,x_{T,v,i},X_{T,i}\), with \(x_{T,v,i}=e_v(Z_i)-k_{T,v}\) and \(X_{T,i}=\sum_v x_{T,v,i}\).

For finite points \(\widehat h(Z)=\sum_v(e_v(Z)+\Xi_v(t(Z)))\), with absolute weights as appropriate. For projective \(t=[U:W]\), let
\[
 F(U,W)=(U(U-8W)^3,\ 64W(U+W)^3),\quad
 \Psi_v(U:W)=\tfrac16\log
 \frac{\|F(U,W)\|_v}{|64|_v\|(U,W)\|_v^4},\quad
 \Xi_v=\sum_{m\ge0}4^{-m-1}\Psi_v\circ F^m .
\]
The sup norm handles iterates at the pole. Only places over \(2,3,\infty\) contribute to \(\Xi=\sum_v\Xi_v\). At 2, the correction divided by \(\log2\) is \((2-\max(0,v_2(t)))^+/6\). At 3 it is \(-\min(v_3(t+1),3/2)/6\) times \(\log3\) for unit \(t\), and zero otherwise. Use \(v_p(p)=1\) even in the CM extension. For clipped exceptional depth records, keep \(\min(2,\max(0,v_2(t)))\) at 2, and the unit flag and \(\min(v_3(t+1),3/2)\) for units at 3. At \(O\) use \(\widehat h(O)=0\) directly. [Prior Gram referee via the digest](../../reviews/prior-cubes-vectors/DIGEST.md) · [Same-axis referee, §2](../../reviews/sameaxis/REVIEW.md#2-exceptional-places-and-constant-verification)

## 2. All entries of the matrix

Let \(C\) be the true Gram matrix. Its diagonal is \(K+X_i+\Xi(t(Z_i))\). Each pair off a common axis lies on exactly one transversal. The nine diagonals, 18 transversal pairs, and 18 same-axis pairs give all 45 entries of the symmetric matrix.

### Transversal pair

In transversal order write the nonzero complementary root products as \((a,b,c)\), with \(c\) opposite the pair under consideration. On the main diagonal the products are \(c_{12}c_{21},c_{02}c_{20},c_{01}c_{10}\). Clear denominators and divide by the common gcd so that the triple is primitive over \(\mathbb Z\). Compute its discriminant
\[
 D_T=(a^3-b^3-c^3)^2-4b^3c^3 .
\]
Its curve is isomorphic to \(E_D\) by scaling. The cyclic marks on this model are \(Z_a=(4bc,4(a^3-b^3-c^3))\) and cyclic permutations. If \(S_c=Z_a+Z_b\), then
\[
 N_c=(a^2+ab+b^2)^2-c^3(a+b),\qquad t(S_c)=4N_c^3/(D_Tc^6).
\]
The exact twice-pairing is \(\widehat h(S_c)-\widehat h(Z_a)-\widehat h(Z_b)\), evaluated by the height formula above.

At \(p\ge5\) and positive \(x_{T,p,c}\), use type \(1\) when \(a\equiv b\bmod p\) and type \(\omega\) otherwise. Then \(a,b\) are units, \(a^3\equiv b^3\bmod p\), and type \(\omega\) requires \(p\equiv1\bmod3\). These rules include \(p\mid d\). At 2, 3 and the real place use type \(1\) for this choice of leading term. Set
\[
 T_{ab}=\sum_v\epsilon_{T,v,c}x_{T,v,c},\qquad
 \epsilon_{T,v,c}=2\text{ for type }1,\quad -1\text{ for type }\omega .
\]
A zero excess can use either label. The residual \(2C_{ab}-T_{ab}\) is bounded by the table below. The finite-place minimum on every transversal is repeated. The real minimum can differ from the middle depth.
These formulas come from the prior Gram report and its referee. [Independent phase derivation, §6](../../general/gram-formula/REPORT.md#6-the-cube-specializations)

### Same-axis pair

Write its points \(Z=(4u,4L)\), \(Z'=(4u',4L')\) and let \(A,B,T\) be the selected cube values in order and the third one on the axis. Put \(G=T(B-A)\), so \(L-L'=2G\). For \(p\ge5\), set \(V=v_p(D),\ r=v_p(u),\ r'=v_p(u'),\ m=\min(r,r')\) and \(h=(V-3r)^+/6,\ h'=(V-3r')^+/6\). In valuation units put
\[
 b_p=
 \begin{cases}
 0&h\ne h',\\
 (v_p(G)+V/2-3m-3h)^+&h=h'.
 \end{cases}
\]
If \(b_p>0\) then \(r=r'\) and \(u/u'\) reduces to a cube root of unity. Type \(1\) means its residue is 1 and type \(\omega\) covers the other two residues. Let \(B_1,B_\omega\) sum \(b_p\log p\) by type over \(p\ge5\), including \(p\mid d\). All axis bonuses at other places are zero in these sums.

Fix \(\omega^2+\omega+1=0\). For \(R_\zeta=Z-[\zeta]Z'\), put
\[
 N_\zeta=(u^2+\zeta uu'+\zeta^2u'^2)^2-(u+\zeta u')G^2,\qquad
 t_\zeta=t(R_\zeta)=4N_\zeta^3/(DG^6).
\]
At \(v=2,3,\infty\) use the unique place of \(\mathbb Q(\omega)\) over \(v\), with \(v_p(N_\omega)=\frac12v_p(\mathrm N(N_\omega))\) at the finite places. Define
\[
 A_v=\tfrac19\log
 \frac{\max(1,|t_\omega|_v)}{\max(1,|t_1|_v)},\qquad
 A_{ZZ'}=-\tfrac23 B_1+\tfrac13 B_\omega+A_2+A_3+A_\infty.
\]
The exact twice-pairing is \(A_{ZZ'}+R\), where \(R\) is \(2/3\) times the sum at \(2,3,\infty\) of the differences \(\Xi_v(t_\omega)-\Xi_v(t_1)\). At infinity take the complex correction for \(t_\omega\) and the real correction for \(t_1\). These coefficients follow from
\[
 2\langle Z,Z'\rangle
  =(\widehat h(R_\omega)+\widehat h(R_{\omega^2})-2\widehat h(R_1))/3 .
\]
Conjugate places are averaged with their absolute weights. Swapping the pair inverts the phase, preserving both phase types and the weighted contrasts. The common depth cancels. For degenerate pairs outside the leading bundle the three-height identity applies with \(\widehat h(O)=0\). A point with \(x=0\) is torsion. For a coincidence \(Z=[\zeta]Z'\), twice the pairing is \(2\widehat h(Z')\) for \(\zeta=1\) and \(-\widehat h(Z')\) otherwise. [Same-axis referee, §§1–2](../../reviews/sameaxis/REVIEW.md)

### Leading matrix and Lean data

Define \(H_{ii}=K+X_i\), \(H_{ab}=T_{ab}/2\) on transversal pairs, and \(H_{ZZ'}=A_{ZZ'}/2\) on axis pairs. The axis entries use the exact exceptional depth contrasts.

In Lean, retain all places with nonzero depth or bonus, including places with a bonus and zero mark depths. Padding with zero data is allowed. The depth and bonus fields are nonnegative real numbers that already include \(\log p\) at finite places. The axis fields use unordered pairs. Formal-place flags are exactly the predicate in \(K_{\rm fg}\). The primitive transversal size and the three real scales from §3 are **lineSize** and **lineB**. The height of an integer word \(a\) is \(a^{\mathsf T}Ca\), and the flags **nonidentity** and **nontorsion** mean that the word evaluates to a point distinct from \(O\) and a point of infinite order, respectively.

## 3. Naive height of a primitive transversal

Let \(M_T=\max(|a|,|b|,|c|)\) for the primitive triple. Put \(B_i=\max(|D_T|,4|a_j a_k|^3)\) on that triple and sort them as \(B_{\min}\le B_{\mathrm{mid}}\le B_{\max}\). The symbol \(H\) in the source's scalar normalization denotes \(M_T\), the multiplicative naive height.

At a finite prime, the minimum is repeated and \(k_{T,p}+\sum_i x_{T,p,i}\) is the maximum depth. For \(p\mid D_T\) at least two coefficients are units, so the maximal finite depth is \((v_p(D_T)-v_p(4))^+\log(p)/6\). When \(D_T\) is even it is divisible by 4, since exactly two coefficients are odd and their cubed difference is even. At infinity \(k_{T,\infty}+\sum_i x_{T,\infty,i}\) is largest plus middle minus smallest. The exact expression is
\[
 K_T+\sum_{i\in T}X_{T,i}
 =\tfrac16\log(B_{\max}B_{\mathrm{mid}}/B_{\min})
  -\mathbf 1_{2\mid D_T}\log2/3.
\]
The ratio includes the real middle-minus-minimum term \(\log(B_{\mathrm{mid}}/B_{\min})/6\) omitted in the earlier identity. The corrected inequality uses
\[
 M_T^6/2\ \le\ B_{\max}B_{\mathrm{mid}}/B_{\min}\ \le\ 5M_T^6 .
\]
Indeed \(B_{\max}\ge M_T^6/2\). If the second largest magnitude is at least \(M_T/2\), use its product with the largest. Otherwise the discriminant with the dominant cube isolated has modulus at least \(((3/4)^2-1/16)M_T^6\). For the upper bound write the magnitudes as \(A\ge B\ge C>0\). If \(4A^3C^3\le|D_T|\) the two smaller \(B_i\) agree and \(B_{\max}\le 5M_T^6\). This uses \(-3M_T^6\le D_T\le5M_T^6\), by Cauchy–Schwarz for the lower bound and separate convexity in the three cubes for the upper bound. Otherwise \(B_{\max}=4A^3B^3,\ B_{\mathrm{mid}}=4A^3C^3,\ B_{\min}\ge4B^3C^3\), so the ratio is at most \(4M_T^6\). Taking logs and allowing the finite 2-adic term proves the interval below, with the three excesses of the primitive transversal. [Corrected normalization, §6](../../general/gram-formula/REPORT.md#6-the-cube-specializations)

## 4. Safe statements and status

Each row names one field of **GramHypotheses**. The entries are assumptions when using the Lean bundle. Decimal endpoints are exact decimals. The source status concerns the arithmetic statement.

The prior reports are *The Néron–Tate Gram matrix of the three marks of a line*, *Same-axis Néron–Tate pairings on an additive cube grid*, and *Primitive denominators of cyclic Heron packets*, from the same owner's earlier attacks. The prior Gram and Packet reports each had an independent referee in that attack. The published digest identifies the relevant results and sections. [Prior report and referee digest](../../reviews/prior-cubes-vectors/DIGEST.md)

| Field | Statement and hypotheses | Source and status |
|---|---|---|
| **diagonal** | For each cell, \(\widehat h(Z_i)-(K+X_i)\in[-0.5216,0.36621]\) for \(D>0\), and \([-0.50571,0.36621]\) for \(D<0\). | Prior Gram report, Theorem A and Corollary C, corrected by its referee in “Safe inequalities”. Prior, refereed there. Rechecked here for the common weaker interval in the [same-axis referee, §3](../../reviews/sameaxis/REVIEW.md#3-forty-five-entries-compatibility-and-consequences). |
| **transversalError** | For an opposite pair \(a,b\) on a primitive nonzero transversal, \(2C_{ab}-T_{ab}\in[-4.504,2.825]\). This is the all-place leading choice in §2. | Prior Gram report, Theorem B and Corollary C, corrected by its referee in “Safe inequalities”. Prior, refereed there and rechecked for this use in the same-axis referee, §3. |
| **axisError** | For a distinct pair on one axis with \(uu'G\ne0\), \(-0.695<2C_{ZZ'}-A_{ZZ'}<0.592\). | Prior Same-axis pairings, equations (1)–(3), with outward rounding checked in the [same-axis referee, §2](../../reviews/sameaxis/REVIEW.md#2-exceptional-places-and-constant-verification). Refereed here. |
| **lineBRatioBounds** | On a primitive nonzero transversal, \(M_T^6/2\le B_{\max}B_{\mathrm{mid}}/B_{\min}\le5M_T^6\). | Corrected proof independently checked here and reproduced in §3. [Gram formula, §6](../../general/gram-formula/REPORT.md#6-the-cube-specializations) |
| **naiveHeightBounds** | For each such transversal, \(\log M_T-\log8/6\le K_T+\sum_{i\in T}X_{T,i}\le\log M_T+\log5/6\). | Prior Gram report, Corollary C and its referee's interval. Prior, refereed there for the interval. Use the corrected proof of [Gram formula, §6](../../general/gram-formula/REPORT.md#6-the-cube-specializations), checked in §3 above, for the scalar normalization. |
| **formalFloor** | For every integer word \(Q=\sum_i a_iZ_i\) with \(Q\ne O\), \(\widehat h(Q)\ge K_{\rm fg}-0.354\) if \(D>0\) and \(\widehat h(Q)\ge K_{\rm fg}-\log2/3\) if \(D<0\). | Prior Gram report, Corollary D as sharpened by its referee, §4 and “Safe inequalities”. Prior, refereed there. The subgroup argument applies to all nine marks by the definition of \(K_{\rm fg}\). The [rank-two referee's Theorem 5 discussion](../../reviews/gramrank2/REVIEW.md) checks the nonidentity convention and the rational floor here. |
| **uniformFloor** | \(\widehat h(Q)>0.074=37/500\) for a nontorsion rational point \(Q\) on any rational \(y^2=x^3+k\) with \(k\ne0\). Lean instantiates this on integer words in the marks. | Prior Packet report, §3, and its referee. Prior, refereed there. See the [prior digest](../../reviews/prior-cubes-vectors/DIGEST.md) under “exact floor”. |
| **leadingSpectralFloor** | For \(x\in\mathbb R^9\), \(x^{\mathsf T}Hx\ge-10.932\sum_i x_i^2\), equivalently \(\lambda_{\min}(H)\ge-10.932\). Use \(H\) from §2. | [Same-axis referee, §3](../../reviews/sameaxis/REVIEW.md#3-forty-five-entries-compatibility-and-consequences). Refereed here. |

The spectral bound follows from \(C\succeq0\) and \(\|C-H\|_2<10.932\). Each row has one diagonal, four transversal entries and four axis entries. The absolute row sum is less than \(0.522+4(4.51/2)+4(0.695/2)\). Thus \(\lambda_{\min}(H)>10.932\) implies positive definiteness of \(C\), in particular when \(H=KI_9\) and \(K>10.932\).

The Lean consequences give \(|C_{ab}|\le X_c+2.252\) on a transversal and \(C_{ab}\in[-2.252,1.4125]\) if the opposite excess is zero. They also give \(\widehat h(Z_i)\le\log M_T+\log5/6+0.36621\) for a mark on \(T\). With \(K\ge6\) and \(X_i\le K/20\) for all nine cells, every transversal has diagonal at least \(K-0.5216\) and each off-diagonal at most \(K/20+2.252\) in modulus. The Lean proof gives strict positivity of the ternary Gram form, whose canonical-height interpretation implies independence modulo torsion. Run from the repository root.

~~~sh
nice -n 19 ~/.elan/bin/lake env lean classical/gram-spec/GramSpec.lean
~~~

## 5. Alignment with current consumers

- **Wildcard §§3.2–3.3.** Its cone uses realizable local patterns and root-phase averaging. The overlap floor adds \(\max(0,2g_1+2g_2-W)\) for a nonidentity difference of two preferred sums. The integral budgets \(B_1\le\log|a-b|\) and \(B_\omega\le\log(a^2+ab+b^2)\) require distinct reduced arm products. The trace criterion also uses the vector-space Gram interpretation. [Wildcard](../../exotic/wildcard/REPORT.md#3-gram-tests-with-and-without-local-combination-floors)
- **Gram cone §§1–3 and all-place estimate §§1–4.** The word floors use chosen local phases, weight \(1/2\) at a selected split place, and identity branches. The simultaneous exclusions add torsion-coset constraints. The \(600{,}000\) conditional estimate also uses the real depth defect \(\log(2+\sqrt 8)/6\), all-place preferred-sum depth, independent pairs of such sums, and determinant and elliptic-logarithm estimates. These extend the bundle's common rational floor. [Gram cone](../gram-cone/REPORT.md) · [All-place estimate](../gram-cone/rank-two-gap.md) · [Rank-two referee](../../reviews/gramrank2/REVIEW.md)
- **Programme B §2 and numerical sector check.** The Lang-type term \((\log|d|)/36-0.265\) in the report is a separate input from Voutier–Yabuta and conversion of the twist coefficient. The script uses the weaker \(-0.27\) subtraction, packet scale and real residual budgets, and a common-pole sum computed from the denominator gcd that can include 2 and 3. Use a separate comparison for that sum, since the bundle's \(K_{\rm fg}\) starts at 5. The report's \(\log3/3\) upper diagonal correction follows from the earlier exact correction bounds. The abstract packet upper bound uses \(0.36621\), still giving the weaker \(\log M_T+0.635\) bound used in the argument. [Programme B](../../barrier/programme-b/REPORT.md#2-source-audit-for-the-heights) · [Sector check](../../barrier/programme-b/check.py#L97)
