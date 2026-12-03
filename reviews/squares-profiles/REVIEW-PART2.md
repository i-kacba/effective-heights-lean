# Referee report: two-support relations through norm 74

Under review: [`squares/profiles/PART2.md`](../../squares/profiles/PART2.md) as committed on `main` at `573b74b`, with
`two_support.py`, `two_support_descent.py`, `compare_two_support.py`, `two-support-74.csv` and the three `.out`
files. None of these files has changed since. Background: my first review of the same author's census,
[`REVIEW.md`](REVIEW.md) in this folder.

**State of the checks.** Every computation named here had finished before this report was written. Nothing is left
running.

## Verdict

**I could not break it. The quadratic-unit descent of §3 is a correct proof: 70 of the 103 two-support profiles of
norm at most 74 cannot occur on any magic square of nine distinct integer squares, at any height. 33 remain.** The
same descent excludes the profiles `(0,q,1)` for `q` in eight classes modulo 28, at every height and for every
norm. I found no clear defect.

1. **Claim (ii), the descent, as mathematics.** I re-derived every step (§1):
   - the identity `x_n + jd = (1+jd)(A_{n,j}/B_n)²`;
   - coprimality of `A` and `B` at every odd prime, including primes that divide an index;
   - that the unit class is forced at 2;
   - the two factorisations, in `Z[√2]` and `Z[i]`;
   - the reduction at odd primes, with the zero residues and the inert primes treated correctly.

   No step assumes a sign, a placement or primitivity that a genuine board might lack. Non-primitive boards give the
   same `d`. I checked the identities symbolically for `n ≤ 19` (172 checks), including the four resultants that
   control `gcd(A, B)`: each is `±2^k`.
2. **Claim (ii), the computation.** I wrote a third implementation from the definitions, sharing no code with
   `two_support*.py` or `squares/sector23/part3_discs.py`. Its square roots `A_{n,j}` come from the defining
   identity, not from the report's translation formula. Run on all 103 profiles, it gives the same first
   obstructing prime as `two-support-74.csv` in every row, for both tests:
   - three columns: 33 survivors, first failures at `2:30, 5:3, 7:20, 17:6, 23:1, 31:5, 73:2, 103:1, 127:1, 151:1`;
   - middle column alone: 42 survivors.

   The test at 7 for `(0,q,1)` agrees with my hand derivation: the allowed classes are `q ≡ 1, 5, 13, 15, 23, 27
   (mod 28)`. The hand check of `q = 31` reproduces digit by digit: it dies at 7 on the three-column test and passes
   the middle-column test there.
3. **Claim (i)** holds:
   - the 103 profiles are as stated;
   - all 103 size floors `4e⁴ > A^{N²}` were recomputed;
   - the genus formula `24(n₁²+n₂²) − 55` holds in all 103 rows; I certified it independently for the first ten
     curves, and it matches the sector-23 referee's genera for `(1,5)`, `(1,7)` and `(3,5)`;
   - I replayed the bounded search with exact rational arithmetic: 5,036 parameters per curve, no non-boundary
     point on any of the ten curves.
4. **Claim (iii)** holds:
   - 30 survivors have `Z(0)` a rational square;
   - `(0,7,17)`, `(0,49,41)` and `(0,23,65)` survive with only `Z(∞)` square;
   - `(0,1,29)` and `(0,47,37)` have `Z(∞)` square but fail at 2;
   - the second-order coefficient formula holds, checked on six curves;
   - the local-points argument is correct, with the same routine countability step as in my first review.
5. **Claim (iv).** I opened Bremner I, Bremner–Silverman–Tzanakis and Caro–Garcia-Fritz. Each says what the report
   says, up to one immaterial nit (§5). Caro–Garcia-Fritz gives a per-class count that the repository could cite.
   It contradicts nothing here.

| Claim | Verdict | Level after this report |
|---|---|---|
| (i) 103 two-support profiles; size floor `4e⁴ > A^{N²}`; curves and genus `24(n₁²+n₂²)−55`; no non-boundary point of parameter height ≤ 64 on the first ten curves | Correct | Exact computation, replayed independently (genus certified for ten curves, search replayed exactly) |
| (ii) The descent: the 70 profiles with a recorded first obstruction cannot occur at any height | Correct | **Written proof, refereed**; the table reproduced by an independent third implementation |
| (ii) `(0,q,1)`: the test at 7 allows only `q ≡ 1, 5, 13, 15, 23, 27 (mod 28)`; within norm 74 only `q = 5, 29` survive | Correct | **Written proof, refereed**; derived by hand and recomputed |
| (iii) Boundary statements; the two counterexamples to the converse | Correct | Computation recomputed; local-points argument refereed |
| (iv) Literature summary | Accurate for the three sources opened | Checked against the full texts |

