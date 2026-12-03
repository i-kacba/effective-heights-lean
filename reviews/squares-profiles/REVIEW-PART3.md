# Referee report: two-support boundaries beyond norm 74, and the exclusion of `(1,0,7)`

Under review: [`squares/profiles/PART3.md`](../../squares/profiles/PART3.md) as committed on `main` at `451a1bb`,
with `endpoint7_descent.py`, `boundary_sieve.py`, `check_boundary_sieve.py`, `two-support-500.csv` and the
three `.out` files, all unchanged since. Background: my reviews of the same author's
[census](REVIEW.md) and [first descent](REVIEW-PART2.md) in this folder.

**State of the checks.** Every computation named here had finished before this report was written. Nothing is
left running.

## Verdict

**I could not break it, and I found no clear defect.**

1. **Claim (i): the endpoint profile `(1,0,7)` is excluded at every height, and the proof is complete and
   unconditional.** I re-derived every step (§1):
   - the forced Gaussian unit `−1 + i`;
   - the factorisation of `(A + iB)/(−1+i)` over `Z[i][T]`, recomputed from my own square root of `x([7]R)`,
     with the factors irreducible of degrees `1, 1, 5, 5`;
   - the resultants of `F₁` with the other factors, `4, 1024, 1024π`, supported above 2 and 5 only;
   - why 2 and 5 force `(d² − π)/π` to be a Gaussian square, in both residue cases at 5;
   - the map to `E : Y² = X(X² − 10X + 125)`.

   `E(Q) = {O, (0,0)}` is unconditional. My own full 2-isogeny descent finds Selmer groups of sizes 2 and 2, both
   attained by torsion, so the rank is 0. Reduction at 3 and 7 bounds the torsion by 2. PARI agrees: `ellrank`
   gives `[0,0]`, `L(E,1) ≈ 1.263`, the conductor is 100. Hence `d = 0`, and that is no board. The profile has
   proven local boards at every completion (refereed in `REVIEW-PART2.md`), so the obstruction is genuinely
   global, not a local test in disguise.
2. **Claim (ii), the table of criteria at 2, 3, 5 and 7, is correct.** I re-derived by hand the row at 7 for
   adjacent pairs and the row at 5 for endpoints (§3). I then checked the whole table, the dyadic rule included,
   against the actual test on every placed pair of norm at most 300: 34,140 (pair, prime) cases, no mismatch.
   - **Limitation 1** (no fixed finite set of residue primes forces the square-boundary property) is correct.
   - **Limitation 2** (large primes always admit non-boundary discs) is correct. Its genus-192J−63 cover rests on the
     branch computation of `squares/sector23/PART3.md` §4, which has since been refereed with no defect, plus
     one short step that I supply in §3.
3. **Claim (iii) is reproduced in full** by my own implementation. It shares no code with either author, and its
   two evaluators were validated against each other on 62,310 values. It covers all 76,050 placed pairs:
   - the histogram of first obstructions through 307 is identical, in all 38 entries;
   - the 260 survivors equal the CSV;
   - the first obstructions from 311 to 5000 agree for all 56 survivors without a direct square;
   - the categories are the same: 142 and 62 direct, 23 reversed-only, 33 neither, then 204, 21 and 8;
   - so are the eight remaining "neither" pairs and every line of the table by norm.

   The author's own cross-check is **not independent in the sense of the rules** (§2).
4. **Claim (iv): the arithmetic is right.** The rates are as stated. The conic constants are correct, the integral
   included. All 204 direct-square placed pairs up to 500 survive, against the asymptotic `(A+2B)N = 205.9`. The
   `1/N` law is stated as conditional, and it is.

| Claim | Verdict | Level after this report |
|---|---|---|
| (i) `(1,0,7)` excluded at every height | Correct | **Written proof, refereed**; every finite input recomputed independently; unconditional |
| (ii) Criteria at 2, 3, 5, 7 (classes modulo 840) | Correct | **Written proof, refereed**; checked on 34,140 cases |
| (ii) Limitation 1 (CRT) | Correct | Written proof, refereed |
| (ii) Limitation 2 (degree 256, genus `192J − 63`, Hasse–Weil) | Correct | Written proof, refereed; uses the refereed sector-23 branch computation and one added step |
| (iii) 76,050 placed pairs; 260 through 307; 233 through 5000; 8 "neither" | Correct | **Exact computation, reproduced in full by an independent implementation** |
| (iv) Density arithmetic | Correct | Checked; the law itself is conditional, as labelled |

