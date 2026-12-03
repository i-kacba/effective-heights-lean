# Referee report: exceptional curves and effective heights for two rank-two axes

**Verdict: correct as stated, with no clear defects.** I found one miscount, which does no harm (the
menu of §5.2 is overcounted: 24,649 matrices, not 28,561), and several points that should be stated
more explicitly (§5). I re-derived every claim checked below and recomputed every exact computation
independently. Here is what holds:

- **Eight-mark model (§1).** The model has index 2, and its range consequences are stated correctly.
- **Uniform bound (§2).** The bound \([\mathbf C(C):\mathbf C(B)]\deg B\le160\) and the relation
  bound \(80^4\) are proved. The canonical class lives on the normal cover, and the argument also
  works unchanged on a resolution.
- **The two quartics (§3).** \(J_0,J_1\) are exactly the curves found. Both are geometrically
  integral of genus 1, and the relations hold identically on their lifts. \(J_0\) meets the real
  admissible chart but contains no primitive board, because \(J_0(m,a,b)\equiv3\bmod144\); I proved
  this again and also checked it by enumeration. \(J_1\) misses the chart.
- **Intersection numbers and algorithm (§4–5).** The intersection numbers, rounding estimates,
  Riemann–Roch step, effective comparison of heights away from the support of a section, and the use
  of Viada's Theorem 6.1 are all correct. Section 5.2 is therefore a valid proof that the height bound
  is **effective in principle**: a terminating algorithm outputs an explicit constant \(B\) and an
  explicit finite list of excluded anomalous curves. **Nothing has been evaluated.** No numerical
  bound exists, and nothing classifies the anomalous curves through physical points beyond the tested
  slices.

