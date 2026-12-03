# Referee report on Programme A, part 3

Under review: [`barrier/programme-a/PART3.md`](../../barrier/programme-a/PART3.md) as committed on
`main` in `362d595`, with `part3_checks.py/.txt`, `boundary_permutation_check.py/.txt`,
`orientation_branch_check.py`, `signed_branch_check.py` and `signed_scan_packed.py/.txt`. The referee is
a different agent from the author and refereed PART2 just before ([`REVIEW-PART2.md`](REVIEW-PART2.md)).
The review was adversarial: every claim was attacked where an independent computation could fail.
Referee scripts in this folder start with `part3_`. The full log is
[`part3_checks.out`](part3_checks.out).

## Verdict

**No clear mathematical defect was found.** The strong claims survive, with wording and provenance
repairs and one evidence limit.

- **§1, exact rank four.** The theorem is **finiteness for each fixed rank-five lattice separately**,
  by Faltings on original curves of genus ≥ 2. It is ineffective and not uniform. What is uniform is
  the explicit finite **box** of exceptional directions. It is not an enumerated list, and its bound is
  `2D_*²` with `D_* ≈ 66^(16·22^83)`.
  - Binyamini–Novikov is applied correctly; I read Definition 4 and Theorem 1 at the source.
  - The new span-four steps check out: the all-pole baseline, the quadric-surface Gauss cases, the
    Eisenstein identity case, lattice packing and complementary Plücker coordinates.
  - The mixed-pole contact charge is inherited from the earlier attack, where it was internally
    audited. PART3's citation for it is wrong (B2). I read it but did not re-derive it.
  - Nothing is claimed for boards of marked rank ≤ 3 beyond a containment test, as PART3 states.
- **§2, the residual curve.**
  - "No real point on the smooth normalisation" is correct. The signed-graph argument holds for both
    signs of `D`. The linearisation `Diff(I − f′P)` has eigenvalues `1 − f′ω`, `1 − f′ω²`, which are
    nonzero for real `f′`. At `s = (3 − √5)/2`, `f′ = 1`: there `d` stops being a local coordinate,
    but the curve is not singular.
  - The claim survives an exact test that could have failed. Sturm counts on the residual polynomial
    over 256 real and 160 unit-circle fibres find **no** real point. The Latin control finds real
    points on 82 and 160 of the same fibres.
  - "Exactly four rational points" is correct as far as checked. Identity and transposition
    membership are confirmed in characteristic zero; the rectangle and diagonal-zero exclusions are
    verified.
  - Evidence limit: the three-cycle exclusion is a written valuation argument. Its identities are
    verified, but its case analysis was not independently confirmed. If it failed, the image would
    have six rational points instead of four. The residual would still carry no rational board.
- **Genus.** `10 ≤ g ≤ 7,624` and the 12 orientation branch points are correct. The exact genus is
  not used downstream.
- **§3 and §4.**
  - The role orbits (5 and 26) were recounted independently.
  - The overlap finiteness for two fixed rank-one gap words is correct within its stated scope.
- **Consistency.** PART3 uses nothing stronger than PART2 proves. The lower genus bound 10 needs
  PART2's repair B1. PART3 makes no use of the Lean crossing exclusion.

## What §1 proves, exactly

The structure of the argument, as checked:

1. Let `C` be an irreducible lifted curve through a physical point in a torsion translate of dimension
   at most four, and `B = C/H` its original root curve, `H ≤ μ₆` the scalar stabiliser. If
   `g(B) ≤ 1` then `H ≠ 1`, because `C` is neither rational nor an elliptic translate. Every
   coordinate is then nonconstant: a constant physical mark has nonzero `x` and `y` and is fixed by no
   scalar.
2. **Binyamini–Novikov bound.** At any point `T` and in any translate of dimension `s ≤ 4`, the
   one-dimensional branches of `V ∩ translate` through `T` have total immersion multiplicity at most
   `M = 66^(16·22^83)`. Riemann–Hurwitz for `C → B` then gives `2g(C) − 2 ≤ F_*`. The Gauss map has
   degree at most `F_*`.
3. **Contact charge.** The discriminant weight `12hd₀` is paid by ramification of the 9 mark maps and
   the 54 pair sums (≤ `810 r_C`), by the all-pole baseline `18M`, and by critical branches. Critical
   branches number at most `36hd_G`, by the Gauss quadric argument. Hence every elliptic projection has
   degree at most `D_* = 3M + 351F_*`.
