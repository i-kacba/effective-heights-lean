# Referee report: `squares/exceptional/PART5.md`

**Verdict: no clear defects.** Every number in PART5 that can be recomputed, I recomputed. Almost all of
them I recomputed by a method different from the author's, and all agree. The three enumerations that
carry proofs (the line census, the conic census and the quartic sign screen) were re-implemented directly
from the definitions, with no shared screening code, and agree exactly. Four points need wording; none
of them is mathematical:

1. **Eight marks.** The count "at most 66 exceptional directions" for eight marks rests on a wedge
   independence that the cited review proves only for six marks. The extension is true, and I checked it
   (§3). PART5 should say so in one sentence.
2. **Citation.** The zero-cell genera 5 and 17 are in Auel–Singer, Proposition 3.6, not Propositions 3.1
   and 3.3 (§2).
3. **Cubic label.** The paragraph labelled "Proved here, next degree" proves the smooth-cubic case only. The
   singular genus-0 cubics are left open in its own last sentence.
4. **The 168,960 / 946,176 bound.** It is a theorem for every word direction except at most 66. Those
   directions, and their fibre bounds, have not been computed. The README must carry both caveats.

| Claim (task order) | Verdict | Evidence level |
|---|---|---|
| 1. \(J_0\), \(J_1\) each lift to 32 curves of genus 9 | **Correct.** Recomputed independently on a smooth model: exact divisors give \(b=4\); the mod-\(p\) Kummer rank is 3 at two primes, with the transfer to characteristic 0 justified. The plane model of profile \(111\) gives the same result again. | Author: exact computation. Here: independent exact divisors plus a modular rank with a written transfer argument. |
| 2. No root curve of genus \(\le1\) meets the chart with plane image of degree \(\le2\) | **Correct and exhaustive** for plane images of degree \(\le2\). A direct census confirms it: all 69 lines through two crossings, and 43,270 exact conic systems with no symmetry or rank screen. All six boundary families agree with Auel–Singer. The result is consistent with Bruin–Thomas–Várilly-Alvarado, which gives finiteness only. | Computation, independently cross-checked |
| 3. Symmetric-differential bounds 168,960 / 946,176 except \(\le66\) directions | **Correct as a theorem**, with two caveats that must be stated: the exceptional directions are not computed, and the eight-mark count needs the wedge extension (point 1 above). The order-66 differential exists: I checked BTVA (1.1), (A.5) and (3.8) at the source and reproduced BTVA's own figure at \(m=47\). | Written proof, refereed here; all numbers recomputed |
| 4. Single-axis genera, norm \(\le2\) and the three norm-3 profiles | **Correct, all 11 rows.** Everything was recomputed from base curves that I derived from the group law: degree, base genus (Singular), branch places (Hamburger–Noether), Kummer rank (mod \(p\)) and root genus. | Independent computation; the rank upper bound uses the author's descent argument, which I verified |
| 5. General quartics | **Honest status.** The screen counts were reproduced by an independent implementation. Nothing is claimed beyond "complete for even quartics only". | Computation, independently cross-checked |

**Scope.** I reviewed `PART5.md` and its scripts at commit `933098b`, and replayed the committed scripts.
The working tree differs from the commit in three files; §6 covers them. Untracked files that belong to the
author's PART6 work (`root_cubic_*`, `quartic_linear_*`, `quartic_omit_*`, …) are not reviewed. I ran no git
write operation.

## 1. \(J_0\) and \(J_1\) on the nine-root surface (claim 1)

**Independent method** (`part5_quartic_cover.py`). The map \(x=(t+z)/r,\ y=(t-z)/r\) sends the plane
birationally to \(\mathbf P^1\times\mathbf P^1\). The images are
\[
J_0:\ (x^2+3)(y^2+3)=12,\qquad J_1:\ (x^2-1)(y^2-1)=-4 .
\]
Gröbner bases in all four charts show that both curves are smooth of bidegree \((2,2)\), hence of genus 1.
On these smooth models the places are just the points.

