# Referee report on `classical/rank2-uniform/`

## Verdict

**No clear mathematical defect.** All four claims are correct as the report itself states them. Each was
re-derived by hand and tested with my own code. The fixes needed are about wording and labelling, mostly
in the README row.

| # | Claim | Verdict | Level after this review |
|---|---|---|---|
| (i) | The Gram and metric system `R` admits a rational rank-two family with `q/μ` and the largest integral pair determinant unbounded | **Correct.** Replayed. Re-checked exactly with independent code built from the definitions in SPEC, `patterns.md`, PART4 and PART5 | Exact computation (two independent checkers) plus a refereed written argument for unboundedness |
| (ii) | The family fails a word floor; the all-place inequality (1) excludes its normalised Gram neighbourhood for `h ≥ 13`, uniformly in `d` | **Correct** | Written proof, refereed. Checked numerically on 439 packets. Uses two safe intervals from the earlier attack (Prior) |
| (iii) | Two subcases of the pure singleton sector are excluded | **Correct, in the zero-error leading model** under the joint preferred-sum condition. There is no quantitative threshold | Written proof, refereed |
| (iv) | `1 − ω` coupling: isogenous depth = pole depth + absolute Cayley-log depth; determinant test; equal-profile trichotomy; finite menu in the sector `F_λ ≥ αh` | **Correct at every place above a prime `p ≥ 5`, including `p | d`.** It is false at 2 and 3, and the report does not claim those primes | Written proof, refereed. Checked exactly on rational points of 16 twists and on the 227 archived grids |

**Priority 1, claim (iv).** The identity is exact and every deduction drawn from it holds. It is a local
fact about one mark: the isogeny sends the residue discs of the two kernel flexes `(0, ±4√d)` into the
formal group, at depth `v_p(t)/3`.

It is not the cross-axis coupling the main line needs:

- It never relates one axis to the opposite axis.
- Its determinant test has content only at primes where all nine isogenous depths are positive.
- The sector `F_λ ≥ αh` is not known to contain any board.

The report says as much in its §5. Treat (iv) as a correct ingredient, not the missing identity.

**Question 4.** The family of claim (i) **satisfies (12a)** of Programme B Part 6 for every `n ≥ 0`
(§4 below). So (12a) does not remove it, and claim (i)'s conclusion survives adding (12a) to `R`.

## 1. Claim (iv): the `1 − ω` coupling, re-derived

**The isogeny.** On `y² = x³ + k` put `λ = 1 − ω` and `λP = P + (−[ω]P)`, with `[ω](x,y) = (ωx, y)`.

- The chord through `(x, y)` and `(ωx, −y)` has slope `−2y/((ω−1)x)`.
- With `(ω−1)² = −3ω` and `1 + ω = −ω²`, the chord gives `x(λP) = −ω²(x³+4k)/(3x²)`.
- Hence `t(λP) = −(t+4)³/(27t²)` for `t = x³/k`. This is invariant under the sixth-power isomorphisms, so
  it holds on `y² = x³ + 16D` and on the normalised `y² = x³ + 1`.
- `deg λ = 3` and `ker λ = {O, (0, ±√k)}`, where `t = 0`.

**The depth identity.** Take `p ≥ 5`, so 4 and 27 are units, and `e(P) = (−v(t))⁺/6` with `v(p) = 1`:

- `v(t) < 0` gives `v(t′) = v(t)`.
- `v(t) > 0` gives `v(t′) = −2v(t)`.
- `v(t) = 0` gives `v(t′) = 3v(t+4) ≥ 0`.

Hence `e(λP) = e(P) + v(t)⁺/3`. With `Y² = t + 1` and `f = (Y+1)/(Y−1)`:

- `v(t) > 0` forces `Y ≡ ±1`, and since `Y+1` and `Y−1` differ by the unit 2, `|v(f)| = v(t)`.
- `v(t) ≤ 0` gives `v(f) = 0`.

So the boxed identity holds. Nothing in this uses `p ∤ d`, only that `t` is rational.

