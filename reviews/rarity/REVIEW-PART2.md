# Referee report, part 2: rarity beyond marked rank four

Report under review: [`exotic/rarity/PART2.md`](../../exotic/rarity/PART2.md), with `part2_check.py`. Part 1 is reviewed in [`REVIEW.md`](REVIEW.md).

## Verdict

**No clear defect found.** All three claims are correct, and all three are proper written proofs:

- **Claim 1**, the rank-five bound \(O(Z^{32/25})\), is correct with wording repairs. Its geometric dependence is narrower than the report says.
- **Claim 2**, the small-class bound via 3-isogeny descent, is correct as stated.
- **Claim 3**, the partial results for ranks six to eight, is correct as stated, and its open case is described honestly.

Checks performed:

- `part2_check.py` was rerun and passes.
- All exponents were recomputed independently in `verify_part2.py`.
- The minimum-degree lemma, the 3-isogeny descent and the threefold argument were checked line by line.
- That the fixed-shape surface dominates every frame was confirmed by an exact Jacobian computation.
- Salberger's surface theorem was checked against a verbatim quotation. Its primary text is paywalled and I could not open it.

**What §1 of PART2 adds to Part 1.** It spells out three things: the count of relation systems, the dimension assertion at a physical point, and the exact statement of Binyamini–Cluckers–Kato. All three agree with my Part 1 review, and none changes its findings. Gap (b1) of that review, the missing bound \(\omega(|d|)\le\log|d|/\log 2\), is still in `REPORT.md` §3. The bound is written out explicitly in PART2 §5, which supersedes the small-class result of Part 1.

## 1. Claim 1: marked rank at most five, \(O(Z^{32/25})\)

### Structure of the proof

1. **Splitting by class.** Use the Part 1 large-class menu with \(\delta=1/170\). For \(|d|\ge Z^\delta\), every relation system comes from a fixed finite box of word entries. There are therefore finitely many root components, each of bounded degree, independent of \(Z\). This is what allows degree-dependent constants. For \(|d|<Z^\delta\), §5 gives \(O(Z^{209/170}(\log 2Z)^{16})\) at every rank.
2. **Dimension.** Through a physical point, every component has dimension at most two. See §1.3 below for exactly what this uses.
3. **Curves and points.** Counted by Binyamini–Cluckers–Kato, giving \(O(Z\,\mathrm{polylog})\).
4. **A surface with some frame projection not dominant.** The frame image is a curve on the Fermat cubic surface \(F\). Count it with the curve theorem, then complete the grid by the divisor bound. This gives \(O(Z^{1+\varepsilon})\).
5. **A surface dominating all nine frames.** Its degree is at least 6 (§1.1). Salberger's Theorem 0.8 then gives \(O(Z^{\sigma+\varepsilon})\) with \(\sigma=\tfrac23+\tfrac3{2\sqrt6}=1.279039\) (§1.2).
6. **Combined.** \(\max(\sigma,209/170)<32/25\). Checked: the margin is \(0.00096\), so the stated \(32/25\) is a rounding of \(\sigma+\varepsilon\).

### 1.1 The minimum-degree lemma

**Statement.** It concerns degree in the root embedding \(X\subset\mathbf P^8\), which is also the embedding and height that Salberger's theorem needs. Let \(Y\subset X\) be an irreducible surface that contains a physical point (positive, distinct roots) and has degree at most 5. Then for each pair of columns at most one of the three frames is dominant, and likewise for each pair of rows. So such a surface dominates at most three frames, and a surface dominating all nine has degree at least 6.

**I checked every step:**

