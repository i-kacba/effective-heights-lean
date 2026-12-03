# Referee report on `classical/rank2-uniform/PART6.md`

Reviewed, as committed on main at `5f2998e`: `PART6.md`, `part6_inputs.txt`, `part6_certificates.txt`,
`part6_check.py` and `part6_direct.py`. The labels were read from the parent ledgers
`classical/coupled-packets/part6_delta8_q5.txt` and `part6_delta5_C2_q5.txt` (committed at `bfaf5a7`).

## Verdict

**No clear mathematical defect.** I could not break the claim. For each of the 66 labels there is no
realisation of the six packet equations over `ℚ₁₁`, at good or bad reduction, in any twist class.

- The list of reduction modes at 11 is exhaustive, including for the tagged labels (§1).
- Both new arguments are correct as mathematics (§2):
  - **Diagonal argument.** Its identity holds on 11-adic lifts in all 26 footprints where its hypotheses
    hold: 104 lifts, `v(F_i − F_j) = depth(V − U)` every time.
  - **Cross-packet bound (3).** The flex-pair identity behind it holds on 40 lifts.
- **Own recomputation (§3).** My code reads the 66 labels from the parent ledgers and finds exactly the
  342 residue footprints keyed in the certificate. My tests, coded from the written proofs, exclude every
  footprint. For each of the 342, the author's witness is among the tests that succeed in my run.
- **Author's replays.** `part6_check.py` reproduces the certificate byte for byte. `part6_direct.py`
  reports 66 exclusions.

**One observation changes how the result should be described.** The cross-packet depth bound (3) is
valid but carries no weight on these labels. The certificate uses it in 72 footprints (36 tagged labels).
In every one of them the common flex coefficient (2) also excludes the footprint, because two
mixed-flex packets on the same direction demand different values of `u`. Two examples, checked by hand:

| Label, footprint | First packet | Second packet |
|---|---|---|
| Tagged row 21 at `(T₋, T₋, T)` | Packet 1 needs `u = 8` | Packet 6 needs `u = 7` |
| Tagged row 177 at `(O, T₋, T)` | Packet 3 needs `u = 7` | Packet 5 needs `u = 1` |

So (3) is a second certificate on these labels, not a cut that is needed.

**Scope I would sign.** The statement covers the 66 labels marked `SURVIVOR` in the two ledgers:

- 10 free labels `(a_i, b_i)` with pair determinant 8;
- 56 tagged labels `(a_i, b_i, t_i)` with free pair determinant 5 and `t_i ∈ {0, 1}`, at least one `t_i = 1`.

For each of them, there is no `B ∈ ℚ₁₁^×` and no pair `U ≠ V` in `E_B(ℚ₁₁)` such that:

- the nine points `P_i = [a_i]U + [b_i]V + [t_i]T` are finite with finite nonzero Cayley values, and
- they satisfy the six trace equations `y₁y₂ + y₁y₃ + y₂y₃ + B = 0`.

For tagged labels, `v₁₁(B) ≡ 0 (mod 3)` and `T = (−∛B, 0)`. The inequality `U ≠ V` is the only input
beyond physical marks, and only the diagonal argument uses it. Hence none of these labels is the marked
lattice of a rational cube grid of marked rank two, in any twist.

Two further inputs are needed to extend this to "`Δ ≤ 8` free and `Δ ≤ 5` for arbitrary marked torsion":

- the completeness of the parent census, which is unrefereed;
- that census's own inputs. These include the Prior results of the earlier attacks and the unrefereed
  `Δ ≤ 6` sieve (§5).

## 1. Reduction modes at 11 (priority 1)

**Twist classes.** `11 ≡ 2 (mod 3)`, so cubing is a bijection on `𝔽₁₁^×`, and sixth powers are the
squares. `1 + 11ℤ₁₁` is 6-divisible. So `B` is, up to sixth powers, `11^j·1` or `11^j·2` with
`0 ≤ j ≤ 5`.

**Good reduction, `j = 0`.**

- `y² = x³ + B` over `𝔽₁₁` has exactly 12 points, since every ordinate has one abscissa.
- `x³ = −B` has one root, so there is one point of order two and the group is `ℤ/12`.
- The generators are `(7,5)` for `B = 1` and `(1,5)` for `B = 2`. Index 6 is the point of order two on
  both curves.
- On `B = 1` the flexes `(0,∓1)` sit at indices 4 and 8. `B = 2` has no point with `x = 0`; its
  order-three points `(9, ±4)` are not zeros or poles of the Cayley function, so they need no special
  treatment.
- `12` is prime to 11, so every residue has a unique torsion lift, which is the exact centre.