The exclusion of `(1,0,7)` is meant to be announced outside the repository. The rules of this project require a second, slower
referee pass first; this report is the first pass.

## 0. What was done

| Script | Content | Output |
|---|---|---|
| [`part3_endpoint7.gp`](part3_endpoint7.gp) | The whole `(1,0,7)` certificate from my own derivation:<br>• `B₇ = d²⁴ψ₇(1/d)` and `A` the normalised square root of `x₇B₇²`<br>• the forced unit by brute force modulo 8<br>• the exact identity `(A+iB)/(−1+i) = −F₁F₂F₃F₄` and `nffactor` over `Q(i)`<br>• all pairwise resultants and the values `F_j(π)`<br>• the residues at 5 and modulo 8; the norm map<br>• `E`: conductor, `elltors`, `ellcard` at 3 and 7, `ellrank`, `ellanalyticrank`, and my own 2-isogeny Selmer computation | [`part3_endpoint7.out`](part3_endpoint7.out) |
| [`part3_sieve.py`](part3_sieve.py) | The first descent on placed pairs, standard library only. Two evaluators: my polynomial method (division polynomials of `E_d`, square roots; no translation formula) and a pointwise homogeneous evaluator using the translation formula. Modes `--validate`, `--sample 60`, `--eight`, `--full 500` (sharded) | [`part3_validate.out`](part3_validate.out), [`part3_sample60.out`](part3_sample60.out), [`part3_eight.out`](part3_eight.out) |
| [`part3_compare.py`](part3_compare.py) | Combines the full replay and compares it with the CSV and `boundary-sieve-500.out` | [`part3_full500.out`](part3_full500.out) |
| [`part3_criteria.py`](part3_criteria.py) | The criteria of §1 against the actual test at 2, 3, 5, 7 for every placed pair of norm at most 300 | [`part3_criteria.out`](part3_criteria.out) |
| [`part3_density.py`](part3_density.py) | §5 arithmetic: the rates, the count of direct-square pairs, the conic constants, the integral | [`part3_density.out`](part3_density.out) |

## 1. Claim (i): the proof for `(1,0,7)`, step by step

Board notation as in PART2. The profile `(1,0,7)` means `P_∓ = ±[7]P_±` for the outer marks of one axis. By
Bézout the supported marks are `[7]R` and `R` for a rational double `R`, and `d = D/x(R) ∈ 8Z₂`. The middle column
holds `x₇`, `Z = (1 + x₇)/2` and `1`. Its first descent is `A² + B² = 2C²` with `A = A_{7,0}`, `B = B₇`
homogenised at `d = u/v`. These have `gcd(A,B) = 1` and both are odd.

