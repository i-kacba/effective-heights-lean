# Referee report: one axis of rank two, and the sieve-free exclusion of two

Under review: [`squares/effective/PART3.md`](../../squares/effective/PART3.md) with `one_axis_constants.py`,
`single_axis.py` and `single-axis-74.csv.gz`, at commit `a19e230`.

**State of the checks.** Every computation named in this report had finished before the verdict was written.
This report supersedes §5 of [`REVIEW.md`](REVIEW.md), which was a first reading of one paragraph.

## Verdict

**I could not break it. The two-axis corollary is correct, and with it the exclusion of the sector with both
axes of rank two has a proof whose only computational input is the centre floor `e > 2^18`.** No sieve, no
result of the earlier attack and no anomalous-locus analysis enters. Coincident twist classes and anomalous
points need no separate treatment, because every step is a statement about one primitive board (heights, gcds
and one Gram matrix at a time) and no cross-axis pairing is ever used.

1. **Section 1** (one axis of rank two forces `K_opp > 0.23 log e`): correct. Every constant was recomputed
   exactly; the four Bernstein coefficients are the fractions printed. The margin is `0.3%`, by choice of the
   constant `0.23`; the corollary does not depend on it.
2. **Two-axis corollary**: correct. The iteration is valid, each step uses only the previous conclusion and the
   standing inputs, and the three rational tests close strictly. The list of primitive profiles of norm at most
   2 is complete (12 up to reversal) and each is excluded by a proof: 8 by parity, 2 because two marks would
   coincide, 2 by the 3-adic group-progression argument.
3. **Thinness and the ten covers**: the covers and the irreducibility argument are correct.
4. **Single-axis sieve**: I replayed the whole table, not a sample, with my own implementation. All 176,213
   rows agree (preliminary reason, first prime, or survival); 20,349 survivors.

No clear defect. Two things the report does not say, both checked here and both in its favour (§2.4):

- **The centre floor is not needed either.** With re-optimised constants the same argument closes for every
  `e ≥ 65`, and `e ≥ 65` is elementary (a board needs four distinct offsets). An exact certificate is in
  [`part3_check.py`](part3_check.py), part G.
- **Heard's theorem is not needed for the corollary "some axis has three independent marks".** Once both
  depths exceed `(2/5) log e`, an axis of rank one is impossible for the same reason as an axis of rank two.

| Statement of `PART3.md` | Level after this report |
|---|---|
| §1: an axis of rank ≤ 2 forces `K_opp > (23/100) log e` | **Refereed** |
| §1: both axes of rank ≤ 2 force `K_D, K_S > (2/5) log e`, hence no such board | **Refereed**; inputs: Gram formula (refereed), `e > 2^18` (exact computation, reproduced by two referees), the `(1,1,2)` exclusion (written; checked by two referees) |
| §2: coefficient inequality (6), `F_T ≥ b_n`, `G_S ⪰ (L/10) I` when `K_D ≤ L/20` | **Refereed** |
| §2: inequality (7) and the support statements | Correct deductions from **Prior** estimates of the earlier attack; conditional on them |
| §2: "unbounded norms in a relaxed model" | Read; arithmetic of the example spot-checked; not refereed |
| §3: the rank-drop locus of an axis lies in the images of ten geometrically irreducible covers of degree nine; thin | **Refereed** |
| §4: single-axis sieve, 20,349 of 176,213 | **Exact computation, reproduced in full by an independent implementation** |
| §4: "a rank-two axis has norm at least five" | Conditional on two **Prior** exclusions; without them: norm at least three |
| §5: counting | Not refereed |

## 0. What was done

