# Referee report: the bounded-relation sieve for magic squares of squares

Reviewed: [`squares/effective/REPORT.md`](../../squares/effective/REPORT.md) with `sieve.py` and `curves.py`, and
[`squares/effective/PART2.md`](../../squares/effective/PART2.md) §§2–4 with `center_floor.py`,
`make_certificate.py`, `check_certificate.py`, `certificate-40.json.gz`, `replay_compact.py` and
`certificate-74.json`. The versions reviewed are those of commit `9615f14`. PART2 §1 (the coupled Gram argument for
the whole sector) is **not** reviewed here; a separate audit covers it.

## Verdict

**The finite theorem is correct. I found no defects.** The statement:

> There is no 3×3 magic square of nine distinct positive integer squares in which the three marks of each axis
> generate a group of rank two and both primitive axis relations have all coefficients of absolute value at most
> **40**. The same holds for **74**.

The reasons, in order of weight:

1. I rebuilt the argument from the definitions, and every local test the sieve uses is a correct necessary
   condition. Three lemmas are only asserted or sketched in the report; §1 gives complete proofs of them.
2. The enumeration of residue families covers every reduction of every primitive board.
3. `sieve.py 40` reproduces the report's counts exactly.
4. An independent checker, written from the definitions and sharing no code with the author's, agrees with the
   author's survivor counts at every prime for bounds 10, 12 and 40. At bound 10 it also agrees predicate by
   predicate on every local configuration at all 62 certificate primes.