`f(Z_ab) = F_a/F_b` up to inversion comes from refereed PART4 §2. The identity uses only `|v(f)|`, so the
orientation of the cell marks does not matter.

**Normalisation.** In the units of the six-label metric, the Cayley term is **twice** the local summand
`(1/6)|v_p(F_a/F_b)| log p` of `d_ab`. Globally this is consistent: `ĥ(λZ) = 3ĥ(Z) ≈ ĥ(Z) + 2d_ab` by
PART4 (3). Stating the identity in metric units would prevent a factor-2 slip downstream (optional).

**Bad primes and the real place.**

- At 3, `e(λP) = e(P) + 1/2` on the formal group: `λ` has valuation `1/2`.
- At 2 the term `t + 4` breaks the case split. The replay shows explicit failures at both primes.
- The archimedean place does not enter: `F_λ` sums over `p ≥ 5` only, and the floor's `−0.677` covers 2,
  3 and ∞. The local heights `e_v ≥ 0` at 2, 3 and ∞ are simply dropped.

**Primes dividing `d`.** Write `r = v_p(16d) mod 6`. The report's lower bounds `1/3` (for `r = 2, 4`) and
`1/6` (for `r = 1, 5`) are correct. A direct case split on `v_p(x)` gives the sharp bound
`e_p(λP) ≥ r/6` for `r ∈ {1, 2, 4, 5}`. For `r = 3` the depth can be zero. The replay observes exactly
`1/6, 1/3, 2/3, 5/6` (optional strengthening, §6).

**Determinant filtration (`p ≥ 11`, all nine `y_c > 0`).** This is correct.

- `t` is rational, so a positive `y_c` is at least `1/6 > 1/(p−1)`, and the formal log is isometric.
- Rational torsion is killed in the formal group.
- Cramer's relation gives `v_p(det(w_a,w_b)) ≥ min(y_a,y_b) − min_c y_c`.
- The single-direction-class and "whole class occurs" statements follow, since the coefficient ratios
  are ratios of nonzero minors.
- The bound `36·log(2h/(√3μ))` uses `|det| ≤ 2h/(√3 μ)` (planar Hermite) and 36 pairs.

**Equal positive profile.** The case analysis is correct. A brute-force enumeration of all integer
triples with cross differences in `{0, ±1}` and equal sums finds only three zero-difference patterns:

- all nine;
- one axis;
- a corner plus the opposite block.

**Isogenous floor and sector.** Both are correct.

- For a nontorsion word `Q`, `λQ` lies in the common formal subgroup at every `p ≥ 5`.
- `ĥ(λQ) = 3ĥ(Q)`.
- `ĥ(R) ≥ Σ_v e_v(R) − 0.677` holds for every finite point over any number field (PART4 (3), refereed
  exceptional-place bounds), which gives `3μ ≥ F_λ − 0.677`.
- The sector arithmetic is right: `μ ≥ αh/6` when `h ≥ 1.354/α`, then `q/μ ≤ 24/α` and
  `Δ ≤ 12/(√3α)`.

Two side observations:

- `F_λ` dominates the ordinary common pole depth at `p ≥ 5`. So the floor gains over the Prior
  `formalFloor` only through Cayley contact, at the price of a factor `1/3`.
- At ramified primes the floor gives a Lang-type bound, `μ ≥ (1/18)·Σ_{p≥5, r_p≠0,3} r_p log p − 0.226`
  with the sharp constants.

**Numerical and exact tests** (my code, no shared code with the author):

- `lambda_identity.gp` computes `λP = P − [ω]P` **directly** with PARI's `elladd` over `ℚ(ω)`. It covers
  104 rational points on 16 twists, chosen so that `v_p(16d) mod 6` takes every value 1–5:
  - `t(λP)` agrees with the formula in 104 of 104 cases;
  - the depth identity holds in 903 of 903 place checks at `p ≥ 5`, including `p | d`;
  - `|v(f)| = v(t)⁺` holds at 1,430 of 1,430 primes of `ℚ(√d)`, 240 of them with positive Cayley depth;
  - all 132 ramified-bound checks pass;
  - `ĥ(λP) = 3ĥ(P)` to about `10⁻³⁶`;
  - the floor has minimum margin `0.464`.
