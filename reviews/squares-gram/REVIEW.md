# Referee report: Gram formula, coupling and Programme B for magic squares of squares

Report under review: [`squares/REPORT.md`](../../squares/REPORT.md) §§1, 3, 4, 5, with
[`squares/validate.gp`](../../squares/validate.gp). Not reviewed: `squares/exceptional/` (work in progress) and the
anomalous index of §2, which is already refereed in [`reviews/squares-index/`](../squares-index/REVIEW.md).

## Verdict

**Correct. I found no defects in any of the claims under review.** Every local statement of §3 has a complete
written proof, and I re-derived each of them. That covers primes dividing `n`, the prime 2, the bad reduction of
the twist, and points that reduce to the singular point mod 2. All of them pass exact and numerical tests that
are independent of the report's code. The opposite-axis coupling is an exact identity. It in fact holds at every
odd prime without the primitivity hypothesis. The lattice lemma, the height upper bound, the Lang-type floors and
the citations of §4 are right, including the normalisation. All five Lean-ready statements are true as stated.
Two of them can drop hypotheses. The second half of statement 3 is not yet a precise statement.

The quoted residual `3.2·10^-69` needs a calibration note (§2.3). It measures only the truncation of an exact
series that is evaluated at `P_i ± P_j`. As a formula in board data, the Gram entry has a proved remainder of
`±log(2)/6`. Numerically that remainder stays within `±log(2)/8`.

Level after this report: **Refereed**. The written proofs were checked independently, with exact identities and
independent numerical tests (§3). The sharper constant `log(2)/8` is **Numerical** only.

## 0. What I did

I wrote three independent scripts, all PARI/GP 2.17.4. None of them reuses code from `squares/validate.gp`.

| Script | Content | Output |
|---|---|---|
| [`dictionary.gp`](dictionary.gp) | §1 symbolically. Lean-ready statements 1, 2, 3 and 5. The supremum of the archimedean series. Comparison of the two height floors. | [`dictionary.out`](dictionary.out): 77,741 checks |
| [`local_table.gp`](local_table.gp) | §3 finite places on synthetic `p`-adic data, covering all eight odd-prime cases, the dyadic pole case, statement 4, the coupling and the dyadic axis coefficient | [`local_table.out`](local_table.out) |
| [`revalidate.gp`](revalidate.gp) | §3 on genuine rational points from `ellrank` on 51 twists, using heights on minimal models. Then the coupling on genuine pairs, and §4: floors, upper bound, depth closure, lattice lemma | [`revalidate.out`](revalidate.out) |

I also read Voutier–Yabuta (arXiv:1009.0872), Heard's working paper and Verzobio (arXiv:2001.09634). The PDF of
Bremner–Silverman–Tzanakis has no text layer, so I read page 2 of it by OCR. I read the proof of the prior height
floor `L_old` in the same owner's earlier squares manuscript.

## 1. Claim 1: the dictionary (§1)

All of the following is verified exactly in `dictionary.gp`.

- **Layout.** The magic layout has its eight line sums equal to `3m`. Its nine entries are exactly `m + iS + jD`.
  The set of magic lines is invariant under `i ↔ j` and under `i → −i`, which justifies the normalisation `S > D > 0`.
- **Halving.** Parametrise all solutions of `a² + b² = 2c²` by `(u²−2uv−v², u²+2uv−v², u²+v²)` and take all
  eight sign choices. In `Q(u,v)` this gives the following identities:
  - `V² = U³ − D²U`;
  - `2Vλ = 3U² − D²`;
  - `λ² − 2U = c²`;
  - `λ(U − c²) − V = abc`;
  - `U ∓ D = (c+a)(a+b), (c+b)(a+b)`.

  The explicit tangent doubling of `(U,V)` on `y² = x³ − D²x` is `(c², abc)`. So every mark is a double. On a real
  near-board (Heard, Remark 5.3: six square cells, `b = 6·140²`) both Robertson points lie on `E_6` and are
  divisible by 2.