4. **Lattice packing.** The degrees are the Hermitian norms of the coordinate rows on `Hom(A,E)`.
   Nonzero vectors have norm ≥ 2, so `det G > 1/4`, and Hadamard gives `|p_I| ≤ 2D_*²` for the
   primitive Plücker coordinates of the minimal direction.
5. **Fixed `R`.** A curve carrying a board of exact marked rank four has direction `ker R`, whose
   Plücker coordinates are those of `R` (complementary). If `R` is outside the box, every such curve
   has `g(B) ≥ 2`. Faltings then gives finitely many rational points on each curve, and the fourfold
   surface exclusion removes surfaces.

**What is proved.** Finiteness is proved **for each fixed lattice separately**, by Faltings on original
curves of geometric genus ≥ 2; it is ineffective. What is uniform over lattices is only the geometric
statement: low-genus curves have bounded Plücker direction. There is no uniform count and no height
bound. The "list" is a **box**:
- it contains all primitive decomposable `s`-vectors over `Z[ω]` (`s = 2, 3, 4`) with coordinates up to
  `2D_*²`, where `D_* ≈ 66^(16·22^83)`, together with torsion offsets in `E[2]^{9−s}` and
  `E[1−ω]^{9−s}`;
- it is finite and explicit as a bound, but it is not enumerated (PART3 says so);
- it is a superset of the true exceptional directions.

The excluded rank-five lattices are those with all 126 Plücker coordinates in the box. A sufficient
condition to be outside is `det(RR*) > 126(2D_*²)²`.

**Lower ranks.** For boards of marked rank at most three nothing is claimed beyond the test "the
direction of `W_R` contains no catalogue direction". PART3 itself notes that this test fails for
infinitely many rank-five lattices, since every lattice whose kernel contains a small catalogue
direction fails it. This is stated correctly in PART3.

