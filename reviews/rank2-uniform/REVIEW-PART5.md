# Referee report on `classical/rank2-uniform/PART5.md`

Reviewed, as committed on main at `19fc50a`: `PART5.md`, `part5_certificates.txt`, `part5_check.py`
and `part5_direct.py`. The same commit applies my earlier wording repairs; §0 checks them.

## Verdict

**No clear mathematical defect.** I could not break the claim. For each of the 37 labels there is no
realisation of the six packet equations over `ℚ₅`, at good or bad reduction, for every class of the twist.

- The reduction-mode list of §1 is exhaustive.
- My own code reproduces the residue footprints exactly: 263 nonzero footprints, the same 263 as the
  author's certificate keys.
- Every footprint is excluded by a test I coded from the written proofs, not from the author's scripts.
- Rows 174 and 447 check by hand.
- 5-adic lifts confirm the row-447 depth contradiction and the flex asymptotics behind (2).

**One repair matters for the public record.** The 37 labels exist only in
`classical/coupled-packets/part6_delta7.txt`, and that file is **not in the repository** at `19fc50a`. So:

- `PART5.md` never states which labels it excludes;
- the certificate transcript lists only ledger row numbers;
- both replay scripts read the uncommitted ledger, so they fail on a clean checkout of main.

The same holds for the other cited files `coupled-packets/PART6.md`, `coupled-packets/part6_q5.py` and
`programme-b/part8_delta7.py`. Embed the 37 labels in the certificate file, or commit the ledger (fixable
gap 1). My `part5_verify.gp` embeds them, so this review is self-contained.

**Scope I would sign.** Consider the 37 labelled arrays listed in `part5_verify.gp`: integral labels
`w_i ∈ ℤ²` in packet order, pair determinant 7, gcd of minors 1, no torsion tags. For each, there is no
`B ∈ ℚ₅^×` and no pair `U, V ∈ E_B(ℚ₅)` such that:

- the nine points `P_i = m_iU + n_iV` are finite and not flexes, and
- they satisfy the six packet trace equations `y₁y₂ + y₂y₃ + y₃y₁ + B = 0`.

Hence none of these labels is the torsion-free marked lattice of a rational additive grid of nonzero
cubes, in any twist. Two further inputs are needed for the slice theorem "no torsion-free board of
marked rank two with pair determinant at most 7":

- that these 37 are all the torsion-free `Δ = 7` labels left by the earlier tests. This is Coupled
  Packets VI's census: in progress, unrefereed, not yet in the repository;
- the `Δ ≤ 6` results of Coupled Packets V, which are unrefereed.

## 0. The earlier repairs and the Part 4 cutoffs with `0.677`

**Repairs.** All are applied in `19fc50a`:

- **`REPORT.md`.**
  - The summary now reads "at every place above a prime `p ≥ 5`" and "zero-error … no quantitative
    height threshold".
  - The leading condition now names `2, 3, 5, 7`, the real elliptic-log loss and the Prior floor.
  - `τ_{r,1−j}` is corrected.
- **`PART2.md`.**
  - `0.354 → 0.677`.
  - "at a single place".
  - The `Δ` scope now reads "refereed `Δ ≤ 3` arbitrary words, `Δ ≤ 5` sup-norm two; Coupled Packets V
    unrefereed".
  - Part VII is now labelled refereed. `reviews/programme-b/REVIEW-PART7.md` exists, so this is
    correct.
- **`PART3.md`.** `0.354 → 0.677`.
- **`PART4.md`.** Part VIII is marked "in preparation and unrefereed", and the constants are updated.
- **`patterns.md`.** The stale "unrefereed" label is removed.

**Part 4 cutoffs, recomputed with `0.677`:**

| Item | Value | Bound in the report |
|---|---|---|
| (1) constant | `10.3413` | `< 10.35` |
| (2) constant | `11.6953` | `< 11.71` |
| Comparison constant | `282.301` | `≤ 282.595` |
| Small/bad constant | `226.901` | `≤ 227.075` |

| Cutoff | Right side at the cutoff | Fixed point |
|---|---|---|
| Ordinary, `6.6·10⁶` | `6,282,468` | `6,263,397` |
| CM, `1.6·10⁷` | `14,629,726` | `14,554,703` |
| Small/bad sector, `1.1·10⁶` | `993,692` | `987,387` |

All three cutoffs hold. The author's `part4_check.py` also passes.

## 1. The reduction modes at 5 (priority 1)

Scale `B` by sixth powers to `j = v₅(B) ∈ {0, …, 5}`.

**Good reduction, `j = 0`.**