**Bad reduction.** On the normalised `E₁`, inertia acts by `[ζ]` of order `e = 6/gcd(6, j)`. Reductions
are fixed points of `[ζ]`:

| `j` | Fixed points | Allowed images |
|---|---|---|
| 1, 5 | `ker(1 − ζ₆) = {O}` | `O` |
| 2, 4 | `ker(1 − ω)` | `O, T±`; `T±` only for a square unit part (`y²/B ≡ 1`), when the exact flex is in `E_B(ℚ₁₁)` |
| 3 | `E₁[2]` | `O, T₂ = (−1, 0)`; `B` is a cube, `β² = ∛B` is rational, and `X³ = −1` has only the root `−1` in `𝔽₁₁` |

**Tagged labels.** A rational point `T` of order two exists only when `B` is a rational cube, so
`j ∈ {0, 3}`, with both unit classes at `j = 0`.

- At `j = 0`, `T` reduces to index 6, by injectivity on prime-to-11 torsion. `T` is that residue's exact
  lift, because `E_B(ℚ₁₁)[2]` has a single nonzero point.
- At `j = 3`, with `β² = ∛B`, the normalised `T` is exactly `(−1, 0)`.

So the three tagged modes (good square, good nonsquare, bad two) with `T` at index 6 are exhaustive.

**Random-point check.** Random `ℚ₁₁`-points on `y² = x³ + 11^j·u`, for `j = 0, …, 5` and
`u ∈ {1, 2, 3, 7}`, give only the allowed reduction classes. Flex images occur at `j = 2, 4` only for the
square units 1 and 3.

## 2. The two new arguments (priority 2)

### (a) The diagonal argument

**Re-derivation.**

1. On a good model with `Ū = V̄`, write `V = U + S` with `S` formal.
2. Every mark is `Q_i + [b_i]S` with `Q_i = [a_i + b_i]U + [t_i]T`. Translating a residue disk is
   integral analytic in the formal parameter `s`.
3. So `G(s) = F_i(U, U + S) − F_j(U, U + S)` is an integral power series in `s`.
4. If the two packets have the same multiset of `(a + b, t)`, then at `S = O` they are the same multiset
   of points. The same residue disks then use the same charts, so `G(0) = 0`.
5. `G′(0) = Σ b_k·3x_k²·∂H/∂Y_k` over finite slots, because `dy/dℓ = 3x²` and `ℓ = s + O(s⁷)`.
6. An origin-disk slot contributes `dW/dℓ = −3ℓ² + ⋯`, which is `≡ 0 (mod 11)`. Note: it is not zero.
   The point `Q_i` lies in the disk but is not `O`. This is moot for the decisive footprints (next
   paragraph).
7. If `G′(0)` is a unit, then `G(s) = s·(unit)`. So `G(s) = 0` forces `S = O`, that is `U = V`.
8. `U = V` contradicts the choice of `U, V` as lifts of a basis modulo torsion.

**Where it is decisive.** Rows 797, 2132, 2133, 2134 and 2135, each at the two good nonsquare footprints
`Ū = V̄ = (6, ±3)` (indices 3 and 9).

- Every coefficient sum `a + b` there is 1 or 2, so every mark is `P` or `T₂`. No origin slot occurs.
- Row 797 by hand: packets 1 and 2 are both `{T₂, P, P}` at `U = V`. Their `V`-derivatives are 8 and 5
  (footprint index 3), and 3 and 6 (index 9). The differences are **3 and 8**, as stated.

**Checks.**

- My derivative computation uses dual numbers over `𝔽₁₁`, which is not the author's explicit partial
  derivative formula. It finds 26 footprints that pass the diagonal test; ten of them are excluded by
  nothing else.
- On 11-adic lifts, `v(F_i − F_j) = depth(V − U)` in all 104 trials.
- In a first run I lifted, for row 2132, a pair with equal multisets but derivative difference `≡ 0`.
  All 8 lifts gave valuation `depth + 1`. So the unit condition is really needed: it is not automatic.

### (b) The cross-packet depth contradiction

**Re-derivation.**

1. **Leading terms.** Near a flex, `Y = εK + 4BL³ + O(L⁶)`. Hence:
   - a mixed triple has trace `8BεK·L_m³ + O(L⁶)`;
   - `f(T₊ + L) ~ (2KL³)⁻¹` and `f(T₋ + L) ~ −2KL³`;
   - the product gives (2): `(L_m/(L_aL_b))³ ≡ 2ȳ_m`.