This proof will be quoted. The rules of this project require a second, slower referee pass before any claim is announced outside
the repository; this report is the first pass.

## 0. What was done

| Script | Content | Output |
|---|---|---|
| [`part2_identities.gp`](part2_identities.gp) | For odd `n ≤ 19`: integrality and degrees of `B_n`, `F_n`, `A_{n,j}`; `x_n + jd = (1+jd)(A_{n,j}/B_n)²` with the report's translation formula; `ψ_n(e_j) = δ_n(3e_j²−1)^{(n²−1)/4}`; the values at `d = 0`, `d = ∞` and `d = e_j`; the resultants `Res(A_o,A_c)`, `Res(A_o,B_o)`, `Res(B_c,A_c)`, `Res(B_c,B_o)` on 39 (pair, column) cases, and `Res(A_{n,j},B_n)` for `n = 5, 7, 25`, all `±2^k` | [`part2_identities.out`](part2_identities.out) |
| [`part2_descent.py`](part2_descent.py) | Independent implementation of the test, standard library only. Division polynomials of `E_d` at `x = 1` from the textbook recurrence in `F_p[d]` (checked against the group law at 582 values). `A_{n,j}` is the power-series square root, normalised by `A(0)=1`, of `(F_n + jdB_n²)/(1+jd)`, checked to be an exact square of degree `≤ s`. The dyadic unit class is found by brute force over squares modulo 8 in `Z[√2]`, resp. `Z[i]`, and is asserted unique. Every `t ∈ P¹(F_p)` is tested, `5 ≤ p ≤ 307` | [`part2_descent.out`](part2_descent.out) |
| [`part2_q7.py`](part2_q7.py) | The test at 7 alone for `(0,q,1)`, odd `q ≤ 83`; the full `d`-by-`d`, column-by-column table for `q = 31` | [`part2_q7.out`](part2_q7.out) |
| [`part2_curves.py`](part2_curves.py) | Genus certificates over `F_{1000003}` for the first ten curves; the bounded search with exact rational chord-and-tangent arithmetic (no modular masks); boundary values; the size floors for all 103 | [`part2_curves.out`](part2_curves.out) |
| [`part2_boundary.gp`](part2_boundary.gp) | The `d²` coefficient of §4 against the closed form, on six curves | [`part2_boundary.out`](part2_boundary.out) |

I also ran the author's `compare_two_support.py` at the current `main`. Its output is identical to
`two-support-comparison.out`.

## 1. Claim (ii): the descent, step by step

Notation: `R = (1, ℓr)` on `E_d : y² = x³ − d²x`, `x_n = x([n]R) = F_n/B_n²` for odd `n`, `s_n = (n²−1)/2`. In column
`j` the supported row with index `n` has cells `x_n + jd = (1+jd)(A_{n,j}/B_n)²`.

