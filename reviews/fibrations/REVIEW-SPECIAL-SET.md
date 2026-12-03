# Referee report on `exotic/generic/SPECIAL-SET.md` (exceptional locus of the root varieties)

**Verdict.** No significant issues found. All five groups of claims are correct as stated. Every
finite fact the proofs rest on was recomputed by an independent script written from the definitions.
Every conditional statement names its conjecture, and its quantifiers are right.

On the referee's specific questions:

- *The logarithmic BMY step with triple points.* It applies verbatim. The log pair lives on a double
  cover of the **blown-up dual plane**, and its boundary (the preimages of the nine exceptional
  curves) is simple normal crossings for every arrangement type. Triple points of the value-plane
  arrangement never enter it, so the Euler number and `(K + D)²` are the same for every type.
- *Triple points elsewhere.* They are handled where they do matter: in the Wronskian count, in the
  uniqueness pencil (possibly reducible cubic) and in the rational-plane independence argument. Each
  of these steps was checked.
- *The classification of planes meeting the chamber* is a complete partition.

There are no clear defects. Weak concerns:

- **Stale label.** §4 calls the single-union deduction "unrefereed", but it has been refereed
  (`reviews/general-theorem/REVIEW-SINGLE-UNION.md`).
- **Double credit.** §3's "proved here" general type on the marked cover is the statement refereed
  there.
- **Terse step.** One step of the two-centre test asserts two local facts without proof.
- **README wording.** It should say *orbifold* ramification divisor.

Reviewed version: `exotic/generic/SPECIAL-SET.md` at commit `de0c036`, SHA-256 prefix `cd881609`
(unchanged at the end of the review). I had no part in writing it.

## Per-claim table

| # | Claim | Verdict | Evidence after this review |
|---|---|---|---|
| 1a | `X ⊂ P⁸`: complete intersection of four cubics, dim 4, degree 81, geometrically integral, normal, `ω_X = O(3)` | Correct | **Refereed.** Flatness of the cube map, Kummer independence (`3⁸` sheets) and adjunction checked by hand |
| 1b | `Sing X` = inverse image of the nine rectangle lines (`K_{3,3}` flow argument) | Correct | **Refereed.** The Jacobian criterion (a nonzero relation supported on the zero cells) was computed independently for all 202 equality patterns of the six parameters. It agrees exactly with "contains a zero rectangle". Flat census: 9 rectangle lines, 6 points with a `2×3` zero block, and the 9 points "rectangle + disjoint edge", which lie on the lines. Hence `R1`, and with Cohen–Macaulay, normality |
| 1c | A resolution `Y` with `κ(Y) = 4`, cited as refereed | Citation covers it | `reviews/generic/REVIEW.md`, table row 3 and statement 6: the smooth Kummer model has its only negative coefficient at the six `(r,m)=(4,6)` points, and `c = 1/18` leaves residual `½H`. `Y` maps birationally to `X` because `X` is normal |
| 1d | Discrepancies `3r − 2m − 1`; `X` log canonical, not canonical exactly at 54 points | Correct | **Refereed.** Recomputed over all flats: values `−1,0,1,1,2,3`, negative only at `(4,6)`; 6 value points × 9 root points |
| 1e | Boundary strata: adjacent equality gives `κ = 0` threefolds (crepant cone points); opposite equality gives general type (8 planes, `m ≤ 3` on lines, `m ≤ 5` at points, residual `4/15`) | Correct | **Refereed.** Both restricted arrangements recomputed; the `c = 2/15` condition holds on every flat |
| 1f | `D = e₂² − 4Je₃`; `D ≠ 0` on rational grids; `D = 0` meets the real chamber | Correct | Formula and translation invariance checked symbolically. The rational non-vanishing is refereed elsewhere. Real example: `D(101) > 0`, `D ~ −3s⁴`, root `s ≈ 130.30` |
| 2 | Orbifold bigness on every subvariety through the marked physical chart | Correct, as stated precisely below | **Refereed.** General type of a finite cover (refereed inputs), Hurwitz formula for the tame cyclic cover, and descent of bigness under finite maps. Left open: general type of `S` itself |
| 3a | Rational planes with nine distinct lines and maximum concurrency 3: no genus-0 or genus-1 curve through the chamber | Correct | **Refereed.** Wronskian weights at single, double and triple contacts re-derived (the triple case `u = w = 3` gives weight 4 > 3). Uniqueness from the base-point-free pencil `⟨G, 2nA⟩`, valid for a reducible cubic. Langer step unchanged. The `n = 2` independence argument rules out concurrency of the three equivalent lines |
| 3b | Coincident planes meeting the chamber: a pencil of ≥ 3 distinct lines; 6, 7 or 8 lines; no rational curve; elliptic curves are étale multisections of every triple pencil | Correct | **Refereed.** Adjacent and opposite cases re-derived; the line lemma gives `n ≥ 6` |
| 3c | Single triple centre ⇒ exactly one coincidence, opposite, 8 lines; the type occurs | Correct | **Refereed.** Proof checked step by step. Example recomputed: 8 distinct forms, one dependent triple, no dependent quadruple, physical point `(1,3,15,24)`; 30 of 30 random rational planes through it keep this type |
| 3d | Two triple centres: finite construction (`d₁ = d₂ ≤ 9`, resp. `d₁ + d₂ ≤ 27`, finitely many translates) | Correct at the level of the written argument | Logic and constants (81, 108, 243) checked by hand. Two local facts stated without proof; see (b)3 |
| 3e | Every fixed plane meeting the chamber has finitely many low-genus images through it, all elliptic | Correct | Combines 3a–3d with the refereed four-concurrent theorem and Bogomolov (`n = 8`, one triple: refereed, not effective) |
| 3f | Elliptic curves on a coincident plane off the chamber (earlier attacks) | Correct | Recomputed: 6 distinct zero lines, each a flex tangent of the Fermat cubic; value discriminant 4 at `(H,T,U)=(1,0,−1)` |
| 3g | §3: no rational curve with planar image through a physical point; no root line through the chamber; general type of complex linear sections through a physical point | Correct | Root-line argument (Vandermonde for cubes) checked. Complex-section paragraph read and found sound; it is a short extension of the refereed real case |
| 4 | §§4–5 conditional statements | Correct and correctly labelled | Quantifiers checked (below). Consistent with `SINGLE-UNION.md` as refereed, but one stale label |
| 5 | Literature: no prior statement about `X` | Consistent with the referee's own search | See the literature section |

