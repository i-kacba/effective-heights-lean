# Referee report: rarity of low marked rank and small sextic class

Report under review: [`exotic/rarity/REPORT.md`](../../exotic/rarity/REPORT.md) with `check.py`.

**Verdict: no clear defect found.** The rank-at-most-four count (claim 1), the small-class count (claim 2), the §4 rectangle criterion and the §5 remarks are correct as written proofs. Two small gaps need repair: one missing step in the rank bound, and an imprecise statement of what the earlier attack's geometric input is and how far it was refereed. Neither changes a statement.

Claim 1 has two dependence levels:

- **Rank at most 2:** self-contained here, apart from the shared height inputs.
- **Ranks 3 and 4:** conditional on two surface exclusions from the same owner's earlier cube attack (**Prior**). These are used within their scope.

Supporting checks:

- `check.py` reruns and passes.
- Every exponent was recomputed independently in this folder.
- The Binyamini–Cluckers–Kato and Voutier–Yabuta theorems were checked against the sources.
- The uniform height floor was re-certified by an independent exact replay.

I read the report, `check.py`, the background reports named in the task, the Programme B lattice lemma, the packet-rank-two height section, and the earlier attack's surface-exclusion note together with its referee report and prerequisites. I did not recompile any Lean.

## 1. Claim 1: rank at most four, \(O(Z(\log 2Z)^{94})\)

### The argument, as reconstructed

1. **Mark heights.** \(t=4u^3/D\) with \(u\le Z^4\). On \([0,Z^6]^3\) the Heron polynomial satisfies \(|D|\le 3Z^{12}\): the maximum is \(Z^{12}\) at a vertex, and the minimum is \(-3Z^{12}\). Hence \(h(t)\le 12\log Z+\log 4\). The upper comparison \(\hat h\le h(t)/6+0.36621\) then gives \(\hat h\le 2\log Z+0.5973\le 3L\), where \(L=\log 2Z\). Checked.
2. **Short exact relations.** Fix a grid of rank \(r\). Cramer's rule with Hadamard and Hermite gives \(9-r\) independent words. Each word has entries bounded by \((\gamma_r h/\mu)^{r/2}\), with \(\gamma_r\le r\). Torsion on \(y^2=x^3+16d\) has order dividing 6, so multiplying by 6 makes the relations exact. With \(\mu\ge0.074\), the bound is \(M_r=\lceil 6(41rL)^{r/2}\rceil\), since \(3/0.074=40.54\). Checked. The Lean lemma `smallRelations` formalizes the Cramer and Hadamard part, with Hermite as a named hypothesis. The torsion argument is correct; I also confirmed in PARI that the torsion order divides 6 for every sixth-power-free \(|d|\le150\).
3. **Degree of the relation loci.** \(F_q^*[O]\) is numerically the quadratic form \(qq^{\mathsf T}\). The identity \((\sum q_i^2)I-qq^{\mathsf T}=\sum_{i<j}v_{ij}v_{ij}^{\mathsf T}\), with \(v_{ij}=q_je_i-q_ie_j\), is the Lagrange identity. Every term on the right is a pullback of \([O]\) under a homomorphism, hence nef. Intersecting with powers of the ample Segre class \(A\) (Kleiman) bounds each proper cut by \(9M^2\) times the degree. The bound \(3M^2\) also holds, because \(\sum\pi_i^*[O]\le A/3\).
   - The base degree \(A_0=972\cdot55^4\) follows from Bézout. Four generic Segre hyperplanes miss the three-dimensional boundary of the graph closure, and points in the graph chart are isolated points of the intersection on the cover.
   - Every maximal component of the full cut appears in the iterated list, so its degree is covered by the bound.
   - The maximal components of dimension at most one form a Galois-stable family.
   - Root-image degrees are at most Segre degrees.

   All checked.
