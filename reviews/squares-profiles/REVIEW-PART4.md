# Referee report: a second descent for two-support profiles

Under review: [`squares/profiles/PART4.md`](../../squares/profiles/PART4.md) as committed on `main` at `aceb65a`, with
`gaussian_second.py`, `gaussian_elliptic.py`, `gaussian_root_check.py`, `adjacent_factor.py`, `norm13_local.py`,
`gaussian-second-500.csv`, `second-descent-500.csv` and the `.out` files. None of these has changed since.
Background: my reviews of parts 1–3 in this folder; part 3 contains the `(1,0,7)` argument that this report
generalises.

**State of the checks.** Every computation named here had finished before this report was written. Nothing is left
running.

## Verdict

**I could not break it. No clear defect.**

1. **Claim (i), the infinite family, is proved for every `k ≥ 1`, at every height.** The family is the endpoint
   profiles `(a,0,b)` with `a² + b² = 2·5^{2k}`. I re-derived the argument for general `k` (§1). It relies on four
   facts:
   - the Weber value of `E[1 ± 2i]` on `y² = x³ − x` is `T = 1 ± 2i`;
   - every pair with `5 ∣ c` has `T = π` as a root of `U² + V²`;
   - the remaining roots avoid `π` modulo every prime outside `2c`, because reduction is injective on torsion of
     order prime to the residue characteristic;
   - the charts at 2 and 5 are exactly those of `(1,0,7)`, and they lead to the same rank-zero curve.

   Exact checks for `k = 1, 2`:
   - `(17,0,31)` factors over `Q(i)` with degrees `1,1,5,5,25,25,125,125`, as CM predicts;
   - the norm of `F'(π)` has prime support `{2, 5}`.

   **The 21 tabulated exclusions** were reproduced with my own code:
   - the same 62 endpoint survivors;
   - the same 21 rows with `5 ∣ c`;
   - at every extra prime dividing `c`, no admissible first-descent disc has `d² ≡ 1 ± 2i`.
2. **Claim (ii), the procedure and the factor patterns, is correct.** I checked three patterns by direct
   factorisation over `Q(i)`: `(17,31)`, `(7,17)` and `(7,23)` against the CM prediction. Part 3 already gave
   `(1,7)`. The CM degree formula and its sum were re-derived.
3. **Claim (iii) holds as stated.**
   - **Counts.** 31 of 33 and 212 of 233.
   - **Norm-17 ranks, 1 and 2.** Exact and unconditional, by my own 2-isogeny descent over `Z[i]`. That descent
     finds global witnesses for every class it keeps and rejects the two dual classes by local insolubility.
   - **Torsion** is 2, 2, 1, 1, confirmed by `elltors` and by an independent bound from reduction counts.
   - **Norm-13 bounds.** I reproduced unconditionally that both curves have rank in `[1,2]`: a point of infinite
     order on each; the Selmer bound from the sextic field, whose class number is certified as 1 by `bnfcertify`.
     The sharpening of the direct curve to rank exactly 1 rests on the author's dyadic local computation, which I
     did not replay.
   - **Root numbers** are `−1, +1` (norm 13) and `−1, +1` (norm 17). They agree with every rank stated, and the
     parity conjecture would put the undetermined reciprocal norm-13 rank at 2.

| Claim | Verdict | Level after this report |
|---|---|---|
| (i) `(a,0,b)` with `a² + b² = 2·5^{2k}` impossible for every `k ≥ 1`, at every height | Correct | **Written proof, refereed**; exact checks for `k = 1, 2` |
| (i) The 21 endpoint survivors through norm 500 with `5 ∣ c` | Correct | **Written proof plus finite screening, refereed**; screening reproduced by independent code |
| (ii) The procedure of §1; the CM factor patterns and supports of §2 | Correct | Written proof, refereed; three patterns checked by direct factorisation |
| (iii) 31 of 33 and 212 of 233 retained | Correct | Exact |
| (iii) Norm 17: ranks 1 and 2, torsion 2 | Correct | **Unconditional**, independent 2-isogeny descent |
| (iii) Norm 13: torsion trivial; ranks in `[1,2]` | Correct | Unconditional (class number certified) |
| (iii) Norm 13, direct: rank exactly 1 | Plausible, consistent with root number `−1` | Rests on the author's dyadic computation, not replayed |