- `ℤ₅^×/(ℤ₅^×)⁶ ≅ 𝔽₅^×/{±1}` and `1 + 5ℤ₅` is 6-divisible. So `B` is exactly `1` or `2` times a sixth
  power, and the good models are exactly `y² = x³ + 1` and `y² = x³ + 2` over `ℚ₅`.
- Both have `#Ẽ(𝔽₅) = 6`, coprime to 5, so every residue has an exact `ℚ₅`-torsion lift.
- The basis points may reduce to any of the 36 pairs.

**Bad reduction.** On the normalised `E₁`, inertia acts by scalars of order `6/gcd(6, j)`:

| `j` | Reductions of each basis point | Why |
|---|---|---|
| 1, 5 | `O` only | |
| 2, 4 | `O, T₊, T₋` | A flex residue forces the unit part of `B` to be a square, because `y²/B ≡ 1`. Then the exact flex `(0, ±√B)` is a `ℚ₅`-point |
| 3 | `O` or `T₂ = (−1, 0)` | `B = 5³u` has a `ℚ₅` cube root. The normalised abscissa is rational and reduces into `𝔽₅`, where `X³ = −1` has only the root `−1` |

The trace test runs on the reductions of all nine marks. This is legitimate because reduction of the
normalised model is a homomorphism. So §1's table is exhaustive. I had also confirmed these modes on
random `ℚ₅`-points for every `v₅(B)` in my Part 3 review (D3 of `part3_delta6.gp`).

**Homogenised trace.** With `(Y:W) = (1:0)` at the origin:

- three origins give 0;
- two origins give a contradiction;
- one origin requires `Y_a + Y_b ≡ 0`.

All three agree with my expansion of `Y_aY_bW_c + Y_aW_bY_c + W_aY_bY_c + B·W_aW_bW_c`.

## 2. The 37 certificates, recomputed (priority 2)

**My code** (`part5_verify.gp`, PARI). It embeds the 37 labels and uses PARI's group law over `𝔽₅`. It
checks, for every label, that the largest `|minor|` is 7 and the gcd of minors is 1. Then:

1. It enumerates all residue footprints in five model classes:
   - good `B = 1`;
   - good `B = 2`;
   - bad `j = 3`: `{O, T₂}`;
   - bad `j = 2, 4` with square unit part: `{O, T₊, T₋}`;
   - bad `j = 1, 5`, or `j = 2, 4` with nonsquare unit part: `{O}`.
2. It runs the six homogenised traces mod 5 on every footprint.
3. It applies tests re-derived from the written proofs to every survivor (next table).

**Results.**

- The all-origin slope test fails on all six slopes for every row.
- 263 nonzero footprints survive the traces, all excluded, with none left over.
- `part5_compare.py` shows they are **identical** to the 263 footprints keyed in `part5_certificates.txt`.

| Model | Test (count) |
|---|---|
| Bad `j = 2, 4`, square | fractional depth (72) |
| Bad `j = 3` | two-linear (16), two-cubic (21) |
| Good `B = 1` | two-linear (16), two-cubic (21), flex slopes (42), flex minor (30), order-six cubic (4) |
| Good `B = 2` | two-linear (16), two-cubic (21), translated depth (4) |

**Re-derivations behind the tests.**

- **The `Y`-jet at a finite centre.** From `X′ = 2Y`, `Y′ = 3X²`:
  `Y = y + 3x²L + 6xyL² + (4y² + 6x³)L³`. Through degree 6 the jet agrees with the integral `z`-series
  of the translated point, because the logarithm is `z + O(z⁷)` on `E₁`. So no `1/k!` loss occurs.
  At the origin `1/Y = −L³ + O(L⁹)`.
- **Two-torsion packets.** These are `(T₂, T₂, O)` and `(O, O, O)`. The trace is
  `3x₀²J·L + B·C + O(L⁴)`, with `J = w_a + w_b` and `C = −6(L_a³ + L_b³) − L_c³`, and no quadratic term.
  `B` and `3x₀²` are common units, so the two-linear and two-cubic tests are the same on every model.
- **Flex packets.**
  - `Y = e + 4L³ + O(L⁶)`.
  - A packet `(T_e, T_{−e}, O)` has leading cubic `4(L_a³ + L_b³)`.
  - A mixed-sign triple has leading term `8e·L_m³`.
  - `f(T₊ + L) ~ (2L³)⁻¹` and `f(T₋ + L) ~ −2L³` give (2).
  - At `j = 2, 4` every displacement lies in `β·ℚ₅` with `v(β) = j/6`, so `d_m = d_a + d_b` is
    impossible.
  - At good reduction, (3) follows with `θ = 3`, the cube root of 2 mod 5.
