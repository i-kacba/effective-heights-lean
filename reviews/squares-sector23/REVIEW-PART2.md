# Referee report: `squares/sector23/PART2.md` (both axes have rank at least two; height and sign conditions)

Under review: [`squares/sector23/PART2.md`](../../squares/sector23/PART2.md) with
[`height_profile.gp`](../../squares/sector23/height_profile.gp) and
[`phase_factors.py`](../../squares/sector23/phase_factors.py), at commit `daed45d`. I refereed it adversarially.
I derived each statement before reading its justification, and every script here was written from the text.

**State of the checks.** Every computation named here had finished before this report was written. Nothing is
left running.

## Verdict

**I could not break it. No clear defect. Each of the five claims is proved as stated.**

1. **(i) Rank one is impossible on either axis.** Correct, and short: six lines on top of the refereed
   inequalities of the theorem. The two marks of largest height have Gram determinant greater than
   `5(log e)²/48`. No assumption on the other axis is used and no primitive-divisor theorem.
2. **(ii) One axis of rank two.** The eigenvalue bound `(log e)/200` on the opposite axis, the relation bound
   `5 ≤ ‖c‖∞ < 0.652·log e + 0.226`, and the two-support bound `2·sqrt((log e + ½ log 2)/log 1201)` are correct.
   Every constant was recomputed exactly.
3. **(iii) The prime-factor test** is a correct reformulation of the refereed signed Gram formula: necessary
   and sufficient, by inversion of a 4×4 sign matrix.
4. **(iv) The family on `E_4896`** exists with the stated properties and the stated scope. I rebuilt it
   independently and reproduced the three printed controls to all printed digits. The single-sign test of §6
   fails on it for the stated reason.
5. **(v) The curves (12)** are right. Derived symbolically, they have genus 89, 185, 377, 569, 857, 1145 for
   the pairs `(1,b)`, `b = 2, …, 7`, in all three placements. These are exactly the genera found for the same
   rows by a different method in the review of part 1.

The opening summary claims nothing beyond what is proved, and says what is open.

What I do report: one evidence label that overstates an input which no claim uses (§8 (b)), and a few points of
wording and citation (§8 (c)).

**What could not be tested.** No magic square of nine distinct squares exists to test claim (i) on. I tested
it in a conditional form on rational six-square data (§1.3), and its linear algebra on random data.

## Per-claim table

Levels: **Written, refereed** (written proof, re-derived here); **Numerical** (examples only);
**External** (published result, statement read, proof not replayed).

| # | Claim | Verdict | Level | How checked |
|---|---|---|---|---|
| 1 | §1: off-diagonal cap `½L + ¼ log 6 − (1/6) log 2 − ¼ log ∏g'_j < 7L/12` | Correct, for `e > 54` | Written, refereed | by hand; `part2_constants.py` 1a, 1b; 373 board frames |
| 2 | §1: `A > 2L/3`, `A < H < 4L/3`, `B > (2L−A)/2`, hence `AB > 4L²/9` | Correct | Written, refereed | by hand; 1c–1e |
| 3 | §1: top minor `> 5L²/48`; rank one impossible on either axis | Correct | Written, refereed | by hand; 1d, 1g; conditional test on 36 frames |
| 4 | Summary: the rank conclusion holds before primitivisation | Correct | Written, refereed | §1.2 |
| 5 | §2 (1): `5 ≤ ‖c‖∞ < 8H/(√3 log 1201) < 0.652L + 0.226` | Correct | Written, refereed | by hand; 2a–2d |
| 6 | §2: the aside `1.34L + 0.5` from Voutier–Yabuta | Correct | Written, refereed; External for the floor | 2e; floor read in the paper; 1,041 points |
| 7 | §2 (2), (3), the gcd remark and the zero-signed-sum bound | Correct | Written, refereed | by hand; 11 genuine relations |
| 8 | §3 (4): crossing heights | Correct | Written, refereed | by hand; 3a; Bremner's board |
| 9 | §3 (5): `K_S > 0.23L`, `K_D < 2H/(5√3)`, `G_S ≻ (L/200)I` | Correct | Written, refereed | by hand; 3b–3g |
| 10 | §4 (6): the forced off-diagonals; the zero-coefficient case | Correct | Written, refereed | by hand |
| 11 | §4 (7): the four factors, necessary and sufficient | Correct | Written, refereed | by hand; `part2_phase.py` (35,937 triples) |
| 12 | §4: the signed formula it rests on (one sign per prime) | Correct | Refereed earlier; Numerical here | 160 triples of doubles, 309 prime incidences |
| 13 | §4: finite test for the lattice minima | Correct | Written, refereed | by hand |
| 14 | §5: construction, contents, depths, (8) | Correct | Written, refereed | by hand; `part2_family.gp` A, B |
| 15 | §5: local squares at a prescribed finite set of primes, along `q ≡ 1 mod M` | Correct | Written, refereed | by hand; exhibited for seven primes (E) |
| 16 | §5: ranks (2,3) over the algebraic closure; `G_S = L·I + O(1)` | Correct | Written, refereed | by hand; C, D |
| 17 | §5: the three printed controls `q = 7, 29, 55` | Reproduced to all digits | Numerical | C; authors' replay |
| 18 | §6 (10): the profile equation | Correct | Written, refereed | by hand |
| 19 | §6 (11): `−2(R_{−,+} − qR_{−,0}) = log|J_q(T)|` | Correct | Written, refereed, given Néron's theory; Numerical to `10^-50` | F, at `q = 7, 13, 19, 23` |
| 20 | §6: `J_q(T)` has norm one and is not `±1`; (10) fails for large `q` | Correct | Written, refereed | by hand; F |
| 21 | §7: `d(t)`, the curves (12), the criterion | Correct | Written, refereed | `part2_curves.gp` 1–3 |
| 22 | §7: the residue test; every odd prime of `b` must be `1 mod 4` | Correct | Written, refereed | by hand; 114 primes; 18 of 19 indices discarded |
| 23 | Summary and "Open" | Accurate | – | §7 below |