5. The author's certificate checker verifies `certificate-40` in 34 s. The compact bound-74 artifact is a log of
   stage counts, not a witness; exclusion at 74 rests on re-running `replay_compact.py`, which I did (three shards of 20,000, 20,000 and 17,843 rows took 375, 369 and 343 s, all reached 0 at 947, and the summed per-prime counts equal the certificate's at all 118 primes ([`sum_shards.py`](sum_shards.py))).
6. A sanity test on 3,241 genuine rational configurations exercised every lemma, and none was rejected
   (details in §3).

The coupling between the two axes is only the shared residue family. Coincident twist classes and anomalous
points need nothing further, because the argument is purely local and arithmetic. The corollary and its table are
right. The characteristic-zero sample matches the report (§5). The centre floor `e > 2^18` is confirmed by an
independent method (§6.1).

Levels after this report:

- **Bound 40: Refereed.** The local lemmas are proved (§1). The certificate was checked by `check_certificate.py`.
  The sieve was reproduced stage by stage (all 64 counts) by my own independent checker.
- **Bound 74: Refereed, on the strength of a complete replay.** All 57,843 rows were replayed in three shards with
  `replay_compact.py`, which uses the checker's predicates. The summed counts equal the certificate's at all 118
  primes, and every shard ends at 0. The checker's predicates agree with mine on every configuration at bound 10,
  and they reproduce bound 40 stage by stage. My own checker was **not** run at 74, as it is too slow in pure
  Python. The statement relies on Heard's theorem only through the
words "rank two". It needs nothing else from the earlier attack.

## 1. What the sieve proves (task 1)

**Objects.** Write a primitive board as `m + iS + jD` with `m = e²`.

- The `D`-axis marks are `P_i = (M_i, ±r_{i,−1} r_{i,0} r_{i,1})` on `E_D: y² = x³ − D²x`, with `M_i = m + iS`.
- The `S`-axis marks are `Q_j = (N_j, …)` on `E_S`, with `N_j = m + jD`.

Every mark is a double, since `x` and `x ± D` are squares. On `E_n` the rational torsion is `E[2]`, so `2E_n(Q)`
is torsion-free (Heard, Lemma 2.1). Hence:

- a relation modulo torsion among marks is an exact relation;
- in rank two the relation lattice is saturated of rank one, with primitive generator `λ` unique up to sign;
- changing the sign of an ordinate changes the sign of one coefficient.

**Profiles.** A profile is `(|λ_−|, |λ_0|, |λ_+|)` with `|λ_−| ≤ |λ_+|`. The ordering is legitimate: `S ↦ −S`
reverses only the `D`-axis, `D ↦ −D` reverses only the `S`-axis, and the families below run over all signs of
both steps.

**Over-cover of reductions.** Every reduction of every primitive board lands in one of the enumerated families.

- **`p = 2`.** A three-term progression of squares mod 4 is constant, so all roots are odd and `8 | D, S`. The
  family is `m = 1` after scaling by the odd square `e⁻²`, with `D, S ∈ 8Z/128Z`. All 256 pairs are enumerated.
- **`p = 3`.** The same argument mod 3 gives `3 | D, S`. Primitivity makes `m` a unit, so `m = 1` and
  `D, S ∈ {0, 3, 6} mod 9`.
- **`p ≥ 5`, unit centre.** Scale to `m = 1` and take every `(d, s)` for which all nine cells `1 + is + jd` are
  squares in `F_p`, including 0.
- **`p ≥ 5`, `p | m`.** This needs `p ≡ 1 mod 4`: opposite cells are negatives of each other, and `−1` is a
  nonsquare when `p ≡ 3 mod 4`. A nonzero step is itself a cell, hence a square, so normalise it to 1. The cases
  are `(0, 1, s)` and `(0, 0, 1)`.

My enumeration of these families is written independently and coincides as a set with the author's at every
certificate prime. The marks never reduce to `O` in these models, because their abscissae are integral. Points at
infinity appear only after the singular-branch rescaling, where they are handled explicitly. Degenerate residues
(zero cells, equal residues for `p | S`) are included.

**Local tests and their status.** In each test, `C` and `Δ` are the sum and the endpoint difference of the
coefficients, taken relative to ordinates aligned with the centre (mod `p`, or mod 4 at 2).

| Test | Where it is used | Status |
|---|---|---|
| (T1) Good reduction: `Σ λ_i P̄_i = O` in `E_D(F_p)`, for some endpoint signs | `p ∤ 2D` | Correct (reduction homomorphism) |
| (T2) `p ∤ D`, `p \| S`, unit centre ordinate: `[C]P̄_0 = O`, and `C = 0 ⟹ p \| Δ` | `p ≥ 5` | Correct; proof below |
| (T3) `p \| D`, unit abscissae: `τ = −x/y` is additive on the cusp | `p ≥ 5` mod `p`; 2 mod 64; 3 mod 9 | Correct; **asserted without proof in the report**, proof below |
| (T4) `p \| D`, `p \| S`: `C = 0 ⟹ p^s \| Δ` (`2^{s−2}` at 2), and `C ≠ 0 ⟹ p^s \| C` (`2^{s−1}` at 2) | 2, 3, `p ≥ 5` (first digit only) | Correct; proof below |
| (T5) Singular branch (`p \| D` and `p \| M_i`): `p \| λ_i`, or `gcd(λ_i, #E_t(F_p)/4) > 1` for `t ∈ {1, ν_p}` | `p ≥ 5` | Correct. The report and PART2 §3 state it and prove it correctly. |
| (T6) Coefficients reduced modulo `#2E(F_p)` | the plain group test (T1) in `make_certificate.py` and `replay_compact.py` | Correct: every family point is a double, by the halving criterion over `F_p` |

**Proof of (T3).** Use the chart `t = x/y`, `w = 1/y`. On `y² = x³ + ax` the curve becomes `w = t³ + a·t·w²`.

- On the points with integral `(t, w)`, which are the nonsingular-cusp points together with `E₁` and `O`, the
  root `w` is a power series in `t` with coefficients in `Z_p[a]`.
- The line through two such points, `w = μt + κ`, therefore has `μ` and `κ` integral. That holds even when the
  points are `p`-adically close, since `μ` is a divided difference of the series.
- The third intersection satisfies `t₁ + t₂ + t₃ = −2aμκ/(1 + aμ²)`.

Hence `t(P + Q) ≡ t(P) + t(Q) mod p^{v_p(a)}`, and `mod 2^{v_2(a)+1}` at 2. With `a = −D²` this gives additivity
mod `p^{2v_p(D)}`: at least `p²` at odd `p`, 9 at 3, and `2⁷` at 2. My genuine-point test checks exactly this
stronger congruence (§3).

**Proof of (T2) and (T4).** Put `T_i = P_i − P_0`, where `P_i ≡ P_0` with aligned ordinates and `y_0` a unit.

- The secant through `P_i` and `−P_0` has slope `(y_i + y_0)/(iS)`.
- So `τ(T_i) = −iS/(y_i + y_0)·(1 + O(p^{2s}))`. Also `v(y_i − y_0) ≥ s`, or `≥ s − 1` at 2.
- Hence `τ(T_i) ≡ −iS/(2y_0)` mod `p^{2s}`, and mod `2^{2s−3}` at 2.
- The formal group law is `z₁ + z₂` plus terms divisible by `z₁z₂`.

The relation reads `C·P_0 = −(c_−T_− + c_+T_+)`.

- **`C = 0`.** Then `(c_+ − c_−)·S/(2y_0) ≡ 0`, which gives `p^s | Δ` and `2^{s−2} | Δ`.
- **`C ≠ 0` and `p | D`.** By (T3) mod `p²` and `τ(P_0)` a unit, `[p]P_0` has formal depth exactly 1. The formal
  group mod `p` is additive, so `[p]` raises depth by exactly one. Hence `v(τ(CP_0)) = v_p(C)`. The right-hand side
  has depth `≥ s` (`≥ s − 1` at 2), which gives `p^s | C` and `2^{s−1} | C`.

**The preliminary one-profile exclusions.**

| Profile | Argument | Check |
|---|---|---|
| `(0,1,1)` | Two distinct marks cannot be equal up to sign. | Immediate |
| `(1,1,2)` | Case A forces `v₃(z) = −1`. In case B the two sides of the stated equation have different 3-adic valuations. | Case A and the case-B equation verified symbolically from the sum and product formulas for `x(P ± Q)`; the valuation mismatch tested on 20,000 3-adic samples (`exclusions.gp`) |
| `(1,2,3)` | REPORT version: content argument and the order-3 condition `p ≡ ±1 mod 12`, then `χ₁₂` of the line ordinates, then sign exhaustion at 2 and 3. | Each step verified (`exclusions.gp`) |

The certificate of PART2 §3 no longer uses the `(1,2,3)` character argument. It keeps `(1,2,3)` in the matrix and
still terminates at 587.

**Coupling, coincident classes, anomalous points.**

- The two axes are coupled only through the shared residue family: the `S`-axis is tested at `(m, s, d)` when the
  `D`-axis is tested at `(m, d, s)`. No height coupling is used.
- Nothing distinguishes the twist classes, so coincident classes are covered automatically.
- No geometry is used, so anomalous points are irrelevant.
- The claim is about axis relations. Cross-axis relations in a coincident class neither help nor hurt.

**Exactly what is excluded.** The excluded objects are primitive boards together with integer relations
`λ_D ∈ Z³` and `λ_S ∈ Z³`, both of sup-norm at most `B`, with `Σλ_{D,i}P_i = O` and `Σλ_{S,j}Q_j = O`. Rank two is
needed only to make the relation exist and be unique. Every listed test holds for every board carrying such a
pair, so the empty survivor set excludes them all.

## 2. Reruns and the independent checker (task 2)

- **`sieve.py 40`.** Finishes in 70 s. Every count in the report's table matches (64: 51,380,224; 9: 28,249,225;
  …; 571: 2; 587: 0), and both `(1,2,5)`/`(3,4,5)` controls pass. Log: [`author_sieve40.out`](author_sieve40.out).
