# Referee report: `squares/THEOREM.md`, the theorem in final form

Under review: [`squares/THEOREM.md`](../../squares/THEOREM.md) at commit `848cb32` (unchanged since), with
[`squares/effective/theorem_constants.py`](../../squares/effective/theorem_constants.py). The file was judged
as a standalone proof. The earlier audits were read only after my own derivation and are not used as evidence.

**State of the checks.** Every computation named here had finished before this report was written. Nothing is
left running.

## Verdict

**I could not break it. The theorem is proved as stated, and I found no clear defect.**

> In any 3×3 magic square of nine distinct integer squares, at least one of the two axial triples of
> congruent-number marks is independent over **Z**.

1. Every inequality of (1) follows from §4. I re-derived each line, including the four odd-prime cases and
   the dyadic case of the finite coupling.
2. The coupling identity is exact on real data. I tested it prime by prime on 170 pairs of full parallel lines
   of squares (3,202 prime incidences, all four odd cases and their sub-cases, and the prime 2).
3. All constants are right. I recomputed them without floating point, by comparing integer powers. The
   argument closes for every `e ≥ 24`, and `e ≥ 65` is elementary.
4. Ranks zero, one and two are all handled by proof. Rank one is not merely asserted: it uses the same depth
   bound as rank two.
5. The exclusion of rows of norm at most two is complete for every placement and sign.
6. The file does not overreach. It says the theorem does not decide existence, and it leaves the sector
   (rank two, rank three) open.

What I do report: two citations that should be made exact (one line each, §8 (b)), and presentation points
that make the file less standalone than it claims (§8 (c)). Neither touches correctness.

No three-mark configuration could be tested numerically, because none is known: three doubles with abscissae
in progression are a magic square of squares, and a search for non-doubles found none (§3.5).

## Per-claim table

Levels: **Lean** (kernel-checked, standard axioms only), **Written, refereed** (written proof, re-derived
here), **Numerical** (checked on examples only), **External** (published or third-party result, not replayed).

