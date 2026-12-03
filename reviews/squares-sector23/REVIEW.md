# Referee report: the sub-power count for the sector (2,3) (`squares/sector23/REPORT.md`)

Subject: [`squares/sector23/REPORT.md`](../../squares/sector23/REPORT.md) and
[`checks.gp`](../../squares/sector23/checks.gp), at commit `f3c57a7` (the folder is unchanged since). I refereed it
adversarially and re-derived every step of §2 independently before reading the author's justifications line by
line.

## Verdict

**I could not break it. No clear defect; the theorem is proved as stated.**

> For every `η > 0`, the primitive magic squares of nine distinct positive squares with central root `e ≤ H`, one
> axis of marked rank two and the other of rank three, number `O_η(H^η)`. No curves are omitted, and the two step
> classes may coincide.

1. **§§1–2, the new geometric statement, is correct.** A fixed exact relation on one axis has no geometric-genus-0
   root component meeting the positive distinct chart. Each link of the chain holds:
   - the halves live on the same double cover;
   - doubling is étale between the image normalizations;
   - (1) follows from Riemann–Hurwitz;
   - `g = 1` is impossible;
   - the local multiplicity at `O` is exactly 4;
   - simultaneous `[i]` acts with the scalar `i` on genus-two differentials.

   The hypotheses "positive" and "distinct" are used exactly once (the `g = 1` step), and they are needed there.
   The repeated-row family is a genuine rational root curve for the relation `(1,−1,0)` with repeated cells.
2. **§3 is correct.** The choice `δ = η/2`, the box (3) and the use of Voutier–Yabuta are right. The small-class count
   is used exactly as refereed, and it covers coincident classes. Genus-one components are handled correctly, the
   ineffective Faltings step is acknowledged, and the menu of words is finite.
3. **The scope claims are consistent.** "No restriction on the opposite rank" also covers (2,2), which the refereed
   theorem shows is empty. Rank one is not part of the statement (see (d)).
4. **§4 is correct.** The formula for integral multiples holds, and so does the 41-adic example.
5. **`checks.gp` runs** (all assertions pass). Most of it can fail only on arithmetic. The tangent probes are a
   genuine test; the "genus-two control" is tautological. My independent check (`independent.gp`) passes:
   - `F₄ ≠ 0` for all 24,764 primitive rows of sup-norm ≤ 15;
   - on 18 rational base curves of support-two rows the root lifts have genus ≥ 89, and genus 89 for `b = 2`
     matches PART5;
   - the 41-adic example holds exactly for `k ≤ 10`.

Level after this report: **Refereed** (written proof, independently re-derived). The constant is ineffective, as
the report says.

## 1. §§1–2: no genus-zero component (task 1)

I re-derived each step. Notation is as in the report: `B ≅ P¹` is a hypothetical rational component meeting the
positive distinct chart, `B̃` is the cover by `√D` with involution `σ`, `U` is the map to the halves in `E³`,
`P = [2]U`, and `C'`, `C` are the normalizations of the two image curves.