- `grid_labels.gp` uses the 227 archived eight-cube grids, with the missing root completed as a real cube
  root and all cell `t` rational:
  - 27,018 of 27,018 checks of `|v(F_{P_i}) − v(F_{Q_j})| = v_p(t_ij)⁺` pass, with balance at every place;
  - 473 places have all nine isogenous depths positive;
  - every equal profile is one of the three patterns: 319 all nine, 50 one axis, 74 corner plus block.
- `filtration.gp` builds 84 rank-two configurations with 251 marks of positive Cayley depth. The
  determinant inequality holds on 3,024 independent pairs. `3μ ≥ F_λ − 0.677` holds everywhere, with
  minimum margin `1.35`.

## 2. Claim (i): the feasible unbounded family

**Replay.** The author's three commands run cleanly. My own checker, `family_check.py`, does not read the
author's code and takes only the nine parameters and the moving cell from the report. It verifies in
exact arithmetic, at `n = 0, 1, 2, 5, 10, 100, 1000, 10⁶`:

- **Gram.** Rank exactly two; nine distinct unit vectors with no opposites.
- **Cone.** The Gram is a nonnegative combination of the `patterns.md` generators: singleton
  `E_cc + α₁F_e₁ + α₂F_e₂` with `α ∈ {1, −1/2}`, plus signed same-axis units. I used a *comonotone*
  coupling of the two phase marginals instead of the author's product coupling. Membership needs only
  every opposite entry in `[−1/2, 1]`.
- **Metric.** Nine balanced two-label cuts of weight `1/4`. The cross distances equal the cell heights
  (zero residual).
- **PART4.** All of the following hold:
  - the pair bound (4), `J(g) ≤ d ≤ H_a + H_b`;
  - the aggregate parallel mixed-depth equation, with zero baselines and phase-1 mass in `[0, d_same]`;
  - all 60 pentagonal choices;
  - the Gram consequence (6) in both orientations;
  - the centroid bound.
- **PART5.** All of the following hold:
  - the detour bound (3), `0 ≤ T ≤ Δ`;
  - the rectangle inequality (4);
  - the cell estimate (5);
  - `h ≤ R + C`;
  - the block scalar (2);
  - a singular four-contrast Gram;
  - `R, C ≥ 1/2` and `h/R, h/C < 100`.
- **Hard word.** `|v₅ + v₇ − 2v₀|² = 1930/22321` against the demand `66721/66963` at `n = 0`.

**Lattice.** I computed the generated lattice exactly: an integer basis, then Lagrange–Gauss reduction,
cross-checked with PARI `mathnf`/`qfminim`. The lattice is extremely fine **already at the base point**:

- `μ ≈ 2.36·10⁻¹⁴`;
- `q/μ ≈ 1.1·10¹⁴` on both axes;
- largest integral pair determinant about `4.2·10¹³`.

Along the family `μ ≤ 4k²t²/(1+t²)`, falling to about `2.4·10⁻³⁰` at `n = 10⁶`. The unboundedness
statement and its proof are correct; the moving cell only makes "unbounded" literal. The author's
checker prints only a crude bound (`μ ≤ 3621.6` at `n = 1`), but the written argument does not rely on it.

**Does `R` contain what it says?**

- It does for the 45-entry cone, the balanced metric, the PART4 global inequalities (3)–(6) with the
  centroid bound, the PART5 inequalities (1)–(5) with the rank tests, distinctness, non-opposition and
  both diameter bounds.
- PART4's local mixed-depth identity (1) is imposed only **in aggregate**, as the report says.
- PART4 §4 (Fermat gap readings and the gap product formula) is **not** part of `R`. Those are identities
  on further marks that `R` does not model.

So "the PART4–PART5 inequalities" should be read as the global homogeneous inequalities. The README
wording "the earlier inequalities of the Gram route" is acceptable with that reading (fixable gap 5).