| # | Claim of `THEOREM.md` | Verdict | Level | How checked |
|---|---|---|---|---|
| 1 | Theorem: both marked ranks at most two is impossible | Correct | Written, refereed | every step re-derived; items 2–24 |
| 2 | Setup: layout, positive roots, primitive scaling keeps ranks, roots prime to 6, `24 ∣ D, S` | Correct | Written, refereed | by hand |
| 3 | Contents pairwise coprime, each `g_i` a square, `g_i g'_j ∣ m+iS+jD` | Correct | Written, refereed; Lean for `crossing_content`, `contents_pairwise` | by hand; statements printed from the library; `heights.gp` |
| 4 | Each mark is a rational double | Correct | Lean (`congruent_tangent`) | statement printed; re-derived |
| 5 | §1(a): number of `X>Y>0` with `X²+Y²=e²` is `(∏(2v_p+1) − 1)/2` | Correct | Written, refereed | by hand; brute force for `e ≤ 3000` (A1) |
| 6 | §1(a): four distinct positive offsets, each from one representation; hence `e ≥ 65`; 65 has four | Correct | Written, refereed; Lean for `e > 64` (`center_floor_64`) | by hand; A2–A7; Lean file re-elaborated |
| 7 | Steps at least `T(e) = 2(e−1)√(2e−1) ≥ e^{3/2}` | Correct | Written, refereed | by hand; B1, B2 |
| 8 | (1), line 1: `K_D ≤ h_i < L + ½ log 2` | Correct | Written, refereed | §3.2; `heights.gp` per mark |
| 9 | (1), line 2: `Σ h_i > 2L + K_D` | Correct | Written, refereed | §3.2 |
| 10 | (1), line 3: `h_i ≥ (log S − 2K_S)/6` | Correct | Written, refereed | §3.2; crossing divisibility in `heights.gp` |
| 11 | (1), line 4: pair bound | Correct | Written, refereed | §3.3, §3.4; 170 pairs, largest ratio 0.9968 |
| 12 | Gram criterion `b Σ (h_i+b)^{-1} < 1`, product form, vertex rule | Correct | Written, refereed | by hand; E1–E3 |
| 13 | `H(e)`, `β(e)` decrease; caps `11091/10000`, `19/125` valid for `e ≥ 24` | Correct | Written, refereed | by hand; C1, C2, C5 exact; C6, C7 |
| 14 | One singular axis and `K_opp/L ≤ 9/50` is impossible (value `22269801/10^10`) | Correct | Written, refereed | D1, D2, D10 exact |
| 15 | Both singular: both depths exceed `(4269/10000) L`; `F` concave, endpoint values, `4H² < 27x_1²` | Correct | Written, refereed | D3–D9 exact; F2 on the whole range |
| 16 | "24 is sharp for this scalar test" (not needed for the theorem) | Correct as a statement about this test | Written, refereed for the stated inequality; Numerical for the scan | C3, C4, F4, F5 exact; F1, F3 float |
| 17 | §1(b): nonzero doubles have positive height; marked groups torsion-free; rank zero impossible; no coincidence up to sign | Correct | Written, refereed | §2 |
| 18 | §1(b): rank one impossible when both depths exceed `x_1 L` | Correct | Written, refereed | §2; D7 |
| 19 | §1(b): rank two gives a primitive relation of norm at most two | Correct | Written, refereed | §2; D6; remark (b1) |
| 20 | §4: duplication forms, their gcd (4 or 1), parity of the reduced output, sup norm, sum identity | Correct | Lean (`doubling_gcd_and_parity`, `doubling_sup_norm`, `doubling_sum`) | statements printed; re-derived |
| 21 | §4: `ĥ = ½h(X) + ξ`, `0 ≤ ξ ≤ (log 2)/3`, for nonzero doubles | Correct | Written, refereed | §3.1; 155 doubles to `10^-68`; control that fails as it should |
| 22 | §4: lattice minimum `μ ≥ K_D` (common pole depth) | Correct | Written, refereed | §3.2; 6,628 lattice vectors |
| 23 | §4: `|A_p|` equals the common pole depth on the other axis at odd `p`; exact dyadic term | Correct | Written, refereed | §3.3; exact on 3,202 incidences |
| 24 | §4: real term `|A_∞| < ½ log(6m/S)` | Correct | Written, refereed; Lean for the algebra (`secant_product`, `secant_positive_bound`) | §3.4; smallest slack 0.0039 |
| 25 | §2: formal-group facts as used | Correct | External (Silverman) | remark (b2) |
| 26 | §2: parity of every exact relation | Correct | Written, refereed | by hand; L1 (6,276 points) |
| 27 | §2: no relation of shape `(1,1,2)`, every placement and sign | Correct | Written, refereed; Lean at the current head (`no_group_progression`) | by hand; L6 (1,154 pairs); Lean file re-elaborated |
| 28 | §2: rows of norm ≤ 2 are `(0,1,1)` or `(1,1,2)`; `(0,1,1)` impossible | Correct | Lean (`norm_two_shapes`, `no_unit_pair_axis`) | R1; statements printed |
| 29 | §2: cusp parameter adds modulo `p^{2v_p(D)}` (`2^{2v_2(D)+1}` at 2) | Correct | Written, refereed | by hand; L2 (21,021 cases). Not used by the theorem |
| 30 | §2: `z(P_i − P_0) ≡ iS/(2y_0)`; `p^s ∣ C`, `2^{s−1} ∣ C`, or the `Δ` version | Correct | Written, refereed | by hand; L3, L4, L5, L5b (genuine relations). Not used by the theorem |
| 31 | §3: dependency table and labels | Accurate, with remarks (b1), (b2), (c2), (c3) | – | §5 |
| 32 | §3: a relation on one axis has norm at least five | Correct | Written, refereed | by hand; R2 by two routes, R3, R4. Not used by the theorem |
| 33 | §3: class floor `μ ≥ f(n)` and estimate (7) | Correct | Written, refereed (read once, lower priority) | by hand; L7 (1,041 doubles), R5. Not used by the theorem |
| 34 | Conclusion: joint Gaussian rank ≥ 4 for distinct classes; ≥ 5 with Heard | Correct; Heard optional | Written, refereed; External for Heard | §6 |
| 35 | "Does not decide existence"; open sector | Present, accurate | – | §6 |
| 36 | §5: one singular axis gives `K_opp > 0.23 L` for `e ≥ 65` | Correct | Written, refereed | G1–G10 exact |
| 37 | §5: nothing else claimed as proved | Confirmed | – | §7 |

## 0. What was done

| Script | Content | Output |
|---|---|---|
| [`constants_check.py`](constants_check.py) | every scalar claim of §1 and §5, written from the text; logarithm comparisons as integer powers; direct search for boards with `e < 400` by two enumerators | [`constants_check.out`](constants_check.out) |
| [`heights.gp`](heights.gp) | §4 on genuine points: height comparison, mark bounds, coupling identity prime by prime, polarisation against PARI, real term, pair bound, lattice minimum | [`heights.out`](heights.out) |
| [`local.gp`](local.gp) | §2 on genuine points, exact: parity, cusp additivity, depth of multiples, secant congruence, coefficient tests on genuine relations, `(1,1,2)`; class floor of §3 | [`local.out`](local.out) |
| [`rows_check.py`](rows_check.py) | rows of norm ≤ 2 and ≤ 4 by brute force and by the text's cases; the character `χ_12`; points of order three; identities of (7) | [`rows_check.out`](rows_check.out) |
| [`weak.gp`](weak.gp) | search for three rational points with abscissae in progression | [`weak.out`](weak.out) |
| [`LeanCheck.lean`](LeanCheck.lean) | prints statements and axioms of the Lean declarations the text names | [`LeanCheck.out`](LeanCheck.out), [`LeanReelaborate.out`](LeanReelaborate.out) |