- **Divisors.** Each cell ratio \(L_{ij}/r=1+ax+by\) was located at its zeros and poles, and its valuation
  was computed from a power-series branch through each point. A check that every divisor has degree 0 is
  built in.
- **Branch places.** For both quartics the odd valuations occur at exactly four places: \((\infty,\pm\sqrt{-3})\)
  and \((\pm\sqrt{-3},\infty)\) for \(J_0\), and \((\infty,\pm1)\) and \((\pm1,\infty)\) for \(J_1\). These are the
  four branches over the two plane nodes. Every other zero has multiplicity 2. For \(J_1\), one ratio has
  valuation 2 at a node branch; this is the author's "3 + 1" tangent contact seen in the other model. So
  \(b=4\), and the divisor parities span rank 2.
- **Square classes.** At \(p=1{,}000{,}003\) and \(p=999{,}983\) I took the quadratic characters of the 8 ratios
  at about \(10^6\) points of \(C(\mathbf F_p)\), and a Walsh transform of their histogram. Exactly 32 of the 256
  products have character sum \(\pm N\); all others stay below \(1{,}600\). So the square kernel has dimension
  5, and the Kummer rank is **3**.
- **Transfer to characteristic 0** (written argument).
  - *A non-square mod \(p\) is a non-square over \(\overline{\mathbf Q}\).* Suppose \(f=cg^2\) with
    \(c\in\mathbf Q^*\) and \(g\in\mathbf Q(C)\). At Hensel lifts of smooth \(\mathbf F_p\)-points where \(f\) is a
    unit, \(c\) has even valuation, so \(\chi(\bar f)\) is constant, which forces the sum \(\pm N\).
  - *A square mod \(p\) is a square over \(\overline{\mathbf Q}\).* Here reduction is injective on \(\mathrm{Pic}^0[2]\)
    once \(C\) has good reduction and no two points of the divisor support merge mod \(p\). The script
    checks both conditions.
- **Result.** \(n=8\), so there are \(256/8=32\) components, each of degree 16 in \(\mathbf P^8\), and by
  Riemann–Hurwitz each has genus
  \(g=1+8\cdot4/4=\mathbf 9\). This holds for both quartics.

**Second confirmation.** From the group law, the profile \((1,1,1)\) curve comes out as exactly
\(3r^4-6r^2(t^2+z^2)-(t^2-z^2)^2=J_0\) (`part5_profiles.py`). On this plane model:

- Singular's `genus` gives 1.
- Hamburger–Noether expansions find two smooth branches at each node, each transverse to the three cell
  lines through it, so \(b=4\).
- The mod-\(p\) rank is 3 at two further primes.

**Conclusion.** Genus \(9\ge2\), so neither quartic lies in the low-genus carrier, exactly as PART5 says.
`root_genus.py` replays identically.

## 2. The census of lines and conics (claim 2)

**Lines.** A line other than a cell line meets the nine cell lines in \(b\) distinct points. The root cover
over it has rank \(b-1\) and genus \(1+2^{b-1}(b-4)/4\), so low genus means \(b\le4\). Through any point pass at
most three cell lines: the incidence set is a line of the \(3\times3\) grid. So a line through \(k\) crossings
has \(b\ge9-2k\), and \(b\le4\) forces \(k\ge3\). Enumerating the lines through two crossings, as PART5 does,
therefore suffices.

**Direct census** (`part5_census.py lines`, which shares no code with `root_genus.py`). There are 20
crossings (12 double, 8 triple) and 69 lines through two of them, 60 of them non-cell. The results:

| Family (plane line) | Here: components, genus, degree in \(\mathbf P^8\) | Auel–Singer |
|---|---|---|
| \(t=0\), \(z=0\) (\(b=3\)) | \(2\times64\), genus 0, degree 2 | \(Z_3\): 128, genus 0, degree 2 (Prop. 3.1) |
| \(r=0\) (centre) | 16, genus 1, degree 4 | \(Z_M\): 16, genus 1 (Prop. 3.3) |
| \(L_{\pm1,\pm1}=0\) | \(4\times8\), genus 5, degree 8 | \(Z_{\rm middle}\): 32, genus 5, degree 8 (Prop. 3.6) |
| \(L_{\pm1,0}=0\), \(L_{0,\pm1}=0\) | \(4\times4\), genus 17, degree 16 | \(Z_{\rm corner}\): 16, genus 17, degree 16 (Prop. 3.6) |
| \(t=\pm z\) (\(b=5\)) | \(2\times16\), genus 5, degree 8 | \(Z_5\): 32, genus 5, degree 8 (Prop. 3.1) |
| \(t=\pm2z\), \(z=\pm2t\) (\(b=7\)) | \(4\times4\), genus 49, degree 32 | \(Z_7\): 16, genus 49, degree 32 (Prop. 3.1) |

Only \(t=0\) and \(z=0\) have \(b\le4\) among the non-cell lines. The cell lines have genera 5, 17 and 1, as
PART5 says.

Two remarks on the naming:

- **Corners and middles swap.** Under Lucas's parametrisation, the corners \(L_{\pm1,\pm1}\) of the additive
  grid are the middles of the outer rows and columns of the magic square. PART5's "corner-zero lines" are
  therefore Auel–Singer's \(Z_{\rm middle}\).
- **Citation.** The genera 5 and 17 are stated in Proposition 3.6. PART5 cites Propositions 3.1 and 3.3.

**Conics: the author's enumeration.** I checked the logic of `root_conic_contacts.py` and
`root_conic_elimination.py` and found it correct:

- each crossing on a smooth conic is a branch place, and at most one line through it is tangent;
- the count of remaining contacts is exact;
- "three concurrent tangents are impossible" is a correct rule;
- the rank screen is sound, because modular rank is at most rational rank;
- the dual-conic and pencil eliminations are sound.

Both scripts replay identically.

**Conics: direct census** (`part5_census.py conics`). It uses no symmetry, no rank screen and no
concurrency rule. For a smooth conic \(C\), let \(T\) be the set of tangent cell lines and \(Q\) the set of
crossings on \(C\). Then exactly \(b=|Q|+\sum_{L\notin T}(2-|L\cap Q|)\).

- **Enumeration.** Every pair \((T,Q)\) with \(|Q|\le4\) and this count \(\le4\) was listed: **43,270** pairs.
- **Exact solve.** For each pair, Singular formed the ideal "through \(Q\) and tangent to \(T\)" (tangency as
  \(\ell^{\mathsf T}\operatorname{adj}(M)\,\ell=0\)) and saturated it by \(\det M\).
- **Result.** Not one saturated ideal has a projective zero. Every low-genus smooth conic would satisfy the
  system of its own exact pair, so none exists.
- **Controls.** The solver correctly reports four control systems (a pencil, a unique 5-tangent conic, an
  empty 6-tangent system, and a finite system). My first draft of the census took the first generator of
  `sat` instead of the whole ideal; the controls caught this before the run.

**Comparison with Bruin–Thomas–Várilly-Alvarado.** Theorem 1.5, checked at the source, gives only
finiteness of genus-0 and genus-1 curves on \(X_{\rm ms}\); it gives no list. BTVA §7 says that \(X_{\rm ms}\) "is
out of range of current computational techniques". The census agrees with BTVA in the only sense
available: over plane images of degree \(\le2\) it finds finitely many low-genus curves (128 + 16), all on
the boundary. It also agrees with Auel–Singer's result that \(V\) contains no lines.

**What the census does not cover.**

- *Root conics with a quartic plane image.* PART5 says so itself.
- *Cubics.* The smooth-cubic argument is correct: an unramified lift forces all contacts even, but every
  cell line meets the cubic with odd total. The singular genus-0 cubics are explicitly left open, so the
  label "Proved here, next degree" overstates the paragraph (finding c2).