| Step | Status | Notes |
|---|---|---|
| `D` is not a square in `C(B)` | Correct | Otherwise the normalized marks would be maps `P¹ → E`, hence constant. Then `m/D` and `S/D` would be constant, and since the projective root map is finite over the plane, `B` would be a point. |
| Halves on the same double cover; `σ` negates | Correct | `u = (l+b)(b+r)` with `u ∓ D = (l+b)(l+r), (b+r)(l+r)`. The tangent slope `l+b+r` doubles to `(b², lbr)` as an identity along `B`. Under `√D ↦ −√D`, the normalized ordinate `u(l+r)/D^{3/2}` changes sign. |
| `C' → C` étale of degree `s` | Correct | `C'` is a component of `C ×_{E³,[2]} E³`. The second projection to `U(B̃)` is birational, because `ν: C → P(B̃)` is. A base change of the étale map `[2]` is étale. |
| `C'/(−1)` rational | Correct | `B̃ → C'` is equivariant for `σ` and `−1`, so `B̃/σ = B` dominates the quotient (Lüroth). |
| (1) `k ≥ (2g'+2)/s = 2g − 2 + 4/s` | Correct | The involution has `2g'+2` fixed points (Riemann–Hurwitz over `P¹`). Each lies over `E³[2]`, so its double is `O`. Fibres of `C' → C` have exactly `s` points, and `g' − 1 = s(g − 1)`. |
| `g ≥ 2` | Correct, **independent of the rank** | `g = 0` is impossible in an abelian variety. If `g = 1`, the coordinate maps are isogenies, and the progression forces each kernel into the union of the other two. Then a maximal kernel equals another, so `x_j = ±x_i` identically. That contradicts distinct positive abscissae at the board point of `B`. The task text says "rank two forcing `g ≥ 2`"; the report in fact uses no rank hypothesis anywhere in §2. |
| Multiplicity exactly 4 at `O` | Correct | `v_i = 1/x_i = ℓ_i² + O(ℓ⁶)` (`elltaniyama`: `1/x = t² − t⁶ + …`). The cleared equation has initial form `F₄`. `F₄ ≢ 0` because a proportionality class of the `ℓ_i` occurs only once, so its pole cannot cancel. This was checked exactly for 24,764 rows. Branches ≤ multiplicity, so `k ≤ 4`. Hence `g = 2` and `k ≥ 3`. |
| `[i]` preserves the image | Correct | `x([i]T) = −x(T)` preserves the cleared equation (every term is a product of two `v`'s). Two distinct irreducible curves would give `2k ≥ 6 > 4` branches. |
| Scalar `i` on `H⁰(C, Ω¹)` is impossible | Correct | `[i]* = i` on the cotangent space of `A`. The two pulled-back differentials are independent, because `J(C) → A` is onto (`g = 2` and the image passes through `O`). So `j* = i·Id`, and `j` fixes the canonical pencil. It is then a deck transformation of the canonical double cover, so `j* = ±1`. Contradiction. |

**Tests on explicit relations (support-two rows with rational base curve).** For the rows `(0,1,b)`, `(0,b,1)` and
`(1,0,b)`, the base curve is rational and parametrized birationally by one abscissa. Examples are `d = 1/x([b]u)` and
`s = ud − 1`. On the chart `m = 1`, I computed exactly:

- the `F₂` rank `r` of the eight cell classes in `C(u)*/C(u)*²`;
- the number of branch points;
- the genus `1 − 2^r + 2^{r−2}·(branch points)` of each of the `2^{8−r}` root components.

| `b` | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|
| Kummer rank | 5 | 5 | 5 | 5 | 5 | 5 |
| Branch points | 15 | 27 | 51 | 75 | 111 | 147 |
| Root genus | 89 | 185 | 377 | 569 | 857 | 1145 |

The table is identical for all three row shapes. For `b = 2` it reproduces PART5's table (relative degree 32, 15
branch places, 8 components, genus 89) by a different method: valuations over `Q`-factors rather than PART5's own
script.

A genus-zero lift would need rank ≤ 1 with at most two branch points. These are the only rational base curves at
norm ≤ 2, and they are far from that.

The hypothesis "distinct" is sharp. The repeated-row family (`S = 0`) is a rational root curve on which
`P_− = P_0 = P_+`. It escapes only through the `g = 1` step: its image is the diagonal elliptic curve. The author's
`checks.gp` also exhibits this family.

### 1.1 A related preprint: Carlson, aiXiv:2612.00004

