# Second (slow) referee report: four all-height exclusions of relation profiles

Under review, each already refereed once with the verdict "no clear defect":

1. [`squares/profile-curves/PART2.md`](../../squares/profile-curves/PART2.md): no axis carries a relation of
   magnitudes `(0,5,1)`. First report: [`REVIEW-PART2.md`](../squares-profile-curves/REVIEW-PART2.md).
2. [`squares/profiles/PART3.md`](../../squares/profiles/PART3.md), part (i): no relation of magnitudes `(1,0,7)`.
   First report: [`REVIEW-PART3.md`](../squares-profiles/REVIEW-PART3.md).
3. [`squares/sector23/PART3.md`](../../squares/sector23/PART3.md), part (i): no relation `(0,q,1)` for
   `q ≡ 3, 7, 9, 11, 17, 19, 21, 25 (mod 28)`. First report: [`REVIEW-PART3.md`](../squares-sector23/REVIEW-PART3.md).
4. [`squares/profiles/PART2.md`](../../squares/profiles/PART2.md), section 3: the quadratic-unit descent that excludes
   70 of the 103 two-support profiles of norm at most 74. First report:
   [`REVIEW-PART2.md`](../squares-profiles/REVIEW-PART2.md).

The base is the twice-refereed [`squares/THEOREM.md`](../../squares/THEOREM.md); its sections 1 and 2 are taken as
given, and section 1 below lists exactly which of its statements each proof uses.

**Order of work.** I read the four authors' reports, wrote out each chain by hand and ran my own computations
before opening any of the first referees' reports. Section 8 says where I then agreed, disagreed, or checked
something they had not.

**State of the checks.** Every computation named here had finished before this report was written. Nothing is left
running.

## Verdict

**No clear defect in any of the four results. Each is a complete proof, and I would sign each in the form given in
section 9.** I found no step that silently assumes primitivity, a sign, a placement, an ordering of the entries,
positivity, or that the relation is primitive.

| # | Result | Verdict | Level after this report |
|---|---|---|---|
| 1 | `(0,5,1)` excluded at every height | Correct | Written proof with exact certificates, **refereed twice**; unconditional |
| 2 | `(1,0,7)` excluded at every height | Correct | Written proof, **refereed twice**; every finite input recomputed; unconditional |
| 3 | `(0,q,1)` excluded for eight classes of `q` modulo 28 | Correct | Written proof, **refereed twice**; uses one published statement on division polynomials |
| 4 | 70 of the 103 two-support profiles of norm at most 74 excluded | Correct | Written proof, **refereed twice**; the finite test reproduced on all 103 profiles by a fourth implementation |

What I add to the first reports:

- **Result 1.** A third, method-independent computation of the 3-adic logarithms: exact rational Riemann–Roch on
  small relations instead of multiplication by `#J(F_3)` or Cantor arithmetic over an extension. It reproduces the
  authors' matrix `M` modulo 9 entry for entry. I also give a second certificate that the twelve `S`-unit classes
  span, which does not rest on `bnfcertify` (section 5.3).
- **Result 2.** The proof needs less than the reports say: no Bézout generator, no coprimality theorem for the
  multiplication polynomials (a resultant replaces it) and not even the value of the first Gaussian unit
  (section 2).
- **Results 3 and 4.** The one published input (coprimality of the multiplication polynomials after reduction) is
  now checked against sources, with the exact statement quoted; it is needed only in characteristic at least 5
  (section 6).
- **Wording.** Four fixable gaps and three weak concerns, none affecting a statement (section 7).

## 0. What was recomputed

All code is mine, written from the definitions. I did not read or call the authors' or the first referees' scripts.
The authors' table `two-support-74.csv` is read as data only (profiles and claimed primes).

| Script | Content | Output |
|---|---|---|
| [`common.gp`](common.gp) | Division polynomials of `Y² = X³ − X` by the standard recurrence; the monic roots `a_{n,h}`; reversal to the chart `d = 1/x` | – |
| [`common_checks.gp`](common_checks.gp) | The code above against PARI's library and group law; `Res(φ_n, ψ_n²)` for `n ≤ 11`; the duplication identities; the dyadic step for `(0,1,5)` and `(1,0,5)` | [`common_checks.out`](common_checks.out) |
| [`result2.gp`](result2.gp) | `(1,0,7)`: `A, B` from the definitions, checked against the group law on `E_d` over `F_p`; homogeneous resultant; the Gaussian factorisation; `F_j(π)`; residues modulo 8 and 5; `E(Q)` | [`result2.out`](result2.out) |
| [`descent.gp`](descent.gp) | The three-column test for any placed pair at any odd prime; the dyadic unit by brute force modulo 8 | – |
| [`result3.gp`](result3.gp) | `(0,q,1)` at 7 for every odd `q ≤ 141`; the hand criterion; boundary values and the translation formula over `Z` for `n ≤ 15` | [`result3.out`](result3.out) |
| [`result4.gp`](result4.gp) | All 103 placed pairs, the dyadic test and every prime from 5 to 307; comparison with all 206 rows of the authors' table | [`result4.out`](result4.out) |
| [`result1_curve.gp`](result1_curve.gp) | `(0,5,1)`: `A, B, f`; discriminant; rational points; `#H(F_{3^j})`, `j ≤ 5`; `#J(F_3)` | [`result1_curve.out`](result1_curve.out) |
| [`result1_selmer.gp`](result1_selmer.gp) | The fake 2-Selmer bound: field, `S`-units, local images at 2 and at the real place from my own local points, the count; two certificates for the unit group | [`result1_selmer.out`](result1_selmer.out) |
| [`result1_logs.gp`](result1_logs.gp) | The 3-adic logarithms of the four classes by exact Riemann–Roch; the annihilating differential | [`result1_logs.out`](result1_logs.out) |

All runs used PARI/GP 2.17.4, one process at a time. The last three outputs in the list of section 11 were produced
on the project's second machine, because the first one was short of memory; the scripts are unchanged.

## 1. The common chain

### 1.1 What a board gives, and what is taken from the refereed theorem

Let nine distinct integer squares form a 3×3 magic square. The statements of
[`squares/THEOREM.md`](../../squares/THEOREM.md) used below are exactly these.

- **(T1)** §1, first paragraph. The entries are `m + iS + jD`, `i, j ∈ {−1,0,1}`, with `m = e²` the centre. No entry
  is zero. Distinctness gives `D ≠ 0`, `S ≠ 0`.
- **(T2)** §1, first paragraph. Dividing the nine roots by their gcd `k` gives a *primitive* board, with
  `gcd(m, D, S) = 1`, all roots prime to 6, and `24 | D`, `24 | S`. The map `(x,y) ↦ (x/k², y/k³)` is an isomorphism
  `E_D → E_{D/k²}` over `Q` carrying marks to marks.
- **(T3)** §1, second paragraph. The marks `P_i = (m + iS, ±y_i)` lie on `E_D : y² = x³ − D²x`, and each is the
  double of a rational point.
- **(T4)** §2, "Height comparison" and "Ranks zero, one and two". A nonzero rational double has positive canonical
  height. Hence the group generated by the marks of an axis is torsion-free.
- **(T5)** §2, "Local group facts". On an integral Weierstrass model over a `p`-adic ring, the points with
  `v_p(z) ≥ r > 0`, `z = −x/y`, form a subgroup, with addition `z₁ + z₂ + z₁z₂A(z₁, z₂)`, `A` integral. Consequence
  used here: `[n]z = nz + O(z²)`, so multiplication by a `p`-adic unit `n` preserves the depth of a nonzero point.

Nothing else from the theorem enters: no height bound, no rank statement, no Gram estimate, no positivity
(`m > D + S`), no ordering of the entries.

**Reading of "a relation of magnitudes `(a,b,c)`".** An integer relation `c₋P₋ + c₀P₀ + c₊P₊ = O` among the marks
of one axis, for some choice of ordinate signs, with `(|c₋|, |c₀|, |c₊|) = (a,b,c)`. The four results concern
triples with exactly one zero and the other two entries coprime. By (T4) the same conclusions hold for:

- a relation that is not primitive, since `g·(relation) = O` gives the relation itself;
- a relation up to torsion, since the group has no torsion;
- every choice of ordinate signs, since only abscissae enter below.

**Symmetries.** The set of nine cells `{m + iS + jD}` is unchanged by `S ↦ −S`, by `D ↦ −D` and by `S ↔ D`; these
are the reflections of the square. So:

- the other end of the same axis is the case `S ↦ −S`;
- the other axis, with marks `(m + jD, ·)` on `E_S`, is the case `S ↔ D`.

Each proof below uses only the cell set and (T1)–(T5), all symmetric. I checked that no proof uses `D > 0`,
`S > 0`, `D > S` or `D < S`. The reports state the two symmetries in one clause each ("including endpoint reversal",
"on either axis"); they are correct.

**Non-primitive boards.** The parameter `d = D/x(R)` used below is unchanged by the scaling of (T2), and the
relation is carried along by the isomorphism. So one may assume the board primitive. This is the only use of
primitivity, and each proof makes it explicitly through `8 | d` or `3 | d`.