## (a) Clear defects

None.

## (b) Weak concerns

1. **Stale label (§4).** "Comparison with the unrefereed single-union deduction." The conditional
   deduction of `general/theorem/SINGLE-UNION.md` was refereed
   (`reviews/general-theorem/REVIEW-SINGLE-UNION.md`: "Correct; Conditional on Vojta's conjecture").
   The manuscript itself says so. Replace "unrefereed" by "refereed (conditional on bounded-degree
   Vojta)".
2. **Double credit (§3).** "Proved here from those inputs: every positive-dimensional subvariety of
   the marked image meeting that chart has general type" is the statement already refereed as
   "§3 general type on the marked cover — Correct — Refereed here" in `REVIEW-SINGLE-UNION.md`.
   Label it "refereed elsewhere". Only the descent to the ramified pair (the orbifold statement) is new.
3. **Two-centre test, case 2.** Two local facts are asserted without proof. Both are standard, and I
   believe them, but each deserves one line:
   - singularities of `Γ` occur only over simultaneous branch values, with local equation `x³ = y³`;
   - the composite inertia at a common branch has order three.
4. **README wording.** The summary says "adding the explicit ramification divisor ... makes the
   canonical divisor big". What is proved is bigness of `K_S + Σ(1 − 1/e_V)V`, the *orbifold*
   (fractional) ramification divisor of the sixth-root cover, on every smooth projective model `S`.
   Adding the reduced branch divisor then gives log general type.
5. **Minor (§1).** Irreducibility of `X` uses that every component dominates `V`. That follows from
   flatness of `X → V`, the base change of the flat cube map. The text mentions flatness one sentence
   earlier but does not draw this consequence. The "Igusa quartic" identification of `D` was not
   checked; it is not used.

## Answers to the brief

**1. The fourfold.**

- *Complete intersection.* The four rectangle relations pulled back by the finite flat cube map
  `P⁸ → P⁸` cut out a codimension-4 complete intersection of four cubics, of degree `3⁴ = 81`.