| Script | Content | Output |
|---|---|---|
| [`part3_check.py`](part3_check.py) | all scalar inequalities in exact rational arithmetic; the vertex rule and the spectral test on random data; the list of profiles of norm ≤ 2; how much of the centre floor is needed; an exact version for `e ≥ 65` | [`part3_check.out`](part3_check.out) |
| [`part3_links.gp`](part3_links.gp) | (1), (3), the pair bound and the crossing inequality on boards with two full parallel lines; the Gram bound and the rank test (4) on genuine triples of rank ≤ 2; parity; the step bound; the `(1,1,2)` argument on genuine relations | [`part3_links.out`](part3_links.out) |
| [`part3_covers.gp`](part3_covers.gp) | the thirteen division classes over three finite fields | [`part3_covers.out`](part3_covers.out) |
| [`part3_single_axis.py`](part3_single_axis.py) | replay of the single-axis table with [`second_sieve.py`](second_sieve.py) | [`part3_single_axis.out`](part3_single_axis.out) |

The report's own `one_axis_constants.py` was read and run
([`part3_author_constants.out`](part3_author_constants.out)); its three bootstrap values equal mine.

Notation as in the report: board `m + iS + jD`, `m = e²`, `L = log e`, `t = (log 2)/L`, marks `P_i` on the
`D`-axis with abscissae `M_i = m + iS` and heights `h_i`, contents `g_i = gcd(D, M_i)`, `g'_j = gcd(S, m + jD)`,
`K_D = ½ log(D/∏g_i)`, `K_S = ½ log(S/∏g'_j)`.

## 1. Section 1: one axis of rank two

### 1.1 The inputs, re-derived

| Input | Derivation | Verdict |
|---|---|---|
| (1) `|⟨P_i,P_j⟩| ≤ K_S/2 + ¼ log(6m/S) − (1/6) log 2` | The bound (d) of my first report before `S` is replaced by `e^{3/2}`: finite mass `≤ K_S − ½ log 2`, real term `≤ ½ log(6m/S)`, remainder `≤ (log 2)/6`, all halved | Correct |
| `h_i ≥ ½ log(M_i/g_i)`, `h_i < L + ½ log 2` | Height comparison for doubles, zero error from below; `M_i + D < 2m` | Correct |
| (2) `Σ h_i ≥ K_D + ½ log(M_-M_0M_+/D) > 2L + K_D` | Sum of the three lower bounds with `∏ g_i = D e^{−2K_D}`; then `M_- > D`, `M_0 = m`, `M_+ > m` | Correct |
| Crossing: `∏_j g'_j ≤ M_i(M_i² − D²)/g_i³` | `g_i g'_j` divides the cell `C_ij`, so `g'_j ≤ C_ij/g_i`; multiply over `j` | Correct |
| (3) `h_i ≥ (log S − 2K_S − log(1 − (D/M_i)²))/6 ≥ (log S − 2K_S)/6` | `(M_i/g_i)³ ≥ ∏_j g'_j / (1 − (D/M_i)²)` and `∏_j g'_j = S e^{−2K_S}` | Correct |
| Pair bound `h_i + h_j ≥ K_D + ½ log(M_iM_j/D)` | `g_ig_j ≤ ∏ g = D e^{−2K_D}` | Correct (not used later) |
| Step bound `log S, log D > (3/2)L + (149/100) log 2` for `e > 2^18` | `X² + Y² = e²`, step `2XY`, `X ≤ e − 1`, so `Y² ≥ 2e − 1`; `4z(e² − z)` increases on `[0, e²/2]`; squared step `≥ 4(2e−1)(e−1)²` | Correct. The bound `4(2e−1)(e−1)²` is attained (159 times in test P3); the constant `2^{149/50}` already holds for `e ≥ 181` |
| Spectral test (4) | `v^TGv ≥ Σ (h_i + b)v_i² − b(Σ|v_i|)²` and Cauchy–Schwarz: `G` is positive definite when `b Σ (h_i + b)^{−1} < 1`, i.e. `h_1h_2h_3 > b²(h_1+h_2+h_3) + 2b³` | Correct, and sharp (value 1 on the hexagonal lattice) |
| Vertex rule | The reciprocal sum is convex and decreasing in each `h_i`. On `{u ≤ h_i ≤ H, Σ h_i ≥ T}` its maximum lies on `Σ h_i = T`, at a vertex; when `T − 2H < u` and `T − 2u > H` the vertices are the permutations of `(u, T − u − H, H)` | Correct |