### 1.2 The generator and the parameter `d`

Suppose two marks of the `D`-axis satisfy `c·P = ±c′·P′` with `c, c′` coprime positive integers. By (T4) the group
they generate is infinite cyclic. Let `R` be a generator. Then `P = ±[c′]R` and `P′ = ±[c]R`: the **multiple** of a
mark is the coefficient of the other one.

- For `(0,5,1)`, `(0,q,1)` and `(1,0,7)` one multiple is 1, so `R` is a mark and `x(R)` is a cell. No Bézout
  argument and no use of (T3) is needed.
- In general `R` is an integer combination of marks, so a rational double by (T3). It is not 2-torsion by (T4). The
  duplication identities `x(2Q) − e = (((x_Q − e)² − (3e² − D²))/(2y_Q))²` for `e ∈ {0, D, −D}` make `x(R)` and
  `x(R) ± D` nonzero rational squares. (Checked by expansion and in `common_checks.gp`.)

Put `d = D/x(R)`. Then `1 ± d` are nonzero rational squares. Write `d = u/v` in lowest terms, `v > 0`.

- **At 2: `8 | u`, `v` odd.** On a primitive board a mark has odd abscissa and `8 | D`, so on the fixed model
  `E : Y² = X³ − X` over `Q_2(√D)` it has a pole of valuation `−v_2(D)`. By (T5), `R` has a pole too, and an odd
  multiple of `R` has the same depth as `R`. So `v_2(x(R)) = 0` and `v_2(d) = v_2(D) ≥ 3`. When `R` is itself a
  mark this is immediate from (T2).
- **At 3: `3 | u`.** The same argument with `3 | D` and abscissae prime to 3. Immediate when `R` is a mark.

### 1.3 The multiplication polynomials

Let `ψ_n, φ_n` be the division polynomials of `E : Y² = X³ − X` and `R_n = φ_n/ψ_n² = X∘[n]`. For odd `n` put
`r_n = (n² − 1)/4`, `δ_n = (−1)^{(n−1)/2}`. The following are used.

- **(M1)** `x∘[n] = φ_n/ψ_n²` on `E` over any field of characteristic not 2, with `φ_n` monic of degree `n²` and
  `ψ_n` of degree `2r_n` with leading coefficient `n`. Published; see section 6.
- **(M2)** Over any field of characteristic not 2, `φ_n` and `ψ_n²` have no common root. Published; see section 6.
  **It is used only in characteristic at least 5**, because `d ≡ 0` at 2 and at 3 by section 1.2, and at `d = 0`
  the relevant pair of values is the pair of coprime indices.
- **(M3)** For `h ∈ {0, 1, −1}`: `φ_n − hψ_n² = (x − h)·a_{n,h}(x)²` with `a_{n,h} ∈ Z[x]` monic. *Proof.* On `E`
  the function `x∘[n] − h` has a double zero at each `P` with `[n]P = (h,0)`, that is at `P ∈ (h,0) + E[n]`. As a
  function of `x` this is a simple zero at `x = h` and a double zero at each of the `2r_n` other abscissae. Gauss's
  lemma gives integrality.
- **(M4)** `B_n(d) = d^{2r_n}ψ_n(1/d)` and `A_{n,h}(d) = d^{2r_n}a_{n,h}(1/d)` lie in `Z[d]`, with `A_{n,h}(0) = 1`,
  `B_n(0) = n`, and `x_n + jd = (1 + jd)·(A_{n,h}(d)/B_n(d))²` for `h = −j`, where `x_n = x([n]R)/x(R)`.
- **(M5)** Values at `d = 1`: `B_n(1) = δ_n 2^{r_n}`; `A_{n,1}(1)/B_n(1) = n`; `A_{n,0}(1)/B_n(1) =
  A_{n,−1}(1)/B_n(1) = δ_n`. Also `A_{n,h}(−d) = A_{n,−h}(d)` and `B_n` is even. *Proof.* I re-derived
  `ψ_n(h) = δ_n(3h²−1)^{r_n}` by induction on the odd recurrence (the surviving term has sign `+1` for `n = 2k+1`,
  `k` even, and `−1` for `k` odd; the exponent is `k² + k`), and the translation formula
  `a_{n,h}(x) = (x−h)^{2r_n}ψ_n(h + (3h²−1)/(x−h))/ψ_n(h)` by comparing monic polynomials with the same simple roots.

**Computed here.** (M1) against PARI's group law on 1260 pairs; `Res(φ_n, ψ_n²) = 2^{n²(n²−1)}` for
`n = 3, …, 11`, so (M2) holds at every odd prime for these `n` ([`common_checks.out`](common_checks.out));
(M3)–(M5) exactly over `Z` for odd `n ≤ 15`, with the square roots taken from the definition and the translation
formula compared afterwards ([`result3.out`](result3.out), last line).

### 1.4 The descent, in the form used by results 2, 3 and 4

Let the two supported rows have multiples `μ` and `ν` (coprime, odd). In column `j`, with `h = −j`, put

    U = A_{ν,h}·B_μ,   V = A_{μ,h}·B_ν     (homogenised at (u, v), common formal degree 2(r_μ + r_ν)).

- **Integers, odd, coprime.** `U ≡ μ`, `V ≡ ν (mod 8)` because `8 | u` and the degree is a multiple of 4. A common
  odd prime `p` of `U, V` gives a point `x₀ = v/u` of `P¹(F_p)` at which one factor of `U` and one factor of `V`
  vanish. If `p | u` then `x₀ = ∞` and the values are `(μ, ν)` times a unit, so suppose `x₀` finite. Four pairs:
  - `(A_{n,h}, B_n)` for the same index `n`: then `φ_n(x₀) = 0 = ψ_n(x₀)` by (M3), against (M2).
  - `(B_μ, B_ν)`: a point `P` above `x₀` has `[μ]P = [ν]P = O`, so `P = O` by Bézout, against `x₀` finite.
  - `(A_{μ,h}, A_{ν,h})` with `x₀ ≠ h`: `[μ]P = [ν]P = (h,0)`, so `P = (h,0)` by Bézout with both indices odd,
    against `x₀ ≠ h`.
  - `(A_{μ,h}, A_{ν,h})` with `x₀ = h`: `a_{n,h}(h) = ±n(3h²−1)^{r_n}`, so `p` divides both indices.

  Primes dividing an index need no separate treatment, because (M2) holds in every odd characteristic.
- **Adjacent placement** (the missing row is the reflection of the outer supported row in the central one;
  `μ` the central multiple, `ν` the outer one). The missing cell divided by the base cell of the generator is
  `2(A_{μ,h}/B_μ)² − (A_{ν,h}/B_ν)²`. Both cells are nonzero squares, so `2V² − U² = W²` with `W` a nonzero integer.
  In `Z[√2]` (norm-Euclidean, units `±(1+√2)^t`) the factors `U ± √2V` are coprime, because `U` is odd and
  `gcd(U,V) = 1`, and their product is `−W²`. So `U + √2V = δ(1+√2)s²` with `δ = ±1` uniquely determined, the odd
  exponent coming from the negative norm.
- **Endpoint placement** (the missing row is the middle one). `U² + V² = 2W²`. In `Z[i]`, `1+i` divides `U + iV`
  exactly once, the quotient is coprime to its conjugate, and `U + iV = (1+i)i^ℓ s²`, `ℓ ∈ {0,1}`.
- **The unit is forced at 2.** Comparing coefficients, `δ(2V−U) = x² + 2y²` and `δ(U−V) = 2xy` with `x` odd, so
  `(δ(2V−U) mod 8, δ(U−V) mod 4) ∈ {(1,0), (3,2)}`. With `(U,V) ≡ (μ,ν)` this holds for no `δ` unless
  `μ ≡ ±1 (mod 8)`, and then exactly for `δ = δ_ν`. For endpoints, `(U, V) mod 8` must be `(1,1)` or `(7,7)` for
  `ℓ = 0` and `(1,7)` or `(7,1)` for `ℓ = 1`. I derived both tables by hand; `descent.gp` re-derives them by brute
  force over residues, with no closed formula.
- **Reduction at an odd prime `p`.** `d` reduces to a point of `P¹(F_p)` with `1 ± d` squares (zero allowed);
  `d = ∞` is possible only if `−1` is a square modulo `p`, because `1 − d²` is a rational square. A global square
  is a square or zero in each residue field. At a split prime both embeddings are tested. At an inert prime the
  unit condition is equivalent to the rational one, since an element of `F_{p²}` is a square exactly when its norm
  is. Zero residues are allowed throughout, which only weakens the test.

Every step is a necessary condition on a board. A profile is excluded when, at one prime, no residue of `d` passes
in all three columns, or when no unit class is possible at 2.

## 2. Result 2: no relation of magnitudes `(1,0,7)`

**Chain.**

1. *Board to equation.* The relation is `P₋ = ±[7]P₊` or `P₊ = ±[7]P₋` (section 1.1, (T4)). Take `R` to be the mark
   with multiple 1, an outer mark. Then `x(R) = m ± S` is a cell, and `x(R) ± D` are cells (T1). Put
   `d = D/x(R) = u/v`: `8 | u`, `v` odd (T2), `d ≠ 0`, and `1 ± d` are nonzero rational squares.