**Relation to earlier rows.** PART5 §4 (refereed) already gave rank-two Gram families with unbounded
`h/μ` satisfying the PART4–PART5 inequalities, but with three repeated marks per line. The increment here
is nine distinct, non-opposite marks together with the 45-entry local cone and the aggregate mixed
depths. The README row could say so.

## 3. Claims (ii) and (iii)

**(ii), the word floor.** At `n = 0` the word `v₅ + v₇ − 2v₀` (anti-diagonal through cell 0) has squared
norm `0.0865`, while its type-1 demand is `0.9964`. Along the family the squared norm stays at most `4/25`
and `g₅₇ ≥ 49/50`. My sampled minimum of `g₅₇ − |w|²` is `0.908`, against the claimed bound `0.82`.

**(ii), the all-place inequality (1).** `ĥ(Z_a+Z_b−2Z_c) ≥ X¹_{T,c} − (5 + log2 + ½log3 + 0.522)`, which
is `> C_ab − 8.2`. I re-derived it place by place from refereed `rank-two-gap.md` §2 and §4:

- **`p ≥ 5`:** `e(S) = d + γ ≥ d + 2x`, so `e(Q) = d_c ≥ x`.
- **2:** isometry beyond depth 1, `e(2Z_c) = d_c + 1`; the loss is at most `log 2` when `x ≤ 1`.
- **3:** `e(S) ≥ d_c + 2x − 1`; the loss is at most `½log3`.
- **∞:** with `|u| ∈ [½e^{−e}, 2e^{−e}]` for `e ≥ 2` and period at least 1, `e(Q) ≥ d_c − log12` when
  `x > 5`; otherwise the loss is at most 5.
- **Rational correction:** `0.522`.
- **Last step:** `C_ab ≤ X¹ + 2.825/2`. The resulting constant `8.177` is below `8.2`.

The neighbourhood statement follows: the gap is `0.82 − 0.17 = 0.65`, and `8.2/0.65 < 13`. It is uniform
in `d`.

Numerically, `word_floor.gp` tests (1) on 439 primitive positive packets. It includes designed type-1
excess at good primes (up to depth 10 at `5³⁰`), at 2, at 3 and at the real place, with `X¹` up to
`30.6`. The minimum margin is `8.50` for the first form and `10.15` for the `C_ab − 8.2` form.

**(iii), equal-norm and strict-interior subcases.** I checked every step of report §3:

- mixed real/nonreal atoms are impossible against an independent pair;
- the `(s+tω)` expansion forces `t = 0`;
- slope bags propagate through `K₃,₃`, colour classes are axes, and the ratios are `±1`;
- the torsion test works on `0`, `C₂` and `C₃`, using the refereed menus and the `ω`-fixed order-three
  labels at positive rank;
- in the equal-norm case analysis, the `1/10, 9/10` eigenvalue identification is correct, and so are the
  two-slope and one-slope cases.

`profiles_check.py` confirms the two algebraic identities numerically.

**What (iii) does not give.** It is a **zero-error leading-model** statement. Mass at places with
independent preferred sums is dropped as `O(log(2+h/μ))`, so it gives no threshold `h₀`. The report's
"Open" paragraph says this; the summary line and the README row do not (fixable gap 2).

## 4. Consistency with Programme B Part 6, (12a)

On free vectors, (12a) reads `v_ij + v_kl ≠ v_il + v_kj` for every rectangle. For claim (i)'s family:

- The five rectangles that avoid the moving cell `(0,0)` are fixed and unequal. This was checked exactly.
- Each of the four rectangles through `(0,0)` could close only if `v₀₀` equalled one specific fixed
  vector. None of those four is of the form `U(1/(100n))` for an integer `n ≥ 1`.
- At every sampled `n` all nine rectangles are unequal.

The model is torsion-free, so the family passes (12a) under any torsion labels.

**What this implies for the wording of claim (i).**

- (12a), which is unrefereed, does **not** remove this family. Adding (12a) to `R` leaves claim (i)
  intact.
