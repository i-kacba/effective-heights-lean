# Referee report: `squares/sector23/PART4.md` (the three-column descent for `(0,q,1)` at all primes)

Under review: [`squares/sector23/PART4.md`](../../squares/sector23/PART4.md) with `part4_periods.py`,
`part4_sieve.py`, `part4_extend.py`, `part4_pell.py`, `part4_kernel.gp`, at commit `82fc77d`. I refereed it
adversarially. I derived each statement before reading its justification. My scripts use a method of my own
(§1.3) and share no code with the authors.

**State of the checks.** Every computation named here had finished before this report was written. Nothing is
left running.

## Verdict

**I could not break it. No clear defect. Claims (i), (ii), (iii) hold as stated**, (ii) with the scope fixed in
[§2.2](#22-the-negative-statement-exactly).

1. **(i) Density and the range below 3400.** Correct.
   - The rule at a general odd prime uses every admissible disc of `d`: `d = 0`, `d = ±1` when 2 is a square,
     `d = ∞` when `−1` is a square, and every `d` with `1 ± d` nonzero squares. I checked this disc by disc
     against a polynomial computation on all of `P¹(F_p)` (424 pairs `(q, p)`, `p ≤ 101`).
   - My recomputation of the density from my own residue classes gives **exactly** the two fractions of the
     report: `0.01407766…` and, with the 7-adic rule, `0.00967839686…`. So the relation is excluded for a set
     of odd `q` of density `> 99.03216%`.
   - For every odd `q` from 3 to 3401 my first obstructing prime equals the authors' (1,700 indices, no
     difference). Only `5, 29, 169, 985, 3401` have none below 5000. The largest one needed is **487**.
   - `q = 3401`: I find a strict witness at every one of the 78,497 odd primes up to `10^6`, with the same four
     counts as the report (29,396; 7,366; 4,834; 36,901), and the discs `d = 8` at 359 and `d = 120` at 64439.
2. **(ii) The Pell index 29.** The certificates are reproduced: irreducibility, the factor degrees, all twelve
   character masks, both kernels, good reduction at 3. The negative statement is correct but narrower than its
   one-line summaries suggest: it concerns finitely many torsors that are **unramified at the boundary point**,
   and it holds for every profile with a rational boundary, not only for 29. §2.2 states exactly what is proved.
3. **(iii) The targets `W_q`.** Correct. It is a reformulation of the kernel equality and excludes nothing.

The summary claims nothing beyond what is proved, and says what is open. I report three points of exposition
(§5 (b)) and some context that a reader of the number 99% needs (§5 (c)).

**Outside the claims.** 3401 is not isolated: below 10,000 the indices `6161` and `8399` behave in the same way
(no obstruction at the odd primes up to 200,000), and three further indices without any residue obstruction
are excluded only by the 7-adic valuation rule (§5 (d4)). The list of unobstructed indices below 5000 agrees
with the authors' sieve; the continuation to 200,000 is my computation alone.

## Per-claim table

Levels as in my part 3 report: **Written, refereed**; **Exact computation** (reproduced by my own
implementation); **Read**.

| # | Claim | Verdict | Level | How checked |
|---|---|---|---|---|
| 1 | §1: 7-adic rule, exclusion: for `q ≡ ±5 mod 28` a board needs `2q² − 1` square in `Q_7` | Correct | Written, refereed | by hand; control modulo `7^4` on 686 indices |
| 2 | §1: 7-adic rule, solubility in the other cases | Correct | Written, refereed | by hand; not used by any exclusion |
| 3 | §1: conditional proportion `1/16`, survival `33/112` at 7 | Correct | Written, refereed | by hand; 285,714 indices: `0.0624996` |
| 4 | §1: the rule (1) at an odd prime: the list of discs, the two boundary pairs | Correct | Written, refereed | by hand; 424 disc-by-disc comparisons |
| 5 | §1: periodicity modulo `M_p = lcm(4, 2r_d)` | Correct | Written, refereed (second proof, §1.3) | by hand; 8,856 further indices |
| 6 | §1: the printed rows at 11, 13, 17, 31 | Reproduced exactly | Exact computation | `part4_rules.gp` |
| 7 | §1: the two density fractions; **claim (i), density** | Reproduced exactly | Exact computation: rules by three implementations, count by two | `part4_density.py`; Monte Carlo |
| 8 | §2: odd `q ≤ 3399`, non-Pell: an obstruction below 5000 | Reproduced exactly | Exact computation, two implementations, row by row | `part4_first.gp`, `part4_compare.py` |
| 9 | §2: `q = 3401`, strict witnesses through `10^6`, the four counts, 359 and 64439 | Reproduced exactly | Exact computation | `part4_3401.gp` |
| 10 | §2: `q = 3401` at 2 and at the real place | Correct | Written, refereed | by hand |
| 11 | §2: "Open, all primes"; the genus `192(q² − 1) − 63` | Consistent | Read | equals an étale `(Z/2)³` cover of genus `24q² − 31` |
| 12 | §3: genera 209 and 104; `(1 + 29π)/(1 + π) = (7 − 2π)²` | Correct | Written, refereed | by hand; exact |
| 13 | §3: irreducibility of `A + πB` (degree 210) and `A_1 + πB` (degree 420) over `Q(√2)` and `Q(ζ_8)` | Reproduced | Exact computation | `part4_pell29.gp` 2 |
| 14 | §3: factorisation on the base conic: 840 + 840, and 1680 | Correct | Written, refereed | by hand; residues recomputed |
| 15 | §3: the table of ranks: 7 / 6 and 5 / 5 | Correct | Written, refereed | identities by hand; masks and kernels recomputed |
| 16 | §3: the limit of finite descent and of finite sieves; **claim (ii), negative statement** | Correct, with the scope of §2.2 | Written, refereed | by hand |
| 17 | §3: the conditional target at 3 on the genus-209 curve | Correct (conditional) | Written, refereed | by hand; reduction at 3 recomputed |
| 18 | §4: `W_n = exp(ℓ(S_n) − 𝒬(ne_P + e_Q))`; **claim (iii)** | Correct | Written, refereed | by hand; 60 digits on irrational points |
| 19 | Summary and "Open" | Accurate | – | §4 |
| 20 | The wording repairs to `PART2.md` in the same commit | Consistent | Read | the three changed passages; not refereed again |