| Step | Claim | My check | Verdict |
|---|---|---|---|
| Unit | `ε = 1`: `(A+iB)/((1+i)i)` is a Gaussian square, the other class is not | `(A(0),B(0)) = (1,7)`, so `(U,V) = (4,3)`; brute force modulo 8 rejects `ε = 0` and accepts `ε = 1` | Correct |
| Factorisation | `(A+iB)/(−1+i) = −F₁F₂F₃F₄` over `Z[i][T]`, `T = d²` | Exact identity with my independently computed `A, B`; `nffactor` over `Q(i)` gives irreducible factors of degrees `1, 1, 5, 5`. At `T = 0` both sides equal `3 − 4i = (2 − i)²` | Correct |
| Resultants | `F₁ = T − π` meets the others only above 2 and 5 | `F₂(π) = 4`, `F₃(π) = 1024`, `F₄(π) = 1024π`. Every pairwise resultant has norm supported on `{2, 5}` | Correct |
| Odd primes outside 5 | `v_𝔭(u² − πv²)` is even | If `𝔭` divides `u² − πv²` and another homogenised factor, then `𝔭 ∤ v` (else `𝔭 ∣ u`, against `gcd(u,v) = 1`), so `u²/v² ≡ π` and `𝔭 ∣ F_j(π)`. Otherwise the valuation equals that of the square `(A+iB)/(−1+i)`. The common factor `v²⁴` is a square | Correct |
| 2 | `u² − πv² ≡ −π (mod 8)`, a unit | `8 ∣ u`, `v` odd | Correct |
| 5 | `d ≡ 0` or `∞` modulo 5 only; `v_π ∈ {0,1}` and `v_π̄ = 0` | `1 ± d` rational squares leave only `d ≡ 0` among the finite residues (by hand and in `gp`). If `5 ∣ v`, the factor is a unit at both primes above 5. If `5 ∣ u`, `v_π = 1` and `v_π̄ = 0` | Correct |
| Class | `u² − πv² = i^ε π^j γ²` | Units modulo squares are `{1, i}` | Correct |
| `j = 1`, `ε = 0` | `−π` modulo 8 is neither `γ²` nor `iγ²` for odd-norm `γ`, so `j = 1` (hence `5 ∣ u`); then `(u² − πv²)/π ≡ −1` forces `ε = 0` | Brute force over residues modulo 8 | Correct |
| Norm map | `(d⁴ − 2d² + 5)/5 = z²` and `(X,Y) = (5d², 25dz) ∈ E(Q)` | Polynomial identities checked; `d = 0` gives `−1 = i²`, as it must | Correct |
| `E(Q)` | `{O, (0,0)}` | Own 2-isogeny descent: `S(φ) = {1, 5}`, since negative classes fail over `R` because `X ≥ 0`. `S(φ̂) = {±1}`: the classes `±2, ±10` fail at 2 and `±5` fails at 5. Both are attained by torsion, so the rank is 0 unconditionally. `#Ẽ(F₃) = 2` and `#Ẽ(F₇) = 10` give torsion of order 2. PARI: `ellrank = [0,0]`, analytic rank 0 with `L(E,1) ≈ 1.2631`, conductor 100 | Correct, unconditional |
| Conclusion | `X = 0`, so `d = 0`, so `D = 0`: no board | — | Correct |

**Scope checks.**
- **Signs and reversal.** Only abscissae enter, so ordinate signs play no role, and the reversed placement
  `(7,0,1)` is the same curve.
- **Either axis.** The argument applies to either axis.
- **Primitivity.** Non-primitive boards give the same `d`; `d ∈ 8Z₂` is read off the primitive representative.
- **"5 divides the relevant quantities".** Both cases are treated: `5 ∣ v` is impossible, and `5 ∣ u` is forced.
- **What it uses.** Only the middle column (three cells), `1 ± d` square and `d ∈ 8Z₂`. So it holds for the
  stated profile without any other column.
- **Rank.** Neither rank of the axis is used. A non-primitive relation reduces to the primitive one, because the
  marked group is torsion-free.

## 2. Claim (iii): the replay and its independence

| | Referee (`part3_sieve.py --full 500`) | Report |
|---|---|---|
| Placed pairs | 76,050 | 76,050 |
| First obstruction through 307 (place: count) | `0:260, 2:44403, 3:15849, 5:6363, 7:4184, 13:610, 17:1668, …, 283:1` (38 entries) | identical |
| Survivors through 307 | 260, equal as a set to `two-support-500.csv` | |
| First obstruction 311–5000, survivors without a direct square | 56 compared, no difference | |
| Categories through 307 | 142 adjacent direct, 23 reversed-only, 31 adjacent neither, 62 endpoint direct, 2 endpoint neither | same |
| Through 5000 | 204 direct, 21 reversed-only, 8 neither | same |
| The eight | `(49,241), (289,319), (271,359), (361,241), (361,311), (359,439), (359,449), (31,479)`: no failure through 5000. Their reversals fail at 151, 43, 67, 151, 43, 449, 149, 43 | same |
| Table by norm (25, …, 500) | every entry | identical |

The pointwise evaluator agrees with the polynomial one on all 62,310 values tested: odd indices up to 61, nine
primes, every `d` including `∞`, all columns. On norm at most 60 (1,092 placed pairs) the polynomial method agrees
pair by pair with the author's `residue_sieve`.

Direct-square pairs are counted as passing every prime without a search. That is correct: the rational point at
`d = 0` satisfies the global descent, so it passes every residue test.