- **Marks on `E_n`.** The scaling `(x,y) ↦ (x/k², y/k³)` maps `E_D` to `E_n`. The normalisation `X = x/D` maps
  `E_D` to `E: Y² = X³ − X` over `Q(√n)`. Both are immediate. `X` is invariant under the scaling. That is why all
  height formulas below use `X` only.
- **No identical relation.** Rows, columns, the diagonals and `t, t±1` give an `F₂` exponent matrix. It has rank 6
  for six marks and rank 8 for eight marks, so the Kummer covers have degrees 64 and 256. Every radicand
  factorisation is checked as an identity in `Q(r,t)`. Hence each single sign change `ε_k` is an automorphism of
  the cover. The report's argument is then complete. A relation `Σ α_k P_k = c` gives `[2α_k]P_k = O` for a
  nonconstant map `P_k`, so `α_k = 0`.
- **Diagonal marks.** The abscissae are `r/(t∓1)` and the radicands are `L_00 L_{−1,±1} L_{1,∓1}/(t∓1)³`, both
  checked. All 28 pair Jacobians are nonzero, and the 28 wedge characters are distinct. This supports the
  eight-mark version of §2 with the same argument. That version is outside the scope of this review.
- **Splitting of Gaussian relations.** This is correct. Complex conjugation gives `conj([i]P) = [−i]conj(P)`
  and fixes the real normalised marks. A Galois element that reverses one quadratic character relative to
  another separates distinct classes.

## 2. Claim 2: heights and local Gram entries (§3)

### 2.1 Status of each local statement

The key structural point is that every height is computed from the rational function `X = x/D` on
`E: Y² = X³ − X` alone. Tate's limit for an even degree-2 function makes `ĥ` independent of the twist. The
duplication map `X ↦ (X²+1)²/(4(X³−X))` has good reduction on `P¹` at every odd prime. So the bad reduction of
`E_n` at `p | n` never enters.

| Statement | Status | Remarks |
|---|---|---|
| `ĥ(P) = ½h(X) − ¼log2·1[v₂(X)=0] + ξ_∞(X)`, with `ξ_∞ = Σ_j 4^{−j−1} log(1+w_j²) ∈ [0, log2/3]` | **Proved, exact** | Telescoping of the two homogeneous forms. At odd `p` the forms are coprime, including `p \| n`. At 2 the gcd is `2²` exactly when `X` is a 2-adic unit; these are the points reducing to the singular point `(1,0)` of `E mod 2`. After that the numerator is odd and the denominator even, so later iterates contribute nothing. At ∞ the first form dominates by the two square identities, and I re-checked them. |
| Doubles: dyadic term 0, so `ĥ − ½h(X) ∈ [0, log2/3]` | **Proved** | The reduced numerator of `X(2R)` is odd and its denominator even. |
| `2⟨P_i,P_j⟩ = Σ_v A_v + ½(ξ(P_i+P_j) − ξ(P_i−P_j))`, error at most `7log2/24`, or `log2/6` for doubles | **Proved, exact** | This is the one-point identity applied to `P_i ± P_j`. For doubles, `P_i ± P_j` are nonzero doubles, because `2E_n(Q)` has no torsion. |
| Odd `p`, all six rows of the table, with the signs | **Proved, all cases** | The formal group of the integral equation `Y² = X³ − X` over `Q_p(√D)` is ramified when `p \| n`, so depths can be half-integral. The inverse is `τ ↦ −τ`, so `F(t₁,t₂) = (t₁+t₂)G` with `G` a unit. For integral points, `E` has good reduction at odd `p`, which gives the slope formula. The ordinate factorisation, with second factor `3e²−1 ∈ {−1, 2}` a unit at branches, separates branch from non-branch. A side remark: at `p \| n` an integral `X` always lies over a branch, because `v_p(X³−X)` is odd there. |
| Axis weight `w` in three cases, and `A_{p,ij} = −ε_iε_j w log p/2` | **Proved** | The case analysis is exhaustive: the "remaining" case is exactly `s ≤ d`, `v_p(m) ≥ s`. When `w > 0` the relative ratios are `≡ ±1`, so the signs are well defined. |
| Coupling `w = 2k_{p,S} = (v_p(S) − max_j v_p(m+jD))⁺` at odd `p` | **Proved** | The identity holds for **all** nonzero `m, D, S`, so primitivity is not needed (§6, d2). |
| Case `p \| S`, `p ∤ D` | **Proved** | `h = s`. At most one of `m−D, m, m+D` is divisible by `p`. |
| Dyadic exact secant depth `max(0, 2v₂(δ) − v₂(B∓C))/2` | **Proved** | Chord formula, checked as an identity. |
| Dyadic equal-depth poles: depths `k+1` and `h+3k−1`; the difference is deeper iff `τ_i/τ_j ≡ 1 mod 4` | **Proved** | The formal group over `Z₂` of the integral (non-minimal) equation. Bad reduction at 2 is irrelevant inside `E₁`. The ratio lies in `Q₂^×` because both ordinates are in `√D·Q`. |
| Dyadic coefficient on a primitive axis: `\|A_{2,ij}\| = (s − 2 + v₂(i−j))/2 · log 2 = (k_{2,S} − 1 + v₂(i−j)/2) log 2` | **Proved** | Needs all nine cells odd, so that every depth is `d/2` and `k_{2,S} = s/2`. |
| `K_D^fin = ½ log(D / lcm_i gcd(D, m+iS))`, and the unsigned finite mass `K_S^fin − (1 − ½v₂(i−j)) log 2` | **Proved** | Elementary. |
| Real term for `X_i, X_j > 1`: `A_∞ = sgn(Y_iY_j)·½ log(\|δ\|(uv+1)/(B+\|C\|))`; it is `≤ 0` for positive ordinates, and dropping `\|C\|` costs a value in `[−½log2, 0]` | **Proved** | `(B−C)(B+C) = δ²(uv+1)²` is an identity, and in fact `\|C\| < B` holds strictly. |
| Dyadic term for general pairs that are not poles of equal depth | Not tabulated (only the exact secant formula) | Not needed for boards: every mark of a primitive board is a pole of depth `d/2` at 2. |

