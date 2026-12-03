# Referee report: `squares/sector23/PART5.md` (common primes and the missing square in the two norm-five triangles)

Under review: [`squares/sector23/PART5.md`](../../squares/sector23/PART5.md) with `part5_factors.py`,
`part5_zeros.py`, `part5_menu.py`, `part5_twists.py`, `part5_chords.py`, at commit `ef434ce`. I refereed it
adversarially and re-derived each statement before reading its justification. My scripts use PARI's group law
over `F_p` and `Q_p` and the polynomials of my part 3 review; they share no code with the authors. The authors'
five replays need `python-flint` and `cypari2`, which I do not have; I did not run them.

**State of the checks.** Every computation named here had finished before this report was written. Nothing is
left running.

**Part 3, follow-up.** The three exposition gaps of my part 3 review are applied in the current `PART3.md`:
the summary names the outer and the central mark; §1 now derives the oddness of the coefficients from the
formal depth at 2 and replaces the torsion variant by torsion-freeness of that subgroup; §2 cites the
coprimality of `φ_n`, `ψ_n²` with the degree argument and says that 2 is the only bad prime. Confirmed.

## Verdict

**No significant issues. Claims 1, 2 and 4 hold as stated. Claim 3 is a theorem about the proposed family of
covers, and the report words it correctly; the one-line version "is not a covering" is slightly stronger than
what can be proved.**

1. **Common primes.** Correct. From my own polynomials: the table of §1 is reproduced in every column, each
   admissible prime occurs to exponent one, and I built a `p`-adic board with nine distinct nonzero square
   cells and valuation exactly one in both odd slots on each of the 16 admissible residue points. The
   statement is consistent with the full-support review: column `O` before the cell condition is exactly its
   eight primes.
2. **Witnesses.** Both verified with my own elliptic arithmetic, including smoothness and an explicit lift to a
   strict `p`-adic board at which all nine values are nonsquare units. The twelve valuation-one certificates
   are verified as well, each with an explicit `p`-adic point.
3. **The conclusion.** What is proved: the covers are ramified, and strict local points lie on none of them.
   So coverage of rational boards does not follow from the gcd bound and cannot be shown place by place. It is
   not proved that a rational board escapes the covers (none is known), and nothing is said about other
   descents. §3 below gives the exact statement.
4. **Chord condition.** Correct. It holds on every board, so it excludes nothing; in combination with the two
   conditions of the depth report it gives no restriction (§4).

## Per-claim table

| # | Claim | Verdict | Level | How checked |
|---|---|---|---|---|
| 1 | §1: `gcd(U_h, V_h)` is squarefree and supported on the primes of columns `O` and `h` | Correct | Written proof, refereed; exact computation reproduced | by hand; `part5_common.gp` |
| 2 | §1: the table (7321, 1310999; 517249, 521041; and its mirror for `(2,5,3)`) | Reproduced exactly | Exact computation | resultants, common roots, cell characters |
| 3 | §1: the primes 2, 3, 5 and the primes of `D` | Correct | Written proof, refereed | by hand; values at 5 computed |
| 4 | §1: sharpness, each entry on a local arc | Correct | Written proof, refereed; verified | 16 explicit `p`-adic boards |
| 5 | Consistency with the full-support review (eight primes) | Consistent | – | column `O` unfiltered equals the eight primes |
| 6 | §2: twelve strict local points with `v_p(F_k) = 1` outside every list | Correct | Verified | `part5_witness.gp` 2 |
| 7 | §2: the two simultaneous witnesses (122201 and 339841) | Correct | Verified, with smoothness and `p`-adic lifts | `part5_witness.gp` 1 |
| 8 | §2: "bounding the gcd does not give the covering"; scope | Correct as worded in the report | Written proof, refereed | §3 below |
| 9 | §3: twist lists: 256 multipliers; 8,192 / 32,768 classes; 16, 64, 64, 64 soluble conics | Reproduced | Exact computation | Hilbert symbols, `part5_witness.gp` 3 |
| 10 | §3: the 18 functions are independent modulo squares; private simple zeros at primes `≤ 109` | Correct | Written proof, refereed; my own search | `part5_zeros.gp` (largest primes 101 and 109) |
| 11 | §3: genus at least 1713 for each cover; no fixed finite set of primes | Correct given the quoted genus 853 | Read | arithmetic checked |
| 12 | §4: `λ² = Σx_i`; `L² = Σu_i²`; `L ± u_i` are sums of two squares | Correct | Written proof, refereed | by hand; 24 exact chords with the norms factored (19 on the diagonal, 5 on `E_34`) |
| 13 | §4: `v_2(b) = 1`, `L ≡ 3 mod 4` on both triangles | Correct | Written proof, refereed | by hand; 24 exact chords |
| 14 | §4: the rational control (`b`, `L` at `D = 24`) | Reproduced exactly | Exact computation | `part5_chord.gp` 1 |
| 15 | Summary; "neither triangle is excluded" | Accurate | – | – |