- *Integrality.* Every component dominates `V` by flatness. Over `C(V)` the eight cube ratios are
  independent modulo cubes, by their private zero hyperplanes. So the generic fibre is a field of
  degree `3⁸`, and `X` is irreducible. Since `X` is generically reduced and Cohen–Macaulay, it is
  reduced, hence geometrically integral.
- *Canonical sheaf.* `ω_X = O(−9 + 12) = O(3)`.
- *Singular locus.* The Jacobian of the four cubics `Σ a_{ke} x_e³` has rank `< 4` exactly when a
  nonzero relation among the cells is supported on the vanishing roots. Relations are flows on
  `K_{3,3}`. Zero cells form complete bipartite blocks of equal parameters, and a block carries a
  cycle iff it contains a `2×2` rectangle. Rectangle flats are the nine lines
  `P_i = P_i′ = Q_j = Q_j′`, so `Sing X` has dimension 1, and `X` is normal.
- *Discrepancies.* They follow from the refereed formula `K_Y = π*(H + Σ(r − (2m+1)/3)E_F)` with
  inertia 3. They are `≥ −1`, with equality only at `(r,m) = (4,6)`. The Kummer model is a log
  resolution with SNC exceptional divisor, so `X` is log canonical and not canonical at 54 points.
- *The citation.* `κ(Y) = 4` is exactly the refereed §3 of `exotic/generic/REPORT.md`
  (`reviews/generic/REVIEW.md`, statement 6). So the citation covers it.

**2. What §3 proves, exactly.**

- *Statement.* Let `Z ⊂ X` be positive-dimensional with a physical point at which `D ≠ 0`. Let `S`
  be any smooth projective model and `ℓ` a root coordinate not vanishing on `Z`. Put
  `f = D(c³)/ℓ¹²` and `e_V = 6/gcd(6, ord_V f)`. Then `K_S + Σ_V (1 − 1/e_V)V` is **big**.
- *Positivity argument.*
  1. A component `S′` of the normalisation of `S` in `k(S)(f^{1/6})` is birational, near the chart,
     to a subvariety of the nine-mark image in `E₀⁹`. This uses the refereed regular birational
     inverse.
     - That subvariety has finite stabiliser: each packet projection of the stabiliser would give
       an abelian coset through a physical point inside the packet surface, which the refereed
       packet classification excludes.
     - So it is of general type, by Ueno's stabiliser formula (Vojta II, Thm 5.16, checked by the
       single-union referee).
  2. The tame Hurwitz formula in codimension one on the normal `S′` gives
     `K_{S′} = p*(K_S + Δ)`.
  3. Pluricanonical sections of a resolution extend reflexively, so `K_{S′}` is big. Bigness then
     descends under the finite surjection `p` (volume multiplies by `deg p`).
  4. Changing `ℓ` changes the orders by multiples of 12, so `e_V` is intrinsic.
- *Consequence.* `(S, B_red)` is of log general type, since `B_red ≥ Δ`.
- *Left open, and stated so.*
  - Whether `S` itself is of general type, i.e. whether the branch contribution is essential.
  - Hence the identification of `Exc_ngt` on the physical chart.

**3. §2 with triple points.**

- *The pair.* It is `(W, D_W)`, where:
  - `W` is the double cover of the dual plane blown up at the nine marks, branched along the smooth
    strict dual `G ∈ |2nF|`;
  - `D_W` is the reduced preimage of the nine disjoint exceptional curves.

  Each `E_i` meets `G` in `n` simple tangencies (from the ordinary cusp branches forced by the
  Wronskian equality), so `D_W` is SNC with 18 rational components and `9n` nodes, whatever the
  arrangement. Collinear marks, which are the triple points of the value-plane arrangement, change
  only the cubic `A` (possibly reducible). Hence:
  - `e(W∖D_W) = 9n − 12` and `(K_W + D_W)² = 36n − 54` for every combinatorial type;
  - `K_W + D_W` is effective for `n ≥ 1`;
  - Langer's Theorem 0.1 gives `n ≤ 2`.
- *Where triple points enter.* They enter, and are treated correctly, in three places:
  - the Wronskian count at a triple contact (`u + w − 3 > (2u+w)/3` unless `u = w = 3`, then weight 4);
  - uniqueness via the pencil `⟨G, 2nA⟩` rather than the period of an integral cubic;
  - the `n = 2` rational argument. Three equivalent flex divisors give independent cubes of a
    degree-two pencil, so their lines cannot be concurrent.