## 0. What was done

| Script | Content | Output |
|---|---|---|
| [`part4_lib.gp`](part4_lib.gp) | my pointwise method: the three signed pairs from a half of the generator (§1.3) | – |
| [`part4_validate.gp`](part4_validate.gp) | the method against exact polynomial values and against the polynomial test of my part 3 review, disc by disc | [`part4_validate.out`](part4_validate.out) |
| [`part4_rules.gp`](part4_rules.gp) | `M_p`, `G_p`, `B_p^±` at the 35 odd primes up to 151; periodicity | [`part4_rules.out`](part4_rules.out) |
| [`part4_density.py`](part4_density.py) | the exact density from those rules, by my own count | [`part4_density.out`](part4_density.out) |
| [`part4_first.gp`](part4_first.gp), [`part4_compare.py`](part4_compare.py) | first obstructing prime of every odd `q ≤ 3401`; comparison with the authors' sieve | [`part4_first.out`](part4_first.out), [`part4_compare.out`](part4_compare.out) |
| [`part4_first.gp`](part4_first.gp) with `PART4_QMAX=9999`, [`part4_next.gp`](part4_next.gp) | optional: the odd `q` below 10,000, and the unobstructed ones at primes up to 200,000 (§5 (d4)) | [`part4_first_9999.out`](part4_first_9999.out), [`part4_next.out`](part4_next.out) |
| [`part4_3401.gp`](part4_3401.gp) | strict witnesses for 3401 at every odd prime up to `10^6` | [`part4_3401.out`](part4_3401.out) |
| [`part4_local7.gp`](part4_local7.gp) | the 7-adic rule modulo `7^4`; the proportion `1/16` | [`part4_local7.out`](part4_local7.out) |
| [`part4_pell29.gp`](part4_pell29.gp) | every certificate of §3 from my own polynomials | [`part4_pell29.out`](part4_pell29.out) |
| [`part4_wrecurrence.gp`](part4_wrecurrence.gp) | the recurrence of §4 on real points that are not rational | [`part4_wrecurrence.out`](part4_wrecurrence.out) |
| authors' replays, run unchanged | `part4_periods.py`, `part4_extend.py` (full, `10^6`), `part4_kernel.gp` | [`part4_author.out`](part4_author.out) |

The nine referee outputs of the main replay end with `ALL PASS` (the two optional ones end with `DONE`). The
three authors' replays pass. I could not run `part4_pell.py` (it needs
`python-flint` and `cypari2`); `part4_pell29.gp` recomputes each of its assertions.

## 1. Claim (i)

### 1.1 What is being proved, and from what

**Refereed input** (part 3 and its review). Let a magic square of nine distinct squares have an outer mark
equal to `±[q]` times the central mark of the same axis, `q` odd. With `d = D/m = u/v` in lowest terms and the
integer forms `U_h = A_{q,h}(u,v)`, `V = B_q(u,v)`, `h = −1, 0, 1`:

    (U_h + √2·V) / (δ_q (1 + √2)) = β_h²  in Z[√2],     δ_q = (−1)^((q−1)/2),     1 ± d squares in Q.

This is a global statement. Reducing it at any odd prime `p` gives a necessary condition, and that is all the
exclusions of part 4 use:

- `2V² − U_h²` is a square modulo `p`, zero allowed, in each column;
- if `p ≡ ±1 mod 8`: `(U_h + tV)/(δ_q(1 + t))` is a square modulo `p`, zero allowed, for both roots `t` of
  `t² = 2`, in each column.

So a prime at which no residue of `d` satisfies these excludes `q` at every height. The statement covers both
signs, both outer rows and both axes, as in part 3.

### 1.2 The discs of `d` at a general prime

This was the point to check: at 7 there are three discs, at larger primes many.

- `1 ± d` are squares of rational numbers. So either `d` is `p`-integral and `1 + d`, `1 − d` are squares
  modulo `p`, zero allowed, or `d` has a pole and `(1+d)/(1−d) ≡ −1` is a square modulo `p`.