4. **Dimension through physical points.** The relation subgroup \(H\) has dimension \(r\), and its components are torsion translates of an abelian subvariety \(B\). The marking map has finite fibres on the chart with nonzero roots and \(D\ne0\): the abscissa inverse recovers the squared-root ratios, and there are at most 12 lifts. So a component through a physical point has the dimension of its image in \(V\). Dimension at least 2 is excluded as follows:
   - by the direct argument (§1.3 below) for \(r\le2\);
   - by the earlier exclusions (§1.2 below) for \(r=3,4\).

   Higher dimensions reduce to surfaces through the point by hyperplane slicing.
5. **Counting.** Lines in root space carry no physical point: cubes of up to four pairwise non-proportional binary forms are independent, and positivity and distinctness rule out every partial cancellation. Checked. The count applies Binyamini–Cluckers–Kato to each \(\mathbf Q\)-irreducible root-image curve of degree \(e\ge2\), with \(\sum e^2\le(\sum e)^2\), and counts zero-dimensional components by degree. The total over all relation systems is
   \[
   Z\,L^{12}\,M_r^{1+(r+4)(9-r)},
   \]
   so the power of \(L\) is \(12+\tfrac r2\bigl(1+(r+4)(9-r)\bigr)\). This equals \(12, 65/2, 55, 153/2, 94\) for \(r=0,\dots,4\). Summing over common multiples adds one more power of \(L\).

### The questions raised in the task

- **Unboundedly many relation systems.** This is handled correctly. The number of systems is \(\binom9r(2M_r+1)^{1+r(9-r)}\), which is polylogarithmic. Two features of the cited theorem make the sum work:
  - its dependence on the degree is \(d^2\), uniform in \(d\);
  - its logarithm power \(\kappa=12\) does not depend on \(d\).

  The bound \(Z L^{94}\) is therefore correct. The sum is not hiding a growing constant: the only constants are \(c(\mathbf Q,8)\) from the theorem and explicit numbers.
- **Is every point on a curve?** Only through physical points, and only given the exclusions. The expected dimension \(r-5\) is negative, so every positive-dimensional component is anomalous.
  - Curves can occur. The proof never needs to exclude them, which is its key design choice: it counts their points instead.
  - The frozen-cross curves lie in coordinate \(E^4\) translates through every physical point. They lie in a rank-four relation locus only if the five frozen marks are torsion.
  - Components of any dimension that avoid physical points are harmless. They enter only the degree budget.
  - Surfaces and threefolds through physical points are excluded, and fourfolds trivially, by the exclusions listed below.