This is the first referee pass. A statement announced outside the repository needs the second, slower pass
required by the rules of this project.

## 0. What was done

| Script | Content | Output |
|---|---|---|
| [`part4_family.py`](part4_family.py) | Own enumeration of the 62 endpoint pairs of norm at most 500 with a square boundary and of the 21 with `5 ∣ c`, compared with the CSV. For each extra prime `p ∣ c`: every disc passing the first-descent residue test at `p`, from the evaluator of `part3_sieve.py` (three columns, both embeddings, forced unit), checked against `d² ≡ 1 ± 2r` | [`part4_family.out`](part4_family.out) |
| [`part4_family.gp`](part4_family.gp) | The reversed `ψ₅` in `T = 1/x²` factors as degrees `1,1,4` over `Q(i)`, with linear factors `T − (1 ± 2i)`. Direct factorisation of the middle column `U ± iV` for `(17,31)`, `(7,17)`, `(7,23)`, with `A` taken as the normalised square root, not the translation formula. The norm of `F'(π)` for `(17,31)` | [`part4_family_gp.out`](part4_family_gp.out) |
| [`part4_elliptic.gp`](part4_elliptic.gp) | `f₁₃`, `f₁₇` divide the reversed `ψ₁₃`, `ψ₁₇`. The four curves are built from the classical invariants of the quartics, not the report's cubic formula. Torsion by `elltors` and by the gcd of reduction counts; conductors and root numbers. The report's norm-17 models are shown isomorphic over `Q(i)` to these Jacobians, then put through my own 2-isogeny descent over `Z[i]`: global witnesses, and local solubility at `1+i` and at the primes above 17 | [`part4_elliptic.out`](part4_elliptic.out) |
| [`part4_norm13.gp`](part4_norm13.gp) | The sextic field `L = Q(i)(θ)`, `f₁₃(θ) = 0`. `bnfinit` and `bnfcertify` (class number 1, unconditional). Each prime of `Q(i)` over 2 and 13 has a single prime of `L` above it, of odd residue degree. The units with square norm form a subspace of dimension 2 modulo squares | [`part4_norm13.out`](part4_norm13.out) |
| [`part4_adjacent.gp`](part4_adjacent.gp) | Direct factorisation over `Q(√2)` of the adjacent middle factor for `(0,5,1)`, `(0,5,7)`, `(0,13,7)` and `(0,29,1)` | [`part4_adjacent.out`](part4_adjacent.out) |

## 1. Claim (i): the argument for general `k`, step by step

Setup as in Part 3: the endpoint profile `(a,0,b)`, `a < b`, has outer marks `[b]R` and `[a]R` (Bézout), with
`d = D/x(R) ∈ 8Z₂` and `1 ± d` squares. The middle column gives `A² + B² = 2C²`, where `A = A_{b,0}B_a` and
`B = A_{a,0}B_b` are homogenised at `d = u/v` with `T = d²`. The first descent says `(A + iB)/(1+i)` is a unit times
a Gaussian square, so `U ± iV` (that is, `A ± iB`) has even valuation at every odd Gaussian prime.