- Hence the complete list of residues in `P¹(F_p)`:
  - `d = 0`;
  - `d = 1` and `d = −1`, exactly when 2 is a square (`p ≡ ±1 mod 8`);
  - `d = ∞`, exactly when `−1` is a square (`p ≡ 1 mod 4`);
  - the **generic** residues: `d ≠ 0, ±1` with `1 + d` and `1 − d` nonzero squares.
- The authors enumerate the generic residues through the parametrisation of the conic and, in the cross-check,
  directly. Both give this set. `d` and `−d` give the same three pairs with the outer columns exchanged.

**Boundary discs.** From the values of part 3 (all re-derived there):

| Disc | Pairs `(U_h, V)` up to a square | Test |
|---|---|---|
| `d = 0` | `(1, q)` in the three columns | pair `(1, q)`, sign `δ_q` |
| `d = ±1` | `δ_q(q, 1)` in the vanishing column, `(1, δ_q)` in the other two | pair `(q, 1)`, sign `+1` |
| `d = ∞` | `δ_q(q, 1)` in the middle column, `(1, δ_q)` in the other two | pair `(q, 1)`, sign `+1` |

The pair `(1, δ_q)` always passes: its raw value is 1 and its unit quotient is 1 or `(t − 1)²`. At `d = ∞` with
`p ≡ 5 mod 8` there is no unit test. This is the report's rule, including the case of a prime dividing `q`.

**Check.** For odd `q ≤ 41` (`≤ 21` above 61) and the primes 5 to 101, the set of passing discs from my
pointwise method equals the set from the polynomial test of my part 3 review, which runs over all of `P¹(F_p)`
with exact polynomial values: 424 pairs `(q, p)`, boundary discs included.

### 1.3 A second method for the generic discs

I did not want to re-implement either of the authors' two routes (the division recurrence with translations;
projective pairs `(φ_n, ψ_n²)` with square-class bookkeeping). Here is a third, with its proof.

On `E_d : y² = x(x − d)(x + d)` the generator is `R = (1, √(1−d²))`. On a generic disc `1`, `1 − d`, `1 + d`
are nonzero squares in `F_p`, so `R = 2R′` with `R′ ∈ E_d(F_p)`. For `e = hd` put
`N_e(S) = (x(S) − e)² − (e − e′)(e − e″)`, so that `x(2S) − e = (N_e(S)/2y(S))²`.

**Lemma.** With `c = ψ_q(R′)²/(2y(R′))^(2r)`, `r = (q²−1)/4`:

    A_{q,h}(d) = c² · N_e(qR′)/N_e(R′),        B_q(d) = c² · y(qR′)/y(R′).

*Proof.* (1) `B_q(d)` is the `q`-th division polynomial of `E_d` at `R`, by homogeneity. (2) The composition
rule `ψ_{2q} = (ψ_q∘[2])·ψ_2^{q²} = (ψ_2∘[q])·ψ_q⁴` gives `ψ_q(2R′) = 2y(qR′)ψ_q(R′)⁴/(2y(R′))^{q²}`. (3) Let
`f_h` be the function on `E_d` with `f_h² = (x∘[q] − e)/(x − e)` and value `1/q` at the origin, so that
`A_{q,h}(d)/B_q(d) = f_h(R)`. The functions `S ↦ N_e(qS)y(S)/(N_e(S)y(qS))` and `f_h∘[2]` have the same
square and the same limit `1/q` at the origin, so they are equal; evaluate at `S = R′`. When `qR′ = O` the
same identities, cleared of denominators, give `B_q(d) = 0` and `A_{q,h}(d) = φ_q(R′)²/((2y(R′))^(4r)N_e(R′))`. ∎

So, up to **one** common nonzero square, the three pairs are
`(N_e(qR′)/N_e(R′), y(qR′)/y(R′))`, and `(N_e(R′), 0)` when `qR′ = O`. Two consequences:

- **Periodicity.** The pairs depend on `q` only through `qR′`, and the order of `R′` divides `2r_d`. With
  `δ_q` this gives the period `lcm(4, 2r_d)`: the report's `M_p`, by a different argument. The report's own
  proof is also correct; I checked its scale classes at finite multiples and at poles (`d` for odd `n` and 1
  for even `n` at a pole, the reverse at a finite multiple, so the product of the two scales changes by a
  square when `m` moves by `r_d`).
- **Validation.** On 1,907 triples `(q, p, d)` the pairs equal the exact values `(A_{q,h}(d), B_q(d))` of my
  part 3 polynomials times one common nonzero square, including 91 poles, 97 multiples of order two and 72
  vanishing numerators. The result does not depend on the half `R′` chosen.

### 1.4 The rule at 7 beyond residues

For `q ≡ ±5 mod 28` the only disc is `d ∈ 7Z_7`, and `7 | D_0 = 2q² − 1`.

- `Z = 2 − x_q(d) = D_0/q² + d²·(7-integral)`, because `x_q = (A_0/B)²` with `A_0, B` even and `B(0) = q` a
  unit.
- If `v_7(d) < v_7(D_0)`, then `Z ± d` have leading terms `±d`; both cannot be squares, as `−1` is not a square
  in `Q_7`. So `v_7(d) ≥ v_7(D_0)`, and then `Z ≡ D_0/q²` to relative precision 7. As `Z` is a square, `D_0`
  is a square in `Q_7`.