- **Birationality.** A dominant frame map \(Y\dashrightarrow F\) has degree at most \(\deg Y/3\): take two general target hyperplanes, apply Bézout, and note that base points only reduce the count. With \(\deg Y\le5\) the map is therefore birational.
- **The pencil.** In the pencil \(b=ta\), the main component of the generic member \(Y_t\) maps birationally onto the smooth plane cubic \(C_g:v^3-u^3=gA^3\) with \(g=t^3-1\). Fixed components in the base locus do not matter; the report says so.
- **The second frame.** It reads \([a:e:f]\) into the same curve \(C_g\), since it shares row 1 and both columns. It is nonconstant because that frame is dominant. A line pullback has degree at most 5, so the map has degree \(\lfloor5/3\rfloor=1\). Both frames therefore identify the normalization of \(Y_t\) with \(C_g\).
- **The two triples coincide.** The points at infinity form \(\ker(1-\omega)\), the fixed points of \([A:u:v]\mapsto[A:\omega u:\omega v]\). Group automorphisms of a \(j=0\) curve commute with \(\omega\). So the two pulled-back triples are cosets of one order-3 subgroup. Both lie in the divisor of \(a\), which has degree at most 5, so they meet and hence coincide.
- **The induced map is linear.** The automorphism \(\psi\) preserves the hyperplane class, so it is projective linear and fixes the line at infinity. Its linear part permutes the three asymptotic directions, so it is a scalar times a monomial map. The quadratic coefficients of the transformed cubic force zero translation. The constant and cubic coefficients give \(\lambda^3=1\) in the diagonal case and \(\lambda^3=-1\) in the swapped case. Hence \((e^3,f^3)=(c^3,d^3)\) or \((-d^3,-c^3)\).
- **Contradiction at the physical point.** The union of these two closed conditions contains a dense set of \(Y\), so it contains the physical point. The first case gives two equal roots in one column, contradicting distinctness. The second contradicts positivity.

The lemma holds for any such surface, whether or not it is a relation component. This matters in §3.

**Degree 6 is exactly the threshold.** Salberger's exponent is \(1.3416>4/3\) at \(d=5\) and \(1.2790\) at \(d=6\) (table printed by `verify_part2.py`).

### 1.2 Salberger's Theorem 0.8, checked through a verbatim quotation