| Step | What is claimed | Check | Verdict |
|---|---|---|---|
| Reduction to the curve | A two-support primitive relation gives `P_0 = [b]R`, `P_± = [a]R` exactly (Bézout on `aP_0 = bP_±`, no torsion ambiguity). `R` is a double because `b` is odd. Scaling `x(R)` to 1 gives `d`, with `1 ± d` squares, so `d = d(t)` for rational `t` | By hand; the curve itself was refereed in the sector-23 review | Correct |
| Missing row | Adjacent placement: `Z = 2x_c − x_o`. Outer rows: `Z = (x_a + x_b)/2`. Hence `Z + jd = (1+jd)[2(A_c/B_c)² − (A_o/B_o)²]`, resp. `(1+jd)[(A_a/B_a)² + (A_b/B_b)²]/2` | By hand | Correct |
| The `A_{n,j}` | `(x_n + jd)/(1+jd)` is a square in `Q(d)`, because odd multiplication preserves the 2-descent classes `x − e`. Its root lies in `Z[d]` by Gauss, with `A(0)=1`, `B(0)=n` | Symbolic for `n ≤ 19`. My implementation computes the root from this identity and finds it exact mod every `p ≤ 307` for all 25 indices up to 73 | Correct |
| Integers `A, B` | `A = A_o B_c`, `B = A_c B_o` (resp. `A_a B_b`, `A_b B_a`), homogenised at a coprime representative of `d`. The common formal degree `s_o + s_c` is `≡ 0 (mod 4)`, so rescaling the representative multiplies `A` and `B` by a fourth power | By hand | Correct |
| Coprimality at odd primes | A common odd prime divides one of `(A_o,A_c)`, `(A_o,B_o)`, `(B_c,A_c)`, `(B_c,B_o)`. On `y² = x³ − x` the `x`-coordinate of `[n]` has a resultant that is a power of the discriminant 64, also when `ℓ ∣ n`. So same-index pairs never share an odd prime. A common pole of `[o]` and `[c]` forces `P̄ = O`, where `B_n = n`. A common zero of `A_{o,j}, A_{c,j}` forces `P̄ = T_j`, where `A_{n,j} = n·B_n` and `B_n(T_j)` is a power of two. So `ℓ` would divide both coprime indices | All four resultants are `±2^k` in every case computed (39 pair-column cases; `n = 5, 7, 25` for the same index) | Correct |
| Coprimality and parity at 2 | The marks lie in the non-zero class of the smooth cusp at 2. The odd Bézout multiple places `R` there too, so `x(R)` is odd and `d ∈ 8Z_2`. Then `A ≡ A(0)`, `B ≡ B(0) (mod 8)` after clearing by an even power of an odd number. `A(0), B(0)` are the two indices, both odd | By hand (the smooth-cusp class is the refereed parity proof) | Correct |
| Factorisation, adjacent rows | `(A+√2B)(A−√2B) = −C²` with coprime factors (`A` odd, `gcd(A,B)=1`) in the PID `Z[√2]`. So `(A+√2B)/(δε)` is a square, with `δε` of norm `−1`: `δ = ±1`, `ε = 1+√2` | By hand | Correct |
| Factorisation, outer rows | `A² + B² = 2C²` with `A, B` odd. Each conjugate factor is divisible by `1+i` exactly once; the quotients are coprime with product `C²`. Units modulo squares are `{1, i}` | By hand | Correct |
| Forced unit class | The quotient is a 2-adic unit, hence a square modulo 8. The report's congruences `U ≡ 1 + 2(V/2)²`, resp. `4 ∣ V`, `U ≡ ±(1 − (V/2)²) (mod 8)`, agree with a brute-force list of squares modulo 8. At most one class passes, always (asserted for all 103). Otherwise the profile fails at 2. That is the case for 30 profiles, all of them excluded by this argument alone | Brute force in `part2_descent.py` | Correct |
| Odd primes | The global square is a square or zero in each completion. At split `p` both embeddings are tested; at inert `p` only the norm, which is the rational condition. `t ↦ d(t)` is a morphism `P¹ → P¹` over `Z[1/2]` (its two forms have no common zero mod an odd prime), so reduction is well defined, `d = ∞` included | By hand | Correct |
| Archimedean place | Unused. It would add the condition `sign(A + √2B) = δ`, a restriction on real `d`; omitting it costs only strength | — | Not needed |

**The test for `(0,q,1)` at 7, derived by hand.** The dyadic class is `δ = (−1)^{(q−1)/2}` for every odd `q`,
since `A(0) = 1` and `B(0) = q` in all three columns. Modulo 7, `t ∈ P¹(F_7)` reaches only `d ∈ {0, ±1}`; the
squares are `{1, 2, 4}` and `√2 ≡ ±3`.

- At `d = 0` all columns equal `(A,B) = (1,q)`. The conditions are: `2q² − 1` a square or 0, `δ(1+3q)` a square
  or 0, `δ(1+4q)` a non-square or 0.
- At `d = 1`, write `L = 2^{(q²−1)/4}`, a non-zero square. Then `B = δL` in all columns, `A = L` in the two
  non-vanishing columns, and `A = qδL` in the vanishing column `j = −1`. The non-vanishing columns pass for either
  `δ`. The vanishing column needs `2 − q²`, `q + 3` and `3(q + 4)` to be squares or 0. The case `d = −1` is the
  reflection.