## 0. What was done

| Script | Content | Output |
|---|---|---|
| [`part2_constants.py`](part2_constants.py) | every constant of §§1–3, exact (rational intervals for logarithms); random stress of the linear algebra | [`part2_constants.out`](part2_constants.out) |
| [`part2_pairs.gp`](part2_pairs.gp) | §§1–4 on genuine rational data: 174 pairs of full parallel lines of squares in 373 board frames, 160 triples of doubles, 1,041 points for the external height floor | [`part2_pairs.out`](part2_pairs.out) |
| [`part2_family.gp`](part2_family.gp) | the `E_4896` family rebuilt: exact data for 19 indices, Gram matrices, a height on a quadratic twist, the subsequence for seven primes, `J_q` and (11) | [`part2_family.out`](part2_family.out) |
| [`part2_curves.gp`](part2_curves.gp) | the curves (12) over `Q(t)`, their genus, the specialisation `t = 1/17`, the residue test | [`part2_curves.out`](part2_curves.out) |
| [`part2_phase.py`](part2_phase.py) | formula (7) forward and converse, my own implementation | [`part2_phase.out`](part2_phase.out) |
| authors' replays, run unchanged | `phase_factors.py`, `height_profile.gp` | [`part2_author.out`](part2_author.out) |

All report `ALL PASS`; the authors' replays pass.

## 1. Claim (i): the two-by-two minor

### 1.1 The proof, line by line

**Refereed inputs** (the theorem, its inequalities (1) and the centre floor; rows 6, 8, 9, 11 and 17 of my
earlier report):

- `e ≥ 65`;
- `h_i < H = L + ½ log 2`;
- `Σ h_i > 2L + K_D`;
- `|G_ij| ≤ K_S/2 + ¼ log(6m/S) − (1/6) log 2` for `i ≠ j`;
- every mark is a nonzero rational double, and nonzero doubles have positive height.

None of them depends on the rank of either axis. I checked that the current text of the theorem still contains
each of them with the same constants.

**New steps in PART2**, each checked:

1. `K_S = ½ log(S/∏g'_j)` and `¼ log(6m/S) = ¼ log 6 + ½L − ¼ log S`. The step `S` cancels:
   `|G_ij| ≤ ½L + ¼ log 6 − (1/6) log 2 − ¼ log ∏g'_j`.
2. `∏g'_j ≥ 1`, and `¼ log 6 − (1/6) log 2 < L/12` is `log 54 < L`. So the cap is below `7L/12` exactly when
   `e > 54`. The text's route (`6³ < 2⁸` and `6 log 2 < L`) is valid for `e ≥ 65`.