The expression `b Σ (h_i + b)^{−1}` increases with `b` and decreases with each `h_i`, so an upper bound for
`b` and lower bounds for the `h_i` may be inserted. This monotonicity is what makes the argument legitimate.

### 1.2 The constants of step 1

Assume the `D`-axis has rank ≤ 2 and `K_S ≤ (23/100)L`. In units of `L`:

- `b ≤ 23/200 + ¼(½ + (log_2 6 − 149/100)t) − t/6 < 6/25 + (257/2400)t`, using `log_2 6 < 517/200`;
- `h_i ≥ (3/2 + (149/100)t − 46/100)/6 = 13/75 + (149/600)t`;
- `h_i < 1 + t/2`; `Σ h_i > 2`;
- the vertex conditions hold on `0 ≤ t ≤ 1/18`;
- the cubic `u v H − 2b²(1 + b)` has Bernstein coefficients
  `62/140625, 281/486000, 1462933/2799360000, 415610647/1612431360000` on `[0, 1/18]`: recomputed exactly,
  equal to the printed ones, all positive.

So the Gram matrix would be positive definite: `K_S > (23/100)L`. The relative margin at `t = 0` is `0.31%`.
With `1/5` in place of `23/100` it is `17%`.

### 1.3 Tests on genuine rational configurations

No rational configuration is known that satisfies all hypotheses of §1 at once: that would be a magic square
of squares with an axis of rank two. I therefore tested each inequality where its own hypotheses hold, and the
composite on genuine triples of rank at most two.

- **P1, boards with two full parallel lines** (two doubles on one twist; 908 pairs on 65 twists; 1,269
  primitive board-like readings; 2,538 marks). The crossing inequality holds in exact integers. (3) holds with
  smallest slack `9.3·10^{−5}`: it is nearly attained. The pair bound holds with smallest slack `0.0017`.
  (1) in the form with `6m/S` holds on the 480 readings with `m > S + D`; largest ratio `0.9995`.
- **P2, triples of rank ≤ 2.** 737 triples of doubles on one twist, of rank one or two (`|det G|` below
  `10^{−75}` relative), all of the same 2-adic depth as on a board. Each pair is read as two lines of a
  board with its own transverse step, and bounded by the Gram formula exactly as in (1). The pairwise bound
  holds (smallest slack `0.079`). The necessary condition (4), with `b` the largest of these bounds and the
  true heights, gives `b Σ (h_k + b)^{−1} ≥ 1.452`; with the lower bounds `½ log(M_k/g_k)` in place of the
  heights, `≥ 1.454`; with the exact pairings, `≥ 1.042` (sharp value 1). This is the closest available
  substitute for a rank-two axis: the three abscissae are not in arithmetic progression, so the three pairs do
  not share one transverse step.
- **P3**, 67,333 central progressions: squared step `≥ 4(2e−1)(e−1)²` in all.

## 2. The two-axis corollary

### 2.1 The iteration

Assume both axes have rank ≤ 2 (both Gram matrices singular).

- **Start.** §1 applied to each axis: `K_S > (23/100)L` and `K_D > (23/100)L`.
- **Step.** Suppose both depths exceed `xL`, and suppose `K_S ≤ yL`. On the `D`-axis: `h_i ≥ K_D > xL`,
  `Σ h_i > (2 + x)L`, `h_i < (37/36)L`, and `b ≤ y/2 + 1/8 + (257/2400)/18 < y/2 + 131/1000`. The vertex is
  `(x, 2 − 37/36, 37/36)`. If the test is strict the `D`-axis has rank three: contradiction, so `K_S > yL`,
  and by symmetry `K_D > yL`. The step uses the previous conclusion (both depths `> xL`) and nothing else
  that is not a standing input.