Level after this report: **refereed** for §1, §2, §3 and the construction of §5.2. The prior inputs
it quotes (Heard, the earlier attack's exclusions, the dyadic parity law, the height floor) keep
their own levels.

Scope: `squares/exceptional/REPORT.md` (187 lines, md5 `38dfbb8b…`, unchanged during this review)
and `classify.py`. The files `PART2.md`, `geometry_orbits.py` and `plane_search.py` appeared in that
folder while I was working. I have **not** reviewed them.

## 1. Section 1: the eight-mark model

**Checked and correct.**

- **Diagonal marks.** The diagonal progressions are \(L_{-1,-1},L_{00},L_{11}\) (step \(a+b\)) and
  \(L_{-1,1},L_{00},L_{1,-1}\) (step \(a-b\)). Their normalized abscissae are \(r/(t\pm z)\), and
  their radicands are \((t\pm z)\,r\,(r-(t\pm z))(r+(t\pm z))\), as stated.
- **Valuations at the new lines.** Along \(t\pm z=0\) only the corresponding new radicand has odd
  valuation. The other diagonal radicand restricts there to \(\mp2z\,r\,(r\pm2z)(r\mp2z)\neq0\).
- **Degree.** Any square product must therefore omit both new bits, and the degree is \(2^8\).
- **Centres and wedges.** The new pencil centres are \([0:\mp1:1]\). Two pencils with distinct centres
  give a birational map \(\mathbf P^2\dashrightarrow\mathbf P^1\times\mathbf P^1\). So all 28 wedges
  are non-zero, and their characters \(\varepsilon_k\varepsilon_l\) are distinct.
- **Index.** The countable-union / Corollary 2 argument refereed in
  [`reviews/squares-index/`](../squares-index/REVIEW.md) then gives \(s_0=2\) for \(T_8\). That
  report anticipated this in its remark (d).

**Range.** Habegger's theorem gives bounded height on \(T_8^{\rm oa,[2]}\cap(E^8)^{[2]}\), i.e. for
joint Gaussian rank \(\le6\).

- **Distinct classes.** Suppose \(n_a,n_b,n_{a+b},n_{a-b}\) are distinct. Each diagonal mark is a
  rational point on its own twist with \(y\neq0\), and the rational torsion is 2-torsion. So each
  diagonal mark is non-torsion and adds exactly one to the rank. The joint rank is \(r_a+r_b+2\).
  Since Heard gives \(r_a,r_b\ge2\), the range \(\le 6\) contains exactly the sector \((2,2)\), the
  same sector as for \(T_6\). The report says this correctly.
- **Coinciding classes.** Coincidences can make a diagonal mark dependent. Sectors such as \((2,3)\)
  then enter the \(T_8\) range but not the \(T_6\) range.
- **Lifts of anomalous curves.** A six-mark anomalous curve lies in a coset of dimension \(\le4\).
  Its lift lies in a coset of dimension \(\le6\) in \(E^8\), and \(1\ge\max\{1,2+6-8+1\}\), so the
  lift is still anomalous. The report's statement "cannot remove old exceptional curves; new ones can
  appear" is right.

## 2. Section 2: degree and coefficient bounds for anomalous curves

**Branch locus and canonical class.** The radicands (as degree-0 rational functions) have odd
valuation exactly along the nine \(L_{ij}\), along \(z=0\) (all rows) and along \(t=0\) (all
columns). There are 11 lines and no others. In characteristic 0 the inertia at a prime divisor is
cyclic inside \((\mathbf Z/2)^6\), so it has order 2 along each of the 11 lines and order 1 elsewhere.
Hence \(\pi^*\ell=2R_\ell\), and Riemann–Hurwitz in codimension one gives the **linear equivalence of
Weil divisors**
\[
2K_{W_6}\sim\pi^*(2K_{\mathbf P^2}+\textstyle\sum\ell)=\pi^*(5H),\qquad 2K_{W_8}\sim\pi^*(7H).
\]
The report's formula is therefore a statement on the **normalisation** \(W_N\). There \(K_W\) is
\(\mathbf Q\)-Cartier of index \(\le2\). The report does not analyse the singularities of \(W\) over the
multiple points of the arrangement, and they need not be canonical:

- 6 quadruple points: the pencil centres, where three \(L_{ij}\) meet \(z=0\) or \(t=0\);
- 2 triple points: \([0:\mp1:1]\);
- the double points.

For example, the row-\(i\) radicand alone is branched along four lines concurrent at \([-i:1:0]\).

**The argument survives on both models.**

- **On \(W\).** The 2-form \(\omega=\varphi^*(dz_1\wedge dz_2)\) is regular at every codimension-one
  point of \(W\): the map to \(E^6\) is defined there by properness, and that point of \(W\) is
  smooth. So \(\operatorname{div}\omega\) is an effective Weil divisor in \(|K_W|\). Intersecting a
  Weil divisor with the Cartier class \(\pi^*H\) is well defined.
- **On a resolution \(f:X\to W\).** \(X\to E^6\) is a morphism, since rational maps from smooth
  varieties to abelian varieties extend. So \(\omega\in H^0(X,K_X)\); in particular
  \(p_g(X)\ge15\). The divisor \(\operatorname{div}_X\omega\) contains the strict transform of \(C\).
  Also \(K_X\cdot f^*\pi^*H=K_W\cdot\pi^*H\), because exceptional curves are \(f^*\pi^*H\)-trivial.

**Vanishing.**

- On the étale chart, two 1-forms that annihilate the same tangent line are proportional. So \(\omega\)
  vanishes at every point of \(C\), and \(\operatorname{div}\omega\ge C\).
- \(\omega\neq0\) by the refereed index argument.
- Hence \(C\cdot\pi^*H=[\mathbf C(C):\mathbf C(B)]\deg B\le K_W\cdot\pi^*H=\tfrac52\cdot64=160\). For
  \(N=8\) the bound is \(\tfrac72\cdot256=896\).

**What the vanishing bounds.** It bounds the \(\pi^*H\)-degree of \(C\) itself, not only of a
divisor containing it. Through the pencils, every coordinate map has \(\deg f_k\le80\), so the degree
of \(C\) for the product polarisation is \(M\cdot C=\sum_k\deg f_k\le480\). The report uses this
implicitly; it would help to say it.

**Components of \(\operatorname{div}\omega\).**

- For a **fixed** pair \((\varphi_1,\varphi_2)\), \(\operatorname{div}\omega\) has total
  \(\pi^*H\)-degree 160, so it has at most 160 components. Each one must be tested.
- The components over the 11 lines are boundary curves and anomalous.
- The closure \(T_6\subset E^6\) (as opposed to \(W_6\)) also contains anomalous curves over the six
  pencil centres. There a single row or column mark varies and the others are frozen at \(O\) or at
  2-torsion. They do not meet the chart, so they are irrelevant to physical points. The report's
  boundary list ("includes …") does not claim to be complete.
- The pair \(\varphi\) is not known in advance. That is why the coefficient bound is needed.

**Coefficient bound.** The Hermitian form \(\langle u_i,u_j\rangle=u_iu_j^\dagger\in\mathbf Z[i]\) on
\(\operatorname{Hom}(J(C^\nu),E)\) has diagonal \(\deg f_i\), because \(f_{i*}f_i^*=[\deg f_i]\). It is
positive definite on \(\operatorname{Hom}\otimes_{\mathbf Z[i]}\mathbf C\) by Rosati positivity.

- A Gaussian relation \(\sum a_ku_k=0\) is exactly constancy of \(\sum a_kf_k\) on \(C\).
- Cramer's rule with the Gram matrix \(G_{II}\) of an independent sublist of size \(r_C\) gives
  \(6-r_C\ge2\) independent relations \(\det G_{II}\,u_j=\sum_i(\text{mixed minor})\,u_i\).
- By Cauchy–Schwarz for Gram determinants, \(|\text{mixed minor}|\le(\det G_{II}\det G_{I'I'})^{1/2}\).
  By Hadamard, both determinants are at most \(80^{r_C}\).
- So the bound \(80^4\) holds, and \(448^6\) for \(N=8\).

The block (pruning) rule is also correct: relations split by \(\mathbf C(B)\)-square class, and a
3-coordinate block carrying two relations would yield a 2-coordinate relation.

**Implementation caveat (optional remark).** The general menu is described correctly: factor, then
test each component of the lift. But two shortcuts of `classify.py` do not extend to it:

- **Rational sign norm.** It relies on Gaussian conjugation being a sign change, which fails for
  non-unit coefficients such as \(1+i\). Take the norm from \(\mathbf Q(i)(r,t)\) or factor over
  \(\mathbf Q(i)\).
- **Independent sign choices.** It relies on the two supports being disjoint. For overlapping
  supports, test the two relations on the same component of the lift.

## 3. Section 3: the exact computations

**Reproduction.** I re-ran `classify.py` on all five scopes:

| Scope | Size | Result |
|---|---|---|
| `zero` | 16 phase pairs | as reported |
| `units` | 16 phase pairs | as reported |
| `real` | 2 pairs | as reported |
| `small` | 49 pairs | only \(J_0\), for the all-ones pair |
| `mixed-units` | 144 pairs | no curve |

The outputs are `author_*.out`.

**Independent recomputation** (`check_curves.py`, Sage/Singular, no code shared with the author):

- **Quartics from collinearity.** The criterion \((s_2+1)^2=4s_1s_3\) is applied to the abscissae,
  and the phase \(i\) negates an abscissa. Among the 16 unit phase pairs, only \((1,1,1)/(1,1,1)\)
  and \((i,1,i)/(i,1,i)\) have a common curve, and these curves are exactly \(J_0\) and \(J_1\). For
  each of them, the row condition alone and the column condition alone are the **same** quartic,
  because \(J_\nu\) is symmetric under \(t\leftrightarrow z\). So a single condition forces both
  relations.
- **Critical norms.** I computed them as products of conjugates (equivalently iterated resultants)
  in a block-ordered Singular ring, and repeated the tangent test exactly, with the norm reduced
  modulo the factor. All 16 unit pairs give 10 boundary lines plus one rejected factor of degree 36,
  38 or 40, identical to the author's. Fibre curves appear only for \(J_0\) and \(J_1\). The pairs
  \((1,4,5)/(2,3,5)\) and \((1,1,1)/(1,1,1)\) agree too.
- **Numerical tangent test.** Using ordinates with all signs, at three complex points of each curve
  with 200-bit precision: on \(J_0\) and \(J_1\) some sign choice kills both relation forms to
  \(<4\cdot10^{-58}\). On the rejected degree-36 factor the minimum is about \(10^{11}\) or more.
- **Identities on the lifts.** With \(u^2=3r\) (rows) and \((tU)^2=3rt\) (columns) on \(J_0\), and
  \(u^2=-r\), \((tU)^2=-rt\) on \(J_1\), I verified by ideal membership that each \(Y_k=uX_k+v\),
  \(v=-(s_2+1)/2u\), lies on \(E\). Three points cut out by one line sum to \(O\), so
  \(P_{-}+P_0+P_+=O\) holds identically on the chosen lift for rows and for columns. For \(J_1\) the
  same holds with \([i]\) on the endpoints.
- **Integrality.** The singular locus of each projective quartic is exactly \(\{[0:\pm1:1]\}\). Both
  points are ordinary nodes, with tangent cones \(-12R^2-4S^2\) and \(4S^2-4R^2\). Both quartics are
  irreducible over \(\mathbf Q(i,\sqrt3)\). The report's Bézout argument is correct.
- **Genus and degree of the lift.** Each normalisation has genus \(3-2=1\).
  - \(r\) has odd valuation on the 4 node branches and at the 4 points at infinity.
  - \(t\) has odd valuation at the 4 simple points over \(t=0\), where \(F(r,0)\) is squarefree, and
    at infinity.
  - So \(\mathbf C(J_\nu)(\sqrt r,\sqrt{r/t})\) has degree 4, as claimed. By Riemann–Hurwitz (12
    branch points, inertia 2) it has genus 13. This last value is mine; the report does not state it.
- **Real admissible point.** At \(t=3\), \(J_0\) has the root \(r=4.58422\ldots\). The nine cells
  \(r-4,\dots,r+4\) are positive and distinct, and the slopes satisfy \(u^2=3r>0\) and \(3r/t>0\).
  So \(J_0\) does meet the admissible chart.

**Exclusion.**

- **\(J_0\) by congruence.** On a primitive board all roots are odd, so \(m\equiv1\bmod8\) and
  \(8\mid a,b\). A 3-term progression of squares mod 3 has step \(\equiv0\), so \(3\mid a,b\) and
  \(3\nmid m\). Hence \(J_0\equiv3m^4\equiv3\) modulo 16 and modulo 9, i.e. \(J_0\equiv3\bmod144\). I
  also enumerated all residue triples mod 144 in which the nine cells are squares mod 16 and mod 9
  and \((m,a,b)\) is not all even and not all divisible by 3. There are 216 such triples, and every
  one gives 3. So **no primitive board has \((m:a:b)\) on \(J_0\)**, independently of signs and
  relations.
- **\(J_0\) by dyadic parity.** The prior lemma says \(2^{s-1}\mid c_-+c_0+c_+\) at \(p=2\), with
  \(s=v_2(S)\ge3\). Three odd coefficients then give a contradiction, and the parity does not depend
  on the signs. This is consistent, but it is **prior** level and I did not re-check it.
- **\(J_1\).** \(J_1=r^2\bigl(5r^2-2(t^2+z^2)\bigr)+(t^2-z^2)^2>0\) for \(r>t+z>0\).
- **Mixed phases.** The complex-conjugation argument for mixed unit phases is correct. It gives
  \(2c_kP_k=O\) for the singleton group, which is impossible for a non-torsion mark.

## 4. Sections 4–5: specialisation and the finite algorithm

**§4, axis specialisation.** Take a rank-2 lattice with covolume \(d\ge\frac{\sqrt3}{2}\lambda_1^2\).
The primitive relation is the vector of \(2\times2\) minors divided by their gcd, and each minor is
\(\le|v_j||v_k|/d\). With the prior inputs \(\widehat h(v_i)<H_0/8\) and minimum \(\ge\log K_n/8\),
this gives \(\|c\|_\infty<\frac{2}{\sqrt3}H_0/\log K_n\). The general \((\gamma_rh/\mu)^{r/2}\) bound
(maximal-volume sublattice, Cramer, Hadamard, Hermite) is correct. The bullet list is prior material
and is labelled as such.

**Intersection numbers** (\(T_6\): \(32\det(\Phi\Phi^*)\), \(80\|\Phi\|_F^2\), \(480\)).

- **Derivation.** It is correct on any smooth projective model \(X\to E^6\):
  - the deck group preserves integrals, so wedges with different characters are \(L^2\)-orthogonal;
  - \(\int|\omega_k\wedge\omega_l|^2=\deg\operatorname{pr}_{kl}=2^{N-2}\), because two pencils give a
    birational plane map and two signs are fixed;
  - Cauchy–Binet gives the rest.
- **First recomputation from the geometry.** \(\operatorname{pr}_{R_0}^*(O)\cdot\operatorname{pr}_{C_0}^*(O)\):
  - both marks are at \(O\) only over \([1:0:0]\), the transverse double point of \(z=0\) and \(t=0\);
  - there the cover is locally 16 copies of the \((\sqrt z,\sqrt t)\) cover, with \(\tau_{R_0}\sim\sqrt z\)
    and \(\tau_{C_0}\sim\sqrt t\) as local coordinates;
  - so the intersection number is \(16\cdot1=16=d_6\).
- **Second recomputation, off-diagonal.** Take \(\Phi=\begin{pmatrix}1&1&0&0&0&0\\0&0&1&0&0&0\end{pmatrix}\)
  in the coordinates \((R_{-1},R_0,R_1,C_{-1},C_0,C_1)\).
  - \(P_{R_1}=Q_2\) fixes the line \(r+t=c\) and one sign. On that line
    \(X_{R_{-1}}=2X_{R_0}-c\).
  - The equation \(x(Q_1-P')=2x(P')-c\) has 4 solutions \(P'\). Its poles are double at \(P'=Q_1\) and
    at \(O\). PARI (`check_degree.gp`) finds 4 genuine roots and 2 spurious ones.
  - With the 8 free column signs, \(\deg(\Phi\circ g)=32\) and \(L_\Phi^2=64=32\det(\Phi\Phi^*)\).
    This confirms the formula, including the vanishing cross term \(\langle u_{R_{-1}},u_{R_0}\rangle\).

**Rounding and the menus.** The task paraphrase merges two menus that the report keeps apart.

- **The real \((2,2)\) menu (\(\ell=1\)).**
  - Each row is scaled to length 4 and rounded, with \(\|e\|^2\le3/4\) per axis.
  - \(\widehat h(\Phi_jP)=q(e\cdot P)\le\|e\|^2\sum q(P_k)\), so \(h_{L_\Phi}\le\frac34h_M\).
  - With \(u,v\ge10\): \(D^2=32((u-5)(v-5)-25)+480\ge480\), and \(D\cdot L=16(u(v-5)+v(u-5))>0\).
  - **The count.** 338 is the number of integer vectors in \([-4,4]^3\) with \(\|w\|^2\in[10,23]\).
    The true set of roundings of the radius-4 sphere has **314** rows, 157 up to sign
    (`menu_count.py`). The 24 vectors of type \((3,1,0)\) cannot occur. So the menu has at most
    \(157^2=24{,}649\) matrices. The stated \(28{,}561\) is a valid upper bound, because positivity
    holds on the whole window, but it is not exact. On the true menu, \(\min D^2=832\) and
    \(\min D\cdot L=2112\).
- **The Gaussian menu (\(\ell=7\)).**
  - Rows: \(16U\), rounded in real and imaginary parts.
  - Error bounds: \(\|E\|_F^2\le12\cdot\frac12=6\), so \(h_{L_\Phi}\le6h_M\) by Hermitian
    Cauchy–Schwarz (\([i]\) is an isometry of \(\widehat h\)).
  - Singular values lie in \([16-\sqrt6,16+\sqrt6]\subset[13,19]\) by Weyl.
  - Positivity: \(32s_1s_2-1120(s_1+s_2)+23520>0\) and \(32s_1s_2-560(s_1+s_2)>0\) on
    \([169,361]^2\); the bilinear minima are at the corners.
  - The \(T_8\) constants check the same way.
  - This menu is finite but enormous: up to \(33^{24}\approx3\cdot10^{36}\) entry choices before the
    spectral filter. It is a theoretical device, which the report says.

**Riemann–Roch.** It is applied on a smooth projective resolution, so the singular normal model
causes no problem, and non-minimality plays no role.

- \(h^2(kD)=h^0(K-kD)=0\) once \((K-kD)\cdot L_\Phi<0\): \(L_\Phi\) is nef (a pullback of an ample
  class), and an effective divisor has non-negative degree on a nef class.
- \(\chi(kD)=\frac{k^2}{2}D^2+O(k)\), so \(h^0(kD)>0\) for large \(k\).
- **Simplification (optional).** \(D\) is pulled back from \(E^6\). Zariski's main theorem gives
  \(H^0(X,f^*D)=H^0(T_6^\nu,D)\), so the search can run on the normalisation of \(T_6\). The
  resolution is needed only for the existence argument.
- The first \(k\) is not bounded a priori, but the search terminates.

**Computable constant away from the support.** This is the standard Segre–Veronese argument and it
is correct.

- Write the monomials times \(s\) as bihomogeneous polynomials. This is possible in large bidegrees
  by Serre vanishing on \(\mathbf P^a\times(\mathbf P^2)^2\), or by direct linear algebra.
- Away from \(\{s=0\}\) the two coordinate vectors are proportional, and the \(d\,h_A\) terms cancel
  exactly.
- \(\Delta_\Phi=c_\Phi/3k+(\ell N+2)C_E'/3\) follows from Viada's Proposition 2.1,
  \(|h_2-\widehat h_{O(1)}|\le NC(E)\), with \(h_2-h_{\sup}\le\frac12\log3\).
- For \(E:y^2=x^3-x\) her hypotheses hold (\(A=-1,B=0\)), and
  \(C(E)=\frac{\log64+3\log1728}{4}+4\approx10.63\).
- Then \(h_M\le4\Delta_\Phi\) (\((2,2)\) menu) and \(h_M\le\Delta_\Phi\) (Gaussian menu) follow as
  stated.

**Support curves and Viada.** I checked the statements against arXiv 1609.04615.

- **Definition 1.1.** The rank of a point is the minimal dimension of a torsion variety containing
  it. This equals the Gaussian rank here, and CM is allowed (\(K=\operatorname{Frac}\operatorname{End}E\)).
- **Theorem 6.1.** For \(C\) transverse in \(E^N\), points of rank \(r\le N-1\) have explicitly
  bounded \(\widehat h\). Its proof applies Proposition 5.1 with \(m=r\) and \(s=1\). The decay
  exponent \(1-N/r<0\) is exactly the condition \(N>ms\), which holds for \(N=5\), \(r\le4\).
- **Transversality of the projection.** Choose \(N-1\) coordinate forms with independent restrictions
  to \(C\). This is possible whenever the restriction rank is \(\ge N-1\), i.e. whenever \(C\) is not
  anomalous at index 2. The projection \(C'\subset E^{N-1}\) then lies in no proper translate, so it
  is transverse. The projected point has rank \(\le4\).
- **Normalisation.** Viada's \(\widehat h\) is the \(O(1)=3(O)\) height, so the division by 3 is
  right.
- **Height of the board.** From two row abscissae,
  \([m:a:b]=[jx_i-ix_j:x_j-x_i:j-i]\) gives \(2\log e\le h(x_i)+h(x_j)+\log2\). With the prior
  \(h(x)\le2\widehat h+\frac12\log2\), this gives \(\log e\le\widehat h_i+\widehat h_j+\log2\).
- The formula for \(B\) is correct.

**What is proved, what is a plan, what remains to compute.**

- **Proved, refereed here.** For the \((2,2)\) sector, and for every joint Gaussian rank \(\le4\), a
  terminating algorithm outputs an explicit \(B\) and an explicit finite set of anomalous curves
  (the anomalous components of the section supports) with this property: every point of rank
  \(\le4\) off those curves has \(\log e\le B\), in the physical case. This is an **effective
  version of Habegger's theorem for \(T_6\)**, with an exceptional set that the algorithm computes
  itself.
- **Not done.**
  - None of the \(\le24{,}649\) sections, their supports, the constants \(c_\Phi\), or the Chow data
    of the projected curves has been computed.
  - Even when evaluated, Theorem 6.1 at \(N=5\), \(r=4\) carries \((\deg C')^4\) and
    \((\deg C')^5\) with very large \(c_1,c_2\). The output will lie far above the search scale
    \(15\log10\approx34.5\). The report's §5.3 says as much.
  - Excluding the anomalous curves that the algorithm finds through physical points remains open,
    beyond \(J_0\), \(J_1\) and the boundary.

## 5. Findings

**(a) Clear defects.** None.

**(b) Fixable gaps.** None that affect a stated result. The closest is the menu count:

1. **§5.2 menu count.** "338 eligible rows" counts the norm window \([10,23]\), not the actual
   roundings. Repair: write "at most 338 rows (314 actual roundings), so at most 28,561 (24,649)
   matrices". The positivity estimates hold on the whole window, so nothing downstream changes.

**(c) Weak concerns.**

1. **§2 model.** State on which model \(K_W\) lives: the normal cover, with \(2K_W\sim5\pi^*H\). Add
   one sentence saying that the bound is the same on a resolution, where \(\omega\) is a holomorphic
   2-form. A reader asked exactly this question.
2. **§2 degree of \(C\).** Say explicitly that \(\deg f_k\le80\) also bounds the degree of \(C\) in
   \(E^6\) (\(M\cdot C\le480\)). Then "bounded degree" clearly applies to the curve, not only to a
   divisor containing it.
3. **§3 exclusion of \(J_0\).** Lead with the elementary congruence \(J_0\equiv3\bmod144\), which is
   proved again here in two lines. The dyadic-parity alternative rests on a prior lemma that has not
   been re-checked here.
4. **§5.2 practicality.** The Gaussian menu (\(\sim10^{36}\)) and the coefficient menu \(80^4\) of §2
   are existence devices only. The report says this; the README should not suggest otherwise.

**(d) Optional remarks.**

1. **Genus.** Both quartics have geometric genus 1, and the zero-sum lifts have genus 13.
2. **Missing boundary curves.** The closure \(T_6\) also contains anomalous curves over the six
   pencil centres, where a single coordinate varies. They are not physical. List them if the
   boundary is ever claimed complete.
3. **Generalising `classify.py`.** For non-unit Gaussian coefficients or overlapping supports, use the
   full \(\mathbf Q(i)\)-norm and a joint sign choice (§2 above).
4. **Wording.** "The separate zero-fibre script" is the `--scope zero` mode of `classify.py`.

## 6. Verdict per claim and safe statements

| Claim | Verdict |
|---|---|
| 1. Eight-mark model, index 2, range | Correct |
| 2. \([C:B]\deg B\le160\) (896), relations \(\le80^4\) (\(448^6\)) | Correct; argument valid on the normal cover and on a resolution |
| 3. Quartics \(J_0,J_1\); no primitive board on them | Correct; reproduced, and recomputed independently |
| 4. Axis specialisation bound | Correct, given the prior inputs |
| 5. Intersection numbers, menus, Riemann–Roch, comparison, Viada | Correct as a construction proving effectivity; menu count overstated (harmless); nothing evaluated |

**Safe statements.**

> **(S1)** Let \(T_8\subset E^8\) be the closure of the six axis marks together with the two diagonal
> marks of abscissae \(r/(t\pm z)\). Then \(T_8\) is a geometrically irreducible surface of degree 256
> over the plane, and \(s_0(T_8)=2\). Habegger's theorem gives bounded height on \(T_8^{\rm oa,[2]}\)
> for joint Gaussian rank \(\le6\). When the four step classes are distinct, the joint rank is
> \(r_a+r_b+2\), so the range is again the sector \((2,2)\). Lifts of anomalous curves of \(T_6\)
> remain anomalous.

> **(S2)** Let \(W_6\) be the normalisation of \(\mathbf P^2\) in \(\mathbf C(T_6)\). Then
> \(2K_{W_6}\sim5\pi^*H\). Every curve \(C\) of \(T_6\) that meets the chart \(tz\prod L_{ij}\neq0\)
> and lies in a coset of codimension \(\ge2\) satisfies all of the following:
> - \([\mathbf C(C):\mathbf C(B)]\deg B\le160\), where \(B=\pi(C)\);
> - every coordinate map \(C^\nu\to E\) has degree \(\le80\);
> - \(C\) satisfies two independent Gaussian relations \(\sum a_kf_k=\text{const}\) with
>   \(|a_k|\le80^4\).
>
> For \(T_8\) the corresponding bounds are 896, 448 and \(448^6\).

> **(S3)** Consider relations with Gaussian-unit coefficients on the row triple and on the column
> triple. Up to signs and units, the plane images of the anomalous curves of this kind on the chart
> are exactly \(J_0=3r^4-6r^2(t^2+z^2)-(t^2-z^2)^2\) (phases \(1,1,1\)) and
> \(J_1=5r^4-2r^2(t^2+z^2)+(t^2-z^2)^2\) (phases \(i,1,i\)). The searched slices with coefficients
> in \(\{1,2\}\), and with mixed supports and unit phases, add nothing. Both quartics are
> geometrically integral of genus 1, and the relations hold identically on their zero-sum lifts.
> \(J_0\) meets the positive non-degenerate real chart, but \(J_0(m,a,b)\equiv3\bmod144\) on every
> primitive board, so no primitive magic square of squares lies on it. \(J_1>0\) on the chart.
> **This is not a classification of all anomalous curves.**

> **(S4)** For joint Gaussian rank \(\le4\), and in particular for two rank-two axes, there is a
> terminating algorithm that outputs an explicit constant \(B\) and an explicit finite set
> \(\mathcal Z\) of anomalous curves with this property: every primitive board whose six-mark point
> lies outside \(\mathcal Z\) has \(\log e\le B\). The algorithm uses finitely many sections of
> \(3k(L_\Phi-\ell M)\) on a resolution of \(T_6\) and Viada's Theorem 6.1 for transverse curves in
> \(E^5\). **No value of \(B\) has been computed, and the points of \(\mathcal Z\) are not
> classified.**

**Suggested README wording** for the row "both axes of rank two": "Effective in principle (refereed):
an algorithm outputs an explicit bound off an explicit finite set of anomalous curves. Unevaluated.
Anomalous curves through physical points: \(J_0\) (no primitive board) and \(J_1\) (not physical)
are found; classification open."

## Reproduction

Run these from this folder. Each command is single-process and niced. The Sage script needs a
passagemath Python with `sage.all__sagemath_singular` and finishes in a few minutes under a 3 GB
cap. The other commands take seconds.

```sh
nice -n 19 python3 check_curves.py > check_curves.out          # Sage/passagemath Python
nice -n 19 gp -q check_degree.gp > check_degree.out
nice -n 19 python3 -I menu_count.py > menu_count.out
for s in zero units real small mixed-units; do                  # Python with python-flint
  nice -n 19 python3 -I ../../squares/exceptional/classify.py --scope $s > author_$s.out; done
```

| File | Content |
|---|---|
| `check_curves.py` / `.out` | Quartics from collinearity, nodes, irreducibility over \(\mathbf Q(i,\sqrt3)\), lift identities, real point, \(J_0\bmod144\), independent critical norms and tangent tests, numerical tangent test |
| `check_degree.gp` / `.out` | Direct fibre count: \(L_\Phi^2=64\) for a non-diagonal \(\Phi\) |
| `menu_count.py` / `.out` | Exact count of the rounding menu (314 rows; 24,649 matrices) and positivity on it |
| `author_*.out` | Re-runs of the author's `classify.py` |
