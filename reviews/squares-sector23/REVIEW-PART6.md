# Referee report: `squares/sector23/PART6.md` (two-support profiles beyond the square boundary)

Under review: [`squares/sector23/PART6.md`](../../squares/sector23/PART6.md) with `part6_endpoint.py`,
`part6_small.py`, `part6_local.py`, `part6_branch.py`, `part6_reciprocity.py`, at commit `fa860d3`. This is a
bounded closing pass. I read the whole report, re-derived §1 and §2 before reading their proofs, and
recomputed what the four claims rest on with my own code. §6 below lists exactly what I did not replay.

**State of the checks.** Every computation named here had finished before this report was written. Nothing is
left running.

**Parts 3, 4, 5, follow-up.** My corrections are applied. `PART4.md` now carries the refereed status, "at most
487", the sentence that lists the discs, the definition of a strict local point and the scope of the negative
statement (finite torsors unramified at the boundary point; ramified covers not covered). `PART5.md` carries
the refereed status and the narrowed heading "Strict local points omitted by the resultant-supported covers".
Confirmed.

## Verdict

**No significant issues. Claims 1 and 2 are correct as stated; claims 3 and 4 are worded accurately. One
sentence of "State at the pause" can now be updated: its first step on resumption has been carried out.**

1. **The endpoint theorem.** Correct. The key step, the valuation identity
   `v(H) = v(T − π) + v(γ)`, holds: I re-derived it, found a second argument for it (§1.2), and checked it on
   1,872 cases with my own code. The proof ends on the same rank-zero curve `Y² = X(X² − 10X + 125)` as the
   refereed family. The committed scripts do reproduce the author's checks (480 comparisons, in 0.3 s).
2. **The two 7-adic exclusions.** Both verified: `(0,319,289)` modulo `7³` and `(0,449,359)` modulo `7²`.
3. **The six remaining pairs and `q = 3401, 6161, 8399`.** Worded as open, with the right ranges. The author's
   search script reproduces its statement for the six pairs through 50,000.
4. **"State at the pause".** Accurate. The step it records for resumption gives an empty list, by the author's
   script and by my own implementation: `6161` and `8399` have strict witnesses at every odd prime through
   200,000.

## 1. Claim 1: the endpoint theorem

### 1.1 Statement and proof, checked

`N = (a² + b²)/2`, `5 | N`, `π = 1 + 2i`, `T = d²`, `H = U² + V²` in the middle column, so that
`H/(B_aB_b)² = (R_a(x) + R_b(x))/x` and a board needs `H = 2W²`.

- **The order-five point.** `x(2P) = −x(P)` is `5t² − 2t + 1 = 0` for `t = x²`, that is `T = 1/t = 1 ± 2i`.
  So the points above `T = π` lie in the kernel of `2 − i`, of order five, and `[2]P_5 = [i]P_5`.
- **Why `T − π` divides `H`.** `5 | N` is `b ≡ 2σa mod 5`. Then `[b]P_5 = [σia]P_5`, and `x∘[i] = −x` gives
  `R_a + R_b = 0` at `P_5`.
- **The identity (2).** For `P = P_5 + δ` with `δ` in the formal group at a Gaussian prime `𝔭 ∤ 10`:
  `[b]P − [σia]P = [γ]δ`, `γ = b − σia`. The abscissa is étale at the common reduction (order five, not
  2-torsion), the two denominators are units, and the formal logarithm is an isometry at depth `≥ 1` over an
  unramified field and sends `[γ]` to multiplication by `γ`. Hence
  `v_𝔭(H) = v_𝔭(T − π) + v_𝔭(γ)` whenever the first term is `≥ 1`. Correct. The embedding of `i` that defines
  `π` is the one by which `[i]` acts on the invariant differential, so the same `𝔭` appears in both terms.
- **Parity.** `γγ̄ = 2N` with coprime conjugates away from 2, so `v_𝔭(γ) ∈ {0, v_p(N)}`. On a board `v_𝔭(H)` is
  even. So `v_𝔭(T − π)` is even unless `v_p(N)` is odd and `T ≡ π`. In that case the central cell vanishes
  modulo `p`, its neighbours are `±d` times a square, and the base needs `1 ± d` squares: this is condition (1).
  Every odd prime of `N` is `1 mod 4`, so "`d` and `−d` squares" is "`d` a square", as written.
- **The primes 5 and 2.** At 5 the base leaves `d ≡ 0, ∞`, with valuations `(1,0)` or `(0,0)` at `π, π̄`. At 2,
  `u² − πv² ≡ −π mod 8`. I enumerated the classes `i^ε π^j w²` modulo 8: only `(ε, j) = (0, 1)` fits.
