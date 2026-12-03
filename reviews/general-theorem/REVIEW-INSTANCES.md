# Referee report on the instances of the general theorem

**Subject:** [`general/theorem/INSTANCES.md`](../../general/theorem/INSTANCES.md) (commit `5dd7c13`, md5 `09b152847b96604bf6b3a69a42ec8fd1`), with [`instances.py`](../../general/theorem/instances.py) and [`Packing.lean`](../../general/theorem/Packing.lean).

**The general theorem it applies.** [`THEOREM.md`](../../general/theorem/THEOREM.md) at the same commit. It is refereed in [`REVIEW.md`](REVIEW.md), which also records which of that report's findings commit `5dd7c13` resolves.

**Independent checks.** All in this folder: `instances_check.gp` and its output `instances_check.out`.

## Verdict

**No clear defects found.** I checked every load-bearing step of both applications. All are correct. One wording gap is fixable in a sentence; see (b).

1. **Cubes: correct.** Fix \(\eta>0\). Outside the explicit union \(Z_{\rm cube,\eta}\) of (C3), primitive positive grids of nine distinct cubes with largest root \(\le Z\) and marked rank \(\le8\) number \(O_\eta(Z^\eta)\), with an effective constant. Each piece checks:
   - the fibre lemma (C1) and \(J=1\) on the positive chart;
   - both height inputs;
   - the rank bound \(R_d\le16+8x\) by 3-isogeny descent, step by step;
   - the packing bound (C2);
   - the choice of \(\delta\) and the boxes, including \(B_4(1/10)=3{,}856{,}108{,}879{,}872\) exactly;
   - properness and the degree bound \(5832(\sum|\lambda|)^2\);
   - thinness of the exception.
2. **Squares: correct**, in the same detail:
   - the recovery of \([m:S:D]\) from any two of the eight abscissae: all 28 formulas are exact rational identities;
   - the splitting of relations into square-class blocks, including mixed relations;
   - the Voutier–Yabuta floor, checked at the source, and the upper bound \(\widehat h<\log e+\tfrac12\log2\);
   - (S2), (S3), geometric integrality of the cover \(W\), the degree bound and thinness.
3. **The count for the whole simultaneous rank-(2,2) sector depends on the unrefereed norm-40 sieve, and this is stated.** The statement is \(O(E^{4/(41\sqrt3)+\epsilon})\).
   - The deduction from the sieve is correct: \(2\gamma_2/\delta_*=41\) exactly, so the strict box is 40.
   - The dependence is stated in INSTANCES.md (paragraph heading and last sentence), in the cited report ("pending independent review") and in the README row ("not yet refereed").
   - The two review folders for that sieve contain work files but no review report yet.
4. **`Packing.lean`: correct, and used correctly.**
   - Compiled with `lake env lean -j1`: exit 0, no `sorry`/`admit`/`axiom`/`native_decide`, axioms `propext`, `Classical.choice`, `Quot.sound` only.
   - Its two theorems are exactly the packing step and the fibre step of the text. Separation and fibre bound are hypotheses, as INSTANCES.md says.
5. **`instances.py`: replays** (exit 0). It reproduces \(\delta=1/4096\), \(B_4(1/10)\) and the Programme B boxes, and checks (C1) on one array and the 28 square inverses on three inputs.
6. **README statement in §1: every clause is proved, and the quantifiers are in the right order.** \(\forall\eta\,\exists Z_\eta,V_\eta\), and the reversed order is refuted on both worked surfaces. Two wording improvements are in (d).
7. **"Refereed" labels: each matches the review it cites.** Details in §4.
8. **Remark on integral multiples: correct.**

## 1. Cubes (INSTANCES §2)

### 1.1 Model and fibre lemma (C1); \(J=1\)