3. Order `A ≥ B ≥ C`. Then `3A ≥ Σ > 2L`, `A < H < 4L/3` (true for `e ≥ 3`), and `2B ≥ B + C > 2L − A`.
4. `AB > A(2L − A)/2`, a concave function of `A` equal to `4L²/9` at `A = 2L/3` and at `A = 4L/3`.
5. `AB − G² > (4/9 − 49/144)L² = 5L²/48`.

A positive two-by-two Gram determinant means the two marks are independent modulo torsion, so the rank is at
least two.

### 1.2 The points you asked about

- **Range of `e`.** The floor `e ≥ 65` is the elementary centre floor of the theorem. Here it enters once, to
  get `7L/12`. The constant `5/48` needs only `e ≥ 55`. The rank conclusion needs only a positive determinant,
  which this argument gives for every `e ≥ 8`. So the conclusion does not rest on the floor.
- **Scaling.** The determinant bound is stated for a primitive square, with `e` its central root. Dividing the
  roots by their gcd `k` is the rational isomorphism `(x,y) ↦ (x/k², y/k³)`; heights and ranks are unchanged.
  So rank at least two holds for every magic square of nine distinct squares. The determinant is then bounded
  in terms of the primitive central root, not the original one.
- **Torsion.** The marks are nonzero doubles, hence nontorsion. Independence modulo torsion is what the
  determinant gives.
- **Coincidence.** Two marks of one axis have different abscissae, so they do not coincide up to sign. If two
  heights tie, any ordering works: the proof uses only `A ≥ B ≥ C`.
- **How sharp.** With the exact cap the method gives `0.1085·L²` at `e = 65` and tends to `(7/36)L²`. So
  `5/48 = 0.1042` is close to what these inputs give at the floor.

### 1.3 Numerical tests

There is no board to test on. I used pairs of full parallel lines of squares (two doubles on one curve, scaled
to coprime integer roots, both middles odd), read as two rows of a board frame with centre `m` and step `S`. In
a valid frame every hypothesis behind the pair cap holds for the two marks, and the opposite contents are plain
gcds.

- **Cap.** It holds in all 373 frames. The largest value of `|G|/(7L/12)` is `0.856`.
- **Conditional minor.** If `A ≥ B` are the two heights and `A + 2B > 2L`, the proof above gives
  `AB − G² > 5L²/48`; the premise is necessary for the pair to be the top two marks of a board. It is met in 35
  frames and on Bremner's seven-square board (`e = 425`). The smallest ratio to `5L²/48` is `2.76`; on
  Bremner's board it is `7.24`.
- **Dependent pairs.** 24 frames carry a genuine integer relation between the two marks, so their determinant
  is zero. None meets the premise: the largest `(A + 2B)/(2L)` among them is `0.62`.
- **Linear algebra.** On 400,000 random heights and pairings obeying the inputs the smallest ratio is `1.14`.

## 2. Claim (ii): one axis of rank two

**Relation bound (1).** Inputs: the covolume bound `‖c‖∞ ≤ 2 max h_i/(√3 μ)` and the norm-five lemma, both
refereed in my earlier report, and the class floor `μ ≥ f(n)`. Because the upper bound now rests on that floor,
I re-derived it in full (it was read once before): `AB(A² − B²) = nj²`; the reduced denominator of the first
double is `4n(j/g)² ≥ b_n` in each parity case; its numerator is at least the denominator plus one; the second
duplication has no cancellation; hence `ĥ(2R) ≥ ¼ log((b_n+1)² + b_n²)`. It is correct. Then:

- `b_n = 144(n/d)/d` with `d = gcd(6,n)`, so `b_n ≥ 24`, attained at `n = 6`; `25² + 24² = 1201`.
- `8/(√3 log 1201) = 0.651369 < 0.652` and `4 log 2/(√3 log 1201) = 0.225747 < 0.226`, both verified with
  rational bounds for the logarithms.