- **The end.** The norm of `(d² − π)/π` gives `z² = (d⁴ − 2d² + 5)/5`, and
  `(5d², 25dz)` lies on `Y² = X(X² − 10X + 125)` (identity checked). PARI gives rank 0 and torsion of order two
  for this curve, independently of the refereed descent. So `d = 0`. This is the same curve and the same last
  step as in the refereed family.

Two remarks on the hypotheses. The dyadic test `a, b ≡ ±1 mod 8` is not used by the proof; it only says the
profile is not already excluded. Condition (1) is asked at both roots `π, π̄`, which is slightly more than the
proof needs and is harmless.

### 1.2 A second argument for (2)

The roots of `H` near `π` at `𝔭` are the `T(P_5 + τ)` with `τ` in the part of `E[γ]` inside the formal group,
a cyclic group of order `p^e`, `e = v_𝔭(γ)`. A nonzero `τ` of order `p^j` has depth `1/(p^{j−1}(p−1)) < 1`. A
`T` with `v_𝔭(T − π) ≥ 1` is therefore closer to `π` than to the other roots, and
`v_𝔭(H) = v_𝔭(T − π) + Σ_{τ≠0} depth(τ) = v_𝔭(T − π) + e`. This is the same formula, and it explains the
remark "it includes primes where the other torsion roots coalesce".

### 1.3 Computations

- **Mine, exact polynomials** (`part6_check.gp` A): 14 pairs with `a ≤ 9`, `b ≤ 27`, `5 | N`; every split prime
  from 13 to 97; both embeddings; `v(T − π) = 1, 2, 3`: 1,680 cases, with `v(γ) = 0` and `1`. All agree.
- **Mine, ladder on abscissae modulo `p^9`** (B): `p = 13, 17, 29, 37`, `a = 1, 3`, both orientations,
  `v(γ) = 0, 1, 2`, `v(T − π) = 1, 2`: 192 cases. All agree.
- **The author's.** `part6_endpoint.py` runs with plain Python and prints 480 comparisons at the primes
  `13, 17, 29, 37, 53, 73, 89, 97`, and the three "safe prime" lines. So the committed script reproduces the
  reported check.
- Condition (1) at 13, 17, 409: no admissible residue (the quartic has two roots at 13 and at 17, none at
  409). `(143² + 1)/2 = 409·5²`, `(47² + 1)/2 = 5·13·17`.

### 1.4 What is new, and the Pell exponents

- **Against the refereed family `a² + b² = 2·5^{2k}`.** Same skeleton and same ending. The new step is the
  exact identity (2), in place of a unit cofactor outside `2c`. It needs no screening at the other primes of
  `c`, so it gives every `N = c²` with `5 | c`, and nonsquare `N` under condition (1).
- **`(1,0,q)`.** With `q + c√2 = (1 + √2)^n`, `n` odd: `5 | c` exactly when `3 | n`. Checked for odd
  `n ≤ 61`; the first cases are `q = 7, 1393, 275807`. "Every third odd Pell exponent" is right.

## 2. Claim 2: the two 7-adic exclusions

**The rule (3), re-derived.** At 7 the base leaves `d ≡ 0, ±1`.

- Zero disc: `Z = D_0/(ab)² + O(d²)`. If `0 < v_7(d) < v_7(D_0)` the cells `Z ± d` have opposite leading
  units; otherwise `Z` has the class of `D_0`. So `D_0` must be a square in `Q_7`.
- Reverse discs: with `z = (1 − d)/d`, I recomputed `R_n(1 + z) = 1 + n²z + ½n²(n² − 1)z² + …` and
  `Y = D_1 − a⁴z + …` when `7 | D_1`. As `z` is a square and `−1` is not, `v_7(D_1)` must be even.

**The two pairs** (`part6_check.gp` D, with the polynomial test of my part 3 review and a ladder modulo `7^k`):

| Pair | Residue discs passing at 7 | Constant | Check |
|---|---|---|---|
| `(289, 319)` | only `d ≡ 0` | `D_0 = 7²·31·79`, and `31·79 ≡ 6`, a nonsquare | no `d ∈ 7Z/343` makes `Z − d, Z, Z + d` squares modulo 343 (0 of 49); on the reverse discs `Y ≡ 6` (36 values) |
| `(359, 449)` | only `d ≡ ±1` | `D_1 = 7·71·113`, valuation one | on the reverse discs `v_7(Y) = 1` (36 values, `1 − d = 7²s²` and `7⁴s²`); on the zero disc `Z ≡ 3`, a nonsquare |

Both exclusions hold, at every height, with signs and reflections. The author's `part6_small.py` reproduces
"all charts empty" modulo 343 and 49, its 316 cases of the rule and its 2,530 comparisons at 5.

## 3. Claim 3: the six pairs and the three indices