| Step | Claim | Check | Verdict |
|---|---|---|---|
| The roots | `U² + V² = 0` exactly when `x([b]P) = −x([a]P)` on `y² = x³ − x`, `x(P) = 1/d`, i.e. when `[b]P = ±[i][a]P`. So the roots in `T = 1/x²` are the Weber values of `ker[b − ia] ∪ ker[b + ia]` with `E[1+i]` removed | `x([i]Q) = −x(Q)`; `[b ∓ ia]` has kernel of order `a² + b² = 2c²` containing `E[1+i]`. The two kernels meet only in `E[1+i]` because `gcd(a,b) = 1`. Orbits under `μ₄` have size 4, so there are `2·(2c² − 2)/4 = c² − 1` distinct values, the degree of `U² + V²` in `T`. All roots are simple | Correct |
| The norm-5 root | If `5 ∣ c`, one kernel contains `E[π]` or `E[π̄]`, and their Weber values are `1 ± 2i` | `gp`: the reversed `ψ₅` factors over `Q(i)` as degrees `1,1,4`, the linear factors being `T − (1 ± 2i)`; `ψ₅` vanishes at `x² = 1/(1 ± 2i)`. Since `(b − ia) = (1+i)β` with `β` coprime to `β̄`, exactly one of `π`, `π̄` divides `β` | Correct |
| Integrality | `F = U ± iV`, the conjugate containing `T − π`, satisfies `F = (T − π)G` with `G ∈ Z[i][T]`. Homogenised at `(u², v²)` with equal formal degrees | `T − π` is monic | Correct |
| No collision outside `2c` | For `𝔭 ∤ 2c`, `𝔭` cannot divide both `u² − πv²` and `G(u², v²)` | If `𝔭 ∣ v` then `𝔭 ∣ u`, which is impossible. Otherwise `u²/v² ≡ π`, so `𝔭 ∣ G(π) = F'(π) = lc(F)·∏(π − τ)`. The leading coefficients divide `2c²`. Each `π − τ` is a unit above `𝔭`: the points behind `π` and `τ` lie in `E[2c²]`, reduction is injective on torsion of order prime to `p` (good reduction for odd `p`; Silverman VII.3.1), and the Weber value determines a point up to `μ₄` in every characteristic. Exactly for `k = 1, 2`: the norm of `F'(π)` has support `{2,5}` | Correct, uniformly in `k` |
| Extra primes `p ∣ c`, `p ≠ 5` | None when `c = 5^k`. For mixed `c`, `u² − πv²` is a unit above `p` if no admissible disc has `d² ≡ 1 ± 2i` (both embeddings; every such `p` is `≡ 1 (mod 4)`) | Reproduced for all 21 rows with my own residue test (§2) | Correct |
| 5 | `d ≡ 0` or `∞`. If `5 ∣ u`, `v_π = 1` and `v_π̄ = 0`; if `5 ∣ v`, both are 0 | As in Part 3, independent of `k` | Correct |
| 2 | `u² − πv² ≡ −π (mod 8)`. This rules out the class `i^ε`; dividing by `π` leaves `−1`, which forces `ε = 0` | As in Part 3, independent of `k` | Correct |
| Conclusion | `(d² − π)/π` is a Gaussian square; its norm gives `(5d², 25dz)` on `Y² = X(X² − 10X + 125)`, whose rational points are `O` and `(0,0)` (refereed in Part 3). So `d = 0`, which is no board | — | Correct |

**The family.** The pairs come from the Pythagorean parameters of `(2+i)^k`: `(1,7)`, `(17,31)`, `(73,161)`,
`(191,863)`, …, exactly one pair for each `k`. Up to units and conjugation, `β = π^{2k}` is the only element of norm
`5^{2k}` coprime to its conjugate. The proof never uses a computation that depends on `k`.

**Scope.**
- Either axis, either endpoint order and any ordinate signs are covered, since only abscissae enter.
- Non-primitive boards are covered: `d` is unchanged.
- No rank hypothesis is used.
- Only the middle column of the board enters, together with `1 ± d` square and `d ∈ 8Z₂`.

## 2. The 21 exclusions, reproduced

`part4_family.py` finds 62 endpoint pairs of norm at most 500 with a square boundary, the same set as the CSV; all
of them survive the first descent, as `REVIEW-PART3` shows. Exactly 21 of them have `5 ∣ c`, and these are the 21
rows marked excluded.

At each extra prime the number of admissible discs and the discs with `d² ≡ 1 ± 2i` are:

| `c` | Rows | Extra prime: admissible discs | Discs with `d² ≡ 1 ± 2i` |
|---|---|---|---|
| 5, 25, 125 | `(1,0,7)`, `(17,0,31)`, `(73,0,161)` | none | — |
| 65 | `(47,0,79)`, `(23,0,89)` | 13: 2 | 0 |
| 85 | `(71,0,97)`, `(41,0,113)` | 17: 4 | 0 |
| 145 | `(127,0,161)`, `(119,0,167)` | 29: 2 | 0 |
| 185 | `(119,0,233)`, `(49,0,257)` | 37: 2 | 0 |
| 205 | `(103,0,271)`, `(23,0,289)` | 41: 6 | 0 |
| 265 | `(241,0,287)`, `(151,0,343)` | 53: 2 | 0 |
| 305 | `(137,0,409)`, `(17,0,431)` | 61: 2 | 0 |
| 325 | `(287,0,359)`, `(49,0,457)` | 13: 2 | 0 |
| 365 | `(337,0,391)`, `(281,0,433)` | 73: 6 and 4 | 0 |