- **`checker.py`.** Pure Python and dependency-free. It has its own curve arithmetic over `F_p`, its own family
  enumeration (all `(D, S)` with nine square cells), its own 2- and 3-adic tests (ordinates found by brute force
  mod 128 and mod 9), and its own handling of signs and pairs. It does not use the author's "eligible rows"
  shortcut.
  - At bounds **10** and **12**, after the 3-adic place the survivor counts equal the author's at every one of the
    62 certificate primes, and both reach 0 (at 163 and 211). At the 2-adic place the counts differ only because
    `sieve.py` applies its mod-4/mod-3 profile filter first. Logs: [`checker10.out`](checker10.out),
    [`checker12.out`](checker12.out).
  - At bound **40**, `--cert-prelim` uses exactly the certificate's profile set. With `--max-prime 587` (the same schedule) its counts equal the certificate's at **all 64 stages**, from 51,423,241 at 2 to 0 at 587, in 9 min. Log: [`checker40.out`](checker40.out).
- **`compare.py`.** Compares predicates at bound 10: for every place and every family, the set of profiles allowed
  on one axis by the author's predicate against mine. Result: 50,161 axis predicates, **0 mismatches**. The family
  sets and the values `#E/4` also agree at all 62 primes. Log: [`compare10.out`](compare10.out).