**External and inherited inputs.**
- *Binyamini–Novikov, read at the source* (arXiv:1406.5959, "Multiplicities of Noetherian
  deformations"). Definition 4 (deflicity) and Theorem 1 match PART3's use. The setting is `n − 1`
  Noetherian equations in `n` variables plus one functional `ρ`. The deflicity counts isolated points of
  `ρ⁻¹(y) ∩ X` tending to `p`, and the bound is `(max(d,δ)(m+n))^{16(m+n)^{20n+3}}`.
  - PART3 uses `n = s` variables and the invariant logarithms of the translate.
  - The chain has `m = 18`: `(x,y)∘L_i` with `x′ = 2y`, `y′ = 3x²`. At the origin it uses
    `(u,v) = (X/Y, Z/Y)`, with `u′ = −1 + 48v²` and `v′ = −3u²`, rechecked here. Hence `δ = 2`.
  - The equations are `s − 1` general combinations of the six Cayley product equations (degree ≤ 3),
    and `ρ` is a general linear functional.
  - Excess components of the cross-multiplied Cayley equations lie on the coordinate boundary. A curve
    with nonconstant coordinates is therefore a one-dimensional component of the cut, and prime
    avoidance makes general combinations work.
  - The constants `M = 66^(16·22^83)` and `69^(16·23^103)` (`s = 5`) are the theorem's bound.
- *Inherited from the earlier attack.* The local contact charge for mixed pole patterns
  (`ek ≤ 18r_P + 12r_+`) and the no-pole critical classification were written and internally audited
  in the earlier attack's rank-three degree theorem. PART3 reuses them verbatim. I read them and found
  them consistent, but did not re-derive them. PART3's link for this input points to
  `reviews/prior-cubes/REVIEW.md`, which does not referee it.
- *Prior results at their review level.* The fourfold surface exclusion (re-derived by this project's
  referee) and the elliptic-translate exclusion (refereed).

**New span-four steps, checked here.**
- The all-pole baseline: `ek ≤ 18·ℓ_max` follows from the two support alternatives, and the branch
  count at `O⁹` is at most `M`.
- The Gauss case analysis in `P³`:
  - one nonzero phase quadric containing the nondegenerate image;
  - on a smooth quadric, the tangent line lies in a ruling, so a ruling projection ramifies (≤ `2d_G`);
  - on a cone, the vertex costs ≤ `d_G` and the projection to the conic ≤ `d_G`;
  - plane pairs are impossible.
- The Eisenstein identity case: unique factorisation with arbitrary phases still forces two alternating
  slope classes.
- The ledgers `810 = 18·9 + 12·54`, `2106 = 810 + 6·216` and `1098 = 810 + 216 + 72`.
- The covolume bound `det G ≥ π^s/(3^{s/2}s!) > 1/4` for `s = 2, 3, 4` (0.45 at `s = 4`).
- The complementary Plücker identification and `C(9,5) = 126`.

**Also checked in §1.**
- The quantitative bound `P ≤ 2(D_* + 1098b)²` and the resulting genus floor
  `g ≥ 1 + (√(P/2) − D_*)/2196`. The ledger is `12hd₀ ≤ 18M + 2106F_* + 1098hb` with `h ≤ 6`.
- The `s = 5` constant `69^(16·23^103)`.
- The remarks on rank-four lattices (Ueno, general type, no Faltings-type conclusion) claim no
  finiteness and are stated with their limits.

## §2: the residual curve

**The open chart: all cells nonzero, `D ≠ 0`.** Each step was checked by hand, and the polynomial
identities were replayed with `signed_branch_check.py`.
- **`D < 0`.**
  - All `t > 0` and `ε₀ε₁ε₂ = 1`, since column products of paired products are squares.
  - Two negative scales would give one column of three positive angles, with sum `2π` against row
    sums 0. So all scales are positive.
  - PART2's odd-cycle argument then gives the cyclic Latin array.
- **`D > 0`.**
  - All `t < 0`, and the minority-sign product carries the unique positive abscissa.
  - Each column has two negative readings, so the positive slots form a derangement, all in one role.
  - After `t ↦ 1/t`, `ε₀ε₁ε₂ = −1`. A single negative scale would put three readings with `|W| < 1`
    in one column, so all scales are negative.
  - With `s = −t ∈ (0,1)`, the facts `A > 1`, `B < 1` and the signs of `A′`, `B′` make `v = f(u)`
    increasing.
- **Local uniqueness at Latin points.**
  - I derived `f′ = (2s² − 2s + 1)/(s(s² − 2s + 2))` from the same identities.
  - Hence `f′ = 1 ⟺ (s − 1)(s² − 3s + 1) = 0`, i.e. `s = (3 − √5)/2`. There `d` is not a local
    coordinate along the Latin curve.
  - `Diff(I − f′P)` still has rank 2, because `1 − f′ω ≠ 0` for real `f′`. The Latin branch is the
    only complex branch at every real point of the chart.
- **Independent exact test that could fail** (`part3_real_test.gp`).
  - A real board with `D > 0` has real Cayley readings and real `d`. One with `D < 0` has `|x| = |d| = 1`.
  - Using the primitive residual `f(x,d)` from PART2, with its inversion symmetry checked, I counted
    exactly (Sturm) the real roots `x` of `f(·, d)` for 256 rational `d ∈ R`. I also counted the
    unit-circle roots for 160 values `d = (1 + iτ)/(1 − iτ)`, via `x = (1+is)/(1−is)`.
  - Result: **no residual root on any of the 416 fibres.** The Latin factor, as a control, has real
    roots on 82 of the real fibres and unit-circle roots on all 160.
  - This is exact per fibre, not a proof for all `d`. A real arc would have shown up on an interval of
    fibres.
- **No real point on the normalisation.** A real place would carry a real arc. The arc meets the
  boundary in finitely many points, so it would have real points on the open chart, which the theorem
  excludes. Hence the normalisation has no real point, and in particular no rational point. This uses
  only the open-chart theorem and finiteness of the boundary.

**Rational points of the projective image (exactly four).**
- **Support reduction.** Real boundary points have a zero cell. The Fermat case analysis gives the
  candidates: permutations; a full row and column (killed by the three conics); the six rectangles;
  and the diagonal-zero circulant line. Partial zero matchings with one or two zeros are excluded by
  the common discriminant. Checked; the case list is complete.
- **Identity membership.**
  - `part3_boundary_branches.py` recomputes the leading equations in characteristic zero over
    `Q(ω)`: the conics divided by `q²` give `u, v, w = ωx, ωy, ωz`, and the balances divided by `q` give
    `F₁ ∝ yz(y + ω²)` and `F₂ ∝ yz(z − ω)` (with `x = 1`).
  - The solution `y = −ω², z = ω` is nondegenerate (determinant `3(1 + i√3)/2`). It reduces modulo 7
    with `ω = 2` to the author's `(3, 2)`. So the branch exists over `C` by the analytic implicit
    function theorem; the mod-7 certificate is a valid alternative proof (Hensel over `Z₇[[q]]`).
  - A Newton continuation from the original seven equations confirms the branch for `q` down to
    `10⁻³`. It is non-Latin (class spread 2) with `D ≠ 0`.
- **Transposition membership.**
  - The leading system `A² + (ω−1)B = B² − (ω−1)A = 0` has the solution `A = ω − 1`, `B = 1 − ω`, with
    determinant `9ω`; modulo 7 this is the author's 4.
  - Continuation from the original equations follows a non-Latin branch with `g₂₀/q⁴ → ω − 1` and
    `D ≠ 0`.
  - The author's certificates (`boundary_permutation_check.py`) replay exactly. They are proofs of
    membership via the formal implicit function theorem, not mere consistency checks.
- **Rectangles.** The contact-order argument is correct. `part3_cycle_identities.py` verifies the
  balance identity `(ac)³ − (bd)³ = v³ − w³ − (S − v³)(v³ − q³)` and the conic factorisation. Order
  `3m` against order `4m` is a contradiction.
- **Diagonal-zero line.** The normal-derivative determinant is that of the circulant `(0, b, a)`, equal
  to `a³ + b³`. At the only other rational point `b = −a` there are exactly two smooth branches: the
  line and the Latin branch. Checked.
- **Three-cycles: evidence limit.**
  - The algebraic inputs are verified: the cell labelling, `(x − y)(y + c) = c²`,
    `a_i³ = C + z_i`, `(e_i⁻)³ = z_i − L`, and the drift identity.
  - The order case analysis was read but not independently confirmed. A numerical probe near these
    singular boundary boards proved unreliable (ill-conditioned Newton without the weighted scaling)
    and was discarded.
  - Impact if the step failed: the image would have six rational points, all degenerate, and the
    normalisation would still have none.

## §2: genus bracket and branch count (question 3)

- **Compact model.** I recomputed the intersection numbers on `T³ × P¹`: degree 250 over the d-line and
  75 over each `T` factor. With `K = −2J` the dualising degree is `2500`, hence `p_a = 1251`, as
  `part3_checks.py` replays. A component of a complete intersection with `h⁰(O) = 1` has geometric genus
  at most `p_a`, so `g_o ≤ 1251`.
- **Orientation fixed points.** I redid the enumeration of fixed points of the inversion:
  - at `d = 1`: the 8 all-`A_F` tuples (2 on the diagonal, 6 residual) and the 6 tuples of the single
    admissible cyclic order `(A₀, A_F, A_∞)`; the reversed order fails `u_i = v_{i+1}`;
  - at `d = −1`: only the two homogeneous tuples, both on the diagonal.

  So there are **exactly 12** on the residual. The ratio equation `8R² − 11R + 8 = 0` was replayed.
- **The genus relation.** `g_value = (g_o − 5)/2` and `g_root = (9g_o − 61 + 3b_o)/2` follow by algebra
  from a degree-9 `(Z/3)²` Kummer cover with inertia 3 at each of the `b_o/2` branch places and none at
  the orientation fixed places. With `g_o ≤ 1251` and `b_o ≤ 3·6·75 = 1350` this gives
  `g_root ≤ 7624`, as stated.
- **The lower bound 10** is PART2's. It inherits the repair B1 of `REVIEW-PART2.md` (mod-p
  birationality, checked there).