Salberger, *Counting rational points on projective varieties*, Proc. LMS 126 (2023) 1092–1133, [doi:10.1112/plms.12508](https://doi.org/10.1112/plms.12508). The publisher's page is paywalled and I could not open it. Andreaus, [arXiv:2511.07060v3](https://arxiv.org/abs/2511.07060), equation (4), quotes it as:

> If \(X\subseteq\mathbf P^n\) is a geometrically integral projective surface of degree \(d\) defined over \(\mathbf Q\), then \(N_{X'}(B)\ll_{n,d,\varepsilon}B^{3/\sqrt d+\varepsilon}+B^{3/(2\sqrt d)+2/3+\varepsilon}+B^{1+\varepsilon}\), except for a particular class of rational surfaces of degree \(d=4\).

Here \(X'\) is the complement of the lines on \(X\), and the height is the standard projective height.

- **Exponent as a function of the degree:** \(\max(3/\sqrt d,\ 3/(2\sqrt d)+2/3,\ 1)\).
- **Uniformity:** the constant depends on \(n\), \(d\) and \(\varepsilon\) only, so it is uniform over all surfaces of a given degree. It is not uniform in \(d\), which is why the finite large-class menu is essential.
- **Lines:** points on lines are excluded from the count. Root lines carry no physical point (the binary-cube argument of Part 1), so nothing is lost.
- **Conics:** points on conics are included in the count and need no separate treatment.
- **The degree-4 exception:** irrelevant here, since \(d\ge6\).

The report applies the theorem correctly: \(n=8\), surfaces defined over \(\mathbf Q\) and geometrically integral, and other components reduced to curves through their intersection with a conjugate.

### 1.3 Which geometric exclusion is used, and whether it is in scope

At rank five, the relation kernel has components that are torsion translates of a five-dimensional abelian subvariety. Through a physical point, threefold or fourfold components must be excluded:

| Case | Status |
|---|---|
| Fourfolds | Impossible: \(V\) lies in no proper relation subgroup. |
| (3,3): a threefold filling an abelian 3-coset | Follows from Part 1's direct (2,2) argument (refereed in `REVIEW.md`). Every abelian subvariety of \(E^9\) is isogenous to a power of \(E\), so it contains abelian surfaces through the point. |
| (3,4) | The successive-packet bound, prior written; also rewritten here in `classical/exceptional` §4, not yet refereed. I re-derived it myself (see the note below the table). |
| (3,5): no irreducible threefold through a physical point in a translate of an abelian fivefold | **Prior.** Written proof in the earlier attack, independently audited there ("The (3,5) exclusion holds on the locus through a physical point"). That audit explicitly delegates minimal translates of smaller dimension to the (3,3) and (3,4) results above. An independent rewrite is in `classical/exceptional/REPORT.md` §4; it has not been refereed in this project. I read the rewrite and found it coherent: it takes the five-coordinate cross isogeny, reduces the generic centre fibre to a product, and finishes with a Kummer derivative. I did not re-derive the product and Kummer steps. |

**How I re-derived (3,4).** Order the packets. Suppose a packet raises the ambient rank by \(\Delta>0\). If the fibre of \(Y\) were full-dimensional, a \(\Delta\)-dimensional translate would lie in the packet surface \(S\) and meet its affine chart \(S^\circ\). For \(\Delta=1\) this is excluded by the packet classification, refereed in [`reviews/nine-cell-index`](../nine-cell-index/REVIEW.md) (claim 4a). For \(\Delta=2\), \(S\) itself would be a coset, which is false (Part 1, §2). For \(\Delta=3\) it is impossible on dimension grounds. Each strict increase therefore costs one dimension, and with packet rank at most 3, \(h=4\) leaves dimension at most 2.

**Scope: correct.** The earlier statement covers arbitrary translates and any physical point. Here it is used for torsion translates cut out by integer words.

**Ranks at most four.** The report gets these from Part 1, which imports the (2,3) and (2,4) surface exclusions. That import is unnecessary. In the large-class sector, the same surface argument covers ranks at most four, needing only (3,3) and (3,4). So the rank-at-most-five bound depends on exactly one Prior statement: (3,5).

## 2. Claim 2: small class via 3-isogeny descent, \(O(Z^{131/100})\) for \(|d|\le Z^{1/160}\)

### The descent

- **The isogenies.** \(\phi:E_b\to E_{-27b}\), with \(b=16d\), is the standard 3-isogeny \((x,y)\mapsto((x^3+4b)/x^2,\ y(x^3-8b)/x^3)\), with kernel \(\{O,(0,\pm\sqrt b)\}\). I verified the map on random points. The dual has kernel \(\{O,(0,\pm\sqrt{-27b})\}\).
- **Kernels as Galois modules.** The kernels are \(\mathbf Z/3\) twisted by the quadratic characters of \(\mathbf Q(\sqrt b)\) and \(\mathbf Q(\sqrt{-3b})\). They become \(\mu_3\) over \(K_1=\mathbf Q(\sqrt{-3d})\) and \(K_2=\mathbf Q(\sqrt d)\) respectively. Correct.
- **Restriction to \(K_i\).** It is injective on these 3-torsion cohomology groups, because the extension has degree at most 2.
- **Local conditions.** Away from the places over \(6d\), both curves have good reduction and the isogeny is étale, so the image lies in \(K_i(S,3)\).
- **Rank.** It is at most the sum of the two cokernel dimensions, since \(\hat\phi\phi=[3]\).

### Selmer bound and the class-group term

For a quadratic field,
\[
\dim K(S,3)\le 2+|S|+\log_3h_K ,
\]
where the 2 covers the unit rank plus \(\mu_3\), and \(|S|\le2(2+\omega(|d|))\).

The task asked how the report treats the 3-rank of the class group. It is **not** bounded through \(\omega(d)\). It is bounded crudely by \(\log_3h_K\le\log_3|\Delta_K|\), using:

- \(h_K\le|\Delta_K|\), from Minkowski plus at most \(n\) ideals of norm \(n\);
- \(|\Delta_{K_1}|\le12|d|\) and \(|\Delta_{K_2}|\le4|d|\).

That is linear in \(U=\log|d|\), which is all the count needs. Together with \(\omega\le U/\log2\):
\[
R_d\le 12+\log_3 48+\Bigl(\tfrac4{\log2}+\tfrac2{\log3}\Bigr)U = 15.52+7.59\,U<16+8U .
\]
Correct, and valid for every \(d\). The degenerate cases \(K_i=\mathbf Q\) are covered.

### Count and exponents

- **Packing exponent.** \(4(16+8U)=32+32m\).
- **Primitive exponent.** \(\delta[1+32\log(1+2\sqrt{600/\delta})]\) equals:

  | \(\delta\) | Exponent | Bound |
  |---|---|---|
  | \(1/170\) | \(1.22208\) | \(<209/170=1.22941\) |
  | \(1/160\) | \(1.29241\) | \(<1.31\) |
  | \(1/4000\) | \(0.0646\) | \(<1/15\) |

- **Multiples.** \(\sup_x\bigl(-x+32\log(1+2\sqrt{600x})\bigr)=153.06<154\), at \(x=15.92\). This gives \(1+155\delta\), which is below \(4/3\) exactly for \(\delta<1/465\).

Other inputs:

- The height floor \(\mu\ge m/200\), the four-mark reconstruction and the lattice packing are as in Part 1 and were refereed there.
- The four-mark inverse itself belongs to `exotic/wildcard` §2, which is under separate review.

The claim is independent of all geometric exclusions. Note that \(131/100\) is for primitive grids only. With multiples, \(\delta=1/160\) gives \(Z^{1.97}\); use \(\delta\le1/500\) for a bound below \(4/3\).

## 3. Claim 3: ranks six to eight

**None of the statements below uses any Prior geometric exclusion.** At these ranks the relation loci through physical points have dimension at most 3, because \(V\) lies in no proper relation subgroup. The results count points rather than exclude components.

- **Components of dimension at most two (large class).** The same case split as in claim 1 gives \(O(Z^{\sigma+\varepsilon})\). The small class is covered by §5 at every rank. Correct.
- **Threefolds of root degree at least \(10^6\) (large class).**
  - **Projection.** A generic rational projection from \(\mathbf P^8\) to \(\mathbf P^4\), with centre disjoint from \(Y\), is finite and birational onto a hypersurface of the same degree. Heights change by \(O_Y(1)\).
  - **Auxiliary hypersurfaces.** Heath-Brown's auxiliary-hypersurface theorem (Ann. Math. 155 (2002), Theorem 14, in its standard form; I did not check Salberger's numbering "0.10") gives \(O(Z^{4/d^{1/3}+\varepsilon})\) forms. Each has bounded degree and cuts \(Y\) properly.
  - **The pieces.** Each piece has dimension at most 2 and bounded degree. It is counted uniformly: the curve theorem's constant is absolute, Salberger's constant depends only on the degree, and the minimum-degree lemma applies to any surface.
  - **Total.** \(\sigma+4/d^{1/3}=1.31904<33/25\) at \(d=10^6\). Correct. The threshold is not optimal: \(d>4.0\cdot10^5\) already beats \(4/3\), and \(d>9.3\cdot10^5\) beats \(33/25\).
- **A frame projection of dimension at most one.** Part 1 §4 gives \(O(Z^{1+\varepsilon})\) for every class. Correct.
- **Open case.** Threefold components of degree below \(10^6\) that dominate all nine frames. The report claims that such domination really occurs, and this is correct as a statement about the geometry:
  - **Exact check (`verify_part2.py`).** On the fixed-packet-shape surface, all nine frame projections have full rank, at 30 random rational points.
  - **The rank-eight threefolds.** A packet-relation threefold of generic rank 8 is a union of such surfaces, so it dominates every frame.
  - **Real points exist.** The \((3,6,7)\) control (shifts \(100,-99,-1\)) is exactly semi-magic, positive and distinct, with packet root products \((3,6,7)\) on the conic \(c(a+b)=a^2+ab+b^2\). I checked this independently.
  - **What it does not show.** It says nothing about rational points. It limits the frame-dominance method, which is how the report uses it.

**§4 (dependent packet shapes) is correct as conditional statements.**

- **Word box.** \(6\cdot2\cdot3/0.074=486.5<492\).
- **Graph degree.** \(6\cdot10^2=600\).
- **One packet.** The bin sum gives \(2-\alpha(1-2/e)\), and the threshold \(\alpha>2e/(3(e-2))\) is exact.
- **Two disjoint packets.** The reconstruction \(E_i=x_jx_k\), \((x_i,y_i,z_i)\propto(E_jE_k,E_iA_i,E_iB_i)\) was checked algebraically. The common scale is fixed by \(D\) being homogeneous of degree 2 in each triple.
- **Condition.** These savings apply only where the degree conditions hold, which is not known for specific systems.

## Findings

**(a) Clear defects.** None.

**(b) Fixable gaps and repairs.**

1. **Dependencies of the rank-five theorem.** The report names only the (3,5) exclusion. The proof also uses (3,4) and (3,3) for smaller minimal translates; the earlier audit itself delegates them. State them, with their status from §1.3 above.
2. **"Checked by the independent geometric reductions in the current exceptional-locus report."** That report has not been refereed in this project. Say "independently rewritten (unrefereed)".
3. **Ranks at most four inside the rank-five theorem.** If they come from Part 1, the (2,3) and (2,4) exclusions enter. Cover them by the large-class surface argument instead, so that (3,5) is the only Prior dependence. Then say so in the README.
4. **Cite Salberger's Theorem 0.8 with its exact hypotheses.** These are a geometrically integral surface over \(\mathbf Q\) in \(\mathbf P^n\), the complement of the lines, and the degree-4 exception. Also give the exact exponent \(\sigma=2/3+3/(2\sqrt6)\) next to the rounded \(32/25\).

**(c) Weak concerns.**

1. **Purely asymptotic.** The large-class sector starts at \(\log Z\ge 19.44\cdot170\approx3305\), and the finite menu and degrees are astronomically large. Salberger's and Heath-Brown's constants depend on those degrees. There is no effective content.
2. **Thin margin.** \(\sigma\) is within \(10^{-3}\) of \(32/25\). This is harmless, since the theorem is really \(O_\varepsilon(Z^{\sigma+\varepsilon})\).
3. **Primary source not accessed.** I could not open Salberger's text and relied on a verbatim secondary quotation. A reader with access should confirm the numbering "0.8" and "0.10".

**(d) Optional remarks.**

1. **Multiples.** Taking \(\delta=1/500\) in both sectors gives, for marked rank at most five, \(O(Z^{33/25})\) including all common multiples. The large class gives \(\sum_k (Z/k)^{\sigma+\varepsilon}\); the small class gives \(1+155/500=1.31\). The report does not claim this.
2. **The lemma is stronger than used.** It shows that a surface of degree at most 5 through a physical point dominates at most three frames.
3. **Smaller threefold threshold.** The threshold \(10^6\) could be lowered to about \(4\cdot10^5\) for a bound \(<4/3\).

## Literature

- **Surface counts.** Salberger 2023, Theorem 0.8, as above; Heath-Brown's \(B^{3/\sqrt d}\) for smooth surfaces in \(\mathbf P^3\) (Ann. Math. 2002); Andreaus 2025, a conditional improvement for \(d=4,5\).
- **Auxiliary hypersurfaces.** Heath-Brown 2002, Theorem 14.
- **3-isogeny descent for \(y^2=x^3+k\).** Standard; the report cites Bhargava–Elkies–Shnidman ([arXiv:1610.05759](https://arxiv.org/abs/1610.05759)).
- **Lattice counting.** As in Part 1 (Helfgott–Venkatesh).

I found no published count of this shape: by marked rank, across all twists. The report makes no priority claim.

## Safe statements for the README

For labelled primitive positive integral additive \(3\times3\) grids of nine distinct cubes with largest root at most \(Z\):

- **P1.** Marked rank at most five: \(O_\varepsilon(Z^{2/3+3/(2\sqrt6)+\varepsilon})\), in particular \(O(Z^{32/25})\). It depends on:
  - **Prior:** the (3,5) exclusion of the earlier attack, independently audited there and rewritten here (unrefereed);
  - **refereed here:** the (3,3) and (3,4) exclusions, the minimum-degree lemma, the height inputs, and the curve theorem;
  - **checked against a verbatim quotation:** Salberger's Theorem 0.8;
  - **under separate review:** the four-mark reconstruction and rectangle completion of `exotic/wildcard`.
- **P2.** Every rank, \(|d|\le Z^\delta\):
  - primitive: \(O_\delta\bigl((\log2Z)^{16}Z^{\delta[1+32\log(1+2\sqrt{600/\delta})]}\bigr)\);
  - with multiples: \(O\bigl((\log 2Z)^{17}Z^{1+155\delta}\bigr)\).

  In particular \(|d|\le Z^{1/160}\) gives \(O(Z^{131/100})\) for primitive grids, and \(|d|\le Z^{1/500}\) gives \(O(Z^{33/25})\) with multiples. This is independent of all geometric exclusions and supersedes Part 1 §3.
- **P3.** Ranks six to eight, for fixed \(\delta>0\) and \(|d|\ge Z^\delta\):
  - grids on relation components of dimension at most two: \(O_\varepsilon(Z^{\sigma+\varepsilon})\);
  - grids on threefold components of root degree at least \(10^6\): \(O(Z^{33/25})\);
  - grids on components with a frame projection of dimension at most one: \(O(Z^{1+\varepsilon})\), and this one holds for every class.

  None of these uses a Prior exclusion. **Open:** threefold components of degree below \(10^6\) dominating all nine frames. Such components do occur geometrically, in rank-eight packet-relation families. The unconditional bound for ranks six to eight remains \(O(Z^{4/3+\varepsilon})\).

## Replay

Run from this folder:

- `nice -n 19 python3 -B verify_part2.py`, under 1 second. It checks:
  - the exponent table and margins;
  - the 3-isogeny map and the rank-bound constants;
  - the small-class exponents and the bound for multiples;
  - the packet-word and graph-degree numbers;
  - exact Jacobian dominance of fixed-shape fibres on all nine frames;
  - the \((3,6,7)\) control.
- `exotic/rarity/part2_check.py` was rerun unchanged and prints two PASS lines.
