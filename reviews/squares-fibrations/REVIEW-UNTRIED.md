# Review: diagonals, the opposite axis, and a basis (`squares/fibrations/UNTRIED.md`)

Adversarial referee from a different model family. Under review:
[`squares/fibrations/UNTRIED.md`](../../squares/fibrations/UNTRIED.md) with
[`untried_lattice.py`](../../squares/fibrations/untried_lattice.py) and
[`untried_diagonals.py`](../../squares/fibrations/untried_diagonals.py), as committed in 507990e (unchanged at
HEAD).

## Verdict

**No significant issue.**

- **The primitive-diagonal lemma and the Gaussian linkage are correct.** The lemma covers two-support relations and
  either axis. The primes 2 and 3 never arise. The case of a relation that holds only modulo torsion is covered
  too, since the marks are doubles.
- **The parametrisation is classical; the primitivity is new to my knowledge.** Writing the centre root and the
  lines through it via two Gaussian factors, including the very example `e = 65`, is classical (MathPages; see
  Literature). That source explicitly leaves open the case where the two representations do not come from one
  factorisation. The new ingredient is that a **deficient axis forces both diagonals to be primitive**. This closes
  that gap for deficient boards and gives `e = uv` with coprime norms and no prime-power centre. `UNTRIED.md` does
  not cite the classical source; its companion `GAUSSIAN.md` does.
- **The §3 denominator identity is confirmed at every place I could test.** The formal-group expansion re-derives.
  My own p-adic synthetic test builds exact local solutions of both relations with the progression. It confirms the
  local content of `B(H) = 2·7^ε ∏ √g'_j`:
  - at 5, 11, 13 and 17, `2v_p(B(H))` equals the content of the predicted column, with every other column trivial,
    in all 69 cases;
  - at 7 for `(2,3,5)` the extra factor 7 appears exactly as stated, in both sub-cases.

  The prime 2 and the bad odd primes were checked by argument only.
- **The height identity and `K_S > (7/12)log e + (7/6)K_D` are correct given the identity.**
- **§2 is correct.** The cusp cubic re-derives. All four relative phases are locally realisable, and the
  half-relation condition is exactly "equal masks on the two odd rows".
- **The negative statements reproduce, and are worded as statements about these tests and models:**
  - the sieve through 251, with 257 and 295 charts removed per orientation and all four orientations surviving;
  - the 13-adic hub;
  - the overlap charts at 7321 and 521041, checked by my own code;
  - the §4 size model's heights and identity, checked exactly.

**Two small repairs** (Fixable gaps): an ambiguous sentence in §3, and the missing classical citation.

## Per-claim table

| Claim | Verdict | How checked |
|---|---|---|
| 1. `gcd(m, S ± D) = 1` on a primitive board with a deficient axis | correct | re-derived; scope below |
| 2. primes of `e` split; `e = uv`, coprime norms `> 1`; the formula for `{D, S}`; no prime-power centre; the example | correct; parametrisation classical, primitivity new | re-derived; formula on 200 random pairs; example recomputed; literature |
| 3. `B(H) = 2·7^ε ∏ √g'_j`; the height identity; `K_S > (7/12)L + (7/6)K_D` | correct where tested; 2 and bad primes by argument | expansion re-derived; p-adic synthetic test (`untried_local.gp`); algebra exact |
| 4. `D₁² \| 81S³ − 378S²m + 1201Sm² − 840m³`; four phases locally realisable | correct | elimination symbolic; phase and half-relation bookkeeping re-derived |
| 5. diagonal tests exclude neither profile through 251; witnesses at 13, 7321, 521041; feasible size model | reproduced; correctly scoped | author replays; independent witness check; exact size-model arithmetic |

## 1. Primitive diagonals

**Re-derived.** The setting is a primitive board (`gcd(m, D, S) = 1`) and an exact axial relation `Σ c_iP_i = O`
with even coefficient sum. The even sum is the refereed parity theorem, proved in Lean. Suppose `p | m` and
`p | S + εD`.

- **`p ≥ 5`.** The centre root is prime to 6 (refereed), so `p` is neither 2 nor 3. The report's appeal to
  `24 | D, S` is not needed for this.
- **`p ∤ D`, `p ∤ S`.** `p | D` together with `p | S + εD` gives `p | S`, which contradicts primitivity.
- **Reduction.** The abscissae `m + iS` reduce to `iS ≡ −iεD`, that is to `{D, 0, −D}`: the three distinct
  non-identity points of `E_D[2]`. Good reduction holds at `p ∤ 2D`. The marks are integral with ordinates `≡ 0`.
- **Contradiction.** A primitive vector with even sum has exactly two odd entries. So the relation reduces to the
  sum of two distinct non-identity two-torsion points, which is the third one, not `O`.

**Scope.**