2. *Middle column.* The centre `m` is the mean of the outer abscissae: `m/x(R) = (1 + x₇)/2` with
   `x₇ = (A/B)²`, `A = A_{7,0}`, `B = B_7`, polynomials in `T = d²` with `A(0) = 1`, `B(0) = 7`. So
   `A² + B² = 2W²` for the homogenised integer values.
3. *Coprimality.* `Res_T(A, B) = 2^{294}`, both of degree 12, so the homogeneous values at coprime `(u², v²)` have
   no common odd prime; both are odd. **This is a finite computation; (M2) is not needed.**
4. *First factorisation.* `A + iB = (1+i)i^ℓ s²` in `Z[i]` (section 1.4).
5. *Second factorisation.* `(A + iB)/(−1+i) = −F₁F₂F₃F₄` in `Z[i][T]` with `F₁ = T − π`, `π = 1 + 2i`, and
   `F₂(π), F₃(π), F₄(π) = 4, 1024, 1024π`. Homogenised, the product of the four factors is a unit times a square.
6. *Valuations of `F₁ = u² − πv²`.* A Gaussian prime `𝔭` dividing `F₁` and another factor does not divide `v`
   (else it divides `u`), so `u²/v² ≡ π` and `𝔭 | F_j(π)`: `𝔭` lies above 2 or `𝔭 = π`. Elsewhere `v_𝔭(F₁)` is even.
   Above 2, `F₁ ≡ −π (mod 8)` is a unit. At `π`: `v_π(F₁) = 1` if `5 | u` and `0` otherwise. At `π̄` the general
   argument already gives an even valuation.
7. *Class.* So `u² − πv² = i^ε π^j s′²`, `ε, j ∈ {0,1}`. Squares of odd-norm Gaussian integers are
   `(1,0), (3,4), (5,4), (7,0)` modulo 8 (real, imaginary). `−π = (7,6)` is neither a square nor `i` times one, so
   `j = 1`. Then `(u² − πv²)/π ≡ −1 = (7,0)`, a square and not `i` times one, so `ε = 0`.
8. *Norm.* `(d² − π)/π` is a square in `Q(i)`, so `(d⁴ − 2d² + 5)/5 = z²` with `z` rational, and
   `(X, Y) = (5d², 25dz)` is a rational point of `E : Y² = X(X² − 10X + 125)`.
9. *The curve.* `E(Q) = {O, (0,0)}`. Hence `X = 0`, `d = 0`, `D = 0`, contradicting (T1).

**Inputs.** (T1), (T2), (T4); (M1) for `n = 7`, which gives the identity of step 2; the polynomial computations of
steps 3 and 5; unique factorisation in `Z[i]`; `E(Q)`. The published statements are (M1) and, for `E(Q)`, the
descent by 2-isogeny on an elliptic curve with a rational 2-torsion point and the injectivity of reduction on
torsion of order prime to the residue characteristic (Silverman, *The Arithmetic of Elliptic Curves*, X.4 and
VII.3; sections cited from memory, not re-read). PARI's `ellrank` gives the same bound independently. (M2) is not
used.

**Recomputed** ([`result2.out`](result2.out)).

- `A`, `B` from my division polynomials, `A(0) = 1`, `B(0) = 7`, even in `d`, degree 12 in `T`.
- `x([7]R) = (A/B)²` checked by PARI's group law on `E_d` over `F_p`, all `p < 200`: 950 cases, no mismatch. This
  check does not use division polynomials.
- `Res_T(A, B) = 2^{294}`.
- The identity of step 5 holds exactly; `nffactor` over `Q(i)` gives irreducible factors of degrees `1, 1, 5, 5`.
- `F₂(π) = 4`, `F₃(π) = 1024`, `F₄(π) = 1024 + 2048i = 1024π`; norms `2⁴`, `2²⁰`, `2²⁰·5`.
- The residues of step 7, and `d ≡ 0` as the only finite residue modulo 5 with `1 ± d` squares.
- `E`: discriminant `−2⁸·5⁸`, conductor 100, torsion of order 2, `ellrank = [0, 0]`, `L(E,1) ≈ 1.2631`,
  `#E(F_3) = 2`, `#E(F_7) = 10`. The three quartics of the report's hand descent: for `b₁ = 2, 10` no primitive
  `(U,V)` modulo 16 gives a square or zero; for `b₁ = 5` no nonzero `(U,V)` modulo 5 gives zero.

**Checks of the degenerate cases.** `B ≠ 0` at the board's `d`, because `[7]R` is a finite point. `W ≠ 0`, a cell.
Both residue cases at 5 are covered in step 6 without using `1 ± d` at all: the alternative `5 | v` gives `j = 0`,
which step 7 excludes. So **the congruence condition at 5 is not needed either**; I mention it because the report
uses it.

**Two simplifications the reports do not state.**

- The generator is a mark, so no Bézout step and no smooth-cusp argument is needed for `8 | u`.
- The second descent does not use which unit `ℓ` the first one forces: any unit leaves the product of the `F_j` a
  unit times a square. So the proof does not depend on the dyadic unit table of PART2.

**Level.** Written proof, refereed twice, every finite input recomputed; unconditional.

## 3. Result 3: no relation `(0,q,1)` for `q ≡ 3, 7, 9, 11, 17, 19, 21, 25 (mod 28)`

**Chain.**

1. *Board to equations.* `P₊ = ±[q]P₀` (or `P₋`, by `S ↦ −S`). `R = P₀`, `x(R) = m`, `d = D/m`; `8 | u`, `v` odd
   (T2). Adjacent placement with central multiple 1 and outer multiple `q`: in each column `U = A_{q,h}`, `V = B_q`,
   and `2V² − U² = W²` with `W ≠ 0` (section 1.4).
2. *Unit.* `(U, V) ≡ (1, q) (mod 8)` gives `δ = δ_q` for every odd `q`, the same in the three columns. I checked the
   four classes of `q` modulo 8 by hand.
3. *The prime 7.* `1 − d²` is a rational square and `−1` is not a square modulo 7, so `d` is 7-integral; `1 ± d`
   squares modulo 7 leave `d ≡ 0, 1, −1`. Seven splits in `Q(√2)`, `√2 ↦ r = ±3`.
4. *Evaluation.* At `d ≡ 0`: `(U, V) ≡ (1, q)` in all columns. At `d ≡ 1`: by (M5) the column `h = 1` has
   `(U, V) ≡ δ_q 2^{r_q}(q, 1)` and the two others `2^{r_q}(1, δ_q)`; the power of 2 is a square. `d ≡ −1` is the
   reflection.
5. *Criterion.* A residue survives exactly when:
   - `d ≡ 0`: `2q² − 1`, `(1 + 3q)/(4δ_q)` and `(1 − 3q)/(−2δ_q)` are squares modulo 7 (zero allowed);
   - `d ≡ ±1`: `2 − q²`, `(q + 3)/4` and `(q − 3)/(−2)` are squares modulo 7 (the two other columns always pass).
6. *Table.* `d ≡ ±1` survives exactly for `q ≡ ±1 (mod 7)`. `d ≡ 0` survives exactly for `q ≡ 1, 5 (mod 7)` with
   `q ≡ 1 (mod 4)` and for `q ≡ 2, 6 (mod 7)` with `q ≡ 3 (mod 4)`. So the surviving classes modulo 28 are
   `±1, ±5, ±13`, and the classes `3, 7, 9, 11, 17, 19, 21, 25` have no surviving residue. Contradiction.

**Inputs.** (T1), (T2), (T4); (M1)–(M5) for every odd `q`; unique factorisation and units of `Z[√2]`. The published
statement is (M2), in characteristic at least 5.

**Recomputed** ([`result3.out`](result3.out)). For every odd `q` from 3 to 141 (70 values, five per class) the
complete test at 7 was run from the definitions: division polynomials modulo 7, polynomial square roots, all
admissible residues, both embeddings. The surviving residues depend only on `q mod 28` and are:

| `q mod 28` | 1, 27 | 5, 23 | 13, 15 | 9, 19 | 3, 7, 11, 17, 21, 25 |
|---|---|---|---|---|---|
| three columns (the result) | `0, 1, 6` | `0` | `1, 6` | none | none |
| three rational squares, unit in the middle column only | `0, 1, 6` | `0` | `1, 6` | none | `1, 6` |
| middle column only | `0, 1, 6` | `0, 1, 6` | `1, 6` | `1, 6` | `1, 6` |

The first row is the report's table. The hand criterion of step 5 agrees on all 14 classes. `δ = δ_q` in all 70
cases. The second row is the authors' "middle-column unit" variant; it excludes the classes 9 and 19 only, as
both reports and both first referees say.

**Degenerate and special cases.**

- `7 | q` (classes 7 and 21): (M2) holds in characteristic 7 although `[q]` is inseparable; at `d ≡ ±1` the pair is
  `(0, unit)` and the unit test fails at `r = 3`.