- (12a) is an exact non-equality, so it removes no open set. It cannot supply the positive margin `η`
  that a certificate needs (report §5).
- The README's PART6 row ("in particular it excludes … the unbounded lattice family that satisfied all
  earlier scalar constraints") refers to the Coupled Packets III family `v_ij = (1, N(3i+j+1)+[i=j=0])`,
  not to this one.
- Claim (i) can safely add: "the family also satisfies the rectangle non-equality (12a) of Programme B
  Part 6".

**An adjacent inconsistency** (not in the reviewed report). This report's §2 shows that the Coupled
Packets III family violates two **refereed** constraints for every `N ≥ 1`, which I confirmed exactly at
`N = 1, 2, 5, 50`:

- the transversal upper bound (`g₄₈ = 1 + 45N²` against `h₀ + 1.934`);
- the PART5 cell estimate (5).

So the PART6 README phrase "satisfied all earlier scalar constraints" is inaccurate. That family satisfied
only the diameter-ratio constraints. Recommend narrowing that phrase when PART6 is refereed.

## 5. Inputs from the earlier attack (Prior) and unrefereed inputs

| Where | Input | Status |
|---|---|---|
| (ii), inequality (1) | Diagonal lower correction `−0.5216` (used as `0.522`) and transversal upper residual `2.825` | **Prior** (earlier attack's Gram report, refereed there), rechecked in [`reviews/sameaxis`](../sameaxis/REVIEW.md) §3. The report labels them "refereed elsewhere"; the README row should name them |
| (iii), leading condition | Determinant estimates of `rank-two-gap.md`, which use the **Prior** uniform floor `0.074` for the covolume. Some uniform positive floor is needed so that `log(2+h/μ) = o(h)` uniformly in `d` | Refereed here, with a Prior input. Not stated in report §3 (fixable gap 3) |
| §1 (context only) | Naive-height interval `log8/6`, `log5/6`; Prior `formalFloor` | Prior, refereed there; not used in (i)–(iv) |
| §1 (context) | The earlier 499-atom model | Prior; described, not used |
| (i), (iii), (iv) | SPEC formulas, PART2 (selected floor `0.677`, common kernel, torsion menus), PART4, PART5, `patterns.md` cone, `rank-two-gap.md`, no exact opposites | Refereed in this repository. The cone is refereed in [`reviews/gram-cone/REVIEW.md`](../gram-cone/REVIEW.md) §4, although `patterns.md` still calls it "unrefereed" (stale label in that file). No exact opposites is also kernel-checked in Lean |
| (iv) | Nothing from the earlier attack | Prior-free |
| §2 | Coupled Packets III family | Unrefereed source, used only as a test object; the test is self-contained |
| §5 | `rank2-classes` search | Unrefereed, and labelled so in the report |
| §5 | Voutier–Yabuta (external); root transfer (refereed explicit-Habegger) | Not part of (i)–(iv); not checked here |

## 6. Findings, by kind

**Clear defects.** None.

**Fixable gaps.**

1. **(iv) scope.** The report's summary and the README row say "finite-place" coupling. The identity holds
   at places above `p ≥ 5`, including `p | d`, and fails at 2 and 3 (shown in the replay). Say "at every
   place above a prime `p ≥ 5`".
2. **(iii) scope.** Add "in the zero-error leading model, under the joint preferred-sum condition; no
   height threshold" to the report's summary and the README row.
3. **The leading condition in report §3** is argued only at `p ≥ 11`. Add one sentence for the remaining
   places:
   - at `2, 3, 5, 7` the loss is bounded (`rank-two-gap.md` §3);
   - at the real place, where type-1 singleton mass can be macroscopic, use the elliptic-log determinant
     of `rank-two-gap.md` §4, with loss `O(log h)`;
   - name the uniform floor that makes `log(2+h/μ) = o(h)` (Prior `0.074`, or a computed Prior-free
     substitute).

   The argument is right once these refereed pieces are cited; without the real place, the `t = 0` step
   would lack its real/real atom.
4. **Prior labels for (ii).** The README level column should list the two Prior safe intervals.
5. **Contents of `R`, README (i).** State that the PART4 local mixed-depth identity enters only in
   aggregate and that PART4 §4's gap readings are not part of `R`.

**Weak concerns.**

- (iv)'s value for the main line is uncertain (verdict above). Its tests need all nine isogenous depths
  positive, which fails at exactly the places the report's §5 names as the residual.

**Optional remarks.**

- Sharp ramified constants `r/6` for `r = v_p(16d) mod 6 ∈ {1, 2, 4, 5}`, and the resulting Lang-type
  floor.
- State (iv) in metric units: twice the local summand of `d_ab`.
- Mention that `q/μ ≈ 10¹⁴` already at the base point.
- Cosmetic: in the `C₃` step of the torsion test, the equation `(τ_rj + τ_r2) + (τ_sj + τ_s2) = 0` refers
  to the *other* positive column `1 − j`. The conclusion is unaffected.

## 7. What I did not check

- Report §5: the error transfer (`18.80`, `40`, `h > 40/η`), the root transfer and Voutier–Yabuta
  constants, and the class table.
- Report §3 "finite menu for large dependent records". I re-derived its arithmetic
  (`(3/2)m₀ − 0.677`, `5/η`) but did not test it.
- The "exact finite description" of the balanced cone. I read the argument, which is the standard
  generator set of `{z ≥ 0 : Σ b_s z_s = 0}`, but did not test it.
- The refereed inputs themselves (`rank-two-gap.md`, `0.677`, torsion menus, PART4–PART5, the cone), beyond
  the uses above.
- The second §2 example's preferred-sum failure. I checked only its metric numbers (cross 1, columns 1,
  rows `3/2, 3/2, 2`).