**Independence of the author's check.** `check_boundary_sieve.py` imports `profiles` and `residue_sieve` from the
primary `boundary_sieve.py` and only patches the evaluator. The primary evaluator is the sector author's
`part3_discs.entries`. The screening loop is therefore shared, and the check covers norm 25 and two witnesses.
That is not a direct implementation in the sense of the replay rule. My replay closes the gap for the whole
range.

## 3. Claim (ii): the criteria and the two limitations

**Row at 7, adjacent pairs, re-derived.** Write `(a,b)` with `a` outside and `b` centre. The dyadic unit is `δ_b`;
the dyadic rule `a ≡ ±1 (mod 8)` was checked on all pairs of norm at most 300. Modulo 7 the base conic allows
`d ∈ {0, ±1}`.

- **At `d = 0`** all three columns are `(A,B) = (a,b)`. The conditions are: `2b² − a²` square, and
  `(a + rb)δ_b(1 + r)` square for `r = ±3`.
- **At `d = 1`** the two non-vanishing columns are `L_aL_b(δ_a, δ_b)`. Their quotient is `1` or
  `(r−1)/(r+1) = (r−1)²`, a square, so they always pass. The vanishing column is `δ_aδ_bL_aL_b(b, a)`, which
  gives `2a² − b²` square and `(b + ra)δ_a(1 + r)` square.
- **`d = −1`** is the reflection.

This is exactly the row "at least one of `(u,v) = (a,b), (b,a)`".

**Row at 5, endpoints, re-derived.** Modulo 5 the conic allows `d ∈ {0, ∞}`.

- **At `d = 0`:** `(a + rb)/((1+r)r^ε)` square for `r = ±2`.
- **At `d = ∞`, the non-middle columns** are `(δ_a, δ_b)`, with unit quotient `δ_a r^{−ε}` or
  `δ_a(1−r)/((1+r)r^ε)`. They are squares exactly when `ε = [δ_a ≠ δ_b]`, which is the dyadic `ε`.
- **At `d = ∞`, the middle column** is `δ_aδ_b(b, a)`. The condition for `r` equals the condition at `d = 0` for
  `−r`, up to the square factor `r(1−r)/(1+r) = r(1−r)²/2`, and `r/2` is a square modulo 5 for both roots.

The rational condition is the product of the two unit conditions. This is the row as stated.

The whole table (rows 3, 5, 7, both placements, and the dyadic rule) was compared with the actual test on every
placed pair of norm at most 300: no mismatch in 34,140 cases. The criteria depend only on `a, b` modulo
`840 = 8·3·5·7`, so a failed row excludes the whole class.

**Limitation 1.** For `a ≡ b ≡ 1 (mod M)` the point `d ≡ 0` passes every rational and unit test at the
prescribed primes, and the dyadic test as well. Such pairs number `≫ N²`, while the boundary conics carry `O(N)`
pairs. Correct, also with prescribed prime powers.

**Limitation 2.** Adjoin `√(1 ± d)` and, in each column, the square roots of the two conjugate normalised factors:
eight classes, so degree 256.
- **Step I supply.** In each column the polynomial `2B² − A²` (resp. `A² + B²`) has `N = a² + b² − 2` simple
  private zeros (sector-23 PART3 §4, refereed with no defect, item 18). These split between two coprime
  conjugate factors of equal degree `N/2 ≥ 1`. So every one of the six factors has private simple zeros, and all
  eight classes are independent. The report says "partition … into disjoint nonempty sets"; this one line makes
  it complete.
- **Genus.** There are `3N + 3` branch places, each with inertia of order 2, so Riemann–Hurwitz gives
  `g = 64(3N+3) − 255 = 192N − 63`.
- **Model and reduction.** The cover is defined over `Q` (the set of radicands is Galois-stable). For all but
  finitely many `p` it reduces to a smooth, geometrically irreducible curve of the same genus. An `F_p`-point
  away from the `h` excluded parameters passes the residue test: at inert `p` the condition is exactly the norm
  condition.
- **Conclusion.** Hasse–Weil gives such points once `p + 1 − 2g√p > 256h`. Correct.

For `(79,1)` the threshold is about `p ≈ 6·10¹²`, so the large first failures in the table (1303, 1987) do not
contradict it.

## 4. Claim (iv): density arithmetic