All scripts report `ALL PASS`. The authors' `theorem_constants.py` also runs and prints the fractions quoted in
the text.

**Test data.** Two nonzero doubles on one `E_n` give, after scaling by the rational gcd of their abscissae and
`n`, two full parallel lines of a board: six integer squares `M_P ± D, M_P, M_Q ± D, M_Q` with coprime roots.
I keep the pairs with `M_P`, `M_Q` odd, which is the shape of a primitive board. The opposite depth `K_S` is
defined by gcds alone, so the third line is not needed to test anything about one pair. 616 pairs on 25 classes
gave 169 such boards; with the two full lines of Bremner's seven-square example that makes 170. Ten of the pairs
satisfy a genuine integer relation.

**Normalisation.** PARI's `ellheight` is twice the theorem's `ĥ`; `ellheight(E,P,Q)` is then `2⟨P,Q⟩`. Both
are calibrated at the top of `heights.out` instead of trusted.

## 1. §1(a): the centre floor and the threshold

**Count.** `r_2(e²) = 4∏_{p≡1(4)}(2v_p(e)+1)`. Four solutions lie on the axes, none on the diagonals, and the
rest fall into orbits of eight under signs and exchange. Each orbit has one member with `X > Y > 0`. The text's
argument through unique factorisation in `Z[i]` is complete: the Euclidean step, the inert and split primes,
the single axis class and the absence of other self-conjugate classes are all there.

**Four offsets.** An opposite pair `a² < b²` has `a ≡ b (mod 2)`, so `X = (a+b)/2 > Y = (b−a)/2 > 0` are
integers with `X² + Y² = e²` and offset `2XY`. Distinctness of `D, S, D+S, |D−S|`: `D = S` identifies cell
`(1,−1)` with the centre; `|D−S| = D` or `S` means `S = 2D` or `D = 2S`, which identifies `(1,−1)` with `(0,1)`
or `(−1,1)` with `(1,0)`; the rest is positivity. Four pairs force `∏(2v_p+1) ≥ 9`: two split primes or a
fourth power. The least such `e` is `5·13 = 65` (`5^4 = 625`).

**Sharpness.** `65` has exactly the four representations `(63,16), (60,25), (56,33), (52,39)`. Their offsets
`2016, 3000, 3696, 4056` admit no step pair, so the floor is necessary, not sufficient, as the text says.
A direct search from the definitions and a search through the representation count agree for every `e < 400`
(A5, A6): no board.

**Threshold.** I checked each of the following by an exact comparison of integers.

- `H(24) < 11091/10000` is `2^10000 < 24^2182`. `β(24) < 19/125` is
  `6^750 · 24^1044 < 2^1250 · 23^750 · 47^375`. The margins are small (`1.10905` against `1.1091`, `0.151984`
  against `0.152`) but strict.
- `β = 1/8 + c(e)/L` with `c` positive and decreasing: the limit of `c` is `¼ log 6 − (13/24) log 2 > 0`, which
  is `6^6 > 2^13`. So both caps hold for all `e ≥ 24`. As a redundancy C7 confirms them one by one for
  `24 ≤ e ≤ 3000`.
- First test, `K_opp/L ≤ 9/50`: `u = 19/100`, vertex `(19/100, 7009/10000, 11091/10000)` in increasing order,
  value `22269801/10^10 > 0`. The test is monotone in the depth: `u` falls and `b` rises with it, so the value
  at `9/50` covers the interval (D10 confirms on a grid).
- Second test: the box is `x ≤ h_i ≤ H`, trace at least `2 + x`, pair bound `B + x/2`, on the axis opposite
  the lesser depth. I checked the three inputs: the diagonal bound uses `K_own ≥ min`, the trace uses
  `K_own ≥ min`, the pair bound uses the lesser depth itself. The vertex is `(x, 2−H, H)` because
  `x ≤ x_1 < 2−H < H`. The subtracted cubic has coefficients
  `103968/1953125, 6194/15625, 22/25, 1/2`, all positive, so `F` is concave on `x ≥ 0`. The endpoint values are
  the fractions printed.
- `4H² < 27x_1²`: the coefficient bound is `2H/(√3 x_1) = 2.99995 < 3`. This is the tightest number in the
  proof. It is exact.