- **Two-support relations** (`(0, q, 1)` with `q` odd) are covered: the zero coefficient is even.
- **Either axis** is covered: the argument is symmetric in `D` and `S`.
- **Relations modulo torsion** are covered, a point the report does not state. The marks are doubles, and
  `E_D(Q)_tors = E_D[2]` meets `2E_D(Q)` only in `O`. So a relation holding modulo torsion is exact.

## 2. Gaussian linkage, and what is classical

**Re-derived.**

- For each diagonal, `X² + Y² = e²` with `gcd(X, Y) = 1`, by part 1. So every odd prime of `e` is `1 (mod 4)`,
  which is simpler than the report's inert-prime argument.
- A primitive representation is `ε·α²`, with each split prime wholly on one side.
- The two diagonal representations cannot be equal or conjugate, because the steps `D + S ≠ |S − D|`. Hence
  `α₁ = AB`, `α₂ = AB̄` with coprime norms `u, v > 1`.
- The steps are `|Im (AB)⁴| = |P + Q|` and `|Im (AB̄)⁴| = |Q − P|`, with `P = Re A⁴ Im B⁴` and
  `Q = Im A⁴ Re B⁴`. This gives the displayed `{D, S}` (checked on 200 random pairs).
- The example `A = 2+i`, `B = 3+2i` recomputes:
  - `e = 65`;
  - steps `840, 2856`;
  - diagonal steps `3696, 2016`;
  - squarefree classes `210, 714, 231, 14`;
  - endpoint roots `23, 89, 47, 79`.

**Literature.**

- **Classical.** MathPages, "Magic Square of Squares" (kmath417), writes `e = (X² + Y²)(A² + B²)`. It obtains the
  four lines through the centre from the Brahmagupta products of the two representations of `e`. Its example
  `(X, Y, A, B) = (1, 2, 2, 3)` is the report's `e = 65` square, with the same diagonal steps 2016 and 3696.
- **The gap.** The same page notes that "those partitions won't all necessarily come from the same factorization of
  `e`, so those cases aren't covered".
- **Other sources.** The Gaussian factorisation of the centre also appears in "Some Thoughts on the 3 × 3 Magic
  Square of Squares" (Rose-Hulman Undergrad. Math. J.). The Gaussian-progression correspondence appears in
  arXiv 2310.12164. Buell and Pierrat–Thiriet–Zimmermann are cited in `GAUSSIAN.md`.
- **New.** I found no prior statement that a deficient axis makes both diagonals primitive. That is exactly what
  makes the two representations come from one coprime factorisation, and it yields "no prime-power centre" for
  deficient boards. For general boards MathPages only argues heuristically about centres with few representations.

## 3. The denominator identity, the height identity and the inequality

**Formal expansion.**

- For `y² = x³ − D²x` the formal group law has no terms of degree 2 to 4, so `[n](z) = nz + O(z⁵)`.
- With `dx/ω = 2y` and `d²x/ω² = 2(3x² − D²)`:
  `x(G + [n]H) = X + 2nYz + n²(3X² − D²)z² + O(z³)`.
- The progression weights give `−14Yz + (3X² − D²)z²` for `(2,3,5)` and `2Yz + 13(3X² − D²)z²` for `(2,5,3)`, as
  stated.

**The prime 2 and the bad odd primes, by argument.**

- **At 2.** The marks reduce to one smooth cusp point, so `[3]H` is formal, hence `H` is formal. With `Y` odd,
  `k = 1`.
- **At a bad odd prime `p | D` (`p ≠ 7` for `(2,3,5)`).** `p | S` forces `X, Y` to be units. The linear term then
  has valuation `k < 2k`, so `p ∤ B(H)`. For `(2,5,3)` this holds at every bad odd prime.
- I re-derived both and found no gap. Neither is numerically tested.

**p-adic synthetic test** ([`untried_local.gp`](untried_local.gp)).

- **Construction.** Over `Q_p` with `D = 1`:
  - take `G = T + R(r)` near a two-torsion point `T = (e, 0)` and a formal point `H(z)`;
  - solve the signed progression for `z` by p-adic Newton, so that the relation
    `2P₋ + 3P₀ − 5P₊ = O` (respectively `2P₋ − 5P₀ + 3P₊ = O`) holds exactly;
  - read off `m = x(P₀)`, `S = x(P₊) − x(P₀)`, and the local column contents `v(gcd(m + jD, S))`.
- **Results.**

| place | cases | outcome (as the report predicts) |
|---|---|---|
| `p = 5, 11, 13, 17`, both profiles, `T` in all three positions, depths 1–3 | 69 | `2v(B(H))` = content of the column `j = −e`; other columns 0; `v(S) = 2v(B(H))` |
| `p = 7`, `(2,3,5)`, `G` at depth `k − 1` | 6 | `v(B(H)) = k`, column content `2k − 2` (the extra 7) |
| `p = 7`, `(2,3,5)`, `G` far from two-torsion | 1 | `v(B(H)) = 1`, no column content |
| `p = 7`, `(2,5,3)` | 3 | an ordinary good prime |