- **Rates.** 76,050 placed pairs, against `3N²/π² = 75,991`. The rates are `0.34188%`, `0.30638%` and `0.82840%`.
- **Conic counts.** `A = 1/(2π)` and `B = √2 log(1+√2)/π²` give `(A+2B)·500 = 205.9`, against the 204
  direct-square pairs found. Every one of the 204 survives, as the rational boundary requires.
- **Integral.** `∫₀^{π/4} dθ/(cos2θ + sin2θ) = log(1+√2)/√2`, confirmed to 8 digits.
- **Conditional proportion.** At `N = 500` it lies between `0.2709%` and `0.3648%`. The observed `0.3064%` sits
  inside that window.

The `1/N` statement is explicitly conditional on the all-place boundary implication, which is open (the eight
"neither" pairs).

## 5. Findings

### (a) Clear defects

None.

### (b) Fixable gaps

1. **State the inputs of the `(1,0,7)` theorem at the theorem.**
   - From earlier reports: `24 ∣ D` and the smooth-cusp class at 2 (refereed theorem); the reduction to the curve
     and the first descent with the forced unit (PART2, refereed).
   - New here: the factorisation, the local analysis and `E(Q)`.
   - The proof is complete, but a reader quoting it should see that nothing else enters.
2. **The independent check of §2 is not independent**, because it shares the screening loop (§2). Cite a direct
   implementation, for example `part3_sieve.py` here.
3. **Limitation 2.** Add the one line on conjugate splitting (§3). Replace "awaiting review" with the now-refereed
   sector-23 PART3 §4.

### (c) Weak concerns

1. The title of §1 calls the criteria "the uniform small-prime theorem". It is a theorem about the first descent
   at four primes, not about boards. The text says so; the heading could too.
2. §3 "Reversed boundaries" and "Ranks on the open local arcs" were read, not checked in detail. They are not
   among the summarised claims. The report states that local solubility of 21 reversed-only profiles at the
   remaining primes is open.

### (d) Optional

The descent for `(1,0,7)` worked because the middle-column polynomial has a factor `T − π` coprime, away from 10,
to the rest. That is a property of this profile. A quick search of the other 32 two-support survivors of norm at
most 74 for linear or low-degree Gaussian factors would show where the same method can be tried next.

## 6. What I did not check

- The author's `endpoint7_descent.py` and `check_boundary_sieve.py` line by line. They need `cypari2`, `flint` and
  `sympy`; I reproduced their results independently instead.
- §3 "Reversed boundaries" and "Ranks on the open local arcs" in detail.
- Any rational-point question on the remaining curves.

## 7. Reproduction

From this folder (Python 3 standard library; PARI/GP 2.17). The full replay is about 5 minutes in three shards;
everything else takes under 2 minutes.

```sh
scratch="$(mktemp -d)"
nice -n 19 gp -q -s 512M part3_endpoint7.gp < /dev/null
nice -n 19 python3 -B part3_sieve.py --validate
nice -n 19 python3 -B part3_sieve.py --sample 60 --repo ../..
nice -n 19 python3 -B part3_sieve.py --eight
for i in 0 1 2; do
  nice -n 19 python3 -B part3_sieve.py --full 500 --shard "$i/3" --out "$scratch/full-$i.json" &
done; wait
python3 -B part3_compare.py ../.. "$scratch"/full-?.json
nice -n 19 python3 -B part3_criteria.py 300
python3 -B part3_density.py
```

## The statement I would sign

> **Theorem.** In a 3×3 magic square of nine distinct integer squares, no axis has outer marks with
> `P₋ = ±[7]P₊` or `P₊ = ±[7]P₋`. Equivalently, neither axis carries a relation of magnitudes `(1,0,7)`, at any
> height, whatever the ranks.
>
> *Inputs.*
> 1. A primitive board has `24 ∣ D, S`, and its marks are rational doubles in the non-zero class of the smooth
>    cusp at 2. This is the refereed theorem `squares/THEOREM.md`, §§1–2.
> 2. Reduction to a rational point of the two-support curve with `d = D/x(R) ∈ 8Z₂`. This is
>    `squares/sector23/PART2.md` §7, refereed.
> 3. The middle-column first descent with forced Gaussian unit `−1 + i`. This is `squares/profiles/PART2.md` §3,
>    refereed in `REVIEW-PART2.md` and in `reviews/squares-sector23/REVIEW-PART3.md`.
> 4. The exact identity `(A+iB)/(−1+i) = −F₁F₂F₃F₄` in `Z[i][T]`, with `F₂(π), F₃(π), F₄(π) = 4, 1024, 1024π`.
>    Verified by two independent computations.
> 5. `E(Q) = {O,(0,0)}` for `E : Y² = X(X² − 10X + 125)` (conductor 100). This is a complete 2-isogeny descent
>    plus the torsion bound from reduction at 3 and 7. It is unconditional; PARI's rank bounds and analytic rank
>    agree.
>
> No conjecture, unrefereed report or third-party paper is used. *Level:* written proof, refereed once (this
> report); a second, slower pass is required before announcement outside the repository.