**Whole range.** The argument is uniform in `e ≥ 24`: `e` enters only through the two caps, and a larger cap
only weakens the test. So there is no endpoint issue in `e`. Independently, F2 runs the two tests with the
uncapped `H(e)`, `β(e)` at every `24 ≤ e ≤ 4000` and at `10^4, …, 10^12`: every depth in `[0, 2H/(3√3)]` is
excluded by one of the two tests. The margin is `1.4·10^-4` at `e = 24` and `2.7·10^-2` at `e = 65`.

**The sentence on `e ≤ 23`.** With both tests available at every depth, the argument first closes at `e = 24`
(F1). The text proves less than that and says so: it shows that the second test fails at the target depth for
`3 ≤ e ≤ 23`. That is a statement about this test, it is not used, and it is correct.

## 2. §1(b): ranks zero, one and two

- **Doubles are not torsion.** For any rational `R` with `2R ≠ O`, the reduced `X(2R)` has odd numerator and
  even denominator. So `h(X) ≥ log 2` for every nonzero double, and the comparison of §4 gives
  `ĥ ≥ ½ log 2 > 0`. The argument is complete. A double cannot be 2-torsion either, since `X ∈ {0, ±1}` fails
  the parity condition.
- **Torsion-free.** The group generated by the marks lies in `2E_D(Q)`. Every nonzero element is a nonzero
  double, hence of positive height.
- **Rank zero.** Each mark is a finite point, so the group is nonzero and torsion-free.
- **Coincident marks.** `P_i = ±P_j` forces equal abscissae, excluded by `S ≠ 0`. No cross-axis comparison is
  made anywhere, so coincident twist classes need no care.
- **Rank one.** The group is `Z·R`. `R` is a nonzero element of the marked lattice, so `ĥ(R) ≥ K > x_1 L` by
  the lattice minimum of §4. Then `n_i² x_1 L < n_i² ĥ(R) = h_i < HL` gives `n_i² < 2.60`, so `n_i = ±1` and two
  marks share an abscissa. This is a proof, with the same input as rank two.
- **Rank two.** Hermite's bound `A ≥ (√3/2) μ` is proved in the text. The three minors of the coefficient
  matrix, divided by their gcd, are the primitive relation, and each is at most `|P_i||P_j|/A < HL/A`. With
  `μ ≥ K > x_1 L` this is below 3. The relation is exact, not only modulo torsion, because the group is
  torsion-free. See remark (b1) on the Euclidean structure.
- **Every combination.** `(0,·)` does not occur. `(1,·)` and `(2,·)` with the other axis of rank at most two:
  both Gram matrices are singular, both depths exceed `x_1 L`, and either axis alone gives the contradiction.

## 3. §4: the height machinery

### 3.1 Comparison

With `X = A/B` in lowest terms the duplication is `[(A²+B²)² : 4AB(A²−B²)]`. No odd prime divides both forms.
The common power of 2 is 4 when `A`, `B` are odd (`A²+B² ≡ 2 mod 8`, `8 ∣ A²−B²`) and 1 otherwise; the reduced
output is odd over even. So from a nonzero double onward the forms are never cancelled, and
`(A²+B²)² ± 4AB(A²−B²) = (A² ± 2AB − B²)²` shows the first form is the larger. Hence
`h(X(2R)) = 4h(X(R)) + 2 log(1+w²)` and the telescoped identity `ĥ = ½h(X) + ξ` with `0 ≤ ξ ≤ (log 2)/3`.

Numerically the identity holds to `2.6·10^-68` on 155 doubles, with `ξ ∈ [2.7·10^-6, 0.1733]`. The control
point `(45,300)` on `E_5` has `X = 9/1`, both odd, and misses the identity by exactly `−(log 2)/4`, so the test
is able to fail.

### 3.2 The first three lines of (1)

- `h_i ≥ ½ log(M_i/g_i)` is the comparison with `ξ ≥ 0`. `K_D ≤ ½ log(D/g_i) < ½ log(M_i/g_i)`.
- Upper bound: `(A²+B²)² + 4AB(A²−B²) = (A+B)^4 − 4AB²(A+2B) < (A+B)^4` when `A > B > 0`, and every doubled
  abscissa stays above 1. So `4^{-ℓ} log(A_ℓ+B_ℓ)` decreases, strictly at the first step, and
  `h_i < ½ log((M_i+D)/g_i) < ½ log 2m`.
- Lattice minimum: on `Y² = X³ − X` over `Q_p(√D)` a pole has `v(X) = −2k`, `v(Y) = −3k`, `v(τ) = k`, and the
  points of depth at least `k > 0` form a subgroup. A nonzero combination `R` of the marks therefore has pole
  depth at least the common depth at every prime. Summing, `½h(X(R)) ≥ K_D`, and `R` is a double.
  `Σ_p min_i` equals `K_D` because the contents are pairwise coprime.