## 0. What was done

| Script | Content | Output |
|---|---|---|
| [`part5_common.gp`](part5_common.gp) | resultants and admissible primes for the four targets and three positions of the even mark; exponent one; the comparison with the eight primes; a `p`-adic board on each admissible residue point; the prime 5 | [`part5_common.out`](part5_common.out) |
| [`part5_witness.gp`](part5_witness.gp) | the two witnesses and the twelve certificates over `F_p` and `Q_p`; the twist lists | [`part5_witness.out`](part5_witness.out) |
| [`part5_zeros.gp`](part5_zeros.gp) | my own search for a private transversal zero of each of the 18 functions | [`part5_zeros.out`](part5_zeros.out) |
| [`part5_chord.gp`](part5_chord.gp) | the chord condition on exact rational chords; its 2-adic form; the two primes of the depth report | [`part5_chord.out`](part5_chord.out) |

All four end with `ALL PASS`. They use [`part3_lib.gp`](part3_lib.gp) for the polynomials `ψ_n`, `A_{n,h}`
(group law on abscissae, polynomial square roots).

## 1. Claim 1: the common primes

### 1.1 The argument

`U_h = A_{a,h}(u)ψ_b(v)`, `V_h = A_{b,h}(v)ψ_a(u)`, evaluated homogeneously at `u = M_0/D`, `v = M_+/D`.

- **Only two patterns.** Inside one odd evaluation the pair `(A_{n,h}, ψ_n)` has no common zero at an odd prime
  (part 3: the resultants are powers of two). So a prime `p ∤ 30D` dividing both `U_h` and `V_h` divides both
  denominators, or both numerators of the same column. Mixed patterns do not occur, and `p^k | gcd` puts
  `p^k` in both members of the pattern.
- **The even mark.** In the first pattern `[a]P_0` and `[b]P_+` are at depth `≥ k` from `O`; in the second, at
  depth `≥ k` from the same `T_h` (here `u ≢ h`, because `A_{a,h}(h) = ±aψ_a(h)` is a unit for `p ∤ a`). As
  `2T_h = O`, the relation puts `[2]P_-` at depth `≥ k`. Doubling is an automorphism of the formal group at odd
  `p`, and `P_-` is finite modulo `p` since `p ∤ D`. So `P_-` is within depth `k` of a finite `T_H`, and
  `w ≡ H mod p^{2k}`.
- **Bézout.** Then `f_a(u) ≡ f_b(2u − H) ≡ 0 mod p^k` for `f = ψ` or `A_{·,h}`: a common root of two fixed
  polynomials. The nonzero cells `D(X + j)`, `X ∈ {H, u, 2u − H}`, are squares, so the nonzero `X + j` have one
  quadratic character.
