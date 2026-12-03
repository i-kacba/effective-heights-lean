# Referee report on the extensions of the general theorem (commit `2a193d5`)

**Subject:** the material added or changed in commit `2a193d5` in:
- [`general/theorem/THEOREM.md`](../../general/theorem/THEOREM.md) (md5 `62919b23…`);
- [`INSTANCES.md`](../../general/theorem/INSTANCES.md) (md5 `4fa3a150…`);
- [`instances.py`](../../general/theorem/instances.py) (md5 `a9af44a4…`).

Earlier reports: [`REVIEW.md`](REVIEW.md) and [`REVIEW-INSTANCES.md`](REVIEW-INSTANCES.md).

**Working tree.** While this review ran, the working tree gained **uncommitted** edits to `THEOREM.md` (a new §3.3, "Theorem 5c") and to `instances.py` (a square prefactor through a new estimate "(S2a)"). They are not reviewed here. Everything below refers to the committed files, read with `git show 2a193d5:…`.

## Verdict

**No clear defects and no fixable gaps found.**

1. **Repairs: every repair requested in the two earlier reports was made**, apart from one optional notational remark. See §1.
2. **Explicit constants: all four reproduce exactly** from an independent implementation:
   - cubes, \(2^{716}Z^{1/10}\) and \(2^{780}Z^{1/100}\);
   - squares, \(2^{79\,235\,333}E^{1/10}\) and \(2^{28\,879\,697\,973}E^{1/100}\).

   Every step is explicit for all cutoffs \(\ge2\), with no hidden "for \(Z\) large". The bounds are conservative: the true maxima of the prefactors are about \(2^{642}\), \(2^{728}\), \(2^{75.4\cdot10^6}\) and \(2^{27.4\cdot10^9}\).
3. **One finite union for squares of squares: correct.**
   - Bruin–Thomas–Várilly-Alvarado, Theorem 1.5, checked at the source, concerns exactly our nine-root surface, up to a permutation of coordinates.
   - The choice of \(Z_*\), the treatment of genus-one components and the effectivity paragraph are correct.
   - The new "surface criterion" in THEOREM §5.1 is correct, both directions.
   - For the cube fourfold, (C4) and the equivalence "fixed union ⟺ per-word subpower counts" are correct. The fixed-union question there is correctly left open.
4. **Height-free counts in a prescribed class: correct as deductions.**
   - Rémond's explicit bound (in the form printed by David–Philippon, p. 643) and Pazuki's Corollary 1.3(3) match their sources: statement, normalisations of degree and height, the excluded locus, and \(d=[k:\mathbf Q]\) for a field of definition of \(A\).
   - The exponent arithmetic (\(3^{45}\), \(2^{57}\), \(114\)) checks.
   - The Ueno-locus inputs:
     - cubes: a **Prior** result of the earlier cube attack, refereed there with repairs and not re-refereed here;
     - squares: a Prior written classification. It agrees exactly with the published classification of Caro–Garcia-Fritz (Theorem 1.2, checked at the source).
   - The text says what was already in the earlier attacks.
5. **Replay:** `instances.py` at `2a193d5` exits 0 and prints the four constants.

## 1. Requested repairs