- Trace: sum the three lower bounds; `M_- > D`, `M_0 = m`, `M_+ > m`.
- Crossing: `g_i³ ∏_j g'_j ∣ M_i(M_i² − D²)`, hence `(M_i/g_i)³ ≥ S e^{−2K_S}`.

### 3.3 The finite coupling

`2⟨P,Q⟩ = ½(ĥ(P+Q) − ĥ(P−Q))`, and `P ± Q` are nonzero doubles, so
`2⟨P,Q⟩ = Σ_v A_v + (ξ(P+Q) − ξ(P−Q))/2`, the last term at most `(log 2)/6` in absolute value.

For two poles of equal depth `k`, `τ^{-2} = X − 1/X` gives
`v(X_P − X_Q) = v(τ_P − τ_Q) + v(τ_P + τ_Q) − 4k`, and the formal law is `(z_1+z_2)·unit`, so the two
valuations on the right are the depths of `P ∓ Q`. I checked each case with `X_P − X_Q = (i−j)S/D`.

| Case | Input | Output depths | `|A_p|/log p` | Opposite common depth |
|---|---|---|---|---|
| `p ∣ D`, `p ∣ S` | both poles of depth `d/2` | sum `s+d`, smaller `d/2` (as `2τ_P` has depth `d/2`) | `s/2` | `s/2`, all `N_j` units |
| `p ∣ D`, `p ∤ S`, unit middles | both poles of depth `d/2` | sum `d`, both `d/2` | 0 | 0 |
| same, one nonunit middle | unequal depths, or pole plus integral point | equal | 0 | 0 |
| `p ∤ D`, `p ∣ S`, `l = 0` | integral, unit ordinates | `s` and 0 | `s/2` | `s/2` |
| same, `0 < l < s` | simple root, ordinates of valuation `l/2` | `s − l/2` and `l/2` | `(s−l)/2` | `(s−l)/2` |
| same, `l ≥ s` | both ordinate differences `s/2` | `s/2` and `s/2` | 0 | 0 |
| `p ∤ DS` | integral, unit difference | 0 and 0 | 0 | 0 |
| `p = 2` | poles of depth `d/2`, parameter ratio an odd unit | `d/2+1` and `s + d/2 + v_2(i−j) − 1` | `(s − 2 + v_2(i−j))/2` | `s/2` |

In the case `l = 0` the factor `X_P² + X_PX_Q + X_Q² − 1` need not be a unit, and the text does not claim it:
it only uses that one ordinate difference is a unit. All rows are correct. The sum is
`K_S − (1 − ½v_2(i−j)) log 2 ≤ K_S − ½ log 2`.

`heights.gp` computes `P ± Q` exactly and compares the valuations of `X(P ± Q)` with the right-hand column at
every prime of `D·S`: 143 incidences with `p ∣ D, S`; 1,344 with `p ∣ D` only (257, 155, 932 in the three
sub-cases); 1,545 with `p ∣ S` only (1,428, 9, 108); 170 at the prime 2. No mismatch. The depth read with the
centre at `M_P`, at `M_Q`, or at the midpoint is the same, as it must be: it depends only on `m mod S`. The
polarisation identity agrees with PARI to `1.3·10^-68`.

### 3.4 The real term and the pair bound

`X(P ± Q) = (B ∓ C)/δ²` and `B² − C² = δ²(uv+1)²`; both points lie on the component `X ≥ 1`. So
`|A_∞| = ½ log((B+C)/(|δ|(uv+1))) ≤ ½ log(2(u+v)/|δ|) ≤ ½ log(2(2m+S)/S) < ½ log(6m/S)`, the last because
`S < m`. Adding the three parts and halving gives the fourth line of (1).

On the 170 boards the bound holds with smallest slack `0.080`; the largest ratio of `|⟨P,Q⟩|` to the bound is
`0.9968`. So the pair bound has almost no room in general. That is not needed, but it shows the test is not
vacuous.

### 3.5 What could not be tested

Three marks on one axis with abscissae in progression are a magic square of squares when they are doubles. I
looked for three rational points with abscissae in progression and `x > n` on 63 classes, doubles or not:
672,709 pairs, none found. So the trace bound and the Gram step were tested only through their parts: the
per-mark bounds on genuine marks, and the linear algebra on random matrices.

## 4. §2: local arguments

- **Formal-group facts.** `F = z_1 + z_2 + z_1z_2A` from `F(z,0) = z`; divisibility by `z_1 + z_2` from
  `F(z,−z) = 0`, with quotient of constant term 1; `[p]z = pz + O(z³)` by oddness. All correct for an integral
  Weierstrass equation with `a_1 = a_3 = 0`, over any finite extension.