- **The three steps**, exact: `(0.23 → 0.30)`: `0.229823 > 0.220459`; `(0.30 → 0.35)`: `0.299769 > 0.272668`;
  `(0.35 → 0.40)`: `0.349730 > 0.329998`. The reciprocal sums are `0.98883, 0.97377, 0.98364`, the same
  fractions as in the report's script.
- **Coefficients.** `μ ≥ K > (2/5)L` and `h_i < (37/36)L` give
  `‖c‖_∞ < (2/√3)(37/36)/(2/5) = 2.967 < 3` for the primitive relation of an axis of rank two.

### 2.2 The profiles of norm at most two

Up to reversal of the axis there are 12 primitive profiles with entries in `{0, 1, 2}`
([`part3_check.out`](part3_check.out), part D):

| Profiles | Excluded by | Where the proof is |
|---|---|---|
| `(0,0,1)`, `(0,1,0)`, `(0,1,2)`, `(0,2,1)`, `(1,0,2)`, `(1,1,1)`, `(1,2,2)`, `(2,1,2)` | parity: the coefficient sum of any relation is even | proved below; `(1,1,1)` is also the public "collinear triples" note of MagicNumbers (see [`literature/novelty-squares/`](../../literature/novelty-squares/REPORT.md)) |
| `(0,1,1)`, `(1,0,1)` | two marks would be equal up to sign, but their abscissae differ | immediate |
| `(1,1,2)`, `(1,2,1)` | 3-adic group-progression argument | [`squares/effective/REPORT.md`](../../squares/effective/REPORT.md), "Three preliminary exclusions"; public MagicNumbers note "Group progression"; Lean in the earlier attack (`AxisRankProgression.lean`, not replayed); checked line by line in [`REVIEW.md`](REVIEW.md) §3.1 and in [`reviews/squares-effective/`](../squares-effective/REVIEW.md) §1 |

**Parity** (asserted in the report without proof; here is one). Put `x = 4x'`, `y = 8y'`. Since `8 | D`,
`y'² = x'³ − (D/4)²x'` is an integral Weierstrass equation over `Z_2`. A mark has `x` and `y` odd, so
`v_2(x') = −2`, `v_2(y') = −3`: it lies in the formal group at level 1 and not at level 2. The quotient of
level 1 by level 2 has two elements. Every mark maps to the non-zero one, so a relation `Σ c_iP_i = O` forces
`Σ c_i` even, for every choice of signs.

**The `(1,1,2)` argument on genuine data** (test P4). For 9,112 genuine relations `P − Q, P, P + Q` among
doubles on 25 twists, every ingredient holds as the proof says: `v_3(D/x(P)) > 0`; `x(Q)/x(P)` is a square;
both chord identities are exact; the 3-adic valuations are the predicted ones (6,720 cases with
`v_3(z) ≥ 0`, 2,392 with `v_3(z) ≤ −2`); and in no case are the three abscissae in arithmetic progression.
In test P2, 555 primitive relations among doubles of equal 2-adic depth all have even coefficient sum, and 67
of them have norm ≤ 2: such relations do exist on triples that are not axes, so the exclusion really
rests on the arithmetic progression.

These exclusions concern one axis at a time, and their hypotheses are: the three marks are doubles with
distinct abscissae in arithmetic progression, `8 | D`, odd abscissae. The other axis, its twist class and the
position of the board on the surface play no role.

### 2.3 Finite inputs and the chain of dependencies

The exclusion of both axes of rank two rests on exactly this:

| # | Statement | Level |
|---|---|---|
| 1 | Marks are non-zero doubles; `2E_n(Q)` is torsion-free | Classical; identities in Lean |
| 2 | Height comparison for doubles: `ĥ = ½h(X) + ξ_∞`, `0 ≤ ξ_∞ ≤ (log 2)/3` | **Refereed** ([`squares-gram`](../squares-gram/REVIEW.md) S1–S2); re-derived and tested in both of my reports |
| 3 | Finite mass of an off-diagonal entry: `K_opp − (1 − ½v_2(i−j)) log 2`, including the dyadic case | **Refereed** (S5–S7); re-derived; tested on 1,225 + 1,269 board-like readings |
| 4 | Real term and pairing remainder | **Refereed** (S8–S9); re-derived |
| 5 | Crossing divisibility, trace, diagonal bound (3), step bound | **Refereed** here (elementary) |
| 6 | Spectral test, vertex rule, the cubic on `[0, 1/18]`, three rational tests | **Refereed** here (exact arithmetic) |
| 7 | **Centre floor `e > 2^18`** | **Exact computation**, reproduced with different code here and in [`reviews/squares-effective/`](../squares-effective/REVIEW.md). The only computational input |
| 8 | `μ ≥ K` (formal-group closure) and Hermite's `γ₂ = 2/√3` | **Refereed** (S13–S14); classical |
| 9 | Parity of every relation | Proved in §2.2 |
| 10 | Exclusion of `(1,1,2)` | Written in the sieve report; checked by two referees; public prior note |

Not used: the pair sieve, the single-axis sieve, the seventh-power cutoff or any other result of the earlier
attack, Lang-type floors, the anomalous index, bounded height, Heard's theorem.

### 2.4 Two strengthenings, checked here

They are not in the report. I record them because they change the list of inputs.

**(i) The centre floor can be replaced by `e ≥ 65`.** A board needs four distinct offsets `S, D − S, D, D + S`,
that is, four ways to write `e² = X² + Y²` with `X > Y > 0`. The number of such ways is
`(∏(2β_p + 1) − 1)/2` over the primes `p ≡ 1 mod 4` of `e`, which is `≥ 4` only if `e` has two such primes
or a fourth power of one: `e ≥ 65`. (Checked directly for `e ≤ 64`: at most two offsets.) For `e ≥ 65` one
has `t < 1/6`, squared step `> 2^{147/50} e³`, off-diagonal cap `y/2 + 2069/14400`, height cap `13/12`. Then
step 1 holds at `19/100`, and the chain `19/100 → 23/100 → 7/25 → 33/100 → 37/100 → 2/5 → 21/50` closes in
exact arithmetic, with `(2/√3)(13/12)/(21/50) < 3`. In floating point the argument closes for `L > 3.18`.
With this, the exclusion has **no** computational input beyond rational arithmetic.

**(ii) Rank one needs no separate theorem.** Steps 1 and 2 use only that the two Gram matrices are singular.
If an axis has rank one, its marks are `n_iR` for a generator `R` of the marked group, with
`ĥ(R) ≥ K > (2/5)L` and `n_i²ĥ(R) < (37/36)L`, so `n_i² < 2.57`: all `n_i = ±1`, and two marks would have
the same abscissa. Hence **no board has both axes of rank at most two**, and the statement "some axis has
three independent marks" follows without Heard's theorem.

Both remarks should be checked by the author before they are used.

## 3. Thinness and the ten covers

The construction and the proof are correct.

- **The covers.** `Y_a = {(u, R) : 3R = Σ a_iP_i(u)}` over the chart `U` (steps and cells non-zero) is finite
  étale of degree nine. If `Σ c_iP_i = O` with `c` primitive and `a ≡ c mod 3`, then
  `R = Σ ((a_i − c_i)/3) P_i` is a rational point of the fibre. `c mod 3` is non-zero because `c` is primitive.
- **Ten.** Modulo 3 all three marks reduce to the same non-zero point of the cusp up to sign (`3 | D, S`,
  roots prime to 3), so some signed sum of the `c_i` vanishes modulo 3 and `c mod 3` is not supported on one
  coordinate. Of the 13 directions of `F_3³`, 10 remain.