- `3 | q`: nothing special; the proof does not use the prime 3.
- The middle column by itself excludes nothing at 7 (third row of the table): at `d ≡ ±1` it always passes. The
  classes 9 and 19 fall to the rational square of the vanishing column together with the unit of the middle one;
  the six other classes need the unit in the vanishing column, where the common factor `1 − d` has been divided
  out *before* reduction. This is the delicate point of the report and it is handled correctly: `A_{q,1}` is the
  saturated root, by (M3).
- "`e` is a unit at 7" is stated in the report but not needed: the argument is on `d` alone.

**Level.** Written proof, refereed twice; one published statement used.

## 4. Result 4: the descent excludes 70 of the 103 two-support profiles of norm at most 74

**Chain.** Section 1.2 (general generator; this is where (T3) and (T5) enter) and section 1.4, applied to each
placed pair. A profile `(0, c₀, c₊)` has central multiple `c₊` and outer multiple `c₀`; a profile `(c₋, 0, c₊)` has
multiples `c₊, c₋`.

**Inputs.** (T1)–(T5); (M1)–(M5) for odd indices up to 73, with (M2) in characteristic at least 5; unique
factorisation in `Z[√2]` and `Z[i]`; for each of the 70 profiles, one finite computation.

**Recomputed** ([`result4.out`](result4.out)). All 103 placed pairs, not a sample.

| First obstruction | 2 | 5 | 7 | 17 | 23 | 31 | 73 | 103 | 127 | 151 | none up to 307 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Placed pairs | 30 | 3 | 20 | 6 | 1 | 5 | 2 | 1 | 1 | 1 | 33 |

- The first obstructing prime equals the last column of `two-support-74.csv` in all 206 rows (each profile and its
  reversal).
- The authors' weaker variant (three rational squares, the unit in the middle column only) leaves 42 pairs, with
  first obstructions `2:30, 5:3, 7:9, 17:2, 31:9, 127:2, 151:2, 223:2, 271:1, 281:1`; this too equals the table's
  column in all 206 rows.
- The 30 dyadic failures are exactly the pairs with central multiple not `±1 (mod 8)` (adjacent) or a multiple not
  `±1 (mod 8)` (endpoints).
- For each of the 40 others the output lists the prime, the forced unit and the number of admissible residues of
  `d`, all of which fail. Examples: `(0,31,1)` at 7 (3 residues), `(0,61,1)` at 127 (33), `(0,71,1)` at 151 (39),
  `(49,0,1)` at 5 (2), `(0,43,17)` at 23 (7).
- My square roots `A_{n,h}` are computed from the definition (M3) modulo each prime and verified by squaring; the
  translation formula is not used.

**Scope.** The number 103 is the size of the authors' residual list; I did not re-referee the sieve that produced
it. What is proved, and what I sign, is the exclusion of each of the 70 listed placed pairs. The 33 others pass
every test here; that is a necessary condition and proves nothing about them (one of them, `(1,0,7)`, is excluded
by result 2, and one, `(0,5,1)`, by result 1).

**A by-product.** The same dyadic step excludes `(0,1,5)` (central multiple 5) and `(1,0,5)` (a multiple 5):
[`common_checks.out`](common_checks.out), last line. With result 1 this gives, by the descent alone: no mark of an
axis is `±5` times another mark of that axis.

**Level.** Written proof, refereed twice; the finite test reproduced in full by a fourth implementation.

## 5. Result 1: no relation of magnitudes `(0,5,1)`

### 5.1 Chain

1. *Board to `H`.* `P₊ = ±[5]P₀` (or `P₋`, by `S ↦ −S`). `R = P₀`, `d = D/m`, `T = d²`. By (M4) with `n = 5`,
   `(m+S)/m = (A/B)²`, and the central cell of the opposite row is `m − S = m(2 − (A/B)²)`. Both `m − S` and `m` are
   nonzero squares (T1), and `B(T) ≠ 0` because `[5]P₀` is a finite point. So `Y² = f(T) := 2B(T)² − A(T)²` has the
   rational point `(T, Y)` with `Y ≠ 0`.
2. *The disc.* On a primitive board `3 | D` and `3 ∤ m` (T2), so `T ∈ 9Z_3`, and `T ≠ 0` by (T1). As
   `f(0) = 49`, `Y ≡ ±1 (mod 3)`: the point lies in the residue disc of `(0, 7)` or of `(0, −7)` on `H`.
3. *Rank.* `rank J(H)(Q) ≤ 4` (section 5.3) and four explicit classes have independent 3-adic logarithms
   (section 5.4). So the rank is 4, and the differentials annihilating `J(Q)` form a line, spanned by the `ω`
   orthogonal to those four logarithms.
4. *Chabauty.* `H` has good reduction at 3. The reduction of `ω` does not vanish at `(0, ±1)`. By Coleman's theorem
   in the form quoted in section 6, each of the two residue discs contains at most one rational point. They contain
   `(0, 7)` and `(0, −7)`. So `T = 0`, contradicting step 2.

**Inputs.** (T1), (T2), (T4); (M1) for `n = 5`, which gives the identity `x([5]P)/x(P) = (A/B)²`;
Poonen–Schaefer, Theorem 11.3, Propositions 12.1–12.3 and Lemma 12.10; class number one and the `S`-units of `L = Q[T]/(f)`; the local images at 2 and at the
real place; the four logarithms modulo 27; McCallum–Poonen, Theorem 5.3(a) (Coleman).

### 5.2 The curve ([`result1_curve.out`](result1_curve.out))

- `A = 5T⁶ − 62T⁵ − 105T⁴ + 300T³ − 125T² + 50T + 1` and `B = T⁶ + 50T⁵ − 125T⁴ + 300T³ − 105T² − 62T + 5`, from my
  division polynomials; they equal the authors' factored forms. `x([5]R) = (A/B)²` on `E_d` over `F_p` by PARI's
  group law: 912 cases, no mismatch. `Res_T(A,B) = −2⁷⁵`.
- `f` is irreducible of degree 12 with leading coefficient `−23`, `f(0) = 49`,
  `disc f = 2²⁸⁸·89·91842593`, eight real roots. Over `Q(√2)`: `f = −(A + √2B)(A − √2B)`, two sextics.
- Modulo 3, `f` is the product of two irreducible sextics; it is squarefree of degree 12. So `H` has good reduction
  at 3 and no Weierstrass point over `F_3`.
- Rational points `(0, ±7)`, `(1, ±64)`, `(4, ±23183)`, `(−1, ±512)`; no other abscissa of height up to 5000.
- `#H(F_{3^j}) = 8, 20, 20, 116, 208` for `j = 1, …, 5`, counted by enumeration. Newton's identities give the
  numerator of the zeta function and `#J(F_3) = 1564 = 2²·17·23`. It equals PARI's `hyperellcharpoly`.

### 5.3 The 2-descent ([`result1_selmer.out`](result1_selmer.out))

**Theory, checked against the source (section 6).** `H` has the rational point `(0,7)`, so a rational divisor class
of degree 1 over every field considered.

- *Kernel.* By Theorem 11.3 the kernel of `x − T` on `J(k)/2J(k)` has order 1 if `f` has a factor of odd degree
  over `k` (the other case needs `g` even; here `g = 5`), and order 2 otherwise. Over `Q` (degree 12) and over
  `Q_2` (degrees 4 and 8) it has order 2; over `R` (linear factors) it is trivial.
- *Local sizes.* By Lemma 12.10, `#J(k_v)/2J(k_v) = |2|_v^{−5}·#J(k_v)[2]`. `J[2]` is the set of even subsets of
  the twelve roots modulo complement.
  - Over `R`: a conjugation-stable even subset contains an even number of the 8 real roots and each complex pair or
    neither; a real root prevents exchange with the complement. So `#J(R)[2] = 2⁹/2 = 2⁸` and
    `dim J(R)/2J(R) = 3`. The image has dimension 3.
  - Over `Q_2`: the orbits have sizes 4 and 8. Stable classes are the unions of orbits (one dimension) and, for
    each quadratic field contained in both local fields, the unions of half-orbits (one more dimension each). Only
    `Q_2(√2)` is common (computed below). So `dim J(Q_2)[2] = 2`, `dim J(Q_2)/2J(Q_2) = 7`, and the image has
    dimension `7 − 1 = 6`.
- *Support.* Proposition 12.2 applies at an odd prime where `J` has good reduction, hence at every odd prime not
  dividing `disc f`. This includes 23: the binary form of degree 12 has unit discriminant there, so the curve is
  smooth although one branch point reduces to infinity. At 89 and 91842593 the Jacobian has bad reduction and
  Proposition 12.2 does not apply; the report's own argument takes over. I re-derived it: the discriminant has
  valuation 1 and the leading coefficient is a unit, so modulo `p` exactly two roots coincide and they generate a
  ramified quadratic extension of `Q_p^{unr}`. For a closed point with integral abscissa and minimal polynomial `u`,
  each factor `u_k` of `u` over `Q_p^{unr}` has a single residue, so `u_k(θ)` has positive valuation in at most one
  field factor of `L ⊗ Q_p^{unr}`; that valuation equals the valuation of the full norm, which is the norm of a
  square `f(T_k) = Y_k²`, hence even. For a non-integral abscissa all valuations are those of a rational scalar. So the image
  is unramified in the sense of Proposition 12.3 at these two primes too.