- Running through `q mod 7` and `δ`: `q ≡ 1, 6` pass for both `δ`; `q ≡ 2` passes only with `δ = −1`; `q ≡ 5` only
  with `δ = +1`; `q ≡ 0, 3, 4` never pass.

So the allowed classes are `q ≡ 1, 15, 13, 27, 23, 5 (mod 28)`, exactly the report's list. The classes 9 and 19 are
the two excluded only through the forced unit. `part2_q7.py` confirms the list from the polynomials, and confirms
that the middle-column test alone allows every class except 9 and 19.

**`q = 31`.** Here `δ = −1` and `L ≡ 1`.

- At `d = 0`, `2q² − 1 ≡ 3` is a non-square.
- At `d = 1` the middle column has `(A,B) = (1,6)` and quotients `4, 2`: it passes. The vanishing column has
  `(A,B) = (4,6)`, and the embedding `√2 ↦ 3` gives `(4 + 18)/(−4) ≡ 5`, a non-square.
- `d = −1` is symmetric.

So `(0,31,1)` dies at 7 under the three-column test and survives the middle-column test there, as stated. Under the
middle-column test it survives every prime up to 307.

**Scope.**
- Exclusion "at every height" means: no rational point of the curve, degenerate or not, satisfies the descent
  conditions. That covers every board of any size, primitive or not, with either endpoint order and any ordinate
  signs.
- The 103-profile list comes from the census of the first report. None of the 29 profiles that the higher-precision
  cusp tests of my first review remove has a zero coefficient, so the list is unaffected by that finding.

## 2. Claim (ii): the computation and its independence

| | Referee (`part2_descent.py`) | `two-support-74.csv` |
|---|---|---|
| Three columns, first obstruction (prime: count) | `0:33, 2:30, 5:3, 7:20, 17:6, 23:1, 31:5, 73:2, 103:1, 127:1, 151:1` | same |
| Middle column alone | `0:42, 2:30, 5:3, 7:9, 17:2, 31:9, 127:2, 151:2, 223:2, 271:1, 281:1` | same |
| Rows differing | **0 of 103** (both tests) | |
| Unit classes | 42 `+ε`, 19 `−ε`, 7 `i`, 5 `1`, 30 none | same labels |
| `(0,q,1)`, `q = 31, 35, 59, 61, 71` | three columns: 7, 7, 7, 127, 151; middle: survives, 31, 31, 127, 281 | same |

**Is the author's cross-check independent?**
- `two_support_descent.py` takes square roots of the reversed multiplication map with PARI and flint. The
  cross-check `squares/sector23/part3_discs.py` evaluates the translated division polynomials pointwise. The two
  are by different authors, share no code and use two different ways to fix the signs of `A_{n,j}`. They are
  independent in the sense of the rules.
- Two caveats. Both implement the test exactly as the report words it, starting from the same written derivation.
  And **at `573b74b` the cross-check could not be run**: `compare_two_support.py` imports `part3_discs.py`, which
  was committed only in `cbfae2a`, 13 minutes later. At the current `main` it runs, and its output is identical to
  the committed `.out`.
- My implementation is a third, derived from the definitions. It uses no translation formula; that formula is
  checked separately and symbolically in `part2_identities.gp`. This closes any doubt about shared derivations.

## 3. Claims (i) and (iii)

**List and sizes.**
- Exactly 103 profiles of `residual-74.csv.gz` have one zero coefficient. All their non-zero coefficients are odd,
  pairwise coprime and prime to 3.
- `4e⁴ > A^{N²}` follows from `N²ĥ(R) < log e + ½log2` (refereed height cap) and `ĥ(R) ≥ μ ≥ ¼ log A`. The bound on
  `μ` is refereed, and I verified all `A` values in my first review.
- The least `e` was recomputed by exact integer fourth roots: all 103 values of `new_floor_power_10` agree; for
  `(0,5,1)` it is `e ≥ 10^19`.

**Curves and genus.**
- The curve is the one refereed in [`reviews/squares-sector23/REVIEW-PART2.md`](../squares-sector23/REVIEW-PART2.md) §5.
- That referee's genera for the odd pairs are 185 for `(1,3)`, 569 for `(1,5)`, 1145 for `(1,7)` and 761 for
  `(3,5)`. All four equal `24(n₁²+n₂²) − 55`, and the curves `(0,5,1)` and `(1,0,7)` here are the `(1,5)` and
  `(1,7)` cases. For even indices that table differs from this formula (89 for `(1,2)`), as it should: the
  derivation needs odd indices, and every profile here has them.