- **Torsion.** Handled by the factor 6 (see step 2).
- **From mark heights to \(Z\).** The hard direction is never used. The count lives in root space \(\mathbf P^8\), where the naive projective height of a primitive grid is exactly its largest root. Mark heights enter only through the easy upper bound in step 1.
- **The cited curve theorem, checked at the source.** This is Binyamini–Cluckers–Kato, Theorem 1 ([arXiv:2401.03982v2](https://arxiv.org/abs/2401.03982), published in Proc. LMS, [doi:10.1112/plms.70016](https://doi.org/10.1112/plms.70016)):
  - **Statement.** For a global field \(K\) and \(n>1\), there are \(c=c(K,n)\) and an absolute \(\kappa\) such that for all \(d>0\), every irreducible algebraic curve \(C\subset\mathbf P^n_K\) of degree \(d\), and all \(H>2\), \(\#C(K,H)\le c\,d^2H^{2d_K/d}(\log H)^\kappa\). One may take \(\kappa=12\).
  - **Height.** The absolute projective multiplicative height: for \(\mathbf Q\), the maximum of the coordinates of a primitive integer vector.
  - **Irreducibility.** Irreducibility over \(K\) suffices. A \(\mathbf Q\)-irreducible but geometrically reducible curve has at most \(d^2\) rational points in any case.

  The report applies the theorem correctly: projective height, \(n=8\) (and \(n=3\) in §4), and \(e\ge2\), so \(Z^{2/e}\le Z\).

### 1.2 Exactly which earlier statement is used, and whether it is in scope

The input used is:

> No irreducible surface \(Y\subset V\) (the normalized nine-mark fourfold) contains a physical point and lies in a translate of an abelian subvariety of \(E^9\) of dimension at most four.

Here a physical point comes from a positive table of nine distinct root cubes, which matches this report's definition. The statement is assembled from three cases, by the dimension of the minimal translate:

| Minimal translate | Source | Status |
|---|---|---|
| (2,2) | Reproved directly in this report (§1.3 below) | Refereed here |
| (2,3) | The earlier successive-packet bound plus the "Latin square" argument | Prior, written. I found no independent review of it. The earlier pair-map referee only flagged that it must be cited. |
| (2,4) | The earlier pair-map argument | Prior, written; independently refereed in the earlier attack. That referee re-derived the chord and boundary steps, the transverse pole lemma and the cross-rank step, and used the packet elliptic-coset classification as stated. They state that they did **not** re-review the "fourfold geometry" input: packet dominance, six distinct rank-three hyperplanes, moving centre. |

**Scope: correct.** The earlier statement covers arbitrary translates and any physical point. This report applies it to torsion translates of a subvariety cut out by integer relations, which is a special case. For \(r\le3\), extending \(B\) to an abelian fourfold (add coordinate factors transverse to \(\operatorname{Lie}B\)) is legitimate. The earlier referee had already observed that both exclusions are general statements about \(V\), not tied to rank two.

### 1.3 Direct proof for rank at most two

The argument is correct:

- **Irreducibility of the packet surface.** The valuations at \(f_1=1\), \(f_2=1\) and \(f_1f_2=1\) form the matrix \(-2I\), which is invertible mod 3. So the degree-27 Kummer cover of the torus is irreducible.
- **The packet surface is not a coset.** Its projection to the first two factors is generically finite but has the fibre \(\{(0,1)\}\times\{(0,-1)\}\times E\) in the closure.
- **No packet has exactly one varying mark.** The product-one relation holds on the dense open part of the coset that contains the physical point.
- **The varying edges are connected.** The edge sets of \(K_{3,3}\) with no vertex of valence one: there are 49, and all have connected line graphs (replayed independently).
- **Product-one relation.** It is equivalent to \(e_2=-s^2\) after normalization, which is the packet identity already kernel-checked in this repository.

So claim 1 at rank at most 2 does not depend on the earlier geometry.

## 2. Claim 2: small class, all ranks

- **Which descent is used.** A full 2-descent over the splitting field \(K\) of \(X^3+16d\), where \(n=[K:\mathbf Q]\le6\) and \(E_d\) has full 2-torsion. It is not a descent over \(\mathbf Q\). It gives
  \[
  \operatorname{rk}E_d(\mathbf Q)\le 2\dim_{\mathbf F_2}K(S,2)-2\le 2\bigl(n+|S|+\log_2h_K\bigr)-2 ,
  \]
  with:
  - \(|S|\le6(2+\omega(|d|))\);
  - \(h_K\le|\Delta_K|^{n/2}\), from Minkowski and the count of ideals of a given norm, at most \(a^{n-1}\);
  - \(|\Delta_K|\le3^92^{16}|d|^4\), using \(9\log3+16\log2=20.98<22\). In PARI, for every sixth-power-free \(|d|\le150\), the largest ratio \(\log|\Delta_K|/\log(3^92^{16}|d|^4)\) is \(0.74\).

  Substituting gives \(232+12\,\omega(|d|)+36\log|d|\). This reaches the stated \(240+54\log|d|\) only through \(\omega(|d|)\le\log|d|/\log2\), a step the report omits (gap (b1)).
- **Lattice count.** \((1+2\rho/\lambda)^{R}\) points by packing disjoint balls, with \(\rho^2=3L_B\) and \(\lambda^2=\mu\ge(1+\log|d|)/200\). Correct. The six torsion offsets are included.
- **Height floor.** The floor \(\mu\ge m/200\) comes from \(0.074\) for \(\log|d|\le13.8\) and from Voutier–Yabuta above that.
- **Voutier–Yabuta, checked at the source** ([arXiv:1305.6560v4](https://arxiv.org/abs/1305.6560), Acta Arith. 173 (2016) 197–224), Theorem 1.2:
  - It covers sixth-power-free \(b\) and nontorsion \(P\in E_b(\mathbf Q)\).
  - Cases (a)–(d) cover every Tamagawa pattern at \(p>3\), since \(c_p\in\{1,2,3,4\}\) for \(j=0\).
  - The weakest bound is \(\tfrac1{36}\log|b|-0.2262\); for \(b<0\) the constant is \(0.2247\).
  - Their normalization is \(\hat h=\tfrac12\lim 4^{-n}h(x(2^nP))\), half of PARI's `ellheight`, which is the convention used throughout.
  - Where the bound is negative it holds trivially, so it holds for all such \(b\).
  - With \(b=16d/k^6\) one has \(|b|\ge|d|/4\), so the constant becomes \(0.2262+\log4/36=0.2647<0.27\). Correct.
- **Four-mark reconstruction.** The map from a grid to four of its marks is injective, by packet completion (the kernel-checked packet identity) and the abscissa inverse of `exotic/wildcard` §2, which is under separate review. I checked the injectivity logic. This step needs no height bound.
- **Exponents.** All of these were replayed in exact or 60-digit arithmetic:
  - \(\beta(1/4000)=0.43435<9/20\);
  - \(f(x)=x\log(1+2\sqrt{600/x})\) is increasing and concave (checked on a grid; the report's derivative argument is also correct);
  - \(\sup_x\bigl(-x+216\log(1+2\sqrt{600x})\bigr)=1238.68\), at \(x=107.79\), which is below 1243;
  - \(1+1244/4000=1311/1000\);
  - "beats \(4/3\) for \(\delta<1/3732\)" is exact, with equality at \(1/3732\).

## 3. Section 4 (ranks five to eight) and section 5

**§4 is a correct conditional reduction.** The setting is grids lying on a component, of a short relation system of any rank \(r<9\), whose projection to some \(2\times2\) rectangle has dimension at most one. Such grids number \(O(Z^{1+\varepsilon})\):

- The projected curves lie on the Fermat cubic surface and have degree at most the component's degree. A linear-projection hyperplane argument proves this.
- Lines through physical rectangles are excluded by the same binary-cube argument.
- The curve theorem in \(\mathbf P^3\), followed by the sum over integer multiples, gives \(O(Z\,\mathrm{polylog}\,Z)\) integer rectangles.
- Completion costs \(\tau(g_1)\tau(g_2)=O(Z^\varepsilon)\), by the divisor argument of `exotic/wildcard` §1, which I checked.
- For \(r\le8\) the relation systems remain polylogarithmic in number.

The hypothesis is not known to hold for any component of rank five or more, so this is a criterion, not a result about ranks 5–8. The report labels it that way.

**§5 is correct.** The Cauchy–Schwarz inequality \(2T\ge S^2/\binom\ell2-S\) and the injectivity of rectangles under distinctness are fine. The squares paragraph quotes the earlier squares results accurately: \(O(E^{3/8}(\log 2E)^{12})\), and \(o(E^{2/7})\) with a rank-two axis.

## 4. Shared height inputs

- **Comparison bounds.** \(\hat h(P)-h(t)/6\in[-0.5216,\,0.36621]\), with \(t=x^3/k\). This comes from the earlier Gram diagonal estimate, refereed in the earlier attack, and its constants were re-checked here in `reviews/sameaxis`.
  - **Numerical check (level: numerical).** 4,638 nontorsion points on \(y^2=x^3+k\), \(|k|\le600\): every `ellratpoints` point of height at most 40, and its multiples by 2 and 3. Observed range \([-0.4453,\,0.3266]\).
- **Uniform floor \(\mu>0.074\).** It follows from the lower comparison plus a finite check over \(t=n/d\) with \(|n|,d\le35\).
  - **Independent replay** (`floor_replay.py`, written from the statement, with the doubling map re-derived): every one of the 1,531 nontorsion values satisfies \(\hat h>0.07492\) after six doublings, and \(>0.07503\) after eight.
  - **The weakest case is \(t=2\).** This is \(y^2=x^3+108\), \(P=(6,18)\), sextic class \(d=432\), where PARI gives \(\hat h=0.075053\).
  - **Conclusion.** The floor holds with about 1.4% margin and is nearly sharp: the minimum nontorsion height on rational Mordell curves lies in \([0.07503,\,0.07506]\), given the comparison inequality.

## Findings

**(a) Clear defects.** None.

**(b) Fixable gaps and repairs.**

1. **§3 rank bound.** Insert \(\omega(|d|)\le\log|d|/\log2\). Without it, the substituted estimate is \(232+12\omega+36U\), not \(240+54U\).
2. **The earlier attack's input in §2, and the README row.** Replace "an independent referee for the pair-map step and the explicitly named written prerequisites" with the exact dependence chain of §1.2 above. Also say plainly that claim 1 is Prior-conditional only for ranks 3 and 4. The earlier referee did not re-review the fourfold-geometry input, and no independent review of the (2,3) argument was identified.

**(c) Weak concerns.**

1. **The floor needs the lower comparison for all rational points**, not only marks, because §3 takes the minimum over the whole Mordell–Weil lattice. The packet-rank-two report states it that way, while the referee chain I saw phrases it as a diagonal error for marks. The local analysis does not appear to use the mark structure, and the numerics support the general statement. Cite the general version explicitly.
2. **The implied constants are astronomically large and partly unquantified.** In claim 1, \(A_0^2\approx7.9\cdot10^{19}\) multiplies further explicit factors and the unquantified \(c(\mathbf Q,8)\). In claim 2 the \(\delta\)-dependent factor is about \(e^{216f'(\delta)}\approx e^{1628}\). These are density statements only. They give no finiteness, no effective cutoff, and nothing at search scale.
3. **For rank at most 2 the counts are weaker than known results.** The earlier attack already has qualitative finiteness at rank 2 and \(\log Z<1.629\cdot10^6\) at rank at most 1. The new range is ranks 3 and 4. At rank 3, the earlier attack only had finiteness of directions for \(|d|\ge Z^\varepsilon\).
4. **The small-class sector is very thin.** Typically \(|d|\) is of size \(Z^{12}\). The multiples bound \(Z^{1.311}\) is driven by the crude lattice count at primitive heights near \(e^{108(1+\log|d|)}\).

**(d) Optional remarks.**

1. **Conics are the only bottleneck in claim 1.** The cited theorem gives \(Z^{2/e}\). Excluding \(\mathbf Q\)-irreducible root-image conics through physical points in the rank-at-most-four relation loci would improve the bound to \(O(Z^{2/3}\,\mathrm{polylog})\); excluding all curves of degree below \(k\) gives \(Z^{2/k}\). This is a concrete next target.
2. **Claim 2's multiples exponent can be improved.** Split the multiples sum at primitive height \(Z^\theta\), and use the any-rank \(O(B^{4/3+\varepsilon})\) count below the split. This gives exponent \(1+402\delta\), which is \(1.1005\) at \(\delta=1/4000\) (computed in `verify_arithmetic.py`; this is the referee's sketch and is not refereed). It depends on `exotic/wildcard` §1.
3. **The admissible \(\delta\) could be enlarged.** Mordell curves have a rational 3-isogeny, so a descent over \(\mathbf Q\), together with Kabatiansky–Levenshtein packing as in Helfgott–Venkatesh, should cut the rank coefficient 54 and the packing base substantially. Not carried out.
4. **Cosmetic.** \(9M^2\) can be \(3M^2\).

## Literature

I found no published statement of this shape: counting solutions across a family of twists, sorted by the rank of a fixed set of marked sections, with a \(Z\,\mathrm{polylog}\) bound. The same owner's earlier squares attack has the direct analogue, \(o(E^{2/7})\) with a rank-two marked axis, obtained from the same curve-counting theorem with the same \((\log)^{12}\). The ingredients are standard:

- **Relation bounds at specializations** from height lower bounds and geometry of numbers: Masser, *Trans. AMS* 311 (1989). This is the Cramer step.
- **Degree-uniform curve counting:** Binyamini–Cluckers–Kato, above, refining Bombieri–Pila, Heath-Brown and Salberger.
- **Counting Mordell–Weil lattice points of bounded height** with Lang-type lower bounds, descent rank bounds in terms of \(\omega\) and class groups, and packing. This is exactly the mechanism of §3: Helfgott–Venkatesh, [JAMS 19 (2006) 527–550](https://www.ams.org/journals/jams/2006-19-03/S0894-0347-06-00515-7/S0894-0347-06-00515-7.pdf), and later work such as [arXiv:2311.11266](https://arxiv.org/abs/2311.11266).
- **Uniform Mordell–Lang**, a different regime: a fixed variety and a subgroup of rank \(\rho\), with bounds \(c^{1+\rho}\). See Dimitrov–Gao–Habegger ([arXiv:2001.10276](https://arxiv.org/abs/2001.10276)), Kühne ([arXiv:2101.10272](https://arxiv.org/abs/2101.10272)) and Gao–Ge–Kühne. The earlier attack's fixed-class theorem uses this.

The report makes no novelty claim, which is appropriate.

## Verdict per claim and safe statements

| Claim | Verdict | Level |
|---|---|---|
| 1, rank \(\le2\) | Correct | Written proof, refereed here. Conditional on the height inputs (Prior, refereed there and re-checked here). |
| 1, ranks 3–4 | Correct given the earlier exclusions | Refereed here **modulo Prior** (2,3) and (2,4) exclusions |
| 1, large class \(|d|\ge Z^\delta\) | Correct | As claim 1 |
| 2, small class | Correct after repair (b1) | Refereed here. Depends on Voutier–Yabuta (checked), the height inputs, and the four-mark reconstruction from `exotic/wildcard` §2 (under review). |
| §4 | Correct as a conditional reduction | Refereed here. Depends on the `exotic/wildcard` §1 divisor completion. |
| §5 | Correct remarks | — |

Safe statements, for labelled primitive positive integral additive \(3\times3\) grids of nine distinct cubes with largest root at most \(Z\), \(L=\log 2Z\):

- **S1.** Marked rank at most 2: \(O(ZL^{55})\), and \(O(ZL^{56})\) with all common multiples. Depends on the height inputs, the cited curve theorem and the abscissa inverse.
- **S2.** Marked rank at most 4: \(O(ZL^{94})\), and \(O(ZL^{95})\) with multiples. At rank 3 alone the power is \(L^{153/2}\). This additionally depends on the Prior surface exclusions in translates of dimension 3 and 4 through physical points.
- **S3.** For fixed \(\delta>0\), marked rank at most 4 and \(|d|\ge Z^\delta\): \(O_\delta(ZL^{12})\). With multiples, keeping the ambient cutoff, \(O_\delta(ZL^{13})\). Same dependence as S2.
- **S4.** Any rank with \(|d|\le Z^\delta\): primitive grids number \(O_\delta(L^{372}Z^{\beta(\delta)})\), where \(\beta(\delta)=\delta[1+216\log(1+2\sqrt{600/\delta})]\); with multiples, \(O(L^{373}Z^{1+1244\delta})\). At \(\delta=1/4000\) these are \(O(Z^{9/20}L^{372})\) and \(O(Z^{1311/1000}L^{373})\). Independent of the surface exclusions.
- **S5.** §4: grids covered by a relation-system component whose projection to some \(2\times2\) rectangle has dimension at most one number \(O_\varepsilon(Z^{1+\varepsilon})\).

## Replay

Run from this folder:

- `nice -n 19 python3 -B verify_arithmetic.py`: all exponents and inequalities in §1–§3, the Lagrange identity, the \(|D|\) bound, the \(K_{3,3}\) support and line-graph check, the Cayley identity, and the optional multiples computation. Takes a few seconds.
- `nice -n 19 python3 -B floor_replay.py`: exact replay of the 0.074 floor with six doublings, in about 3 seconds. Calling `main(8)` takes about 6 minutes.
- `nice -n 19 gp -q height_sanity.gp` (PARI/GP 2.17): numerical comparison interval and minimum height on Mordell curves, torsion orders, and the splitting-field discriminant bound. Under 1 second.
- `exotic/rarity/check.py` was rerun unchanged and prints PASS.