Correct. It is an exclusion at every height, by valuations, for `q ≡ ±5 mod 28` with `D_0` not a 7-adic
square. Examples: `q = 23, 33, 61`.

**Proportion.** `q ↦ 2q² − 1` maps each disc `q ≡ ±2 mod 7` bijectively onto `7Z_7`, preserving measure. An
element of `7Z_7` is a square with probability `Σ_j 3·7^(−2j) = 1/16`. So the 7-adic survival among odd `q` is
`4/14 + (2/14)/16 = 33/112`. The set is a limit of congruence sets (the undecided part `v_7(D_0) ≥ n` has
measure `7^(1−n)`), so natural densities exist and equal the measures.

**Controls.** Modulo `7^4`, for the 686 indices in the two classes below `4·7^4`: some `d ∈ 7Z/7^4` makes
`Z`, `Z ± d` squares exactly when `D_0` is a square modulo `7^4`. Among the 285,714 indices below `4·10^6`,
17,857 have `D_0` a 7-adic square: `0.0624996`.

### 1.5 The density

**Rules.** `part4_rules.gp` computes `M_p`, `G_p`, `B_p^±` at the 35 odd primes up to 151 with the method of
§1.3. The four rows printed in the report are reproduced. At 3, 5, 7 there is no generic disc:
`B_3 = {1, 2}`, `B_5 = {0, 1, 4}`, `B_7^+ = {1, 5, 6}`, `B_7^− = {1, 2, 6}`; the rule at 7 is the table of
part 3.

**Structure.** Every period is a divisor of `302400 = 2^6·3^3·5^2·7` times 1 or one prime:

| Extra prime | 11 | 13 | 17 | 19 | 29 | `13·29` | `17·41` |
|---|---|---|---|---|---|---|---|
| Rules | 43, 131 | 41, 61, 101, 103 | 53, 67, 73 | 151 | 97, 137 | 109 | 149 |

The rules at 109 and 149 are dropped, as in the report; dropping a rule can only weaken the bound. No period
is divisible by 49, so the 7-adic factor is independent of everything else. Six rules are empty (every `q`
passes the generic alternative): 37, 41, 61, 71, 113, 137.

**Count.** My count conditions on `q mod 302400`, sums each extra prime over its residues with the rules
attached to it, and multiplies the independent factors `1` or `|B_p|/p` of the other primes. It is written
from the rule (1) and not from the authors' code. Results:

    residue rules:      79404845200765574803072 / 5640482801091953277107645 = 0.0140776681714894…
    with the 7-adic rule: 4962802825047848425192 / 512771163735632116100695 = 0.0096783968678989…

Both equal the report's fractions exactly. So the excluded set has density `0.99032160313… > 99.03216%`.

**Checks of my count.** (1) Two small menus enumerated over a whole period (1,021,020 and 211,771,560): equal
to the formula. (2) 400,000 random odd `q` below `2·10^17`: `0.013903` against `0.014078`, standard error
`0.00019`. (3) For every odd `q ≤ 3401` the first prime at which a rule fails equals the first obstructing
prime of the direct test, at all 35 primes.

### 1.6 The range below 3400, and 3401

- **All odd `q` from 3 to 3401** (not a sample): my first obstructing prime below 5000 equals that of the
  authors' ladder sieve for each of the 1,700 indices. No obstruction: `5, 29, 169, 985` (Pell) and `3401`.
- First obstructing prime, number of indices: 3: 567; 5: 453; 7: 389; 17: 57; 19: 20; 31: 61; 43: 32; 67: 35;
  79: 1; 89: 2; 97: 2; 103: 32; 109: 1; 127: 8; 149: 1; 151: 19; 163: 3; 241: 6; 281: 3; 449: 2; 487: 1.
  So "below 5000" can be replaced by "at most 487" (attained at `q = 1441`).
- The rules of §1.5 agree with this direct test at all 35 primes for every one of the 1,700 indices; 22 of them
  pass the 33 rules of the menu, where the density predicts 23.9.
- **3401.** `2·3401² − 1 = 23133601 = 359·64439`, not a square. `part4_3401.gp` searches in the report's
  order (zero disc, reverse boundary, generic `d = 2, 3, …`) for a disc where the three raw values and the
  unit quotients are **nonzero** squares. One exists at each of the 78,497 odd primes up to `10^6`: 29,396 at
  `d = 0`, 7,366 at `d = 1`, 4,834 at infinity, 36,901 generic; `d = 8` at 359 and `d = 120` at 64439. These
  are the report's numbers.
- **Lifting.** Nonzero square residues lift by Hensel. At an inert prime the unit quotient has norm
  `2V² − U²`, a nonzero square, so it is a square in the residue field `F_{p²}`. At `d = 1` take
  `1 − d = t²`; at infinity `d = t^(−2)`. Correct.
- **At 2:** `(1 + 3401π)/(1 + π) − 1 = 3400·π(π − 1)` has `π`-adic valuation exactly 7, and units
  `≡ 1 mod π^5` are squares. **At the real place:** small positive `d`. Correct.

### 1.7 What claim (i) does not say

- It does not say that only the Pell indices survive. 3401 passes at every place tested. No finite set of
  primes can characterise the Pell indices (part 3).