This agrees with the CSV. At 29, 37, 53 and 73 the CSV lists raw candidate discs that the full first descent
removes. The joined table has 21 excluded and 212 retained rows; at norm at most 74 it has 2 and 31.

## 3. Claims (ii) and (iii)

**Procedure (§1).**
- **The class argument.** Outside the prime set, at most one factor is divisible by a given prime, so each factor
  has a class equal to a unit times a squarefree product of the allowed primes. This is the standard second
  descent, correct in both PIDs.
- **The genera.** For a simple-rooted factor of degree `e` with `f(0) ≠ 0`, `W² = f(T)/κ` has genus
  `⌊(e−1)/2⌋` and `W² = f(d²)/κ` has genus `e − 1`.
- **The criterion for exclusion.** It correctly requires discarding every admissible twist.

**CM patterns (§2).**
- Each nonunit `γ ∣ β` contributes two factors of degree `φ(γ)/4 = ¼∏p^{k−1}(p−1)`. For split primes this is the
  orbit size under `(Z[i]/γ)^×/μ₄`, with class number one and Weber reciprocity.
- These degrees sum to `(c² − 1)/2 = deg F`.
- Checked directly over `Q(i)`: `(17,31)` gives `[1,1,5,5,25,25,125,125]`, `(7,17)` gives `[3,3,39,39]`, and
  `(7,23)` gives `[4,4,68,68]`.

**Norm 13 and norm 17 (§4).**
- `f₁₃` and `f₁₇` divide the reversed `ψ₁₃` and `ψ₁₇` respectively.
- **Norm 17.** I built the four curves from the quartic invariants (Jacobian `Y² = X³ − 27IX − 27J`). The report's
  models `Y² = X(X² + AX + B)`, `(A,B) = (iρ², −iρ³)` and `(iρ, −iρ)` with `ρ = 1+4i`, are isomorphic to them over
  `Q(i)`: equal `j`, and the twist ratio is a square. My own 2-isogeny descent gives the following.

  | Curve | `φ`-image | Dual image | Rank |
  |---|---|---|---|
  | Direct | all 4 classes, each with a global witness | `{1, ρ}`; the classes `i` and `iρ` are locally insoluble | 1 |
  | Reciprocal | all 4 classes, each with a global witness | all 4 classes, each with a global witness | 2 |

  Both ranks are exact and unconditional. `E[2](K)` has order 2 because the 2-division quadratic has discriminant
  a non-square, so the formula `2^r = |α||α'|/4` applies.
- **Norm 13, torsion.** PARI's `elltors` gives order 1 for both curves, and the gcd of the reduction counts at good
  split primes up to 100 is 1, an independent proof.
- **Norm 13, a point.** The cubic model `Y² = X³ + c₂X² + c₁c₃X + c₃²` (with `g(0) = 1`) has the same `j` as the
  invariant Jacobian. It carries the point `(0, c₃)`, which has infinite order because the torsion is trivial.
- **Norm 13, upper bound.**
  - The 2-division field `L` is sextic and totally complex, with discriminant support `{2, 13}`. `bnfcertify`
    certifies its class number as 1.
  - Each prime of `Q(i)` over 2 and 13 has exactly one prime of `L` above it, with relative residue degrees 3, 3
    and 1. They are odd, so a square norm forces even valuations.
  - The units modulo squares have dimension 3 (rank 2 plus `μ₄`), and those with square norm have dimension 2.

  Hence rank at most 2 for both curves, unconditionally.
- **Norm 13, direct, rank exactly 1.** This rests on the author's dyadic local image (`norm13-local.out`), which I
  did not replay.
- **Root numbers.** Norm 13: `−1` (direct), `+1` (reciprocal). Norm 17: `−1`, `+1`.