## 3. Sanity test: genuine configurations must pass (task 3)

The danger to rule out is a sieve that kills something real. No genuine board is known, but genuine partial
configurations exist, and every lemma above applies to them unchanged.

**Two-row configurations.** On 45 twists I took `P = [2j]R` and `Q = [2k]R`, for `R` a generator or a generator
plus a 2-torsion point, with `1 ≤ j < k ≤ 4` and random signs. These are two genuine square progressions with a
common step and the exact relation `kP − jQ = O`. I placed them as rows `(−1,0)`, `(0,−1)`, `(0,1)` or `(1,0)` of
an additive array, scaled to integers. The centre is a square, as required by the normalisation. This gives
3,240 configurations, generated by [`genuine.gp`](genuine.gp).

**Heard's near miss.** `e = 1201`, `S = 1319901`, `D = 117600 = 6·140²`. Rows −1 and 0 are full square
progressions with `2P_{−1} + P_0 = O`, and row −1 has content 70. That exercises the singular branch at 5 and 7.

**Checks.** For every prime below 600 (and 2, 3 where the rows are odd and prime to 3), with the **true** signs,
[`sanity.py`](sanity.py) checks:

- the group equation at good primes, and `[C]P̄_0 = O` with `C ≠ 0` when `p | S`;
- cusp additivity mod `p^{2v_p(D)}`, and `p^{v_p(S)} | C` when `p | D, S`;
- the order of the scaled singular point divides `λ_i`;
- at 2 and 3, additivity mod `2^{2v₂(D)+1}` and `3^{2v₃(D)}`, and `2^{s−1} | C`, `3^s | C`.

It also runs the **author's** predicates (`modular_profile_test` for `p < 200`, and `allowed_additive`) on the
normalised residues wherever they are defined.

**Results.** All 3,241 configurations pass, with zero rejections (6.5 s; log [`sanity.out`](sanity.out)). The
tests exercised were:

| Test | Count |
|---|---:|
| Good-prime group equations | 318,993 |
| `p \| S` first-digit checks | 16,972 |
| Cusp additivity mod `p^{2v_p(D)}` | 13,608 |
| `p^s \| C` on the cusp | 1,188 |
| Singular-branch order checks, including Heard's content-70 row at 5 and 7 | 14,186 |
| 2-adic checks | 540 |
| 3-adic checks | 1,621 |

The **author's** predicates accepted every genuine configuration on which they are defined: 75,904
`modular_profile_test` calls and 2,161 `allowed_additive` calls. 60,292 odd cases were skipped, because the
missing third row has no ordinate mod `p` there.

**The `C = 0` mechanism.** It cannot occur with two marks, so I tested it with three genuine points
`P₁ = 2(R+U)`, `P₂ = 2(R−U)`, `P₀ = 2R`, which satisfy `P₁ + P₂ − 2P₀ = O`. At every prime `p < 2000` where the
three reduce to one point with unit ordinate and the aligned sum is 0, the general form
`Σ c_i (x_i − x_0) ≡ 0 mod p^{2 min v_p(x_i − x_0)}` holds in **545 of 545** cases (`genuine.gp`).

## 4. The corollary (task 4)

- **Constants.**
  - `(2/√3)(1 + log2/(2 log 19)) = 1.29065 < 1.291`.
  - `(2/√3)(1 + log2/(7 log√1201 − log 2)) = 1.18788 < 1.188`.
  - `e ≥ 19` is right: the nine distinct odd roots prime to 3 have maximum at least 25, and `625 < 2e²`.
- **Table.** All 15 rows of the report's table are reproduced (`exclusions.gp`).
- **Thresholds.** `1.291/41 = 0.03149`, `1.188/41 = 0.02898` and `2/(41√3) = 0.02816`. So `δ = 0.032` works
  unconditionally, and `δ = 0.03` works with the earlier seventh-power cutoff. With the bound-74 sieve and the
  centre floor of PART2 §2, the thresholds `1.291/75 = 0.01722` and `37/(18√3·75) = 0.01583` in PART2 §4 are also
  correct.