- *Global group.* Clearing the scalar parities by one rational number, every class of the image has a
  representative in `L(S,2)`, `S` the primes above 2. With class number one this is the group of `S`-units modulo
  squares, of dimension `1 + 9 + 2 = 12`.
- *Count.* `rank + dim J(Q)[2] = dim J(Q)/2J(Q) ≤ dim(image) + 1`, and `dim J(Q)[2] ≥ 1` (the two sextics).

**Computed here.**

- *Field.* `L` is defined by `x¹² − 4x¹¹ − 10x¹⁰ + 76x⁹ − 137x⁸ + 64x⁷ + 120x⁶ − 280x⁵ + 303x⁴ − 196x³ + 82x² − 20x + 2`;
  discriminant `2²⁴·89·91842593`, signature `(8,2)`, class number 1, roots of unity `±1`, regulator `43432.26…`.
  Two primes above 2, with `(e,f) = (4,1)` and `(4,2)`; over `Q_2`, `f` has factors of degrees 4 and 8.
  `(−A(θ)/B(θ))² = 2`.
- *Unit group, two certificates.* `bnfcertify` returns 1. Independently: all 3422 prime ideals of norm up to the
  Minkowski bound 32252 are principal, each with an explicit generator whose ideal is recomputed and compared, so
  the class number is 1 without any hypothesis; and the twelve generators (`−1`, nine fundamental units, two
  `S`-units) have rank 12 modulo squares under quadratic residue symbols at 60 primes of degree one, so the
  computed `S`-unit group has odd index in the full one. Hence the twelve classes span `L(S,2)`.
- *Local square classes.* At each prime `𝔭 | 2` the class of an element is read from its valuation and from
  `(O/𝔭⁹)^×` modulo squares. The dimensions found are 6 and 10, as they must be (`n + 2`). The class map was
  compared with PARI's Hilbert symbols and tested for multiplicativity on 160 random cases, without failure.
- *Scalars.* The classes of `−1, 2, 5` span dimension 2, and 2 is trivial. In the factor of degree 4 the squares
  among the classes of `Q_2^×` are `−1, 2, −2`; in the factor of degree 8 they are `5, 2, 10`. The only common
  quadratic subfield is `Q_2(√2)`, which gives `dim J(Q_2)[2] = 2`.
- *Dyadic image, my own local points.* The differences with `(0,7)` of the points above `T = −257, −253, −251`
  give three independent classes modulo scalars. The quadratic divisors with abscissa polynomials
  `T² − 22T − 15`, `T² − 22T + 1`, `T² − 18T − 11` (irreducible over `Q_2`, with `f` a square in the quadratic field)
  give three more. Total 6, the full image; with the scalars, dimension 8 in a space of dimension 16. As a test,
  13018 further local divisors (rational abscissae `a/2^k` and quadratic ones) all fall in this span. The six
  generators come from my own search; five of them differ from those of the authors and of the first referee.
- *Real image.* The real roots are `−8.331, −0.723, −0.190, 0.044, 0.131, 0.550, 0.945, 36.487`, and `f > 0` on the
  four intervals between the roots of ranks `(1,2), (3,4), (5,6), (7,8)`. The image times the scalars is the set of
  sign vectors that agree on the pairs `(2,3), (4,5), (6,7), (8,1)`.
- *Count.* On the twelve generators the conditions have rank: real 4, norm 2, dyadic 7, all together 7 (on these
  classes the real and norm conditions follow from the dyadic ones). So `2⁵ = 32` words satisfy them, the scalar
  `−1` among them. **`dim Sel_fake ≤ 4`, hence `rank J(H)(Q) ≤ 4`.** This is
  the authors' count (joint rank seven, 32 words).

The bound cannot be smaller: the four independent logarithms of section 5.4 give rank at least 4, so equality holds
throughout, and my count had to be exactly 32 to be right.

### 5.4 The logarithms and the annihilating differential ([`result1_logs.out`](result1_logs.out))

Let `D_t = [P_t − ιP_t]` for `t = 0, 1, 4, −1`, and `ω_j = T^j dT/Y`, `j = 0, …, 4`.

**Method (mine; different from both of the authors' and from the first referee's).**

- *(A) Small relations modulo 3.* For an integer vector `a`, the class `Σ a_t D_t` equals `2D⁺ − sD_∞` with `D⁺`
  effective of degree `s = Σ|a_t|` supported on the eight rational points. It reduces to zero in `J(F_3)` exactly
  when a nonzero function `α(T) + Yβ(T)` with poles bounded by `sD_∞` vanishes on `2D⁺` modulo 3: a linear system
  over `F_3`.
- *(B) Exact Riemann–Roch over `Q`.* For such `a`, the function `φ ∈ L((s+5)D_∞)` vanishing on `2D⁺ + 5P_0` is
  unique up to a scalar; I compute it in exact rational arithmetic. Its residual divisor `R` has degree 5 and
  `Σ a_t D_t = [ιR − 5P_0]`. The divisor `5P_0` is non-special modulo 3 (it contains no pair of conjugate points),
  so `ιR` reduces to `5P_0`: the abscissa polynomial of `R` is `T⁵` modulo 3, which the script asserts. The
  logarithm is then the sum of five tiny integrals from `P_0`, a series in the power sums `p_m` of the five
  abscissae: `Σ_k v_k p_{k+j+1}/(k+j+1)` with `1/Y = Σ v_k T^k` on the disc. Since `v_3(p_m) ≥ ⌈m/5⌉`, truncation at
  `m = 160` is exact modulo `3⁸`.
- *(C) Linear algebra.* Four relation vectors with determinant prime to 3 give the four logarithms.

No multiplication by `#J(F_3)`, no arithmetic in the Jacobian, no explicit arithmetic over an extension of `Q_3`,
and no finite-precision linear algebra enter.

**Computed here.**

- *Reductions.* `P_0, P_1, P_4, P_{−1}` reduce to `(0,1), (1,1), (1,2), (2,2)`; so `P_4 ≡ ιP_1 (mod 3)`.
- *Relations modulo 3.* Among the vectors with entries of size at most 9 and weight at most 26, 78 are relations,
  all with `a_0 = 0`. With `a_0 ∈ {17, 34}` and the other entries of size at most 6 there are 100 more. Together they
  generate the lattice with Hermite form `[782, 85, 697, 425; 0,1,0,0; 0,0,1,0; 0,0,0,1]`, of index
  `782 = 2·17·23`, which divides `#J(F_3) = 1564`. Membership in this lattice agrees with the direct test on all
  2401 vectors with entries of size at most 3, which indicates that the four classes generate a subgroup of order
  782 in `J(F_3)`. The argument below needs less: only that the four vectors used are relations.
- *Vectors used.* `(a_0, a_1, a_4, a_{−1}) = (0,1,1,0), (0,0,5,1), (0,0,1,−9), (17,0,−1,−2)`, determinant 782, prime
  to 3. For each, the kernel of the exact rational system has dimension one, the residual divisor has degree 5 and
  its abscissa polynomial is `T⁵` modulo 3 (for instance `T⁵ + 3T⁴ + 3T³ + 3T² + 6` modulo 9 for the first).
- *A method-free row.* `D_1 + D_4 = (P_4 − ιP_1) + (P_1 − ιP_4)`, and the two differences lie in single residue
  discs, so `log(D_1 + D_4)` is twice a tiny integral between rational points, with no group law and no
  Riemann–Roch. This gives `(219, 102, 129, 138, 210)` modulo `3⁵`. The Riemann–Roch route for `(0,1,1,0)` gives
  the same five numbers.
- *The matrix.* The logarithms have valuation at least 1, and `1564·log(D_t)/3` modulo 9 is

      t =  0:  5 8 3 6 2
      t =  1:  7 3 8 2 2
      t =  4:  0 1 5 5 2
      t = −1:  6 0 4 7 3

  **This is the authors' matrix `M`, entry for entry.**
- *Minors.* The alternating maximal minors are `(6, 6, 6, 3, 6)` modulo 9, each of valuation exactly 1. They are
  determined modulo 9 by the entries modulo 9, so the precision suffices. Hence the four logarithms are independent
  over `Q_3`, the rank is exactly 4, and the primitive annihilating vector is `(c_0, …, c_4) ≡ (2, 2, 2, 1, 2)
  (mod 3)`, with `c_0` a unit. It is orthogonal modulo 3 to the four rows.

### 5.5 The disc count

`ω = (Σ c_j T^j)dT/Y` with `(c_0, …, c_4)` primitive and `c_0` a unit. Because `H` is smooth over `Z_3` in the two
charts, the `ω_j` are a `Z_3`-basis of the regular differentials, so the reduction of `ω` is
`(Σ c̄_j T^j)dT/Y ≠ 0`. At `(0, ±1)` the function `T` is a uniformiser (`Y ≠ 0`), so the order of vanishing there is
that of `Σ c̄_j T^j` at `T = 0`, namely 0. Theorem 5.3(a) of McCallum–Poonen with `p = 3`, `m = 0 < p − 2` gives at
most one rational point in each of the two residue classes.