The written proofs in §3 are terse but complete. The only implicit inputs are standard: Tate's limit for an even
function, and the isomorphism between `E₁` and the formal group for an integral Weierstrass equation over any
complete discretely valued field.

### 2.2 The residual range `[−0.086593, 0.086630]` and `3.2·10^-69`

The "leading term" in the report's table is `Σ_v A_v`, summed over all places. It equals
`(h(X(P_i+P_j)) − h(X(P_i−P_j)))/4` exactly. The residual before correction is therefore exactly
`½(ξ(P_i+P_j) − ξ(P_i−P_j))`. For doubles it is `½(ξ_∞(P_i+P_j) − ξ_∞(P_i−P_j))`.

**The correction** is this expression, evaluated with the explicit series for `ξ_∞` and the dyadic indicator. The
resulting formula is an **exact, proved identity**. The value `3.2·10^-69` is only the cost of cutting the series
after 112 terms: the tail is at most `(log 2/3)·4^{−112} ≈ 8.6·10^-69`.

### 2.3 Calibration of that number

The identity is exact only because the correction is evaluated at the sum and difference points. Stated in board
data, the Gram entry reads

`2⟨P_i,P_j⟩ = Σ_p A_p(table) + A_∞(closed form) + R`, with `|R| ≤ log(2)/6 = 0.11552`.

The bound on `R` is proved. On a 200,001-point grid the supremum of `ξ_∞` is `log(2)/4` to 12 digits, attained at
`w = 1`. That would give `|R| ≤ log(2)/8 = 0.086643`, which matches both runs: the report's range and mine,
`±0.086303`. The `log(2)/8` bound is **numerical**, not proved.

## 3. Claim 3: independent re-validation

**Data.** I ran `ellrank` on 51 squarefree twists, from 5 up to 1155 = 3·5·7·11. Twenty of them are even, and
thirteen have at least three prime factors (for example 30, 210, 330, 429, 546, 1155). Eleven gave two independent
points: 34, 41, 65, 137, 138, 145, 154, 210, 330, 546 and 1155. Marks are doubles `2(aG₁ + bG₂ + T)` of both ordinate signs. Every reference
height comes from `ellheight` on `ellminimalmodel` of a scaled model `E_D`, with `D = nK²` and `K` drawn from
powers of 2, `3^a5^b`, `2^a7^b·11` and `2^20·3^11`. I checked that the minimal model is the same for every `K`.

