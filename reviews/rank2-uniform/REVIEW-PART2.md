# Referee report on `classical/rank2-uniform/PART2.md`

Reviewed as committed on main at `f7bb053`: `PART2.md`, `part2_check.py` and `part2_model_check.py`.

## Verdict

**No clear mathematical defect.** I could not break any of the four claims. Each was re-derived by hand
and tested with my own code, which shares nothing with the author's: direct p-adic group law, direct
31-adic marks, and an independent exact model check.

| # | Claim | Verdict | Level after this review |
|---|---|---|---|
| (i) | Coherent rectangle: `e(V) = e(A) + e(C)` at `p ≥ 11` when the four corners reduce to one point with unit abscissa and ordinate; at marked rank two, unequal depths force divisibility of a fixed relation coefficient | **Correct.** Both hypotheses are needed: without a unit abscissa the inequality itself fails, and a two-torsion reduction gives only `≥`. The rank-two constant `28h/μ` is right | Written proof, refereed; 105 direct p-adic rectangles; the leading coefficient `x₀y₀/18` confirmed |
| (ii) | Formulas (1); the `p = 31` family with all individual depths zero and contrasts `−n/4` (sideways `−n/3`) | **Correct.** Verified by direct 31-adic computation for `n = 1, 2, 3`, also after perturbing the labels inside the stated congruence neighbourhood. "Does not transfer" is a **local** statement about one mechanism (§2) | Written proof, refereed; exact p-adic check |
| (iii) | Second rational family: Gram, metric and scalar word tests, no opposites, (12a), `q/μ` unbounded; fails the shared-place determinant test | **Correct**, and **stronger than stated** (below) | Exact computation, two independent checkers; the strengthening is an exact LP with a dual certificate |
| (iv) | The residual table of §5 | **Accurate**; two small additions recommended (§4) | — |

**The strengthening.** The report shows that its own singleton allocation fails the determinant test.
I solved the exact LP over the 229-generator local cone of `patterns.md` for the base Gram. **Every**
local allocation puts singleton mass at least `9759/10000 · h₀₀` at the centre `(0,0)`. The value is
certified by an exact dual vector.

All nine Eisenstein determinants of the preferred sums there are nonzero, so all of this mass lies in the
independent branch. In the leading model the family is therefore excluded as a **Gram matrix**, not only
as an allocation. This uses the refereed determinant estimates and the Prior floor `0.074` for the
`O(log h)` charge.

**For the main line, claim (i).** It is a genuine exact cross-axis identity: the alternating word over
two rows and two columns has depth equal to the row depth plus the column depth. But it applies only at
**coalescing primes**, where both incident axial differences are deep at the same prime and the common
reduction is a unit point.

At a prime where only one axis is deep, the four corners do not share a residue disc and the identity
says nothing. That is exactly the configuration the squares proof handles with the opposite-axis common
depth. Its rank-two consequence is a budget `Σ |a_p − b_p| log p ≲ log(28h/μ)`, so it helps only together
with a bound on `h/μ`. Treat it as a partial coupling, not the full one.

## 1. Claim (i): the coherent rectangle identity, re-derived

**Setting.** Let `p ≥ 5` and take the normalised model `y² = x³ + 1`, `f = (y+1)/(y−1)`.

- `d log f = −2dy/(y²−1) = −2dy/x³`. With `ω = dx/(2y) = dy/(3x²)` this is `d log f = −(6/x)ω`, a unit
  multiple of `dℓ` when `x(P₀)` is a unit.
- On the residue disc of `P₀`, `z = f/f(P₀) − 1` is an integral power series in the formal parameter of
  `P − P₀`, with unit linear term. So `v(z(P)) = e(P − P₀)`.
- The inverse series `L(z) = ℓ(P − P₀)` has integral derivative, so its degree-`j` coefficient has
  valuation at least `−v_p(j)`.

**The corners.** The rectangle Cayley identity `f₀₀f₁₁ = f₀₁f₁₀` follows from `f(Z_ij) = F_{P_i}/F_{Q_j}`
(refereed PART4 §2; orientation consistent up to simultaneous inversion). It gives the corners
`z = 0, u, v, u + v + uv`.

**The logarithm of `V`.** `ℓ(V) = L(u+v+uv) − L(u) − L(v) = (L₁ + 2L₂)uv + …`. The terms of degree
`j ≥ 3` have depth at least `a + b + (j−2)·min(a,b) − v_p(j)`.