- **The exact genus is not used downstream.** Faltings needs only `g ≥ 2`, and §2 makes the residual's
  rational points unconditional anyway: its normalisation has no real point.

## §3: parallel triples (question 4)

- **Role orbits.** `part3_parallel_direct.py` recounts the orbits from the definition, independently of
  the author's script. Orbits are taken under simultaneous row and column permutations, with
  reflections exchanging forward and backward slots, and same-graph triples excluded. The counts are 5
  (negative: `AAB 1, ABB 3, BBB 1`) and 26 (positive: 7, 9, 9, 1 by number of `E` packets), both
  identical.
- **The real reduction is correct.** Each transition `u ↦ f_{i+1}^{-1}(u − d)` is decreasing, so their
  composition has at most one fixed point. The Jacobian `1 − ∏f_i′ > 0` makes the real locus a graph
  over `d`. The monotonicity inputs for B and E were checked: for E, `(q² − 1)/4` increases and
  `2q(q+1)/(q−1)²` decreases on `q > 1`.
- **Scope.** These are necessary patterns only. PART3 claims dimension ≤ 1 and no genus, existence or
  finiteness, and says so.

## §4: two fixed rank-one gap words (question 4)

The overlap argument is correct for **fixed** words with **distinct** overlap image curves:
- the two strip shapes are rational curves;
- their projections to the shared row (parallel case) or to the shared rectangle (perpendicular case)
  are nonconstant;