- The density is a density of indices `q`, for one family of profiles. It is not a statement about boards,
  about two-support relations in general, or about the sector (2,3).
- The surviving set has positive density for these 33 primes (`0.97%`). Whether the excluded set has density
  one is open, as the report says.

## 2. Claim (ii): the Pell index 29

### 2.1 The certificates

All recomputed from my own polynomials (`part4_pell29.gp`):

- `A(T)`, `B(T)` have degree 210, `A(0) = 1`, `B(0) = 29`, `2·29² − 1 = 41²`,
  `(1 + 29π)/(1 + π) = (7 − 2π)²`.
- Factor degrees of `A + πB` at `(17, ±6)`: `(7, 203)` and `(1, 12, 22, 75, 100)`. Of `A_1 + πB` at
  `(17, ±6)`, `(41, ±17)`: the four printed lists. The only common subset sums are 0 and the full degree.
  The degree is kept (the leading coefficients have norms 839 and `−1`), and 17, 41 split completely in
  `Q(ζ_8)`. So both polynomials are irreducible over `Q(√2)` and over `Q(ζ_8)`.
- `T = 3` is a simple root at `(17, −6)` and not a square, so `A(d²) + πB(d²)` is irreducible of degree 420.
- The eight radicands at `(17, 6)` have degrees `1, 1, 420, …, 420`, are squarefree and pairwise coprime.
- The twelve masks are as printed: `81, 26, 66, 91, 87, 59, 37` and `125, 61, 84, 24, 77`. Kernels: `{0, 111}`
  for the six rows at primes `1 mod 8`, `{0}` with the row at 31; `{0, 2, 60, 62}` for the shifted branch.
- `2B² − A²` is squarefree of degree 420 modulo 3.

**The identities behind the upper bounds**, by hand. At a zero of `g_{h,+}`: `x_q = 2 − hd`, hence
`g_{j,+}g_{j,−} = 2B² − A_j² = B²(h − j)d/(1 − jd)` for `j ≠ h`.

- Middle branch: the product of the six radicands of mask 111 is `−(B²d)²`. It is a square over `Q(ζ_8)` and
  not over `Q(√2)` (the row at 31, where `−1` is not a square). Ranks 7 and 6.
- Shifted branch: `1 + d = (πB/A_{−1})²` (mask 2), and mask 60 is `2B⁴d²/(1 + d)`. Rank 5 over both fields.
- Base conic: at a zero of `g_{1,+}`, `1 + d` is a square and `1 − d` is not (root `d = 4` at `(41, −17)`): two
  points of degree 840. On the middle branch the characters of `1 − d`, `1 + d` at `d = 8, 33` are independent:
  one point of degree 1680.

These are statements about how certain closed points decompose. As the report says, they give no obstruction.

### 2.2 The negative statement, exactly

**What is proved.** Let `C` be the smooth projective root curve of a profile and `B_* ∈ C(Q)` a rational point
above `d = 0` (it exists exactly when the boundary value is a square: the Pell indices). Let `Y_i → U_i`,
`i = 1, …, n`, be torsors under finite étale group schemes over `Q`, each defined over an open set `U_i` of
`C` **containing `B_*`**. Then:

1. each `Y_i` has a twist with a rational point over `B_*` (twist by the class of its fibre);
2. the fibre product of these twists is étale over `C` at a rational point above `B_*`, so for every place
   `v` its `Q_v`-points map onto an open neighbourhood of `B_*` in `C(Q_v)`;
3. every such neighbourhood contains strict points (nonzero distinct cells; positive at the real place),
   because the root cover is étale above `d = 0` and strictness removes finitely many points.

**Consequence.** For any finite family of such torsors, there are adelic points, strict at every place, that
lift to one twist of each torsor. The same holds for a Mordell–Weil sieve with finitely many primes and finite
quotients: its information is locally constant near `B_*`. So no test of these two kinds can exclude a profile
with a rational boundary point. I agree with every step.

**Scope.**

- It is the standard fact that a rational point survives every descent obstruction, together with local
  constancy of the evaluation maps. The word "abelian" is not needed.
- It is not specific to 29. It applies to every Pell index and to the thirty two-support profiles with a
  direct square boundary.
- It says nothing about covers **ramified at `B_*`**. Example: the square class of `d` (equivalently the
  class of the step) is not locally constant near `d = 0`.
- It says nothing about infinitely many torsors together. The full descent set could still isolate `B_*`.
- It says nothing about Chabauty-type arguments, which are not locally constant conditions. The report says
  this, and §2.3 is such an argument.
- It does not say that strict rational points exist, or that 29 "passes".

### 2.3 The conditional target

`H : Y² = 2B(T)² − A(T)²` has genus 209 and good reduction at 3. A board has `3 | d`, so `T = d² ∈ 9Z_3`, on the
residue disc of `(0, 41)` or `(0, −41)`. If `ω = Σ b_jT^j dT/2Y`, `b_j ∈ Z_3`, `b_0` a unit, kills
`J(H)(Q)`, then its integral from the boundary point is `Σ_n c_{n−1}T^n/n` with `c_0` a unit; for `T ≠ 0` in
`3Z_3` the first term has valuation `v_3(T)` and the others more, since `n − 1 > v_3(n)`. So the only rational
point of the disc is `T = 0`. Correct. Nothing is known about the rank of `J(H)(Q)`; the statement is
conditional and is presented as such.