- Literature on the `λ`-identity. It is elementary in nature, and I make no novelty claim either way.

All height values in my scripts are floating point (numerical evidence). The valuation, label, lattice
and Gram checks are exact.

## 8. Reproduction

Run in bash from the repository root, with PARI/GP 2.17.4 and Python 3 (standard library). The whole block
takes about three minutes on one core.

~~~sh
scratch="$(mktemp -d)"
for n in "" 1 1000; do
  nice -n 19 python3 -B classical/rank2-uniform/witness.py $n | nice -n 19 python3 -B classical/rank2-uniform/check_witness.py
done
nice -n 19 python3 -B reviews/rank2-uniform/family_check.py > "$scratch/family_check.out"
nice -n 19 python3 -B reviews/rank2-uniform/profiles_check.py > "$scratch/profiles_check.out"
nice -n 19 gp -fq reviews/rank2-uniform/lambda_identity.gp < /dev/null > "$scratch/lambda_identity.out"
nice -n 19 gp -fq reviews/rank2-uniform/filtration.gp < /dev/null > "$scratch/filtration.out"
nice -n 19 gp -fq reviews/rank2-uniform/word_floor.gp < /dev/null > "$scratch/word_floor.out"
nice -n 19 gp -fq reviews/rank2-uniform/grid_labels.gp < /dev/null > "$scratch/grid_labels.out"
for f in family_check profiles_check lambda_identity filtration word_floor grid_labels; do
  diff <(grep -v Warning "$scratch/$f.out") reviews/rank2-uniform/$f.out && echo "$f: same"
done
~~~

| File | Checks |
|---|---|
| `family_check.py` | Claim (i), exact, own code: Gram, cone, metric, PART4/PART5 homogeneous tests, generated lattice (`μ`, `q/μ`, `Δ`), (12a), hard word, and both §2 side examples |
| `profiles_check.py` | Equal-profile trichotomy by enumeration; the two algebraic identities of report §3 |
| `lambda_identity.gp` | Claim (iv) on rational points, with `λ` computed directly; the 2 and 3 failures; ramified bounds; heights and floor |
| `filtration.gp` | Determinant filtration and the isogenous floor on constructed rank-two configurations |
| `word_floor.gp` | Inequality (1) on packet curves |
| `grid_labels.gp` | The label form of (iv) and the equal profiles on the 227 archived grids |