- **Six pairs.** The report says: strict witnesses at every odd prime through 50,000, and "all six still need
  an all-place certificate or an obstructing place". That is the right wording: nothing is claimed at 2, at the
  real place or beyond 50,000. I re-ran `part6_local.py --limit 50000` (28 s): the list of primes without a
  nonvanishing witness is empty for the six pairs and is `[7]` for the two excluded ones.
- **3401.** "Strict points over the reals, at 2 and at every odd prime through one million": this is what my
  part 4 review reproduced.
- **6161 and 8399.** "The published search through 200,000 allowed zero residues; its output alone does not
  certify strict lifts." Accurate: my `part4_next.gp` allowed zero. The arguments of §4 at the real place and
  at 2 are correct: for `8399` the sign of `B_q` between its first two real zeros is `−1 = δ_q`, and at 2 the
  unit quotient differs from `1`, resp. `(√2 − 1)²`, by a multiple of `8√2`.
- **The other indices below 10,000** (`3449, 6799, 9889` at `7²`; `9281` at 37123) are quoted correctly.

**The step recorded for resumption, done.** `part6_local.py --flagships --limit 200000` prints an empty list
for both indices (24 s). My own implementation (`part6_strict.gp`, the pointwise method of my part 4 review)
finds a strict witness at each of the 17,983 odd primes up to 200,000 for `6161` and for `8399`, and also at
the prime factors of `2q² − 1` and `q² − 2` above that range (737047; 141086401 and 209327). So both indices
now have strict local points at every odd prime through 200,000, at 2 and at the real place. They remain open
above 200,000.

## 4. Claim 4: "State at the pause"

- **Proved.** The two bullets match §1 and §2. They can now read "refereed".
- **Computed.** Accurate. The sentence on 6161 and 8399 can be replaced by the result above.
- **Open.** Accurate: sufficiency of a direct square boundary; no proof of necessity; no non-Pell index with
  strict certificates at every place; 29 and the Pell tail open. "The Pell index 5 is globally excluded" rests
  on another report and its own reviews; I did not check it here.
- **First step on resumption.** Done (see §3). The next finite step would be the interval up to the cutoff of
  §5, which is about `1.97·10^19` for 3401 and is out of reach by search.

## 5. Findings

**(a) Clear defects.** None.

**(b) Fixable gaps.** None.

**(c) Weak concerns.**

1. The theorem lists the dyadic test among its hypotheses, but the proof does not use it. Say so, or drop it
   from the statement.
2. "The other six have strict points on the first descent at every odd prime through 50,000" (summary): add
   "nothing is claimed at 2, at the real place or above 50,000", as §2 does.
3. §1, "Exact check": "two evaluations" are by one author; with mine there are three, by different routes.

**(d) Optional.** The root-counting argument of §1.2 is a two-line proof of (2) that avoids the divided
differences.

## 6. What I did not replay

- `part6_branch.py` and `part6_reciprocity.py` need `python-flint` and `cypari2`; not run. So for §5 (the
  finite decision bound) I read the proof and checked only its arithmetic: the genus `192J − 63`, and that
  `p > (384J)²`, resp. `(48J)²`, gives the Hasse–Weil inequality. For §6 (reciprocity) I checked only the
  factorisations of `2q² − 1` and `q² − 2` for the three indices; the masks and Hilbert symbols were not
  recomputed.
- §3 (classification of rational boundary lifts; the local endpoint test at 5) and the density and
  torsion-specialisation paragraphs of §4: read once, not re-derived. The author's script reproduces its
  numbers for them (2,530 comparisons; the densities `75/512`, `847/6656`, `4675/36864`; the obstructions at
  43, 61, 43 and 449 for the other placements).
- §1, the remark on infinitely many examples with `N = 409c²`: read, not checked.
- The six pairs through 50,000: I re-ran the author's script; I did not write an independent search for them.
  At 7 the two excluded pairs were checked independently.
- The refereed inputs (the forms of part 3, the 2-isogeny descent on the last curve, the census of the eight
  pairs) were not refereed again. PARI confirms rank 0 for the curve.

## 7. Reproduction

From the repository root, with Python 3 and PARI/GP 2.17 (`gp`):

```sh
scratch="$(mktemp -d)"
R=reviews/squares-sector23
nice -n 19 gp -fq $R/part6_check.gp  < /dev/null > "$scratch/check.out"     # 7 min
nice -n 19 gp -fq $R/part6_strict.gp < /dev/null > "$scratch/strict.out"    # 1 min
( cd squares/sector23 && nice -n 19 python3 -B part6_endpoint.py && nice -n 19 python3 -B part6_small.py \
  && nice -n 19 python3 -B part6_local.py --limit 50000 \
  && nice -n 19 python3 -B part6_local.py --flagships --limit 200000 ) > "$scratch/author.out"   # 1 min
tail -n 1 "$scratch/check.out" "$scratch/strict.out"
```