- Riemann–Hurwitz checks out: `3J+3` branch points, each with inertia of order 2, in a degree-32 cover give
  `g = 24J − 7`.
- For the first ten curves I certified the facts it needs over `F_{1000003}` with my own polynomials:
  - degrees `J, J+1, J+1` of the numerators of `Z, Z∓d`;
  - squarefreeness, pairwise coprimality, and coprimality with the square denominator;
  - the zeros `d = ±1`.

**Bounded search.**
- I replayed it with exact rational arithmetic: every `t = u/v`, `gcd(u,v) = 1`, `v > 0`, `max(|u|,v) ≤ 64`, on the
  first ten curves. There are 5,036 finite non-singular parameters on each curve, as stated.
- None makes `Z`, `Z−d` and `Z+d` all rational squares.
- **Scope.** This is a search in a box of parameter height 64 on ten curves of genus 569 to 16,697. It says nothing
  about larger heights, and the report does not claim otherwise.

**Boundaries.**
- `Z(0)` is a rational square for exactly 30 profiles, and all 30 survive. That is forced: a rational point at
  `d = 0` satisfies every descent condition.
- `Z(∞)` alone is square for `(0,7,17)`, `(0,23,65)` and `(0,49,41)`, which survive, and for `(0,1,29)` and
  `(0,47,37)`, which fail at 2. By hand:
  - for `(0,1,29)`: `A(0) = 29`, `B(0) = 1`, `U = −27δ`, `V/2 = 14δ`, so `U` would have to be `1 (mod 8)`; but
    `−27δ ≡ 5` or `3`;
  - for `(0,47,37)`: `U = 57δ`, `V/2 = −5δ`, so `U` would have to be `3`; but `57δ ≡ 1` or `7`.
- `d = ∞` lies over `t = ±i`. So `Z(∞)` square is not a rational point, and the converse "square boundary
  expression ⇒ survival" rightly fails.
- "Every survivor has a square boundary expression" is an observation on this list, and it is labelled as a
  computation.
- The `d²` coefficient `−αβ(U−V)²/(10UV Z(0)^{5/2})` is correct. I derived it by hand (with `α+β = 1`) and checked
  it in `part2_boundary.gp` on six curves, both placements.
- The opposite-axis coefficient `−j²(3m²−S²)/(8Y_0³)` is non-zero because the row middles are positive. The
  limiting opposite mark is a non-zero rational double, since the boundary board's columns are square
  progressions.

## 4. Findings

### (a) Clear defects

None.

### (b) Fixable gaps

1. **Reproducibility at the reviewed commit.** `compare_two_support.py` needs `squares/sector23/part3_discs.py`,
   which was not in `573b74b`. It was committed in `cbfae2a`, so `main` now reproduces. The replay section should
   name this dependency. It already says that `two_support*.py` need `cypari2` and `python-flint`.
2. **Coprimality is right but compressed.** Writing out the four gcds and the resultant fact (the `x`-coordinate of
   `[n]` on `y² = x³ − x` has resultant a power of 2, also when `ℓ ∣ n`) would make §3 checkable line by line.
   `part2_identities.gp` here can serve as the certificate.
3. **The countability step in §4** (local mixed-rank points) is sketched exactly as in the first report: "isolated
   zeros on a sufficiently small disc". Two cases need one sentence each:
   - for words with non-zero sum, multiply by the index of the formal subgroup, so that every logarithm is analytic
     on one fixed disc;
   - at the real place, use the period lattice.

   Routine and true.

### (c) Weak concerns

1. **"Two authors' implementations agree".** Accurate. Both start from the same written test, so the agreement
   validates the code rather than the derivation. The derivation is validated here by the symbolic identities and
   by my implementation, which uses no translation formula.
2. **BST Theorem 1.1** is stated for squarefree `n ≥ 1`; the report writes `n > 1`. Immaterial, since `E_1` has rank
   0.

### (d) Optional

1. **The archimedean sign condition** `sign(A + √2B) = δ` is a further necessary condition, free to add. It
   restricts real `d` but cannot exclude a profile alone, because real points are open.