- **Model.**
  - The root fourfold is the intersection of four cubics in \(\mathbf P^8\), of degree \(\le81\).
  - On the torus chart with \(D\ne0\), the coordinatewise cube map is étale over the linear value space. The cover is geometrically integral, because the nine cell forms are pairwise non-proportional, hence independent modulo cubes.
  - \(D\ne0\) on positive boards follows by Fermat's cubic (refereed rarity report).
  - On 200 random real grids (section 1 of the script), \(D=L_{ij}^2-4u_{ij}^3\) is the same at all nine cells, to relative error \(3\cdot10^{-55}\).
  - The packet identities hold exactly on 200 lines: \(y_a+y_b=-8c^3\), and the third ordinate is \((-16d-yz)/(y+z)\).
- **(C1).** Write \(u_{ij}=R_iC_j/c_{ij}^2\). Then \(\prod_lu_{il}=WR_i\), \(\prod_ku_{kj}=WC_j\) and \(A_{ij}(u)=W^2c_{ij}^2\).
  - \(t=4u^3/D\) multiplies \(A_{ij}\) by the common factor \((4/D)^5\) and cubes it.
  - Hence \(A_{ij}(t)/A_{11}(t)=(c_{ij}/c_{11})^6\).
  - Checked exactly on 50 random rational arrays, and numerically on the 200 real grids.
  - So the nine invariant coordinates determine the projective root vector up to sixth roots of unity in each ratio: \(J_{\rm geom}\le6^8\). On positive roots the ratio is unique: \(J=1\).
- **Four-point count.**
  - Index cells by (even transversal, odd transversal). Each cell is the unique intersection of one even and one odd transversal, since \(\sigma\tau^{-1}\) is a transposition.
  - Four corner marks then determine all nine by row and column completion. This needs \(y+z\ne0\), which holds whenever the opposite coefficient is nonzero, not only on positive packets.
  - It also needs a unique real abscissa per ordinate.
  - This is the refereed completion from the wildcard report. So a class contributes at most \(N_d^4\) boards.

### 1.2 Height inputs

**\(\widehat h\le2\log z+0.635\).**
- Programme B gives \(\widehat h\le\log H+0.6344\), refereed, with the local constants Prior and refereed there.
- Primitive transversal coefficients are at most the raw products of two roots.
- A stronger bound needs only inputs refereed in this attack: \(\widehat h\le h(t)/6+\log9/6\) (refereed Gram Theorem 1) together with \(|D|\le3z^{12}\) gives \(\widehat h\le2\log z+\log36/6=2\log z+0.5973\). The rarity referee did this.

**\(M(x)=\max(0.074,\ x/36-0.265)\) on every rational nontorsion point of \(E_d\).**
- The slope term is Voutier–Yabuta for sixth-power-free \(b=16d/k^6\), \(k\in\{1,2\}\). It was checked at the source by the Programme B referee.
- The floor 0.074 is Prior. It was re-certified by the rarity referee by an independent exact replay, which relies on the lower comparison for all rational points; that comparison is refereed Gram Theorem 1.
- Both hold on all of \(E_d(\mathbf Q)\), as the packing needs.

**\(M(x)\ge(1+x)/200\).**
- Below the crossover \(x_*=12.204\): \(0.074\ge(1+x)/200\) for \(x\le13.8\).
- Above it: \(x/36-0.265\ge(1+x)/200\) for \(x\ge11.86\).
- Scan, section 2: minimum margin \(0.0080\).

### 1.3 Rank bound \(R_d\le16+8x\) (3-isogeny descent)

Checked step by step.