The report's own argument is the same statement proved directly, and I checked it: on the disc
`ω = (b_0 + b_1T + ⋯)dT` with `b_k ∈ Z_3` (the binomial series of `(f/49)^{−1/2}` has coefficients in `Z[1/2]`) and
`b_0 = ±c_0/7` a unit; for `v_3(T) = h ≥ 1` the term `b_0T` has valuation `h` and the term of degree `k + 1 ≥ 2`
has valuation at least `(k+1)h − v_3(k+1) > h`. So `T = 0` is the only zero. It holds on all of `3Z_3`, a larger
disc than the `9Z_3` needed.

### 5.6 Degenerate cases

- `B(T) = 0` or `Y = 0`: excluded in step 1 of 5.1.
- A relation up to torsion or not primitive: section 1.1.
- The other end and the other axis: section 1.1. On the other axis `T = (S/m)²`, again in `9Z_3`.
- The descent uses the base point `(0,7)` only to normalise; any other choice changes the map by a square.
- The four `D_t` need not generate `J(Q)` up to finite odd index, and the proof does not need it: the annihilator
  of their span annihilates `J(Q)` because the rank is 4. The saturation paragraph of the report is not used.

**Level.** Written proof with exact certificates, refereed twice; unconditional (no GRH: see 5.3).

## 6. Published statements, checked against the sources

**Poonen and Schaefer, *Explicit descent for Jacobians of cyclic covers of the projective line*, J. reine angew.
Math. 488 (1997), 141–188.** Read in the authors' version of the paper; the numbering matches the report's
citations. Here `p = 2`, `φ = 2`, `m` is the class of the fibre at infinity.

- Theorem 11.3: "If `X` does have a `k`-rational divisor class `D` of degree 1, then the kernel of
  `(x − T) : J(k)/φJ(k) → L*/L*ᵖk*` is generated by `m − φD`. This kernel has order 1 if a) `f(x)` has a factor in
  `k[x]` of degree prime to `p`, or b) `p = 2`, `g` is even, and `f(x)` factors over some quadratic extension `K` of
  `k` as `c·h(x)h̄(x)` […]; `p` otherwise." Used exactly so, over `Q`, `Q_2` and `R`.
- Proposition 12.1: "The image of `(x − T) : Pic⁰(X) → L*/L*ᵖk*` is contained in the kernel of the map
  `N : L*/L*ᵖk* → k*/k*ᵖ`."
- Proposition 12.2: "Let `k` be a local field of finite residue characteristic not `p`, and suppose `J` has good
  reduction. Then the image of `(x − T) : Pic⁰(X) → L*/L*ᵖk*` is unramified." **The hypothesis is good reduction of
  `J`.** It holds at every odd prime not dividing the discriminant, 23 included, and fails at 89 and 91842593.
- Proposition 12.3: "An element of `L*/L*ᵖk*` represented by `ℓ ∈ L*` is unramified if and only if there exists a
  fractional `O_k`-ideal `𝔞` such that the fractional `O_{L_i}`-ideal `𝔞·(ℓ_i)` is a `p`-th power for all `i`."
- Lemma 12.10: "`#J(k_v)/φJ(k_v) = |p|_v^{−g[k_v:Q_ℓ]/(p−1)}·#J(k_v)[φ]`." The report says "by the local Lie-group
  structure"; this is the statement.
- Theorem 13.2 (not cited by the report, consistent with its count): if `X` has a `k_v`-rational divisor class of
  degree 1 for each place `v`, there is an exact sequence `μ_p(k) → Sel^φ(J,k) → Sel^φ_fake(J,k) → 0`.

**McCallum and Poonen, *The method of Chabauty and Coleman*, in Explicit methods in number theory, Panoramas et
Synthèses 36 (2012), 99–117; the theorem is Coleman's (*Effective Chabauty*, Duke Math. J. 52 (1985), 765–770).**

- Theorem 5.3(a): "Let `ω` be a nonzero 1-form in `H⁰(X_{Q_p}, Ω¹)` satisfying conditions (i)–(iii) […]. Scale `ω`
  by an element of `Q_p^×` so that it reduces to a nonzero 1-form `ω̃ ∈ H⁰(X_{F_p}, Ω¹)`. Suppose `Q̃ ∈ X(F_p)`. Let
  `m = ord_{Q̃} ω̃`. If `m < p − 2`, then the number of points in `X(Q)` reducing to `Q̃` is at most `m + 1`."
  Standing hypotheses: genus at least 2, good reduction at `p`, and the closure of `J(Q)` in `J(Q_p)` of dimension
  less than `g`. Condition (iii) is that `ω` annihilates `J(Q)`. Used with `p = 3`, `m = 0`.
- Lemma 5.1 is the power-series statement behind it: if `f′ ∈ Z_p[[t]]` and `m = ord(f′ mod p) < p − 2`, then `f`
  has at most `m + 1` zeros in `pZ_p`.
- The global bound `#X(Q) ≤ #X(F_p) + 2g − 2` of Theorem 5.3(b) needs `p > 2g` and is **not** used: here `p = 3`,
  `g = 5`.

**Strassmann's theorem** (Strassmann 1928; Cassels, *Local Fields*, Chapter 4). In the usual form: a nonzero power
series `Σ a_n x^n` over a complete non-archimedean field with `a_n → 0` has at most `N` zeros in the valuation ring,
`N` the largest index with `|a_N| = max|a_n|`. Applied to `G(U) = (1/3)∫_0^{3U}ω` it gives `N = 1`. I could not open
Cassels's book, so the numbering inside Chapter 4 is from memory; the step does not depend on it, since section 5.5
proves the needed case directly and Lemma 5.1 above covers it.

**Multiplication polynomials after reduction.** The reports cite "Silverman, III" and "good reduction" without a
numbered statement; the first referee of result 3 quoted the exercise number from memory.

- Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., Exercise III.3.7 (p. 105): the recursive definition;
  part (c): if `Δ ≠ 0`, then `φ_m(x)` and `ψ_m(x)²` are relatively prime in `K[x]`; a later part gives the formula
  for `[m]P`. It is an exercise, with no proof in the book. I could not open the book: the exercise number, the
  page and part (c) are confirmed from papers and lecture notes that quote them, the wording is theirs.
- A proof in print: Washington, *Elliptic Curves: Number Theory and Cryptography*, 2nd ed., Theorem 3.6 (the
  formula for `nP`) and the proof of Corollary 3.7 (degree `n²`, through "`φ_n` and `ψ_n²` have no common roots").
  Numbering confirmed through a search of the text, not at the page.
- A public source with full statements and proofs, which I read: A. Sutherland, *18.783 Elliptic Curves*, MIT,
  Fall 2023, Lecture 5. Theorem 5.21: for `E/k : y² = x³ + Ax + B` and nonzero `n`, the map
  `(x,y) ↦ (φ_n(x)/ψ_n²(x), ω_n(x,y)/ψ_n³(x,y))` sends `P` to `nP`. Lemma 5.24: "The polynomials `φ_n(x)` and
  `ψ_n²(x)` are relatively prime." Theorem 5.25: `[n]` has degree `n²`, separable exactly when the characteristic
  does not divide `n`. The proof of Lemma 5.24 uses only Theorem 5.21, so it holds when the characteristic divides
  `n`; the notes assume a short Weierstrass equation, hence characteristic not 2.
- **Scope of use.** In results 3 and 4 the statement is applied to the reduction of `Y² = X³ − X` at primes
  `p ≥ 5` only (section 1.3). In results 1 and 2 it is replaced by the resultants `−2⁷⁵` and `2²⁹⁴`.

**Not needed.** No theorem on real Jacobians is needed for `dim J(R)/2J(R) = 3`: it follows from Lemma 12.10 and
the count of `J(R)[2]` in section 5.3.

## 7. Findings

### (a) Clear defects

None.

### (b) Fixable gaps (exposition; no statement changes)

1. **Results 3 and 4, and PART2 §3 of the profiles report: the reduction statement has no exact reference.** Cite
   Silverman Exercise III.3.7 (part (c) and the formula for `[m]P`) together with a source that has a proof
   (section 6), and add the remark that only characteristic at least 5 is needed because `d ≡ 0` at 2 and 3.
2. **Result 1, "support of the global image".** The paragraph cites Propositions 12.2–12.3 for all odd primes of
   unit discriminant and then argues separately at 89 and 91842593. It should say that Proposition 12.2 requires
   good reduction of `J`, why 23 qualifies, and that the two remaining primes are outside its scope and are covered
   by the argument given. The first referee asked for the same.
3. **Result 1, uncited local sizes.** "The dimension of `J(R)/2` is three" and "`dim J(Q_2)/2 = 5 + 2` by the local
   Lie-group structure" are Lemma 12.10 of the same paper; cite it.