- **Parity.** On `y'² = x'³ − (D/4)²x'` every mark has `v_2(z') = 1`. Level one modulo level two is `Z/2`, so
  the coefficient sum of an exact relation is even, for any ordinate signs. L1 confirms on 6,276 combinations
  `aP + bQ`: `v_2(z') = 1` exactly when `a + b` is odd.
- **`(1,1,2)`.** After sign changes the points are `P − Q, P, P + Q` with `P` the mark of coefficient two.
  `u = x(P)` is a cell, a square prime to 3; `v = x(Q)` is a nonzero rational square; `v_3(D/u) ≥ 1`. I checked
  the two chord formulas and `J² = 4(1−k²)r(r²−k²)`. Middle at `P`: `r(3−k²) = 1+k²`, valuations
  `v_3(r)+1` against 0. Middle at an endpoint: `[r(3−k²) − (1+k²)]² = 36(1−k²)r(r²−k²)`; for `v_3(r) ≥ 0` a
  unit against a multiple of 9; for `v_3(r) = h ≤ −2` valuations `2h+2` against `3h+2`. Since `v_3(r)` is even
  this covers everything. The three placements of the entry 2 are the three positions of the middle abscissa,
  and the signs are absorbed in the first sentence. L6 found no progression among 1,154 ordered pairs of
  doubles.
- **`(0,1,1)`.** Two marks equal up to sign share an abscissa.
- **Completeness.** By brute force over all 124 nonzero rows with entries in `[−2,2]`: the primitive ones with
  even sum (36 rows) have shape `(0,1,1)` or `(1,1,2)`, and all three placements occur (R1).
- **Cusp parameter.** The cubic in `t`, the sum of roots and the integrality of the slope are correct. L2
  confirms additivity modulo `p^{2v_p(D)}` and `2^{2v_2(D)+1}` on 21,021 cases, including models that are not
  minimal. The text's "modulo 64 at two" is weaker than what it proves (`2^7` on a board).
- **Sum and endpoint difference.** `z(T_i) = ℓ_i^{-1}(1 + O(p^{2r_0}))` and the two congruences are correct,
  including the loss of `s − 2` digits at 2 (L4, 2,328 cases). The depth of `[C]P_0` is `v_p(C)` (L3, 2,924
  cases). On 77 genuine relations between two marks the conclusions hold and are attained: `2^{s−1} ∣ C` with
  `C = 4, s = 3` and `C = 8, s = 4`; `3 ∣ C` and `5 ∣ C` with `s = 1` (L5, L5b; 124 shared-prime tests).

The theorem uses only parity, `(0,1,1)` and `(1,1,2)` from this section.

## 5. §3: dependencies and the two one-axis facts

**Labels "Lean".** I loaded the compiled library, printed each statement, and re-elaborated the source files.
All use only `propext`, `Classical.choice`, `Quot.sound`; no `sorry`, no compiler trust.

| Text | Declaration | States what the text says? |
|---|---|---|
| `gcd(g_i, g'_j) = 1` and crossing divisibility | `crossing_content` | Yes |
| Halving | `congruent_tangent` | Yes: curve equation, tangent slope `a+b+c`, abscissa of the double, ordinate `abc` |
| Duplication | `doubling_gcd_and_parity`, `doubling_sup_norm`, `doubling_sum` | Yes |
| Chord | `secant_product`, `secant_positive_bound` | Yes |
| Floor `e > 64` | `center_floor_64 : ∀ B : Board, 64 < B.e.natAbs` | Yes. `Board` asks for nine distinct positive squares `e² + iS + jD`; primitivity is not assumed |
| Splitting of short rows, unit pair | `norm_two_shapes`, `no_unit_pair_axis` | Yes |
| Norm-two assembly "assumes named height, parity and progression inputs" | `no_board_22_short_kernel` | Yes, for ranks `(2,2)` only, as the text says |

**Labels "external".** Silverman VIII.9.3 is the Néron–Tate theorem (quadratic form; zero exactly on torsion).
VII.2.1 is the reduction sequence, VII.2.2 the identification of the kernel with the formal group. These are
the right statements, with remarks (b1) and (b2). I had no copy of the book at hand; the numbering is from
memory and from secondary citations.

**Anything used but not listed?** Unique factorisation in `Z[i]` and the planar lattice reduction are proved
inline. The only inputs not covered by the cited statements are the two points of (b1) and (b2).

**Not needed for the theorem: confirmed.** The proof uses §1, §4, and from §2 parity and the two shapes. The
norm-five lemma and estimate (7) enter nowhere.