1. **Kernels.** The kernel of \(\varphi:E_{16d}\to E_{-432d}\) is \(\{O,(0,\pm4\sqrt d)\}\cong\mathbf Z/3(\chi_d)\). Over \(K_1=\mathbf Q(\sqrt{-3d})\), \(\chi_d\) agrees with \(\chi_{-3}\), so the kernel becomes \(\mu_3\). The dual kernel \((0,\pm12\sqrt{-3d})\) becomes \(\mu_3\) over \(K_2=\mathbf Q(\sqrt d)\). This matches the text.
2. **Restriction.** Restriction to a field of degree \(\le2\) is injective on 3-primary \(H^1\), since cor∘res \(=2\).
3. **Unramified classes.** At \(v\nmid6d\) the Kummer classes are unramified. Over \(K_i\) this means valuations \(\equiv0\bmod3\) at the primes \(w\nmid3\) outside \(S\).
4. **Rank.** From the exact sequence for \(\hat\varphi\circ\varphi=[3]\), \(\dim E(\mathbf Q)/3E(\mathbf Q)\le\dim\mathrm{coker}\,\varphi+\dim\mathrm{coker}\,\hat\varphi\). Hence \(R_d\le\dim K_1(S,3)+\dim K_2(S,3)\).
5. **Dimension of \(K(S,3)\).**
   - \(\dim\mathcal O_S^\times/3\le|S|+2\): unit rank \(\le1\), and \(\mu_3\) only for \(\mathbf Q(\sqrt{-3})\).
   - \(\dim\mathrm{Cl}_S[3]\le\log_3h_K\).
   - \(|S|\le2(2+\omega(|d|))\).
   - \(|\Delta_{K_1}|\le12|d|\), \(|\Delta_{K_2}|\le4|d|\).
   - \(h_K\le|\Delta|\): the Minkowski bound is \(\le(2/\pi)\sqrt{|\Delta|}\), the number of ideals of norm \(a\) is \(\le\tau(a)\le a\), and \(\sum_{a\le Y}a\le Y^2\).
6. **Total.** \(R_d\le12+\log_348+(4/\log2+2/\log3)x=15.52+7.59x<16+8x\), using \(\omega\le x/\log2\).

The PART2 source (§5) is a written proof and not yet refereed; INSTANCES does not call it refereed. My script computes \(\dim K_1(S,3)+\dim K_2(S,3)\) exactly with `bnfsunit` for all 238 sixth-power-free \(|d|\le120\). PARI's `ellrank` upper bound never exceeds it, and the bound is never attained (loose, as expected).

### 1.4 Packing and (C2)

**Per mark.** Points with \(\widehat h\le3L\) number at most \(6(1+2\sqrt{600L/(1+x)})^{R_d}\le6(1+49\sqrt{L/(1+x)})^{16+8x}\).
- \(2\sqrt{600}=48.99<49\).
- Torsion order divides 6.
- \(h\le2L+0.635\le3L\) once \(Z\ge2\).

**Per class.** The fourth power: \(6^4(1+49\sqrt{L/(1+x)})^{64+32x}\).