- two distinct image curves meet in finitely many points, and the common nonzero entries fix the
  relative scale.

The conclusion is finiteness of geometric matchings, rational or not. It is per pair of words and
alignment, not uniform. Coincident images are left open, as PART3 says.

## Consistency with PART2 and with Lean (question 5)

- **PART2.** PART3 uses PART2's residual polynomial (bidegree (210,120) in `(d,x)`), its absolute
  decomposition, its genus ≥ 10, the eigendifferential Gauss map, the good directions `𝒰_5` and the
  monotonicity of §2. None is used in a stronger form than PART2 proves. The genus bound 10 needs
  PART2's repair B1.
- **Lean.** `EffectiveHeights/ProgrammeASecond.lean` proves the crossing exclusion
  `crossing_scaled_packets_excluded`, through `crossing_affine_shape_eq` and
  `crossing_cubic_eq_three_iff` in `CrossingFermat.lean`. PART3 does not use it, and contains no Lean
  claims of its own.

## Findings

### (a) Clear defects

None.

### (b) Fixable gaps and repairs

- **B1. README (i) overstates the form of the result.**
  - "An explicit finite list of exceptional directions" should be "an explicit finite box of
    exceptional directions, not enumerated, with Plücker coordinates up to `2D_*²`,
    `D_* = 3M + 351F_*`, `M = 66^(16·22^83)`".
  - "The physical rational boards are finitely many" should say "the physical rational boards of
    **exact marked rank four** with that relation lattice are finitely many, for each lattice
    separately (Faltings, ineffective)".
- **B2. Provenance of the contact charge (§1, "Earlier boundary charge").**
  - The mixed-pole charge `ek ≤ 18r_P + 12r_+` and the critical no-pole classification are taken from
    the earlier attack's rank-three degree theorem, where they were internally audited.
  - PART3 links to `reviews/prior-cubes/REVIEW.md`, which does not referee them.
  - Repair: cite the actual earlier source and label this input "earlier attack, internally audited;
    extended to span four here". The README status then reads "written; refereed here except for this
    inherited local analysis".
- **B3. README (ii) mixes two statements.**
  - "No real point of the normalisation" follows from the signed-graph theorem alone.
  - "Exactly four rational points of the image" uses Fermat, the support analysis, the two membership
    certificates and the three exclusions.
  - Repair: state them separately, each with its own evidence. In particular say that the three-cycle
    exclusion rests on a written valuation argument.

### (c) Weak concerns

- `part3_checks.py` asserts `16·3^s > (s!)²`, which is not the covolume inequality used. The inequality
  used is `4π^s > 3^{s/2}s!`, equivalent to `det G > 1/4`. Both hold for `s = 2, 3, 4`, so this is a
  script slip only.
- PART3's lower genus bound 10 is PART2's. It is complete only with PART2's repair B1 (mod-p
  birationality), which was checked in `REVIEW-PART2.md`.
- The finiteness in §1 cannot be made effective as written. The box is far beyond enumeration, so the
  statement is purely qualitative. PART3 says the box is not enumerated.

### (d) Optional remarks

- The identity-board certificate can be stated in characteristic zero
  (`y = −ω², z = ω`, determinant `3(1+i√3)/2`), and likewise the transposition (`A = ω − 1`,
  `B = 1 − ω`, determinant `9ω`). Neither needs reduction modulo 7.
- PART3 §1 still refers to PART2's finiteness "in its mixed-axis sector". `REVIEW-PART2.md` D1 notes
  that a single crossing pair from A–F already suffices.

## Statements safe to put in the README

Paste-ready status-table row (replaces the PART3 row):