- **Primes of `30D`.** For `p | D`, `p > 5`: at least two `M_i` are units, so one odd slot is at infinity with
  values `(1, n)`, both units; the other slot is primitive. At 2 and 3 both slots are at infinity and the cross
  products are `b`, `a` up to units. At 5 the three-index forms are units at all six points of `P¹(F_5)` and the
  five-index pair has no common zero (18 values computed). All correct.

### 1.2 The computation

For each target (`O`, `h = 0, 1, −1`) and each `H ∈ {−1, 0, 1}` I computed `Res_x(f_a(x), f_b(2x − H))`, its
primes above 5, the common roots modulo each, and the cell characters.

| Profile | Column | Primes above 5 in the three resultants | With one cell character |
|---|---|---|---|
| `(2,3,5)` | `O` | 13, 59, 349, 1021, 7321, 9349, 190979, 1310999 | **7321, 1310999** |
| | `0` | 11, 239, 1021, 3433, 107339, 278689, 1471321 | none |
| | `±1` | 37, 151, 479, 1789, 10799, 517249, 521041, 1211761, 11045953, 1008349804440001 | **517249, 521041** |
| `(2,5,3)` | `O` | 37, 151, 479, 1021, 1789, 3433, 107339, 521041 | **521041** |
| | `0` | 13, 59, 1021, 10799, 190979, 517249, 1211761 | **517249** |
| | `±1` | 11, 239, 349, 7321, 9349, 278689, 1310999, 1471321, 11045953, 1008349804440001 | **7321, 1310999** |

This is the table of the report. At each of the 16 admissible residue points `(target, H, p, u)`:

- the root of `f_a` is simple, and its lift to `Z_p` gives `v_p(f_b(2u − H)) = 1`. So `p²` never divides the
  gcd: **exponent one**;
- I built a `p`-adic board: `P_- = T_H + C` with `C` of depth one, then `u` from the relation by a secant
  iteration at precision `p^14`. The result has nine distinct nonzero square cells and valuation exactly one in
  both odd slots. So **each entry occurs on a local arc**, in the numerator columns as well as in column `O`.

### 1.3 Consistency with the full-support review

The two statements agree, and the report refines the earlier one.

- That review bounded the common primes of the two odd **denominators** at good primes by the prime factors of
  three resultants: eight primes per profile. My column `O`, before the cell condition, is exactly those eight
  primes for both profiles.
- Imposing nine square cells removes six of the eight for `(2,3,5)` and seven for `(2,5,3)`. The survivors
  include the two witnesses of that review (7321 and 521041) and one more prime, 1310999.
- That review left "the analogous numerator–denominator pairs" uncomputed. Mixed pairs cannot occur (§1.1).
  The pairs that matter are two numerators of one column; they give the primes 517249 and 521041 (resp.
  517249; 7321 and 1310999), some outside the original eight, as the report says.

## 2. Claim 2: the witnesses

### 2.1 The two simultaneous witnesses

| | `(2,3,5)` | `(2,5,3)` |
|---|---|---|
| `p`, `(u, v)`, twist `D` | 122201, (23764, 63094), 3 | 339841, (7777, 92000), 1 |
| `p ≡ 1 mod 8`; every prime of the eight and of the table is a square modulo `p` | yes (10 primes) | yes (11 primes) |
| nine cells `D(X_i + j)` nonzero squares, distinct | yes | yes |
| `2P_- + s·aP_0 + t·bP_+ = O` on `E_D(F_p)` | for `(s,t) = (−1,−1)` only | for `(1,1)` only |
| gradient of the relation in `(u, v)` | (22169, 17675), nonzero | (211042, 226291), nonzero |
| the nine values `A − 2B`, `B − 2A`, `A + B` in the three columns | nine nonzero nonsquares | nine nonzero nonsquares |
| `A`, `B` from the group law and from the polynomial forms | equal, units | equal, units |

- **Smoothness.** Exactly one sign pair satisfies the relation, so the chord curve has one branch through the
  point, and its local equation (the formal parameter of the signed sum) has a nonzero differential,
  `(2/y_- + s·a/2y_0, −1/y_- + t·b/2y_+)`. The point is a smooth point of the relation curve; the nine cell
  roots are étale over it.