- **Status of the 0.03 version.** It rests on the earlier attack's cutoff `2e² > K_n⁷`, which has Prior status.
  PART2 §2 now replaces it by an exact floor.
- **What the favourable regime leaves out.** A (2,2) board escapes the corollary only if some axis has both
  `n < e^{2δ}` and `|D|/lcm_i g_i < e^{2δ}`. Since `|D| > e^{3/2}` (correct: `u > √e` and `|D| > eu`), such an
  axis has three pairwise coprime line contents whose product exceeds `e^{3/2−2δ}`. In other words, almost all of
  the step sits in square line contents.
- **A stronger consequence of the same ingredients.** The coefficient menu `‖λ‖_∞ < 0.347(log e + 0.347)` holds
  for every rank-two axis, using Heard's rank list for `n ≤ 150` and `L_old` (PART2 §5 already notes this). With
  the bound-74 sieve it gives: **no (2,2) board with `e < 10^{93}`**. The exact condition is
  `log e < 75·3.3305·√3/2 − ½log 2`. Without Heard's list, the minimum of `4L_old` over all squarefree `n` still
  gives `e > 10^{49.8}` (minimum `4L_old = 1.7727`, at `n = 6`); with the bound-40 sieve the two bounds are `10^{51.2}` and `10^{27.2}`. Neither statement uses PART2 §1.

## 5. Characteristic-zero eliminations (task 5)

My [`char0.py`](char0.py) computes `x([n]P)` by an x-only ladder, `x((k+1)P) = σ(x(kP), x(P)) − x((k−1)P)`, so it
uses neither PARI's division polynomials nor the author's code. It builds the homogeneous Kummer equation,
factorises in `Q[d,s]` with Sage/Singular, and intersects through resultants.

- **Norm ≤ 2 (12 profiles).**
  - The nonboundary degrees and multiplicities match the report's table exactly: none; `4²` for `(0,1,2)`,
    `(0,2,1)`, `(1,0,2)`; 4, 9, 8, 16, 16.
  - Singular's `genus` gives 1, 3 and 4 for `(1,1,1)`, `(1,2,1)` and `(1,1,2)`.
  - The 78 pairs have **0** open rational intersections. The only common component is `d⁴ − 2d²s² + s⁴ + 6d² + 6s² − 3 = −J`,
    for `(1,1,1)` against itself. Logs: [`char0_norm2.out`](char0_norm2.out), 2 s.
- **Norm ≤ 3, filtered.** The 7 profiles passing the mod-4/mod-3 test give 28 pairs.
  - The degrees are 9, 8, 25, 25, 25, matching the report.
  - There are **0** open rational intersections and no common component.
    Log: [`char0_norm3.out`](char0_norm3.out), 27 s.
- **Author's `curves.py`, norm 2.** It reproduces the same census in under 1 s:
  [`author_curves_norm2.out`](author_curves_norm2.out).

The finite-height point searches and the norm-4 table were not recomputed.

These computations are not load-bearing. The sieve already covers every profile pair up to 40 (74), including all
pairs of norm at most 3.

## 6. PART2 §§2–4

### 6.1 Centre floor `e > 2^18`

`center_floor.py` reproduces its stated counts: 41,711 primitive triples, 463,317 (centre, offset) pairs at 184,641
centres, 1,169,886 step pairs, no board. My [`center_floor_check.py`](center_floor_check.py) generates the
representations `X² + Y² = e²` from the Gaussian factorisation of `e`, not from Euclid's parametrisation.
It gives **exactly the same counts**: 184,641 centres, 463,317 (centre, offset) pairs and 1,169,886 step pairs, with no board, in 3 s.

The reduction is right. The eight non-centre cells are `m ± t` for `t ∈ {S, D, S+D, |S−D|}`. Each `t` equals
`2XY` with `X² + Y² = e²`. The only coincidence among the four offsets is `D = 2S`.

### 6.2 `certificate-40.json.gz` and `check_certificate.py`