No part of the line or conic census rests on the earlier attack.

## 3. The symmetric-differential bound (claim 3)

**§1 at the source** (arXiv:1912.08908v3). Every reading in PART5 §1 is accurate:

- Theorem 1.4 (1.1) holds for \(m\ge3\) on the minimal resolution.
- (A.5) gives \(\chi(S^m\Omega)\), and (3.8) gives \(\chi_1\) of an \(A_1\) point, in all three residues of \(m\) mod 3.
- Lemma 6.1 gives a differential vanishing along a hyperplane, for \(m\) large, with no explicit order.
- Proposition 6.2 (via Jouanolou) gives finiteness only.
- Propositions 6.3–6.4 give the two-form resultant criterion.
- §7: \(X_{\rm ms}\) is out of explicit range.

So the sentence "this step gives no degree estimate" is right.

**The explicit order** (`part5_symmetric.py` A). The inputs are \(K^2=576\), \(c_2=768\) and
\(\chi(\mathcal O)=112\). My transcription of (A.5) and (3.8) reproduces BTVA's own statement: sections first
appear at \(m=47\), with lower bound 8448. At \(m=66\):

| Quantity | Value |
|---|---|
| \(\chi\) | \(-10{,}888{,}304\) |
| \(256\chi_1\) | \(11{,}404{,}800\) |
| Lower bound for \(h^0(Y,\operatorname{Sym}^{66}\Omega_Y)\) | 516,496 |
| Restriction bound | 454,581 |

The restriction bound is correct. The graded pieces \(K_H^j\otimes\mathcal O_H(-(m-j)H)\) have degree
\(320j-64m\), and each contributes at most \(\deg+1\) sections. So a nonzero
\(\omega\in H^0(\operatorname{Sym}^{66}\Omega_Y(-H))\) exists. This is a **proof**, unlike Lemma 6.1, which
gives no order. The inequality holds for every \(m\) from 64 to 120.

**§2: the construction.** All of the following is correct:

- **Degrees.** \(D_6=1024\) and \(D_8=4096\): the step classes are independent over the nine-root field
  because each step line is unramified there.
- **Branch lines.** There are 11 and 13 branch lines, all with inertia 2. Hence
  \(K_{S_N}\cdot H_{\rm pl}=(b/2-3)D_N=2560\) and 14,336.