2. **Depths.** With `n, c, d` units, the trace forces `e(L_D) > s`, so `e(L_H) = s`. Then the majority
   slots have depth `s`, and `e(L_D) = 2s`. The residue `u = L_D/L_H² mod 11` does not depend on the
   complement `H` or on the sign of `D`.
3. **Bound (3).**
   - `1/f(T₊ + S) = 2K·g̃(s)³`, with `g̃` integral in the formal parameter `s`.
   - `f(−P) = 1/f(P)` gives `q³ = f(R)⁻¹`, where `q = g(−L_B′)/g(L_A)`.
   - `q̄ = 1`, since the only cube root of 1 in `𝔽₁₁` is 1.
   - `g`, the log and `s` are mutually isometric at depth `≥ 1`. So
     `e(L_A + L_B′) = e(L_A) + 3e(R) ≥ 4s`.
   - The flex centres `T₊ + T₋ = O`, so `L_A + L_B′` is the log of the free sum `kD`, whose depth is
     `2s + v(k)`. That is `< 4s` for `v(k) ≤ 1` and `s ≥ 1`.

**Numerical check.** On `y² = x³ + 1` over `ℚ₁₁`, 40 random pairs `A ∈ T₊ + formal`,
`B′ ∈ T₋ + formal` satisfy `v(f(A)f(B′) − 1) = v(L_A + L_B′) − v(L_A)` when the depths are equal, and
`3(v(L_B′) − v(L_A))` or 0 otherwise. The quotient of `f` by its predicted leading term is `≡ 1` to
valuation `≥ 3`.

**Same primitive direction, label by label.** My `flexsum` test requires all of the following:

- `D` comes from a mixed flex packet with `n, c, d` units;
- the second packet has opposite flexes and one origin;
- `det(D, w) = 0`, `w ≠ 0`, `v₁₁(gcd w) ≤ 1`.

It confirms all 72 author witnesses. The directions are `(1,0)`, `(0,1)` and `(1,−1)`; the sums are
`±3, ±6, ±9` times `D`.

Row 21 by hand, at `(T₋, T₋, T)`:

- packet 1: minority `5U`, majority components 1 and 1;
- packet 2: pole `(−2, −1)`, flexes summing to `−3U`;
- packet 6 gives a second, incompatible flex coefficient.

**Wording.** `g` is integral in the formal parameter. As a series in the log `t` it need not be: the
formal group has finite height, so its `exp` is not integral at 11. "`g(t) = t + O(t²)` integral" should therefore say
"integral in the formal parameter". The isometry, which is all the proof uses, holds either way
(optional remark 1).

## 3. Recomputation of all 66 labels (priority 3)

**What `part6_verify.gp` does.** It is my own PARI code and reads the labels from the two parent ledgers.

**V0, label structure.** Ten free labels with maximal `|minor|` 8, and 56 tagged labels with free maximal
`|minor|` 5, tags in `{0, 1}` and a tag present. The gcd of the minors is 1 in all 66.

**V1, footprints.** All basis images in every mode are run through the six homogenised traces mod 11,
with PARI's group law and the tag at the order-two residue. This gives **342 footprints**, identical to
the 342 keys of `part6_certificates.txt` (`part6_compare.py`: none only mine, none only theirs).

**V2, exclusion.** Every test below is coded from the written proofs and applied to every footprint:

| Test | Source |
|---|---|
| First-slope leading forms at exact centres: all-origin cubic, `(T₂,T₂,O)` linear, `(F,−F,O)` cubic, mixed-triple minority linear, `(P,−P,O)` linear | §1 expansions; the §3 linear term `3x²(L_a + L_b)` |
| Fractional flex depths | §2 |
| Common flex coefficient, `u = ∛(2ȳ_m)·cd/n` with `∛z = z⁷` | §2 (2) |
| Flex sum | §2 (3) |
| Translated depth | §3 |
| Diagonal, dual numbers | §2 |
| Torsion centre, dual-number rank 2 | §3 |

**Result.** None of the 342 footprints is left. First successful test, in my order:

| Mode | Count by first successful test |
|---|---|
| good square | slope 90, flex coefficient 80 |
| good nonsquare | slope 80, diagonal 10, translated 4 |
| bad two (`j = 3`) | slope 40 |
| bad origin (`j = 1, 5`; `j = 2, 4` nonsquare) | slope 10 |
| bad flex (`j = 2, 4` square) | slope 20, fractional 8 |

**Agreement with the author.** For each footprint, the author's witness is among the tests that succeed
in my run:

| Author's witness | Footprints |
|---|---|
| slope | 140 |
| torsion centre | 76 |
| flex sum | 72 |
| flex coefficient | 18 |
| fractional | 18 |
| diagonal | 14 |
| translated | 4 |