- This exceeds `a + b` for every `j ≥ 3` when `min(a,b) ≥ 1/6` and `p ≥ 11`. The worst case is
  `j = p`, `(p−2)/6 > 1`.
- The formal log is isometric at depth `> 1/(p−1)`.

**The leading coefficient.** Use `s = log(1 + z) = log f − log f₀`:

- `dL/ds = −x/6`;
- `d²L/ds² = −(1/6)·(dx/dℓ)·(dℓ/ds) = −(1/6)(2y)(−x/6) = xy/18`;
- this equals `L₁ + 2L₂` at `P₀`.

Hence `e(V) = a + b` exactly when `x(P₀)y(P₀)` is a unit (18 is a unit at `p ≥ 5`), and `e(V) > a + b`
when `y(P₀) ≡ 0`. On a raw model with `K² = B` the coefficient becomes `xy/(18B)`, which is `1/54` at
`(4, −4)` on `y² = x³ − 48`, as in the report.

**The rank-two cost.**

- `A, C, V` have heights at most `4h, 4h, 16h`.
- Cramer's rule, planar Hermite and the rational torsion exponent at most 3 give a relation with
  `|m| ≤ 3·8h/(√3μ/2) = 27.7·h/μ < 28h/μ`.
- At a coherent prime with `0 < a < b`, the valuations `a`, `b`, `a+b` of the three logarithms force
  `v_p(m_A) ≥ b − a` if `m_A ≠ 0`. If `m_A = 0`, then `m_C ≠ 0` and `v_p(m_C) ≥ a`. This is the
  ultrametric inequality.
- The relation is global, so one coefficient carries all such primes.

Correct.

**Tests** (`part2_coherent.gp`). The corners are built from the Cayley coordinate alone; `A, C, V` are then
formed with PARI's `elladd` on p-adic points, and depths are read from abscissae.

- **C1.** 105 rectangles at `p ∈ {11, 13, 17, 31, 37, 101}` on `k ∈ {1, 4, −48}` (where `k` is a square),
  with `(a, b)` up to `(2, 5)`, `(3, 3)`, `(4, 1)`: `e(V) = e(A) + e(C)` in all 105.
- **C2.** `ℓ(V) ≡ (x₀y₀/18)·uv` holds in 42 of 42 cases, using PARI's `ellformallog`.
- **C3.** Two-torsion reduction (`v(y₀) = 1`): `e(V) = a + b + 1 > e(A) + e(C)`, in line with the
  inequality-only claim.
- **C4.** Non-unit abscissa (`v(x₀) = 1`): `e(A) = a + 1`, `e(C) = b + 1`, `e(V) = a + b + 1`. So
  `e(V) < e(A) + e(C)`, and **the inequality fails without the hypothesis**. The hypothesis is necessary,
  not just convenient.
- **C5.** `p = 5, 7` with integral depths: equality in 16 of 16 cases. The restriction `p ≥ 11` is needed
  only for the fractional depths `≥ 1/6` of the ramified normalising field. Those I did not test.
- **C6.** The dependent-branch expansion (3), `f(Z_a)f(S − Z_a) − 1 = −6ℓ(S)/x_a + O(ℓ²)`, holds in
  16 of 16 cases.

## 2. Claim (ii): the finite pairing formulas and the 31-adic family

**Formulas (1)** follow by polarisation:

- `⟨P, Q⟩ = (ĥ(P+Q) − ĥ(P−Q))/4`, with the local height `e·log p` at `p ≥ 5`, where `Ξ_v = 0` (SPEC).
  This needs `R_± ≠ O`, as stated.
- With `e_λ = e + |v(f)|/3` (Part 1 §4, refereed in [`REVIEW.md`](REVIEW.md)), the isogenous summand is
  `B_e + (|v f(R₊)| − |v f(R₋)|)/12`.
- The sideways version follows from `2⟨Z,Z′⟩ = (ĥ(R_ω) + ĥ(R_{ω²}) − 2ĥ(R₁))/3`, with denominator 18 for
  the isogeny change.

**Formula (2)** is the identity `e_λ = (−v t)⁺/6 + (v t)⁺/3` written in `F = f(D_i) = η/β_i³`. The three
cases `v(F) > 0`, `< 0`, `= 0` check by hand. The chord identity `f(D_i)β_i³ = η` comes from the chord
product of PART6 (now refereed).

**The family** (`part2_family31.gp`). The marks are built from SPEC §1 with 31-adic cube roots `≡ 1`.
`λ = 1 − ω` is computed directly as `P − [ω]P`, for both 31-adic embeddings of `ω`. For `n = 1, 2, 3`:

- all nine marks reduce to `(4, −4)`, with `16D ≡ −48`;
- all nine ordinary depths, all eighteen `λ`-depths and all Cayley valuations are 0, and there are no
  opposites;
- every same-axis pair has `e(P−Q) = n`, `e(P+Q) = 0`, `e(λ(P+Q)) = 0` and `e(λ(P−Q)) = n`;
- the contrasts are exactly `[−n/4, −n/4, −n/4, −n/3]`: ordinary symmetric, isogenous for both
  embeddings of `ω`, and sideways;
- all nine rectangle words have depth `2n` with leading log `−z²(a_i−a_k)(b_j−b_l)/18`;
- `U, V, T` have depths `n, 2n, 3n`, and `ℓ(T) ≡ −z³/3`.

The same holds in nine further runs after moving every label by a random multiple of `p^{3n+1}`, which
supports the "congruence neighbourhood" claim. The arithmetic of the coalescing-prime bound checks:
`3·32h/(√3μ/2) = 110.9·h/μ < 112h/μ`. The remark that `1 + p^n` is a rational cube only for `p^n = 7`
also checks.

**What "does not transfer" means.** The family is **local**: one place, `p = 31`. It refutes exactly one
mechanism. At a single place, the same-axis pairing summand cannot be read from the per-mark data of the
nine marks: their ordinary depths, their `1 − ω` depths, their Cayley valuations and their reductions.
These are all constant in `n`, while the summand is `−n/4`.

In particular the squares step (local pairing = common pole depth of the opposite axis) has no cube
analogue even after the isogeny, because every common depth here is zero.

It does **not** rule out:

- couplings through the depths of **words**. The contact sits in the rectangle words (depth `2n`), which
  is precisely what claim (i) reads.
- global identities that use rationality across places.

For ordinary depths, the same local phenomenon is already refereed: Gram-cone PART4 §4 (`p = 5`) and
Programme B Part 5 (iii) (`ℚ₅`). The new content is the isogenous depths and the Cayley valuations. The
README row should say "locally" and name the mechanism (fixable gap 1).

## 3. Claim (iii): the second rational family

**Replay.** `part2_model_check.py` passes, with minimum seed slack `1/5000`.

**My checker** (`part2_family_check.py`) takes only the witness data: the vectors, 15 records and 6×8 gap
weights. It re-implements every constraint from its definition (form `x² − xy + y²`), at `t = 0` and
`t = 10⁻⁸, 3·10⁻⁹, 10⁻¹⁰, 10⁻¹⁵, 10⁻³⁰`:

- **Basics.** Rank two, distinct, no opposites. The fifteen records are balanced, and cross distances
  equal `h_c` exactly.
- **PART4 and PART5.** All 60 pentagonal choices; pair bound (4); detour (3); rectangle (4); cell
  estimate (5); `h ≤ R + C`; PART4 (6) in both orientations; centroid bound; PART5 (2); `R, C ≥ 1/2`;
  `h/q < 100`.
- **Singleton phases.** `m = (h_c + 2C_ab)/3 ∈ [0, h_c]`. The singleton floors `H(Z_a+Z_b−2Z_c) ≥ m`,
  `H(Z_a+Z_b) ≥ 3m` and `H(Z_a+ωZ_b) ≥ 3(h_c−m)/2` hold.
- **Gap records.** The gap marginals `(d − 2g)/3` are reconstructed from positive joint weights. The
  axial floors `H(Z_a−Z_b) ≥ 3m₁` and `H(Z_a−ωZ_b) ≥ 3(d−m₁)/2` hold.
- **Rectangle floors.** (12a) holds for all nine rectangles. So does `H(V) ≥ 3(o_c + both gap overlaps)`
  and `H(ΣS) ≥ 3o_c`.

Minimum slack is `1/5000` at every sampled `t`. The largest slack change per unit `t` is `174`, against
the report's bound `1000`.

**Lattice.** Exact lattice reduction gives `μ = 10⁻⁴` at `t = 0`, falling like `t²` (`10⁻²⁰` at
`t = 10⁻⁸`). Both `q/μ` are unbounded.

**Determinant test.** At centre `(0,0)` the opposite pairs are `(1,1),(2,2)` and `(1,2),(2,1)`. All nine
Eisenstein determinants are nonzero; the smallest norm is `0.112`.

