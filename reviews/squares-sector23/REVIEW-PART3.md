# Referee report: `squares/sector23/PART3.md` (the signed system on profile curves; the three-column unit descent)

Under review: [`squares/sector23/PART3.md`](../../squares/sector23/PART3.md) with
[`part3_discs.py`](../../squares/sector23/part3_discs.py), at commit `cbfae2a`. I refereed it adversarially.
I derived each statement before reading its justification. Every script here was written from the definitions
and shares no code with either author.

**State of the checks.** Every computation named here had finished before this report was written. Nothing is
left running.

## Verdict

**I could not break it. No clear defect. Claims (i) to (iv) hold as stated**, claim (i) in the reading fixed in
[§1.1](#11-the-statement).

1. **(i) The exclusion of `(0,q,1)` for eight classes of `q` modulo 28, at every height.** Correct. §1 is a
   complete proof in my own words; it uses no computation. By hand I get the same eight classes for the fourteen
   odd classes. Three computations agree with the hand table: the closed criterion, exact integer polynomials
   built from the group law, and arithmetic modulo 7 for all odd `q ≤ 139`. The step I thought most exposed, that
   the dyadic place forces one unit class, has a second elementary proof ([§1.4](#14-b-the-dyadic-place)). I also
   tested it on 301 rational points of a rank-one curve, where a wrong unit would have shown.
2. **(iv) The table.** Reproduced exactly by a third implementation: all 103 profiles, both runs, every first
   obstructing place, compared with all 206 rows of the certificate. No difference.
3. **(ii) The signed system on a relation curve.** Correct. It is a statement about the test, not about boards:
   on an exact relation curve the single-sign test has no false positives. It excludes nothing by itself.
4. **(iii) The genus `24(a² + b² − 1) − 31`.** Correct for coprime odd `a, b`, in the three placements. It equals
   the genera of the part 2 review at `(1,3), (1,5), (1,7), (3,5)`. It is false for even indices, which the
   report does not claim.

The opening summary claims nothing beyond what is proved. I report three gaps of exposition (§6 (b)) and some
points of wording.

**What could not be tested.** No magic square of nine distinct squares is known, so there is no board to test
on. The unit statement was tested one column at a time, where rational data exist; the three columns together
were tested only through residues.

## Per-claim table

Levels: **Written, refereed** (written proof, re-derived here); **Exact computation** (reproduced by my own
implementation); **External** (published result, statement used, proof not replayed); **Read** (read once, no
independent derivation).

| # | Claim | Verdict | Level | How checked |
|---|---|---|---|---|
| 1 | §2: the signed roots `A_{n,h}`, `B_n`: squares, integral, parity, translation formula, values at the 2-torsion | Correct | Written, refereed | by hand; exact for odd `n ≤ 27` (`part3_poly.gp` 1) |
| 2 | §2: `U`, `V` are odd and coprime | Correct | Written, refereed; External for the reduction of `[n]` | by hand; resultants `±2^k` for `n ≤ 15` and 16 pairs; 162 integer cases |
| 3 | §2: adjacent rows, the unit class over `Q(√2)`: `a ≡ ±1 mod 8` and `δ = δ_b` | Correct | Written, refereed (two proofs) | by hand twice; brute force over residues; 301 + 27 rational points |
| 4 | §2: outer rows, the unit over `Q(i)`: `a, b ∈ {1,7} mod 8`, `ℓ = [a ≢ b]` | Correct | Written, refereed | by hand; brute force over residues |
| 5 | §3: at 7 the central root is a unit and `d ∈ {0, ±1}` | Correct | Written, refereed | by hand |
| 6 | §3: the hand certificate for `q = 31` | Correct | Written, refereed | by hand |
| 7 | §3: the criterion `B(a,b)` or `B(b,a)` at 7 for every adjacent pair | Correct | Written, refereed | by hand; 159 pairs (`part3_poly.gp` 5) |
| 8 | §3: the table modulo 28; **claim (i)** | Correct | Written, refereed | by hand (§1.7); three computations |
| 9 | §3: the 103 rows: 33 and 42 survivors, both histograms, the rows `(0,q,1)`; **claim (iv)** | Reproduced exactly | Exact computation, three independent implementations | `part3_compare.py` |
| 10 | §3: the finite equivalence; 30 direct, 3 reversed only, 2 lost at the dyadic test | Reproduced exactly | Exact computation | `part3_compare.py` |
| 11 | §3: direct boundary, local points at every place; the Pell family | Correct | Written; the Pell case refereed earlier | read; unit squares exact for six Pell indices |
| 12 | §3: reversed boundary at split places | Correct as stated | Read | residues `d = ±1` pass at the split primes below 100 |
| 13 | §3: no finite set of primes characterises square boundaries | Correct | Read | argument checked |
| 14 | §1: the character lemma | Correct | Written, refereed | by hand |
| 15 | §1: two-support rigidity; **claim (ii)** | Correct | Written, refereed, given Néron's theory | by hand |
| 16 | §1: full support | Correct | Written, refereed | by hand |
| 17 | §1: incompatible sign; the class `q_∞` | Correct, conditional remarks | Read | algebra re-derived; no claim uses them |
| 18 | §4: branch divisor, tangent criterion, genus; **claim (iii)** | Correct | Written, refereed | by hand; exact for 11 pairs; modulo `10^6 + 3` for all 85 pairs of the menu |
| 19 | §4: the middle-cell curves, genera `(q²−1)/4 − 1` and `(q²−1)/8 − 1` | Correct | Written, refereed | degrees and squarefreeness for `q ≤ 11` |
| 20 | Summary and "Open" | Accurate | – | §5 |

## 0. What was done

| Script | Content | Output |
|---|---|---|
| [`part3_lib.gp`](part3_lib.gp) | my building blocks: `x([n]P)` by doubling and differential addition of abscissae; polynomial square roots; the dyadic test by brute force over residues; the residue test | – |
| [`part3_poly.gp`](part3_poly.gp) | the polynomial facts for `n ≤ 27`, resultants, the classes modulo 28 by three routes, `(0,1,q)`, the criterion at 7 for 159 pairs, Pell units | [`part3_poly.out`](part3_poly.out) |
| [`part3_rational.gp`](part3_rational.gp) | the assertions of the descent on rational points: 9 doubles and their multiples; 301 points of a rank-one curve; small points on other columns | [`part3_rational.out`](part3_rational.out) |
| [`part3_table.gp`](part3_table.gp), [`part3_compare.py`](part3_compare.py) | the three-column test for the 103 profiles and the comparison with the certificate | [`part3_compare.out`](part3_compare.out) |
| [`part3_genus.gp`](part3_genus.gp) | the branch data behind the genus formula | [`part3_genus.out`](part3_genus.out) |
| [`part3_character.py`](part3_character.py) | a search for counterexamples to the character lemma (none; no power, see §7) | [`part3_character.out`](part3_character.out) |
| authors' replay, run unchanged | `part3_discs.py` | [`part3_author.out`](part3_author.out) |

All four referee outputs end with `ALL PASS`. The authors' replay passes.

## 1. Claim (i), step by step

### 1.1 The statement

**Refereed input** (the theorem, §1). Write the entries of a magic square of nine distinct squares as
`m + iS + jD`, `i, j ∈ {−1, 0, 1}`. After dividing the roots by their gcd: `m = e²` is odd, `24 | D`, `24 | S`,
`gcd(m, D, S) = 1`, and no cell is zero. The marks of the `D`-axis are `P_i = (m + iS, ±y_i)` on
`E_D : y² = x³ − D²x`, where `y_i` is the product of the three roots of row `i`.

**Statement (i).** If `q ≡ 3, 7, 9, 11, 17, 19, 21, 25 (mod 28)`, then `P_+ ≠ ±[q]P_0`.

This is the profile `(0,q,1)`: an **outer** mark equal to `±q` times the **central** mark. The same proof covers:

- both signs of the relation and any choice of ordinates, because only `x([q]P)` enters;
- the other outer row, by `S ↦ −S`;
- the other axis, by transposition, which exchanges `D` and `S`;
- squares that are not primitive, because scaling the roots is an isomorphism of the curves that preserves the
  relation and `d = D/m`.

It does not cover the central mark being `q` times an outer one, or two outer marks. See §1.9.

### 1.2 The polynomials

Put `E : Y² = X³ − X`, `x = m/D`, `d = D/m = 1/x`, and `R_n(x) = X([n]P)` for `X(P) = x`. For odd `n` let
`ψ_n` be the division polynomial (degree `2r`, `r = (n²−1)/4`, leading coefficient `n`), `R_n = φ_n/ψ_n²`,
and `δ_n = (−1)^((n−1)/2)`.

- For `h ∈ {−1, 0, 1}` the function `(x∘[n] − h)/(x − h)` on `E` has divisor twice a divisor of degree zero
  whose points sum to `n²T_h − T_h = O`, where `T_h = (h, 0)`. So it is a constant times a square. Its value at
  infinity is `1/n²`. Hence `(φ_n − hψ_n²)/(x − h) = Ã_{n,h}(x)²` with `Ã_{n,h}` monic, and integral by Gauss.
- `B_n(d) = d^(2r) ψ_n(1/d)` and `A_{n,h}(d) = d^(2r) Ã_{n,h}(1/d)` are in `Z[d]`, with `A_{n,h}(0) = 1`,
  `B_n(0) = n`, and `(R_n(x) − h)/(x − h) = (A_{n,h}/B_n)²`.
- At a 2-torsion abscissa the even division polynomials vanish, and the odd recurrence gives
  `ψ_n(h) = δ_n k^r` with `k = 3h² − 1`. I checked the induction: the surviving term has sign
  `−δ_{m−1}δ_{m+1} = +1` for `n = 2m+1`, `m` even, and `δ_{m+2}δ_m = −1` for `m` odd; the exponent is `m² + m`.
- Translation by `T_h` sends `x` to `x′ = h + k/(x − h)` and commutes with `[n]`. From
  `R_n(x) − h = k/(R_n(x′) − h)` I get `Ã_{n,h}(x)/ψ_n(x) = ±ψ_n(x′)/Ã_{n,h}(x′)`. Both sides are in lowest
  terms, and `Ã_{n,h}` is monic, so `Ã_{n,h}(x) = (x − h)^(2r) ψ_n(h + k/(x − h))/ψ_n(h)`. This is the report's
  second construction, with the sign fixed.
- Values at the three finite 2-torsion abscissae `x = −1, 0, 1` (that is `d = −1, ∞, 1`). In the column `h`,
  at `x = h`: `A/B = n`. At the other two: `A/B = δ_n`. Also `B_n = δ_n 2^r` at `x = ±1`, `B_n = δ_n` at
  `x = 0`, and `r` is even.

All of this is confirmed exactly for odd `n ≤ 27`, with `R_n` computed from the group law.

**The equations.** If `P_+ = ±[q]P_0`, the cell of row `+` in column `j` is
`(m + jD)(A_{q,h}/B_q)²` with `h = −j`. The three rows are in arithmetic progression in each column, so the cell
of row `−` is `(m + jD)(2B_q² − A_{q,h}²)/B_q²`. The cell `m + jD` is a nonzero square. With `d = u/v` in lowest
terms and `U_h = v^(2r)A_{q,h}(d)`, `V = v^(2r)B_q(d)`:

    2V² − U_h² = W_h²,   h = −1, 0, 1,   W_h a positive integer.

### 1.3 (a) The factorisation and coprimality

In `Z[√2]`: `(U_h + √2V)(U_h − √2V) = −W_h²`. A common prime divisor of the two factors divides `2U_h` and
`2√2V`.

- **Odd primes.** Over `F_p`, `p` odd, `E` has good reduction, and `φ_n`, `ψ_n²` have no common root
  (Silverman, *The Arithmetic of Elliptic Curves*, Exercise III.3.7, applied to the reduced curve; I quote the
  numbering from memory). Equivalently, the reduced rational function is the map induced by `[n]` on the
  `x`-line, which has degree `n²`, so nothing cancels. So
  `Ã_{n,h}` and `ψ_n` have no common root modulo `p`, because `Ã² (x − h) ≡ φ_n` modulo `ψ_n²`. At `x = ∞`, that
  is `d = 0`, the pair is `(1, n)`. Hence `Res(A_{q,h}, B_q) = ±2^k` and `gcd(U_h, V)` is a power of two. **The
  only prime excluded is 2.** I computed the resultants for `n ≤ 15`: all are `±2^k`.
- **The prime 2.** `8 | u` and `v` is odd, because `v_2(D) ≥ 3` and `m` is odd. The exponent `2r` is a multiple
  of 4. So `U_h ≡ 1` and `V ≡ q (mod 8)`. `U_h` is odd, so `√2` does not divide `U_h + √2V`.
- **Primes dividing `q`.** `[q]` is inseparable modulo `p` but still a morphism of degree `q²` on the `x`-line.
  Then `V ≡ 0` at `d ≡ 0` and `U_h ≡ v^(2r)` is a unit. No exception.
- **The prime 3.** Good reduction. Nothing special. The descent does not use 3.
- **Primes dividing `D`:** `d ≡ 0`, the pair is `(1, q)` up to a unit. **Primes dividing `m`** and not `u`:
  `d = ∞`, the pair is `(δ_q q, δ_q)` for `h = 0` and `(1, δ_q)` for `h = ±1`; `V` is a unit. **Primes dividing
  `S`** do not enter: the descent on the `D`-axis uses only `d`.
- **Squares that are not primitive.** Reduce to the primitive square first; `d` does not change.

So the two factors are coprime. `Z[√2]` is norm-Euclidean with units `±(1+√2)^k`. The norm `−W_h²` is negative,
so `k` is odd. With `ε = 1 + √2`:

    (U_h + √2V)/(δ_h ε) = β_h²,   β_h ∈ Z[√2],   δ_h = ±1,   exactly one sign, since −1 is not a square in Q(√2).

### 1.4 (b) The dyadic place

**First proof (the report's).** `β = s + t√2` with `s` odd. Then
`δ(U + √2V)(√2 − 1) = δ((2V − U) + (U − V)√2) = (s² + 2t²) + 2st√2`, which is `(1, 0)` or `(3, 2)` modulo
`(8, 4)`. With `(U, V) ≡ (1, q)` I checked the four classes of `q` modulo 8: the only solution is `δ = δ_q`.
For a general pair `(U, V) ≡ (a, b)` the sixteen cases give: solvable exactly when `a ≡ ±1 (mod 8)`, and then
`δ = δ_b`. My code finds the same by brute force over the residues of all squares.

**Second proof (mine, elementary).** `U` and `W` are odd and `gcd(U, V) = 1`. Put `X = (U+W)/2`,
`Y = (U−W)/2`. Then `X² + Y² = V²` with `gcd(X, Y) = 1`. So `|V| = ρ² + σ²` with `ρ, σ` coprime of opposite
parity, hence `|V| ≡ 1 (mod 4)`, and `U = ±(ρ² − σ²) ± 2ρσ = ±((ρ ± σ)² − 2σ²) ≡ ±1 (mod 8)`. On the other hand
`β²` is positive in both real embeddings and `|U| < √2|V|`, so `δ = sign(V)`. Together: `δ ≡ V (mod 4)`. With
`V ≡ q (mod 8)` this is `δ = δ_q`. The two proofs agree, and the second shows that the dyadic test contains
nothing else.

**All variants.**

- Signs of the marks and of the relation: they do not enter; `U_h`, `V` are fixed polynomials in `d`.
- The sign of `U_h` is immaterial: `(−U + √2V)/(δε) = (β′/ε)²`, where `β′` is the conjugate of `β`. The sign of
  `V` is not: it is the class. The normalisation `B_q(0) = q` is what the residue `V ≡ q` uses.
- All three columns have the same `V`, hence the same `δ`.
- The other outer row, the other axis: the same equations with `S ↦ −S`, or with `D` and `S` exchanged.
  `8 | S` holds as well.
- `D < 0`: `8 | u` still holds, and the set `{0, ±1}` of §1.6 is symmetric.

### 1.5 (c) The archimedean places

The square `β_h²` is totally positive. This gives `sign(V) = δ` and nothing else, since the product of the two
embeddings is `W_h² > 0`. So there is no archimedean contradiction, and no archimedean freedom: the class read
at the real place equals the class read at 2, by the identity `|V| ≡ 1 (mod 4)` of §1.4. The report does not
discuss the real place. Nothing is missing; see (d1) for a corollary.

### 1.6 (d) The prime 7

- **`7 ∤ e` on a primitive board.** If `7 | m`, two opposite cells sum to `2m ≡ 0`, so `c` and `−c` are both
  squares modulo 7. As `−1` is not a square modulo 7, every cell is `0` modulo 7, hence `7 | m, D, S`. This
  contradicts `gcd(m, D, S) = 1`. The refereed fact used is the primitive normal form of the theorem, §1. The
  same argument is in the refereed review of the profile curves, for 43.
- **`d ∈ {0, 1, −1}` modulo 7.** `m ± D` are cells, so `1 ± d` are squares modulo 7, zero allowed. The squares
  are `0, 1, 2, 4`; `1 + d` allows `d ∈ {6, 0, 1, 3}`, `1 − d` allows `d ∈ {1, 0, 6, 4}`. There is no chart at
  infinity because `7 ∤ m`.
- **Reduction.** 7 splits in `Q(√2)`, with `√2 ↦ t = ±3`. Both images of `β_h²` are squares in `F_7`, zero
  allowed. So `(U_h + tV)/(δ_q(1 + t))` is a square modulo 7 for `t = 3` and `t = −3`, in each column.

### 1.7 (e) The evaluation and the classes

Up to nonzero squares (`v^(2r)`, `2^r`):

- **`d ≡ 0`:** `(U_h, V) ≡ (1, q)` in all three columns. Test `F0`: `(1 + tq)/(δ_q(1 + t))` is a square for
  `t = ±3`. The raw value is `2q² − 1`.
- **`d ≡ 1`:** in the column `h = 1`, whose base cell `m − D` vanishes modulo 7,
  `(U, V) ≡ δ_q(q, 1)`. The factor `δ_q` cancels against the unit. Test `F1`: `(q + t)/(1 + t)` is a square for
  `t = ±3`. The raw value is `2 − q²`. In the other two columns `(U, V) ≡ (1, δ_q)`, and the quotient is `1` or
  `(t−1)/(t+1) = (√2 − 1)²`: always a square.
- **`d ≡ −1`:** the same with the columns `h = ±1` exchanged.

`F0` depends on `q` modulo 7 and on `δ_q`, `F1` on `q` modulo 7. So the answer has period exactly 28. By hand,
with `1/(1+3) = 2` and `1/(1−3) = 3` modulo 7:

| `q mod 7` | `2(1+3q)`, `3(1−3q)` | `F0` holds for | `2(q+3)`, `3(q−3)` | `F1` |
|---|---|---|---|---|
| 0 | 2, 3 | no `δ` | 6, 5 | no |
| 1 | 1, 1 | `δ = +1` | 1, 1 | yes |
| 2 | 0, 6 | `δ = −1` | 3, 4 | no |
| 3 | 6, 4 | no `δ` | 5, 0 | no |
| 4 | 5, 2 | no `δ` | 0, 3 | no |
| 5 | 4, 0 | `δ = +1` | 2, 6 | no |
| 6 | 3, 5 | `δ = −1` | 4, 2 | yes |

So `d ≡ 0` survives for `q ≡ 1, 5, 23, 27 (mod 28)` and `d ≡ ±1` for `q ≡ 1, 13, 15, 27`. The classes with no
surviving residue are **3, 7, 9, 11, 17, 19, 21, 25**: the eight classes of the report. Its table of surviving
discs is right in every row.

**By code.** `part3_poly.gp` 3 runs the general residue test at 7 on all of `P¹(F_7)`. It agrees with the hand
criterion for all odd `q ≤ 139`, and with the exact integer polynomials for `q ≤ 27`.

**Which column does the work.** Rational residues alone exclude no class at 7. The unit in the middle column
alone excludes `q ≡ 9, 19`, as in the other author's report. The other six classes need the vanishing column.

### 1.8 Tests on rational data

**A. Doubles and their multiples.** Nine points `P = (b², abc)` from progressions of squares (for example
`127², 145², 161²` on `E_4896`), and `qP` by PARI's group law, `q = 3, …, 13`:

- the 324 identities `(x(qP) + jD)/(x(P) + jD) = (U_h/V)²` and
  `(2x(P) − x(qP) + jD)/(x(P) + jD) = (2V² − U_h²)/V²` hold exactly;
- `gcd(U_h, V) = 1`, `U_h ≡ 1`, `V ≡ q (mod 8)` in all 162 cases;
- all 371 prime factors below `10^5` of the numbers `2V² − U_h²` are `±1 (mod 8)`, as coprimality requires.

In none of the 162 columns is the reflected cell a square, so the unit statement itself is not exercised here.

**B. A curve where the hypotheses hold infinitely often.** For `q = 3` the middle column is the genus-one curve
`W² = 2B_3(T)² − A_3(T)²`, `T = d²`, `A_3 = 1 + 6T − 3T²`, `B_3 = 3 − 6T − T²`. It has rank one. The descent
makes three predictions on its rational points, and none of them is local:

1. `(U + √2V)/(δε)` is a square in `Q(√2)` for exactly one `δ`, and `δ = sign(V)`;
2. if `T ∈ 8Z_2` then `δ = δ_3 = −1`, so `B_3(T) < 0`: the point lies on the real component through `T = 1`,
   never on the component through `T = 0`. Nothing local forbids the latter: the curve has 2-adic points with
   `T ∈ 8Z_2` (17 is a 2-adic square) and rational points on both real components;
3. no point has `1/T ∈ 8Z_2`. That chart is the profile `(0,1,3)`, where `U ≡ 3 (mod 8)` fails the dyadic test,
   although the curve has 2-adic points there (`−7` is a 2-adic square).

I generated 301 values of `T` from the multiples `kG`, `|k| ≤ 150`, and the torsion, with up to 9,299 digits.

- Prediction 1 holds at all 301.
- 19 points have `T ∈ 8Z_2`. At each one `(U, V) ≡ (1, 3) (mod 8)`, `V < 0`, the quotient with `δ_3` is a
  square, and the residue test at 7 holds. None lies on the component through `T = 0`, which carries 151 of the
  301 points. The same holds for all 38 points with `T ∈ 4Z_2`.
- No point has `1/T ∈ 8Z_2`.

A wrong unit class would have failed here with overwhelming likelihood: the points split evenly between the two
real components.

**C.** A direct search for small points on the nine curves `W² = 2B_q(d)² − A_{q,h}(d)²`, `q = 3, 5, 7`, gives
27 point-column pairs; prediction 1 holds at each. The only ones with `d ∈ 8Z_2` are the Pell boundary `d = 0`,
`q = 5`.

### 1.9 What claim (i) does not say

- **Six odd classes remain:** `q ≡ ±1, ±5, ±13 (mod 28)`. The Pell indices `5, 29, 169, 985, 5741` are all
  `1` or `5` modulo 28, and their unit quotient at `d = 0` is a genuine square in `Q(√2)`.
- **Already known:** even `q` (parity), `3 | q` (the test at 3), `q < 5` (the norm-five lemma). The new content
  is `q ≥ 7` prime to 6 in the eight classes. The classes `9, 19` are in the other author's report.
- **Other placements.** For `(0,1,q)`, the central mark equal to `±q` times an outer one, the same proof gives:
  impossible if `q ≡ ±3 (mod 8)`, and impossible if `q ≡ ±1 (mod 8)` lies in the same eight classes modulo 28.
  This is the report's criterion `B(a,b)` or `B(b,a)` with `(a, b) = (q, 1)`; I checked it by hand and by code
  (`part3_poly.gp` 4). It is not part of the claim under review. For two outer marks the descent is over
  `Q(i)` and there is no statement modulo 28.

## 2. Claim (iv): the table

**My implementation.** For each prime `5 ≤ p ≤ 307` and each index `n`: `x([n]P)` as a rational function over
`F_p` by a Montgomery ladder on abscissae (doubling and differential addition, nothing else); `ψ_n` as the
polynomial square root of the denominator with `ψ_n(0) = δ_n`; `Ã_{n,h}` as the monic square root of
`(φ_n − hψ_n²)/(x − h)`. The leading coefficient of `ψ_n` is checked to be `n` whenever `p ∤ n`. No division
recurrence and no translation formula is used. The first author evaluates the recurrence pointwise; the second
takes polynomial roots with PARI and FLINT.

**The test**, as I derived it. Adjacent rows with central mark `[a]R` and outer mark `[b]R`:
`U = A_{b,h}B_a`, `V = A_{a,h}B_b`, `2V² − U² = □` in each column, unit `δ_b ε`, and `a ≡ ±1 (mod 8)`. Outer
rows: `U² + V² = 2□`, `(U + iV)/((1+i)i^ℓ) = □` in `Z[i]`, `a, b ∈ {1, 7} (mod 8)`, `ℓ = 0` exactly when
`a ≡ b`. The base point runs over `d ∈ P¹(F_p)` with `1 ± d` squares, and `d = ∞` when `−1` is a square. Zero
residues pass. I verified the coprimality proof for general pairs (the four cases of a common zero, and the
2-torsion abscissae) and the resultants for 16 pairs.

**Result.**

| First obstruction | 2 | 5 | 7 | 17 | 23 | 31 | 73 | 103 | 127 | 151 | 223 | 271 | 281 | Survive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Three columns | 30 | 3 | 20 | 6 | 1 | 5 | 2 | 1 | 1 | 1 | – | – | – | 33 |
| Middle column | 30 | 3 | 9 | 2 | – | 9 | – | – | 2 | 2 | 2 | 1 | 1 | 42 |

- Every one of the 103 profiles has the same two first places as the certificate, in both orientations.
- Middle-only run: 30 dyadic failures, 2 by rational squares alone, 29 by the unit test, 42 survivors.
- `(0,q,1)`: `5` and `29` survive; `31, 35, 59` fail at 7 (classes 3, 7, 3); `61` at 127; `71` at 151.
- The finite equivalence holds on the 103 rows. 30 survivors have the direct square. `(0,7,17)`, `(0,23,65)`,
  `(0,49,41)` have only the reversed one. `(0,1,29)` and `(0,47,37)` have a square and fail at 2.

**Scope.** Passing is a necessary condition, tested at the primes 5 to 307. The 103 rows come from the residual
list of norm at most 74, which was refereed separately; that list depends on the precision of its tests. The
proofs of exclusion do not depend on the enumeration: each excluded profile is excluded at every height by its
own residue computation.

## 3. Claim (ii): the signed system on a relation curve

**The character lemma.** Correct. After removing the square content of a row, its three cells are pairwise
coprime and odd. A prime `p ≥ 5` of a common nontrivial class needs a cell of odd valuation in every row:

- `p | D`: only one row can vanish modulo `p`, by primitivity.
- `p | S`, `p ∤ D`: only one column can vanish, and after its square content at most one of its cells is
  divisible by `p`.
- `p ∤ DS`: the three cells form a permutation, their sum is `3m`, so `p | m`; then the middle row vanishes only
  at `m = e²`, of even valuation.

Every hypothesis is used: square contents on both axes, `m = e²`, cells prime to 6.

**Two supports.** With `f` of divisor `a(P_i) − b(P_j) − (a−b)(O)` and `J(T) = f(T)/f(−T)`:

- `2aR_{ki} − 2bR_{kj} = log|J(T)|`. The divisor is `−div J`, the Néron function of a principal divisor is
  `−log|·|`, and oddness kills the constant. This agrees in sign with (11) of part 2, which the part 2 review
  verified to 50 digits.
- Galois: `σJ(T) = J(T)^(χτ(σ))`. If `χ ≠ τ`, `J(T)` has norm one in a real quadratic field.
- The row `k` of the kernel equation writes `log|J(T)|` as an integral combination of logarithms of primes,
  whatever signs are chosen. So `|J(T)|` is rational, `J(T) = ±1`, and the coefficient of `log 2` vanishes:
  `a(s − 2 + v_2(k−i)) = b(s − 2 + v_2(k−j))`.
- `k = 0`: the factors are equal, and `a ≠ b`. `k = ±1`: the factors are consecutive integers and `a, b` are odd.
  Both impossible. So `χ = τ` and the lemma applies.

**Three supports.** Projection to character spaces: a character carried by one mark would make it torsion. No
Gram equation is needed.

**Scope.** The statement is: a primitive frame with six square contents, whose algebraic marks satisfy an exact
relation with the real orientation used in the test, passes the single-sign equation only if it is a board. It
does not exclude any board, and it says nothing off the relation curve or for an incompatible real
orientation. The report says both.

## 4. Claim (iii): the genus

With `u = R_a(x)`, `v = R_b(x)` and `Z = 2u − v`, `2v − u` or `(u+v)/2`, the root curve is the `(Z/2)^5` cover
of the `x`-line given by `(x−1)/x`, `(x+1)/x` and `C_j = (Z+j)/(x+j)`.

- `Z` has degree `a² + b² − 1`: a simple pole at infinity with leading coefficient `(2b² − a²)/(a²b²)`, its
  mirror, or `(a² + b²)/(2a²b²)`, never zero, and double poles at disjoint torsion abscissae.
- `Z + j` has a simple zero at `x = −j`, with derivative `2a² − b²`, its mirror, or `(a²+b²)/2`.
- **Tangencies, adjacent case.** A double zero needs `v = 2u + j` and `b·Y([b]P) = 2a·Y([a]P)`. I re-derived
  `u = −j(a²+b²)/c` for `j = ±1` and `u² = (b² − 2a²)/(2c)` for `j = 0`, `c = 2b² − a²`. Then `[a]P` and `[b]P`
  lie in different cosets of the kernel of reduction at 2 (`E_1` and `T_0 + E_1` for `j = 0`; `T_0 + E_1` and
  `T_j + E_1` for `j = ±1`), which odd multiplication preserves. But `[ab]P` lies in both. Correct.
- **Tangencies, outer case.** `j = 0` forces 2-torsion. For `j = ±1`, `w = u + j` satisfies
  `w + 2/w = 3j(a²−b²)/(a²+b²)`, whose denominator is exactly `(a²+b²)/2 > 1`. So `w`, or a conjugate, has a
  pole at an odd `p | a² + b²`, and there `R_b(u) − R_a(v)` has the unit leading term `2j(a²−b²)/(a²b²)`.
  Correct.
- So there are `3(a² + b² − 2) + 3` branch places of index two, and Riemann–Hurwitz gives the formula. The sum
  of the genera of the 31 quadratic quotients gives the same number.

**Computation.** For 11 pairs exactly over `Q`, and for all 85 pairs of the menu modulo `10^6 + 3`, in the three
placements: every zero is simple, none is a pole or a branch value.

**Comparison with the part 2 review.** Its table has 185, 569, 1145 for `(1,3), (1,5), (1,7)` and 761 for
`(3,5)`: equal to the formula. It also has 89, 377, 857 for `(1,2), (1,4), (1,6)`, where the formula would give
65, 353, 833. So the restriction to odd indices is necessary, and the report states it.

## 5. The summary, the statement I sign, its inputs

The first paragraph of the summary states (i), (ii), (iii) with their hypotheses. The second states (iv) as an
exact computation. The third says what is open. Nothing is overstated. Two sentences should be clearer:
see (c1), (c2).

**The statement I sign.**

> Let nine distinct positive integer squares form a 3×3 magic square, with entries `m + iS + jD`,
> `i, j ∈ {−1, 0, 1}`, and let `P_i = (m + iS, ±y_i)` be the three marks of an axis on `y² = x³ − D²x`, where
> `y_i` is the product of the roots of line `i`. If `q ≡ 3, 7, 9, 11, 17, 19, 21 or 25 (mod 28)`, then neither
> outer mark is `±[q]` times the central mark. The same holds on the other axis.

**Complete list of inputs.**

1. The primitive normal form of a board: `m = e²` odd, `8 | D`, `8 | S`, `gcd(m, D, S) = 1`, no zero cell
   (the theorem, §1; refereed twice).
2. On `Y² = X³ − X`: multiplication by an odd `n` on the `x`-line has good reduction at every odd prime
   (Silverman, Exercise III.3.7); the odd division recurrence at the 2-torsion; the divisor of
   `(x∘[n] − h)/(x − h)`.
3. `Z[√2]` is Euclidean, with units `±(1+√2)^k`.
4. Arithmetic modulo 8 and modulo 7.

No computer search, no enumeration, no result of the earlier attacks, no unrefereed input.

## 6. Findings

### (a) Clear defects

None.

### (b) Fixable gaps

1. **Say which mark is multiplied.** "A relation of magnitudes `(0,q,1)`" is defined only by the convention of
   the tables. A paraphrase such as "one mark equal to `±q` times another" is wrong: the central mark equal to
   `q` times an outer one is `(0,1,q)`, with a different dyadic condition, and two outer marks are the Gaussian
   case. State once: an outer mark equal to `±q` times the central mark, either outer row, either axis.
2. **§1, two supports: "coprime and odd" is assumed, the summary says "any two".** Oddness is automatic on a
   frame: every cell is `1 (mod 8)`, so the marks are points over `Q_2` and the refereed parity lemma applies.
   Add that sentence. In the torsion variant, `a ≠ b` no longer follows from distinct abscissae as written; it
   does follow because the marks lie in the kernel of reduction at 2, which is torsion-free (a torsion point
   there would have a multiple of order two, and the three points of order two have integral abscissa). So the
   torsion case is in fact empty. Say so or drop it.
3. **§2, coprimality.** The whole justification is "by the good-reduction multiplication morphism". It is
   correct. Cite the fact used (`φ_n`, `ψ_n²` coprime modulo every odd prime, including `p | n`), and say that 2
   is the only excluded prime and is handled by the oddness of `U`.

### (c) Weak concerns

1. **"This identifies the rational-point obstruction on the curves"** is vague. What is proved: on a relation
   curve the single-sign test is equivalent to the nine cells being squares, so it carries no information
   beyond the existence of a rational point.
2. **"Both belong to an infinite Pell family that passes these descents at every place."** Fine, but `(0,5,1)`
   is also the subject of a separate exclusion elsewhere in the repository (unrefereed at the commit under
   review); a reader should not take "passes" as "possible".
3. **§3, `B(b,a)`** is used for a pair that need not be dyadically admissible. Define `B` as the three displayed
   conditions, with the sign `δ` of its second argument.
4. **The real place is never mentioned in §2.** Nothing is wrong (§1.5), but a reader will look for it.
5. **`seven_control` in `part3_discs.py`** is called an independent test. It compares the closed criterion with
   the recurrence of the same file. It can fail, so it is a real check, but not an independent implementation.
   `part3_poly.gp` 5 repeats it with other code on 159 pairs.
6. **Labels.** The table modulo 28 is headed "Proved here / exact computation with independent cross-check".
   It is a proof; the computation only confirms it.

### (d) Optional

1. **A corollary at the real place.** `δ = sign(V)` gives, on any board with `P_+ = ±[q]P_0`:
   `sign ψ_q(m/D) = (−1)^((q−1)/2)`. For `q ≡ 3 (mod 4)` the abscissa `m/D` lies below the largest real root of
   `ψ_q`, so `D/m` is bounded below by a positive constant depending on `q` (for `q = 3`: `D/m > 0.68`). For a
   general adjacent pair, `sign(A_{a,h}B_b) = δ_b` in each column. This is free and is not used anywhere.
2. **The elementary form of the dyadic step** (§1.4, second proof) could replace the computation modulo
   `(8, 4)`: `|V|` is a hypotenuse.
3. **`(0,1,q)`.** The same proof excludes it for `q ≡ ±3 (mod 8)` and for the same eight classes modulo 28
   (§1.9). It could be stated.
4. **Which column does the work** (§1.7, last paragraph) explains the step from the classes `9, 19` to eight.
5. **Further split primes.** In the table 17, 23, 31, 73, 103, 127, 151 also act. For a fixed prime the set of
   excluded `q` should again be periodic, with a longer period (the values `ψ_q(x)` modulo `p` form an elliptic
   divisibility sequence). How much of the six remaining classes a few more primes remove, uniformly in `q`,
   has not been computed. This is the natural next step for the family `(0,q,1)`.

## 7. What I did not check

- The refereed inputs were not refereed again: the normal form, the parity lemma, the signed Gram formula.
- Néron's theory is used as published. The identity `2aR_{ki} − 2bR_{kj} = log|J(T)|` was not tested numerically
  here; its special case was tested to 50 digits in the part 2 review.
- §3 "direct boundary" and "finite versus unrestricted tests", and §1 "incompatible sign" and "archimedean
  obstruction off the profile graph": read, algebra re-derived, not tested. No claim (i) to (iv) uses them.
- §3 "reversed boundary": only the residues at split primes below 100. The inert primes are not claimed.
- §4, last two paragraphs (the example `q = 5`, the controls): the genera 569, 5, 2 follow from the formulas
  checked here. The rank statement and the Pell statements were refereed in the review of the profile curves.
  The separate Chabauty exclusion of `(0,5,1)` is not under review here.
- The character lemma rests on the written proof. A brute-force search finds no counterexample but has no
  power: among 4,529,459 frames with `e ≤ 85`, none has three row products in one square class, with or without
  the hypothesis on contents (`part3_character.py`).
- The authors' mode `--recompute-independent` needs `cypari2` and `python-flint`; I did not run it. I ran my own
  implementation instead.
- The table uses the primes 5 to 307 only.

## 8. Reproduction

From the repository root, with Python 3 and PARI/GP 2.17 (`gp`; set `GP` to another binary if needed):

```sh
scratch="$(mktemp -d)"
R=reviews/squares-sector23
zcat squares/profiles/residual-74.csv.gz \
  | awk -F, 'NR>1 && ($1==0||$2==0||$3==0){print "["$1","$2","$3"]"}' > "$scratch/menu.txt"
nice -n 19 gp -fq $R/part3_poly.gp     < /dev/null > "$scratch/poly.out"       # 70 s
nice -n 19 gp -fq $R/part3_rational.gp < /dev/null > "$scratch/rational.out"   # 10 s
PART3_IN="$scratch/menu.txt" nice -n 19 gp -fq $R/part3_genus.gp < /dev/null > "$scratch/genus.out"   # 80 s
nice -n 19 python3 -B $R/part3_compare.py "$scratch" > "$scratch/compare.out"  # 2 min, four processes
nice -n 19 python3 -B $R/part3_character.py > "$scratch/character.out"         # 15 s
nice -n 19 python3 -B squares/sector23/part3_discs.py > "$scratch/author.out"  # authors, 12 s
tail -n 1 "$scratch"/poly.out "$scratch"/rational.out "$scratch"/genus.out "$scratch"/compare.out
```

Each of the four referee outputs ends with `ALL PASS`. Measured peak memory: below 50 MB per process.

## Statements safe to put in the README

Paste-ready row:

| Stage | Statement | Level | `s0` | Where |
|---|---|---|---|---|
| II | Magic squares of squares, the three-column unit descent and the signed system on the profile curves. (i) **In a magic square of nine distinct integer squares, no outer mark of an axis equals `±q` times the central mark of that axis when `q ≡ 3, 7, 9, 11, 17, 19, 21, 25 (mod 28)`** (the relation profile `(0,q,1)`; either outer row, either axis, at every height). Proof: with `d = D/m` and `x(qP)/x(P) = (A/B)²`, each of the three cells of the remaining row gives `2V² − U² = W²` with `U`, `V` odd and coprime (multiplication by `q` on the `x`-line of `y² = x³ − x` has good reduction at every odd prime); in `Z[√2]` the factor `U + √2V` is a unit times a square, the unit is fixed at 2, and at 7, where `d ≡ 0, ±1`, the three columns leave no residue in these classes. These are all the odd classes this test at 7 excludes; `q ≡ ±1, ±5, ±13 (mod 28)` remain, among them the Pell indices `5, 29, 169, …`. (ii) On an exact relation curve the single-sign-per-prime Gram test has no false positives: a primitive frame with six square line contents whose marks satisfy an exact relation on two or three of the abscissae passes the test for that oriented relation only if all nine cells are squares. This excludes no board. (iii) The root curve of a two-support relation with coprime odd indices `a ≠ b` has genus `24(a² + b² − 1) − 31` in each of the three placements (185, 569, 1145 for `(1,3), (1,5), (1,7)`; the formula fails for even indices). (iv) Of the 103 two-support profiles of the residual list of norm at most 74, 33 pass the three-column test at every prime from 5 to 307, and 42 pass the middle-column test; among `(0,q,1)` only `q = 5, 29`. Open: rational points on the remaining profile curves; the test off the relation curves | (i)–(iii) written proofs, **refereed** (re-derived in full; the classes by hand and by three computations; the unit statement tested on 301 rational points of a rank-one curve, 19 of them under the exact hypotheses). (iv) exact computation, **reproduced by a third independent implementation** (all 103 profiles, all 206 certificate rows, no difference) | index 2: refereed (not used: the proof is a descent) | [`squares/sector23/PART3.md`](squares/sector23/PART3.md), [`review`](reviews/squares-sector23/REVIEW-PART3.md) |

Safe statements, with levels:

1. **The signed statement of §5.** *Written proof, independently refereed.* Inputs: the primitive normal form of
   a board; good reduction of odd multiplication on the `x`-line of `y² = x³ − x`; the units of `Z[√2]`;
   arithmetic modulo 8 and 7. No search and no unrefereed input.
2. **The same test at 7 excludes no other odd class.** The classes `q ≡ ±1, ±5, ±13 (mod 28)` pass it. *Written
   proof, refereed.*
3. **If the central mark is `[a]R` and an outer mark is `[b]R` with `a, b` coprime (the profile `(0,b,a)`),
   then `a ≡ ±1 (mod 8)`.** In particular the central mark is not `±q` times an outer mark when
   `q ≡ ±3 (mod 8)`, nor when `q` is in the eight classes modulo 28. *Written proof in the report (its general
   criterion), checked here by hand and by code; not among the four claims I was asked to sign, so say
   "refereed as part of the general criterion".*
4. **On an exact relation curve, the single-sign Gram test is equivalent to the nine cells being squares.**
   *Written proof, refereed, given the theory of Néron functions.*
5. **Genus `24(a² + b² − 1) − 31` for coprime odd `a ≠ b`, each placement.** *Written proof, refereed; branch
   data confirmed exactly for 11 pairs and modulo a prime for all 85 pairs of the list.*
6. **33 of the 103 two-support profiles of norm at most 74 pass the three-column test through 307; for `(0,q,1)`
   only `q = 5, 29`.** *Exact computation, three independent implementations.*

What must not be said on its strength:

- Not "the relation `(0,q,1)` is excluded", and not "for most `q`" without the classes: six of the fourteen odd
  classes remain, and the Pell indices pass at every place.
- Not "one mark cannot be `q` times another": the statement is about an outer mark and the central mark.
- Not "two-support relations are excluded", "a rank-two axis is excluded" or "the sector (2,3) is closed".
- Not that 33 profiles "are possible": passing is only necessary, and the primes stop at 307.
- Not that (ii) excludes frames, boards or profiles, or that it holds off the relation curve.
- Not the genus formula for even indices.
- Nothing about the existence of a magic square of squares.