**Norm at least five.** Correct. The Pythagorean parametrisation, `χ_12(y_i) = χ_12(d_i)`, the reduction at a
prime of `d_i` on `E_U` (smooth because `gcd(X,U) = 1`), the cusp having only elements of order `p ≥ 5`, the
3-division polynomial `3X⁴ − 6U²X² − U⁴`, `(U²+3X²)² = 12X⁴` and reciprocity are all right (R3 on 188
progressions, R4 on 1,280 curves with a point of order three). The finite part was enumerated twice: by brute
force over all rows with entries in `[−4,4]` and all values of the unknown characters, and by the text's eight
shapes (R2). Nothing of norm at most four survives; seven shapes survive at norm five. The statement holds for
any exact primitive relation, so it does not need the rank to be exactly two.

**Class floor and (7).** `B_1 = 4n(j/g)² ≥ b_n` in each parity case, `A_1 ≥ B_1 + 1`, no cancellation at the
second step, hence `ĥ(2R) ≥ f(n)`. L7 confirms on 1,041 doubles with `n < 700`; the floor is nearly attained at
`n = 210` (ratio `1.00004`, the progression `1, 29², 41²`). The Cauchy–Binet step, `W < 3ρ²`, the four
orientations with product `S_D/4`, the zero-sum case through affine collinearity, and the final display are
correct deductions (R5). I read this part once and with lower priority.

## 6. Conclusion and corollaries

- The three-line assembly is correct: primitive board, `e ≥ 65 ≥ 24`, both depths large, then a coincident
  pair or a row of norm two, both excluded. Scaling back preserves ranks.
- **Gaussian rank.** For distinct step classes the six normalised marks are real, so complex conjugation
  splits a Gaussian relation `U + [i]V = 0` into `2U = 2V = 0`. The field `Q(√D, √S)` is biquadratic: neither
  class is trivial, since a square class would make the marks torsion. The automorphism that negates `√D` only
  gives `2U_D` torsion, hence `U_D = 0` in a torsion-free group. So the rank is the sum, at least `3 + 1 = 4`.
- **Heard.** His Theorem 1.1 says each axial triple generates a subgroup of rank at least two. With it the sum
  is at least 5. It is a third-party working paper, not peer reviewed, and its Lean file assumes a published
  primitive-divisor theorem. The text calls it a working paper and uses it only in this one sentence. I read
  its stated result, not its proof. Nothing else depends on it.
- **Scope.** "The theorem does not decide the existence" is there, and the open sector is named. The remark in
  §1(b) that rank at least two on each axis does not follow is also correct and needed.

## 7. §5

The only proved statement is the inequality `K_opp > 0.23 L` from one singular axis at `e ≥ 65`. I checked
every step: `t < 1/6` from `65 > 2^6`; the step bound with `147/100`; the factor `19/4`; the affine caps
`b = 6/25 + (17/600)t`, `u = 13/75 + (49/200)t`; the vertex order at both ends; and the four Bernstein
coefficients, which I obtained by interpolation rather than by the authors' expansion. The rest of the section
describes what is missing and proposes a test. It claims nothing. The count 20,349 is the one reproduced by the
earlier audit; I did not rerun it.

## 8. Findings

### (a) Clear defects

None.

### (b) Fixable gaps (citations; one line each; correctness unaffected)

1. **Positive definiteness on the real span.** The rank-two step treats the marked lattice as a Euclidean
   lattice (shortest vector, covolume). Theorem VIII.9.3 gives a quadratic form that vanishes only on torsion;
   that alone allows a degenerate form on `Z²`. Either cite Proposition VIII.9.6 (positive definite on
   `E(Q) ⊗ R`), or add: the form is at least `½ log 2` on every nonzero lattice vector, and a semidefinite form
   with a positive lower bound on a lattice is definite.
2. **Formal group on models that are not minimal.** Silverman states VII.2.2 for a minimal equation. The text
   applies it to `E_D` with `p² ∣ D`, to the model scaled by 4, and to `Y² = X³ − X` over the ramified field
   `Q_2(√D)`. The proof of VII.2.2 uses only integral coefficients, and the text's own phrase "on an integral
   Weierstrass equation" is the right generality; say so, and add IV §3 for the filtration by depth. The
   numerical tests of §4 above include models that are not minimal.

### (c) Weak concerns (presentation and labels)

1. **Not self-contained as written.** §1 opens with "Both remarks hold" without stating the remarks. The text
   refers to "the audit", "Part 3" and "(7)", which are not in the file. The theorem is stated in §4, after
   §1–§3 have used it, and §4 also holds the estimates that §1 quotes. A reader with only this file can follow
   the proof, but must reorder it.
2. **"Refereed here"** in the dependency table does not say which report. At the reviewed commit the file was
   marked as not yet re-refereed.
3. **Links and Lean scope.** The link "Norm-two kernel assembly" pointed to a file that did not exist at the
   reviewed commit; it exists at the current head. There the library proves the `(1,1,2)` obstruction
   (`no_group_progression`), so its assembly needs two named inputs, not three. The text errs on the safe side.