**Monotonicity.** \(f(x)=x\log(1+c/\sqrt x)\) is increasing, since \(f'=\log(1+y)-\tfrac{y}{2(1+y)}>0\) with \(y=c/\sqrt x\). So \(x\le\delta L\) gives the factor \(Z^{32\delta\log(1+49/\sqrt\delta)}\).

**Classes.** At most \(Z^\delta\) per sign. This yields exactly (C2).

**Exponent.** \(\delta[1+32\log(1+49/\sqrt\delta)]\le2^{-j}(129+12j)\) for \(\delta=2^{-j}\), because \(\log50<4\) and \(\tfrac12\log2<0.35\). Checked numerically for \(j=0,\dots,60\).

**Effectivity.** The remaining factor \((1+49\sqrt L)^{64}\) is absorbed into \(Z^{\eta/10}\) by completing the square.

**Value at \(\eta=1/10\).** \(j=12\), \(\delta=1/4096\). **Correct.**

### 1.5 Boxes, properness, degree, thinness

**Ratio.** For \(x\ge\delta\log z\): \(h/M\le(2x+0.635)/(\delta M(x))\).
- The ratio \((2x+0.635)/M(x)\) increases up to \(x_*\) and decreases after it.
- Its maximum is \(338.395<339\) (section 2). So \(h/M<339/\delta\) at every height. No low-height exceptional set is needed, because \(M\ge0.074\).

**Boxes.**
- Hermite–Hadamard gives \(9-r\) independent words with sup-norm \(<(339\gamma_r/\delta)^{r/2}\).
- The values \(\gamma_r^r=1,4/3,2,4,8,64/3,64,256\) are the known exact Hermite constants.
- \(B_4(1/10)=\lfloor(\sqrt2\cdot339\cdot4096)^2\rfloor=2\cdot1{,}388{,}544^2=3{,}856{,}108{,}879{,}872\), exactly (script and `instances.py`).

**Properness.** The nine cells are an integral basis over \(\mathbf Q(B)\) (refereed multiplicity review, generic group torsion-free), so every nonzero word is generically non-torsion.

**Degree.** Theorem 2 with:
- \(D_B\le81\);
- \(e_k=6\) (Mordell-curve torsion);
- \(q=3\);
- coordinate degree 12 (\(t=[4u^3:D]\), both of degree 12, with no common zero on the chart).

This gives \(81\cdot36\cdot12/6=5832\), as stated.

**Thinness.** Use \(\ell=5\).
- The integral basis and generic torsion prime to 5 make the marks injective mod 5.
- \(5\nmid6\).
- So the images of the covers \([5]Q=\sum a_{ij}P_{ij}\), \(a\not\equiv0\), contain every dependent board (Proposition 3). Intersecting them with the small sector gives the thin exception, counted by (C2).

**Correct.**

### 1.6 Integral multiples

A primitive board of root \(z\) has \(\lfloor Z/z\rfloor\) multiples up to \(Z\). For \(\eta<1\), \(\sum_{k\le Z}(Z/k)^\eta\ll_\eta Z\). Both statements are correct, and so is the conclusion that a sublinear bound for all multiples would force emptiness.

## 2. Magic squares of squares (INSTANCES §3)

**Lines, twists and torsion.**
- A step-\(a\) line \(u^2,v^2,w^2\) gives \((v^2,uvw)\in2E_a(\mathbf Q)\): all of \(v^2\), \(v^2-a\), \(v^2+a\) are squares.
- \(E_n(\mathbf Q)_{\rm tors}=E_n[2]\), so \(2E_n(\mathbf Q)\) is torsion-free and relations inside it are exact.

**Recovery (S1).**
- All 28 pair formulas hold as identities of rational functions in \(r,t\) (section 5; `instances.py` checks the same on three inputs).
- The denominators are nonzero on the chamber \(r>t+1>2\):
  - \(R_i,C_j,U_s>1\);
  - \(C_j+i>0\);
  - \(sU_s+j\ne0\) forces \(C_j\ne U_s\).
- With positive square roots and primitivity, a pair of abscissae gives at most one board, so \(J=1\). Geometrically there are \(\le2^8\) root lifts.

**Square-class blocks.**
- The normalised marks are real, and Galois acts on each through its step's quadratic character.
- Complex conjugation splits a \(\mathbf Z[i]\)-word into two integer words.
- Averaging over the distinct characters splits integer relations by class.
- So six or eight marks are dependent iff some class block is integrally dependent on its own \(E_n\).
- Mixed relations, such as both axes in one class even with each triple of rank three, are exactly blocks with \(\ge2\) labels of the same class. A singleton block is nontorsion.

**Correct.**

**Height bounds.**
- *Voutier–Yabuta, checked at the source.* arXiv:1009.0872, Lemma 2.2 (quoting Theorem 1.2 of their earlier paper), with the normalisation \(\widehat h=\tfrac12\lim4^{-n}h(x(2^nP))\), the same as here.
  - For \(a=-n^2\), \(n\) squarefree: \(a\equiv7,15\pmod{16}\) for odd \(n\), giving the term \(\tfrac9{16}\log2\); \(a\equiv12\pmod{16}\) for even \(n\), giving \(\tfrac5{16}\log2\).
  - Hence \(\widehat h\ge\tfrac18\log n+\tfrac5{16}\log2\), and \(M_2(n)\ge\tfrac12\log n+\tfrac54\log2\) on doubles. The text is exact.
- *Upper bound.*
  - \((X^2+1)^2-4X(X^2-1)=(X^2-2X-1)^2\) identically, so doubles of a rational \(X>1\) stay \(>1\).
  - The sum of the duplication numerator and denominator is \((A+B)^4-4A^2B^2-8AB^3\).
  - Iterating gives \(\widehat h<\tfrac12\log(A+B)\).
  - \(A+B\le\) the largest line entry \(<2e^2\) on every row, column and diagonal of the chamber.
- *Numerical sanity, 489 three-term square progressions:*
  - \(\max[\widehat h-\tfrac12\log(A+B)]=-0.0133\);
  - \(\min[\widehat h-M_2(n)]=+0.00017\). The doubled Voutier–Yabuta floor is nearly attained, which is consistent with its sharpness.

**(S2).**
- The two marks of a same-class pair lie in \(2E_n(\mathbf Q)\), which has rank \(R_n\le4+2\omega(n)\) (the sharp descent gives \(2\omega(2n)\)), no torsion and minimum \(\ge(1+\log n)/2\).
- With \(\widehat h<3L/2\) this gives \(\le(1+4\sqrt{L/(1+\log n)})^{8+4\omega(n)}\) pairs, since \(2\sqrt3<4\).
- Summing over 28 label pairs and over \(n\le E^\delta\), the \(\omega\)-splitting at \(\log P>32\sqrt\delta/\epsilon\) gives \(O(E^{\delta+\epsilon})\). **Correct.**
- Note that the three rows always share a class, so (S2) counts every board whose row step class or column step class is small.

**(S3) and the loci.**
- **The box.** For \(\log n\ge\delta\log e\), \(h/M_2<2/\delta\) at every \(e\), because \(\tfrac12\log2\le\tfrac5{2\delta}\log2\). The strict inequality gives the box \(\lceil(2\gamma_{r_0}/\delta)^{r_0/2}\rceil-1\); for \(\eta=1/10\) the rank-two triple box is 46.
- **Geometric integrality of \(W\).**
  - Each radicand is a product of the nine forms \(r+it+j\) and powers of \(t\), \(t\pm1\).
  - The \(\mathbf F_2\)-rank of their exponent vectors is **6/6** (six marks) and **8/8** (eight marks), computed by exact valuations along each linear form (section 5).
  - This confirms the argument: the row and column bits agree along every cell, \(t=0\) kills the common bit, and \(t=\pm1\) kill the diagonal bits.
  - Hence every sign involution exists, each relation image is a proper curve, and its pull-back to the root surface is proper.
- **Degree.**
  - \(X_j\) is a ratio of linear forms, so \(2H\cdot f_j^*(O)\le H^2=2^N\).
  - The quadratic form then bounds the plane image by \(2^{N-1}(\sum|\lambda_j|)^2\). No division by the cover degree is needed, because sign choices need not share loci.
  - Bézout with quadrics on the degree-64 root surface multiplies this by 128.

**Correct.**

**Thinness.** \(\mathcal K\) is the union of:
- the Proposition 3 division covers for each single-step triple on its own twist; these are generically independent by the sign involutions;
- the degree-two covers \(w^2=\) (ratio of two step expressions among \(1,t,t\pm1\)). These are irreducible: the odd valuation along a zero of a nonconstant member persists on the étale root cover.

A dependent board either has dependence inside one triple, or has a step-class coincidence and lifts to a ratio cover. So \(\mathrm{Dep}\subset\mathcal K\).

Off \(\mathcal K\cap\{\text{some two labels share }n<e^\delta\}\), every dependent block is class-dominant and lies on (S3). **Correct**, also on anomalous curves.

**The (2,2) consequence.**
- With \(\delta_*=4/(41\sqrt3)\), the strict (S3) box for rank-two triples is exactly 40.
- If both axes are class-dominant, each has a primitive relation of sup-norm \(\le40\), and the reported sieve excludes that, coincident classes included.
- Hence one axis class is \(<e^{\delta_*}\), and (S2) gives \(O(E^{\delta_*+\epsilon})\), with \(\delta_*<0.0564\).
- **The deduction is correct. The result is conditional on the sieve certificate.**
  - The cited report says "pending independent review".
  - INSTANCES.md states the dependence.
  - The README row says "not yet refereed".
  - The only imprecision is that INSTANCES.md writes "the current square sieve excludes …" as a fact; see (d).

## 3. `Packing.lean` and `instances.py`

**`separatedBall`.**
- Hypotheses: a finite set in a finite-dimensional real normed space, norms \(\le R\), pairwise distances \(\ge s>0\).
- Conclusion: cardinality \(\le(1+2R/s)^{\dim}\).
- Use: \(E_\alpha(k)/\mathrm{tors}\otimes\mathbf R\) with the Néron–Tate norm, \(R=\sqrt H\), and \(s=\sqrt M\). The difference of two distinct lattice vectors is a nonzero lattice vector of squared norm \(\ge M\).

**`countTuples`.** If a map from a finite set to \(n\)-tuples over a finite alphabet has fibres \(\le J\), the set has \(\le J\,|P|^n\) elements.
- Use with alphabet = the points of height \(\le H\).
- The fibre bound on point tuples follows from the bound on invariant tuples.
- For cubes, \(n=4\) and \(J=1\).

**What is not formalised.** The Néron–Tate lattice structure, heights, ranks and the inverses. INSTANCES §4 says exactly this.

**`instances.py`.** Exit 0. Its output matches the text:
- \(\eta=1\): \(\delta=1/256\);
- \(\eta=1/10\): \(\delta=1/4096\), \(B_4=3{,}856{,}108{,}879{,}872\);
- \(\eta=1/100\): \(\delta=1/65536\);
- Programme B boxes \([18818,262104,4215456]\).

## 4. "Refereed" labels against the cited reviews

| Label in INSTANCES.md | Cited review says | Match |
|---|---|---|
| Cube model: "refereed generic rank" | multiplicity: nine cells an integral basis over \(\mathbf Q(X)\), torsion-free | Yes |
| Fibre lemma "from the refereed inverse" | wildcard, claim 2: completion and inverse "correct as stated" | Yes. (C1) itself is new and checked here |
| "Numerical inputs (refereed)" | programme-b §§1–2: VY assembly and \(h\le\log H+0.635\) refereed (local constants Prior, refereed there). rarity: floor 0.074 re-certified by exact replay | Yes. \(2\log z+0.598\) is available from inputs refereed in this attack |
| Programme B row "independently refereed" | programme-b: no clear defects | Yes |
| Rank \(\le4\) row "independently refereed with the named earlier geometric inputs at ranks 3–4" | rarity: correct; ranks 3–4 conditional on Prior exclusions | Yes |
| Rank \(\le5\) and \(|d|\le Z^{1/160}\) rows "written proof" | PART2 is not covered by the rarity review | Yes (not claimed refereed) |
| Square model "earlier dictionary, reviewed" | prior-squares: no significant error in the dictionary | Yes |
| "six-mark inverse previously reviewed" | prior-squares: two abscissae recover the plane (written, parts Lean) | Yes. Also checked exactly here |
| Six-mark geometry, index \(s_0=2\) | squares-index: refereed | Yes |
| Earlier square counts \(O(E^{3/8}\log^{12})\), \(o(E^{2/7})\) | prior-squares: line-by-line check of the counting proofs was outside that review | Not labelled refereed; see (d) |
| Norm-40 sieve | no review report exists yet | Stated as not replayed; see (d) |
| Anomalous index 6 | nine-cell-index: central Stage 0 claims hold | Yes |

## Classified findings

**(a) Clear defects.** None.

**(b) Fixable gaps.**

1. **Size of the thin exception over all rational chart points.** "Fixed Serre-thin set of size \(O_\eta(Z^\eta)\)" (cubes; likewise squares) is proved, as written, only for **positive** boards, where \(J=1\).
   - The thin set \(\mathcal K_5\cap\{x<\delta\log z\}\) also contains non-positive rational chart points. For them:
     - (C1) gives the ratios up to real sixth roots, so \(J\le2^8\);
     - the four-point completion still works, since \(y+z=-8c^3/s^3\ne0\);
     - the height bound holds for signed packets.
   - So for cubes the bound holds with an extra factor \(2^8\).
   - For squares the height bounds of §3 (\(X>1\), largest entry \(<2e^2\)) use the oriented positive chamber. So the count as written covers only chamber points.
   - Repair, one sentence: intersect the exception with the positive chamber; a subset of a thin set is thin. For cubes one may instead note the factor \(2^8\).

**(c) Weak concerns.**

1. **Size of the union.** \(Z_{\rm cube,\eta}\) is astronomically large: \(B_8\) is enormous, and each locus has degree up to \(5832(\sum|\lambda|)^2\). The text says so ("their sizes matter if one wants to enumerate them").
2. **Rational points on the loci.** Neither application says anything about rational points on the loci, and neither gives a lower bound. The text says so.

**(d) Optional remarks.**

1. **Quantifiers in the cube and square summaries of §1.** Write "for every \(\eta>0\) … outside \(Z_{\rm cube,\eta}\)" (resp. \(Z_{\rm sq,\eta}\)). As written, the dependence on \(\eta\) is visible only through the label (C3)/(S3).
2. **The general statement in §1.** Name the standing hypotheses: the twist parameter \(F\) is a unit on the chart and the sections are regular there.
3. **The sieve sentence.** "The current square sieve excludes …" should read "reports, pending independent review, that it excludes …".
4. **Earlier square counts.** \(O(E^{3/8}(\log2E)^{12})\) and \(o(E^{2/7})\) are Prior written results whose counting proofs were not refereed line by line. Say so where they are compared.
5. **Programme B input.** The cube height input can cite the bound \(\widehat h\le2\log z+0.598\), from refereed Gram Theorem 1 and \(|D|\le3z^{12}\). It is slightly sharper, and refereed entirely within this attack.
6. **Rank bound for squares.** \(R_n\le4+2\omega(n)\) can be sharpened to \(2\omega(2n)\). This affects constants only.

## Verdict per claim

| Claim | Verdict |
|---|---|
| (C1), \(J_{\rm geom}\le6^8\), \(J=1\) on positive grids | Correct |
| \(\widehat h\le2\log z+0.635\); \(M(x)\ge(1+x)/200\) | Correct (inputs refereed; floor re-certified) |
| \(R_d\le16+8x\) by 3-isogeny descent | Correct |
| (C2), choice of \(\delta\), \(B_r(\eta)\), \(B_4(1/10)=3{,}856{,}108{,}879{,}872\) | Correct |
| Properness and degree \(5832(\sum|\lambda|)^2\) of each cube locus | Correct |
| Thinness of the exceptions | Correct (classical, by containment) |
| Cube corollary \(O_\eta(Z^\eta)\) outside (C3) | Correct |
| Square inverse, class blocks, mixed relations, (S2), (S3), degree \(128\cdot2^{N-1}(\sum|\lambda|)^2\) | Correct |
| Square corollary \(O_\eta(E^\eta)\) outside (S3) | Correct |
| (2,2) sector \(O(E^{4/(41\sqrt3)+\epsilon})\) | Deduction correct; **conditional** on the unrefereed norm-40 sieve, as stated |
| Integral multiples | Correct |
| `Packing.lean` | Correct; statement matches its use |
| README statement (§1) | Every clause proved; quantifiers in the right order |

## Statements safe for the README

Level: written proof, refereed here, unless marked otherwise.

> **Cubes.** For every \(\eta>0\) there is an explicit finite union \(Z_{\mathrm{cube},\eta}\) of proper relation loci on the nine-cell fourfold. These are the zero loci of \([6]\sum\lambda_{ij}P_{ij}\) for integer words with \(0<\|\lambda\|_\infty\le B_r(\eta)=\lfloor(339\gamma_r/\delta)^{r/2}\rfloor\), \(1\le r\le8\), each of degree \(\le5832(\sum|\lambda_{ij}|)^2\). Here \(\delta=2^{-j}\), where \(j\) is the least integer with \(2^{-j}(129+12j)\le9\eta/10\); for \(\eta=1/10\), \(\delta=1/4096\) and \(B_4=3{,}856{,}108{,}879{,}872\). Outside \(Z_{\mathrm{cube},\eta}\), primitive positive semi-magic squares of nine distinct cubes with largest root \(\le Z\) and marked rank \(\le8\) number \(O_\eta(Z^\eta)\), with an effective constant; in fact all squares whose twist class satisfies \(|d|<z^\delta\) number \(O_\eta(Z^\eta)\). The nine invariant coordinates determine a positive primitive square uniquely. Nothing is claimed about squares on the union, and no single union serves all \(\eta\). Inputs: Programme B height bounds and the Voutier–Yabuta slope (refereed), the uniform floor 0.074 (prior, re-certified here), and the integral basis of the nine marks (refereed).

> **Squares of squares.** For every \(\eta>0\) there is an explicit finite union \(Z_{\mathrm{sq},\eta}\) of curves on the root surface. These are the preimages of the plane curves \(\sum\lambda_j(X_j,Y_j)=O\) in the invariant abscissae, with \(\|\lambda\|_\infty\le\lceil(2\gamma_{r}/\delta)^{r/2}\rceil-1\), \(\delta=\min(1,\eta/2)\), each of degree \(\le128\cdot2^{N-1}(\sum|\lambda_j|)^2\). Outside \(Z_{\mathrm{sq},\eta}\), primitive magic squares of nine distinct positive squares with central root \(\le E\) whose six marks (eight with the diagonals) are dependent number \(O_\eta(E^\eta)\), with an effective constant. Relations split into blocks of equal square class of the steps, including mixed relations between axes. Any two of the eight invariant abscissae determine the square.

> **Both axes of rank two** (*conditional on the norm-40 sieve certificate, not yet refereed*). Magic squares of nine distinct positive squares with both axes of marked rank two and central root \(\le E\) number \(O_\epsilon(E^{4/(41\sqrt3)+\epsilon})\), where \(4/(41\sqrt3)<0.0564\).

> **Lean.** `Packing.lean` (kernel-checked, standard axioms): the separated-ball packing bound \((1+2R/s)^{\dim}\) and the finite-fibre tuple count. Heights and ranks are not formalised.

## Files and reproduction

| File | Content |
|---|---|
| `instances_check.gp`, `instances_check.out` | Sections 1–6: cube model and (C1); floor and ratio 339; rank constants and the descent inequality on 238 classes; packing, exponent, \(\delta\), \(B_4\), 5832; square recovery identities and integrality of \(W\); square height bounds on 489 progressions; the boxes 40 and 46 |
| `REVIEW.md` | The report on THEOREM.md, with its status at commit `5dd7c13` |

With a PARI/GP 2.17.4 binary in the shell variable `GP`:

~~~sh
# from this folder (about 4 seconds)
nice -n 19 "$GP" -q < instances_check.gp > instances_check.out
# from the repository root
nice -n 19 ~/.elan/bin/lake env lean -j1 general/theorem/Packing.lean
nice -n 19 python3 -B general/theorem/instances.py
~~~