4. **Result 2, statement of inputs.** The proof can be stated from (T1), (T2), (T4) alone: the generator is a mark,
   the coprimality is the resultant `2²⁹⁴`, and neither the first unit nor the residue condition at 5 is needed
   (section 2). As written, the report leans on PART2 and on the sector report for facts it does not need.

### (c) Weak concerns

1. **Result 4 is relative to a list.** "70 of 103" depends on the residual list of the census. The exclusions
   themselves do not: each is a statement about one placed pair. A reader should quote the 70 pairs, or the
   criteria, not the count.
2. **Result 1 rests on software for the unit group.** `bnfcertify` is PARI's certificate. I add an elementary
   second one (section 5.3): every prime ideal up to the Minkowski bound has an explicit generator, and the twelve
   generators are independent modulo squares at auxiliary primes, which proves that the computed `S`-units have odd
   index. Both certificates still trust PARI's arithmetic of ideals and its `S`-unit generators as *elements*; that
   is the remaining software trust.
3. **Result 1, the kernel of reduction.** My logarithm computation, like the authors', relies on the standard fact
   that the abelian logarithm of a class in the kernel of reduction, written as a sum of differences of points in
   common residue discs over extensions of `Q_3`, is the sum of the tiny integrals. In my computation the five
   points of `ιR` need not be defined over `Q_3` individually; the power sums are rational and the series converges
   on the open disc, so this is harmless, but it is the one place where a ramified extension enters.

### (d) Optional remarks