- **Lift.** I kept `u` and solved the relation for `v` in `Q_p` (precision `p^12`, relation to depth 9). At the
  `p`-adic point the nine cells are nonzero squares in `Q_p` and distinct, and the nine values are nonsquare
  units. This is a strict `p`-adic board of the triangle.
- **Every twist.** A rational multiplier `±2^ε∏q` over the listed primes is a square unit at `p`, so
  `tZ² = F` has no point above. For a class `δ` in `Z[√2]` or `Z[i]` supported above those primes, `p` splits
  and the norm of `δ` is a square at `p`, while the norm of the linear factor is `F` times a square: no point
  above either. Correct.

### 2.2 The twelve certificates

For the twelve triples `(p, u, v)` of the first table of §2 (`h = −1, 0`; three conics; both profiles):

- `p` is prime and outside the eight primes and the table of §1;
- the relation holds on a twist, the nine cells are nonzero squares and distinct, `A` and `B` are units;
- `F_k ≡ 0` and the pair (relation, `F_k`) is transversal;
- I built a `p`-adic point of the relation curve in the disc with strict cells and `v_p(F_k) = 1` exactly.

So the candidate norm has odd valuation at strict local points, at primes outside every list.

### 2.3 The twist lists

Recomputed with Hilbert symbols over the 1,024 conics per profile and field: 16 soluble real and 64 soluble
Gaussian conics for `(2,3,5)`, 64 and 64 for `(2,5,3)`, with the split primes as printed. The numbers of square
classes are `8192`, `32768` (real) and `32768`, `32768` (Gaussian).

## 3. Claim 3: what the conclusion says

Let `X` be a root component of the triangle, `F` one of the nine functions `F_{k,h}` (or one of its two linear
factors over `Q(√2)`, `Q(i)`), and `𝒯` the classes supported on the listed primes, 2 and the units.

**Proved.**

1. `F` has a zero of order one on `X`. So `Z² = tF` is a **ramified** double cover of `X`, and so is the cover
   by a linear factor. The descent theorem that attaches a finite set of twists to a cover needs an unramified
   cover; it does not apply. (My search finds, for each of the 18 functions of §3 and each profile, a point of
   the chord curve over a prime field where that function has a transversal zero and the other 17, the cells,
   the multiplied abscissae minus `0, ±1`, the slope and the denominators are units: primes up to 101, resp.
   109. The lift to characteristic zero and to the root components is as the report says.)
2. Strict points of `X(Q_p)` exist with `v_p(F) = 1`, at primes outside every list (§2.2).
3. One strict smooth point of `X(Q_p)` per triangle lies on none of the covers `Z² = tF_{k,h}`, for all nine
   `(k, h)` and all `t ∈ 𝒯` at once (§2.1).

**Consequence.** "Every board lies on one of these covers" does not follow from the gcd bound of §1, and no
argument valid for all strict local points, or for the function field, can prove it. An exclusion along these
lines needs a global reason why the primes dividing only one norm factor occur to even order.

**Not proved, and not claimed by the report.**

- That some rational board lies on none of the covers. No board is known, so this cannot be shown; a global
  argument could still place every rational board on a cover that omits these local points. The report says
  this in "Scope of the obstruction".
- Anything about other descents: other functions, other covers, other fields.

**Wording.** The report's own sentences are accurate ("witnesses against the coverage argument, not
obstructions to the original curves"). The summary line used elsewhere, "the descent with the resultant primes
added to the twist set is not a covering", should read: "is not a covering of the strict local points, and is
not known to cover the rational boards". See (b1).

## 4. Claim 4: the chord condition

### 4.1 Re-derivation

Physical coordinates; `W_i = [n_i]P_i` collinear on `y = λx + ν`, `x_i = x(W_i)`.