- *Completeness of the classification.* For a plane meeting the chamber, no restricted form
  vanishes. Then exactly one of the following holds:
  - four distinct lines are concurrent: refereed;
  - the maximum concurrency is ≤ 3 and all nine lines are distinct, with or without a triple;
  - the maximum concurrency is ≤ 3 and some lines coincide. Then a triple exists, and there are
    6–8 lines.

  These cases are exhaustive. The single-centre / two-centre split of the coincident case is
  exhaustive given at least one triple. The only case without an effective degree test is the
  eight-line, one-centre family, where finiteness per fixed plane is Bogomolov (refereed for
  `n ≥ 8` with only double and triple points).

**4. Conditional statements.**

| Statement | Conjecture used | Quantifier |
|---|---|---|
| Non-density of `Y(Q)` | Weak Bombieri–Lang for `Y/Q` | over `Q` only |
| Finitely many boards outside one `π(Z)`, at every rank | Strong arithmetic Lang (existential), or with prescribed special set `Sp_ab(Y)` | `Z` independent of the number field |
| Finitely many boards outside a specified `B`, at every rank | Weak Bombieri–Lang for all general-type subvarieties, over their fields of definition, **plus** an open geometric inclusion | per `B`; the inclusion is open |
| Finite complement of an unspecified exceptional set | Degree-one Vojta for `(Y, 0)` | rational points; exceptional set depends on `ε` |
| Finitely many boards per fixed rational nine-line plane | Weak Bombieri–Lang for that plane surface | per plane, no uniformity |
| Squares: finitely many boards outside `L_{≤1}` | Weak Bombieri–Lang for `X_ms/Q` and Faltings | over `Q` |

- *Labelling.* Each is labelled conditional, and so is the README row added with the manuscript.
- *Squares.* `L_{≤1}` is finite by Bruin–Thomas–Várilly-Alvarado, Theorem 1.5 (refereed in
  `REVIEW-EXTENSIONS.md`).
- *Consistency with `SINGLE-UNION.md`.* That statement is conditional on bounded-degree Vojta. It
  confines every dependent board to one finite union of word loci and says nothing about independent
  boards or about finiteness on the union. The all-rank statements here control points outside a
  geometric exception without assigning words. They are consistent, and neither implies the other,
  exactly as §4 says. Only the "unrefereed" label is wrong.

**5. Literature.**

- *Own searches.* I searched for the variety of `3×3` (semi-)magic squares of cubes together with
  general type, Bombieri–Lang and exceptional sets. Nothing was found beyond this project. The
  closest published work concerns squares of squares:
  - Auel–Singer, arXiv 2609.09351: the surface is general type, a complete intersection of six
    quadrics with 256 `A₁` points;
  - Bruin–Thomas–Várilly-Alvarado, arXiv 1912.08908: algebraically quasi-hyperbolic.
- *Background references, checked.*
  - Bauer–Catanese, arXiv 1803.02984 (Hirzebruch–Kummer coverings, products of Fermat curves).
  - Stoll–Testa, *Math. Comp.* 2026 ("Curves on the surface of cuboids").
  - Lang, *Bull. AMS* 14 (1986) 159–205.
  - Javanpeykar, CRM Short Courses (2020) 135–196.
- *Conclusion.* The manuscript's literature paragraph is accurate. "No published classification of
  its physical exceptional locus" is consistent with the search, which was not exhaustive.

## Statements safe to put in the README

Paste-ready replacement for the README row added in `de0c036`:

> The exceptional locus of the two root varieties, and conditional finiteness at every rank. (i) The
> cube root fourfold `X ⊂ P⁸` is a normal complete intersection of four cubics, of degree 81, with
> `ω_X = O(3)`; it is singular exactly over the nine rectangle lines of the value space, log canonical,
> and not canonical exactly at 54 points; its resolution is of general type (refereed earlier). For every
> positive-dimensional subvariety meeting the marked physical chart (`D ≠ 0`), every smooth projective
> model `S` has `K_S + Σ(1 − 1/e_V)V` big, where `e_V` are the ramification indices of the sixth-root
> discriminant cover; hence it is of log general type off the discriminant. Whether `S` itself is of
> general type is open. (ii) On a rational value plane with nine distinct cell lines, no curve of
> geometric genus 0 or 1 on the cube cover passes through the positive chamber of nine distinct
> entries, now including planes with triple points (the logarithmic Bogomolov–Miyaoka–Yau step is
> unchanged). On planes meeting the chamber with coincident lines there is always a pencil of at least
> three distinct cell lines, no rational curve meets the chamber, and every fixed plane carries only
> finitely many low-genus curves through the chamber, all elliptic. They are found by a finite
> construction when there are two triple centres. The only case without a degree bound has exactly
> eight lines, one opposite-cell coincidence and one triple centre; there finiteness per plane is
> Bogomolov's, not effective. (iii) **Conditional:** weak Bombieri–Lang for a smooth resolution of
> `X` gives non-density of rational points at every marked rank. The strong (arithmetic) Lang
> conjecture gives a single proper closed set, independent of the number field, outside which there
> are finitely many boards at every rank. Identifying that set on the physical chart by equations is
> open, in particular for non-linear surfaces and threefolds. For magic squares of squares, weak
> Bombieri–Lang gives finiteness outside the finite union of curves of geometric genus at most one
> (finite by Bruin–Thomas–Várilly-Alvarado), whose physical members have not been listed.

Level column: **Refereed** for (i) and (ii) (written proofs checked; flats, singular locus, boundary
arrangements and the explicit examples recomputed independently; referee report
`reviews/fibrations/REVIEW-SPECIAL-SET.md`). **Conditional** for (iii), on weak Bombieri–Lang
(non-density; squares), on the strong arithmetic Lang conjecture (single exceptional set), and, for
the variant outside a specified set, on weak Bombieri–Lang for subvarieties plus an open geometric
inclusion.

Individual statements with levels:

1. `X` is a normal complete intersection of four cubics in `P⁸`, of degree 81, with `ω_X = O(3)`,
   singular exactly over the nine rectangle lines, log canonical, and not canonical exactly at the
   54 root points over the six `2×3` block points. **Refereed.**
2. A resolution of `X` has Kodaira dimension 4. **Refereed** (`reviews/generic/REVIEW.md`).
3. For every positive-dimensional `Z ⊂ X` meeting the marked physical chart, every smooth projective
   model `S` has `K_S + Σ(1 − 1/e_V)V` big. **Refereed** (uses refereed marked-cover geometry). General
   type of `S` itself: **Open**.
4. No curve of geometric genus ≤ 1 on the cube cover of a rational nine-distinct-line plane meets the
   positive distinct chamber, triple points allowed. **Refereed.**
5. Every fixed value plane meeting the chamber carries only finitely many curves of geometric genus
   ≤ 1 through it, all elliptic, and no rational ones. **Refereed** (effective test except in the
   eight-line one-centre case).
6. Non-density of `X(Q)` on a resolution. **Conditional on weak Bombieri–Lang.**
7. One proper closed set, independent of the number field, outside which boards are finite at every
   rank. **Conditional on the strong arithmetic Lang conjecture.**
8. Magic squares of squares: finitely many boards outside the finite union of curves of geometric
   genus ≤ 1. **Conditional on weak Bombieri–Lang** (finiteness of the union: refereed, BTVA
   Thm 1.5).

## Not checked

- The two local facts in case 2 of the two-centre test (see (b)3); the rest of that argument was
  checked.
- The complex-linear-sections paragraph of §3 was read but not rebuilt in detail. It reuses the
  refereed real proof with a closedness argument for "bad lines".
- The Auel–Singer boundary examples (`2⁶ + 2⁶` conics, 16 elliptic curves) were checked only by hand
  counting, and Auel–Singer's Proposition A.1 was not read at the source.
- The "Igusa quartic" identification of `D`, which is not used.
- No Lean formalisation is involved.

## Files and reproduction

| File | What it does |
|---|---|
| `specialset_checks.gp` → `specialset_checks_gp.out` | (A) all 202 equality patterns: Jacobian rank vs zero rectangles, flat census, discrepancies; (B) restricted arrangements on `M₁₁ = M₂₂` and `P₁ = P₂`, the `c = 2/15` condition and residual `4/15`; (C) the single-centre example, including random planes through the physical point; (D) the formula for `D` and the real zero in the chamber; (E) the elliptic example. Under 1 s, 14 MB |

Every enumeration is written from the definitions and shares no code with the author's (who supplied
no script for this manuscript).

```sh
nice -n 19 gp -fq reviews/fibrations/specialset_checks.gp < /dev/null
```