4. **Overloaded letters.** `e` is the central root but `e^{23/50}` reads as Euler's number (it is the central
   root). `T` is the step bound and the trace bound; `H`, `B`, `C` each have two meanings.

### (d) Optional

1. The comparison of §4 holds for every rational point whose reduced `X` has numerator and denominator of
   opposite parity, not only for doubles; with both odd the defect is exactly `−(log 2)/4`.
2. The coupling identity is a statement about two parallel lines of squares and depends on the centre only
   modulo `S`. Stating it that way makes it testable, as done here.
3. Rank one needs only `K > (H/4) L`, about `0.28 L`; the proof has more than it uses there.
4. "Modulo 64 at two" can read "modulo 128".

## 9. What I did not check

- Silverman's text itself (no copy at hand): section and statement numbers are from memory and secondary
  citations.
- Heard's proof and Lean file: only the stated theorem.
- The sieves at 40 and 74, the centre search to `2^18` and beyond 64, the covers and counts quoted in §5: not
  rerun; the theorem does not use them.
- Lean: I re-elaborated six source files against the existing compiled dependencies. I did not rebuild the
  dependencies or Mathlib.
- A three-mark configuration: none exists to test (§3.5).
- Estimate (7) and the class floor were read once.
- The monotonicity of `H(e)`, `β(e)` and the sentence on `e ≤ 23` rest on the written argument; the scans are
  floating point.

## 10. Reproduction

From this folder, with Python 3 and PARI/GP 2.17 (`gp`):

```bash
python3 constants_check.py > constants_check.out      # about 35 seconds
python3 rows_check.py      > rows_check.out           # about 15 seconds
gp -q heights.gp           > heights.out              # about 2 seconds
gp -q local.gp             > local.out                # about 10 seconds
gp -q weak.gp              > weak.out                 # about 10 seconds
```

From the repository root, with the pinned toolchain and the compiled library (peak memory about 2.5 GB, one
process at a time):

```bash
lake env lean -j1 -M 2500 reviews/squares-theorem/LeanCheck.lean
for f in SquaresRankTwo/SmallCenterFloor SquaresRankTwo/ShortRows SquaresRankTwo/AssemblyShortKernel \
         SquaresRankTwo/Progression SquaresDuplication Squares; do
  lake env lean -j1 -M 2500 "EffectiveHeights/$f.lean" || echo "FAILED $f"
done
```

## Statements safe to put in the README

1. **In any 3×3 magic square of nine distinct integer squares, at least one of the two axial triples of marks
   is independent over Z; equivalently the two marked ranks are not both at most two.** Written proof,
   independently refereed. No computer search, no sieve, no unpublished input. External inputs: the
   Néron–Tate theorem with positive definiteness, and the formal group and reduction sequence of an integral
   Weierstrass equation (Silverman). Parts are Lean-verified: the centre floor `e > 64`, the halving,
   duplication and chord identities, the list of rows of norm two, the unit-pair exclusion and, at the current
   head, the `(1,1,2)` exclusion. The Lean assembly covers ranks `(2,2)` only and is Lean-verified modulo named
   hypotheses.
2. **This does not decide whether a magic square of squares exists.** A board with one axis of rank two and the
   other of rank three, and a board with both of rank three, are not excluded. Open.
3. **A magic square of nine distinct squares has central root at least 65**, because it needs four
   representations of `e²` as a sum of two positive squares; 65 has exactly four and no board. Written proof,
   refereed; `e > 64` is also Lean-verified.
4. **Coupling identity.** For two marks on one axis of a primitive board, the finite part of `2⟨P_i,P_j⟩` has
   absolute value `K_opp − (1 − ½v_2(i−j)) log 2` when summed in absolute value prime by prime, where `K_opp`
   is the common pole depth of the other axis. Written proof, refereed; checked exactly on 170 pairs of full
   lines (3,202 prime incidences).
5. **If both Gram matrices are singular, both depths exceed `0.4269 log e`; the scalar argument closes for
   every `e ≥ 24`.** Written proof, refereed; constants exact.
6. **One singular axis forces the opposite depth above `0.23 log e`.** Written proof, refereed (for `e ≥ 65`).
7. **On any one axis, an exact primitive relation among the three marks has a coefficient of absolute value at
   least five.** Written proof, refereed here once; the finite part enumerated by two independent routes.
8. **Shared-prime estimate (7) and the class floor `μ ≥ f(n)`.** Written proof, refereed here once with lower
   priority; the floor checked numerically on 1,041 doubles and nearly attained at `n = 210`.
9. **For distinct step classes the joint Gaussian rank is at least four.** Written proof, refereed. "At least
   five" is conditional on Heard's Theorem 1.1, a third-party working paper that was not replayed.