- **The contraction.** \(\omega'(v_c^{66})\) is a section of \(66K\), regular in codimension one on the normal
  surface. That is all that is needed to intersect with the Cartier divisor \(H_{\rm pl}\).
- **Vanishing on low-genus curves.** On a curve of geometric genus \(\le1\), \(\omega\) restricts to zero because
  \(K^{66}(-H)\) has negative degree there. Along a lift on which the word is constant, \(v_c\) is tangent.
- **The bounds.** Hence the plane degree is at most \(66\cdot2560=168{,}960\) and \(66\cdot14{,}336=946{,}176\).

**The 66 exceptional directions.** They are the points \([c]\in\mathbf P^{N-1}(\mathbf C)\) for which
\(\omega'(v_c^{66})\equiv0\). At the generic point, \(\omega'\) is a nonzero binary form of degree 66. Distinct
directions give distinct tangent directions, so there are at most 66.

That last step needs the wedges \(\omega_k\wedge\omega_l\) to be linearly independent over
\(\mathbf C(\mathbf P^2)\). The cited review proves this for the 15 six-mark wedges. For eight marks, PART5
gives no argument.

**The independence holds for eight marks too** (`part5_symmetric.py` C). The Kummer characters of the 28
products \(Y_kY_l\) are pairwise distinct. The reason is that the diagonal marks carry the step classes
\(t\pm z\), which no other mark has. All 28 Jacobians \(dX_k\wedge dX_l\) are nonzero as well. This is
finding (b1).

**The fibre bound for exceptional directions.** For a rational exceptional direction, every fibre of
\(f_c\) has plane degree at most \((D_N/2)(\sum|c_j|)^2\). This holds because:

- each \(f_j\) has degree \(D_N/2\) on a general line-preimage;
- degree is a positive semidefinite Hermitian form on maps to \(E\), so Cauchy–Schwarz applies.

**Is it a theorem as written?** Yes. No hypothesis is missing, but three conventions should be explicit:

- "Genus" means the geometric genus of the curve \(\Gamma\) on \(X\), not of its lift.
- "Carrying a relation" means the word is constant (any constant) on some component of the preimage of
  \(\Gamma\) in \(S_N\).
- The numerical bound covers the non-exceptional directions. For an exceptional rational direction the
  bound depends on \(c\) and is known only once \(\omega\) has been computed.

PART5 calls these directions "computable". The computation is specified but not done, and the README
must not drop that.

**Optional sharpenings** (d1, d2). Neither is needed.

- **Root degree.** The argument gives \(\Gamma'\cdot H_{\rm pl}\ge[\Gamma:B]\deg B=2\deg_X\Gamma\) directly. So the
  root degree is at most **84,480** and **473,088**, rather than \(128\times\) the plane bound.
- **Order 64.** The count already works at \(m=64\). That order gives 163,840 and 917,504, with at most 64
  exceptional directions.

The Hilbert-scheme paragraph is a plan, and is labelled as one.

## 4. Single-axis relation curves (claim 4)

**Base curves, derived here from the group law** (`part5_profiles.py`). Write \(X_i=(r+it)/z\). A profile
condition is \(x(c_kP_k)=x(c_iP_i\pm c_jP_j)\), which becomes \(w^2-S(u,v)w+\Pr(u,v)=0\) with the sum and
product formulas for \(y^2=x^3-x\). The formulas for \(x([2]P)\) and \(x([3]P)\) come from division
polynomials. All four formulas are checked numerically against the chord-tangent law.

The non-boundary factors have degrees 4, 4, 4, 4, 9, 8, 16, 16, 25, 25 and 25. Each equals the sibling's
`curves.py` factor up to a constant (`part5_compare_curves.py`), so the two derivations agree.

**The table**, assembled by `part5_profile_table.py`. "Agrees" means equal to PART5 in every column.

| Profile | Deg | \(g_B\) (Singular) | \(b\) (HNE) | Rank (2 primes) | Components | Root deg | Root genus | Agrees |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 012, 021, 102 | 4 | 0 | 15 | 5 | 8 | 64 | 89 | yes |
| 111 | 4 | 1 | 4 | 3 | 32 | 16 | 9 | yes |
| 112 | 9 | 4 | 9 | 4 | 16 | 72 | 85 | yes |
| 121 | 8 | 3 | 6 | 4 | 16 | 64 | 57 | yes |
| 122, 212 | 16 | 9 | 12 | 4 | 16 | 128 | 177 | yes |
| 123, 132, 213 | 25 | 16 | 9 | 4 | 16 | 200 | 277 | yes |

**Branch places** (`part5_branches.py`). At every crossing on the curve, Singular's `hnexpansion` and
`param` give each branch and its order of contact with every cell line through the point. Away from
crossings, the restriction to each cell line is factored exactly.

- **Multiplicity-6 points.** Each has six smooth branches. Each branch has contact 2 with its own cell line
  and contact 1 with the other two.
- **Multiplicity-16 point** (norm 3). It has eight branches of multiplicity 2, all with even contacts.
  This is exactly the author's weighted-blowup description.
- **Genus-0 profiles.** They have 3 branch places at a crossing and 12 more at smooth non-crossing points:
  \(3+12=15\).
- **Profile 212.** My check found four singular points on the centre line \(r=0\) that are not crossings.
  Each is a node with two branches of contact 2, so none is a branch place. This confirms the author's
  one-sentence parity argument ("away from crossings a single odd contact would distinguish one row"). I
  checked that argument: it is valid at every place, including singular points, because it concerns
  valuations. Saying so would help (d3).

**Kummer rank: lower bound.** The rank lower bounds are rigorous by the transfer argument (i) of §1. Unlike
argument (ii), it needs no irreducibility of the curve mod \(p\). The same reasoning shows that the
author's two-point certificate (`profile_root_rank.py`) is sound.

**Kummer rank: upper bound.** For full-support profiles the upper bound 4 is the author's descent argument,
which I checked. It runs as follows:

- the row sums vanish over \(K(\sqrt g)\);
- the five constraints are independent because they have exactly one dependence;
- the root classes are \(\alpha_{ij}+\alpha_{00}\);
- \(g\) lies outside their span, by the certificate.

For genus-0 bases, the rank equals the divisor-parity rank. My mod-\(p\) square kernels have dimension
exactly 3 (rank 5) and 4 (rank 4) in every case, consistent with these bounds.

## 5. General quartics (claim 5)

**Status.** PART5 is accurate:

- **Charts 0 and 2** hit the 3.5 GiB cap (Singular status 14).
- **Charts 1, 3 and 4** logged only the "entries" stage. Their logs are unchanged since the commit. At
  14:52 the three processes were still running, near their 2 h limit.

No unrestricted elimination has finished. The conclusion says "the complete geometric anomaly list remains
open", and the only completed classification is the even one, \(J_0\) and \(J_1\), refereed in my PART4
report. **Nothing is claimed beyond "complete for even quartics only".**

**The sign screen, replayed.** Blocks 0 and 15 of `pure_quartic_gluing.py` reproduce
`pure_quartic_first.out` and the last line of `pure_quartic_blocks.out` exactly. `quartic_sign_orbits.py`
gives 131,976 orbits. I replayed the committed versions; §6 lists the working-tree edits.

**The sign screen, independently** (`part5_quartic_screen.py`). My implementation differs from the
author's in its gauge, its prime and its incidence order:

- **Gauge.** Pivots are taken at the highest incidence positions of the gauge space, instead of a spanning
  tree.
- **Prime.** 998,244,353.
- **Ordering.** A different ordering of the 28 incidences.

Over all \(2^{20}\) classes it gives exactly the author's counts:

| Outcome | Classes |
|---|---:|
| Full rank | 766,732 |
| More than three forced singular points | 265,859 |
| Survivors | **15,985** |

Their kernel dimensions are 4,294 / 4,763 / 6,216 / 672 / 39 / 1, again matching. My Burnside count gives
131,976 orbits, with fixed-space dimensions \(20,10,10,10,11,11,5,5\). My first Burnside draft
mis-transported the signs at triple points. The mismatch exposed this at once, and the corrected version
agrees: this is the kind of failure the cross-check is for.

**The other two "proved here" paragraphs.**

- **Linear gluing.** It is correct. The local ring of three concurrent lines imposes value equality plus one
  first-derivative condition, and \(H^1(\mathbf P^2,\mathcal O(-5))=0\) gives the extension. It has not
  been run; that work is PART6.
- **Plücker bound.** The inequality chain \(|\det U_I|^2\det G\le4^{r_b}\) holds (Hadamard on the Hermitian
  degree Gram matrix). The kernel coordinates are therefore bounded by \(2^{r_b}\).

## 6. "Refereed elsewhere" and the working tree

**The committed paragraph is now supported.** It says:

- no primitive board has two rank-two axes;
- Gram gives norm \(\le23\), and the sieve rules out simultaneous norms \(\le40\);
- a second, sieve-free argument applies;
- both arguments cover coincident steps and the full anomalous locus.

The cited reports are now committed and final, and they establish each part:

- `reviews/squares-22/REVIEW.md`: the Gram argument plus the sieve at 40, proof correct.
- `reviews/squares-22/REVIEW-PART3.md`: the sieve-free proof, whose only computational input is the centre
  floor. It says coincident twist classes and anomalous points need no separate treatment.
- `reviews/squares-effective/REVIEW.md`: the sieve at 40 and at 74, no defects.

None of PART5's own results depends on this paragraph.

**Working tree versus the commit.**

- **`PART5.md`.** The uncommitted rewrite of this paragraph and of the closing sentence is more precise,
  cites `REVIEW-PART3.md`, and is correct. Nothing else in `PART5.md` changed.
- **The two scripts.** The uncommitted edits to `quartic_sign_orbits.py` and `pure_quartic_gluing.py` add a
  `kept` parameter and move the root of the gauge. They do not change the outputs for the full set of nine
  lines: my replays of the committed versions match the stored logs.

## 7. Findings

**(a) Clear defects.** None.

**(b) Fixable gaps.**

- **b1.** The "at most 66 directions" count for **eight** marks cites wedge independence proved only for
  six. The extension is true; I checked it in `part5_symmetric.py` C. Add one sentence: the diagonal
  ordinates carry the step classes \(t\pm z\), so the 28 characters of \(Y_kY_l\) are distinct.

**(c) Weak concerns and wording.**

- **c1.** Cite Auel–Singer **Proposition 3.6** for the zero-cell genera 5 and 17. Note that the additive-grid
  corners are the magic square's middles.
- **c2.** Relabel "Proved here, next degree". Smooth cubics are proved; singular genus-0 cubics are open.
- **c3.** Every README use of 168,960 / 946,176 must say three things: the bound is for low-genus curves on
  which a fixed word is constant; it excludes at most 66 directions determined by \(\omega\); and
  \(\omega\) has not been computed.

**(d) Optional remarks.**

- **d1.** The root-degree bounds can be 84,480 / 473,088 (§3).
- **d2.** Order 64 already works, giving 163,840 / 917,504 with at most 64 directions.
- **d3.** State that the "odd branch places lie over crossings" argument applies at singular non-crossing
  points too. Profile 212 has four of them, on \(r=0\).

## 8. Verdicts and paste-ready README text

| Claim | Verdict |
|---|---|
| \(J_0,J_1\) lifts: 32 curves of genus 9 each | Correct; independently recomputed |
| Line and conic census (plane degree \(\le2\)) | Correct and exhaustive; independently re-enumerated |
| Order-66 differential and plane bounds 168,960 / 946,176 | Correct as a conditional theorem; the 66 directions are uncomputed; b1 needs one sentence |
| Single-axis genera (norm \(\le2\), three norm-3 profiles) | Correct; all 11 rows independently recomputed |
| General quartics | Open, as stated; screen counts independently reproduced |

**Statements safe to put in the README** (each with its evidence level):

1. *"The quartics \(J_0\) and \(J_1\) each lift to 32 curves of geometric genus 9 on the nine-root surface
   (Kummer rank 3, four branch places over the two nodes). So neither lies in the low-genus carrier of the
   counting theorem."* Level: exact computation, independently recomputed by a different method.
2. *"No curve of geometric genus at most one on the nine-root surface has a plane image of degree at most
   two meeting the admissible chart. Over lines, the only such curves are the 128 rational conics over
   \(t=0,z=0\) and the 16 elliptic quartics over \(r=0\), all on the boundary, matching Auel–Singer. Over
   smooth conics there are none."* Level: computation, independently re-enumerated from the definitions.
3. *"The resolved nine-root surface carries a nonzero symmetric differential of order 66 vanishing on a
   hyperplane, by Bruin–Thomas–Várilly-Alvarado's lower bound. Hence a curve of geometric genus at most
   one on which a fixed nonzero word in the six (eight) marks is constant has plane degree at most 168,960
   (946,176), unless the word's direction is one of at most 66 directions determined by that differential.
   For those directions the degree is at most \((D_N/2)(\sum|c_j|)^2\). The differential and its exceptional
   directions have not been computed."* Level: written proof, refereed. It is not an unconditional bound.
4. *"Single-axis relation curves: every non-boundary component for the profiles of norm at most two, and
   for the three norm-3 profiles \(123,132,213\), has genus at least 9 (in particular genera 89, 9, 85, 57,
   177 and 277). So each has finitely many rational points by Faltings."* Level: computation, independently
   recomputed (Kummer upper bound by the author's verified descent argument).
5. *"Unrestricted quartics: open. The pure-block sign screen leaves 15,985 of \(2^{20}\) sign classes
   (independently reproduced), and no unrestricted elimination has finished. The anomalous quartics are
   classified only among quartics invariant under independent sign changes (\(J_0,J_1\))."* Level: computation.

**Must be reworded:** b1 and c1–c3 above. Nothing else.

## 9. What I did not check

- The one-profile exclusions of §4: the dyadic, 3-adic and collinear-triples arguments and their external
  links. These are refereed elsewhere (`reviews/squares-22/REVIEW-PART3.md`).
- The sibling's marginal sieve counts (20,349 of 176,213), also refereed there.
- The "Prior" small-profile results.
- The orbifold remark in §1.
- The Hilbert-scheme count \(M+\binom M3\); I sanity-checked its form only.
- Absolute irreducibility of the profile curves. I did not prove it. It is consistent with Singular's
  genera and with \(\#B(\mathbf F_p)\approx p\).

## Reproduction

`SAGE_PYTHON` is a Python with sympy, python-flint and cypari2 (the passagemath environment named in the
author's README). `SINGULAR` is the Singular binary. Run everything from `reviews/squares-exceptional/` with
`nice -n 19`.

~~~sh
bash part5_replay.sh "$SAGE_PYTHON"                    # author replays -> part5_author_*.out
"$SAGE_PYTHON" -B part5_quartic_cover.py               # claim 1
python3 part5_census.py lines                          # claim 2, lines
for k in 0 1 2 3; do python3 part5_census.py conics "$SINGULAR" $k 4; done   # claim 2, conics
"$SAGE_PYTHON" -B part5_symmetric.py                   # claim 3
"$SAGE_PYTHON" -B part5_profiles.py equations          # claim 4, base curves
bash part5_profiles_rank.sh "$SAGE_PYTHON"             # claim 4, ranks (plus: profiles.py rank 111)
bash part5_branches.sh "$SAGE_PYTHON" "$SINGULAR"      # claim 4, genera and branch places
"$SAGE_PYTHON" -B part5_branches.py "$SINGULAR" 212    # 212 with the non-crossing singular points
"$SAGE_PYTHON" -B part5_compare_curves.py              # agreement with curves.py
python3 part5_profile_table.py                         # the table
"$SAGE_PYTHON" -B part5_quartic_screen.py 0 524288     # claim 5 (and 524288 1048576)
~~~

| File | Content |
|---|---|
| `part5_replay.sh`, `part5_author_*.out` | Replays of the committed scripts; all identical to the stored logs |
| `part5_quartic_cover.py/.out` | \(J_0,J_1\): smooth model, divisors, mod-\(p\) Kummer rank, genus 9 |
| `part5_census.py`, `part5_census_lines.out`, `part5_census_conics_{0..3}.out` | Direct line and conic census with solver controls |
| `part5_symmetric.py/.out` | BTVA numbers at \(m=47,66\), bounds, eight-mark wedge characters |
| `part5_profiles.py`, `part5_profiles_equations.out`, `part5_profiles_rank*.{sh,out}` | Base curves from the group law; mod-\(p\) ranks |
| `part5_branches.py/.sh`, `part5_branches_{a,b,c,212}.out` | Singular genus and Hamburger–Noether branch data. The 212 line in `_b` is superseded by `_212`, which analyses the non-crossing singular points |
| `part5_compare_curves.py/.out`, `part5_profile_table.py/.out` | Agreement with `curves.py`; the assembled table |
| `part5_quartic_screen.py`, `part5_quartic_screen_{0,1}.out` | Independent sign screen and Burnside count |

All of my jobs have ended; none is left running.