- **Irreducibility.** `F = Q̄(d, s)(z_ij, √d)` has degree `2^9` over `Q̄(r, t)`: the eight cell forms and `d`
  are independent modulo squares. `k(P_i) = k(X_i, Y_i)` with `X_i = r + it` is the function field of `E`
  over `k = Q̄(t)`, of index `2^8` in `F`. Division of the generic point by 3 is Galois of degree 9 with
  group `E[3]`; `9` is prime to `2^8`, so the Kummer character `χ_{P_i}` of `Gal(F̄/F)` is onto `E[3]`. For
  `a_i ≠ 0`, the automorphism `σ` of `F` that changes the sign of one cell root of row `i` sends
  `A_a = Σ a_jP_j` to `A_a − 2a_iP_i` and fixes `E[3]`, so `χ_{A_a}` and `χ_{σA_a}` have the same image `H`;
  their difference `χ_{2a_iP_i}` is onto; hence `H = E[3]`. Each step is right.
- **Numerical counterpart** ([`part3_covers.out`](part3_covers.out)). Over `F_p` with `E[3] ⊂ E(F_p)`, the class
  of `A_a` in `E(F_p)/3E(F_p)` was computed with the Tate pairing at every chart point for `p = 1741` and
  `2749`, and at 33,825 random chart points for `p = 30241`. For each of the 13 directions all nine classes
  occur. Over the ten directions the frequencies deviate from `1/9` by at most `4.9%`, `2.6%`, `1.6%`, which
  is the sampling noise (`3.8%`, `2.6%`, `1.6%`). All 729 joint classes of the three marks occur. A reducible
  cover would show at most three classes.

**What the statement does and does not say** (a remark on wording, not a defect). It says: for a given axis,
the rational points of `U` at which that axis has rank ≤ 2 lie in the union of the images of `Y_a(Q)` for
ten covers of degree nine without rational section; this is Néron's specialization argument made explicit.
It is a statement relative to the root surface. That surface is of general type and no rational point is
known in the region of interest, so thinness gives no count and no density. For both axes there are twenty
covers.

## 4. The single-axis sieve

[`part3_single_axis.py`](part3_single_axis.py) uses the local predicates of my own `second_sieve.py` (all
four lemmas on). It lists the 176,213 primitive profiles of norm ≤ 74, applies the four preliminary tests
in the report's order, and then the primes `2, 3, 5, …, 947`; a profile passes `p` if some residue
configuration of a board accepts it on the axis of step `D`.

- 57,843 profiles pass the preliminary tests. Removed at 2: 12,286; at 3: 12,241; at 11: 217; at 19: 5,236;
  at 43: 4,120; at 67: 2,886; at 107: 26; at 139: 158; at 163: 221; at 211: 43; at 283: 46; at 307: 5;
  at 331: 5; at 379: 2; at 523: 2. **Survivors: 20,349.**
- **All 176,213 rows are identical** to `single-axis-74.csv.gz`: the preliminary reason, the first prime, or
  survival. The numbers of residue configurations at the removing primes agree too.
- The table by norm (27, 50, 83, 197, 614, 3,078, 8,626, 20,349) and the seven smallest survivors agree.
- The "written shortcut" is right and was not assumed: at every `p ≡ 1 mod 4` the configuration `(0,1,0)`,
  and at every `p ≡ 7 mod 8` the configuration `(1,1,0)`, accepts every remaining profile (three copies of
  one point of order two; the coefficient sum is even). Only `p ≡ 3 mod 8` and `2, 3` remove anything.
- Soundness of the predicates is that of the pair sieve: the lemma of [`REVIEW.md`](REVIEW.md) §3.2 and the
  p-adic test of §3.4 there.

The survivors are local survivors up to 947 only, as the report says. Its sentence "any rank-two axis must
have norm at least five" uses two **Prior** exclusions (shapes `(1,2,3)` and `(1,3,4)`); from what is
refereed here the bound is "at least three", with `(1,3,2)` the only local survivor of norm three.

## 5. Findings

### (a) Clear defects

None.

### (b) Gaps to close in the text