## 3. Claim (iii): the targets `W_q`

With `𝒬(v) = vᵀGv`, `S_n = nP + Q`, `w_P = exp(ℓ(P) − h_P) = √(g_P/D)`, `F = 2G_{PQ} − R_{PQ}`:

- `W_0 = w_Q` is `exp(ℓ(Q) − h_Q)`.
- `ℓ(P+Q) = ℓ(P) + ℓ(Q) − ½log|X(P) − X(Q)| + R_{PQ}` (the parallelogram law and the definition of `R_{PQ}`),
  so `W_1 = w_Pw_Q e^{−F}/√|X(P) − X(Q)|` is `exp(ℓ(P+Q) − 𝒬(e_P + e_Q))`.
- Subtracting `𝒬(v + e_P) + 𝒬(v − e_P) = 2𝒬(v) + 2h_P` from the parallelogram law at `(S_n, P)` gives the
  recurrence.

So `W_n = exp(ℓ(S_n) − 𝒬(ne_P + e_Q))`, and for a positive semidefinite `G` the kernel equality
`G(qe_P + e_Q) = 0` is `exp ℓ(S_q) = W_q`. The `W_q` are algebraic, finitely many for a fixed frame, and
`W_q = W_q|_{F=0}·e^{−qF}`. Correct.

**Check.** On three pairs of real points with irrational coordinates and arbitrary numbers `h_P, h_Q, F`, the
recurrence agrees with the direct value at `W_1` and at 42 further steps, to `10^{−65}`. The authors' replay on
rational doubles of `E_34` passes.

**Scope.** This restates the kernel equality as the equality of one real Néron value with one of finitely
many algebraic numbers. It decides nothing, and the report says so.

## 4. The summary, the statements I sign, their inputs

The two summary paragraphs are accurate. They name the two open cases (3401 and 29) and do not suggest that
either is excluded or possible.

**Statements I sign.**

> **A (density).** Let `𝒮` be the set of odd `q ≥ 1` such that some magic square of nine distinct integer
> squares has an outer mark equal to `±[q]` times the central mark of the same axis. Then the upper natural
> density of `𝒮` among odd integers is at most
> `4962802825047848425192/512771163735632116100695 < 0.967840%`. Equivalently, this relation is excluded at
> every height for a set of odd `q` of natural density greater than `99.03216%`.
>
> **B (range).** For every odd `q` with `3 ≤ q ≤ 3399`, other than `5, 29, 169, 985`, the relation is excluded
> at every height; each such `q` has an obstructing odd prime at most 487.
>
> **C (3401).** For `q = 3401` the three-column descent has strict local points over `R`, over `Q_2`, and over
> `Q_p` for every odd prime `p ≤ 10^6`. Larger primes are open.
>
> **D (finite tests at a rational boundary).** If the root curve of a profile has a rational boundary point
> that is a limit of strict local points at every place (every Pell index), then no finite family of torsors
> under finite étale group schemes that are unramified at that point, and no Mordell–Weil sieve with finitely
> many primes and finite quotients, excludes strict local points.
>
> **E (conditional).** If a regular differential on `H : Y² = 2B_{29}(T)² − A_{29}(T)²` with 3-integral
> coefficients and unit constant coefficient kills `J(H)(Q)`, then the profile `(0,29,1)` does not occur.

**Inputs.**

1. The unit statement of part 3 for `(0,q,1)` (refereed), reduced at an odd prime.
2. For A: the rules at 33 odd primes up to 151 (exact computation; the authors' two implementations and mine
   agree) and the valuation argument at 7; an exact count by the Chinese remainder theorem (two independent
   counts agree).
3. For B and C: exact residue computations (B: two implementations agree on all 1,700 indices; C: reproduced
   in full).
4. For D: twisting of torsors, the inverse function theorem over local fields.
5. For E: Coleman's bound in its elementary form on a residue disc of good reduction.

No unrefereed input, and nothing from the earlier attacks.

## 5. Findings

### (a) Clear defects

None.

### (b) Fixable gaps