1. Result 3 also follows the real place: `δ = sign(V)` (the first referee's second proof). It is a good independent
   check of the dyadic table.
2. The dyadic step alone excludes `(0,1,5)` and `(1,0,5)` (section 4; no unit class is compatible modulo 8, last
   line of [`common_checks.out`](common_checks.out)). With result 1 the sentence "no mark of an axis is `±5` times
   another mark of that axis" then needs no input from the single-axis table.
3. In result 1 the base point of the Riemann–Roch computation can be varied (`5P_0` here); a second run with another
   non-special base would be a cheap further check. I did not need it: the method-free tiny integral of
   `D_1 + D_4` agrees.

## 8. Comparison with the first referees

I agree with all four verdicts. Differences in what was checked:

| Result | First referee | This report |
|---|---|---|
| 1 | Selmer bound recomputed with own local points; logarithms by own Cantor arithmetic on the odd model over an unramified extension; tiny integral for `D_1 + D_4` | Selmer bound recomputed again with other local points; **logarithms by a different method** (exact Riemann–Roch on small relations, section 5.4); the same tiny integral; a second certificate for the unit group; Lemma 12.10 and the count of `J(R)[2]` in place of an uncited real statement |
| 2 | Every step re-derived; factorisation and `E(Q)` recomputed; inputs listed as theorem + sector PART2 §7 + profiles PART2 §3 | Same recomputations, plus the group-law check of `A/B` and the resultant `2²⁹⁴`. **I disagree with the list of inputs**: sector PART2 §7 and the dyadic unit of PART2 §3 are not needed (section 2) |
| 3 | Hand table; three computations; second proof of the unit; 301 rational points on a rank-one curve | Hand table again, independently; full test for 70 values of `q`; **the published input checked against sources** (the first referee quoted it from memory); the remark that it is needed only for `p ≥ 5` |
| 4 | All 103 profiles by a third implementation, both variants; identities symbolically for `n ≤ 19` | All 103 again by a fourth implementation, both variants (33 and 42 survivors, every first prime); identities exactly for `n ≤ 15`; the by-product for `(0,1,5)`, `(1,0,5)` |

One point where the first reports are more careful than the README: the sentence "no mark is `±5` times another"
was said to need the single-axis table. By (d) 2 above it follows from the descent.

## 9. The sentences I would sign

Throughout: a *board* is a 3×3 magic square of nine distinct integer squares, entries `m + iS + jD`; the marks of
the `D`-axis are `P_i = (m + iS, ±y_i)` on `y² = x³ − D²x`, those of the `S`-axis are `(m + jD, ±y′_j)` on
`y² = x³ − S²x`; all choices of ordinate signs are allowed.

**Result 1.** *On no board is an outer mark of an axis equal to `±5` times the central mark of that axis.
Equivalently, neither axis carries a relation of magnitudes `(0,5,1)` or `(1,5,0)`.*

- Level: written proof with exact certificates, refereed twice. Unconditional.
- Inputs: (T1), (T2), (T4); `x([5]P)/x(P) = (A/B)²`, from the multiplication formula (M1) with `n = 5`;
  Poonen–Schaefer 11.3, 12.1–12.3, 12.10; class number one and
  the `S`-units of a field of degree 12 (two certificates); the local images at 2 and `∞`; four 3-adic logarithms
  modulo 27 (three independent computations); Coleman's theorem as McCallum–Poonen 5.3(a).
- Not to be said on its strength: that `H` has only the eight known rational points (only the two discs above
  `T ≡ 0` are determined); that the four classes generate `J(H)(Q)`; anything about `(2,3,5)`, `(2,5,3)` or
  `(0,q,1)` with `q ≥ 29`; anything about `J(G)` over `Q(√2)`; "Lean-verified".

**Result 2.** *On no board is an outer mark of an axis equal to `±7` times the other outer mark of that axis.
Equivalently, neither axis carries a relation of magnitudes `(1,0,7)` or `(7,0,1)`.*

- Level: written proof, refereed twice; every finite input recomputed twice. Unconditional.
- Inputs: (T1), (T2), (T4); `x([7]P)/x(P) = (A/B)²`, from the multiplication formula (M1) with `n = 7`, and
  `Res(A,B) = 2²⁹⁴`; the identity
  `(A + iB)/(−1+i) = −F₁F₂F₃F₄` with `F_j(π) = 4, 1024, 1024π`; `E(Q) = {O, (0,0)}` for `Y² = X(X² − 10X + 125)`.
- Not to be said: that the relation curve has no rational point (it has `d = 0`); that the method applies to another
  profile (the factor `T − π` is special); that the two-support sector is closed.

**Result 3.** *Let `q ≡ 3, 7, 9, 11, 17, 19, 21` or `25 (mod 28)`. On no board is an outer mark of an axis equal to
`±q` times the central mark of that axis.*

- Level: written proof, refereed twice.
- Inputs: (T1), (T2), (T4); the division-polynomial facts (M1)–(M5), of which (M1), (M2) are published and used in
  characteristic at least 5; arithmetic of `Z[√2]`; residues modulo 8 and 7.
- Not to be said: anything for `q ≡ ±1, ±5, ±13 (mod 28)` (these include the Pell indices 5, 29, 169); anything for
  the central mark being `±q` times an outer one, or for two outer marks; that the classes were found by a search
  (the table is a proof for every `q`, not a computation up to a bound).

**Result 4.** *For each of the 70 placed pairs listed with an obstruction in
[`result4.out`](result4.out) (equivalently, in the last column of `squares/profiles/two-support-74.csv`), no board
has an axis carrying a relation with those coefficient magnitudes in that placement.*

- Level: written proof, refereed twice; the finite test reproduced in full by four implementations.
- Inputs: (T1)–(T5); (M1)–(M5) for odd indices up to 73; arithmetic of `Z[√2]` and `Z[i]`; one residue computation
  per pair, at 2 or at one prime at most 151.
- Not to be said: that 33 profiles "remain possible" in any positive sense (passing is only necessary; two of them
  are excluded by results 1 and 2); that the list of 103 is complete for norm at most 74 on the strength of this
  report (that is the census); anything about full-support profiles or larger norms; that primes up to 307 "were
  enough" (no bound on the primes is claimed or needed).

**For all four.** None of them decides the existence of a magic square of nine distinct squares, and none is a
height bound: they are descent and Chabauty arguments on individual relation curves.

## 10. What I did not check

- The parts of the four reports outside the named results: PART2 §§4–5 of profile-curves (quotient genera, the two
  triangles), PART3 §§1–3 and 5 of profiles, PART3 §§1 and 4 of sector23, PART2 §§1, 2, 4, 5 of profiles.
- The census that produced the list of 103.
- The authors' scripts and the first referees' scripts: not read, by design.
- Silverman's and Cassels's books at the page: see section 6 for what was confirmed and how.
- The saturation paragraph of result 1 (not used by the proof).

## 11. Reproduction

From this directory, with PARI/GP 2.17. The `-s` values are the PARI stack limits under which every run completed
(the largest is 1.5 GB); I did not record peak resident memory.

~~~sh
nice -n 19 gp -fq -s 400M  result2.gp        < /dev/null > result2.out          # about 5 s
nice -n 19 gp -fq -s 1G    result3.gp        < /dev/null > result3.out          # about 40 s
nice -n 19 gp -fq -s 1G    result4.gp        < /dev/null > result4.out          # about 2 min
nice -n 19 gp -fq -s 400M  result1_curve.gp  < /dev/null > result1_curve.out    # about 5 s
nice -n 19 gp -fq -s 1500M result1_selmer.gp < /dev/null > result1_selmer.out   # 10 s to 2 min
nice -n 19 gp -fq -s 600M  result1_logs.gp   < /dev/null > result1_logs.out     # 1 to 3 min
nice -n 19 gp -fq -s 400M  common_checks.gp  < /dev/null > common_checks.out    # 1 to 3 min
~~~

The random tests in `result1_selmer.gp` (class map against Hilbert symbols) change from run to run; every other
line is deterministic.

## README rows (paste-ready)

One row per result, to replace the current row of the same report (the header lines are repeated here only so
that the table renders). Parts of a row that are not in the subject of this review keep the level given by the
first referees.

| Stage | Statement | Level | `s0` | Where |
|---|---|---|---|---|
| II | Magic squares of squares: **neither axis carries a relation with ordered coefficient magnitudes `(0,5,1)`** (an end mark equal to ±5 times the middle mark, either end, any ordinate signs), at every height. Proof: the relation puts the board on the genus-five curve `H: Y² = 2B(T)² − A(T)²`, `T = (step/m)²`, at a point with `T ∈ 9Z_3`, `T ≠ 0`; an unconditional 2-descent (Poonen–Schaefer; class number one and the `S`-units of a field of degree 12 certified) gives `rank J(H)(Q) ≤ 4`, four explicit classes have independent 3-adic logarithms, and Coleman's theorem at the good prime 3 leaves only `T = 0` in the two residue discs. The dyadic step of the quadratic-unit descent excludes `(0,1,5)` and `(1,0,5)` (as does the refereed single-axis table), so no mark of an axis is ±5 times another mark of that axis. Remaining norm-five profiles: `(2,3,5)`, `(2,5,3)` (local data only); the (3,3) theorem remains open | **Refereed twice** (no defect in either pass). Second, slow pass: chain written out from the board to the contradiction with every input named; Poonen–Schaefer 11.3, 12.1–12.3, 12.10 and Coleman's theorem (McCallum–Poonen 5.3(a)) checked against the sources; the Selmer bound recomputed again with other local points; the unit group certified a second way (Minkowski bound with explicit generators, independence modulo squares); the 3-adic logarithms reproduced by a third, different method (exact Riemann–Roch on small relations, no Jacobian arithmetic). No GRH, no unrefereed input | index 2 (refereed); a Chabauty argument, not a height bound | [`squares/profile-curves/PART2.md`](squares/profile-curves/PART2.md), [`first review`](reviews/squares-profile-curves/REVIEW-PART2.md), [`second review`](reviews/squares-profiles-second/REVIEW.md) |
| II | Magic squares of squares, two-support relations beyond norm 74. (i) **No magic square of nine distinct integer squares has, on either axis, outer marks with `P₋ = ±[7]P₊` or `P₊ = ±[7]P₋`** (relation `(1,0,7)`), at any height, although this profile has local boards at every completion. Proof: with `d = D/(outer cell)` and `x(7P)/x(P) = (A/B)²`, the central cell gives `A² + B² = 2W²` with `A, B` odd and coprime (`Res(A,B) = 2²⁹⁴`). `(A+iB)/(−1+i) = −(T−π)F₂F₃F₄` with `π = 1+2i`, `T = d²`, and the factor `T − π` meets the others only above 2 and at `π`. Residues modulo 8 then force `(d²−π)/π` to be a square in `Z[i]`. Its norm gives a point with `X = 5d²` on `Y² = X(X²−10X+125)`, whose rational points are `O, (0,0)` (rank 0 by a complete 2-isogeny descent, torsion 2). Hence `d = 0`. (ii) The first descent at 2, 3, 5, 7 is given by explicit criteria on `(a,b)` modulo 840. No fixed finite set of residue primes forces the square-boundary property. For a fixed pair, large primes always admit non-boundary discs (a cover of degree 256 and genus `192J − 63`). (iii) Of the 76,050 placed coprime odd pairs of norm at most 500, 260 pass the first descent through 307 and 233 through 5000: 204 with a direct square boundary, 21 reversed-only, 8 with neither. Finite tests do not establish the square-boundary law. Open: the 32 two-support profiles of norm at most 74 left after `(1,0,7)`, larger norms, full support | (i) written proof, **refereed twice** (second, slow pass: chain written out with every input named; `A, B` checked against the group law; resultant, factorisation, residues and `E(Q)` recomputed again; the proof uses only the refereed theorem §§1–2 and finite computations; unconditional). (ii) written proofs, refereed once; criteria checked on 34,140 cases. (iii) exact computation, reproduced in full by an independent implementation (all 76,050 pairs; identical first obstructions) | index 2: refereed (not used: the proof is a descent) | [`squares/profiles/PART3.md`](squares/profiles/PART3.md), [`first review`](reviews/squares-profiles/REVIEW-PART3.md), [`second review`](reviews/squares-profiles-second/REVIEW.md) |
| II | Magic squares of squares, the three-column unit descent and the signed system on the profile curves. (i) **In a magic square of nine distinct integer squares, no outer mark of an axis equals `±q` times the central mark of that axis when `q ≡ 3, 7, 9, 11, 17, 19, 21, 25 (mod 28)`** (the relation profile `(0,q,1)`; either outer row, either axis, at every height). Proof: with `d = D/m` and `x(qP)/x(P) = (A/B)²`, each of the three cells of the remaining row gives `2V² − U² = W²` with `U`, `V` odd and coprime (the multiplication polynomials of `y² = x³ − x` stay coprime modulo every prime `p ≥ 5`, and `d ≡ 0` at 2 and 3); in `Z[√2]` the factor `U + √2V` is a unit times a square, the unit is fixed at 2, and at 7, where `d ≡ 0, ±1`, the three columns leave no residue in these classes. These are all the odd classes this test at 7 excludes; `q ≡ ±1, ±5, ±13 (mod 28)` remain, among them the Pell indices `5, 29, 169, …`. (ii) On an exact relation curve the single-sign-per-prime Gram test has no false positives: a primitive frame with six square line contents whose marks satisfy an exact relation on two or three of the abscissae passes the test for that oriented relation only if all nine cells are squares. This excludes no board. (iii) The root curve of a two-support relation with coprime odd indices `a ≠ b` has genus `24(a² + b² − 1) − 31` in each of the three placements (185, 569, 1145 for `(1,3), (1,5), (1,7)`; the formula fails for even indices). (iv) Of the 103 two-support profiles of the residual list of norm at most 74, 33 pass the three-column test at every prime from 5 to 307, and 42 pass the middle-column test; among `(0,q,1)` only `q = 5, 29`. Open: rational points on the remaining profile curves; the test off the relation curves | (i) written proof, **refereed twice** (second, slow pass: chain written out with every input named; the table modulo 28 re-derived by hand and recomputed from the definitions for all odd `q ≤ 141`; the one published input, coprimality of `φ_n` and `ψ_n²` after reduction, checked against sources). (ii), (iii) written proofs, refereed once. (iv) exact computation, reproduced by a fourth independent implementation (all 103 profiles, both tests, all 206 certificate rows, no difference) | index 2: refereed (not used: the proof is a descent) | [`squares/sector23/PART3.md`](squares/sector23/PART3.md), [`first review`](reviews/squares-sector23/REVIEW-PART3.md), [`second review`](reviews/squares-profiles-second/REVIEW.md) |
| II | Magic squares of squares, two-support relations in the sector (2,3). (i) The 103 two-support profiles of norm at most 74 left by the strengthened sieve (coefficients odd, coprime, prime to 3) each give an explicit curve of genus `24(n₁²+n₂²) − 55` (569 for `(0,5,1)`). A board with such a relation has `4e⁴ > A^{N²}` (for `(0,5,1)`: `e ≥ 10^19`). The first ten curves have no non-boundary rational point of parameter height at most 64. (ii) **A global quadratic-unit descent excludes 70 of the 103 at every height**: one square class per column in `Q(√2)` (adjacent rows) or `Q(i)` (outer rows), the unit forced at 2, tested at the odd primes up to 307. 30 fall at 2 and 40 at an odd prime at most 151; 33 pass the test (of these, `(0,5,1)` and `(1,0,7)` are excluded by other arguments). For `(0,q,1)` the test at 7 excludes `q` in eight classes modulo 28 at every height and every norm; the allowed classes are `1, 5, 13, 15, 23, 27`. Within norm 74 only `q = 5, 29` pass. (iii) 30 of the 33 have a rational square boundary at `d = 0`, with exact mixed-rank local points nearby at every completion. `(0,7,17)`, `(0,49,41)`, `(0,23,65)` pass with only the alternate boundary expression square. Open: rational points on the remaining curves, and the full-support profiles | (ii) written proof, **refereed twice** (second, slow pass: chain written out with every input named, all four coprimality cases, the unit tables by hand and by brute force; the test rerun on all 103 profiles by a fourth implementation from the definitions: same first obstruction in all 206 rows, for the three-column test and for the middle-column variant). The count 70 of 103 is relative to the census list; each of the 70 exclusions stands alone. (i) exact computation: genus certified for ten curves, search replayed in exact arithmetic. (iii) written proof, refereed once | index 2: refereed | [`squares/profiles/PART2.md`](squares/profiles/PART2.md), [`first review`](reviews/squares-profiles/REVIEW-PART2.md), [`second review`](reviews/squares-profiles-second/REVIEW.md) |
