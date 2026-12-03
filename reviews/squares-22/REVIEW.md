# Referee report: "no magic square of squares has both axes of rank two"

Under review: [`squares/effective/PART2.md`](../../squares/effective/PART2.md) §§1–2, read again at its final
state (it replaced the author's sketch, and §§3–6 were added while this report was written), with its inputs
[`squares/REPORT.md`](../../squares/REPORT.md) §§3–4 and the sieve of
[`squares/effective/REPORT.md`](../../squares/effective/REPORT.md). A second, sieve-free proof of the same
statement appeared in [`squares/effective/PART3.md`](../../squares/effective/PART3.md) §1 during the review;
§5 below covers that one paragraph of it and nothing else of Part 3.

**State of this report, and which checks were finished when (3 December 2026, local time).** Other reports
cite this file, and it existed in two states.

- **Draft, 12:48.** Verdict then: "I could not break the argument; the conclusion is a theorem if and only if
  the exact sieve is right." Finished at that time: the re-derivation of links (a)–(g) by hand (§§1–2), all of
  `check_links.gp` (tests A–F), `center_floor_check.py`, the reproduction of `sieve.py 40`, the reading of the
  sieve's branches (§3.2) and the hand check of the `(1,1,2)` argument (§3.1). **Not** finished: the p-adic
  soundness test (§3.4, ended 12:52), the second implementation of the sieve and its ablations (§3.3, ended
  13:11), `chord_112.gp` and `part3_check.py` (13:15). Whoever cited this report before 13:16 cited that
  draft. What was cited from it, the verdicts on links (a)–(f) in §1, did not change afterwards.
- **Final text, 13:16–13:18.** The verdict below was written after every computation listed in §0 had ended,
  with two exceptions. Both ended by 13:20 and confirmed what the text already said: that all 57 survivors of
  §3.1 contain the profile `(1,2,1)` (the text had inferred this from `57 = 2·28 + 1`; it was then verified
  directly), and the split `890 + 335` of the readings of test B (a recount; no other number changed).
- **§5 is superseded.** It records a first reading of one paragraph of `PART3.md` as it stood at 13:10. The
  audit of `PART3.md` at commit `a19e230` is [`REVIEW-PART3.md`](REVIEW-PART3.md); where the two differ, that
  report is the one to cite.
- **Not checked** (details in §3.5): `PART2.md` §§3–6 beyond their bound-23 and bound-40 counts; the author's
  `check_certificate.py` and `replay_compact.py`; the Lean files of the earlier attack; Heard's proof, which
  only the corollary uses.

## Verdict

**The claim survived every attempt to break it. I find the proof correct.**

- **Links (a)–(f)** are correct as stated, with the printed constants, for every board and not only
  asymptotically. I re-derived each inequality from the definitions and tested each on genuine rational
  configurations, in exactly the form in which it is used (§1).
- **Link (g)** is logically correct: the hypothesis produced by (a)–(f) is the hypothesis of the sieve, with
  room to spare (§2).
- **The sieve**, on which the first proof rests, was unrefereed. I wrote a second implementation from the
  mathematics alone. It reproduces the author's certificate at bound 40 exactly: 9,115 profiles, the same
  number of residue configurations and the same number of surviving pairs at all 64 stages, zero after
  `p = 587`. I also fed 75,548 p-adic relations on 315 p-adic boards to the sieve's own predicates: none was
  rejected. Ablation shows what the sieve really depends on: first-order reduction facts, **one** lemma on the
  first digit of a secant at an odd prime dividing the transverse step (proved in §3.2), and the separate
  exclusion of the profile `(1,1,2)` (checked in §3.1). Without that lemma the sieve does not close (§3).
- **A second proof without the sieve** (`PART3.md` §1): the same Gram inputs give `K_D, K_S > (2/5) log e`,
  hence relation coefficients at most 2, and no primitive relation of that size exists on an axis. I checked
  its derivations and recomputed its inequalities in exact arithmetic (§5). No defect.

There is no first failure to report. What remains is the ordinary risk of a proof that is one day old and
has been read by two agents: see §7.

| Statement | Level after this report |
|---|---|
| (a)–(f): in a board with both axes of rank two, `K_D, K_S > (log e)/20`; both primitive axis relations have coefficients ≤ 23 | **Refereed** (here), on the Gram formula, itself **Refereed** in [`reviews/squares-gram/`](../squares-gram/REVIEW.md) |
| Sieve: no board with both primitive relations of coefficients ≤ 40 | **Exact computation, reproduced by an independent implementation**; local lemmas checked; p-adic soundness test passed |
| `PART3.md` §1, two-axis paragraph: `K_D, K_S > (2/5) log e`, coefficients ≤ 2 | **Refereed** (here; that paragraph only) |
| No magic square of nine distinct positive squares has both axes of rank two | **Refereed**, two proofs with different finite inputs. Not formalised |

Two remarks on the write-up, neither a defect:

- The sketch sent for review used `η = 0.03` and the constants `0.17, 0.283, 0.68, 0.59`; `PART2.md` uses
  `η = 1/20` and `0.179, 0.327, 0.643, 0.634`. Both sets are correct (§1, table). The second statement is
  stronger and has the thinner margin: `0.31` at `L = 12`, against `1.48`.
- The floor `L > 12` no longer needs the earlier attack: `PART2.md` §2 replaces it by an exhaustive search,
  which I reproduced with different code.

## 0. Notation and what was done

Board `m + iS + jD`, `i, j ∈ {−1, 0, 1}`, `m = e²`, `D, S > 0`, `m > D + S`, `gcd(m, D, S) = 1`, `L = log e`.
`P_i ∈ E_D(Q)` has abscissa `M_i = m + iS`; `Q_j ∈ E_S(Q)` has abscissa `N_j = m + jD`.
`g_i = gcd(M_i, D)`, `g'_j = gcd(N_j, S)`, `K_D = ½ log(D / lcm g_i)`, `K_S = ½ log(S / lcm g'_j)`.
`ĥ` is the canonical height with `ĥ ∼ ½ h(x)`; PARI's `ellheight` is `2ĥ` (test E checks this against exact
integer duplication, independently of PARI's normalisation). For a relation `λ` on an axis,
`C = λ_- + λ_0 + λ_+` and `Δ = λ_+ − λ_-`.

| Script | Content | Output |
|---|---|---|
| [`check_links.gp`](check_links.gp) | (1), (2), (3), (5), the real term, (6), (7) on crosses of five squares, on boards with two full parallel lines, on the seven-square board, on 67,333 central progressions | [`check_links.out`](check_links.out) |
| [`center_floor_check.py`](center_floor_check.py) | no board with `e ≤ 2^18`, from factorisations in `Z[i]` | [`center_floor_check.out`](center_floor_check.out) |
| [`second_sieve.py`](second_sieve.py) | second implementation of the sieve, with each lemma switchable | [`second_sieve_40_all.out`](second_sieve_40_all.out), [`second_sieve_40_minimal.out`](second_sieve_40_minimal.out), [`second_sieve_23_all.out`](second_sieve_23_all.out), [`second_sieve_ablation.out`](second_sieve_ablation.out) |
| [`padic_relations.gp`](padic_relations.gp), [`sieve_soundness.py`](sieve_soundness.py) | p-adic boards with p-adic relations, fed to the predicates of `squares/effective/sieve.py` | [`padic_relations.txt`](padic_relations.txt), [`sieve_soundness.out`](sieve_soundness.out) |
| [`chord_112.gp`](chord_112.gp) | the two chord identities behind the exclusion of `(1,1,2)` | [`chord_112.out`](chord_112.out) |
| [`part3_check.py`](part3_check.py) | the inequalities of `PART3.md` §1 in exact rational arithmetic | [`part3_check.out`](part3_check.out) |

Only `sieve_soundness.py` imports code under review (it has to: it tests that code's predicates).

## 1. Links (a)–(f), one by one

### (a) `L > 12` — correct; the dependence on the earlier attack can be dropped

From `2e² > K_n^7` and `K_n ≥ √1201` one gets `L > (7/4) log 1201 − ½ log 2 = 12.0625`. That cutoff is a
**Prior** result (written proof; its Lean part covers the lattice step on one selected axis only, see
[`reviews/prior-squares/`](../prior-squares/REVIEW.md) §7).

`PART2.md` §2 gives a replacement: no board has `e ≤ 2^18`, so `L > 18 log 2 = 12.4766`. I recomputed this by
a different method (offsets from the factorisation of `e` in `Z[i]`, not from Euclid's triples): 184,641 centres
with an offset and 463,317 centre–offset pairs, both equal to the author's counts; 1,172,763 step pairs
tested; no board. There is not even a pair of offsets whose difference is an offset (seven squares in an
hourglass) in this range, in agreement with Morgenstern's published hourglass searches.

The chain (e)–(f) needs less: it closes for `L > 8.91` at `η = 0.03` and for `L > 11.24` at `η = 1/20`.

### (b) `ĥ(P_i) + ĥ(Q_j) > L − ½ log 2` for all nine pairs — correct

- **Which height.** Canonical heights, each on its own curve. The comparison is
  `ĥ(R) = ½ h(X) + ξ_∞(R)`, `0 ≤ ξ_∞ ≤ (log 2)/3`, for every non-zero double `R`, where `X = x(R)/D` and `h`
  is the Weil height of the rational number `X`. I re-derived it by telescoping
  `X ↦ (X²+1)²/(4X(X²−1))`: the forms `(A²+B²)²` and `4AB(A²−B²)` are coprime away from 2, lose exactly a
  factor 4 when `A, B` are both odd, and after one duplication the numerator is odd and the denominator even.
  A double therefore has no finite correction; the real correction is
  `Σ 4^{−l−1} log(1 + w_l²) ∈ [0, (log 2)/3]`. The constants do not depend on `n` or `D`, because only the
  function `X` on `y² = x³ − x` enters. The lower bound has **zero** error, and only the lower bound is used.
- **Arithmetic.** `g_i | D` and `g_i | M_i` give `g_i | M_i + jD`; likewise `g'_j | N_j + iS`; a common prime
  would divide `D, S, m`. So `g_i g'_j | C_ij`. Since `M_i > D`, `h(M_i/D) = log(M_i/g_i)` exactly.
- **The ratio.** `M_i N_j = m C_ij + ij·SD`. For `ij ≥ 0` the ratio `M_iN_j/C_ij` is `≥ m`. For `ij = −1`
  the cell is `m + S − D > 2S` or `m − S + D > 2D` (from `m > D + S`), so `SD/C_ij < m/2`.

Test A: 5,911 crosses of five squares (a full row and a full column of the additive array through a common
cell, all nine positions of that cell, `gcd(m, D, S) = 1`, `m > D + S`; `m` need not be a square). Every
intermediate claim holds. The smallest value of `ĥ(P_i) + ĥ(Q_j) − (L − ½ log 2)` is `0.3467`, at
`(m, D, S) = (303589465, 303548256, 41160)`, `(i, j) = (1, −1)`.

### (c) Two marks of height `> 3L/8` on each axis — correct; the step bound is proved, not assumed

- `D > e^{3/2}` is forced by the **central** line `m − D, m, m + D` of the same axis, which consists of three
  squares on every board: with roots `e − u, e, e + v` one has `u² + v² = 2e(u − v) ≥ 2e` and `u > v`, so
  `u² > e` and `D = u(2e − u) > eu`. The same holds for `S`. (The earlier attack has `d² > 2e³`, Lean-checked
  there; in fact `D² ≥ 4(2e−1)(e−1)²`.) Test D: 67,333 progressions of three squares (all multiples, with
  largest root up to 60,000, of the primitive ones with parameters up to 160); the minimum of `D²/e³` is
  `4.608`, at `(1, 25, 49)`.
- `M_i > D` because `m − S > D`.
- The `g_i` are pairwise coprime divisors of `D` (a common prime of `g_i, g_{i'}` divides `(i − i')S`, is odd,
  hence divides `S` and `m`). So at most one exceeds `√D`, and two marks have
  `ĥ ≥ ½ log(M_i/g_i) > ¼ log D > 3L/8`.

### (d) `|G_ij| ≤ L/8 + K_opp/2 + c`, `c = (log 6)/4 − (log 2)/6 = 0.33242` — correct

`2G_ij = Σ_p A_p + A_∞ + R` with:

- `Σ_p |A_p| = K_S − (1 − ½ v_2(i−j)) log 2 ≤ K_S − ½ log 2`. I re-derived the three cases at odd `p` (both
  steps divisible by `p`: excess `v_p(S)`; `p | D` only: 0; `p | S` only: `(v_p(S) − max_j v_p(m + jD))^+`,
  unit and branch sub-cases) and the dyadic case (all three marks are poles of depth `v_2(D)/2`; the ratio of
  two parameters is a 2-adic unit, so exactly one of its distances to `±1` has valuation 1; excess
  `v_2(S) − 2 + v_2(i−j)`). They agree with the report and with its referee.
- `|A_∞| = ½ log((B + C)/(|Δ|(uv+1))) ≤ ½ log(2(u+v)/|Δ|) < ½ log(6m/S) < L/4 + ½ log 6`, using `C ≤ B`,
  `u + v ≤ (2m + S)/D < 3m/D`, `|Δ| ≥ S/D` and `S > e^{3/2}`.
- `|R| ≤ (log 2)/6`, from `0 ≤ ξ_∞ ≤ (log 2)/3` at `P_i ± P_j`, which are non-zero doubles.

Adding: `2|G_ij| ≤ K_S + L/4 + ½ log 6 − ½ log 2 + (log 2)/6`, which is the claim.

Test B: two doubles on one twist are, after clearing denominators, two full parallel lines of a board (six
squares). 2,637 such pairs on 65 twists (15 with two independent generators), each read as two neighbouring
marks and as the two end marks of an axis. Of the 5,274 readings, 1,225 satisfy the dyadic hypotheses of a
primitive board (odd middle, `8 | S`, `8 | D`) and were tested, 890 as neighbours and 335 as end marks:

- the signed finite sum never exceeds `K_S − (1 − ½v_2(i−j)) log 2`; equality in 303 readings;
- 39,412 prime-by-prime comparisons (17,817 with non-zero mass), all exact;
- the largest `|R|` is `0.08664` (bound used: `0.11552`);
- the largest value of `|2G_ij|` divided by the right-hand side is `0.99987`.

The last number says that (d) has nothing to give away: on rank-one pairs it is attained to four digits.

**A hypothesis that matters.** The dyadic term needs all nine cells odd. In a first run of test B, I also
fed it pairs of doubles of *different* 2-adic depth (after clearing denominators one middle is even); for
those (5) fails and (6) fails by up to `0.52`. This is not a defect, since on a primitive board all cells are
odd. It does show that the dyadic shift `−½ log 2` is real and that the first proof needs it: with `c`
replaced by `c + ¼ log 2` the chain would close only for `L > 13.19` at `η = 0.03` and `L > 16.66` at
`η = 1/20`, above both available floors.

Test C, the seven-square board (`e = 425`, `D = 138600`, `S = 41496`; two genuine marks on the `D`-axis, one
on the `S`-axis): (2) holds for both crossing pairs (`11.59` and `10.08` against `5.71`), and (6) holds for
the pair of `D`-axis marks (`0.537 ≤ 3.747`, with `K_S = 0.878 L`).

### (e) The Schur step — correct and sharp

With `A = (u₀ w₀; w₀ v₀)`, `u₀, v₀ > a`, all off-diagonal entries of absolute value `≤ b < a`:
`z^T A z ≥ (a − b)|z|²`, so `A^{−1} ≤ 1/(a − b)`, and
`det G_S = det A · (h − (u₁, v₁) A^{−1} (u₁, v₁)^T) = 0` with `det A > 0` gives `h ≤ 2b²/(a − b)`. Written
out, `h = (v₀u₁² + u₀v₁² − 2w₀u₁v₁)/(u₀v₀ − w₀²)`, largest at `u₀ = v₀ = a`, `|w₀| = |u₁| = |v₁| = b`,
`w₀u₁v₁ < 0`, where it equals `2b²/(a − b)`. Test F: 200,000 random matrices, maximum ratio `1.000`.

`K_S ≤ ĥ(Q)` holds for **every** mark `Q` of the axis with **no** error term: `K_S` is a sum over finite
places of the minimum over the three marks, the real term is `≥ 0`, and `ξ_∞ ≥ 0`.

### (f) Diagonal dominance — correct

By (b) with the mark `Q` of (e): `ĥ(P_i) > L − ½ log 2 − ĥ(Q)` for all three `i`. By (d): each row sum of
`|G_ij|`, `j ≠ i`, is at most `L/4 + K_S + 2c ≤ L/4 + ĥ(Q) + 2c`. A positive semidefinite matrix that is
strictly diagonally dominant is non-singular.

### The constants, with exact values

`c = 0.332415`. Floors: `L > 12.0625` (earlier cutoff) or `L > 12.4766` (search).

| | `η = 0.03`, `L = 12` | `η = 0.03`, `L = 12.4766` | `η = 1/20`, `L = 12` | `η = 1/20`, `L = 12.4766` |
|---|---:|---:|---:|---:|
| `b/L`, off-diagonal bound on the `S`-axis | 0.16770 | 0.16664 | 0.17770 | 0.17664 |
| `h*/L = 2b²/((a−b)L)` | 0.27134 | 0.26656 | 0.32010 | 0.31461 |
| diagonal lower bound `/L` | 0.69978 | 0.70566 | 0.65102 | 0.65761 |
| row-sum upper bound `/L` | 0.57674 | 0.56985 | 0.62550 | 0.61790 |
| margin (absolute) | 1.4766 | 1.6945 | 0.3062 | 0.4955 |
| coefficient bound `γ₂(L + ½log 2)/(ηL)` | 39.602 | 39.559 | 23.761 | 23.736 |

The printed decimals are all on the safe side: sketch `0.17 > 0.16834`, `0.283 > 0.28196`, `0.68 < 0.6878`,
`0.59 > 0.5897`; `PART2.md` `0.179 > 0.17834`, `0.327 > 0.32695`, `0.643 < 0.6438`, `0.634 > 0.6337`. The
largest `η` for which the chain closes is `0.0552` at `L = 12.06` and `0.0575` at `L = 12.48` (`1/8`
asymptotically).

## 2. Link (g): logic and the coefficient bound — correct

- **Which `K` is opposite to which axis.** The Gram matrix of the `D`-axis has off-diagonal finite mass `K_S`
  and vice versa. The argument reads: *`S`-axis of rank two and `K_D ≤ ηL` imply that the `D`-axis has rank
  three.* Nothing in (b)–(f) distinguishes the axes (`S > D` is never used), so in a board with both ranks
  equal to two, `K_D > ηL` and `K_S > ηL`.
- **Same hypothesis as the sieve.** The sieve's corollary assumes `max{½ log n, K^fin} ≥ δ log e` on each
  axis; `K^fin > ηL` gives it with `δ = η`, through `μ ≥ K^fin` alone. No Lang-type floor is used.
- **`μ ≥ K^fin`.** At every prime the points of pole depth at least `k_p` form a subgroup (formal group of
  the integral equation `Y² = X³ − X`, over `Q_p(√D)`, also at 2); a non-zero element of the marked group is
  a non-zero double; (1) has zero error from below.
- **`H < L + ½ log 2`.** `ĥ(P_i) < ½ log((M_i + D)/g_i)` and `M_i + D ≤ m + S + D < 2m`.
- **Lattice step.** In a basis of the rank-two lattice `Λ` spanned by the marks, the three `2 × 2` minors
  are coprime integers (the marks generate `Λ`) and are the coefficients of the primitive relation up to sign.
  Each is `area(P_j, P_k)/covol(Λ) < H/covol(Λ)`, and `covol(Λ) ≥ μ/γ₂`, `γ₂ = 2/√3`. `Λ ⊂ 2E_n(Q)` is
  torsion-free, so the relation is exact.
- **Numbers.** `‖λ‖_∞ < (γ₂/η)(1 + (log 2)/(2L))`: below `39.61` for `η = 0.03` and below `23.77` for
  `η = 1/20`, when `L > 12`. So the coefficients are at most 39, respectively 23; the sieve at bound 40
  covers both.

## 3. The sieve

### 3.1 Reproduction of the author's run, and the profiles excluded beforehand

`python3 -B squares/effective/sieve.py 40` reproduces the printed table: 51,380,224 ordered pairs after the
table modulo 64, zero after `p = 587`, in 76 s ([`sieve40_author.out`](sieve40_author.out)).

Two profiles are removed before sieving (the certificate keeps `(1,2,3)` and still ends with zero):

- `(0,1,1)`: two marks would be equal up to sign, but their abscissae differ.
- `(1,1,2)`: the report's 3-adic argument, which I checked line by line (identities in
  [`chord_112.gp`](chord_112.gp)). Write the three marks, with signs, as `P − Q, P, P + Q`, where `P, Q` are
  non-zero doubles; `u = x(P)`, `z = x(Q)/u`, `k = D/u`. Then `z` is a rational square, and `1 ± k` are
  rational squares, which forces `v_3(k) > 0` (for `v_3(k) = 0` one of `1 ± k` is `≡ 2 mod 3`; for
  `v_3(k) < 0` it would make `−1` a square). If `P` has the middle abscissa, the chord formula gives
  `z(3 − k²) = 1 + k²`, so `v_3(z) = −1`: odd. If `P ± Q` has the middle abscissa, it gives
  `[z(3 − k²) − (1 + k²)]² = 36 z (1 − k²)(z² − k²)`, whose sides have 3-adic valuations `0` and `≥ 2` when
  `v_3(z) ≥ 0`, and `2h + 2` and `3h + 2` when `v_3(z) = h ≤ −2`. This covers every placement and sign.

This exclusion is needed: with `(1,1,2)` kept, 57 pairs survive at bound 23 through `p ≤ 700`, all containing
the profile `(1,2,1)` (the "group progression" `P_- + P_+ = 2P_0`, which no finite set of the sieve's local
tests can see).

### 3.2 The local conditions, read for soundness

A sieve of this kind is sound if every predicate is a *necessary* condition for a relation.

| Branch | Condition used | Why it is necessary |
|---|---|---|
| chart | all nine cells are squares modulo `p`; `m = 1`, or `m = 0` only for `p ≡ 1 mod 4` | `m = e²`; scaling by a unit square is an isomorphism of the curves and points |
| `p ∤ DS` | the relation holds in `E_D(F_p)` for some signs | good reduction |
| `p | D`, no middle divisible by `p` | relation in the additive group of the cusp, coordinate `x/y` | points of non-singular reduction form a subgroup that maps homomorphically to the smooth locus; true for non-minimal models |
| modulo 64, modulo 9 | `Σ λ_i x_i/y_i ≡ 0` | `64 | D²` and `9 | D²`: the model is `y² = x³` modulo 64 and 9, where `x/y` is additive |
| **secant** (`p | S`, `p ∤ D`, unit ordinate) | `[C]P̄_0 = O`; and `C = 0 ⇒ p | Δ` | lemma below |
| **cusp** (`p | D`, `p | S`) | `p | C`; and `C = 0 ⇒ p | Δ` | lemma below |
| depth (2 and 3) | `2^{s−1} | C`, `C = 0 ⇒ 2^{s−2} | Δ` with `s = min(v_2(S), 7)`; `3^{s} | C`, `C = 0 ⇒ 3^{s} | Δ` with `s = min(v_3(S), 2)` | `t_i ≡ ±t_0` modulo `2^{s−1}`, resp. `3^s`; the lemma below at 2 and 3 (modulus `2^{2s−3}`, logarithm on `Ê(4Z_2)`) |
| order (`p | D` and `p | M_i`) | `p | λ_i` or `gcd(λ_i, #E_u(F_p)/4) > 1` | after scaling by the line content the other two marks lie in the kernel of reduction (`p ∤ S`); the remaining one is a finite point: of order `p` on a cusp, or a non-trivial double under good reduction |

**Lemma (first secant digit).** Let `p` be an odd prime, `E: y² = x³ − D²x` with `D ∈ Z`, and
`P_-, P_0, P_+ ∈ E(Q_p)` with integral abscissae `x_0 − S, x_0, x_0 + S`, `s = v_p(S) ≥ 1`, and `y_0 = y(P_0)`
a unit. Choose the signs of `P_±` so that `y_± ≡ y_0 mod p`. If `λ_-P_- + λ_0P_0 + λ_+P_+ = O` and
`λ_- + λ_0 + λ_+ = 0`, then `p^s | λ_+ − λ_-`.

*Proof.* Put `T_± = P_± − P_0`, so `λ_-T_- + λ_+T_+ = O`. The chord through `P_±` and `−P_0` has slope
`μ_± = (y_± + y_0)/(±S)`, of valuation `−s` because `y_± + y_0 ≡ 2y_0` is a unit. Hence `x(T_±) = μ_±² − x_± − x_0`
has valuation `−2s`: `T_±` lies in the formal group of this integral equation, at level `s`, with parameter
`τ_± = x/y(T_±) = μ_±^{−1}(1 + O(p^{2s}))`. From `y_±² − y_0² = f(x_±) − f(x_0) ≡ 0 mod p^s` one gets
`y_± ≡ y_0 mod p^s`, so `τ_± ≡ ±S/(2y_0) mod p^{2s}`; in particular `τ_+ + τ_- ≡ 0 mod p^{2s}`. For odd `p`
the formal logarithm `ℓ` is an isomorphism of `Ê(pZ_p)` onto `pZ_p` with `ℓ(τ) ≡ τ mod p^{2v(τ)}`. Then
`(λ_+ − λ_-) ℓ(τ_+) = −λ_-(ℓ(τ_+) + ℓ(τ_-)) ≡ 0 mod p^{2s}` and `v(ℓ(τ_+)) = s`. ∎

Good reduction is not used, so the lemma covers both rows "secant" and "cusp". I find every row of the table
correct.

**How the sieve actually works.** The charts are tiny at small primes (3 residue configurations at 5, 9 at
19, 17 at 23) and consist largely of residues with `p | D` or `p | S`. The decisive stages (19, 43, 67, 83,
107: all `≡ 3 mod 8`) therefore go through the rows "secant" and "cusp", not through the generic one.

### 3.3 A second implementation

[`second_sieve.py`](second_sieve.py) is my own program: its charts are built by brute force over all
residues, its group law and its tables modulo 64 and 9 are written from scratch, and each condition of §3.2
beyond first-order reduction can be switched off. It was written after I had read the report and
`sieve.py`, so it is independent in code and derivation, not blind.

- **All conditions, bound 40, the report's 62 primes.** 9,115 profiles and 83,083,225 ordered pairs. At all
  64 stages the number of residue configurations and the number of surviving pairs are equal to those stored
  in the author's `certificate-40.json.gz`. Zero after `p = 587`.
- **Only "secant" and "cusp", bound 40, all primes.** Zero after `p = 619`
  ([`second_sieve_40_minimal.out`](second_sieve_40_minimal.out)). So the exclusion at bound 40 does not need
  the depth conditions at 2 and 3, nor the order test.
- **Ablation at bound 23** (1,933 profiles, 3,736,489 ordered pairs, primes up to 700):

| Conditions beyond first order | Surviving ordered pairs |
|---|---:|
| none | 77,587 |
| depth only | 77,587 |
| secant only, or secant + depth | 65,025 |
| cusp + depth + order (no secant) | 16,424 |
| secant + depth + order (no cusp) | 65,025 |
| secant + cusp | 0 (after `p = 523`) |
| secant + cusp + order, or secant + cusp + depth, or all four | 0 (after `p = 523`) |

So the first proof stands on: first-order reduction (four standard facts), the lemma of §3.2, the exclusion
of `(1,1,2)`, and a finite enumeration that two programs agree on.

### 3.4 Attack on the author's predicates with p-adic boards

A genuine relation holds in `E_D(Q_p)` for every `p`, so every predicate must accept every relation that
holds p-adically to sufficient depth. [`padic_relations.gp`](padic_relations.gp) takes 315 boards over `Z_p`
(`m = 1`, integers `d, s`, all nine cells p-adic squares): 30 at `p = 2` (`v_2(D) = 3, 4, 5`, `v_2(S) = 3..8`),
15 at `p = 3`, 270 at sixteen primes from 5 to 107, chosen to hit every branch of §3.2, including a vanishing
middle with good, cuspidal and order-two reduction of the scaled mark. For each board it lists all integer
vectors with entries of absolute value at most 24 such that `λ_-P_- + λ_0P_0 + λ_+P_+` lies in the formal
group at level `K`, with `K` large enough for the condition being tested (level `v_p(S) + 1` for the first
secant digit; up to 14 at `p = 2`). The arithmetic is plain chord-and-tangent addition over `Q_p`.

[`sieve_soundness.py`](sieve_soundness.py) then calls the predicates of `squares/effective/sieve.py`:

- 75,548 relations, **none rejected**;
- the predicates are selective: they accept 3.7% of random vectors on the dyadic boards, 36% on the triadic
  ones, between 13% and 62% on the others;
- as a control, the predicate of the transposed residues (the other axis, where the relation has no reason
  to hold) rejects 33,755 of the 57,902 relations on the board types where the two axes differ.

This test can only find false exclusions, which is what soundness means; it found none.

### 3.5 Not done

- `PART2.md` §§3–6 (certificate format, bound 74, boundary orbits, eight marks) were read, not refereed. Their
  bound-23 and bound-40 counts agree with my runs.
- The author's `check_certificate.py` and `replay_compact.py` were not run.
- The Lean files of the earlier attack for the secant lemmas were not replayed.

## 4. Dependencies of the final statement

| # | Statement | Used for | Status in this attack |
|---|---|---|---|
| 1 | Height comparison (1): `ĥ = ½h(X) + ξ_∞`, `0 ≤ ξ_∞ ≤ (log 2)/3` on doubles | everything | **Refereed** ([`squares-gram`](../squares-gram/REVIEW.md), S1–S2); re-derived here; tests A, E |
| 2 | Finite mass (5): `Σ_p |A_p| = K_opp − (1 − ½v_2(i−j)) log 2` on a primitive board | (d) | **Refereed** (S5–S7); re-derived here; test B |
| 3 | Real term and pairing remainder | (d) | **Refereed** (S8, S9); re-derived here; test B |
| 4 | `e > 2^18` for every board | `L > 12`; step bound in `PART3.md` | **Exact computation**, reproduced here with different code. For `PART2.md` alone the earlier attack's cutoff `2e² > K_n^7` (**Prior**) is an alternative |
| 5 | Exclusion of the profiles `(0,1,1)` and `(1,1,2)` | both proofs | Written in the sieve report; **checked here** (§3.1) |
| 6 | Sieve at bound 40 (39 is enough; 23 with `η = 1/20`) | first proof only | **Exact computation, reproduced by a second implementation** (§3.3); lemma proved in §3.2 |
| 7 | `E_n(Q)_tors = (Z/2)²`, so `2E_n(Q)` is torsion-free | exact primitive relation | Classical |
| 8 | Hermite's constant `γ₂ = 2/√3`; the Néron–Tate form is positive definite modulo torsion | lattice step; rank ⇔ `det G` | Classical |
| 9 | Heard's theorem: for integers `E, a, b` with `ab ≠ 0` and all nine `E + αa + βb` squares, each of the two triples spans rank `≥ 2` | only for the corollary "some axis has three independent marks" | Literature: a working paper of November 2026, not peer-reviewed. Its proof (primitive divisors: Voutier–Yabuta with Verzobio's correction) was read and found correct by the referee of the Gram report |

Not used by either proof: any independence result of the earlier attack (once item 4 is the search), any
Lang-type floor, the anomalous index, bounded height, any hypothesis on the squarefree parts, and
distinctness of the two twist classes.

## 5. The sieve-free proof of `PART3.md` §1

`PART3.md` appeared during this review. I checked the part that bears on the statement under review: the
inputs (1)–(3), the spectral test, and the paragraph "Two rank-two axes". Not checked: the rest of Part 3.

- **Off-diagonal bound** `|G_ij| ≤ K_S/2 + ¼ log(6m/S) − (1/6) log 2`: this is (d) before `S` is replaced by
  `e^{3/2}`.
- **Step bound** `log S, log D > (3/2)L + (149/100) log 2` for `e > 2^18`: with `X² + Y² = e²`, step `2XY`,
  `X ≤ e − 1` gives `Y² ≥ 2e − 1`, and `4z(e² − z)` increases on `[0, e²/2]`, so the squared step is at least
  `4(2e − 1)(e − 1)²`. Correct, and attained in test D.
- **Trace** `Σ ĥ(P_i) ≥ K_D + ½ log(M_-M_0M_+/D) > 2L + K_D`: from `Σ ½ log(M_i/g_i)`, `∏ g_i = D e^{−2K_D}`
  and `M_- > D`, `M_0 = m`, `M_+ > m`. Correct.
- **Diagonal** `ĥ(P_i) ≥ (log S − 2K_S)/6`: `g_i g'_j | C_ij` for the three `j` gives
  `∏_j g'_j ≤ M_i(M_i² − D²)/g_i³`, hence `(M_i/g_i)³ ≥ ∏_j g'_j = S e^{−2K_S}`. Correct.
- **Spectral test.** If `|G_ij| ≤ b` off the diagonal, then
  `v^T G v ≥ Σ (h_i + b) v_i² − b (Σ |v_i|)²`, and Cauchy–Schwarz makes `G` positive definite when
  `b Σ (h_i + b)^{−1} < 1`, i.e. `h_1h_2h_3 > b²(h_1 + h_2 + h_3) + 2b³`. Correct. The left side of the first
  form increases with `b` and decreases with each `h_i`, so upper bounds for `b` and lower bounds for the
  `h_i` may be inserted; with a trace bound `T`, a common floor `u` and a common cap `H` such that
  `T − 2H < u` and `T − 2u > H`, the convex function `Σ (h_i + b)^{−1}` is largest at `(u, T − u − H, H)`.
  Correct.
- **Step 1** (`D`-axis of rank two forces `K_S > (23/100)L`): with `t = (log 2)/L ∈ (0, 1/18)`,
  `b = 6/25 + (257/2400)t`, `u = 13/75 + (149/600)t`, `H = 1 + t/2`, `T = 2`, the cubic
  `u v H − 2b²(1 + b)` has four positive Bernstein coefficients on `[0, 1/18]`. Recomputed exactly:
  `(4.41, 5.78, 5.23, 2.58)·10^{−4}`. The margin is `0.3%`; the corollary does not depend on it, since with
  `1/5` in place of `23/100` the margin is `17%` and the next step still starts.
- **Step 2.** With both depths `> xL` and an opposite depth `≤ yL`: diagonals `(x, 2 − 37/36, 37/36)`,
  `b = 131/1000 + y/2`. For `(x, y) = (0.23, 0.30), (0.30, 0.35), (0.35, 0.40)` the test gives
  `0.22982 > 0.22046`, `0.29977 > 0.27267`, `0.34973 > 0.33000`. So `K_D, K_S > (2/5)L`.
- **Conclusion.** `‖λ‖_∞ < (2/√3)(37/36)/(2/5) = 2.967`, so all coefficients are at most 2 in absolute value.
  The coefficient sum is even (each mark reduces to the non-zero element of the two-element group of smooth
  points of the cusp modulo 2), so a primitive relation has exactly two odd coefficients: its profile is
  `(0,1,1)` or `(1,1,2)` in some order, and both are excluded (§3.1).

All of this is correct. This proof uses items 1–5, 7, 8 of §4 and no sieve.

## 6. What can honestly be written today

**Theorem.** No magic square of nine distinct positive squares has both axes of rank two. More precisely, on
the primitive board: if the three marks of one axis span rank two, the common finite pole depth of the other
axis exceeds `(23/100) log e`; if both axes have rank two, both depths exceed `(2/5) log e`, which is
impossible.

*Inputs:* the Gram formula for squares (refereed in this attack); the exhaustive search `e > 2^18`
(reproduced); the exclusion of the relation profile `(1,1,2)` (3-adic, checked). *Second proof:* depths
`> (log e)/20`, coefficients ≤ 23, and the exact sieve at bound 40 (reproduced by a second implementation).

**Corollary (with Heard's theorem, a working paper not yet peer-reviewed).** In any magic square of nine
distinct positive squares at least one axis has three independent marks.

A status line for the README:

> Magic squares of squares, both axes of rank two: **excluded**. Level: refereed inside this attack (two
> proofs: Gram coupling plus the profile exclusion `(1,1,2)`; Gram coupling plus an exact sieve reproduced by
> two implementations); inputs: the Gram formula (refereed here), no board with `e ≤ 2^18` (computation,
> reproduced). Not formalised. With Heard's theorem (working paper) every magic square of squares has an axis
> of rank three. The sector with one axis of rank two and one of rank three remains open.

## 7. What a careful human referee would still want

1. **A second reading of the Gram formula's finite part (5)**, by a person, written out in full next to its
   use. Both proofs stand on it, including its dyadic case, and the first proof does not survive without the
   dyadic shift.
2. **One self-contained manuscript.** The argument is spread over `squares/REPORT.md` §3, `PART2.md` §1,
   `PART3.md` §1 and the sieve report, all written within a day.
3. **Formalisation of the short proof.** `PART3.md` §1 plus the `(1,1,2)` exclusion is elementary once (1) and
   (5) are granted: a rank-two Gram criterion, three rational inequalities and one cubic on an interval.
   That is a realistic Lean target with (1), (5) and the Néron–Tate pairing as named hypotheses.
4. **Heard's theorem** refereed, for the corollary only.
5. For the first proof: a blind third implementation of the sieve, or its finite enumeration in Lean with
   the lemma of §3.2 as a named hypothesis.

## 8. Reproduction

```sh
nice -n 19 gp -q -f reviews/squares-22/check_links.gp < /dev/null
nice -n 19 python3 -B reviews/squares-22/center_floor_check.py
nice -n 19 python3 -B squares/effective/sieve.py 40
nice -n 19 python3 -B reviews/squares-22/second_sieve.py 40 600 all report-primes
nice -n 19 python3 -B reviews/squares-22/second_sieve.py 40 900 secant,cusp
nice -n 19 python3 -B reviews/squares-22/second_sieve.py 23 700 none        # and the other rows of the ablation table
nice -n 19 python3 -B reviews/squares-22/second_sieve.py 23 700 all keep-112
nice -n 19 gp -q -f reviews/squares-22/padic_relations.gp < /dev/null > reviews/squares-22/padic_relations.txt
nice -n 19 python3 -B reviews/squares-22/sieve_soundness.py reviews/squares-22/padic_relations.txt
gp -q -f reviews/squares-22/chord_112.gp < /dev/null
python3 -B reviews/squares-22/part3_check.py
```

PARI/GP 2.17.4 and Python 3 with the standard library only, one process at a time. Run times in order: 20 s,
2 s, 76 s, 88 s, 196 s, about 60 s per ablation row, 13 s, 197 s, 1 s, under 1 s, under 1 s.