**What must not be said on its strength.**
- That the relation curve of `(1,0,7)` has no rational points. It has the degenerate boundary `d = 0`; only
  boards are excluded.
- That any other profile is excluded by this argument. The factor `T − π` is specific to `(1,0,7)`.
- That the two-support sector, or any norm range of it, is closed. Of norm at most 74, 32 two-support profiles
  remain open, and all larger norms and every full-support profile are untouched.
- That the square-boundary law holds. Eight "neither" pairs survive the first descent through 5000, and the
  all-place statement is open.
- That this is evidence for or against the existence of a magic square of squares in general.

## Statements safe to put in the README

Paste-ready status-table row (replaces the current `squares/profiles/PART3.md` row):

| II | Magic squares of squares, two-support relations beyond norm 74. (i) **No magic square of nine distinct integer squares has, on either axis, outer marks with `P₋ = ±[7]P₊` or `P₊ = ±[7]P₋`** (relation `(1,0,7)`), at any height, although this profile has local boards at every completion. Proof: a second Gaussian descent on the middle column. `(A+iB)/(−1+i) = −(T−π)F₂F₃F₄` with `π = 1+2i`, `T = d²`, and the factor `T − π` meets the others only above 2 and 5. The places 2 and 5 force `(d²−π)/π` to be a square in `Z[i]`. Its norm gives a point with `X = 5d²` on `Y² = X(X²−10X+125)`, whose rational points are `O, (0,0)` (rank 0 by a complete 2-isogeny descent, torsion 2). Hence `d = 0`. (ii) The first descent at 2, 3, 5, 7 is given by explicit criteria on `(a,b)` modulo 840. No fixed finite set of residue primes forces the square-boundary property. For a fixed pair, large primes always admit non-boundary discs (a cover of degree 256 and genus `192J − 63`). (iii) Of the 76,050 placed coprime odd pairs of norm at most 500, 260 pass the first descent through 307 and 233 through 5000: 204 with a direct square boundary, 21 reversed-only, 8 with neither. Finite tests do not establish the square-boundary law. Open: the 32 two-support profiles of norm at most 74 left after `(1,0,7)`, larger norms, full support | (i) written proof, **refereed** (every step re-derived; factorisation, resultants, local analysis and `E(Q)` recomputed independently; unconditional); a second referee pass is needed before outside announcement. (ii) written proofs, refereed; criteria checked on 34,140 cases. (iii) exact computation, **reproduced in full by an independent implementation** (all 76,050 pairs; identical first obstructions) | index 2: refereed (not used: the proof is a descent) | [`squares/profiles/PART3.md`](squares/profiles/PART3.md), [`review`](reviews/squares-profiles/REVIEW-PART3.md) |

Safe statements with evidence levels:

1. The `(1,0,7)` theorem, in the form signed above. **Written proof, refereed; finite inputs recomputed
   independently; unconditional.**
2. With the first descent, 32 two-support profiles of norm at most 74 remain possible on a rank-two axis.
   **Refereed** (this report and `REVIEW-PART2.md`).
3. The first descent at 2, 3, 5, 7 is equivalent to explicit congruence criteria on the pair modulo 840. A failed
   criterion excludes the whole class at every height. **Written proof, refereed; computation on 34,140 cases.**
4. The first descent, at any finite set of primes, leaves a positive proportion of pairs off the boundary
   conics; for a fixed pair it never fails at large primes. **Written proofs, refereed.**
5. Of the 76,050 placed coprime odd pairs of norm at most 500, 260 pass the first descent at every prime up to
   307, and 233 at every prime up to 5000. Eight of them have no square boundary expression. **Exact computation,
   reproduced independently.**