**Adjacent factors (§5).**
- Spot check over `Q(√2)`: the middle factors of `(0,5,1)` (degree 6), `(0,5,7)` (18) and `(0,13,7)` (54) are
  irreducible, as the table says.
- So is that of `(0,29,1)` (degree 210), which the table leaves to the parallel computation.

## 4. Findings

### (a) Clear defects

None.

### (b) Fixable gaps

1. **The README row overstates one source of evidence.** It says "elliptic ranks by an independent PARI
   computation", but PARI's `ellrank` works only over `Q`, and these curves are over `Q(i)`. The ranks come from the
   author's own descents. PARI supplied points, torsion and the class group. Suggested wording: "ranks by 2-isogeny
   descent (norm 17) and a Selmer bound with a dyadic computation (norm 13); torsion and the class number by PARI".
2. **State the no-collision step of §3 as a formula.** `G(π) = F'(π) = lc·∏(π − τ)`, each factor a unit above
   `𝔭 ∤ 2c` by injectivity of reduction on `E[2c²]`. The report has it in words ("Away from `2c` the linear factor
   has no common zero with the rest by §2"). The family theorem rests on it for every `k`, so it should be written
   out.
3. **Give the family statement its scope.** Either axis, either endpoint order, every `k ≥ 1`, with the explicit
   pairs from `(2+i)^k`.

### (c) Weak concerns

1. The direct norm-13 rank "exactly one" depends on an unreplayed local computation. The root number `−1` agrees
   with it, and nothing is excluded on its strength.
2. The reciprocal norm-13 rank is in `[1,2]`; the root number `+1` points to 2 under the parity conjecture. The
   report states `[1,2]`, which is correct.

### (d) Optional

1. The middle factor of `(0,29,1)` is irreducible over `Q(√2)`, so the factor method gives nothing there either.
2. The same family argument applies to any `c` divisible by 5 once the extra-prime screening succeeds. For
   `c = 5^k·m` a statement uniform in `k` with `m` fixed would need the screening at the primes of `m` to be
   independent of `k`, which it is not in general. The report does not claim it.

## 5. What I did not check

- The dyadic local image for the norm-13 curves (`norm13_local.py`).
- The adjacent irreducibility certificates beyond the four factorisations above (the 24 + 146 of §5).
- The author's scripts line by line. They need `cypari2`, `flint` and `sympy`, and I reproduced their claims
  independently instead.
- §5 "coordination", which records other reports' claims.

## 6. Reproduction

From this folder (Python 3 standard library; PARI/GP 2.17). Every command finishes in under a minute.

```sh
nice -n 19 python3 -B part4_family.py
nice -n 19 gp -q -s 2G part4_family.gp < /dev/null
nice -n 19 gp -q -s 1G part4_elliptic.gp < /dev/null
nice -n 19 gp -q -s 1G part4_norm13.gp < /dev/null
nice -n 19 gp -q -s 1G part4_adjacent.gp < /dev/null
```

## The statement I would sign

> **Theorem.** Let `k ≥ 1`, and let `a < b` be the coprime odd integers with `a² + b² = 2·5^{2k}`. There is exactly
> one such pair for each `k`: `(1,7)`, `(17,31)`, `(73,161)`, `(191,863)`, …, from the Pythagorean parameters of
> `(2+i)^k`. In a 3×3 magic square of nine distinct integer squares, no axis has outer marks satisfying a relation
> of magnitudes `(a,0,b)`, that is `aP₋ ± bP₊ = O` with the roles of the endpoints in either order, at any height
> and whatever the ranks.
>
> The same holds for the 18 further endpoint profiles of norm at most 500 with `5 ∣ c` that are listed in
> `squares/profiles/gaussian-second-500.csv`.
>
> *Inputs.*
> 1. The refereed theorem (`24 ∣ D`; the smooth-cusp class at 2).
> 2. The refereed reduction to the two-support curve, with `d ∈ 8Z₂` (sector-23 Part 2 §7).
> 3. The refereed first descent (Part 2 §3).
> 4. `E(Q) = {O,(0,0)}` for `Y² = X(X² − 10X + 125)`, unconditional (Part 3, refereed).
> 5. Complex multiplication on `y² = x³ − x`: the Weber values of `E[1 ± 2i]` are `1 ± 2i` (checked).
> 6. Injectivity of reduction on torsion of order prime to the residue characteristic (Silverman VII.3.1).
> 7. For the 18 mixed rows: the finite screening at the primes of `c` other than 5, reproduced independently.
>
> No unrefereed report, conjecture or third-party result enters. *Level:* written proof, refereed once (this
> report); the second, slower pass is needed before outside announcement.

**What must not be said on its strength.**
- That every endpoint profile with `5 ∣ c` is impossible. Beyond norm 500 only the pure powers `c = 5^k` are proved;
  mixed `c` needs its own screening.
- That any endpoint profile with `5 ∤ c`, or any adjacent profile, is excluded by this argument.
- That the norm-13 or norm-17 quotients exclude anything. Their ranks are positive.
- That the two-support sector is closed. 31 of the 33 profiles of norm at most 74 remain for this method. The
  genus-5 Chabauty claim for `(0,5,1)` and the heights work on `(0,29,1)` are separate and not refereed here.
- That the norm-13 ranks are exact. The reciprocal one is undetermined in `[1,2]`, and the direct one is exact
  only through the unreplayed dyadic computation.

## Statements safe to put in the README

Paste-ready status-table row (replaces the current `squares/profiles/PART4.md` row):

| II | Magic squares of squares, a second descent for two-support relations. (i) **For every `k ≥ 1`, no magic square of nine distinct integer squares has, on either axis, outer marks with a relation of magnitudes `(a,0,b)` where `a² + b² = 2·5^{2k}`** (one pair per `k`: `(1,7), (17,31), (73,161), (191,863), …`), at any height. Proof: the middle-column Gaussian factor `T − (1+2i)` (the Weber value of `E[1+2i]`) meets the other factors only above `2c`, by injectivity of reduction on torsion. The places 2 and 5 force `(d² − π)/π` to be a square in `Z[i]`, and the norm lands on the rank-zero curve `Y² = X(X² − 10X + 125)` of the `(1,0,7)` case. The same descent, with a finite screening at the other primes of `c`, excludes all 21 endpoint survivors of norm at most 500 with `5 ∣ c` (below norm 74: `(1,0,7)`, `(17,0,31)`). (ii) The endpoint factor patterns over `Q(i)` follow from CM (two factors of degree `φ(γ)/4` per divisor `γ`). (iii) After both descents 31 of the 33 two-support profiles of norm at most 74 remain, and 212 of 233 placed pairs of norm at most 500. The next endpoint factors give curves over `Q(i)` of positive rank: norm 17, ranks 1 and 2 (exact), torsion 2; norm 13, ranks in `[1,2]`, torsion trivial. They exclude nothing | (i) written proof, **refereed** (general `k` re-derived; exact factorisation and collision support for `k = 1, 2`; the 21 rows' screening reproduced by independent code); second referee pass needed before outside announcement. (ii) written proof, refereed; three patterns factored directly. (iii) norm-17 ranks by an independent 2-isogeny descent over `Z[i]` (unconditional); norm-13 bounds reproduced with the class number certified; the direct norm-13 rank "exactly 1" rests on the author's unreplayed dyadic computation | index 2: refereed (not used: the proof is a descent) | [`squares/profiles/PART4.md`](squares/profiles/PART4.md), [`review`](reviews/squares-profiles/REVIEW-PART4.md) |

Safe statements with evidence levels:

1. The family theorem, in the form signed above. **Written proof, refereed; unconditional.**
2. With the first descent, 31 two-support profiles of norm at most 74 remain open. **Refereed** (reviews of parts
   2–4).
3. The endpoint middle-column polynomial over `Q(i)` splits as CM predicts: two factors of degree `φ(γ)/4` for each
   nonunit divisor `γ` of `β`, where `b − ia = (1+i)β`. **Written proof, refereed; checked on four pairs.**
4. The norm-17 boundary quotients have ranks 1 and 2 over `Q(i)`, with torsion of order 2. The norm-13 quotients
   have trivial torsion and rank 1 or 2. **Unconditional, by independent descents.**