- **Vieta.** The cubic `x³ − D²x − (λx + ν)²` has roots `x_i`, so `λ² = Σx_i`, and its value at `hD` gives
  `(λhD + ν)² = Π(x_i − hD)`.
- **Integers.** The `W_i` are nontorsion doubles, so `x_i` and `x_i ± D` are rational squares. With `b` the lcm
  of the denominators of the `√x_i` and shifts `h_i` summing to zero (all zero, or a permutation of
  `−1, 0, 1`): `u_i = b√(x_i − h_iD)` are positive integers and `L² = Σu_i²`, `L = b|λ|`.
- **No inert prime divides the three `u_i`.** Three cases, each checked:
  - `p | b`: a slot of maximal denominator has a unit `u_i`;
  - `p ∤ bD`: for a slot with `h_i = 0`, `x_i ≡ 0` would make `D` and `−D` squares;
  - `p | D`, `p ∤ b`: two marks have unit abscissa, their multiples are finite smooth points of the cusp, so
    two `u_i` are units.
- **Norms.** `(L − u_i)(L + u_i) = u_j² + u_k²` has even valuation at every inert prime, and an inert prime
  dividing both factors would divide all three `u_i`. So each `L ± u_i` is a positive sum of two squares.
- **Modulo 4.** `x([2]P_-) = (M_-² + D²)²/4y_-²` has `v_2 = −2`; the odd multiples have unit abscissae because
  odd multiplication keeps the formal depth at 2. So `v_2(b) = 1`, the odd-slot `u_i` are `2 mod 4`, `L` is
  odd, and the odd positive sum of two squares `L + u_i` is `1 mod 4`: `L ≡ 3 mod 4`.

All correct.

### 4.2 Tests

- **The report's control.** `D = 24`, `P = (25, 35)`, multiples `2, 3, −5`: `b = 204793056203082720475172070`,
  `L = 4086668951888522643716161699`, as printed.
- **24 exact chords** on the diagonal `S = 0`: six base points (`D = 24, 120, 240, 336, 840, 840`) and the
  index triples `(2,1,−3)`, `(2,3,−5)`, `(2,−5,3)`, `(2,5,−7)`. In all 24, `L` is an integer, `L² = Σu_i²` for
  the seven shift patterns, `v_2(b) = 1` and `L ≡ 3 mod 4`. In the 19 chords whose numbers I could factor
  (up to 62 digits), all 42 values `L ± u_i` are sums of two squares.
- **Five chords of independent doubles on `E_34`.** The norm property holds; `L mod 4` takes both values 1 and
  3, as it should, since `34` is not divisible by 8 and the 2-adic hypotheses fail.

### 4.3 Does it restrict the two profiles together with the depth conditions?

**No.** Three reasons.

1. **It is a consequence of the relation.** Every board with the relation satisfies it. It can reject a
   candidate triple of abscissae; it cannot contradict another necessary condition unless that condition
   already contradicts the relation.
2. **It has no content at an inert prime.** Given `L² = Σu_i²` and the gcd statement, even valuations of
   `L ± u_i` are automatic. At the two primes of the depth report:
   - `(2,3,5)`, `43 | D`, `S/m ≡ 3`: the multiples reduce to finite smooth points of the cusp with abscissae
     `M_i/n_i² ≡ (21, 24, 38)·m`; `43 ∤ b`; the three sums `x_j + x_k ≡ (19, 16, 2)·m` are units. So 43 divides
     none of the six numbers. The cubic congruence for `S/m` is the cusp relation itself and adds nothing here.
   - `(2,5,3)`, `11 | S`, `D/m ≡ ±3`: the three marks reduce to one point of order **3** on `E_D(F_11)` (it is
     a double, and `2E_D(F_11)` has order 3). So `[3]P_+ ≡ O`, `11 | b`, `u_+` is a unit and `11 | u_-, u_0`:
     `L² − u_+²` has even valuation by itself, and the other four numbers are units.