**What the format proves.** Every live ordered pair is erased exactly once, inside a rectangle `R × C` at some
stage `p`. At an erasing stage the checker demands that every family at `p` was visited. It then recomputes, for
every family `(m, d, s)` at `p`, the allowed sets of all profiles occurring in the rectangles, and requires that no
rectangle contains a pair allowed on both axes. It ends by requiring that nothing stays live.

That is precisely PART2 §3's claim: every pair has a "first place" where it is incompatible on all residue
families. Together with the over-cover (§1) and the necessity of `Allowed` (§1), this excludes every pair in the
profile set.

**Preliminary obstructions.** The certificate's one-profile exclusions are:

- no signed sum divisible by 4 or by 3, both necessary by (T3) and (T4);
- `(0,1,1)`;
- `(1,1,2)` by the 3-adic argument. The added remark that a double with abscissa 0 cannot occur over `Q₃` is
  right: `−1` is a nonsquare mod 3.

**Independence of the checker from the generator.** It is independent in code but not in mathematics.

- It imports nothing from `sieve.py`.
- It rebuilds the families from the nine-square predicate.
- It computes cusp weights from `τ² = x/(x² − d²)` rather than from ordinates, and uses a separate scalar
  multiplication.
- It encodes the same lemmas (T1)–(T5), so a mathematical error in a lemma would be shared. That is why §1 proves
  the lemmas and why my checker re-derives them.

**Replay.** It verifies the certificate in **34 s**, with 0 survivors at 587 (log:
[`replay_cert40.out`](replay_cert40.out)). Its stage counts begin 51,423,241 (2), 28,281,124 (3), 19,889,444 (5).
They differ from `sieve.py`'s counts only because `(1,2,3)` is now kept.

**The singular-mark lemma (PART2 §3).** The proof is correct.

- It scales only by the `p`-part `p^{2u}`, with `2u = min(v_p(D), v_p(M_i))`. This is even because `gcd(D, M_i)`
  is a square.
- `p ∤ S` follows from primitivity.
- The other two marks become formal.
- The remaining point is either a nonzero cusp point of order `p`, or a nonzero point of `2E(F_p)`, whose order is
  `#E/4` (full 2-torsion).

### 6.3 `certificate-74.json` and `replay_compact.py`

**What the artifact records.** It contains only the prime schedule (118 primes up to 947), the family and visit
counts, and the survivor counts. It holds **no witness data**: rectangles were discarded.

**It does not certify exclusion by itself.** Exclusion at 74 is established by `replay_compact.py`. That script
recomputes the whole intersection `L_j = L_{j−1} ∩ U_{p_j}` from `F × F`, with the checker's predicates, compares
every count, and requires 0 at the end. It is therefore an independent re-run of the sieve, not the checking of a
short certificate.

**Sharded runs.** The script compares a shard's counts only with `≤`. The equality of the summed shard counts must
be checked separately; I did that.

**Order reduction.** The `#2E` reduction it applies is valid (T6). It is restricted to the plain group branch, and
both the equal-abscissa first-digit branch and the cusp branches are excluded from it.

**My replay.** three shards of 20,000, 20,000 and 17,843 rows took 375, 369 and 343 s, all reached 0 at 947, and the summed per-prime counts equal the certificate's at all 118 primes ([`sum_shards.py`](sum_shards.py))

**The finite-prime limitation remark is correct.** The pair `((1,A,1), (1,A,1))` with `A = 576·∏p` passes every
place in `T` at the family `(1, 0, 0)`. So no finite prime set works for all bounds.

**Conditional boundary-orbit consequence.** The arithmetic `0.347((913/3)log2 + 0.347) < 73.41` checks. The
premise belongs to the exceptional-curve track and is not reviewed here.

## 7. Findings

### (a) Clear defects

None.

### (b) Fixable gaps and repairs

1. **Cusp additivity mod `p²`, 64, 9 (T3) is asserted without proof in REPORT.md and PART2.** Add the `(t, w)`
   chart argument of §1. It also yields the stronger moduli `p^{2v_p(D)}` and `2^{2v₂(D)+1}`.