1. **Parity is asserted, not proved** ("Reduction at two forces the sum of coefficients to be even"). The
   statement is true; a proof is in §2.2. It is now the last link of a theorem and should be written out.
2. **The `(1,1,2)` exclusion is cited, not proved**, in the document that needs it. Its proof is ten lines;
   it should stand next to the corollary.
3. **§4, "norm at least five"**: say that this depends on two prior exclusions.
4. **§2, inequality (7)** and the support statements: say that they depend on the earlier shared-prime
   estimate `S_D < 9ρ⁴/4`, which is not refereed in this attack.

### (c) Weak concerns

1. **Thin margin in step 1** (`0.3%`). It is correct as it stands, but any later change of a constant in the
   Gram formula would break the number `0.23` first. The corollary is insensitive: it starts equally well
   from `1/5` (margin `17%`).
2. **"Thin"** carries little information on a surface with no known rational point (§3).
3. The two-axis paragraph proves more than its heading says (rank ≤ 2, not only rank 2), and needs less
   (no floor beyond `e ≥ 65`): see §2.4.

### (d) Not checked

- §2, "unbounded norms in a relaxed model", beyond the arithmetic of the displayed matrix.
- §5 (counting): its first inequality follows from (6) and `f(n) > ½ log n`; the counts rest on prior
  results and on Bruin–Thomas–Várilly-Alvarado, none of which I examined.
- The report's `single_axis.py` and `check_certificate.py` were not read line by line; I compared outputs.
- The Lean files of the earlier attack.

## 6. Paste-ready statements for the README

**Both axes of rank two (replaces the "claimed" wording).**

> Magic squares of squares: **no magic square of nine distinct positive squares has both axes of rank two.**
> If the three marks of one axis have rank two, the common finite pole depth of the opposite axis exceeds
> `0.23·log e`; iterating gives depth `> 0.4·log e` on both axes, hence axis relations with coefficients ≤ 2,
> and none exists (parity at 2; coinciding marks; a 3-adic argument for `(1,1,2)`). Level: **Refereed**
> (`reviews/squares-22/REVIEW-PART3.md`). Inputs: the Gram formula for squares (refereed); no board with
> `e ≤ 2^18` (exact search, reproduced twice), which is the only computational input; no sieve and nothing
> from the earlier attack. A second proof goes through the pair sieve at bound 40 (refereed). Not formalised.

**One axis of rank two.**

> If the three marks of one axis have rank two, the opposite common pole depth exceeds `0.23·log e`
> (**Refereed**); the coefficient bound on the rank-two axis still depends on its own depth or class, so the
> sector with exactly one axis of rank two is open. For each axis the rank-drop locus lies in the images of
> ten geometrically irreducible covers of degree nine of the root surface (**Refereed**; thin in Serre's
> sense, which gives no count). Single-axis sieve: 20,349 of the 176,213 primitive profiles of norm ≤ 74 pass
> every local test up to `p = 947` (exact computation, **reproduced in full by an independent
> implementation**).

**Referee's remarks, to be confirmed by the author before use.**

> The same argument closes for every `e ≥ 65`, an elementary bound, so the search is not needed; and it
> excludes both axes of rank **at most** two, so "every magic square of squares has an axis with three
> independent marks" would not need Heard's theorem. Exact certificates: `reviews/squares-22/part3_check.py`.

## 7. Reproduction

```sh
python3 -B reviews/squares-22/part3_check.py
nice -n 19 gp -q -f reviews/squares-22/part3_links.gp  < /dev/null
nice -n 19 gp -q -f reviews/squares-22/part3_covers.gp < /dev/null
nice -n 19 python3 -B reviews/squares-22/part3_single_axis.py 74 947
nice -n 19 python3 -B squares/effective/one_axis_constants.py
```

PARI/GP 2.17.4 and Python 3, standard library only. Run times: 2 s, 5 s, 190 s, 130 s, under 1 s. Largest
memory use is far below 1 GB.