**Row 822 by translated depth.**

- Packet 1 has pole `R = 8V` and finite sum `S = −6V`. So `v(q) = 0`, while the trace demands
  `e(S) = 3e(R)`.
- On 11-adic lifts at the five good-nonsquare footprints where the test applies, including the
  decisive four: `v(f(U)f(C) − 1) = depth(S)`, `v(f(R) − 1) = 3·depth(R)` and `depth S = depth R`, in
  15 of 15 trials.

## 4. Marked torsion at 11 (priority 4)

PART6 uses marked torsion in three places:

- the tag has zero displacement;
- `L_A + L_B′` is the log of the pair sum, tags included;
- in the translated test, torsion offsets are killed by 2.

**All three are correct at 11.**

- The tag has order 2, prime to 11. Its centre is exact: the torsion lift at `j = 0`, the normalised
  `(−1, 0)` at `j = 3`.
- `log` on `E_B(ℚ₁₁)` is a homomorphism that kills torsion and is isometric on the formal group.
- The formal group is torsion-free (`e ≤ 2 < 10`). So a relation between formal points that holds modulo
  marked torsion is exact.

**Diagonal multisets.** They compare `(a + b, t)` with `t mod 2`. This is exactly the condition for the
two packets to be the same multiset of points at `U = V`.

## 5. Scope (priority 5)

**Where the scope is stated correctly.**

- `PART6.md` says the slice statement is "subject to the completeness of the parent census, which is
  still unrefereed".
- The current README row says the same.
- Neither claims a uniform bound on `Δ`.

**Two points to make explicit.**