1. **State the scope of the negative statement where it is summarised.** In §3 it is correctly limited to
   torsors "étale there". The summary ("lifts through a twist of every finite collection of abelian torsors
   étale there") is right but easy to misread, and one-line versions such as "its rational boundary survives
   every finite collection of abelian descent tests" keep only the trivial half: a rational point survives
   everything. Say: strict local points near the rational boundary survive any finite family of torsors
   unramified at that point; covers ramified at the boundary, the full descent set and Chabauty are not
   covered; the statement holds for every profile with a rational boundary.
2. **Status of the input.** §1 calls the three-column descent "the written proof under review in PART3". It is
   now refereed; say so, since every exclusion here rests on it.
3. **§1, the rule (1).** The list of discs is complete, but the text never says why: add the sentence that
   `1 ± d` squares in `Q` leave exactly `d = 0`, `d = ±1` (2 a square), `d = ∞` (`−1` a square) and the
   residues with `1 ± d` nonzero squares, and that `d ↦ −d` exchanges the outer columns.

### (c) Weak concerns

1. **What the 99% consists of.** The primes 3 and 5 act through rational residues alone, with no unit test:
   they exclude `3 | q` (already excluded by the refereed test at 3) and `q ≡ ±2 mod 5`. After 3, 5 and 7
   (part 3 with the 7-adic rule), `11.79%` of the odd `q` remain; the other thirty primes bring this to
   `0.97%`. Among the `q` prime to 3 and not `±2 mod 5`, the excluded proportion is `97.58%`. The number is
   right; a reader should not take all of it as the work of the unit descent.
2. **"A prime obstruction below 5000"** is true and weak: the largest first obstruction is 487.
3. **"Exact computation with two implementations"** (§1): both are by the same author. With mine there are
   three, by two methods that share nothing.
4. **The dropped primes 109 and 149** are dropped for the convenience of the count. The bound is valid; it is
   not the best one from the primes up to 151.
5. **§3, masks.** The bit order of the radicands is given in one sentence and in the code. A small table would
   make the kernels `{0, 111}` and `{0, 2, 60, 62}` checkable by eye.
6. **§2, "strict local points on the three-column descent"** should say once that this means: `d` with
   `1 ± d` nonzero squares, the three `2B² − A_h²` nonzero squares, and the three unit quotients squares in
   `Q(√2) ⊗ Q_p`.

### (d) Optional

1. **The halving formula** of §1.3 gives the three pairs in closed form,
   `(N_e(qR′)/N_e(R′), y(qR′)/y(R′))`, and the periodicity in one line. It could replace the scale
   bookkeeping of §1.
2. **Statement D for all finite étale torsors.** The proof does not use commutativity.
3. **Including 109 and 149** needs a joint sum over two extra primes (13 and 29, respectively 17 and a chain
   through 41). It would lower the bound slightly.
4. **3401 is not isolated.** I extended my sieve to the odd `q` below 10,000 (`part4_first_9999.out`,
   `part4_next.out`). Besides the Pell index 5741, seven non-Pell indices have no residue obstruction below
   5000: `3401, 3449, 6161, 6799, 8399, 9281, 9889`; the authors' sieve, run with `--norm 9999`, gives the same
   list. Of these, by my computation alone:
   - `9281` is obstructed at the prime 37123;
   - `3449, 6799, 9889` lie in the classes `±5 mod 28` with `v_7(2q² − 1) = 1`, so they are excluded at every
     height by the 7-adic rule of §1.4, although no residue obstructs them at any odd prime up to 200,000;
   - `6161` and `8399`, like `3401`, have no obstruction at the odd primes up to 200,000 and pass the 7-adic
     rule (classes `1` and `−1` modulo 28).

   So the open list below 10,000 is `3401, 6161, 8399` (and the Pell indices), and the valuation rule at 7 does
   work that residues do not. A similar valuation argument at other primes dividing `2q² − 1` may be worth a
   look.

## 6. What I did not check

- Local solubility of 3401 at primes above `10^6`, which the report leaves open.
- `part4_pell.py` itself was not run (missing libraries); its assertions were recomputed by other code.
- §2 "Open, all primes": the Hasse–Weil bound and the genus formula are quoted from another report. I only
  checked that the genus is that of an étale `(Z/2)³` cover of the root curve.
- §3: the remark on the Hasse–Weil bound for strict integral points at almost all places, and the remark on
  restriction of scalars for torsors over `Q(√2)`, were read, not written out.
- §3, last sentence: the genus-five calculation at `q = 5` belongs to another report and is not under review.
- The rank of `J(H)(Q)` at genus 209: nothing is claimed and nothing was computed.
- The wording repairs to `PART2.md`: I read the three changed passages and found them consistent with the
  part 2 reviews (`log 54 < log 65`; `0.651370`, `0.225748`). I did not referee part 2 again.
- The refereed inputs (the normal form of a board, part 3) were not refereed again.

## 7. Reproduction

From the repository root, with Python 3 and PARI/GP 2.17 (`gp`):

```sh
scratch="$(mktemp -d)"
R=reviews/squares-sector23
nice -n 19 gp -fq $R/part4_validate.gp < /dev/null > "$scratch/validate.out"                  # 4 s
PART4_RULES="$scratch/rules.txt" nice -n 19 gp -fq $R/part4_rules.gp < /dev/null > "$scratch/rules.out"   # 5 s
PART4_SIEVE="$scratch/sieve.txt" nice -n 19 gp -fq $R/part4_first.gp < /dev/null > "$scratch/first.out"   # 20 s
nice -n 19 python3 -B $R/part4_compare.py "$scratch/sieve.txt" > "$scratch/compare.out"       # 2 s
nice -n 19 python3 -B $R/part4_density.py "$scratch/rules.txt" "$scratch/sieve.txt" > "$scratch/density.out"  # 2 min
nice -n 19 gp -fq $R/part4_local7.gp < /dev/null > "$scratch/local7.out"                      # 15 s
PART4_LIMIT=1000000 nice -n 19 gp -fq $R/part4_3401.gp < /dev/null > "$scratch/3401.out"      # 3 min (default 10000: 2 s)
nice -n 19 gp -fq $R/part4_pell29.gp < /dev/null > "$scratch/pell29.out"                      # 1 s
nice -n 19 gp -fq $R/part4_wrecurrence.gp < /dev/null > "$scratch/wrecurrence.out"            # 1 s
tail -n 1 "$scratch"/*.out
( cd squares/sector23 && nice -n 19 python3 -B part4_periods.py && nice -n 19 python3 -B part4_extend.py \
  && nice -n 19 gp -q part4_kernel.gp < /dev/null ) > "$scratch/author.out"                   # authors, 100 s
# optional, section 5 (d4):
PART4_QMAX=9999 PART4_SIEVE="$scratch/sieve9999.txt" nice -n 19 gp -fq $R/part4_first.gp < /dev/null > "$scratch/first9999.out"  # 25 s
nice -n 19 gp -fq $R/part4_next.gp < /dev/null > "$scratch/next.out"                          # 4 min
```

Each of the nine referee outputs of the first block ends with `ALL PASS`. Measured peak memory: 16 MB for each
referee process, 196 MB for the authors' `part4_periods.py`.

## Statements safe to put in the README

Paste-ready row:

| Stage | Statement | Level | `s0` | Where |
|---|---|---|---|---|
| II | Magic squares of squares, the family `(0,q,±1)` at all primes (an outer mark equal to `±q` times the central mark of its axis; either outer row, either axis). (i) **The three-column unit descent excludes this relation at every height for a set of odd `q` of natural density greater than 99.03216% among odd integers**: the surviving density is at most `4962802825047848425192/512771163735632116100695`, from explicit residue rules at 33 odd primes up to 151 and a valuation argument at 7. Context: the primes 3, 5 and 7 alone leave 11.79% (3 and 5 by rational residues alone). **Every odd `q` from 3 to 3399 other than the Pell indices `5, 29, 169, 985` is excluded, each by an odd prime at most 487.** The next index, `q = 3401`, has strict local points on the descent over the reals, at 2 and at every odd prime up to `10^6`; larger primes are open, so "only the Pell indices survive" is not established. (ii) The Pell index 29 is open. Explicit facts: the unit factors are irreducible of degrees 210 and 420 over `Q(√2)` and `Q(ζ_8)`, with the stated splitting over the base conic and character ranks 7/6 and 5/5. A limit of method: at a rational boundary point, strict local points survive any finite family of finite étale torsors unramified at that point and any Mordell–Weil sieve with finitely many primes and finite quotients (this holds for every Pell index; it says nothing about covers ramified at the boundary, the full descent set, or Chabauty). Conditionally: a 3-integral regular differential with unit constant coefficient killing the Mordell–Weil group of the genus-209 quotient would exclude 29. (iii) For a fixed frame off the relation curves, the signed kernel equality is the equality of one real Néron value with one of finitely many explicit algebraic numbers; this decides nothing | (i) written proofs, **refereed**; exact computations **reproduced by an independent implementation of a different method** (the density fractions exactly; all 1,700 first obstructing primes; all 78,497 witnesses for 3401 with the same counts). (ii) certificates reproduced; the limit statement and the conditional criterion are written proofs, **refereed**. (iii) written proof, **refereed** | index 2: refereed (not used: the proofs are descents) | [`squares/sector23/PART4.md`](squares/sector23/PART4.md), [`review`](reviews/squares-sector23/REVIEW-PART4.md) |

Safe statements, with levels:

1. **Statement A.** *Written proof, refereed; exact computation with three implementations of the rules and
   two of the count.*
2. **Statement B.** *Exact computation, two implementations agreeing index by index; each exclusion is a proof
   at every height, given part 3.*
3. **Statement C.** *Exact computation, reproduced in full; written argument at 2 and at the real place.*
   It is a statement of local solubility at the places listed, nothing more.
4. **Statement D.** *Written proof, refereed.* A limit of two kinds of test, for every profile with a rational
   boundary.
5. **Statement E.** *Written proof, refereed; conditional.* No such differential is known.
6. **The 7-adic rule:** for `q ≡ ±5 mod 28` a board needs `2q² − 1` to be a square in `Q_7`; among odd `q` the
   proportion `33/112` passes at 7. *Written proof, refereed.*
7. **The targets `W_q`** of §4 are a correct reformulation. *Written proof, refereed.*

What must not be said on its strength:

- Not "only the Pell indices survive", and not "3401 is possible" or "3401 is locally soluble everywhere":
  it passes at the places tested.
- Not "3401 is the only exception": below 10,000 the indices 6161 and 8399 pass the same residue tests up to
  200,000 (§5 (d4), one implementation).
- Not "99% of the relations (or profiles, or boards) are excluded": it is a density of the index `q` in one
  family of profiles, and 88% of the odd `q` are already removed at the primes 3, 5 and 7.
- Not "29 cannot be excluded by descent" or "29 passes all descent obstructions": only finitely many torsors
  unramified at the boundary point, and finite sieves, are ruled out as tools.
- Not that the factorisations at 29 obstruct or decide anything.
- Not that 29 is excluded: statement E is conditional on a differential nobody has.
- Not that (iii) excludes a frame or shows that a numerical kernel is geometric.
- Nothing about two-support relations in general, the sector (2,3), or the existence of a magic square of
  squares.