**Strengthening.** I added an exact two-phase simplex over the 193 non-axis generators of the local cone
(the 36 axis units are free). Minimising singleton mass at `(0,0)` gives `9759/10000` of `h₀₀ = 1`,
certified by an exact dual vector (weak duality checked). So the determinant failure is a property of
the Gram, not of the author's allocation (verdict). By continuity of the LP value this holds near the
base point; along the family only `v₀₀` moves, by `O(t)`.

**Two side checks of report §3.**

- The three-colour example of Part 1 cannot be repaired by tags. The three differences of its equal rows
  would have to be three pairwise distinct nonzero elements of `C₃`.
- The descent statements check: `χ(V) = 0`, `χ(S) = −χ(Z_c)`, `m ≡ n mod (1−ω)`, and the kernel is `3Λ`
  in the stated case.

**The dependent-mass bound.** `3m₀ ≤ 4h/max(a²,b²) + 0.354` together with `a ≡ b mod 3` and `a ≠ b`
gives `max ≥ 4` (same sign) or `max ≥ 2` (opposite signs). Correct. Its constant `0.354` is the rational
floor that traces to the earlier attack (Prior). The Prior-free `0.677` would serve equally well (fixable
gap 3).

## 4. Claim (iv): the residual table

Each row states correctly what its mechanism leaves. I checked each against §§1–3 and Part 1. Two
additions are recommended:

- **Row "Coherent rectangle identity".** Add that the identity is proved at `p ≥ 11` only, and is silent
  at 2, 3 and ∞. My tests show it also at `p = 5, 7` for integral depths, which is not claimed. Add also
  that primes where only one axis is deep, so the four corners do not share a residue disc, are untouched.
  That is the main part of the residual for the main line.
- **Row "Joint word floors".** It can be sharpened: the §3 Gram fails the determinant test under every
  local-cone allocation (LP above), not only the exhibited one.

## 5. Inputs from the earlier attack (Prior) and other inputs