| Test | Count | Result |
|---|---:|---|
| One-point formula on doubles and non-doubles, on both real components | 1,500 | `ĥ − ½h(X) ∈ [−0.173263, 0.173259]`; maximum deviation from the exact formula `2.3·10^-80` |
| Table against actual depths of `X(P_i ± P_j)`, prime by prime (genuine pairs) | 27,898 prime tests on 1,807 pairs | All agree. Odd cases hit: 1,171 / 6,065 / 1,188 / 0 / 0 / 15,724 / 1,931 / 12. Dyadic: 1,206 unequal-depth, 601 equal-depth. |
| No other prime contributes: `Σ_v A_v = Σ_p A_p(table) + A_∞` | 1,170 fully factored pairs | Agreement to `10^-120` |
| Exact pairing identity with the correction | 1,807 | Maximum deviation `1.2·10^-80` |
| Remainder `R` of the board-data formula | 1,170 | `[−0.086303, +0.086303]` |
| Coupling on genuine pairs (each pair read as rows `(i,j)` of a D-axis with `S = (M_j−M_i)/(j−i)`) | 8,430 configurations; 119,416 odd-prime checks (73,770 nonzero); 2,510 dyadic checks | `\|A_p\| = k_{p,S} log p` and `\|A_2\| = (s−2+v₂(i−j))/2·log 2` in every case; the total finite mass equals `K_S^fin − (1−½v₂(i−j))log2` in 1,606 checks |
| Synthetic odd table, all eight cases (`p ≤ 23`, valuations of `X` and `X_i − X_j` up to about 13 in absolute value) | 60,000 draws | All agree, with case counts 3,682 / 2,006 / 19,632 / 7,390 / 2,336 / 12,576 / 3,916 / 10,130. In the 29,166 draws where `f_if_j` is not a `p`-adic square, the table always predicts weight 0, as Galois conjugation requires. |
| Synthetic dyadic equal-depth poles | 46,490 | All agree |
| Synthetic axes: statement 4 and the coupling at odd `p` | 49,002 pairs (28,719 with `w > 0`) | All agree |
| Synthetic primitive dyadic axes (`m ≡ 1 mod 8`, `2³ ≤ 2^d, 2^s ≤ 2^20`) | 57,030 | All agree |

On the genuine points, the "one pole" and "`h = 0`" rows of the odd table were not exercised. They only arise at
primes that the test does not select, where the term is 0. The synthetic run covers them, 7,390 and 2,336 times.

The report's own `coupling_controls` tested only the arithmetic lemma (statement 4), not the elliptic local term of
a coupled pair. The genuine-pair test above closes that gap in the evidence.

## 4. Claim 4: rank statements and Programme B (§4)

- **Rank sectors.** These are correct.
  - For distinct classes, Heard gives each axis rank at least 2, so merged rank ≤ 4 means rank 2 on both axes.
  - For coincident classes, the cross-axis relations count, as the report says.
  - The diagonal marks are nonzero doubles, hence nontorsion.
  - The diagonal-dominance criterion `H_i ≤ ½Σ_{j≠i}|B_ij| + (1/6)log2` is correct. It uses `ξ_∞ ≥ 0` on the
    diagonal and the `log2/6` pair bound twice.
- **Lattice lemma.** This is correct.
  - Cramer's rule gives coordinates at most 1 in a sub-basis of maximal volume.
  - Hadamard gives `covol(Λ₀) ≤ H^{r/2}`.
  - Hermite gives `covol(Λ) ≥ (μ/γ_r)^{r/2}`.
  - For three marks of rank 2, the relation lattice is saturated. That is because `Λ ⊂ 2E_n(Q)` is torsion-free.
    So the primitive generator divides the relation produced, and `‖c‖_∞ ≤ ⌊(2/√3)H/μ⌋`.

  On 436 genuine rank-two triples `2G₁, 2G₂, 2(aG₁+bG₂)`, `‖c‖_∞/bound ≤ 0.851`.