Both referee outputs end with `ALL PASS`: [`part6_check.out`](part6_check.out),
[`part6_strict.out`](part6_strict.out). The author's four outputs are in [`part6_author.out`](part6_author.out).

## Statements safe to put in the README

Paste-ready row:

| Stage | Statement | Level | `s0` | Where |
|---|---|---|---|---|
| II | Magic squares of squares, two-support profiles beyond the square boundary. (i) **Every endpoint profile `(a,0,b)` (coprime odd `a, b`) with `(a² + b²)/2 = c²` and `5 ∣ c` is excluded at every height.** More generally, with `N = (a² + b²)/2` and `5 ∣ N`, no board carries `(a,0,b)` provided that at each prime `p ≠ 5` of odd valuation in `N` no residue `d` has `(d² − 1)² + 4 = 0` with `d`, `1 + d`, `1 − d` all squares. Key step: an exact valuation identity `v(H) = v(d² − π) + v(b − σia)` at the order-five CM point (`π = 1 + 2i`), from the formal logarithm; the proof ends on the rank-zero curve `Y² = X(X² − 10X + 125)`, as for the refereed pure-power family `c = 5^k`, which it contains together with all 21 rows of the census with `5 ∣ c` and, for `(1,0,q)`, the Pell exponents divisible by three (`q = 7, 1393, 275807, …`). (ii) **The adjacent profiles `(0,319,289)` and `(0,449,359)` are excluded at every height**, modulo `7³` and `7²`, by an exact 7-adic rule (`2b² − a²` a square in `Q_7` on the zero disc, `v_7(2a² − b²)` even on the reverse discs). The other six adjacent pairs of the norm-500 census with neither boundary square have strict local points on the first descent at every odd prime through 50,000 and stay open. (iii) `(0,q,1)`: still open at every non-Pell candidate. `q = 3401` has strict local points over the reals, at 2 and at every odd prime through `10^6`; `q = 6161` and `q = 8399` over the reals, at 2 and at every odd prime through 200,000 | (i), (ii) written proofs, **refereed** (no significant issue; the valuation identity re-derived, proved a second way and checked on 1,872 cases by the referee's code, on 480 by the author's; both 7-adic exclusions verified independently). (iii) exact computation: the six pairs by the author's two implementations (script re-run), 3401 reproduced in full earlier, 6161 and 8399 by the author's script and by the referee's implementation. Not replayed: the finite decision bound and the reciprocity table (read only) | index 2: refereed (not used) | [`squares/sector23/PART6.md`](squares/sector23/PART6.md), [`review`](reviews/squares-sector23/REVIEW-PART6.md) |

Safe statements, with levels:

1. **Endpoint theorem.** For coprime odd `a, b` with `5 | N = (a² + b²)/2`, and condition (1) at the primes of
   odd valuation in `N`, no magic square of nine distinct squares carries the relation `(a,0,b)` on either
   axis. In particular every `(a,0,b)` with `N = c²`, `5 | c`. *Written proof, refereed.* Inputs: the signed
   forms of part 3 and `8 | u` (refereed); the formal logarithm at an unramified odd prime; the rank-zero curve
   `Y² = X(X² − 10X + 125)` (refereed descent; rank 0 confirmed by PARI).
2. **`(1,0,q)` with `q + c√2 = (1 + √2)^n`:** excluded whenever `3 | n`. *Written proof, refereed.*
3. **`(0,319,289)` and `(0,449,359)`** are excluded at every height, with signs, reflections and both axes.
   *Written proof, refereed; verified independently modulo `7³`, resp. `7²`.*
4. **The 7-adic rule (3)** for a dyadically admissible adjacent pair. *Written proof, refereed.*
5. **Six pairs** `(49,241), (271,359), (361,241), (361,311), (359,439), (31,479)`: strict local points at every
   odd prime through 50,000. *Exact computation by the author, script re-run.* Open.
6. **`q = 6161, 8399`:** strict local points over the reals, at 2 and at every odd prime through 200,000.
   *Exact computation, two implementations; written argument at 2 and at the real place.* Open above.

What must not be said on its strength:

- Not "endpoint profiles with a square boundary are excluded": only those with `5 | c`. The others (for
  example the Pell exponents not divisible by three) are untouched.
- Not that the six pairs, or 3401, 6161, 8399, are "locally soluble everywhere" or "possible": the ranges are
  finite, and the proved cutoff is near `10^19`.
- Not "only the Pell indices survive" for `(0,q,1)`, and not that a square boundary is necessary: that
  converse is a conjecture with candidate counterexamples.
- Nothing on the Pell indices 29, 169, … of `(0,q,1)`: they remain open.
- Not that the reciprocity conditions of §6 or the decision bound of §5 were refereed here: they were read.