3. **Its only global content is the residue of `L` modulo 4**, which the primes 43 and 11 do not see. Unwound
   at 2 (my derivation: `2λ ≡ y_- mod 4`), it reads

       sign(λ) · χ_4(b/2) · χ_4(y_-) = −1,

   with `y_-` the ordinate of `P_-` in the orientation of the relation and `χ_4` the character modulo 4. This
   holds in all 24 exact chords. It ties the real sign of the slope to the residues of the denominators. Those
   contain the row contents, which can carry primes `3 mod 4` in the outer rows, so I see no restriction in it.

## 5. Findings

### (a) Clear defects

None.

### (b) Fixable gaps

1. **The one-line conclusion.** "The descent with the resultant primes added to the twist set is not a
   covering" (README row, and the same idea in the commit message) should be: "the proposed covers are
   ramified and omit strict local points, so coverage of the rational boards is unproved and cannot be shown
   place by place". The report's §2 already says this; only the short form overstates.

### (c) Weak concerns

1. **"A different necessary condition" (summary, §4).** True, but the chord statements hold on every board and
   have no local content (§4.3). "A consequence of the relation, with one global residue (`L ≡ 3 mod 4`)" would
   set the right expectation.
2. **"At most four explicit primes in each column."** The count mixes column `O` with column `h`: the gcd in
   column `h` divides the product of both. The table is clear; the sentence could say "at most four primes
   (two columns of the table)".
3. **Replay.** The five scripts need `python-flint` and `cypari2`. A reader with plain Python and PARI cannot
   run them; the checks here use PARI only.
4. **§3, genus.** "`1705 + r/2 ≥ 1713`" rests on the genus 853 of a root component and on the irreducibility of
   the residual plane curve, both quoted from the curve report. Say so next to the number.

### (d) Optional

1. **The 2-adic form of the residue** (§4.3, item 3) may be worth recording next to `L ≡ 3 mod 4`.
2. **Order at 11.** The depth report says the common reduction at 11 has order 3 or 6. It is 3: the marks are
   doubles. Hence `11 | b` on every `(2,5,3)` board.
3. **A duality in the table.** The primes of column `O` of one profile are the primes of the outer columns of
   the other, and 517249 occurs in the outer columns of `(2,3,5)` and the middle column of `(2,5,3)`. A
   one-line explanation (translation by the 2-torsion point exchanges denominators and shifted numerators)
   would make the table less mysterious.

## 6. What I did not check

- The authors' five scripts were not run (missing libraries). Every number I quote was recomputed with my own
  code.
- The genus 853 and the irreducibility of the residual plane component are quoted from the curve report and
  its review.
- §3, "no fixed finite set of primes controls these local square classes" (Chebotarev): read.
- The direct chord search of `part5_chords.py` at 409: not reproduced.
- The lift of the 18 private zeros to characteristic zero and to every root component: by the report's
  argument; my search certifies the transversal zeros modulo `p`.
- No rational board is known, so there is none to test on; all tests are local or on degenerate rational chords.

## 7. Reproduction

From the repository root, with PARI/GP 2.17 (`gp`):

```sh
scratch="$(mktemp -d)"
R=reviews/squares-sector23
nice -n 19 gp -fq $R/part5_common.gp  < /dev/null > "$scratch/common.out"    # 1 s
nice -n 19 gp -fq $R/part5_witness.gp < /dev/null > "$scratch/witness.out"   # 1 s
nice -n 19 gp -fq $R/part5_zeros.gp   < /dev/null > "$scratch/zeros.out"     # 2 s
nice -n 19 gp -fq $R/part5_chord.gp   < /dev/null > "$scratch/chord.out"     # 30 s
tail -n 1 "$scratch"/*.out
```

Each output ends with `ALL PASS`. Measured peak memory: 15 MB.

## Statements safe to put in the README

Paste-ready row:

| Stage | Statement | Level | `s0` | Where |
|---|---|---|---|---|
| II | Magic squares of squares, common primes and the missing square in the two norm-five triangles `(2,3,5)` and `(2,5,3)`. (i) On every primitive board the two odd saturated cross products of a column have a squarefree common divisor. It is supported on `7321, 1310999` (resp. `521041`) from common zeros of the two denominators: these are the survivors of the eight resultant primes of the full-support review once all nine cells are imposed; and on `517249, 521041` in the outer columns (resp. `517249` in the middle column and `7321, 1310999` in the outer ones) from common zeros of the shifted numerators. Each listed prime occurs on a `p`-adic arc of boards with nine distinct non-zero square cells. (ii) Bounding this divisor does not give a descent. The candidate norms `A − 2B`, `B − 2A`, `A + B` each have a simple zero on the relation curve, so the covers `Z² = t·F` are ramified; twelve strict local points have `v_p(F) = 1` at primes outside every list; and one smooth strict `p`-adic board per triangle (`p = 122201`, resp. `339841`) lies on none of the covers, for all three columns, all three norms and every twist supported on the listed primes, 2 and the units, also over `Q(√2)` and `Q(i)`. So coverage of the rational boards by these covers is unproved and cannot be shown place by place; an exclusion would need a global argument for the primes dividing only one norm factor. This concerns this family of covers only. (iii) A consequence of the relation: with `b` clearing the denominators of the square roots of the multiplied abscissae and `λ` the chord slope, `L = b·|λ|` satisfies `L² = Σu_i²`, the six numbers `L ± u_i` are sums of two squares, and `L ≡ 3 (mod 4)`. It holds on every board and excludes nothing, also together with the conditions of the depth report at 43 and 11. Neither triangle is excluded | Written proofs, **refereed** (no significant issue): the table recomputed from independent polynomials with a `p`-adic board on each of the 16 admissible residue points; both witnesses and the twelve certificates verified by independent elliptic arithmetic over `F_p` and `Q_p`, with smoothness and explicit lifts; private zeros of the 18 functions found by an independent search; the chord condition re-derived and tested on 24 exact rational chords | index 2: refereed (not used) | [`squares/sector23/PART5.md`](squares/sector23/PART5.md), [`review`](reviews/squares-sector23/REVIEW-PART5.md) |

Safe statements, with levels:

1. **The gcd.** For `(2,3,5)` and `(2,5,3)`, on every primitive board, `gcd(U_h, V_h)` is squarefree and
   divides the product of the primes of columns `O` and `h` of the table. *Written proof, refereed; table
   recomputed.*
2. **Sharpness.** Each prime of the table divides both members of its pair, to the first power, on a `p`-adic
   board with nine distinct nonzero square cells. *Verified by explicit construction (16 boards).*
3. **Consistency.** Column `O` is the subset of the eight resultant primes of the full-support review that
   admit nine square cells: two of eight for `(2,3,5)`, one of eight for `(2,5,3)`. *Recomputed.*
4. **The covers.** The nine candidate norms have simple zeros on the relation curve; strict local points have
   `v_p(F) = 1` outside every list; one strict smooth local point per triangle (at 122201, resp. 339841) lies
   on no cover of the proposed family. Hence coverage of the rational boards by this family is unproved and is
   not provable place by place. *Written proof, refereed; all certificates verified.*
5. **The chord.** `λ² = Σx_i`; `L² = Σu_i²`; the six `L ± u_i` are sums of two squares; `L ≡ 3 (mod 4)`.
   *Written proof, refereed; tested on exact chords.* It holds on every board.

What must not be said on its strength:

- Not "the descent is not a covering" without qualification: no rational board is known that escapes the
  covers. Say that the covers are ramified and omit strict local points.
- Not "no descent can exclude the triangles": the statement is about this family of covers only.
- Not that the chord condition restricts or nearly excludes the triangles: it is implied by the relation.
- Not that the common primes can occur together, or on a rational board: sharpness is prime by prime and
  local.
- Not that either triangle is excluded, or shown possible.