- **Upper bound.** `ĥ(P_i) < ½log(A+B) < log e + ½log2` is correct.
  - `g = log(A+B)` satisfies `g(2P) < 4g(P)`, by the identity `F₁+F₂ = (A+B)⁴ − 4AB²(A+2B)`.
  - Iterates stay above 1, so `4^{−j}g` decreases.
  - Since `A ≤ A+B ≤ 2A`, `g` has the same limit as `h`.
  - Finally `M_i + D ≤ m + S + D < 2m`.

  It held on 600 genuine doubles.
- **Lang-type floors.**
  - *Voutier–Yabuta.* The source is arXiv:1009.0872, Lemma 2.2, quoting Theorem 1.2 of the IJNT 2013 paper. The
    statement covers fourth-power-free `a` and nontorsion `P ∈ E_a(Q)`. The normalisation is Silverman's: their
    Remark 2.1 says it is one half of PARI's `ellheight`, which is the same as the report's. Substituting
    `a = −n²` is legitimate, since `n` is squarefree:
    - odd `n` gives `a ≡ 7` or `15 mod 16`, constant `(9/16)log2`;
    - even `n` gives `a ≡ 12 mod 16`, constant `(5/16)log2`.

    The report's `L_VY` is exact.
  - *Prior floor `L_old`.* I re-derived the prior proof. The pieces are: `D₀ = ns²`, then `2g | s` for odd `n` and
    `3 | s/g` for `3 ∤ n`, which gives `B₁ ≥ b_n`, `A₁ ≥ B₁+1` and `A₂ ≥ T_n²`. The proof is correct, in the
    same normalisation. In addition, `L_old(n) > L_VY(n)` for every squarefree `n`. Bounding `(b+1)²+b² > 2b²`
    gives this in each class of `gcd(6,n)`. The gap tends to 0 as `n → ∞` in the classes `gcd(6,n) = 6` and
    `gcd(6,n) = 3`. Numerically, the minimum of the gap over `n ≤ 10^5` is `3.9·10^-8`. So the maximum in `μ` is
    always `4L_old`. On all 51 curves the minimum of the found lattice exceeds `max(L_VY, L_old)`. The closest
    case is `n = 210`, with a margin of `3.4·10^-5`, so `L_old` is nearly sharp there.
  - *Depth floor.* The bound `μ ≥ K_D^fin` is correct. The filtrations `{depth ≥ κ}` are subgroups at every
    prime: at 2, and at `p | n` over `Q_p(√n)`. The dyadic correction of a nonzero combination vanishes and
    `ξ_∞ ≥ 0`. This held on 564 random combinations.
- **Final bound and uniformity.** `‖c‖_∞ < (2/√3)(log e + ½log2)/max{4L_VY, 4L_old, K_D^fin}` is correct. So is the
  uniformity when `log n ≥ η log e` or `K_D^fin ≥ η log e`.
- **Heard.** Theorem 1.1 is quoted correctly. Both families of three points give rank at least 2, and the proof
  uses the primitive-divisor theorem (Voutier–Yabuta Thm 1.3 with Verzobio Thm 1.3) for square-abscissa
  generators. I checked the one-page argument (Lemma 3.1 and §4) and find it correct. Its Lean check (Remark 5.6)
  is modulo the primitive-divisor theorem and the torsion statement, as the report says.
- **Bremner–Silverman–Tzanakis.** Theorem 1.1 and the trivial progressions (their eq. (3)) are quoted correctly.
  The theorem covers integral progressions in a rank-one subgroup, with torsion allowed. The exceptions are
  `(T₁,T₂,T₃)` and, for `n = 6`: `(−6,−3,0)`, `(−6,6,18)`, `(0,6,12)`, `(6,12,18)`. The report correctly states
  that the theorem never applies to primitive boards, because `k` is even and `M_i` is odd.

## 5. Claim 5: Lean-ready statements