- **Two by-products.**
  - At 13 for `(2,5,3)` the balance `2Yz ≈ 13Qz²` puts `G` one level deeper than `H`, consistent with the report's
    "`v_p(Y) ≥ k`".
  - At 7 for `(2,3,5)`, `v(S) = 2k − 1`; the column content is `2k − 2`, as stated.
- **Excluded.** One 13-adic case at depth 4 exceeded my Newton step's working precision and was left out. It is not
  a failure of the claim.
- **Limit.** This tests the local valuation statements on genuine local solutions. Cells are not required to be
  squares, and the proof does not use that.

**Height identity.** For any quadratic form, `2ĥ(G − 3H) + 3ĥ(G + 2H) − 5ĥ(G) = 30ĥ(H)`.

**The inequality.**

- From `h_i < L + ½log 2` and `h_five ≥ K_D`: `ĥ(H) < L/6 + (log 2)/12 − K_D/6`.
- The remaining terms are non-negative: `ε log 7`, `½log⁺|x(H)/D|`, and `ξ(H)`, because `H` is a double and the
  refereed comparison `ĥ ≥ ½h` applies.
- Hence `K_S > ½log S + (7/6)K_D − L/6 + (11/12)log 2`. The refereed step floor `S > e^{3/2}` then gives
  `(7/12)L + (7/6)K_D`.

## 4. Section 2

**Cubic divisibility.**

- Elimination of the signed reciprocals gives exactly `T(81T³ − 378T² + 1201T − 840)` (symbolic).
- Combined with the refereed cusp equation (cusp parameter `±1/√M_i (mod p^{2v_p(D)})`, additive on the smooth
  cusp), it gives `D₁² | 81S³ − 378S²m + 1201Sm² − 840m³` at the unshared odd atoms. The report argues correctly
  that the `M_i` are units there.
- This is a consequence of the profile equation, as the report itself says.

**Phases.**

- Even row masks `a` (on the even row) and `b₀`, `b₊` (on the odd rows) change the half relation by
  `2t(a) + 3t(b₀) + 5t(b₊) = t(b₀) + t(b₊)`, which vanishes iff `b₀ = b₊`.
- The column sign changes are then `a + b + b = a`, which runs through all four even masks, that is all four
  relative phases.
- The compatibility of these flips with the two unit tests by `p (mod 8)` re-derives.
- The report correctly limits this to one place at a time.

## 5. The negative statements

- **Diagonal sieve.** The author's replay gives 257 (`(2,3,5)`) and 295 (`(2,5,3)`) charts removed per
  orientation through 251, with all four orientations surviving at every tested prime.
- **13-adic hub.** The Gaussian quotients are 4 and 10, both squares. The real-quadratic test is inert at 13.
- **Overlap charts** ([`untried_witnesses.py`](untried_witnesses.py), own code).
  - The charts are `(571, 1, 572)` at 7321 and `49·(23842, 1, 23841)` at 521041.
  - Every cell is a square or zero; each chart has one zero corner.
  - Both pass both diagonal unit tests for all 32 local sign choices. At `p ≡ 1 (mod 8)` the tests are
    sign-invariant, as the report says.
- **The removed chart at 17** recomputes: the cells are squares, and `P = (1, 14)` has order 5 on `E₃`. The unit test
  fails for both embeddings of `√2` and all sign changes.
- **Size model.**
  - The form `(61/172 − 71/3440)x² + (71/860)(y + x/2)²` gives `ĥ(G) = 61/172`,
    `ĥ(G − 3H) = ĥ(G + 2H) = 17/20` and `ĥ(H) = 71/860`.
  - The identity holds exactly at leading order: `149/4300 + 1 − 209/215 + 1/50 = 71/860`.
  - The phase inversion giving `K_S = 209/215` and the lattice bounds were checked through the author's replay
    only.
- **Wording.** Each statement is worded about the tests or the model:
  - "No all-height exclusion follows";
  - "a local witness at that place";
  - "the diagonal tests do not restore the common-factor exclusion";
  - "the model has no integral prime assignments or global orientations".

## Fixable gaps

1. **Ambiguous sentence (§3).** "It is the same locus on `E_D²`" can be read as saying the two triangle equations
   coincide. They do not: the middle point sits at offsets `{5H, 2H}` from the outer points in one and `{3H, 2H}`
   in the other, and no integral change of `(G, H)`, even over `Z[i]`, matches them. What is meant (and true) is
   that each displayed equation is its own profile curve written in the new basis.