> | II | Programme A, third report. (i) Low-genus directions are bounded: every original curve of geometric genus ≤ 1 that carries a physical board and lies in a torsion translate of dimension ≤ 4 has its minimal Eisenstein direction in an explicit finite box (Plücker coordinates up to `2D_*²`, `D_* ≈ 66^(16·22^83)`; not enumerated). Hence, for each fixed saturated rank-five relation lattice outside this box, the physical rational boards of **exact marked rank four** with that lattice are finitely many (Faltings; per lattice, ineffective; no height or sector hypothesis). Boards of marked rank ≤ 3 on `W_R` are covered only if the direction of `W_R` contains no catalogued direction, which fails for infinitely many lattices. (ii) The residual curve of the diagonal three-conic locus: its smooth normalisation has no real point, so it carries no rational board. Its projective image has exactly four rational points, the identity and the three transposition boards. Its genus lies between 10 and 7,624 (12 orientation branch points); the exact genus is open. (iii) Parallel triples on the six branches: 5 role patterns remain at negative and 26 at positive discriminant (necessary patterns, curves at most; no genus or existence claim). (iv) Two fixed rank-one gap words with distinct overlap curves have finitely many matchings | **Refereed** (no clear defect; wording and provenance repairs). (i) Written proof: the new span-four steps and the Binyamini–Novikov bound (checked at the source) are refereed; the inherited local contact analysis of the earlier attack is read, not re-derived; it uses the refereed surface and elliptic-translate exclusions. (ii) Real-point claim: written proof, refereed, with an independent exact Sturm test on 416 fibres. Rational-point count: memberships confirmed in characteristic zero, rectangle and diagonal-zero exclusions checked, three-cycle exclusion written only. Genus upper bound refereed; lower bound from Part 2. (iii) Recounted independently. (iv) Refereed | no | [`barrier/programme-a/PART3.md`](barrier/programme-a/PART3.md), [`reviews/programme-a/REVIEW-PART3.md`](reviews/programme-a/REVIEW-PART3.md) |

Statements safe to quote, each with its level:

1. *(Written proof, refereed; one inherited local step read but not re-derived.)* There is an explicit
   finite box of Eisenstein directions containing the minimal direction of every original curve of
   genus ≤ 1 that carries a physical board and lies in a torsion translate of dimension ≤ 4. For every
   fixed saturated rank-five relation lattice outside it, the exact-rank-four physical rational boards
   with that lattice are finitely many. The box is not enumerated, and the finiteness is per lattice
   and ineffective.
2. *(Written proof, refereed; independent exact test.)* The residual three-conic curve has no real
   point on its smooth normalisation. In particular it carries no rational board, with or without
   positivity.
3. *(Written proof, refereed except the three-cycle case analysis.)* Its projective image has exactly
   four rational points: the identity and the three transposition boards, all degenerate.
4. *(Refereed.)* Its geometric genus lies between 10 and 7,624. The exact value is open, and nothing
   depends on it.
5. *(Refereed; enumeration recounted independently.)* For parallel triples on the six displayed
   branches, 5 and 26 decorated role patterns remain. Each spans at most a curve; nothing more is
   claimed.
6. *(Refereed.)* Two fixed rank-one gap words whose overlap image curves differ have finitely many
   board matchings.

## Reproduction

From `reviews/programme-a`. It needs Python with sympy, mpmath and python-flint, plus PARI/GP. Every
process stays below 250 MB; the run takes about eight minutes under load.

```sh
PYTHON=python3 GP=gp ./part3_run_all.sh      # writes part3_checks.out
```

The runner does the following:
- replays the author's four scripts and compares two of them byte for byte;
- runs `part3_parallel_direct.py`, `part3_cycle_identities.py` and `part3_boundary_branches.py`;
- regenerates the residual polynomial with `cayley_resultant.py 0 --emit-polynomial`, converts it with
  `part3_topari.py`, and runs `part3_real_test.gp`.

`signed_scan_packed.py` was replayed separately at bounds 25, 1000 and 2000 (none found; the 10,000 run
needs 1.6 GB). It agrees with the direct enumeration in `part2_direct_checks.py` up to 25; both are
empty, so this is a weak check. The scan carries no proof in PART3.

## What was not checked

- The inherited mixed-pole local contact analysis (`ek ≤ 18r_P + 12r_+`) and the
  phase-adjusted-sum nonconstancy. They were read, not re-derived.
- The case analysis of the three-cycle exclusion, beyond its identities. My numerical probes near
  singular boundary boards were unreliable without the weighted scaling and were discarded.
- The Koszul computation `h⁰(O) = 1` for the compact model (plausible, not redone).
- The local series at the mixed orientation fixed points (replayed only, via
  `orientation_branch_check.py`).
- The noncoset claims for the B and E row curves in §3.
- The polar-degree claim for gap strips in §4 (read).
- PART3's own replay of `signed_scan_packed.py` at 10,000, which needs 1.6 GB.