- **Order-six packets.**
  - The `(x, y), (x, −y), O` packet forces the slope orthogonal to `w_a + w_b`.
  - The `(T_e, T_{−e}, (x′, y′))` packet then has leading cubic
    `4((y′−e)L_a³ + (y′+e)L_b³)`, exactly as stated.

**Row 174, by hand.**

- In the good square model with `(Ū, V̄) = (T₋, T₊)`, the marks reduce to `T₋, T₊, T₊ | T₊, T₊, T₋ |
  T₊, T₋, T₊` in the three rows. The columns are likewise mixed triples.
- All six minority vectors lie on the `U`-axis: `(7,0), (1,0), (−5,0), (7,0), (−5,0), (1,0)`.
- The slope test forces `L_V` dominant, so `d_U = 2d_V`.
- Packets 1 and 2 give the rows `(7, −1)` and `(1, 1)`, with determinant `8 ≢ 0 (mod 5)`. For
  `(T₊, T₋)` they give `(7, 1)` and `(1, −1)`, determinant `−8`.
- The minority `(−5, 0)` alone already contradicts `d_U = 2d_V`.

The bad `j = 2, 4` footprints are fractional, and the two-torsion footprints are two-linear.

**Row 447, by hand.**

- Packet 1 is `(U, −6G, 2G − U)` with `G = U − V`.
- In the good `B = 2` cyclic group, the four footprints `(1,1), (2,5), (4,1), (5,5)` all have
  `G ∈ {O, T₂}`. So `2G` is formal, `−6G = [−3](2G)` has the same depth, and both outer marks have unit
  abscissa.
- Hence `f(U)f(−U + 2G) − 1` has depth `d` while `f(−6G)⁻¹ − 1` has depth `3d`.
- 5-adic lifts confirm this in all 12 trials: `v = d` and `v = 3d`, computed in `ℚ₅(√2)` via norms.
- The `(3,0)` footprints of all models are two-linear.

**Author's replays.** `part5_check.py` reproduces `part5_certificates.txt` byte for byte, and
`part5_direct.py` reports 37 exclusions. Both pass, but only with the uncommitted ledger present.

## 3. Uniformity in the twist (priority 3)

Every class of `B` modulo the relevant powers of 5 is covered:

| `v₅(B) mod 6` | Covered by |
|---|---|
| 0, unit class square | good `B = 1` |
| 0, unit class nonsquare | good `B = 2` |
| 1, 5 | origin only |
| 2, 4, square unit part | flex model |
| 2, 4, nonsquare unit part | origin only |
| 3 | two-torsion model |

The argument never uses that `B` is rational beyond its 5-adic class, so it holds for every `B ∈ ℚ₅^×`.

## 4. Scope of the claim (priority 4)

The statement in my verdict is the one I would sign. Points the README should carry:

- It concerns the **37 listed labels**. Their completeness as the `Δ = 7` torsion-free residue is the
  sieve's claim (Coupled Packets VI), not this report's.
- **Torsion-free full-word labels only.** Tagged torsion is not covered.
- "21 cubic / 15 flex / 1 translated-depth" counts the **decisive** cut per row. Every row also needs the
  other footprint tests (two-linear, fractional, flex slopes, origin slopes), all of which pass.

## 5. Inputs

| Input | Status |
|---|---|
| Packet trace / Cayley product of each packet | Refereed (coupled-packets dictionary) |
| Formal-group facts on `E₁` (`6k+1` denominators), inertia action | Standard; checked here |
| Translated-depth lemma | Refereed in my Part 3 review |
| The list of 37 labels | **Coupled Packets VI**: unrefereed, ledger **not in the repository** |
| Programme B overlap (eliminant, class-68 congruence) | Programme B Part VIII material: unrefereed, `part8_delta7.py` not in the repository. Not used in the proof |
| Earlier-attack (Prior) inputs | None used |

## 6. Findings, by kind

**Clear defects.** None.

**Fixable gaps.**

1. **The ledger and its labels.** Make the 37 labels public: embed them in `part5_certificates.txt` or
   `PART5.md`, or commit `part6_delta7.txt`. Until then the committed replays cannot run, and the claim
   does not identify its objects.
2. **Broken links.** `coupled-packets/PART6.md`, `coupled-packets/part6_q5.py` and
   `programme-b/part8_delta7.py` are cited but not committed. Mark them "in preparation", or commit them.
