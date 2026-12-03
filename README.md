# effective-heights-lean

**Beyond the complementary-dimension barrier: effective height bounds on twisted powers of elliptic
curves.** Developed with Lean 4 verification from the first day. Test cases: 3×3 semi-magic squares of
cubes and 3×3 magic squares of squares.

Started 3 Dec 2026. This is a live attack log, not a finished paper: the status table below is the
authoritative summary and is updated as work lands.

Credit: [@i-kacba](https://github.com/i-kacba) (owner); work done by AI agents under his direction.
License: Apache-2.0.

## Goal

The goal is **not** to solve a magic square. It is a general, unconditional theorem of arithmetic geometry
about families of twists of a CM elliptic curve with marked sections.

Setting. Let `E` be an elliptic curve with complex multiplication and `V ⊂ E^n` an irreducible subvariety.
A point of `V` whose `n` coordinates span an `End(E)`-module of rank `r` lies in an algebraic subgroup of
codimension `n − r`. Bounded height on the complement of the anomalous locus is known qualitatively
(Habegger, Rémond, Bombieri–Masser–Zannier, Maurin) and explicitly in some cases (Viada and coauthors).
Canonical heights are invariant under twisting, so a bound over the algebraic closure applies to every
twist at once; this is how such statements reach Diophantine problems in which every solution lives on its
own twist.

The range of these theorems is governed by the **sharp anomalous index** `s0` of the embedding (the least
`s` for which the complement of the `s`-anomalous locus is non-empty), not by `dim V`: they reach rank at
most `n − s0`. For the nine cell points of a square of cubes (`n = 9`, `dim V = 4`) the index is `6`, not
`4`, so the classical range is rank at most 3.

The work is organised in stages:

- **Stage 0 — facts first.** Recompute the anomalous index of every embedding used (nine cells, gap
  curves, their join, the surface of the squares problem); referee the count of independent marks.
- **Stage I — explicit bounds inside the classical range** (rank ≤ 3 for the cells), with constants small
  enough to be compared with published exhaustive searches.
- **Stage II — the barrier** (ranks 4, 5, 6 for the cells). Over the algebraic closure heights are
  unbounded here, so any result must use rationality. Programme A: fix a saturated lattice `R` of
  relations among the marks and classify the components of the corresponding locus (for a fixed `R`,
  Faltings gives finiteness of rational points only on curve components of genus ≥ 2 on the original
  variety; components of higher dimension or lower genus have to be treated separately). Programme B: bound the coefficients of `R` uniformly for rational points, from
  geometry of numbers and Lang-type lower bounds for heights on one twist.
- **Stage III — the general theorem.** A specialisation theorem for families of twists of a CM curve with
  marked sections: relations among the specialised sections at a rational point are bounded in terms of
  (height of the point) / (log of the twist class), with absolute constants.

### Scope, stated plainly

Nothing here reaches "generic" squares, in which all marks are independent; for those the missing tool is
a Vojta-type inequality with truncated counting functions. A complete success would show that every square
of height above an explicit bound has high rank. Dead ends are recorded in
[`docs/ATTACK_LOG.md`](docs/ATTACK_LOG.md), one sentence each.

## Status

Levels of evidence, strongest first:

1. **Lean** — kernel-checked, no `sorry`, axioms limited to `propext`, `Classical.choice`, `Quot.sound`.
2. **Lean mod H** — kernel-checked modulo explicitly named hypotheses (deep inputs such as Néron–Tate
   heights or Mordell–Weil are never hidden; each result carries a `#print axioms` audit).
3. **Refereed** — written proof, checked by an independent agent *of this attack*.
4. **Prior** — stated in the same owner's earlier attacks; where it was refereed there, this is said, but
   it does not count as refereed here until re-checked.
5. **Numerical** — checked numerically only. A numerically observed bound is never promoted to a proven one.
6. **Conditional** — depends on a stated conjecture.
7. **Open**.

The column `s0` says whether the statement depends on an anomalous index and whether that index has been
recomputed here.

| Stage | Statement | Level | `s0` | Where |
|---|---|---|---|---|
| 0 | The nine-cell image of the fourfold of squares of cubes in `E^9` has degree 472,392 (product polarisation), trivial stabiliser, and anomalous index `6`: through every physical point passes a frozen-cross curve (genus 82, abelian span 4), and through a very general point the minimal coset dimensions for subvarieties of dimension 1, 2, 3, 4 are 4, 6, 8, 9. Classical range: rank ≤ 3 | Prior claim; proved again here independently (written proof, exact certificates); referee in progress | — | [`classical/geometry/`](classical/geometry/REPORT.md), `reviews/nine-cell-index/` |
| 0 | The packet surface (one transversal) in `E^3` has degree 18 and anomalous index `2` (classical range: rank ≤ 1); its anomalous curves at index 2 are 6 coordinate lines and 9 degree-two graphs, all on the boundary | Written here; referee in progress | — | [`classical/geometry/`](classical/geometry/REPORT.md), `reviews/nine-cell-index/` |
| 0 | Anomalous index `10` for the eighteen gap marks and also for the 27 marks with the nine cells (joint rank ≤ 8, resp. ≤ 17, on the open set at index 10); index `16` for the 35 Fermat maps of the gap covers, for the 44 maps with the cells, and for the full system of 50 maps on the joint Kummer cover, whose Albanese variety is isogenous to `E^50` (joint rank ≤ 34 there). Six mixed marks on `y² = x³ + 16DG²`, one per gap. Every physical square lies on a frozen-label curve and is excluded at every index below `s0`; at `s0` membership of physical squares in the open set is undecided | **Refereed** (correct as statements about a generic point; referee from another model family; the value 10 of the earlier attack is confirmed) | — | [`stage0/gap-index/`](stage0/gap-index/REPORT.md), [`reviews/gap-index/`](reviews/gap-index/REVIEW.md) |
| 0 | The six-mark surface `T ⊂ E^6` of magic squares of squares (`E: y² = x³ − x`) has anomalous index `2`: every surjection from `E^6` to an abelian surface is dominant on `T`. Bounded height (qualitative) on the open set at index 2 for joint Gaussian rank ≤ 4, which includes both axes of rank two; whether physical boards lie in that open set is open | **Refereed** (written here by two agents independently; referee from another model family: correct, wording repaired) | — | [`reviews/squares-index/`](reviews/squares-index/REVIEW.md), `squares/` |
| 0 | The grid curve has exactly nine independent sections over the function field of the variety (geometric Eisenstein rank 9; the nine cell sections are an integral basis over `Q(X)`, of index `3^5` over `C(X)`); the Albanese varieties of the gap covers contain the Fermat cubic with multiplicities 3, 6, 13, 35 | Prior; **Refereed** here: correct as stated | — | [`reviews/multiplicity/`](reviews/multiplicity/REVIEW.md) |
| I | Packet identities over any commutative ring: the three marks of a line lie on `y² = x³ + 16D`; `y_a y_b + y_a y_c + y_b y_c = −16D`; the Fermat cubic restricted to the line has discriminant `−27c⁶D` | **Lean** | no | [`EffectiveHeights/INDEX.md`](EffectiveHeights/INDEX.md) |
| I | Finite places: for every multiplicative valuation the minimal depth of the three marks of a packet is attained at least twice (`16D ≠ 0`) | **Lean** | no | [`EffectiveHeights/INDEX.md`](EffectiveHeights/INDEX.md) |
| I | Nine-cell patterns: kernel enumeration of the 512 subsets of the grid; at any valuation the cells of an additive cube grid above the minimal depth form the empty set, part of a row or column, a transversal, or a corner with the opposite 2×2 block; the corner may be absent from the union of transversal excess supports | **Lean** | no | [`EffectiveHeights/INDEX.md`](EffectiveHeights/INDEX.md) |
| I | Common specification of the complete 9×9 Gram formula: all 45 entries, the corrected relation to the naive height, eight named hypotheses with constants, sources and status; a standalone Lean hypothesis bundle (`GramHypotheses`) with first consequences (positive definiteness of every transversal's Gram form when `K ≥ 6`, `X_i ≤ K/20`) | Specification written here; the Lean file checks standalone and awaits integration into the library | no | [`classical/gram-spec/`](classical/gram-spec/SPEC.md) |
| I | Transversal Gram formula: Néron–Tate pairings of the three marks of a line as sums of local terms with uniform error | Prior (refereed there) | no | — |
| I | Same-axis pairings, completing the 9×9 Gram matrix: `2⟨Z,Z'⟩ = −(2/3)B_1 + (1/3)B_ω + A_2 + A_3 + A_∞ + R`, `−0.695 < R < 0.592`; `λ_min(H) ≥ −10.932` for the matrix `H` of main terms | Prior; **Refereed** here: correct, with one clarification of the local data at 2 and 3 | no | [`reviews/sameaxis/`](reviews/sameaxis/REVIEW.md) |
| I | Rank 1: up to permutation and common sign, `(1,−2,−3)` (class 432, not physical) is the only primitive scalene line whose three non-torsion marks span rank one; hence rank ≥ 2 for every square of distinct positive cubes. Non-scalene cyclic packets exist (e.g. `(1,1,2)`) | Prior (refereed there) | no | [`reviews/prior-cubes-vectors/DIGEST.md`](reviews/prior-cubes-vectors/DIGEST.md) |
| I | Rank-1 theorem in Lean, standalone files: the list of 457 index words, the normalisation, the exclusion of the order-three orbit and a finite height-floor certificate are kernel-checked; the classification is derived from two named hypothesis bundles: the height inputs, and elementary elimination steps (pure words, shifted words via the exact sieve) that are NOT yet formalised | Lean (standalone) for the finite parts; classification modulo named hypotheses, part of which are elementary and unproved | no | [`classical/rank-one/`](classical/rank-one/PROOF.md) |
| I | Rank-one points of the packet surface on the physical chart: `ĥ < 2·10^56` in Viada's normalisation (her explicit approximation by translates, absence of elliptic cosets, a Chow-height bound) | Written here (estimate; referee in progress) | index 2: referee in progress | [`classical/geometry/`](classical/geometry/REPORT.md) |
| I | Two parallel packets of rank ≤ 1 (in particular marked rank ≤ 1): `log Z < 1,629,000` for the largest primitive root `Z` (Chow-height route; effective, far above any search range) | Prior | no | [`docs/prior-work-cubes.md`](docs/prior-work-cubes.md) |
| I | Squares of marked rank exactly two form a finite set (qualitative: Habegger, offset descent, Faltings) | Prior (written; geometric steps refereed there, sublemmas kernel-checked there) | index 6 and 7: replayed by our reviewer, independent recomputation in progress | [`docs/prior-work-cubes.md`](docs/prior-work-cubes.md) |
| I | Rank criteria from the Gram formula for positive grids with distinct roots and `D ≠ 0`: `K ≥ 6` and `max X_i ≤ K/20` force rank ≥ 3; with `K ≥ 14` and `K_fg ≥ 19K/20` they force rank ≥ 4 (`K` common depth, `X_i` excesses, `K_fg` formal-group part) | **Refereed** (correct with one repair: the floor `K_fg − 0.354` must be stated explicitly for sums and differences of two cells on one axis; its proof covers them). Conditional on three prior statements: the diagonal interval, the transversal error interval, that floor | no | [`exotic/wildcard/`](exotic/wildcard/REPORT.md), [`reviews/wildcard/`](reviews/wildcard/REVIEW.md) |
| I | Ranks 2 and 3, any twist class: an explicit form of Habegger's argument for the nine-mark fourfold (closed formula for the intersection numbers of pull-backs from character orthogonality; sharp Siu margins `4/37` at index 6 and `7/44` at index 7, vanishing at index 5 on the frozen cross; rounding of an annihilator frame; arithmetic Siu) gives `log Z < 3.86·10^9` for rank ≤ 3 and `log Z < 3.32·10^9` for rank ≤ 2 on a dense open set whose complement is not explicit. For coordinate orbits explicit sections with boundary support give `2 log Z < 21` (index 6) and `< 17.3` (index 7), below the search range 27.6; these orbits correspond to special relation lattices, not to a general square. Comparable explicit sections for mixed matrices are missing | Written here; referee queued (the passage from the asymptotic arithmetic Siu theorem to explicit numbers is the point to check) | index 6: recomputed, referee in progress | [`classical/explicit-habegger/`](classical/explicit-habegger/REPORT.md), [`PART2`](classical/explicit-habegger/PART2.md), `reviews/explicit-habegger/` |
| I | Rank 2, large class, isolated points: if `log|d| ≥ (1/10) log Z` and the marked point is isolated in its minimal torsion coset (this contains the whole ordinary locus at index 7), then `log Z < 2.679·10^25`. Rank 3 analogue: `2.430·10^30` | **Refereed** (no defect; conditional on prior geometric results of the earlier attack) | index 7 (prior) | [`classical/rank2-effective/`](classical/rank2-effective/REPORT.md), [`reviews/rank2-effective/`](reviews/rank2-effective/REVIEW.md) |
| I | Rank 2, large class, all points: every primitive positive square of nine distinct cubes of marked rank two with `log|d| ≥ (1/10) log Z` has `log Z < 10^95` and `log|d| < 10^94` (the non-isolated points lie on matching curves with a free scalar action; the quantitative Chevalley–Weil theorem of Bilu–Strambi–Surroca bounds a root discriminant, hence the class, and in this sector that bounds the height; no effective Faltings is needed). The referee's own recomputation gives `log Z < 10^90.6` | **Refereed** (correct as stated; conditional on one prior theorem, the free scalar action, refereed only in the earlier attack). Small classes remain open | index 7 (prior) | [`classical/rank2-effective/PART2.md`](classical/rank2-effective/PART2.md), [`reviews/rank2-effective/`](reviews/rank2-effective/REVIEW-PART2.md) |
| I | Rank 2, exact exclusion in a bounded range: there is no positive rational square of nine distinct cubes of rank two whose marks generate a torsion-free group, with largest pair determinant `Δ ≤ 3` and all primitive packet relations of coefficients ≤ 2 in absolute value (452 lattice configurations reduce to six, all leading to one equation `(2q⁷ − 1)³ = q⁴(2 − q⁷)³` with no admissible root in a quadratic field). Also: no square in which all packet relations are exact with coefficients ≤ 1. The range covering the favourable sector of Programme B is 112; that search, the torsion case and triple intersections are open | Written here; exact computations with scripts; referee in progress | not used | [`classical/coupled-packets/`](classical/coupled-packets/REPORT.md), `reviews/coupled-packets/` |
| I | Rank 2 by the Gram route, sector: if at the largest local gap of depths two independent preferred sums can be chosen at every relevant place, the largest canonical height of a cell is below 600,000 (`2 log Z < 14,400,018`); the case of exact proportionalities has no bound. All solutions of the leading-order model with constant rows are `(e, e, e+f)` and `(0, e, f)`; both are excluded for actual squares (torsion and distinctness arguments) | Written here; referee in progress | index 6 or 7 not used | [`classical/gram-cone/`](classical/gram-cone/REPORT.md), `reviews/gram-cone/` |
| I | Rank 2: explicit height bound for all squares | Open. The leading-order Gram model of the earlier attack has exact rank-two solutions passing all of its 10,035 inequalities, so no infeasibility certificate exists (found here, confirmed in exact arithmetic by the referee of the prior report, who also showed its Theorem 5 needs a non-identity hypothesis); the missing constraints are a common relation kernel for all words and floors for combinations with non-unit Eisenstein coefficients. The prior report's gap principle, dichotomy, mixed-place bound and mod-72 quantisation stand | index 6: recomputed, referee in progress | `classical/gram-cone/`, `classical/rank2-effective/`, [`reviews/gramrank2/`](reviews/gramrank2/REVIEW.md) |
| I | Rank 3, large class (`log|d| ≥ (1/10) log Z`): `log Z < 2.430·10^30` at isolated points (the whole ordinary locus at index 6); `log Z < 10^130` on exceptional curves with a free scalar action, `10^102` on curves of span two (their stabiliser is trivial). Open: an explicit finite catalogue of ramified curves of span three with small root degree, where a uniform bound may even fail (a test on a rational conic is described) | Written here, on top of prior results; not yet refereed | index 6: recomputed, referee in progress | [`classical/rank3-effective/`](classical/rank3-effective/REPORT.md) |
| I | Rank 3: explicit height bound for squares | Open. The leading-order Gram model has an explicit rank-three family satisfying every inequality; the cone of its 229 pattern matrices contains the all-ones matrix. In the large-class range the isolated-intersection argument gives `log Z < 2.430·10^30` | index 6: recomputed, referee in progress | `classical/gram-cone/`, `classical/rank2-effective/` |
| I | The exceptional sets `Z_6`, `Z_7` of the nine-mark fourfold as exact finite unions of closed fibre-dimension loci (Rémond); every maximal anomalous subvariety has Segre degree ≤ `25,509,168^1,110,916`. Outside `Z_6` (resp. `Z_7`) the height of squares of rank ≤ 3 (resp. ≤ 2) is bounded (Habegger; not explicit). On the physical chart only curves of abelian span 2 or 3 survive at index 6 and only curves of span 2 at index 7, on which all nine coordinates vary. No individual exceptional curve has been computed; the list is far too large to enumerate as it stands | Written here (partly on two prior geometric lemmas); referee queued | index 6: referee in progress | [`classical/exceptional/`](classical/exceptional/REPORT.md), `reviews/exceptional/` |
| I | Rank-2 packets: positive scalene packets of rank two have unbounded height even for a fixed relation (four families with an exact relation, e.g. `a + b = c ⇒ P_a + P_b = 2P_c` and the conic `c(a+b) = a² + ab + b² ⇒ P_a + P_b = P_c`, and two modulo torsion, one of them a genus-one curve `Y² = X³ − 48` with infinitely many positive packets); classification of the relation curves for `‖λ‖_∞ ≤ 2`; degree `‖λ‖₂² − 1` and genus ≤ `1 + 9‖λ‖₂²`; `‖λ‖₂ ≤ √3(log H + 0.63445)/μ₀`; exact ranks of all 14,442 lines with `H ≤ 30` | Written here; referee in progress | no | [`classical/packet-rank2/`](classical/packet-rank2/REPORT.md) |
| II | The barrier is real: on the nine-mark fourfold over the algebraic closure the height is unbounded at each exact rank 4, 5 and 6 (explicit monomial curves; repeated entries allowed, so this says nothing about positive distinct rational squares) | Written here; referee in progress | — | [`literature/bounded-height/`](literature/bounded-height/REPORT.md) |
| II | Rarity across the barrier, for all twists at once: primitive positive grids of nine distinct cubes with roots ≤ `Z` and marked rank ≤ 4 number `O(Z (log 2Z)^94)`; with rank ≤ 5, `O(Z^{32/25})` (a relation surface dominating all nine 2×2 frames has degree ≥ 6; Salberger). For every rank the small-class sector `|d| ≤ Z^{1/160}` contains `O(Z^{131/100})` primitive grids (3-isogeny descent). Compare `O(Z^{4/3+ε})` for all grids. Ranks 6–8: saving on all components except threefolds of degree < `10^6` dominating every frame (open) | Written here (ranks 3–5 use prior geometric exclusions); referee in progress | no | [`exotic/rarity/`](exotic/rarity/REPORT.md), [`PART2`](exotic/rarity/PART2.md), `reviews/rarity/` |
| II | Programme A, relation loci `W_R`: the frozen-cross curve has genus 82 on the original variety; no frozen cross is a component of a homogeneous `W_R` through a physical rational point when rank `R ≥ 4` (conditional on three prior results); each of the six positive packet-level families imposed on one transversal gives an irreducible threefold of generic rank 8; three compatible conic relations (rank `R = 3`) define a curve with nine distinct cells in characteristic zero (smooth witness modulo 23, lifted; its positivity, genus and field of definition are unknown, and the same locus contains a rational curve of repeated-value grids); all 227 archived eight-cube grids have rank 9 over their real cubic fields (633 certificates replayed). Open: the physical curves for rank `R = 5`, exclusion of genus 0 and 1 for rank `R = 3` | **Refereed** (five claims correct; one index slip in the rank-5 example and two script bugs to repair; referee from another model family). Identities kernel-checked | — | [`barrier/programme-a/`](barrier/programme-a/REPORT.md), [`reviews/programme-a/`](reviews/programme-a/REVIEW.md) |
| II | Programme B: for the primitive packet of maximal `H` put `L = log|d|`, `F` = log of the gcd of the square roots of the denominators of the nine abscissae on `E_d`, `S = log s − F`, `ρ = (1/6)log(H⁶/|D|)`, `T = max(1, L/6, F)`. If `S ≤ T` and `ρ ≤ T` then `h/μ < 97`, and the saturated relation lattice of the nine marks has an integral basis with coefficients at most 18,818 (rank 4), 262,104 (rank 5), 4,215,456 (rank 6). Inputs: `μ > (log|d|)/36 − 0.265` (Voutier–Yabuta, checked at the source), `h ≤ log H + 0.635`, and the uniform floor `0.074` of the earlier attack, on which the constant 97 depends. Both exceptional sectors are known to occur only for degenerate squares with repeated entries | **Refereed** (correct line by line; referee from another model family); independent-relation version kernel-checked with Hermite's bound as named hypothesis | no | [`barrier/programme-b/`](barrier/programme-b/REPORT.md), [`reviews/programme-b/`](reviews/programme-b/REVIEW.md) |
| II | Consequence for marked rank ≤ 4 in that sector: the squares lie on finitely many curves and points of explicit schemes. Conditional on the earlier attack's exclusion of surfaces (prior; one of its five inputs was not re-reviewed even there). This is NOT finiteness of squares: that needs genus ≥ 2 on the original model. Nothing is shown for ranks 5–6 or in the exceptional sectors | Logic refereed; conditional on a prior result | — | [`barrier/programme-b/`](barrier/programme-b/REPORT.md), [`reviews/programme-b/`](reviews/programme-b/REVIEW.md) |
| — | Counting: ordered additive `k × l` grids of pairwise distinct positive cubes with roots ≤ `Z` number `O(Z^{4/3+ε})`, for every rank (Heath-Brown's bound for `a³+d³=b³+c³` off its rational lines, plus a divisor argument); in particular 3×3 semi-magic squares of nine distinct positive cubes. An elementary corollary; no prior statement of it was found. Also: a complete search for squares on a fixed twist from a list of marks, in `O(N⁴)` operations | **Refereed** (correct as stated; referee from another model family) | no | [`exotic/wildcard/`](exotic/wildcard/REPORT.md), [`reviews/wildcard/`](reviews/wildcard/REVIEW.md) |
| — | Any rank: on every fixed rational plane of additive values on which four distinct cell lines are concurrent there are only finitely many primitive positive grids of nine distinct cubes (projection to a fixed curve of genus ten defined over `Q`, Faltings twice; ineffective, and plane by plane: every square lies on infinitely many such planes, so there is no uniformity). Every line, plane and hyperplane through the positive chamber has cube-cover components of general type. The method (a variety over a curve of genus ≥ 2) is standard; the statement generalises a one-plane argument of the earlier attack | **Refereed** (correct as stated; small repairs to two side remarks; referee from another model family) | no | [`exotic/generic/`](exotic/generic/REPORT.md), [`reviews/generic/`](reviews/generic/REVIEW.md) |
| — | Exotic, negative: the type at a prime cannot be read from symbols with rational arguments, nor from any fixed finite family of cubic Hilbert symbols of functions on the root variety over `Q(ω)`; there is no mod-2 or mod-3 law for the per-place phase count on Eisenstein grids that depends only on data unchanged by rephasing a root (explicit grid: 20, 61 or 45 non-trivial phases with the same cube values). The local Gram matrix is not a graph Laplacian. NOT excluded: any law for positive distinct rational grids, root-number or Selmer-parity laws over `Q`, 3-descent images of individual marks. By-product: an atlas of 12,894 local depth strata | **Refereed** (correct within this narrower scope; three small repairs) | no | [`exotic/tropical/`](exotic/tropical/REPORT.md), [`exotic/reciprocity/`](exotic/reciprocity/REPORT.md), [`reviews/reciprocity/`](reviews/reciprocity/REVIEW.md) |
| — | Any rank, non-linear loci: an explicit irreducible non-linear threefold of additive values carrying only finitely many primitive positive grids of nine distinct cubes (through a genus-ten curve with exactly one rational point, then a genus-four curve); a second non-linear threefold that meets the positive real chamber and carries NO such grid, by Fermat's theorem for exponent three; a class of linear threefolds with finite physical rational locus. On every value plane with nine distinct cell lines and no triple point the root surface has no rational curve and at most three elliptic value images (degree ≤ 54 over `Q`) | Written here; referee in progress | no | [`exotic/fibrations/`](exotic/fibrations/REPORT.md), `reviews/fibrations/` |
| — | Exotic, parity: if the marks span rank ≥ 2 and the root number is −1, the `p^∞`-Selmer corank is ≥ 3 (unconditional; Mordell–Weil rank ≥ 3 if Sha is finite). This gives no exclusion: every signed sextic class has local realisations of a full grid with either sign; the three open classes 68, 181, 199 have root number +1 and rank 2; for squares of squares all 36 pairs of axis classes modulo 8 and all 16 sign patterns occur 2-adically, and the steps `16·65`, `16·226` give a system soluble at every place with all four curves of rank exactly 2 (existence of a common rational centre open) | Written here; not yet refereed | no | [`exotic/parity/`](exotic/parity/REPORT.md) |
| III | Local Gram identity on the cyclic cover for marks on twists of a fixed CM curve (sextic, quartic, quadratic twists): the canonical height on every twist equals the naive height of the invariant coordinate `t` over `2q` up to an error depending only on the fixed curve; one formal computation gives both pairs of cube coefficients, `(2, −1)` on a transversal and `(−2/3, 1/3)` on a common axis. The earlier attack's exact identity for `K + ΣX_i` is false (a real-place term is missing; it fails on 1,698 of 18,632 small triples); the correct statement is the interval `[log H − (log 8)/6, log H + (log 5)/6]`, with both ends attained | **Refereed** (correct; referee from another model family) | no | [`general/gram-formula/`](general/gram-formula/REPORT.md), [`reviews/general/`](reviews/general/REVIEW.md) |
| III | Lang-type lower bounds over `Q` on the three twist families, elementary and uniform: `ĥ ≥ c·log|d| − c'` with `c = 1/36` (sextic), `1/16` (quartic), `1/8` (quadratic) and explicit `c'`. Weaker than Voutier–Yabuta, which imply them for sextic and quartic twists; the point is the uniform elementary proof | **Refereed** (correct) | no | [`general/gram-formula/`](general/gram-formula/REPORT.md), [`reviews/general/`](reviews/general/REVIEW.md) |
| III | Pointwise specialisation theorem: if `n` specialised sections span rank `r`, have heights ≤ `H`, and every non-torsion point of the group they generate has height ≥ `M > 0`, there are `n − r` independent relations modulo torsion with coefficients ≤ `(γ_r H/M)^{r/2}`; versions for a basis of the relation lattice and for exact relations. The argument is the classical Masser-type lattice lemma; no priority is claimed (Masser 1989 itself could not be consulted). Complete example: on `(t⁶+1)y² = x³+1` the sections `(t², 1)` and `(t⁻², t⁻³)` are dependent exactly at `t = ±1` among non-zero rational `t` | **Refereed** (correct); lattice lemma also kernel-checked with Hermite's bound as named hypothesis | no | [`general/gram-formula/`](general/gram-formula/REPORT.md), [`reviews/general/`](reviews/general/REVIEW.md), `barrier/programme-b/` |
| III | General theorem for the three twist families over any fixed number field: if the map from the base to the invariant coordinates of the sections has finite fibres of bounded size, then for every `η > 0` there is a computable finite union `Z` of proper closed relation loci, of explicitly bounded degree, such that all rational points at which the sections become dependent lie in `Z` or in an exceptional set with `O(T^η)` points of height ≤ `T` (claimed thin in Serre's sense). Applications: two representations of an integer as a sum of two cubes are independent when `h ≥ 192` and `log|d| ≥ 3h/2`; for two rational right triangles of equal area, `h ≥ 16` and `log|d| ≥ h` reduce dependence to four explicit equalities | Written here; twist-class identities kernel-checked standalone; referee in progress | no | [`general/theorem/`](general/theorem/THEOREM.md), `reviews/general-theorem/` |
| III | Limits of any such theorem: for arbitrary bases the dichotomy "finitely many loci plus a negligible set" is false (an explicit family where, after removing any finite list of proper subvarieties, the dependent points keep positive lower density), and the set of points of small twist class need not be thin | Written here; referee in progress | no | [`general/theorem/`](general/theorem/THEOREM.md) |
| I | Magic squares of squares: each axis has marked rank 2 or 3 (Heard); the three marks of an axis are independent when `2e² ≤ K_n^7`; relations of coefficient sizes `(1,2,3)`, `(1,2,5)`, `(3,4,5)` are excluded at every height | Prior (written, with kernel-checked inputs there) | no | [`docs/prior-work-squares.md`](docs/prior-work-squares.md) |
| I | Magic squares of squares: Gram formula for the axis marks; at an odd prime the off-diagonal term of `2⟨P_i,P_j⟩` on one axis has absolute value exactly the common pole depth on the opposite axis, with explicit signs, dyadic and real terms | Written here; validated numerically on 2,868 pairs (residual below `3.2·10^-69`); referee in progress | no | [`squares/`](squares/REPORT.md) |
| I | Magic squares of squares, anomalous curves: every anomalous curve of the six-mark surface satisfies `[C:B]·deg B ≤ 160` and is detected by two Gaussian relations with coefficients of modulus ≤ `80⁴`; two anomalous quartics found so far, one through the positive real locus (`3r⁴ − 6r²(t²+1) − (t²−1)² = 0`) on which a parity argument excludes primitive rational boards; the eight-mark model also has index 2 (joint Gaussian rank ≤ 6) | Written here; exact computations with script; referee in progress | index 2: refereed | [`squares/exceptional/`](squares/exceptional/REPORT.md), `reviews/squares-exceptional/` |
| I | Magic squares of squares, both axes of rank two: a uniform bound `log e ≤ B` off the anomalous curves exists in certified form but is of tower type (`2^(2^(10·2^65536))`), far beyond any search; 561 orbits of approximating matrices (465 reachable); for the coordinate-pair orbit an explicit boundary-supported section gives `log e ≤ (47/46) log 2`, which excludes that orbit. Anomalous curves: degree of the plane image ≤ 80 (≤ 40 for two disjoint relations); complete list reduced to 16,575 elimination systems, not yet run | Written here; referee in progress | index 2: refereed | [`squares/exceptional/`](squares/exceptional/REPORT.md), [`PART2`](squares/exceptional/PART2.md), `squares/effective/` |

Nothing in this repository is claimed as proven by this attack yet.

## Formal results (Lean)

The library `EffectiveHeights` has 71 declarations under the axiom audit
([index](EffectiveHeights/INDEX.md), [audit](EffectiveHeights/AXIOMS.md)); CI builds it and runs the
check on every push. No `sorry`, no `native_decide`, axioms limited to `propext`, `Classical.choice`,
`Quot.sound`.

- **Lean:** the packet identities and the discriminant of the restricted Fermat cubic; repeated minimal
  depth at every valuation; the 512-subset classification of nine-cell patterns and its link to additive
  cube grids; the relations `P_a + P_b = 2P_c` on the line `a + b = c`, `P_a + P_b = P_c` on the conic and
  exact order three on the quartic, as statements in the Weierstrass group; the divisor bound for
  differences of two cubes and for common cube rows; the `K_{3,3}` rank table over all 512 masks, the
  frozen-label counts and two wedge certificates of Stage 0; the identities of Programme A and the witness
  modulo 23; for magic squares of squares the tangent and secant identities, the gcd and parity of the
  duplication forms, the sign equations, non-vanishing Jacobian numerators and the multiplicative depth
  formula at odd places.
- **Lean modulo named hypotheses:** the rank-four criterion (hypotheses: the common Gram bundle
  `GramHypotheses` and explicit data on sums and differences of axial pairs); the bounded independent
  relations of Programme B (hypothesis: Hermite's bound) and its ratio `h/μ < 97` (hypotheses: the height
  floor, the Lang-type bound, the pole and height comparisons); the rank-one classification
  (hypotheses: the height inputs AND four elementary elimination steps that are not yet formalised).

## Novelty audit

A literature audit of the statements above is in
[`literature/novelty-audit/REPORT.md`](literature/novelty-audit/REPORT.md), with primary references and a
verdict per claim. In short:

- **Known, or easy corollaries of known results:** the criterion for the anomalous index (Rémond) and the
  character-wedge test; the counting bound `O(Z^{4/3+ε})` (Heath-Brown plus a divisor count); the any-rank
  finiteness on a fixed plane (Faltings over a curve of genus ≥ 2); the machinery of local Gram formulas;
  the short-relation bound `(γ_r h/μ)^{r/2}` (Masser-type lattice arguments) and the slopes 1/36, 1/16, 1/8.
- **Apparently new (concrete computations and constants, not methods):** the indices 6, 10, 16 and 2 for the
  marked varieties; the transversal and same-axis constants for cubes and the opposite-axis coupling for
  squares; the specific packet relation families; the sector `h/μ < 97` with its menu of relation lattices;
  the effective large-class bounds; the exact witnesses of unbounded height at ranks 4–6.
- **Unverified at the source:** Masser's 1989 paper could not be consulted by any agent.

"Apparently new" records a described search, never certainty.

## Layout

| Path | Content |
|---|---|
| `EffectiveHeights/` | Lean 4 library (Lake project at the repository root, pinned Mathlib) |
| `literature/` | Literature review: [`bounded-height/`](literature/bounded-height/REPORT.md) (Habegger, Rémond, Viada et al., Masser; applicability and gap statement), [`adjacent/`](literature/adjacent/REPORT.md) (Lang-type bounds, primitive divisors, Mordell–Weil of isotrivial fibrations, truncated Vojta, status of both problems) |
| `stage0/` | Anomalous indices and counts of marks |
| `classical/` | Stage I: packets, the grid fourfold, the Gram cone |
| `barrier/` | Stage II: programmes A and B |
| `general/` | Stage III: the general statements |
| `squares/` | Second test case |
| `exotic/` | Unconventional approaches; each subfolder reports concrete, checkable statements |
| `reviews/` | Independent referee reports |
| `docs/ATTACK_LOG.md` | Chronological log, including dead ends |

Each track folder has a `REPORT.md` and the scripts that reproduce its computations.

## Relation to prior work

Two earlier attacks by the same owner (semi-magic squares of cubes; magic squares of squares) are
unpublished. Their results are used here as inputs, credited as such, and carry the level **Prior** until
they have been re-checked by this attack. Statement-level summaries:
[`docs/prior-work-cubes.md`](docs/prior-work-cubes.md),
[`docs/prior-work-squares.md`](docs/prior-work-squares.md). Detailed reviews:
[`reviews/prior-cubes/REVIEW.md`](reviews/prior-cubes/REVIEW.md),
[`reviews/prior-cubes-vectors/DIGEST.md`](reviews/prior-cubes-vectors/DIGEST.md) (statements digest of the earlier review thread, with two counterexamples to one of its theorems),
[`reviews/prior-squares/REVIEW.md`](reviews/prior-squares/REVIEW.md).