2. **The `C`/`Δ` lemmas (T2, T4) are compressed into two sentences.** Write out `τ(T_i) ≡ −iS/(2y_0)`, the
   nonlinearity of formal addition being divisible by `z₁z₂`, and the exact depth of `[p]P_0` for the `C ≠ 0` case,
   as in §1.
3. **The bound-74 claim should say what certifies it.** The compact file is a schedule with counts. Exclusion
   follows from re-running `replay_compact.py` (about 18 minutes of CPU in shards), and shard counts must be summed and
   compared by hand. A Lean target that consumes only the compact file would have to redo the full intersection.
4. **External link in REPORT.md.** The `(1,1,2)` argument cites a third-party web page ("MagicNumbers"). The
   argument written in the report is self-contained and correct; the link should not be presented as a source of
   proof.

### (c) Weak concerns

1. **Shared mathematics.** The generator, the author's checker and my checker all rest on the same five local
   lemmas. I have proved them in §1 and tested them on genuine data (§3), but they are not kernel-checked. The
   Lean targets in PART2 §6 are the right ones.
2. **`sieve.py`'s eligible-rows shortcut.** It masks the column sets by the rows still live. This is harmless
   because the survivor relation is symmetric under transposition (the families are closed under `(d,s) ↦ (s,d)`
   up to square scaling), and the full computation in my checker gives identical counts.

### (d) Optional remarks

1. **A stronger consequence.** With the coefficient menu and Heard's rank list, the bound-74 sieve already excludes
   every (2,2) board with `e < 10^{93}`; see §4.
2. **What actually needs primitivity.** At odd `p` the coupling identity and statement 4 of the Gram report hold
   without primitivity (see `reviews/squares-gram`). Here primitivity is used only for the families: the `m` unit
   at 3 and at `p ≡ 3 mod 4`, the `p ∤ S` in the singular branch, and all cells odd at 2.

## 8. Safe statement for the README

> **Exact finite theorem.** Refereed for both bounds: bound 40 by a checked certificate plus an independent
> stage-by-stage re-derivation; bound 74 by a complete independent replay of all 57,843 rows. There is no 3×3
> magic square of nine distinct positive integer squares
> whose two axis triples both have rank two with primitive relation rows of sup-norm at most 74. The sieve is
> exact over all residue families of primitive boards at 2, 3 and 116 further primes up to 947, and covers
> coincident twist classes and anomalous points. Certificates:
> - bound 40: a replayable rectangle certificate, checked by an independent stdlib checker in 34 s;
> - bound 74: a stage-count log, certified by a full independent replay of about 18 minutes of CPU.
>
> Consequences:
> - In the favourable regime `max{½log n, K^fin} ≥ δ log e` on both axes there is no (2,2) board for
>   `δ ≥ 0.01722`, or `δ ≥ 0.01583` with the exact centre floor `e > 2^18`.
> - Using Heard's rank list for `n ≤ 150` and the coefficient menu, there is no (2,2) board with `e < 10^{93}`.
> - Nothing here addresses boards with an axis of rank three, nor (2,2) boards with larger relations; PART2 §1 is
>   a separate claim.

## 9. Reproduction

```sh
python3 -B squares/effective/sieve.py 40                                # author, 70 s
python3 -B reviews/squares-effective/checker.py 12                      # independent, seconds
python3 -B reviews/squares-effective/checker.py 40 --cert-prelim        # independent, bound 40
python3 -B reviews/squares-effective/compare.py 10                      # predicate-level comparison
gp -q -f reviews/squares-effective/genuine.gp < /dev/null               # writes genuine_configs.txt (not committed)
python3 -B reviews/squares-effective/sanity.py                          # genuine configurations
gp -q -f reviews/squares-effective/exclusions.gp < /dev/null            # (1,1,2), (1,2,3), corollary
python3 -B reviews/squares-effective/center_floor_check.py              # centre floor, independent method
sage -python -B reviews/squares-effective/char0.py 2                    # characteristic-zero sample
python3 -B squares/effective/check_certificate.py squares/effective/certificate-40.json.gz
(cd squares/effective && python3 -B replay_compact.py certificate-74.json --rows A:B)
```

All runs use `nice -n 19`. `genuine_configs.txt` is regenerated deterministically by `genuine.gp` (fixed seed) and
is not committed.