3. **README row wording.** The current row says "survive the exact sieve of the sixth coupled-packets
   report". Keep that as attribution, and state that this report's own result is the `ℚ₅` exclusion of
   the listed labels.

**Weak concerns.** None beyond the dependency on the unrefereed census, which the report states.

**Optional remarks.**

- The `B = 2` order-six footprints of the other 36 rows do not survive the traces; only row 447 needs
  the translated-depth lemma there.
- Row 174's minority `(−5, 0)` gives an even shorter contradiction than the minor.

## 7. What I did not check

- The completeness of the 37 labels: the sieve, as instructed.
- p-adic computation in ramified extensions. The bad-reduction modes rest on the inertia and valuation
  argument, checked by hand and earlier on random `ℚ₅`-points.
- The flex-minor deduction on actual lifted points (a negative statement). I checked its two
  ingredients: the asymptotics (24 points) and the per-label minors.

## 8. Reproduction

Run in bash from the repository root, with PARI/GP 2.17.4 and Python 3 (standard library). My scripts
need no uncommitted file. The author's two scripts need `classical/coupled-packets/part6_delta7.txt`,
which is not yet committed. The block takes a few seconds.

~~~sh
scratch="$(mktemp -d)"
nice -n 19 gp -fq reviews/rank2-uniform/part5_verify.gp < /dev/null > "$scratch/part5_verify.out"
diff <(grep -v Warning "$scratch/part5_verify.out") reviews/rank2-uniform/part5_verify.out && echo "part5_verify: same"
nice -n 19 python3 -B reviews/rank2-uniform/part5_compare.py
~~~

| File | Checks |
|---|---|
| `part5_verify.gp` | The 37 labels (embedded): minors; residue footprints in all five model classes; every footprint excluded by tests coded from the written proofs; 5-adic lifts for row 447; the flex asymptotics |
| `part5_compare.py` | Equality of the referee's 263 footprints with the keys of the author's certificate transcript |

## Statements safe to put in the README

Status-table row (replaces the current Part 5 row):

| I | Marked rank two, uniformly in the class, fifth report: the determinant-seven leaves over `Q_5`. For each of the 37 full-word torsion-free labels of pair determinant seven listed in the sieve ledger of the sixth coupled-packets report, there is no `B ∈ Q_5^×` and no pair `U, V ∈ E_B(Q_5)` whose nine label combinations are finite non-flex points satisfying the six packet trace equations, at good or bad reduction. So none of these labels is the torsion-free marked lattice of a rational cube grid in any twist. The decisive cuts are small-order-two cubic tests (21 labels), common flex coefficients modulo 5 (15 labels, e.g. row 174) and a translated formal-depth contradiction (row 447, `depth(2G)` against `3·depth(−6G)`). Whether these 37 are all the torsion-free `Δ = 7` labels left by the earlier tests is that report's census (in progress, unrefereed); the `Δ ≤ 7` slice theorem needs it and the unrefereed `Δ ≤ 6` sieve. Uniform exclusion of rank two remains open | Written proof with per-leaf certificates; **refereed** (no defect): all 263 residue footprints recomputed independently and excluded by independently coded tests, rows 174 and 447 by hand, row 447 also by 5-adic lifts; Prior-free. The 37 labels are taken from a ledger not yet in the repository | `s0 = 6`: refereed; not used | [`classical/rank2-uniform/PART5.md`](classical/rank2-uniform/PART5.md), [`reviews/rank2-uniform/REVIEW-PART5.md`](reviews/rank2-uniform/REVIEW-PART5.md) |

The same content, one statement at a time:

1. **The `ℚ₅` exclusion of the 37 listed labels**, uniformly in the twist, good and bad reduction.
   *Written proof with exact finite certificates, refereed; residue footprints and exclusions recomputed
   independently; Prior-free.*
2. **The reduction modes at 5** for basis points on any sextic twist: all of `Ẽ(𝔽₅)` for `B = 1, 2`;
   `O` at `j = 1, 5`; `O, T±` at `j = 2, 4` (square unit part only); `O, T₂` at `j = 3`.
   *Written proof, refereed; checked on random `ℚ₅`-points.*
3. **Extension to all torsion-free boards with `Δ ≤ 7`.** *Conditional* on the census of Coupled Packets
   VI and the `Δ ≤ 6` sieve of Coupled Packets V, both unrefereed; not established here.
4. **Part 4 cutoffs with the Prior-free `0.677`.** `6.6·10⁶`, `1.6·10⁷` and `1.1·10⁶` still hold, with
   fixed points `6.26·10⁶`, `1.46·10⁷` and `0.99·10⁶`. *Exact recomputation.*
