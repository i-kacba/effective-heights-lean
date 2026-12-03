# Review: full-support relation curves (`squares/fibrations/FULL-SUPPORT.md` at 6d9bfdb)

Adversarial referee from a different model family. Under review:
[`squares/fibrations/FULL-SUPPORT.md`](../../squares/fibrations/FULL-SUPPORT.md),
[`full_support_check.py`](../../squares/fibrations/full_support_check.py) and
[`full_support_quotients.py`](../../squares/fibrations/full_support_quotients.py) as committed at 6d9bfdb, with the
README row of that commit. Background: the earlier norm-five work and its review
([`reviews/squares-profile-curves/REVIEW.md`](../squares-profile-curves/REVIEW.md) §3, where the genus 25 was "only
partly verified").

## Verdict

**I could not break claims (i)–(iii) as stated in the report. One sentence of the README row claims more than is
proved.**

- **(i), the genus formula.**
  - Every term re-derives: the self-intersection, the four delta contributions, the two fixed-point counts and the
    root cover.
  - The root genus also follows from a second route I give below, which agrees.
  - **Independently of the report's singularity analysis**, numerical monodromy on my own plane equations gives
    exactly the formula's plane, CM and signed genera, together with the branch count of the signed cover, in both
    cases I could finish (§1):
    - the unbalanced norm-five profile `(1,5,2)`, which is outside the residual list but satisfies every hypothesis:
      `39, 18, 85`, with 16 branch places;
    - the balanced control `(1,1,2)`: `4, 1, 13`, with 12 branch places.
  - **Not replayed numerically:** the norm-five triangle `(2,5,3)` and the residual `(1,9,2)`. Their runs (401 and
    454 branch points at about two minutes each) were stopped at the owner's wind-down after 8 points each. So the
    genus 25 of the triangles still rests on the written proof. That proof is now re-derived line by line, and the
    same formula is confirmed numerically on a balanced and an unbalanced case.
  - `(1,10,7)` (`218, 108, 3505`) is too large for monodromy. Its tangent-exception analysis (`A₃, A₃, A₅`, delta
    `7` instead of `3`) re-derives by hand.
- **(ii) on six profiles with my own code**, all agreeing with the report's table:
  - the 29 profiles recounted from the refereed residual table;
  - plane degree `2Q−2−β` and removed factor `d²s^β`;
  - absolute irreducibility;
  - `β, f, p` and distinct polar tangents;
  - `h = 0` exactly, in the number field of every candidate;
  - root square-class rank 4, that is 16 components, numerically.

  My plane polynomials, written from the definitions, are **identical** to the repository's.
- **(iii) is correct as stated:**
  - every quotient by a subgroup of the exhibited group maps onto `U`, so its genus is at least `g(U) ≥ 25`;
  - every degree-two map from a root component has target genus at least `min(g(U), ⌈(g(R) − 32g(U) − 31)/2⌉)`,
    which is 11, 25 and 9 for the balanced, regular unbalanced and `(1,10,7)` rows. This is Castelnuovo–Severi on
    the root component and `U`, with the compositum alternative handled; it applies to every involution, inside or
    outside the group.
- **Not excluded, and the report says so:** maps of degree at least three, and quotients by larger subgroups outside
  the group.
- **Also not excluded:**
  - targets through the plane curve `B` or the signed curve `C`, whose own involution quotients the same method
    bounds only by genus 1 and 3;
  - descent curves (étale covers followed by quotients);
  - small isogeny factors of the Jacobians;
  - correspondences.

**Fixable defect (README row).** "So there is no small curve on which Chabauty could be tried as it was for
`(0,5,1)`" does not follow. The `(0,5,1)` Chabauty target was a genus-two **descent curve over `Q(√2)`**, not a
quotient of the root curve. Its root components' smallest quotient has genus 5; see the tail review. Descent curves
of this kind are outside the report's statement. The safe wording is in the README row at the end.

## Per-claim table

| Claim | Verdict | How checked |
|---|---|---|
| (i) genus formula; `52, 25, 853` (norm five) and `218, 108, 3505` (`(1,10,7)`) | correct | each term re-derived; root genus by a second route; numerical monodromy on own equations for `(1,5,2)` and `(1,1,2)` (the runs for `(2,5,3)` and `(1,9,2)` were not completed) |
| (ii) for all 29: integral plane curve, 16 integral components over `Q`, group of order 32 | correct on the sample of six; written argument re-derived | own certificates (`fs_checks.py`), own root-rank test (`fs_rootrank.py`), own plane equations identical to the repository's |
| (iii) no quotient of genus ≤ 8 by the group or by any involution; larger subgroups and automorphism groups open | correct as stated | Castelnuovo–Severi re-derived; bounds recomputed for all 29 |
| README row, Chabauty sentence | overreach | see Verdict |

## Clear defects

None in the report.

## Fixable gaps

1. **README overreach.** See the Verdict. Replace the "so … Chabauty" clause by the exact scope: "the root
   components have no quotient of genus ≤ 8 by the sign and CM group or by any involution; maps of degree at least
   three, descent curves (the kind of target used for `(0,5,1)`), small Jacobian factors and the plane and signed
   curves' own symmetries are not addressed".
2. **The scope sentence should name `B` and `C`.** The involution bound is a statement about the **root
   components** `R`. For the plane curve `B` and the signed curve `C`, Castelnuovo–Severi with `U` gives only
   `g(Y) ≥ ⌈(g(B) − 2g(U) − 1)/2⌉ = ⌈(2 − β − f − p)/2⌉`, at most 1, and `g(Y) ≥ (g(C) − 4g(U) − 3)/2 = 5 − 2β − 2f − p`,
   so 3 for balanced rows and `(1,10,7)`, and 5 for regular ones. A hypothetical extra involution of `B` or `C` with an elliptic or
   genus-3 quotient is not excluded. It would give a map of degree 32 or 16 from `R`, which the report already
   leaves open ("no exclusion for all maps of degree at least three"). The sentence "curve methods have no small
   target for full-support relations" should not be read as covering `B` and `C`.
3. **Replay scope.**
   - `full_support_check.py` computes the genera only for the two triangles. There the "independent" cross-check
     re-evaluates the same delta and fixed-branch bookkeeping with a different organisation, not an independent
     genus computation.
   - `full_support_quotients.py` hard-codes the formulas with `h = p = 0`.
   - The plane equations come from the shared module `squares/effective/curves.py`.

   My own equations, certificates and the two completed monodromy runs supply independent checks.
4. **Commit message.** It says "obstruction page updated", but commit 6d9bfdb does not touch
   `squares/OBSTRUCTION.md`. This is cosmetic.

## Weak concerns

- **Integrality hypothesis.** The formula is proved under geometric integrality of the plane curve, which is
  certified only for the 29. For unbounded words integrality is open, as the report says. The uniform consequences
  for every integral full-support word are nevertheless clean: `g(U) ≥ 16` (`Q ≥ 30`, `h ≤ 2`), and every
  involution quotient of `R` has genus at least 9.
- **The `(1,10,7)` row.** It rests on the hand analysis of the finite tangency, which I re-derived but could not
  compute: the plane curve has degree 298.

## Details

### (i) Re-derivation

Notation as in the report: `A = ker(a,b,c) ⊂ E³`, and `Γ ∈ |2ΣD_i| − βΔ`.

**Intersection numbers.**

- `D_i² = 0` and `D_iD_j = n_k²` (the projection to two polar coordinates is an isogeny), so
  `(2ΣD_i)² = 8Q`.
- `Δ·2ΣD_i = 6` and `Δ² = 0`, so `Γ² = 8Q − 12β` and `p_a = 1 + 4Q − 6β`.

**Deltas.**

| locus | delta |
|---|---|
| `Q − 3` pair-pole nodes | 1 each (the leading form `c_iv² + c_ju²` is non-degenerate) |
| triple pole | 6, or 3 with the diagonal removed; `+2` at a tacnode (`p = 1`) |
| three finite diagonal points, unbalanced | 1 each |
| three finite diagonal points, balanced | 0 (the residual branch is smooth) |
| finite diagonal points, `f = 1` | `A₃, A₃, A₅`: deltas `2, 2, 3` |
| off-diagonal critical points | `4h` |

The finite diagonal entries rest on two facts:

- the restricted form `diag(1,−2,1)` on `n·z = 0` is degenerate iff `nᵀdiag(1,−2,1)⁻¹n = a² − b²/2 + c² = 0`;
- the null-direction coefficients are `(a²−c²)²/2` and `3(a²+c²)(a²−c²)²/4`. These are non-zero because `a ≠ c`,
  and the function is even, so completing the square does not change the leading term.

The off-diagonal criterion `(y₋, −2y₀, y₊) ∥ (a,b,c)` is the vanishing of `dF` on `T_A`. A zero ordinate forces all
ordinates to vanish, which is the diagonal case.

**Result.** `g(C) = 3Q − 5 − 4f − 2p − 4h`.

**`g(B)` and `g(U)`.**

- Inversion fixes `16 − 4β − 4f` branches: `4 − β` at the origin, 6 at the even-slot pair poles, `6 − 3β − 4f` at
  the diagonal.
- CM fixes `8 − 2β − 2f − 2p` points of `B`, because `ker(1−i) = ker(1+i) = {O, T₀}`.
- Riemann–Hurwitz gives the report's `g(B)` and `g(U)`.

**`g(R)`, a second route.** `C̃ = [2]*C` is a connected étale 16-fold cover, so `g(C̃) = 16g(C) − 15`.
Inversion on `C̃` fixes exactly the lifts in `A[2]` of the `4 − β` origin branches: `16(4 − β)` points. Hence

```
g(R) = 8g(C) − 23 + 4β = 24Q − 63 + 4β − 32f − 16p − 32h,
```

the report's formula, obtained without the inertia bookkeeping of `R → B`.

**Connectivity of `C̃`.** I re-derived it:

- `Γ₁·Γ₂ = Γ²/2` for the two halves under an index-2 isogeny;
- each local intersection is at most the delta of the point, and each singular point has two preimages;
- `Σδ ≤ Q + 8` (balanced) or `Q + 18` (unbalanced) is less than `Γ²/4 = 2Q − 3β` for `Q ≥ 30`.

**Numbers.**

- `(2,3,5)` and `(2,5,3)`: `Q = 38`, `β = 1`, so `52, 25, 853` and plane degree 73.
- `(1,10,7)`: `Q = 150`, `f = 1`, so `218, 108, 3505`.

### (i) Independent numerical genera (`fs_monodromy.py`)

**Method.**

- `K(d, s)` is my own plane polynomial (`fs_plane.py`: own division-polynomial recursion and the Kummer condition,
  both checked against the group law over `F_10007`).
- `U` is `G(T, s) = 0` with `T = d²`. I compute the local monodromy of the `n = deg_s G` roots around every root of
  the square-free discriminant and around `∞` by adaptive tracking with chordal matching, then apply
  Riemann–Hurwitz.
- `B` is the pull-back by `d ↦ d²`.
- `C → B` is the double cover by `y₀² = (1 − d²)/d³`, ramified at the places over `d = 0, ±1, ∞` with odd index.

No delta, fixed-point or inertia count of the report is used.

| profile | in the 29? | `n` | distinct discriminant roots | `g(U)` | `g(B)` | `g(C)` | branch places `C → B` | formula `(g(U), g(B), g(C), 16−4β−4f)` |
|---|---|---|---|---|---|---|---|---|
| `(1,1,2)` (control; norm 2) | no | 9 | 11 | 1 | 4 | 13 | 12 | `1, 4, 13, 12`; the earlier referee's Singular run gave `4, 1` |
| `(1,5,2)` (unbalanced; norm 5) | no | 10 | 146 | 18 | 39 | 85 | 16 | `18, 39, 85, 16` |
| `(1,9,2)` (unbalanced) | yes | 10 | 454 | not completed (8 of 454 points) | | | | `60, 123, 253, 16` |
| `(2,5,3)` (norm-five triangle) | yes | 25 | 401 | not completed (8 of 401 points) | | | | `25, 52, 109, 12` |

### (ii) Sample of six profiles (`fs_checks.py`, `fs_rootrank.py`)

| profile | `Q` | `β f p` | removed, degree | absolutely irreducible | polar tangents | `h = 0` | genera `C, B, U, R` | root rank |
|---|---|---|---|---|---|---|---|---|
| `(2,3,5)` | 38 | 1 0 0 | `d²s`, 73 | `F₁₀₁`, smooth point | 3 distinct | exact | 109, 52, 25, 853 | 4 |
| `(2,5,3)` | 38 | 1 0 0 | `d²s`, 73 | `F₁₀₁` | 3 distinct | exact | 109, 52, 25, 853 | 4 |
| `(1,10,7)` | 150 | 0 1 0 | `d²`, 298 | `F₁₀₁` | 4 distinct | vacuous: the only root gives `x₀ = 0`, the diagonal | 441, 218, 108, 3505 | 4 |
| `(4,7,7)` | 114 | 0 0 0 | `d²`, 226 | `F₁₀₁` | 4 distinct | exact | 337, 165, 81, 2673 | 4 |
| `(6,5,7)` | 110 | 0 0 0 | `d²`, 218 | `F₁₀₁` | 4 distinct | exact | 325, 159, 78, 2577 | 4 |
| `(1,3,8)` | 74 | 0 0 0 | `d²`, 146 | `F₁₀₁` | 4 distinct | exact | 217, 105, 51, 1713 | 4 |

**The certificates.**

- **Absolute irreducibility.** The polynomial is irreducible over `F_p`, of full degree, with a smooth `F_p`-point.
  A factorisation over `F̄_p` into Galois-conjugate factors would make every `F_p`-point singular. Full degree
  transfers absolute irreducibility to `Q`.
- **`h`.** For every irreducible factor `φ` of the eliminant other than `s`, `G(−A₋/B₋, s)` is evaluated exactly in
  `Q[s]/φ`; a non-zero value means no critical point lies on the curve.
- **Root rank.** Quadratic characters of the eight cells at about 400 points over `F_1000003`. The cell subsets with
  constant character form a space of dimension 4 in every case, which is rank 4 and 16 components. This is
  numerical evidence.
- **Recount.** All 29 table rows recomputed from the formula with my indicators agree with the report.
- **Consistency with the repository.** My polynomial equals the repository's `equation(profile)/(d²s^β)` exactly
  (ratio 1) for `(2,3,5)`, `(2,5,3)`, `(1,10,7)`, `(4,7,7)`, `(1,9,2)`.

### (iii) Involutions and what is not excluded

**Castelnuovo–Severi.** Let `R → Y` have degree 2 and `R → U` degree 32 (`|G| = 32`, acting faithfully).

- If `k(Y)k(U) ≠ k(R)`, then `k(U) ⊂ k(Y)` and `g(Y) ≥ g(U)`.
- Otherwise `g(R) ≤ 2g(Y) + 32g(U) + 31`.

`g(R) − 32g(U) = 81 − 28β − 32f − 16p` (`h` cancels), that is 53, 81, 49, 65, so `g(Y) ≥ 11, 25, 9, 17`. Over the
29 the minimum is **9**, for `(1,10,7)`. The genus-≤-8 statement is therefore sharp for this method.

**Not excluded:**

- quotients by subgroups of order at least 3 outside the group, including groups that contain an involution outside
  it (they are quotients of a genus-≥-9 curve and can be smaller);
- maps of degree at least 3 from `R`, for which Castelnuovo–Severi with degree 3 and 32 gives no bound;
- in particular maps through `B` or `C` (Fixable gap 2);
- descent curves;
- isogeny factors of small dimension in `Jac R`;
- correspondences.

The report's own §4 and §5 statements of what remains open are accurate. Only the README "so" clause goes beyond
them.

## What I did not check

- The inertia list of §4 and the genus of every intermediate subgroup quotient. They are not needed for the claims:
  every such quotient maps onto `U`.
- The tacnode (`p = 1`) case. It does not occur in the list.
- **Numerical genera for any of the 29 listed profiles.** The monodromy runs for `(2,5,3)` and `(1,9,2)` were
  stopped at the wind-down after 8 of about 400 branch points. Larger rows, such as `(1,10,7)` with plane degree 298,
  were not attempted. The script supports resumable shares; at precision 38 a single process needs roughly 15 hours
  for `(2,5,3)`.
- An unbalanced test of norm 4, `(1,1,4)`: its run hit a 30-minute cap and was abandoned. `(1,5,2)` covers the
  unbalanced formula.
- A proof of root rank 4 beyond the written connectivity argument and the character test.
- The full automorphism groups, as the report also leaves them open.

## Reproduction

From `reviews/squares-fibrations/` with Python 3, python-flint and cypari2:

```sh
nice -n 19 python3 -I fs_plane.py          # division maps and Kummer relation vs the group law
nice -n 19 python3 -I fs_checks.py         # claim (ii) on six profiles, about 6 s
nice -n 19 python3 -I fs_rootrank.py       # root rank 4 at F_1000003, about 30 s
FS_PREC=38 nice -n 19 python3 -I fs_monodromy.py 1 1 2   # about 20 s
FS_PREC=38 nice -n 19 python3 -I fs_monodromy.py 1 5 2   # about 6 min
scratch="$(mktemp -d)"                                   # the two large cases in two shares each
for p in "2 5 3" "1 9 2"; do
  for j in 0 1; do FS_PREC=60 nice -n 19 python3 -I fs_monodromy.py $p $j 2 "$scratch" & done; wait
  FS_PREC=60 python3 -I fs_monodromy.py $p combine 2 "$scratch"   # about an hour per case
done
```

The author's replays (`full_support_check.py --triangles`, the full check, `full_support_quotients.py`) pass; output
in [`author_replay_full_support.out`](author_replay_full_support.out). Monodromy outputs:
[`fs_monodromy.out`](fs_monodromy.out).

## Statements safe to put in the README

Paste-ready row:

| II | Magic squares of squares, the geometry of full-support relation curves (a negative result for one kind of curve method). For a relation with all three coefficients non-zero (primitive magnitudes, even sum, norm at least five) whose plane curve is geometrically integral, the plane curve, its quotient by complex multiplication and each root component have genera `(3Q−12+2β−2f−2p)/2−2h`, `(3Q−18+4β)/4−h` and `24Q−63+4β−32f−16p−32h` (`Q` the sum of squares of the coefficients; `β, f, p, h` explicit indicators); `52, 25, 853` for both norm-five profiles and `218, 108, 3505` for `(1,10,7)`. For all 29 residual full-support profiles of norm at most ten the plane curve is geometrically integral and the root curve has 16 geometrically integral components over `Q`, each with a rational sign and complex-multiplication group of order 32. No root component of these 29 has a quotient of genus at most eight by a subgroup of that group (all such quotients have genus at least 25) or by any involution whatever (genus at least 9). Not excluded: maps of degree at least three (including through the plane curve or the signed curve), quotients by larger groups outside the exhibited one, descent curves of the kind used for `(0,5,1)`, small Jacobian factors | **Refereed** (adversarial review by an agent of another model family: no defect in the report; every term of the genus formula re-derived and the root genus by a second route; the formula confirmed by independent numerical monodromy on the referee's own equations for an unbalanced norm-five test profile and a balanced control (the runs for the triangles and `(1,9,2)` were not completed); claim (ii) reproduced with own code on six profiles, plane equations identical to the repository's; the README clause about Chabauty corrected) | index 2: refereed | [`squares/fibrations/FULL-SUPPORT.md`](squares/fibrations/FULL-SUPPORT.md), [`reviews/squares-fibrations/REVIEW-FULL-SUPPORT.md`](reviews/squares-fibrations/REVIEW-FULL-SUPPORT.md) |

Safe statements, with levels:

1. **Genus formula** (plane, CM, signed, root) for full-support relations with geometrically integral plane curve.
   *Written proof, independently refereed*; the plane, CM and signed genera confirmed by independent numerical
   monodromy for `(1,5,2)` (unbalanced, norm five) and `(1,1,2)` (balanced control).
2. **The norm-five triangles have plane, CM and root genera `52, 25, 853`; `(1,10,7)` has `218, 108, 3505`.**
   *Written proof, independently refereed.* There is no direct numerical genus for these profiles: the monodromy
   runs were stopped.
   `(1,10,7)` was checked by hand only.
3. **For the 29 residual full-support profiles of norm ≤ 10: geometrically integral plane curves, 16 geometrically
   integral root components over `Q`, a rational sign and CM group of order 32 on each.** *Exact computation and
   written proof; the computation reproduced independently on six profiles; root rank 4 checked numerically.*
4. **No root component of these 29 has a quotient of genus ≤ 8 by a subgroup of that group (all have genus ≥ 25) or
   by any involution (genus ≥ 9).** *Written proof, independently refereed.*
5. **Open, explicitly:** maps of degree at least three, through the plane and signed curves among others;
   quotients by larger groups outside the exhibited one; the full automorphism groups; descent curves; small
   Jacobian factors; integrality for unbounded words.