**The source exists.** D. Carlson, *Rational curves on the surface of 3×3 magic squares of squares*,
[aiXiv:2612.00004](https://aixiv.online/abs/2612.00004), posted 1 December 2026. I read its abstract page only, not
the PDF. The page states:

- 22 pages; math.AG and math.NT.
- Labelled **"AI-derived"**, with no peer review.
- "Not fully lean-checked; verification is in progress".
- The Magma runs were not repeated in the final revision.
- The converse of one lemma (its Lemma 3.3) is false; the proof uses only one direction.

**Its stated theorem.** On the minimal resolution of `V ⊂ P^8`, the complete intersection of six quadrics with 256
nodes, which is the projective nine-root surface used here:

> the irreducible curves of geometric genus 0 are exactly the 256 exceptional curves and the strict transforms of
> 128 conics, "the squares with at most three distinct entries".

The method is an explicit symmetric 4-differential that is regular on the resolution. The page draws the consequence
that there is no rational one-parameter family of magic squares of nine distinct squares.

**Would the report's claim follow from it?** Yes, if it is correct. A genus-zero root component of a relation locus
is a rational curve on `V` and is not contracted, so its strict transform would be one of the 128 conics. Those
parametrize squares with at most three distinct entries, so they contain no distinct board. Carlson's statement is in
fact stronger: it needs neither a fixed relation nor positivity.

**Is the report's argument independent of it?** Yes. §§1–2 use only:

- the explicit halves;
- the étale map given by doubling;
- the branch budget at the origin from the four-branch multiplicity;
- the CM automorphism.

They cite neither Carlson nor any census of rational curves. The two routes are independent, and agreement between
them would be corroboration. The preprint is **unrefereed and AI-derived**, so it can support the report but not
replace its proof.

The census of low-genus curves on these surfaces is now a separate project of the same owner. This review judges
only what the report claims.

## 2. §3: from one relation to all heights and classes (task 2)

- **The box (3).** On a rank-two axis, Programme B gives `‖a‖_∞ ≤ ⌊(2/√3) h_max/μ⌋`, with:
  - `h_max < log e + ½log2` (refereed);
  - `μ ≥ 4L_VY(n) = ½log n + c` with `c ≥ (5/4)log 2 > 0`.

  The Voutier–Yabuta step is applied within its hypotheses: `a = −n²` is fourth-power free, the points are
  nontorsion halves, and the normalisation is checked at the source in `reviews/squares-gram`. For `n > H^δ`,
  `e ≤ H` and `H ≥ 2` this gives `‖a‖ < (4/(√3δ))(1 + log2/(2L)) ≤ 2√3/δ = 4√3/η`. For `η = 1/100` the bound is
  692.82, so 693 suffices. Checked.
- **Small classes.** This is (S2) of `reviews/general-theorem/REVIEW-INSTANCES.md` §2: `O(E^{δ+ε})` boards whose row
  or column class is `≤ E^δ`. It is refereed, and it rests on recovering the board from two marks of the same
  class, so it applies verbatim when the step classes coincide. With `δ = η/2` it is `O(H^η)`. Used as stated.
- **The menu.** It is finite: primitive rows of sup-norm `< 4√3/η`, with signs, times the two choices of deficient
  axis. No word holds identically: a single row-root flip negates one mark. Each word's locus is the pullback of
  the zero section, so it has finitely many components.
- **Genus 0.** Excluded by §§1–2 for every component that contains a positive distinct board.
- **Genus 1.** Rational points on a smooth genus-one curve over `Q` with naive height `≤ log(√2H)` number
  `O((1 + log H)^{r/2})`. This uses a positive-degree height comparison with `ĥ` and the root bound `< √2e`.
  Components not defined over `Q` meet their conjugates in finitely many points. Correct.
- **Genus ≥ 2.** Faltings: finitely many. Ineffective, as stated.
- **Conclusion.** `N(H) = O_η(H^η)`. For any fixed word bound (for example 74) the count is polylogarithmic, with
  the exponent depending on the bound. Correct.

## 3. Scope (task 3)

- **Counted objects.** Ordered primitive boards. Symmetries change only a bounded factor.
- **"Also holds with no restriction on the opposite rank."** True: §3 never uses the opposite rank. It then also
  bounds (2,2) and (≤2, ≤2) boards, which the refereed theorem (`squares/THEOREM.md`) shows do not exist. That is
  consistent: an upper bound for an empty set.
- **Rank one.** It is not addressed. Rank-one axes are excluded only by Heard's working paper. The same argument
  would count them too: in the large-class range the coefficients of a rank-one axis are bounded by
  `|n_i| < (h_max/μ)^{1/2}`, and §§1–2 apply to any fixed word. See (d)2.

## 4. §4 (task 4)

- **Integral multiples.** `Σ_{e_b ≤ H} ⌊H/e_b⌋ = H Σ 1/e_b − O(N(H))`, and partial summation with
  `N(x) = O(x^η)`, `η < 1`, gives `Σ_{e_b > H} 1/e_b = O(H^{η−1})`. Hence `cH + O_η(H^η)`, with `c > 0` if and
  only if the sector is nonempty. Correct.
- **The 41-adic example.** Take `p = 41`, `m = 1`, `D = 24`, `S = 41^k`.
  - The cells are `≡ 1 + 24j`, that is `18, 1, 25 mod 41`, all nonzero squares (`10² ≡ 18`). So Hensel gives all
    nine roots.
  - The diagonal abscissae `1/(41^k ± 24)` are 41-adic units, so their depth is 0.
  - The `S`-axis common pole depth is `k/2`.
  - I verified exactly, with 41-adic secants, that the `D`-axis depth difference is `k` for all three pairs, for
    `k ≤ 10`.

  So the axial off-diagonal local term is unbounded while both diagonal depths vanish. Correct. This is a local
  statement, and the report says only that.

## 5. `checks.gp` (task 5)

It runs and passes in 0.05 s. What it tests:

- **AP triple on `E₁₂₅₄`.** Exact. It lies on the compact component; a diagnostic only.
- **Box test on `E₃₄`.** Genuine, and could fail.
- **Coupling at every prime of Bremner's seven-square configuration.** Genuine, and could fail.
- **41-adic squares.** Genuine.
- **Repeated-row identities.** Exact.
- **54 tangent probes.** These compare the cleared equation divided by `t⁴` with `F₄`, and check
  `x(iz) = −x(z)`. Genuine, and could fail.
- **"Genus-two control".** `subst(x^5−x,x,−x) == I^2(x^5−x) && −1/I == I && 1/I == −I` is pure arithmetic and
  cannot fail. My `independent.gp` §E computes the two multipliers `i, −i` on `dx/y, x dx/y`.

My independent check is [`independent.gp`](independent.gp), with output in [`independent.out`](independent.out):

- **A.** `F₄ ≠ 0` exactly for every primitive row of sup-norm ≤ 15 with support ≥ 2 (24,764 rows), and
  `1/x = t² − t⁶ + …`.
- **B.** The root genera over the 18 rational base curves above.
- **C.** The 41-adic example, `k ≤ 10`, with actual secant depths.
- **D.** The box constants.
- **E.** The genus-two multipliers.

## 6. Findings

### (a) Clear defects

None.

### (b) Fixable gaps

1. **`checks.gp`, "genus-two control".** The check is vacuous. Replace it with the multiplier computation, or drop
   the claim that the replay verifies the example.
2. **Wording of the dependency on rank.** The report should say explicitly that §2 uses no rank hypothesis. The
   genus-zero exclusion holds for every fixed exact relation on one axis that has a positive distinct board. Only
   §3 uses rank two, through the box (3).

### (c) Weak concerns

1. **Not formalized.** The proof is written and standard, but its two delicate local steps are not kernel-checked:
   étaleness over singular points of the image, and the branch budget of a multiplicity-four germ. The obvious
   targets are lemmas (1), (2) and the scalar-action lemma for genus two.
2. **Ineffective constant.** The count is `O_η` with an ineffective constant (Faltings) and unknown Mordell–Weil
   ranks of genus-one components. It gives no emptiness and no height cap; the report says so under "Open".

### (d) Optional

1. **Tests.** The support-two rational base curves are a natural test family for the root-genus computation and
   could be cited as a check of the theorem: genus ≥ 89, never 0.
2. **Rank one.** One sentence would close the scope question: rank-one axes are covered by the same count, as
   explained in §3 above. They are also excluded outright by Heard's working paper.

## 7. Paste-ready README row

| Stage | Statement | Level | `s0` | Where |
|---|---|---|---|---|
| II | Magic squares of squares, sector (2,3): for every `η > 0`, primitive boards of nine distinct positive squares with central root `≤ H` and one axis of marked rank two number `O_η(H^η)`. Any opposite rank, coincident step classes allowed, no exceptional curve omitted. New input: a fixed exact one-axis relation has no genus-0 root component meeting the positive distinct chart (doubling, a four-branch budget at the origin, CM by `i`). Ineffective constant (Faltings); emptiness and a height cap are open. | **Refereed** (written proof, re-derived independently; root genera over 18 rational base curves ≥ 89) | index 2: refereed | [`squares/sector23/`](squares/sector23/REPORT.md), [`reviews/squares-sector23/`](reviews/squares-sector23/REVIEW.md) |

## 8. Statements safe to put in the README

1. **A fixed exact integer relation among the three marks of one axis has no root-curve component of geometric
   genus zero containing a positive distinct board.** *Refereed* (written proof, independently re-derived). For the
   18 rational base curves of rows `(0,1,b)`, `(0,b,1)`, `(1,0,b)` with `b ≤ 7`, the root components have genus 89
   to 1145 (*exact computation*). A stronger statement, that no rational curve on the surface carries nine distinct
   squares, is claimed in the AI-derived, unrefereed preprint aiXiv:2612.00004 (Carlson). The proof here does not
   use it.
2. **For every `η > 0`, primitive magic squares of nine distinct positive squares with central root `≤ H` and some
   axis of marked rank two number `O_η(H^η)`.** The constant is ineffective; this includes the sector (2,3), which
   is the only nonempty possibility by the refereed theorem. *Refereed*, given the refereed small-class count (S2),
   Voutier–Yabuta, Programme B and Faltings.
3. **For a fixed bound on the deficient relation (for example 74), the count is polylogarithmic in `H`.**
   *Refereed*; the constant and exponent are ineffective.
4. **All boards, primitive or not, in the sector number `cH + O_η(H^η)`, where `c = Σ 1/e_b` over primitive boards
   and `c > 0` if and only if the sector is nonempty.** *Refereed*.
5. **No pointwise bound of the axial off-diagonal local term by the diagonal-mark depths is possible, even with an
   additive constant:** `p = 41`, `m = 1`, `D = 24`, `S = 41^k`. *Refereed*; exact 41-adic check for `k ≤ 10`.
6. **Open:** emptiness of the sector, an effective cap on the central root, and a single explicit finite curve
   list.

## 9. Reproduction

```sh
nice -n 19 gp -fq squares/sector23/checks.gp < /dev/null                 # author, 0.05 s
nice -n 19 gp -fq reviews/squares-sector23/independent.gp < /dev/null    # referee, 0.4 s
```