| # | True as stated? | Precision | Tests |
|---|---|---|---|
| 1 | Yes | Precise. `U, V ≠ 0` follows from `D ≠ 0`: `c = −a`, `c = −b` or `a = −b` each force `D = 0`. Characteristic ≠ 2 suffices. | Identities in `Q(u,v)` for all 8 sign choices |
| 2 | Yes | Precise. The edge cases `[0:1], [1:0], [1:±1]` also hold, with "even" including 0. | 20,000 random coprime pairs plus the edge cases |
| 3 | First half yes | The first half is precise. The second half ("prove all Jacobians nonzero … derive noncancellation") is a proof plan, not a statement. | Exhaustive over `2⁶` and `2⁸` bit vectors; ranks 6 and 8 |
| 4 | Yes | Precise, but `gcd(m,D,S) = 1` and `m > D + S` are **unnecessary**. It holds for all nonzero `m, D, S`; see d2. | 49,002 primitive and 166,677 arbitrary inputs (111,761 with `p \| gcd`) |
| 5 | Yes | Precise. The inequality is in fact strict: `\|C\| < B`. | Identity proved symbolically; 20,000 random reals |

## 6. Findings

### (a) Clear defects

None.

### (b) Fixable gaps and repairs

1. **Lean-ready statement 3, second half.** Replace it with two statements.
   - (i) For each `k < l`, `∂(X_k,X_l)/∂(r,t) ≠ 0` in `Q(r,t)`. These are the 28 explicit rational functions.
   - (ii) Let `V` be a vector space with an action of `(Z/2)^N`. Nonzero eigenvectors with pairwise distinct
     characters are linearly independent. Apply this with the coefficients of the wedges in the Kummer basis
     `Y_kY_l`.
2. **Wording of the `3.2·10^-69` claim.** The README status row and §5 should say what that number measures. One
   possible wording: "the exact identity with Tate's series correction, confirmed to `3.2·10^-69` (series
   truncation); the closed-form local terms leave a proved remainder `|R| ≤ log(2)/6` (observed `≤ log(2)/8`)."
   As written, a reader can take `3.2·10^-69` as the accuracy of the board-data formula.
3. **Reproduction.** `squares/validate.gp` has no final `quit`. After it succeeds, `gp -q -f` drops into an
   interactive session, and a non-interactive runner with open stdin waits forever. Add `quit;`, or document
   `gp -q squares/validate.gp < /dev/null`.

### (c) Weak concerns

1. Heard's paper is an unrefereed working paper. Its proof is short and I find it correct, and its inputs are
   published (Voutier–Yabuta, Verzobio). It should keep the "Prior/literature" label rather than "Refereed".
2. Branch pairs with `w > 0` are rare among genuine points: 12 in my run. The coverage comes from the synthetic
   test, with 10,130 cases. This is sufficient, because the statement is local.

### (d) Optional remarks

1. Proving `sup ξ_∞ = log(2)/4` would sharpen the pair remainder for doubles to `log(2)/8`, and the
   diagonal-dominance constant from `log2/6` to `log2/8`. The numerical evidence is strong.
2. **The odd-prime coupling needs no primitivity.** Let `r = v_p(m)`.
   - If `r < min(d,s)`, every `v_p(m+jD)` equals `r`.
   - If `s > d` and `r ≥ d`, then `v_p(m+jD) = d + v_p(m/D + j)`, and at most one of these exceeds `d`, so
     `max_j = d + v_p(f(m/D))`.
   - Otherwise `v_p(m+jD) ≥ s`.

   In each case the three-case `w` equals `(s − max_j v_p(m+jD))⁺`. Primitivity is used only at 2, where all
   cells must be odd.
3. `L_VY` is redundant in `μ`, since `4L_old > 4L_VY` always. It does no harm.
4. **A concrete effective menu.** Heard's list of `n ≤ 150` with rank at least 2 is 34, 41, 65, 137, 138, 145.
   The minimum of `4L_old` over that list is at `n = 138`, value `3.3305`. For squarefree `n` from 151 to `10^5`
   the minimum is `3.4463`. Since `L_old` increases with `n` inside each `gcd(6,n)` class, the bound for every
   board satisfies `‖c‖_∞ < 0.3467(log e + 0.3466)`. For example, `‖c‖_∞ ≤ 9` for `e ≤ 10^12`, and `‖c‖_∞ ≤ 7`
   on `E_41`. This uses Heard's `ellrank` computation, so it carries the level of that computation.