2. **Caro–Garcia-Fritz, Theorem 1.3, applied to `y² = x³ − D²x` and `(c₁,c₂,c₃) = (1,−2,1)`.**
   - The Kawamata locus of Theorem 1.2 contains no progression of three distinct non-torsion points. Case (b) needs
     `1 + u² = 0`, so `u = ±i`, and then the middle point is `(0,0)`. Case (c) forces equal abscissae up to sign.
     Case (a) contains the identity.
   - So for every squarefree class `n` the number of three-term progressions of abscissae in `E_n(Q)` is at most
     `D_abs^{rk E_n(Q)+1}`. This bounds the number of boards, up to scaling, with an axis in that class.
   - The constant is absolute but not explicit, and the source is an arXiv preprint. It contradicts nothing in the
     repository and gives no emptiness. It could replace weaker per-class counts in the counting sections.
3. A search found Cilleruelo–Granville ([arXiv:math/0608109](https://arxiv.org/abs/math/0608109)), which cites an
   older result that the *ambient* rank must be at least 2. I did not open it. It is weaker than the marked-rank
   statements here and consistent with them. The same search found a general-mathematics arXiv claim of
   non-existence (Hill, [arXiv:2510.08286](https://arxiv.org/abs/2510.08286)) that the 2026 literature does not
   accept. The report rightly does not rely on it.

## 5. Claim (iv): the literature

| Source | What the report says | What the source says | Verdict |
|---|---|---|---|
| Bremner, *On squares of squares*, Acta Arith. 88 (1999) 289–297 (full text read) | §1, pp. 290–291, eqs. (2)–(4): equivalence with three doubled points with abscissae in progression; credits Robertson; low rank restrictive; the `E_1254` progression has negative abscissae; rank-two fibrations later concern partial squares | (2) the general magic square, trivial iff `bc(b²−c²)(b²−4c²)(4b²−c²) = 0`; (3) `E : y² = x(x²−c²)`; "the existence of a magic square of squares is equivalent to the existence of three points in 2E(Q) with x-coordinates in arithmetic progression. This observation appears first to have been noticed by Robertson [6], and seems to be a very restrictive condition, certainly when the rank of E(Q) is small"; the only example found, `(−528, 26136), (−363, 22869), (−198, 17424)` on `y² = x(x²−1254²)` of rank 3, in `E(Q)` but not `2E(Q)`; §2 builds rank-2 curves over `Q(λ)`, `Q(s)` for squared squares failing only on one diagonal | Accurate |
| Bremner, Silverman, Tzanakis, J. Number Theory 80 (2000) (preprint version read, theorem numbering identical) | Thm 1.1: integral progressions, rank-one subgroup, squarefree `n`, torsion allowed; Thms 1.2–1.3: one torsion mark; Thm 1.4: large squarefree twist, free rank one; the remark after 1.1 gives independence of the `E_1254` triple | All as stated. The remark: "these three points are independent, so E(Q) has rank at least 3", rank exactly 3 by `mrank`. Also: "Robertson observed that the existence of such an object is equivalent to … an integral arithmetic progression of three points in 2E(Q)" | Accurate (nit: `n ≥ 1`) |
| Caro, Garcia-Fritz, arXiv:2310.17592 | Thms 1.2–1.3: classify the elliptic translates in the linear `x`-relation surface; bound the complement's intersection with a finite-rank subgroup; a count, no emptiness | Thm 1.2 cases (a)–(d); Thm 1.3: `#(X∖Z)(C) ∩ Γ ≤ D^{rk(Γ)+1}`, `D` absolute | Accurate; see (d) 2 |

Not opened: Bremner II, Spearman, Garcia-Fritz–Pasten, Chan. The conclusion "no result located excludes a rank-two
triple of doubles in progression" cannot be verified as a negative. Nothing I read or found contradicts it.

## 6. Inputs that are not refereed or come from earlier attacks

| Input | Where used | Effect on the exclusions |
|---|---|---|
| The census `residual-74.csv.gz` | The list of 103 | Refereed in my first review at its stated precision; the two-support part is unaffected by the higher-precision finding |
| `squares/sector23/PART3.md` (awaiting review) | §4, "Exact-curve argument" | None |
| `squares/sector23/part3_discs.py` | Cross-check | Replaced here by an independent third implementation |
| Heard (working paper) | Not used in PART2 | — |

The opening summary does not overreach. It says what is excluded, what survives and that rational points on the
remaining curves are open.

## 7. What I did not check

- `two_support.py` and `two_support_descent.py` line by line: they need `cypari2` and `python-flint`, which are not
  installed here. I compared their outputs.
- Genus certificates beyond the first ten curves: I checked only that the genus column follows the formula.
- Bremner II, Spearman, Garcia-Fritz–Pasten, Chan.
- The §4 size and depth table, "proved deductions", beyond reading: it excludes nothing.

## 8. Reproduction

From the repository root (Python 3 standard library; PARI/GP 2.17). Run times: about 80 s for `part2_descent.py`,
140 s for `part2_curves.py`, a few seconds for each of the others. Memory is far below 1 GB.

```sh
cd reviews/squares-profiles
nice -n 19 gp -q -s 1G part2_identities.gp < /dev/null
nice -n 19 python3 -B part2_descent.py --repo ../.. --extra-q
nice -n 19 python3 -B part2_q7.py
nice -n 19 python3 -B part2_curves.py
nice -n 19 gp -q -s 1G part2_boundary.gp < /dev/null
(cd ../../squares/profiles && nice -n 19 python3 -B compare_two_support.py)    # author's cross-check, current main
```

## Statements safe to put in the README

Paste-ready status-table row (replaces the current `squares/profiles/PART2.md` row):

| II | Magic squares of squares, two-support relations in the sector (2,3). (i) The 103 two-support profiles of norm at most 74 left by the strengthened sieve (coefficients odd, coprime, prime to 3) each give an explicit curve of genus `24(n₁²+n₂²) − 55` (569 for `(0,5,1)`). A board with such a relation has `4e⁴ > A^{N²}` (for `(0,5,1)`: `e ≥ 10^19`). The first ten curves have no non-boundary rational point of parameter height at most 64. (ii) **A global quadratic-unit descent excludes 70 of the 103 at every height**: one square class per column in `Q(√2)` (adjacent rows) or `Q(i)` (outer rows), the unit forced at 2, tested at the odd primes up to 307. 30 fall at 2 and 40 at an odd prime at most 151; 33 remain. For `(0,q,1)` the test at 7 excludes `q` in eight classes modulo 28 at every height and every norm; the allowed classes are `1, 5, 13, 15, 23, 27`. Within norm 74 only `q = 5, 29` survive. (iii) 30 of the 33 have a rational square boundary at `d = 0`, with exact mixed-rank local points nearby at every completion. `(0,7,17)`, `(0,49,41)`, `(0,23,65)` survive with only the alternate boundary expression square. Open: rational points on the 33 curves, and the full-support profiles | (ii) written proof, **refereed** (every step re-derived; identities checked symbolically). The table is reproduced exactly (both tests, all 103 first primes) by an independent third implementation that does not use the report's translation formula. (i) exact computation: genus certified for ten curves, search replayed in exact arithmetic. (iii) written proof, refereed. A second referee pass is needed before outside announcement | index 2: refereed | [`squares/profiles/PART2.md`](squares/profiles/PART2.md), [`review`](reviews/squares-profiles/REVIEW-PART2.md) |

Safe statements with evidence levels:

1. No magic square of nine distinct integer squares has, on either axis, a two-support relation whose profile is one
   of the 70 profiles of norm at most 74 with a recorded obstruction in `two-support-74.csv`. This holds at every
   height. **Written proof, refereed; computation reproduced by an independent implementation.**
2. Together with the census, every two-support relation of norm at most 74 on a rank-two axis has one of 33
   profiles. **Same level; the census is an exact computation refereed in the first review.**
3. No such board has a relation `(0,q,1)` on either axis with `q ≡ 3, 7, 9, 11, 17, 19, 21, 25 (mod 28)`, at any
   height and for any `q`. **Written proof, refereed; derived independently by hand.**
4. Each two-support profile with coprime odd coefficients `n₁, n₂` gives a curve of geometric genus
   `24(n₁²+n₂²) − 55`. **Proof refereed; certificates replayed for ten curves; agrees with the sector-23 referee's
   genera.**
5. For each of the 30 profiles with `Z(0)` a rational square, there are boards of exact marked ranks (2,3) over every
   completion of `Q`, near a rational degenerate board. So no local test at any place excludes these 30.
   **Written proof, refereed.**

Not safe: any statement that the 33 remaining curves have no rational points, or that the descent applies to
full-support relations.
