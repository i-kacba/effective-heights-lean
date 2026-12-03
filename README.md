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
  relations among the marks and classify the components of the corresponding locus (finiteness for fixed
  `R` by Faltings). Programme B: bound the coefficients of `R` uniformly for rational points, from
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
| 0 | Anomalous index of the nine-cell embedding of the fourfold of squares of cubes in `E^9` is `6` | Prior; independent recomputation in progress | — | `classical/geometry/` |
| 0 | Anomalous index of the packet surface (one transversal) in `E^3` | In progress | — | `classical/geometry/` |
| 0 | Anomalous index of the gap-curve embedding (eighteen points on Fermat-type twists); prior claim `10` | Prior, unchecked; recomputation in progress | — | `stage0/gap-index/` |
| 0 | Anomalous index of the six-mark surface of magic squares of squares in `E^6` (`j = 1728`) is `2`, so the classical range is total rank ≤ 4, including both axes of rank two | Written here (two agents independently); referee in progress | — | `squares/`, `reviews/squares-index/` |
| 0 | The grid curve has exactly nine independent sections over the function field of the variety (geometric Eisenstein rank 9; the nine cell sections are an integral basis over `Q(X)`, of index `3^5` over `C(X)`); the Albanese varieties of the gap covers contain the Fermat cubic with multiplicities 3, 6, 13, 35 | Prior; **Refereed** here: correct as stated | — | [`reviews/multiplicity/`](reviews/multiplicity/REVIEW.md) |
| I | Transversal Gram formula: Néron–Tate pairings of the three marks of a line as sums of local terms with uniform error | Prior (refereed there) | no | — |
| I | Same-axis pairings, completing the 9×9 Gram matrix | Prior, unrefereed; referee in progress | no | `reviews/sameaxis/` |
| I | Rank 1: no scalene packet is cyclic except `(1,−2,−3)`, hence rank ≥ 2 for every square of distinct positive cubes | Prior (refereed there) | no | — |
| I | Two parallel packets of rank ≤ 1 (in particular marked rank ≤ 1): `log Z < 1,629,000` for the largest primitive root `Z` (Chow-height route; effective, far above any search range) | Prior | no | [`docs/prior-work-cubes.md`](docs/prior-work-cubes.md) |
| I | Squares of marked rank exactly two form a finite set (qualitative: Habegger, offset descent, Faltings) | Prior (written; geometric steps refereed there, sublemmas kernel-checked there) | index 6 and 7: replayed by our reviewer, independent recomputation in progress | [`docs/prior-work-cubes.md`](docs/prior-work-cubes.md) |
| I | Rank criteria from the Gram formula for positive grids with distinct roots: `K ≥ 6` and `max X_i ≤ K/20` force rank ≥ 3; with `K ≥ 14` and `K_fg ≥ 19K/20` they force rank ≥ 4 (`K` common depth, `X_i` excesses, `K_fg` formal-group part) | Written here, conditional on the prior Gram bounds; referee in progress | no | [`exotic/wildcard/`](exotic/wildcard/REPORT.md), `reviews/wildcard/` |
| I | Rank 2: explicit height bound for squares | Open. The leading-order Gram model of the earlier attack does admit rank-two solutions (found here by two agents), so that route needs additional arithmetic input; referee in progress | index 6: not yet recomputed | `classical/gram-cone/`, `classical/rank2-effective/`, `reviews/gramrank2/` |
| I | Rank 3: explicit height bound for squares | Open | index 6: not yet recomputed | `classical/gram-cone/` |
| I | Rank-2 packets: the curves of lines with a given relation among the three marks | In progress | no | `classical/packet-rank2/` |
| II | Programme A: components of the relation loci for ranks 4–6 | Open | — | `barrier/programme-a/` |
| II | Programme B: relation coefficients of rational squares are bounded absolutely outside two explicit regimes | Open (proposal, unchecked) | — | `barrier/programme-b/` |
| — | Counting: ordered additive `k × l` grids of pairwise distinct positive cubes with roots ≤ `Z` number `O(Z^{4/3+ε})`, for every rank (Heath-Brown's bound for `a³+d³=b³+c³` plus a divisor argument); in particular 3×3 semi-magic squares of cubes | Written here; referee in progress | no | [`exotic/wildcard/`](exotic/wildcard/REPORT.md), `reviews/wildcard/` |
| III | General Gram formula for isotrivial families `y² = x³ + F`, `y² = x³ + Fx`, quadratic twists | Open | — | `general/gram-formula/` |
| III | Specialisation theorem with absolute constants for twist families | Open | — | `general/gram-formula/` |
| I | Magic squares of squares: each axis has marked rank 2 or 3 (Heard); the three marks of an axis are independent when `2e² ≤ K_n^7`; relations of coefficient sizes `(1,2,3)`, `(1,2,5)`, `(3,4,5)` are excluded at every height | Prior (written, with kernel-checked inputs there) | no | [`docs/prior-work-squares.md`](docs/prior-work-squares.md) |
| I | Magic squares of squares, both axes of rank two: explicit height bound and the anomalous curves through physical points | Open | index 2: referee in progress | `squares/`, `squares/exceptional/` |

Nothing in this repository is claimed as proven by this attack yet.

## Layout

| Path | Content |
|---|---|
| `EffectiveHeights/` | Lean 4 library (Lake project at the repository root, pinned Mathlib) |
| `literature/` | Literature review: precise statements, hypotheses and constants of the results this work builds on |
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
[`docs/prior-work-squares.md`](docs/prior-work-squares.md).