| Where | Input | Status |
|---|---|---|
| §3, determinant charge on the second family | Uniform rational floor `0.074` for `μ` (so `O(log(2+h/μ)) = O(log h)`) | **Prior**, labelled in the report |
| §3, rational dependent mass bound | Rational floor subtraction `0.354` | **Prior** (earlier Gram report's Corollary D via its referee). Replaceable by the refereed `0.677` |
| §3, descent | Conventions only (Prior digest); the map is the standard 3-isogeny descent | No Prior result used |
| §§1–3 | SPEC, same-axis referee, PART4 labels and mixed depth, Part 1 §4 identity, (12a) and no opposites (Programme B Parts 5–6), torsion menus, planar Hermite, determinant estimates of `rank-two-gap.md` | Refereed in this repository. Part 1 §4 is refereed in [`REVIEW.md`](REVIEW.md); PART6 in `reviews/programme-b/REVIEW-PART6.md` |
| Claims (i) and (ii) | Nothing from the earlier attack | Prior-free |

## 6. Findings, by kind

**Clear defects.** None.

**Fixable gaps** (all wording or labels).

1. **README (ii).** Say "locally (one place)". Name the mechanism: the per-place pairing summand cannot be
   read from per-mark ordinary depths, isogenous depths, Cayley valuations or reductions. Say that the
   contact sits in word depths. Note the refereed ordinary-depth precedents.
2. **README (iii).** "Fails the shared-place determinant test" is true, and in fact for every local-cone
   allocation (LP). State it that way and name the Prior floor.
3. **Prior labels.** The `0.354` in the dependent-mass bound and the `0.074` in the determinant charge
   should appear in the README level column. Alternatively use `0.677` for the former.
4. **Residual table.** The two additions of §4.

**Weak concerns.**

- Claim (i) couples the axes only at coalescing primes, and its rank-two cost is a `log(h/μ)` budget
  (verdict). This limits its value for the main line, as the report's own residual table half-says.

**Optional remarks.**

- The identity is sharp in both hypotheses (C3, C4). For a two-torsion reduction the observed excess is
  `v(y₀)`, matching the coefficient `xy/18`.
- `p = 5, 7` work for integral depths.
- The slack drift is `174t`, comfortably inside the report's `1000t`.

## 7. What I did not check

- Fractional (ramified) depths numerically. My p-adic tests are over `ℚ_p`. The argument for depths
  `≥ 1/6` was checked by hand.
- Formula (2) numerically; it was checked by hand from the chord product.
- The "abstract pair-product tests" paragraph and the comparison-with-squares paragraph, beyond reading.
- Persistence in the congruence neighbourhood was tested on nine random perturbations, not proved
  independently.
- Physical (rational) coherent rectangles: none are known, so the rank-two consequence is checked as a
  deduction only.

## 8. Reproduction

Run in bash from the repository root, with PARI/GP 2.17.4 and Python 3 (standard library). The block takes a few seconds.

~~~sh
scratch="$(mktemp -d)"
nice -n 19 python3 -B classical/rank2-uniform/part2_check.py
nice -n 19 python3 -B classical/rank2-uniform/part2_model_check.py
nice -n 19 gp -fq reviews/rank2-uniform/part2_coherent.gp < /dev/null > "$scratch/part2_coherent.out"
nice -n 19 gp -fq reviews/rank2-uniform/part2_family31.gp < /dev/null > "$scratch/part2_family31.out"
nice -n 19 python3 -B reviews/rank2-uniform/part2_family_check.py > "$scratch/part2_family_check.out"
for f in part2_coherent part2_family31 part2_family_check; do
  diff <(grep -v Warning "$scratch/$f.out") reviews/rank2-uniform/$f.out && echo "$f: same"
done
~~~

The C1–C6 outputs depend on a fixed random seed (`setrand`), so they reproduce exactly.

| File | Checks |
|---|---|
| `part2_coherent.gp` | Claim (i) by direct p-adic group law: equality, leading coefficient, the two-torsion and non-unit cases, `p = 5, 7`, expansion (3) |
| `part2_family31.gp` | Claim (ii) at `p = 31`, `n = 1, 2, 3`, with `λ` computed directly; congruence-neighbourhood perturbations |
| `part2_family_check.py` | Claim (iii) from the definitions; the exact cone LP with dual certificate (forced singleton mass at `(0,0)`) |

## Statements safe to put in the README

Status-table row (replaces the current Part 2 row):

| I | Marked rank two, uniformly in the class, second report: isogeny pairings and rectangle words. (i) Exact cross-axis depth on a coherent rectangle: at a prime `p ≥ 11` where the four corners of an additive rectangle reduce to one point with unit abscissa and ordinate, the alternating rectangle word (nonzero by (12a)) has depth exactly the sum of the two incident axial depths. Without a unit abscissa the inequality fails, and a two-torsion reduction gives only `≥`. At marked rank two, unequal incident depths at such primes are charged to one fixed relation coefficient of size `< 28h/μ`. Primes where only one axis is deep are untouched. (ii) Locally the squares coupling does not transfer through the `1 − ω` isogeny: in an explicit 31-adic grid all nine ordinary depths, isogenous depths and Cayley valuations are zero while every same-axis pairing summand is `−n/4` (sideways `−n/3`), with the contact carried by rectangle words of depth `2n`. (iii) A second exact rational rank-two family passes the Gram, metric and individual scalar word tests, has no opposites, satisfies (12a) and has `q/μ` unbounded on both axes. Every allocation of its Gram in the 229-generator local cone puts at least `0.9759·h₀₀` of singleton mass at one centre whose preferred sums are independent, so it fails the shared-place determinant test as a Gram matrix. (iv) Residual of the known exact identities. Uniform exclusion of rank two remains open | Written proofs, **refereed** (no defect; wording repairs); (i)–(ii) checked by direct p-adic computation; (iii) exact computation with two independent checkers and an exact LP with dual certificate; (i)–(ii) Prior-free; (iii) and the dependent-mass bound use the Prior floor `0.074` (and the rational subtraction `0.354`, replaceable by `0.677`) | `s0 = 6`: refereed; not used | [`classical/rank2-uniform/PART2.md`](classical/rank2-uniform/PART2.md), [`reviews/rank2-uniform/REVIEW-PART2.md`](reviews/rank2-uniform/REVIEW-PART2.md) |

The same content, one statement at a time:

1. **(i)** The coherent rectangle depth identity at `p ≥ 11` under the unit-abscissa and unit-ordinate
   hypotheses, and its rank-two divisibility consequence. *Written proof, refereed; 105 direct p-adic
   rectangles, both hypotheses shown necessary.*
2. **(ii)** Local non-transfer through the isogeny: in the 31-adic family all per-mark data vanish while
   the pairing summands are `−n/4`. *Written proof, refereed; exact 31-adic check for `n = 1, 2, 3`.*
3. **(iii)** The second rational family passes the listed tests with `q/μ` unbounded, and fails the
   determinant test for every local-cone allocation (forced singleton mass `≥ 0.9759·h₀₀` at `(0,0)`).
   *Exact computation, independently re-checked; LP certified by a dual vector; the failure uses the
   Prior floor `0.074`.*
4. **(iv)** The residual table of §5, with the two additions of §4 above. *Refereed.*