1. **Inherited inputs.** The conditional slice statement ("`Δ ≤ 8` free, `Δ ≤ 5` for arbitrary marked
   torsion") inherits every input of the census, not only its completeness:
   - the scalene rank-one and six-shape results of the earlier attacks (Prior);
   - the unrefereed `Δ ≤ 6` sieve of Coupled Packets V;
   - the census's own `C₃` and `C₂, Δ ≤ 4` stages;
   - Part 5's 37-label exclusion (refereed).

   The 66-label exclusion itself is Prior-free. The README should not let that label carry over to the
   slice statement.
2. **Stale cross-references.** The census row in the README and `coupled-packets/PART6.md` still call
   the 56 tagged and 10 free orbits unresolved or "open". They should point to this exclusion.

## 6. Findings, by kind

**Clear defects.** None.

**Fixable gaps** (wording only).

1. **README row for this report.** State the inherited inputs of the conditional slice statement,
   including Prior and the unrefereed `Δ ≤ 6` sieve. Keep "Prior-free" for the 66-label exclusion only
   (§5.1).
2. **Census row and `coupled-packets/PART6.md`.** Add a pointer from the "56 unresolved / row 797 open"
   text to this report (§5.2). That file belongs to another author; the orchestrator decides.

**Weak concerns.** None.

**Optional remarks.**

1. **Integrality of `g`.** Say "`g` integral in the formal parameter". In the log variable it is only
   isometric on depth `≥ 1` (§2b).
2. **The origin chart in the diagonal argument.** "The derivative of the inverse ordinate at `O` is
   zero" should read "is `≡ 0 (mod 11)` on the origin disk". No decisive diagonal footprint has an
   origin slot.
3. **The cross-packet bound (3).** It is a second certificate on all 72 footprints where it is used. The
   common flex coefficient alone already excludes them (Verdict). The README can still list (3) as a new
   valid cut, but should not present it as necessary.

## 7. What I did not check

- The completeness of the 66 labels, which is the census's claim, as instructed. I checked only that the
  66 are exactly the `SURVIVOR` rows of the two ledgers.
- `p`-adic computation in the ramified bad modes. Those rest on the inertia and valuation argument
  (checked by hand) and on the random-point classification.
- The 342 exclusions on actual 11-adic lifts. They are negative statements, so no lift can confirm them.
  I lifted only the identities they rest on (V3).

## 8. Reproduction

Run in bash from the repository root, with PARI/GP 2.17 and Python 3 (standard library only). My scripts
read only committed files. The block takes about five seconds.

~~~sh
scratch="$(mktemp -d)"
nice -n 19 gp -fq reviews/rank2-uniform/part6_verify.gp < /dev/null > "$scratch/part6_verify.out"
diff <(grep -v Warning "$scratch/part6_verify.out") reviews/rank2-uniform/part6_verify.out && echo "part6_verify: same"
nice -n 19 python3 -B reviews/rank2-uniform/part6_compare.py
nice -n 19 python3 -B classical/rank2-uniform/part6_check.py > "$scratch/part6_certificates.txt"
cmp "$scratch/part6_certificates.txt" classical/rank2-uniform/part6_certificates.txt && echo "author certificate: same"
nice -n 19 python3 -B classical/rank2-uniform/part6_direct.py
~~~

| File | Checks |
|---|---|
| `part6_verify.gp` | Labels read from the parent ledgers. V0 minors and tags. R: residue groups, generators, order-two point, flexes, sixth-power classes, random-point reduction classes. V1/V2: all 342 footprints and every coded test (one `FP` line each). V3: 11-adic lifts of the diagonal identity (104), row 822's translated depths (15), the flex-pair identity and the flex asymptotics (40) |
| `part6_verify.out` | The output: 342 `FP` lines with the tests that succeed, and the summaries |
| `part6_compare.py` | My footprint keys against the certificate keys, and each author witness against my successful tests |

## Statements safe to put in the README

Status-table row (replaces the current Part 6 row):

| I | Marked rank two, uniformly in the class, sixth report: the free determinant-eight and tagged determinant-five leaves over `Q_11`. For each of the ten torsion-free labels of pair determinant eight and the 56 labels with actual torsion of order two and free determinant five listed as survivors in the ledgers of the sixth coupled-packets report, there is no `B ∈ Q_11^×` (for tagged labels `v_11(B) ≡ 0 mod 3` and `T` the point of order two) and no pair `U ≠ V` in `E_B(Q_11)` whose nine label combinations are finite points with finite nonzero Cayley values satisfying the six packet trace equations, at good or bad reduction. So none of these 66 labels is the marked lattice of a rational cube grid of marked rank two in any twist. Cuts: first-slope tests at the exact centres, fractional flex depths, common flex coefficients, torsion-centre derivatives, a translated depth (row 822), and a new diagonal argument (two packets with equal coefficient-sum multisets agree on `U = V`, and a unit transverse derivative forces `U = V`; rows 797 and 2132–2135). A new cross-packet bound (a flex pair with a pole puts their sum at depth `≥ 4s`, against `2s + v(k)`) is valid, but on these labels the flex coefficient already excludes every footprint where it is used. If the parent census is complete (unrefereed; its inputs include the earlier attacks' Prior results and the unrefereed `Δ ≤ 6` sieve), the census reaches `Δ ≤ 8` for free marked groups and `Δ ≤ 5` for arbitrary marked torsion. Uniform exclusion of rank two remains open | Written proof with per-footprint certificates; **refereed** (no defect): all 342 residue footprints recomputed independently from the parent ledgers and excluded by independently coded tests, every author witness confirmed; the diagonal, translated-depth and flex-pair identities confirmed on 11-adic lifts; the 66-label exclusion is Prior-free, while the conditional slice statement inherits the census's inputs | `s0 = 6`: refereed; not used | [`classical/rank2-uniform/PART6.md`](classical/rank2-uniform/PART6.md), [`certificates`](classical/rank2-uniform/part6_certificates.txt), [`reviews/rank2-uniform/REVIEW-PART6.md`](reviews/rank2-uniform/REVIEW-PART6.md) |

The same content, one statement at a time:

1. **The `ℚ₁₁` exclusion of the 66 listed labels.** Uniform in the twist, at good and bad reduction,
   with physical marks and `U ≠ V`.
   *Written proof with exact finite certificates, refereed. Footprints and exclusions recomputed
   independently. Prior-free.*
2. **The reduction modes at 11:**
   - all of `ℤ/12` on `B = 1, 2`;
   - `O` at `j = 1, 5`;
   - `O, T±` at `j = 2, 4`, with `T±` only for a square unit part;
   - `O, T₂` at `j = 3`;
   - for tagged labels, only `j ∈ {0, 3}`, with `T` at the order-two residue.

   *Written proof, refereed; checked on random `ℚ₁₁`-points.*
3. **The diagonal lemma.** On a good footprint with `Ū = V̄`, two packets whose multisets of
   `(a + b, t)` agree, with a unit difference of `V`-derivatives, force `U = V`.
   *Written proof, refereed; identity confirmed on 104 lifts.*
4. **The cross-packet depth bound (3)** on the good square model: a flex pair with a pole gives
   `e(L_A + L_B′) = e(L_A) + 3e(R)`.
   *Written proof, refereed; identity confirmed on 40 lifts. Not needed for these 66 labels.*
5. **Extension to all boards with `Δ ≤ 8` (free) and `Δ ≤ 5` (any marked torsion).**
   *Conditional* on the parent census and its inputs, including Prior and the unrefereed `Δ ≤ 6` sieve.
   Not established here.