**The Voutier–Yabuta aside.** I read the statement in the published paper (IJNT 9 (2013), Theorem 1.2 and
Remark 2.1). For `a = −n²` it gives `ĥ(R) > (1/8) log n + (9/16) log 2` for odd `n` and `+ (5/16) log 2` for even
`n`, in the normalisation used here (half of PARI's). So four times the floor is as PART2 says, and
`8/(5√3 log 2) = 1.3327`, `4/(5√3) = 0.4619`. On 1,041 points with `n < 700` the floor holds; the smallest
ratio is `1.00012`, at `n = 210`. The aside is superseded by (1).

**(2), (3) and the remarks after them.** All correct:

- (2): `Σ z_iP_i = Σ (z_i − tc_i)P_i` in the real height space, then the triangle inequality. The vector is
  nonzero because `c` is primitive and `z ∉ Zc`.
- (3): for a relation `aP_i = ±bP_j` with `gcd(a,b) = 1`, Bézout gives `P_i = ±bR`, `P_j = ±aR` with `R` in the
  generated group, so `q²μ ≤ q²ĥ(R) = max(h_i, h_j) < H`. With `μ ≥ ¼ log 1201` this is the bound in the
  summary.
- gcd remark: `g = gcd(c_i, c_j)` is prime to `c_k`, and both `c_kP_k` and `gP_k` lie in `gΛ`, so `P_k ∈ gΛ`.
- zero signed sum: `a(P_− − P_0) = −b(P_+ − P_0)` with `gcd(a,b) = 1`; the three differences are `bW`, `aW`,
  `(a+b)W`, each of length at most `2√(max h_i)`.

**Crossing heights (4).** `M_iN_j = mC_ij + ijSD` and `g_ig'_j ≤ C_ij`. For `ij < 0`, `C_ij < 2M_i` or
`< 2N_j`, which gives `m/2`. Correct.

**Spectrum (5).** With the opposite axis normalised by `L`:

- diagonal cap `13/12` (true exactly when `e ≥ 64`), diagonal floor `23/100` (from `k_j ≥ K_S > 0.23L`), trace
  above `2.23`;
- `K_D < 2H/(5√3)` from `5 ≤ ‖c‖∞ < 2H/(√3 K_D)`, so `K_D/(2L) < 13/(60√3) < 63/500`
  (`6500² < 3·3780²`);
- off-diagonal cap `19/125 + 63/500 = 139/500`;
- after the shift by `1/200` the box vertex is `(23/100, 11/12, 13/12) − 1/200`, in increasing order, and
  `uvw − b²(u + v + w + 2b) = 7039161/10⁹ > 0`.

All exact. The same certificate stays positive up to a shift of `109/10000`, so `1/200` is not tight. On
300,000 random matrices under these bounds the least eigenvalue is at least `0.0109`.

## 3. Claim (iii): the prime-factor test

- **(6).** `Gc = 0` is three linear equations in the three off-diagonals; the solution is the displayed one.
  The matrix is positive semidefinite of rank two exactly when the lengths `|c_i|√h_i` form a strict triangle.
  The case `c_k = 0` is as stated.
- **(7).** At an odd prime the three pair terms are `−ε_iε_j w_p` with one weight `w_p = ½ v_p(F_S) log p` for
  all three pairs. The rows `(1, ε_1ε_2, ε_1ε_3, ε_2ε_3)` of the four phases form a Hadamard matrix. Inverting
  gives `log N_ε = ½(W − Σ ε_iε_j Z_ij)`. The product of the four numbers is `N` automatically. So the content
  of the criterion is: the four numbers are pairwise coprime positive integers. "Pairwise coprime" cannot be
  dropped: splitting `3²` as `3·3` gives the integers `(3,3,1,1)`.
- **The model itself.** One sign per prime is the refereed signed formula. I tested its consequence on 160
  triples of doubles on one curve: at every prime where all three pair terms are nonzero (149 odd incidences,
  160 dyadic), the product of the three signs is negative, as `−ε_iε_j` requires.
- **The replay.** `phase_factors.py` compares a direct assignment of signs with formula (7), on 256 assignments
  and 343 edge triples. My own implementation agrees with brute force on 3,000 random assignments and on all
  35,937 edge triples of a finite universe for `N = 3²·5·7`.

**Independence in the sense of the rules.** No proof rests on an enumeration here: the criterion is proved by
the inversion. The two functions of `phase_factors.py` were written by one author in one file, but one works
from the definition and the other from the formula, so the comparison can fail. The interpolation check of
`J_q` in `height_profile.gp` is independent in the full sense: it uses no group law.

## 4. Claim (iv): the family on `E_4896`, and §6

**Base point.** `127², 145², 161²` have common difference `4896 = 2⁵·3²·17`; `P = (145², 127·145·161)` is the
double of `(83232, 23970816)`, of infinite order, on the class 34; `ĥ(P) = 5.0259`.

**Exact data for 19 indices** (`q` odd and prime to 51, `q ≤ 61`), with `X = x(qP) = a²/b²`:

- the six cells of the rows at `145²b²` and `a²` are squares; the data are primitive; `24 ∣ S`;
- the crossing divisibilities hold, the column contents are squares dividing `127², 145², 161²`;
- `L − q²ĥ(P)` stays in `[−1.65, 0.56]`; `K_S/L` rises from `0.887` to `0.9992`;
- the product of the reflected row is not a square, and no reflected cell is a square.

**Scope of `K_D = ½ log 4896`.** The contents are `(1, b², 1)` when the reflected middle is a unit at 17. On
the cusp at 17 the abscissa of `qP` is `x_0/q²`, so `17 ∣ 2x_0 − X` exactly when `q ≡ ±3 mod 17`. That happens
at `q = 31, 37`, where `K_D` is smaller. The text avoids it by taking `qP` close to `P` at 17, and its three
controls `7, 29, 55` are not in that class. So the statement is right as arranged; see (c1).

**Local squares.** For each prime `p ≤ 47` some of the 19 indices have all three reflected cells square in
`Q_p`; at 2, 3, 11 and 47 all of them do. For the set `{2, 3, 5, 7, 11, 13, 17}` I computed the orders of `P`
modulo the relevant formal subgroups: `2, 3, 10, 14, 3, 5, 17`, so `M = 3570`. The first indices `q ≡ 1 mod M`
in the real window with positive ordinate are `10711, 21421, 32131, 1967071, …`. At each of the first eight, by
p-adic arithmetic and the elliptic logarithm, all nine cells are squares in every `Q_p` of the set, positive
and distinct. As a control, the same local test fails for 587 of the 627 odd `q < 2002` prime to 51. At
`q = 10711` the root `b` has about `2.5·10⁸` digits, so nothing global is computed there; the six squares are
global by construction.

**The scope is stated correctly.** The claim ranges over `q` for a fixed finite set of primes. It does not say
that one `q` passes at every prime, and it could not: a rational number that is a square in every completion is
a square.

**Ranks over the algebraic closure.**

- `T` has rational abscissa `2x_0 − X` and a quadratic ordinate, since (9) has genus two (six distinct roots)
  and only finitely many `q` can give a rational point. Conjugation sends `T` to `−T`, so `T` is orthogonal to
  `P` and `qP`.
- The height of such a point is given by the duplication series of its rational abscissa. I checked the two
  hypotheses exactly (odd numerator, even denominator; no cancellation in two further duplications) and
  compared with PARI on the quadratic twist at `q = 3`, where the 105-digit twist can be factored: the two
  values agree to better than `10^-60`.
- On the other axis, two marks of different ordinate class are orthogonal. Two marks of the same class are
  rational points on one twist with the same normalised abscissae, so the pair analysis of the theorem applies
  to them unchanged: it uses only the abscissae, their difference and the 2-adic depth. The off-diagonals are
  bounded by a constant because `K_D` and `m/D` are constant.
- Controls: for `q = 7, 13, 29, 55` no two opposite marks share a class, `G_S` is diagonal, and
  `(L, K_S/L, λ_min/L)` equals `(246.600, 0.93848, 0.98020)`, `(4227.263, 0.99643, 0.99885)`,
  `(15203.327, 0.99893, 0.99967)` at `7, 29, 55`, as printed in PART2. Both top minors exceed `5L²/48` by a
  factor above 9.

**§6.** (10) is the free edge equation `G_{−,+} = qG_{−,0}` written with the signed formula; the exponents
`q − η` are right. For (11), `ℓ = ½ log X + ξ` satisfies `ℓ(2U) = 4ℓ(U) − log|2Y(U)|`, so it is the archimedean
Néron function of `(O)` up to a constant on the identity component, and the combination in (11) has the divisor
of `J_q`. Oddness fixes the constant. With `T ↦ −T` under conjugation, `J_q(T)` has norm one; the dyadic factor
is an integral power of 2; so (10) would force `|J_q(T)|` rational, hence `J_q(T) = ±1`. That fails for large
`q` on the interval because `q(ℓ(T+P) − ℓ(T−P))` is unbounded while the other bracket is bounded.

My own evaluation of `J_q(T)` (Miller's algorithm by double-and-add with the vertical lines kept, in the
quadratic field) gives norm one and `J ≠ ±1` at `q = 7, 13, 19, 23`. Both sides of (11) agree to `10^-50`:
`log|J_q(T)| = −13.03, −23.13, −33.75, −48.39`. Identity (11) needs `T` real with `T_x > d`; at indices where
the frame is not positive (for example `q = 5, 11`) the field is imaginary and `|J| = 1`.

## 5. Claim (v): the curves (12)

- `1 − d(t) = ((t² + 2t − 1)/(1 + t²))²` and `1 + d(t) = ((t² − 2t − 1)/(1 + t²))²`, so `R = (1, lr)` is a
  point over `Q(t)`, and a double.
- With the group law written out over `Q(t)`: `x_s` and `x_s ± d` are squares in `Q(t)` for `s ≤ 7`. So the six
  known cells need no further roots, and (12) is exactly the remaining cover. The degrees of `x_s` in `t` are
  `0, 16, 32, 64, 96, 144, 192`.
- `d(1/17) = 4896/145²` and `x_q(1/17) = x(qP)/145²` for `q ≤ 7`: the family of §5 is the slice `t = 1/17`.
- **Genus.** From the seven quadratic subcovers, for `Z = (1 + x_b)/2`, `2 − x_b`, `2x_b − 1`:

  | `(1,b)` | 2 | 3 | 4 | 5 | 6 | 7 |
  |---|---|---|---|---|---|---|
  | genus of (12), each placement | 89 | 185 | 377 | 569 | 857 | 1145 |
  | root component, review of part 1 | 89 | 185 | 377 | 569 | 857 | 1145 |

  For `(3,5)` the genus is 761 in each placement. All covers are geometrically irreducible of degree 8.
- **Criterion.** Necessity is Bézout plus the fact that the third row must consist of squares. Conversely a
  point of (12) on the positive distinct chart gives nine rational squares, hence a board whose deficient axis
  has rank exactly two by claim (i).
- **Residue test.** If `x_b` has a pole at an odd `p` and `x_a` does not, `Z/x_b` is `1/2`, `−1` or `2` modulo
  `p` in the three placements. Checked at 114 primes on five specialisations. In the family of §5 every cell of
  the reflected row is `−a²` modulo an odd prime of `b`, so that prime must be `1 mod 4`. Of the 19 indices,
  18 have a prime `3 mod 4` in `b` below `10⁶`.

## 6. The summary, and unrefereed or prior inputs

The two summary paragraphs match what is proved. "Awaiting independent review" was accurate. The second
paragraph separates what is shown from what is open, and does not suggest that (2,3) is excluded.

Inputs from outside PART2:

| Input | Where used | Status |
|---|---|---|
| Inequalities (1) of the theorem, centre floor, doubles | §1, §3 | Refereed |
| `K_S > 0.23L` from one singular axis; `β(e) ≤ 19/125` | (5) | Refereed |
| Norm at least five on one axis | (1), (5) | Refereed (earlier report, two-route enumeration) |
| Class floor `μ ≥ f(n)` | (1), (3) | Refereed; re-derived in full here |
| Covolume bound; lattice minimum `μ ≥ K_D` | (1), (5) | Refereed |
| Signed formula, odd and dyadic | §4, §6 | Refereed earlier; sign consequence tested here |
| Voutier–Yabuta height floor | aside in §2; `4L_VY` in the floors | External, published; statement read |
| Faltings | §5, §7 | External |
| Néron functions | (11) | External; (11) also checked numerically |
| The "leading-order example" of the earlier part 3 | one paragraph of §4 | **Not refereed**, see (b1); used by no claim |

No result of the earlier attacks is used. No search enters a proof.

## 7. Findings

### (a) Clear defects

None.

### (b) Fixable gaps

1. **An evidence label in §4.** The paragraph on "the previous leading-order example" is headed "Refereed
   elsewhere / proved here as a comparison" and links the audit of the earlier part 3. That audit lists the
   example as read and spot-checked, **not refereed**. The paragraph is a remark on what the new tests leave
   intact, and no claim uses it. Its own deductions (even sum for odd `u`, norm inside (1), the minimum from
   the integer cross product, the crossing sums) are correct given the example. Fix the heading.

### (c) Weak concerns

1. **§5, contents.** "Since `(b,S) = 1` and `(x_0,d) = 1`, … `g_−, g_0, g_+ = 1, b², 1`" also needs the
   arrangement of the previous paragraph, that both outer middles are units at 2, 3, 17. Without it the
   statement fails at `q ≡ ±3 mod 17`. Say so in that sentence.
2. **Citation for (11).** Silverman's *Advanced Topics* VI §1 treats the local height of `(O)`. The step "the
   Néron function of a principal divisor is `−log|f|` up to a constant" is in Lang's *Fundamentals of
   Diophantine Geometry*, Chapter 11, or follows from the explicit archimedean formula (VI §3, as I recall the
   numbering; I had no copy at hand). The identity itself is verified here to 50 digits at four indices.
3. **"The suggested bound `1.34L + 0.5`"** refers to something outside the file.
4. **"Exact computation with certificate and independent cross-check"** for `phase_factors.py` is a strong
   label for a round trip of a linear inversion written in one file. Nothing depends on it.
5. **The numerical paragraph of §1** tests the top minors on the three controls of §5. Those have an algebraic
   third mark and a singular Gram matrix on one axis, so they are not instances of the hypotheses. The
   conditional test of §1.3 above is closer to the claim.
6. **"One explicit curve per two-support profile"** in the summary: there are three placements per pair, as §7
   says.

### (d) Optional

1. **Two consequences that PART2 does not draw.** Both follow by arithmetic from (1), (3) and the norm-five
   lemma.
   - A rank-two axis needs `8H/(√3 log 1201) > 5`, that is `e ≥ 1525`.
   - A relation supported on two marks has `q ≥ 5`, so `25·¼ log 1201 < H`, that is `e > 1.2·10^19`.
2. Claim (i) holds with the constant `5/48` for `e ≥ 55`, and the rank conclusion for `e ≥ 8`.
3. The eigenvalue margin `1/200` can be raised to about `1/92` with the same certificate.
4. The genus of (12) equals the root genus of part 1 in every case computed; saying so would tie §7 to the
   refereed finiteness for each fixed profile.

## 8. What I did not check

- The inputs listed as refereed were not refereed again, except the class floor.
- Faltings' theorem and Néron's theory are used as published. For (9) I checked only that the sextic has six
  distinct roots.
- Voutier–Yabuta: I read the statement and the normalisation, not the proof.
- The asymptotic statements of §5 and §6 ("for all sufficiently large `q`") rest on the written argument. The
  computations cover `q ≤ 61` exactly and eight large indices p-adically.
- No pair of opposite marks with the same ordinate class occurred in the controls, so that case of §5 was
  checked by argument only.
- The "leading-order example" of the earlier part 3 was not refereed here either.
- The three-support profiles and everything listed as open.

## 9. Reproduction

From the repository root, with Python 3 and PARI/GP 2.17 (`gp`):

```sh
scratch="$(mktemp -d)"
nice -n 19 python3 -B reviews/squares-sector23/part2_constants.py      > "$scratch/constants.out"   # 6 s
nice -n 19 python3 -B reviews/squares-sector23/part2_phase.py          > "$scratch/phase.out"       # 1 s
nice -n 19 gp -fq reviews/squares-sector23/part2_pairs.gp  < /dev/null > "$scratch/pairs.out"       # 10 s
nice -n 19 gp -fq reviews/squares-sector23/part2_family.gp < /dev/null > "$scratch/family.out"      # 5 s
nice -n 19 gp -fq reviews/squares-sector23/part2_curves.gp < /dev/null > "$scratch/curves.out"      # 3 s
nice -n 19 python3 -B squares/sector23/phase_factors.py                > "$scratch/author.out"      # authors
nice -n 19 gp -fq squares/sector23/height_profile.gp < /dev/null      >> "$scratch/author.out"      # authors, 0.5 s
tail -n 1 "$scratch"/*.out
```

Each of the five referee outputs ends with `ALL PASS`.

## Statements safe to put in the README

Paste-ready row:

| Stage | Statement | Level | `s0` | Where |
|---|---|---|---|---|
| I | Magic squares of squares: both axes have rank at least two, and the height and sign conditions in the sector (2,3). (i) On each axis of a primitive magic square of nine distinct integer squares, the two marks of largest canonical height have Gram determinant greater than `5(log e)²/48`, where `e` is the central root. So rank one is impossible on either axis of any magic square of nine distinct squares, with no assumption on the other axis and no primitive-divisor theorem; with the theorem above the only rank patterns left are (2,3), (3,2), (3,3). (ii) If an axis has rank two, the Gram matrix of the opposite axis has least eigenvalue greater than `(log e)/200`, and the primitive relation `c` on the deficient axis has `5 ≤ ‖c‖∞ < 0.652·log e + 0.226`; for a relation supported on two marks, `‖c‖∞ < 2·sqrt((log e + ½ log 2)/log 1201)`. (iii) The signed Gram formula is equivalent to a prime-factor test: four numbers computed from the pair terms must be pairwise coprime positive integers. (iv) Scope of local tests: for every finite set of primes there are infinitely many grids with six integer square cells, all nine cells square in each of those completions, genuine integer contents and depths, an exact relation `(0,q,−1)` with `q` unbounded, and a positive definite opposite Gram matrix; the family fails the single-sign-per-prime test with the exact real term. (v) A board with a two-support relation is a rational point of an explicit curve, one for each coprime odd pair and placement, of genus 185 for the pair `(1,3)` and 569 for `(1,5)`. Open: the exclusion of (2,3), on those curves and for three-support relations | **Refereed** (written proofs, re-derived independently; constants recomputed exactly; the family rebuilt and its three controls reproduced; no board exists to test (i) on, which was tested conditionally on 36 pairs of full lines of squares) | index 2: refereed | [`squares/sector23/PART2.md`](squares/sector23/PART2.md), [`reviews/squares-sector23/REVIEW-PART2.md`](reviews/squares-sector23/REVIEW-PART2.md) |

Safe statements, with levels:

1. **In every 3×3 magic square of nine distinct integer squares, each of the two axial triples of marks has
   rank at least two.** For a primitive square the two marks of largest height on an axis have Gram
   determinant greater than `5(log e)²/48`. *Written proof, independently refereed.* Inputs: the refereed
   one-axis inequalities of the theorem and the elementary centre floor. No primitive-divisor theorem and no
   third-party working paper is used.
2. **The only possible rank patterns are (2,3), (3,2) and (3,3).** *Written proof, independently refereed*
   (statement 1 with the refereed theorem).
3. **If one axis has rank two, the Gram matrix of the other has least eigenvalue greater than `(log e)/200`.**
   *Written proof, independently refereed.*
4. **If one axis has rank two, its primitive relation satisfies `5 ≤ ‖c‖∞ < 0.652·log e + 0.226`; a relation
   supported on two marks satisfies `‖c‖∞ < 2·sqrt((log e + ½ log 2)/log 1201)`.** *Written proof,
   independently refereed.* Consequences by arithmetic, not stated in PART2: a rank-two axis needs
   `e ≥ 1525`, and a two-support relation needs `e > 1.2·10^19`.
5. **The signed Gram formula at given heights, depths and real terms holds for a profile if and only if four
   explicit numbers are pairwise coprime positive integers.** *Written proof, independently refereed*; it is
   a reformulation and excludes nothing by itself.
6. **No test at a fixed finite set of primes excludes all relations `(0,q,−1)`.** For every finite set of
   primes there are infinitely many `q` with a grid on `E_4896` that has six square cells, nine cells square
   in those completions, an exact relation and a positive definite opposite Gram matrix. *Written proof,
   independently refereed*; exhibited for `{2,3,5,7,11,13,17}`. This does not say that one `q` passes at
   every prime.
7. **A board with a two-support relation is a rational point of an explicit curve of genus at least 185**
   (185 for `(1,3)`, 569 for `(1,5)`, 761 for `(3,5)`; each placement). *Written proof, independently
   refereed; genus by exact computation, equal to the earlier independent table.* In the fixed-generator
   family every odd prime of the denominator root must be `1 mod 4`.
8. **Open:** whether the sector (2,3) is empty, on these curves and for relations supported on all three
   marks. The height methods here do not reach it.