2. **Missing classical citation (§1).** The Gaussian parametrisation of the centre and the lines through it
   should cite the classical source (MathPages kmath417; also the Rose-Hulman note). §1 should say that the new
   point is the primitivity of both diagonals under a deficient axis, which removes the "different factorisations"
   case left open there.

## Weak concerns

- **No global test case.** The denominator identity is now confirmed by argument and by a local synthetic test at
  good primes and at 7. There is no global (rational) test, because no board exists. The prime 2 and the bad odd
  primes rest on the argument alone.

## What I did not check

- The axis–diagonal pairing atoms and the "first mixed digit" paragraph (§1), beyond reading.
- The phase-inversion step of the §4 certificate (`K_S = 209/215` and the lattice bounds), beyond the author's
  replay.
- The coefficient-content lemma for `g_i` at 2, 3, 5 used in §2, beyond reading.

## Reproduction

From the repository root:

```sh
nice -n 19 python3 -B squares/fibrations/untried_lattice.py
nice -n 19 python3 -B squares/fibrations/untried_diagonals.py --max-prime 251     # about 2 min
nice -n 19 gp -q reviews/squares-fibrations/untried_local.gp                       # p-adic test, < 1 s
nice -n 19 python3 -I reviews/squares-fibrations/untried_witnesses.py             # overlap charts
nice -n 19 python3 -I reviews/squares-fibrations/untried_gaussian_spot.py         # spot checks (sympy)
```

Outputs:

- [`author_replay_untried_gaussian.out`](author_replay_untried_gaussian.out)
- [`untried_local.out`](untried_local.out)
- [`untried_witnesses.out`](untried_witnesses.out)
- [`untried_gaussian_spot.out`](untried_gaussian_spot.out)

## Statements safe to put in the README

Paste-ready row:

| II | Magic squares of squares: diagonals, the opposite axis, and a basis for the first full-support profiles. (i) A primitive board with any deficient axis (two-support relations included) has two primitive diagonal progressions, `gcd(m, S ± D) = 1`. Hence every prime of the centre root `e` is `1 mod 4`, `e = uv` with coprime Gaussian norms `u, v > 1` (no prime-power centre), and `{D, S} = {|Re(A⁴) Im(B⁴)|, |Im(A⁴) Re(B⁴)|}`; the two-Gaussian parametrisation is classical (MathPages), the primitivity forced by the deficient axis is new. (ii) For `(2,3,5)` and `(2,5,3)` the short difference generator `H` has root denominator `B(H) = 2·7^ε ∏ √g'_j` and an exact height identity, giving `K_S > (7/12) log e + (7/6) K_D`. (iii) The diagonal unit tests remove residue charts through 251 (257 and 295 per sign orientation) while all four relative signs of both profiles survive, the overlap charts at 7321 and 521041 pass them, and the two-axis size model with the new identity has an explicit feasible point. No all-height exclusion follows; both profiles remain open | **Refereed** (adversarial review by an agent of another model family: no significant issue; (i) re-derived, its scope checked; (ii) the expansion and the height algebra re-derived and the local denominator statements confirmed on exact p-adic solutions at 5, 7, 11, 13, 17, the prime 2 and bad primes by argument; (iii) replays reproduced and the witnesses checked independently). Two wording repairs: a §3 sentence and the classical citation | index 2: refereed | [`squares/fibrations/UNTRIED.md`](squares/fibrations/UNTRIED.md), [`reviews/squares-fibrations/REVIEW-UNTRIED.md`](reviews/squares-fibrations/REVIEW-UNTRIED.md) |

Safe statements, with levels:

1. **On a primitive board with a deficient axis (two-support relations included, either axis), `gcd(m, S ± D) = 1`.**
   *Written proof, independently refereed.*
2. **Such a board has centre root `e = uv` with coprime Gaussian norms `u, v > 1` (so no prime-power centre), and
   `{D, S} = {|Re A⁴ Im B⁴|, |Im A⁴ Re B⁴|}`.** *Written proof, independently refereed.* The parametrisation is
   classical; the primitivity input is new as far as I found.
3. **For `(2,3,5)` and `(2,5,3)`: `B(H) = 2·7^ε ∏ √g'_j`, the exact height identity, and
   `K_S > (7/12) log e + (7/6) K_D`.** *Written proof, independently refereed; local content confirmed numerically
   on exact p-adic solutions; the prime 2 and bad primes by argument.*
4. **At an unshared odd atom of `F_D`, `D₁² | 81S³ − 378S²m + 1201Sm² − 840m³` (`(2,3,5)`); all four relative
   phases are realisable at a single place.** *Written proof, refereed.*
5. **The diagonal unit tests through 251 remove 257 / 295 charts per orientation and exclude neither profile. The
   witnesses at 13, 7321 and 521041 survive them.** *Exact computation, replayed and independently checked.*
6. **Open:** both triangle profiles at all heights.