## Statements safe to put in the README

Status-table row (replaces the current claim-(i)–(iv) row):

| I | Marked rank two, uniformly in the class: what the Gram and metric constraints can and cannot do. (i) The homogeneous system of all 45 leading Gram entries in the 229-generator local cone, the balanced six-label metric, the global homogeneous inequalities of Gram-route parts 4–5 (the parallel mixed-depth identity only in aggregate), nine distinct non-opposite marks and both axial diameter bounds admits an explicit rational rank-two family with `q/μ` unbounded on both axes and unbounded largest integral pair determinant (already `q/μ ≈ 10¹⁴` at its base point). It also passes Programme B's rectangle non-equality (12a). No certificate built from these constraints alone can bound `q/μ` or `Δ` or exclude rank two. (ii) For every packet of a positive board, `ĥ(Z_a+Z_b−2Z_c) > ⟨Z_a,Z_b⟩ − 8.2` (all places, uniform in `d`); hence no board whose normalised Gram is entrywise within `1/100` of the family has `h ≥ 13`. (iii) In the zero-error leading model with pure singleton layers and the joint preferred-sum condition, two subcases are impossible: all nine cell norms equal (phase endpoints and torsion included), and all transversal pairings strictly inside their phase intervals with every off-axis pair independent. No height threshold. (iv) At every place above a prime `p ≥ 5`, including `p ∣ d` but not at 2 or 3, `e_p((1−ω)Z_ab) = e_p(Z_ab) + |v_p(F_a/F_b)|/3`. Consequences: a determinant test at primes `p ≥ 11` where all nine isogenous depths are positive; equal positive isogenous profiles have ordinary pole support all nine, one axis, or a corner plus the opposite block; `3μ ≥ F_λ − 0.677`, so `F_λ ≥ αh` with `h ≥ 1.354/α` gives `q/μ ≤ 24/α` and `Δ ≤ 12/(√3α)`. Uniform exclusion of rank two remains open | (i) exact computation, re-checked independently by the referee; (ii)–(iv) written proofs, **refereed** (no defect; scope repairs). (ii) uses two safe intervals of the earlier attack's Gram report (Prior, refereed there, rechecked in the same-axis referee); (iii) rests on refereed determinant estimates that use the Prior floor `0.074`; (iv) is Prior-free and checked exactly on 104 rational points of 16 twists and on all 227 archived grids | `s0 = 6`: refereed; no anomalous-index hypothesis used | [`classical/rank2-uniform/`](classical/rank2-uniform/REPORT.md), [`reviews/rank2-uniform/`](reviews/rank2-uniform/REVIEW.md) |

The same content, one statement at a time:

1. **(i)** The system `R` admits the explicit rational rank-two family of the report, with `q/μ` and the
   largest integral pair determinant unbounded. The family also satisfies (12a) of Programme B Part 6.
   *Exact computation (two independent checkers) plus a refereed written argument.*
2. **(ii)** Inequality (1), and the consequence `h < 13` on the `1/100`-neighbourhood of the family's
   normalised Grams, uniformly in `d`. *Written proof, refereed; two Prior safe intervals; numerically
   checked on 439 packets.*
3. **(iii)** The equal-norm and strict-interior singleton subcases are impossible in the zero-error
   leading model under the joint preferred-sum condition. There is no height threshold. *Written proof,
   refereed.*
4. **(iv)** At every place above `p ≥ 5`, including `p | d`:
   `e_p((1−ω)Z) = e_p(Z) + v_p(t(Z))⁺/3 = e_p(Z) + |v_p(F_a/F_b)|/3`. It is false at 2 and 3. *Written
   proof, refereed; exact checks on rational points and archived grids.*
5. **(iv), consequences.** The determinant filtration, the equal-profile trichotomy, the floor
   `3μ ≥ F_λ − 0.677` with its sector bounds, and the ramified contribution to `F_λ` (sharp form `r/6`).
   *Written proofs, refereed; numerical checks.*