## 7. Safe statements

Notation: `X = x/D` on `E_D`, `f(X) = X³ − X`, depths in `v_p` units, `w_j` the archimedean orbit of §3.

| # | Statement | Status |
|---|---|---|
| S1 | For every affine `P ∈ E_D(Q)`: `ĥ(P) = ½h(X) − ¼log2·1[v₂(X)=0] + ξ_∞(X)`, with `0 ≤ ξ_∞ ≤ log(2)/3` | Proved (refereed) |
| S2 | For `P ∈ 2E_D(Q)`, `P ≠ O`: `0 ≤ ĥ(P) − ½h(X) ≤ log(2)/3` | Proved |
| S3 | `2⟨P,Q⟩ = Σ_v A_v + ½(ξ(P+Q) − ξ(P−Q))` exactly. The last term is at most `7log2/24` in absolute value, and at most `log2/6` for doubles. | Proved |
| S4 | The odd-prime table of §3 (six rows, signs), for any two points on one twist | Proved |
| S5 | Odd `p`, any nonzero `m, D, S`: `\|A_{p,ij}\| = ½(v_p(S) − max_j v_p(m+jD))⁺·log p = k_{p,S} log p` on the D-axis, with sign `−ε_iε_j` | Proved |
| S6 | Primitive board: `\|A_{2,ij}\| = ½(v₂(S) − 2 + v₂(i−j)) log 2` | Proved |
| S7 | Primitive board: `Σ_p \|A_{p,ij}\| = K_S^fin − (1 − ½v₂(i−j))log2`, with `K_S^fin = ½log(S/lcm_j gcd(S, m+jD))` | Proved |
| S8 | `X_i, X_j > 1`: `A_∞ = sgn(Y_iY_j)·½log(\|δ\|(uv+1)/(B+\|C\|))`; `sgn(Y_iY_j)A_∞ ≤ 0`; `0 < \|C\| < B` | Proved |
| S9 | Board data: `2⟨P_i,P_j⟩ = Σ_p A_p + A_∞ + R` with `\|R\| ≤ log(2)/6` | Proved |
| S9′ | The same with `\|R\| ≤ log(2)/8`; `sup ξ_∞ = log(2)/4` | Numerical |
| S10 | Rank deficiency of an axis implies that for some `i`: `½h(X_i) ≤ ½Σ_{j≠i}\|B_ij\| + (1/6)log2` | Proved |
| S11 | `ĥ(P_i) < ½log((M_i+D)/gcd(M_i,D)) < log e + ½log2` | Proved |
| S12 | Nontorsion `R ∈ E_n(Q)`: `ĥ(R) ≥ L_old(n) = (1/16)log((b_n+1)² + b_n²) > L_VY(n)` | Proved. `L_old` is the prior proof, re-checked here; `L_VY` is from the literature. |
| S13 | `μ(axis) ≥ max{4L_old(n), K_D^fin}` | Proved |
| S14 | Three vectors of rank 2: the primitive relation has `‖c‖_∞ ≤ ⌊(2/√3)H/μ⌋`. In general the index satisfies `I ≤ (γ_r H/μ)^{r/2}`. | Proved |
| S15 | Rank-two axis: `‖c‖_∞ < (2/√3)(log e + ½log2)/max{4L_old(n), K_D^fin}` | Proved |
| S16 | Each axis of a magic square of squares has rank at least 2 (Heard, Thm 1.1) | Literature (unrefereed working paper; argument checked here; conditional only on published theorems) |

## 8. Reproduction

```sh
nice -n 19 gp -q -f reviews/squares-gram/dictionary.gp  < /dev/null
nice -n 19 gp -q -f reviews/squares-gram/local_table.gp < /dev/null
nice -n 19 gp -q -f reviews/squares-gram/revalidate.gp  < /dev/null
```

Each run takes under a minute (PARI/GP 2.17.4, single thread). The outputs are committed next to the scripts.
`revalidate.gp` caps factorisation at 70 digits or 10 s per number. Pairs without a complete factorisation are
still checked prime by prime and against the exact identity. Only the "no other prime" and finite-mass checks
skip them.