| Request (report) | Status at `2a193d5` |
|---|---|
| "generically finite … treating it separately" (REVIEW (b1)) | **Done.** §1: "All conclusions concern this chart". §3.1: restrict to the quasi-finite open in the source, which is the only part controlled |
| Size of the constants stated in the text (REVIEW (c1)) | **Done.** §3.1 gives \(\delta\) of order \(10^{-12}\) for the sextic family and notes that the count uses no dependence hypothesis |
| \(\mu_0\) removed from \(C\) (REVIEW (d1)) | **Done.** Split at \(x_0=\max(1,2c_2/c_1)\) with \(C=4\sqrt{U_H/c_1}\); checked |
| Bézout fibre bound written out (REVIEW (c2)) | **Done.** "Geometric fiber bound" proves \(J_{\rm geom}\le D_Bd^{\dim B}\). I checked each step: isolated chart points, generic combinations that cut every non-contained component, Bézout on the sum of reduced degrees, survival of isolated points |
| Wong wording (REVIEW (d4)) | **Done:** "Weil height at most \(h\)" |
| Torsion exponents (REVIEW (d2)) | **Done.** Exponents 6, 4, 2 by reduction at \(p\equiv2\bmod3\), resp. \(p\equiv3\bmod4\), where \(\#E(\mathbf F_p)=p+1\), with Chinese remainder theorem and Dirichlet choices (\(p\equiv1\bmod\ell^a\), \(2\bmod9\), \(1\bmod4\), \(3\bmod8\)); checked |
| Rank bound \(2\omega(2|d|)\) (REVIEW (d5)) | **Done** |
| Positive-chamber restriction of the exception counts (REVIEW-INSTANCES (b1)) | **Done** for both cubes and squares |
| Quantifiers in the summaries; unit/regularity hypotheses; sieve wording; status of the earlier square counts (REVIEW-INSTANCES (d)) | **Done** |
| Notation overloads (REVIEW (d3)) | Not addressed (optional) |

## 2. Explicit constants (INSTANCES §1)

### Derivation

**Maximum lemma.** For \(L>0\), \(\frac{d}{dL}\big[K\log(1+c\sqrt L)-bL\big]\le K/(2L)-b\). So the maximum is attained at \(L\le K/(2b)\), where the logarithm is at most \(K\log(1+c\sqrt{K/(2b)})\). Correct. My script also confirms it numerically on five parameter sets, including the four used here.

**Cubes.**
- **Bound.** (C2) is \(2\cdot6^4(1+49\sqrt L)^{64}Z^{\delta[1+32\log(1+49/\sqrt\delta)]}\).
- **Exponent.** \(\delta=2^{-j}\) and \(e_j=(129+12j)/2^j\) bound the exponent: \(j=12\) gives \(0.06314\le0.06665\); \(j=16\) gives \(0.00462\le0.00490\). The slack is \(b=\eta-e_j>0\).
- **Constant.** \(2\cdot6^4\le2^{12}\). With \(h\) the least integer satisfying \(49\sqrt{64/(2b)}\le2^h-1\), we get \(h=11\), resp. \(12\), so \(12+64h=716\), resp. \(780\).
- **Range.** Every input holds for every \(Z\ge2\): \(h\le3L\) needs \(Z\ge e^{0.635}\), and the class count is \(\le Z^\delta\) per sign.

**Squares.**
- **Parameters.** \(\delta=\eta/2\), \(s=\lceil1+4/\sqrt\delta\rceil\) (19, resp. 58), \(P=s^5\), \(K=8+4\lfloor(P+1)/2\rfloor\) (4,952,208, resp. 1,312,713,544).
- **Inputs.**
  - \(\pi(P)\le\lfloor(P+1)/2\rfloor\);
  - \(\omega(n)\le\pi(P)+\log n/\log P\);
  - monotonicity of \(x\log(1+4\sqrt{L/x})\);
  - \(\log(1+4/\sqrt\delta)\le\log s=\tfrac15\log P\);
  - at most \(E^\delta\) classes and 28 pairs, with \(28\le2^5\).
- **Result.** These give \(28(1+4\sqrt L)^KE^{9\delta/5}\), with slack \(b=\eta/10\). Then \(h=16\), resp. \(22\), and \(5+Kh=79{,}235{,}333\), resp. \(28{,}879{,}697{,}973\).
- **Range.** Every input holds for \(E\ge2\), where \(\widehat h<\log e+\tfrac12\log2\le\tfrac32\log E\).

**What the bounds count.** Both bounds cover the dependent boards outside the \(\eta\)-union and, independently, every board of the small-class sector. No Northcott term is hidden, because the floors \(M\ge0.074\) and \(M_2\ge\tfrac54\log2\) hold at every height.

### Recomputation

`ext_constants.py` uses exact rational arithmetic and was written from the text, not from `instances.py`.

| \(\eta\) | Cube \(\delta\) | \(h\) | Cube constant | Square \(\delta\) | \(s,\ P,\ K\) | \(h\) | Square constant |
|---|---:|---:|---:|---:|---|---:|---:|
| 1/10 | 1/4096 | 11 | \(2^{716}\) | 1/20 | 19, 2,476,099, 4,952,208 | 16 | \(2^{79{,}235{,}333}\) |
| 1/100 | 1/65536 | 12 | \(2^{780}\) | 1/200 | 58, 656,356,768, 1,312,713,544 | 22 | \(2^{28{,}879{,}697{,}973}\) |

## 3. One union for every exponent (INSTANCES §4, THEOREM §5.1)

### The cited theorem and the surface

**Bruin–Thomas–Várilly-Alvarado, arXiv:1912.08908v3, Theorem 1.5.** Read at the source.
- *Statement:* "The complex projective surface \(X_{ms}\subset\mathbf P^8\) that parametrizes 3×3 magic squares of squares is algebraically quasi-hyperbolic."
- *Definition used:* the surface contains only finitely many curves of geometric genus 0 or 1.
- *The surface:* the complete intersection of the six quadrics expressing that the squared coordinates satisfy the magic-square relations (three rows, three columns, two diagonals), smooth apart from 256 \(A_1\) points.
- *Proof route:* via their Theorem 1.4 and Proposition 6.2, since \(256>\ell_{\min}(8)=217\).

**Same surface.** Lucas's parametrisation \(m\pm a,\ m\pm b,\ m\pm(a+b),\ m\pm(a-b),\ m\) is exactly \(\{m+iS+jD\}\) at fixed positions. So the magic value plane and the additive value plane coincide up to a fixed permutation of the nine coordinates (script section 6). Hence BTVA's \(X_{ms}\) is our root surface: degree 64, the 256 nodes of the prior dictionary.

**Resolution.** The theorem is stated for curves on \(X_{ms}\) itself. Strict transforms on the resolution are an equivalent way to read it; the \(-2\)-curves are contracted and play no role.

### Choice of \(Z_*\)

**Construction.** BTVA gives finitely many low-genus curves in total. Among them, those meeting the chart that are components of some relation locus form a finite set. Choose one word per such curve, and let \(Z_*\) be the union of the corresponding relation loci.

**Proof for a fixed \(\epsilon\).**
- Every genus-0 or genus-1 component of \(Z_{\rm sq,\epsilon}\) meeting the chart lies in \(Z_*\).
- Components of genus \(\ge2\) have finitely many rational points (Faltings on the normalisation over a field of definition, plus singular points).
- Point components are finite.
- So the dependent complement of \(Z_*\) is at most the explicit count off \(Z_{\rm sq,\epsilon}\) plus a constant depending on \(\epsilon\).

Correct. It is ineffective in \(Z_*\), as stated.

**Genus one.** Including genus-one curves in \(Z_*\) is safe. The optional refinement, keeping only curves with normalisation \(\mathbf P^1_{\mathbf Q}\), is justified by the new surface criterion: on an elliptic curve with a rational point, the points of height \(\le T\) number \(O((\log T)^{r/2})\) by packing, after comparing the pulled-back height with the canonical height.

### Effectivity of the additive constant

The argument, step by step:
- low-genus components of \(Z_{\rm sq,\epsilon}\) lie in \(Z_*\) by construction, so they are not counted;
- point components and singular points are counted by degree;
- each genus \(g\ge2\) component embeds by an algebraic base point into its Jacobian, and its image contains no positive-dimensional coset;
- (9c) then bounds its \(K\)-points, with an effective 2-descent bound for the rank of \(J(K)\).

This is correct: it gives an effective *bound on the number* of points, not the points or their heights. The text says so. "Effective" here means computable in principle, given the sizes of the loci involved.

### Surface criterion (THEOREM §5.1)

**Statement.** A single union exists iff only finitely many curve components of relation loci meeting the chart descend to \(k\) with normalisation \(\cong\mathbf P^1_k\).

**Sufficiency.** Checked component by component:
- Galois-unstable components: finitely many \(k\)-points;
- genus 0 without a \(k\)-point: none;
- genus \(\ge2\): Faltings;
- genus 1 with a \(k\)-point: \(O((1+\log T)^{r/2})\).

**Necessity.** A missed \(\mathbf P^1_k\)-curve of hyperplane degree \(e\) carries \(\gg T^{2/e}\) dependent points.

Correct. The real-chamber caveat is stated.

### Cube fourfold

**(C4).** If the shortest word has norm \(\ge N\), then:
- Hermite–Hadamard, with \(h\le3L\) and \(M\ge(1+x)/200\), gives \(1+x\le600\gamma_rN^{-2/r}L=\delta_NL\);
- (C2), which is valid for every cutoff \(\delta>0\), applies with \(\delta_N\).

Correct. At rank 8 the saturated relation lattice has rank one, so on the exact-rank-eight stratum of a primitive word's locus the shortest word is that word. Correct.

**Equivalence.**
- Necessity: by containment, after enlarging the given menu to a box.
- Sufficiency: at a fixed \(\epsilon\), only the finitely many words of the (C3) box remain outside \(Z_0\). Sum their per-word subpower bounds, and count the rest by (C2).

Correct. The text correctly says that the curve argument does not reach threefold components, and that the fixed-union question remains open.

## 4. Height-free counts in a class (INSTANCES §5, THEOREM §3.2)

### Rémond's explicit theorem, checked at the source

**Rémond, *Décompte dans une conjecture de Lang* (preprint, 8 March 2000).**
- Théorème 1.1: Faltings–Hindry. \(X(\overline{\mathbf Q})\cap\Gamma\) is a union of \(S\) cosets \(x_i+B_i\subset X\), for \(\Gamma\) of finite rank \(r\) (dimension of \(\Gamma\otimes\mathbf Q\)).
- Théorème 1.2: \(S\le(c(A,L)\deg_LX)^{(r+1)g^{5m^2}}\) with \(m=\dim X+1\). The degree of a reducible \(X\) is the sum over its components.
- \(Z_X\) is the union of translates of *nonzero* abelian subvarieties contained in \(X\).

**David–Philippon, Comment. Math. Helv. 77 (2002), p. 643: the explicit version supplied by Rémond.**
- *Statement:* \(S\le(2^{34}\,h_0(A)\deg X)^{(r+1)g^{5(\dim X+1)^2}}\), "avec les notations du théorème 1.4".
- *Height:* \(h_0(A)=d\max\{1,h(A)\}\), where \(h(A)\) is the projective height of the origin in the \(\Theta_{M^{\otimes16}}\) embedding. The norm at the archimedean places is the Euclidean norm (§2 and Notation 3.2).
- *Field:* \(d=[k:\mathbf Q]\) for a field of definition of \(A\) (Lemma 6.8), or of the polarised pair (statement before Theorem 1.4). So \(d=1\) for \(E^3\) with the product polarisation over \(\mathbf Q\). Note that §3's assumption \(\mu_4\subset k\) concerns the computations there, not \(d\) in Theorem 1.4.
- *Degree:* computed in the same \(M^{\otimes16}\) embedding.
- *Excluded locus:* \(X^\circ\) is the complement of translates by **arbitrary** points (not only torsion) of positive-dimensional abelian subvarieties (p. 640).

So a point of \(X^\circ\cap\Gamma\) lies in a zero-dimensional coset, and \(\#(X^\circ\cap\Gamma)\le S\). Formula (9c) is a faithful transcription.

### Theta height (Pazuki, arXiv:0907.1458v2, checked at the source)

**Corollary 1.3(3).** \(h_\Theta(A,L)-\tfrac12h'_F(A)\le C_3(g,r)=6r^{2g}\log(r^{2g})\).
- Here \(h_\Theta\) is the Fubini–Study (Euclidean) height of the theta null in the \(L^{\otimes r^2}\) embedding, with level \(r\) even (Definition 2.6).
- \(h'_F=h_F+\tfrac1{2[K:\mathbf Q]}\sum\log\det\Im\tau_\sigma\) (Definition 2.2), in Deligne's normalisation.
- For \(g=1\), \(r=4\) the embedding is by \(L^{\otimes16}\), the same as DP's, and \(C_3=96\log16=266.17\).

**Faltings heights (Deligne normalisation), recomputed.** The norm \((4\pi\Im\tau)^6|\Delta(\tau)|>1\), as the text says, so:

| Curve | \(h_F\) | \(h'_F\) | Bound on \(h_\theta(E)\) |
|---|---:|---:|---:|
| \(j=0\) | \(-0.7488\) | \(-0.8207\) | \(\le265.8\) |
| \(j=1728\) | \(-0.7382\) | \(-0.7382\) | \(\le265.8\) |

The value \(-0.7488\) for \(j=0\) matches the classical one.

**Ambient factor.**
- \(\max(1,3h_\theta(E))<804<1024\), and \(\log_2(2^{34}\cdot1024\cdot4608)=56.17<57\).
- *Theta coordinates.* The two coordinate systems agree up to roots of unity according to DP (p. 643). I did not verify that line by line. It matters little: \(2^{34}\max(1,h_\theta(E^3))\cdot4608<2^{57}\) holds whenever \(\max(1,h_\theta(E^3))<2^{23}/4608\approx1820\). The proven bound is \(<804\), so any coordinate change costing less than about 1000 in height is absorbed.

### Degrees and exponents

**Degrees.**
- Both surfaces lie in a divisor of \(|M^{\otimes3}|\) on \(E^3\): the tridegree-\((1,1,1)\) form in the plane-cubic coordinates.
- Since \(c_1(M)^3=3!\), that divisor has \(M\)-degree \(3c_1(M)^3=18\) and \(M^{\otimes16}\)-degree \(4608\). Correct.
- For the square surface, which is the pull-back of a \((1,1,1)\) divisor under the \(x\)-maps (class \(M^{\otimes2}\)), the true \(M\)-degree is \(\le12\). Caro–Garcia-Fritz state the cruder \(\le96\). The text's 18 is valid.

**Exponents.**
- \(g=3\) and \(\dim V=2\) give \(3^{45}\); with \(\rho=3R\), (M1) is \(2^{57\cdot3^{45}(1+3R)}\).
- Two packets give \(114\).
- \(1+3(16+8\log Y)=49+24\log Y\).

All checked.

### The Ueno-locus hypotheses

**Cubes.**
- *Input:* through a positive triple with nonzero abscissae, the packet surface contains no positive-dimensional coset.
- *Status:* the digest records this as **Prior, refereed there with repairs** (fixed-sextic theorem, coset-lemma repair m2). It has not been re-refereed in this attack. INSTANCES labels it "prior geometric exclusion".
- *Additional check:* any coset through a physical point lies in the affine-closure component. So the excluded locus of every component of the full divisor misses the physical triples.

**Squares.**
- *Input:* the earlier attack's classification of cosets on \(X_-+X_+=2X_0\): boundary curves, zero-centre CM curves \(P_+=[\pm i]P_-\) with \(P_0=(0,0)\), and equal-abscissa curves.
- *Status:* a Prior written result. The prior-squares review did not referee it line by line.
- *Published support:* Caro–Garcia-Fritz (arXiv:2310.17592), Theorem 1.2, read at the source. It classifies all elliptic translates in \(X_{c_1,c_2,c_3}\) for \(c=(1,-2,1)\) on \(y^2=x^3-x\):
  - (a) the boundary curves;
  - (b) with \(u^2=-1\) and \(R=(0,0)\), the zero-centre CM curves;
  - (c) with \(u^2=v^2=1\), the equal abscissae;
  - (d) does not apply.

  This is exactly the prior list. A positive distinct physical triple misses all of them (\(X_0>1\), distinct entries, all points affine). **The square input therefore rests on a published classification.**

### Attribution to the earlier attacks

- THEOREM §3.2: "The fixed-sextic use of uniform Mordell–Lang and the fixed-step square analogue already occur in the same owner's earlier attacks."
- INSTANCES §5, cubes: "the existence of a bound exponential in \(1+R_d\) for fixed \(d\) is due to the same owner's earlier cube attack".
- README: "finiteness in a fixed class and the exponential dependence on the rank were already in the earlier attack".
- The new content is the explicit numerical constant. This is clear. The INSTANCES square paragraph could repeat the attribution; see (d1).

### Further checks

- (9d) and the summation (9e): \(C_k=d_k^2(2^{d_k+1}+1)^{d_k+1}\), \(D_k=d_k(d_k+1)\).
- The descent criterion \(R_\alpha\le2([K:\mathbf Q]+|S_\alpha|+\dim{\rm Cl}(K)[3])\).
- The square-class sextic bound \(R_d\le6+4\omega(m)\), and the \(O_\epsilon(Y^{1/2+\epsilon})\) all-height count for \(d=m^2\).
- The diagonal-only caveat for eight marks.

All correct.

## 5. Replay

`git show 2a193d5:general/theorem/instances.py | python3 -B -` exits 0 (`ext_instances_replay.out`). It prints:
- \(\delta=1/4096\) and \(B_4=3{,}856{,}108{,}879{,}872\);
- the four prefactors \(2^{716}\), \(2^{780}\), \(2^{79{,}235{,}333}\), \(2^{28{,}879{,}697{,}973}\);
- the Programme B box;
- the 28 square pairs.

Its `theta_estimates()` assertions hold. `Packing.lean` is unchanged since the last review (same md5), so I did not recompile it.

## Per-claim table

| Claim | Verdict | Level after this review |
|---|---|---|
| Repairs (§1 of this report) | Made | — |
| Theorem 2 torsion exponents 6, 4, 2 | Correct | Refereed |
| Geometric fibre bound \(J\le D_Bd^{\dim B}\) | Correct | Refereed |
| (9a) without \(\mu_0\) in \(C\) | Correct | Refereed |
| Explicit constants \(2^{716},2^{780},2^{79\,235\,333},2^{28\,879\,697\,973}\) | Correct, reproduced | Refereed; exact recomputation |
| Square root surface: one finite union for all \(\epsilon\) | Correct; ineffective in \(Z_*\) | Refereed (written proof from BTVA Theorem 1.5 and Faltings, both published) |
| Effective additive constant via Rémond | Correct in principle | Refereed (effective, not practical) |
| Surface criterion (THEOREM §5.1) | Correct | Refereed |
| Cube (C4) and the fixed-union equivalence | Correct; question open | Refereed |
| (9c)–(9e) and descent criterion (THEOREM §3.2) | Correct | Refereed; Rémond/DP and Pazuki checked at the source |
| (M1) \(2^{57\cdot3^{45}(1+3R)}\) | Correct | Refereed (arithmetic and source normalisations) |
| (M2) cubes \(2^{114\cdot3^{45}(1+3R_d)}\) | Correct deduction | Conditional on the Prior cube coset exclusion (refereed in the earlier attack) |
| Square class \(2^{57\cdot3^{45}(1+3R_n)}\) | Correct deduction | Rests on Caro–Garcia-Fritz Theorem 1.2 (published preprint, checked here), which agrees with the Prior classification |
| Square-class 3-descent remark, \(O(Y^{1/2+\epsilon})\) | Correct | Refereed |

## Classified findings

**(a) Clear defects.** None.

**(b) Fixable gaps.** None.

**(c) Weak concerns.**

1. **The cube height-free count (M2)** depends on the earlier attack's coset exclusion through physical packet triples. That is refereed only in the earlier attack, with repairs. Its level here is "Prior". INSTANCES says so; any README line should too.
2. **The constants in §5** (\(3^{45}\approx3\cdot10^{21}\) in an exponent), the effectivity of the additive constant in §4, and the \(\eta\)-unions are effective in principle only. The text does not hide this.
3. **Theta coordinates.** DP's coordinates and Pazuki's classical theta constants were not matched line by line. As computed above, the margin absorbs any reasonable discrepancy.

**(d) Optional remarks.**

1. **INSTANCES §5, square paragraph:** add the attribution sentence already present in THEOREM §3.2 and the README (the earlier square attack had the per-class bound through uniform Mordell–Lang). Name Caro–Garcia-Fritz Theorem 1.2 as the published source of the coset list, not only "on translates".
2. **Square degree:** the square surface has class \(M^{\otimes2}\) (\(M\)-degree 12), so its \(M^{\otimes16}\)-degree is \(\le3072\). This hardly changes (M1).
3. **Theorem 5c:** the uncommitted "Theorem 5c" and "(S2a)" need their own review once committed.

## Statements safe for the README

Each statement is a written proof, refereed here, unless marked otherwise.

> **Explicit constants.** Primitive positive dependent cube grids outside the explicit unions \(Z_{\mathrm{cube},\eta}\) number at most \(2^{716}Z^{1/10}\) (\(\eta=1/10\)) and \(2^{780}Z^{1/100}\) (\(\eta=1/100\)) for every largest-root cutoff \(Z\ge2\). For magic squares of squares in the oriented chamber, outside \(Z_{\mathrm{sq},\eta}\), they number at most \(2^{79{,}235{,}333}E^{1/10}\) and \(2^{28{,}879{,}697{,}973}E^{1/100}\) for every central-root cutoff \(E\ge2\). The same bounds hold for all boards of the corresponding small-class sectors. Recomputed independently in exact arithmetic.

> **One union for squares of squares.** There is one finite union \(Z_*\) of relation loci on the nine-root surface such that, for every \(\epsilon>0\), the dependent positive primitive boards outside \(Z_*\) with central root \(\le E\) number \(O_\epsilon(E^\epsilon)\). This holds for six or eight marks. The proof uses Bruin–Thomas–Várilly-Alvarado, Theorem 1.5 (finitely many curves of geometric genus \(\le1\) on this surface), and Faltings. The words defining \(Z_*\) are not known. For each \(\epsilon\) the additive constant is effectively bounded through Rémond's explicit Mordell–Lang theorem. On any surface chart with finite boundary fibres, a single union exists iff only finitely many relation-locus components are rational curves over the ground field.

> **Cube fourfold.** Rank-\(r\) primitive positive grids with largest root \(\le Z\) whose shortest relation has sup-norm \(\ge N\) number at most \(2\cdot6^4(1+49\sqrt{\log Z})^{64}Z^{\delta_N[1+32\log(1+49/\sqrt{\delta_N})]}\), \(\delta_N=600\gamma_rN^{-2/r}\). A single union serving all exponents exists iff each fixed relation has a subpower count outside some fixed finite box. Whether it exists is open.

> **Height-free counts per class.** From Rémond's explicit Mordell–Lang bound, with David–Philippon's normalisation and Pazuki's theta-height bound (all checked at the source):
> - a square-step class whose twist has rank \(R\) contains at most \(2^{57\cdot3^{45}(1+3R)}\) oriented magic squares of nine distinct positive squares, at all heights. The coset input is Caro–Garcia-Fritz, Theorem 1.2.
> - a sextic class \(d\) contains at most \(2^{114\cdot3^{45}(1+3R_d)}\) primitive positive cube grids, at all heights. This is conditional on the earlier attack's coset exclusion (Prior, refereed there).
>
> Finiteness in a fixed class, with exponential dependence on the rank, was already in the owner's earlier attacks; the explicit constants are new here.

## What I did not check

- The uncommitted working-tree changes (THEOREM §3.3 "Theorem 5c", "(S2a)", the new `instances.py`).
- The proofs of the cited theorems (BTVA, Rémond, David–Philippon, Pazuki, Caro–Garcia-Fritz, Gao–Ge–Kühne, Faltings). I checked statements, hypotheses and normalisations only.
- The earlier attack's cube coset lemma (Prior).
- The Auel–Singer identification; my own permutation check replaces it.
- Programme B Part III's gap-class count, which is mentioned only for comparison.
- Gao–Ge–Kühne beyond its abstract, since the numerical bounds use Rémond/DP instead.
- Masser (1989), which is still not consulted.

## Files and reproduction

| File | Content |
|---|---|
| `ext_constants.py`, `ext_constants.out` | Independent exact recomputation of the four constants with slack; maximum lemma; Faltings and theta heights of both curves; \(2^{57}\); degrees 162, 18, 4608; \(3^{45}\); BTVA surface identification |
| `ext_instances_replay.out` | Output of `instances.py` at commit `2a193d5` |

From this folder, then from the repository root:

~~~sh
nice -n 19 python3 -B ext_constants.py > ext_constants.out
git show 2a193d5:general/theorem/instances.py | nice -n 19 python3 -B - > reviews/general-theorem/ext_instances_replay.out
~~~
