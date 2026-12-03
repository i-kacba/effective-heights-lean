# Referee report on `classical/rank2-uniform/PART7.md`

Reviewed, as committed at `3cd62e5` and unchanged on main since:

- `PART7.md`;
- `part7_inputs.txt` and `part7_inputs.py`;
- `part7_certificates.txt`;
- `part7_check.py`, `part7_direct.py` and `part7_weighted.py`.

This is a bounded pass, because the attack is winding down. The two general statements come first:
§4 (no fixed finite-precision test covers all labels) and §3 (no formal branch at a fully finite flex
centre). Everything not replayed is listed in §7.

## 0. Earlier repairs

- **Part 6.** Both wording gaps are applied in the README.
  - The Part 6 row restricts "Prior-free" to the 66-label exclusion and says that the conditional slice
    statement inherits the census's inputs. It presents the cross-packet bound as a second certificate.
  - The census row now points to the `ℚ₁₁` exclusion.
- **Part 5.** `part5_inputs.txt` pins the 37 labels. They are identical, row by row, to the 37 embedded
  in my `part5_verify.gp`. Both of the author's Part 5 scripts read the pinned file.

## Verdict

**No clear mathematical defect.** Neither general statement breaks, and every computation I replayed or
redid agrees.

- **§4, the negative theorem, is correct.** I checked the construction line by line and reproduced it
  with my own code at `p = 5, 7` (`N = 10`) and at `p = 11, 13` (`N = 4`): series from the group law,
  `p`-adic data, CRT labels, and traces on actual points under PARI's `p`-adic group law.
  - The conclusion "a fixed finite set of congruence tests at bounded precision cannot exclude all
    labels" is exactly what the construction gives.
  - The README row should carry two calibrations, on precision and on the kind of test (§1).
- **§3, the formal-branch theorem, is correct.** I re-derived expansion (4), including `K/3`, and
  confirmed it by an independent series computation. I also re-derived the matching argument and the
  degree-2, 3 and 5 comparisons.
  - The exceptional-prime argument is sound and gives an explicit theorem with `F(H) = 64H⁸` (§3).
  - "Free" can be dropped from the hypothesis.
- **§§1, 2, 5.** The general local theorems are correctly stated. My own enumeration reproduces all 556
  residue footprints at 5 and 7 and closes, with independently coded tests:
  - both alternating representatives and the cubic-compatible representative over `ℚ₅`;
  - the fully finite flex representative and all ten samples over `ℚ₇`.

**Fixable gaps** (wording and provenance only; §6):

- `F(H)` is not stated;
- Section 4's precision is not calibrated;
- one cited hash is wrong, and both cited files were absent at the reviewed commit;
- the footprint list does not cover order-three tags;
- "family" is used where only a representative is checked.

## 1. Section 4: no fixed finite-precision test covers all labels (priority 1)

### The construction, line by line

**Majority coefficients and footprint.**

- `b₀₁ = 1, b₀₂ = 4, b₁₂ = 7`, with minorities `(nᵢ, 0)` and `nᵢ = b_ij·b_ik = 4, 7, 28`.
- `nᵢ ≡ 1` and `a_ij ≡ 2 (mod 3)`. So on `E₁₆`, with `U ≡ T₊` and `V ≡ O`, the diagonal marks reduce to
  `T₊` and the off-diagonal marks to `T₋`.
- Every row and column is a mixed flex triple whose minority is the diagonal mark. The minorities form a
  perfect matching and the majorities a six-cycle: exactly the structure of §3.

**Cube coordinates.** Near the flexes, `1/f(T₊+Z) = 2K·g(ℓ)³` and `f(T₋+Z) = −2K·ψ(ℓ)³`, with
`ψ(t) = −g(−t)`. So a packet with minority `T₊` reads `g(L_m)³ = 2K·ψ(L_a)³ψ(L_b)³`.

- With `θ = 2` the rational cube root of `2K = 8`, this becomes `y_ij·y_ik = dᵢ`, where `y = ψ(L)` and
  `dᵢ = g(nᵢx)/2`.
- Symmetric labels make the row and column equations identical.
- The solution is `y₀₁² = d₀d₁/d₂`. Since `nᵢnⱼ/n_k = b_ij²`, every `y_ij` equals
  `b_ij·p·(1+p²)^{1/4}·(1 + O(p⁶))`.

**Square-root branch and integrality.**

- The radicand over `p²` lies in `1 + p²ℤ_p`, so the branch `≡ 1` exists.
- `ψ⁻¹(y_ij) − b_ij·z = b_ij·p³/4 + O(p⁴)`. So `a_ij,p` has valuation at least 1, and is integral.
- At `p = 7`, `y₁₂` has valuation 2 because `b₁₂ = 7`. The claim "`b_ij·p(1+O(p))`" still holds.
- My run gives the same valuations: `v(a_ij,p) = [1, 1, 1]` at 5, 11 and 13, and `[1, 1, 2]` at 7.

**CRT and perturbation.**

- `a_ij ≡ a_ij,p (mod p^N)` and `a_ij ≡ 2 (mod 3)`. The displacement errors `(a_ij − a_ij,p)·x` have depth
  at least `N + 2`.
- Adding `M·R^j`, with `3 | M`, keeps every congruence.
- A rectangle has at most two diagonal slots in either coordinate convention. Its largest power
  therefore cannot cancel against the rest, which is less than `3MR^{j−1} + 2M + 35`.
- `gcd(4, 7, 28) = 1` together with a second coefficient 1 gives the full lattice.
- My checks find 18 distinct `±` vectors, no packet-order or additive rectangle equality, and gcd of
  minors 1. The largest minor is `5.7·10²²` at `R = 10` and `5.8·10³⁴` at `R = 1000`.

**Independence modulo torsion.** The log is a homomorphism killing torsion, with `log U = x` and
`log V = z`. `x/z = 2p√(1+p²)` is not rational. Note that `E(ℚ_p)` has `ℤ_p`-rank 1, so "independent" can
only mean `ℤ`-independent here. That is all the theorem claims.

**Numerical reproduction (V-C).** Actual points `U = T₊ + exp(x)` and `V = exp(z)` on `E₁₆(ℚ_p)`, and
the integer labels, under PARI's group law:

| Primes, `N` | Trace valuations | Cayley products − 1 | Control: one `a_ij` changed by 3 |
|---|---|---|---|
| 5 and 7, `N = 10` | at least 17 (`= N + 7`, as the error analysis predicts) | at least 10 | traces drop to 7, Cayley to 1 |
| 11 and 13, `N = 4` | 11 | 5 | traces drop to 7, Cayley to 1 |

`ellmul` agrees with the formal-log computation of each mark to valuation at least 62.

### Is the stated conclusion exactly what the construction gives?

Yes, with two calibrations.

1. **Precision.** In the fully finite flex footprint, a mixed triple's trace is `8BεK·L_m³ + O(L⁶)`. So for
   *every* label, the traces vanish to `3·(minority depth)` digits; here that is 6. The theorem holds for
   every `N`, so it is true. But "traces vanish modulo `p^N`" carries content only beyond the first 6
   digits.
   - The invariant measure is the Cayley-product precision, which the construction attains: product
     `≡ 1 (mod p^N)` or better, against valuation 1 for the control.
   - The statement should use it, or say that traces get `3d` digits for free.
2. **Kind of test.** The congruences are approximate: integer labels near the `p`-adic `a_ij,p`.
   - The construction produces no exact `ℚ_p`-solution. The system is overdetermined, six equations in
     two unknowns, so approximate zeros need not lift.
   - So it shows that no fixed finite family of *finite-precision congruence tests* on these footprints
     excludes every label: one surviving footprint at each prime suffices for a label to survive.
   - It does not show that *exact* local solvability at a fixed finite set of primes fails to exclude
     every label. §3 shows that each fixed label's flex disks are excluded at all but finitely many inert
     primes; a uniform statement is open either way.
   - The quantifiers are "for every `(𝒫, N)` there is a label". The label grows like `∏ p^N`; nothing
     claims that a single label survives every precision.

   `PART7.md`'s closing paragraph of §4 says this correctly. The README row's bold sentence ("cannot
   exclude all rank-two labels") should name the test class (fixable gap 2).

The rest of §4's scope is stated correctly in the report: local points only, with global rank and exact
packet equations separate. `B = 16` itself has rank zero; the CRT remark is about local classes only.

## 2. Section 3: no formal branch at a fully finite flex centre (priority 2)

**Expansion (4).**

- From `x′ = 2y, y′ = 3x²` at `(0, K)`:
  - `Y = K + 4Bℓ³ + 4KBℓ⁶ + ⋯`;
  - so `1/f = 2Kℓ³(1 − Kℓ³ + ⋯)`;
  - and `g = ℓ − (K/3)ℓ⁴ + O(ℓ⁷)`.
- Only degrees `3k+1` occur, because `[ω]` fixes the flex.
- Independently: PARI's group law plus the formal exponential give `g − (t − (K/3)t⁴) = O(t⁷)` for
  `K = 1, 2, 4, 7`.
- Expanding `ψ(bz + aqz²)·ψ(dz + cqz²)` gives
  `1 + (a/b + c/d)qz + (ac/bd)q²z² + ε(K/3)(b³+d³)z³ + O(z⁴)`. This was checked symbolically. The left
  side is `±q + O(z⁶)`. For minority sign minus the majority coordinate is `g`, giving `ε = −1`.

**The inferences.**

1. **Depths.** The order of each minority is the sum of its majority orders, so it is at least `2s₀`.
   Hence every minority vector annihilates the leading coefficient vector. This forces a single rational
   direction `D`, in both cases `o_X ≠ o_Y` and `o_X = o_Y`.
2. **No minority is a majority elsewhere.** That packet's minority would be strictly deeper but still on
   `D`, so of the same order. Hence the minorities form a perfect matching, and the six-cycle of
   majorities carries one sign.
3. **The orders.** A majority on `D` would force its packet's minority deeper than order `o_D`, which is
   impossible. So majorities have nonzero transverse coefficient and order `s`, and `x = L_D` has order
   `2s`.
4. **Degree 2.** Phases `θ_P` with `θ_P(bd/n)_P` common have rational ratios that are cube roots of 1,
   so they are equal. Hence `bd/n` is constant.
5. **Degrees 3 and 5.** With `σq = c₀[1 + A·qz + B′·q²z² + C·z³ + ⋯]`, the series coefficients
   `q₁ ∝ A`, `q₂ ∝ A² + B′` and `q₃ = ⋯ + σc₀C` force `A`, then `B′`, then `C` to agree. On the six-cycle,
   constant consecutive sums of `a/b` make `a/b` alternate; constant sums of `b³` make `b` alternate.
   Each parity class then holds three identical free vectors.
6. **`z` of order above one.** By the implicit function theorem `q = φ_P(z)`, analytic in `z`, and
   `φ_P(z(s)) = φ_Q(z(s))` with `z(s)` nonconstant forces `φ_P = φ_Q`. So the comparison in `z` is
   legitimate whatever the order of `z` on the branch.
7. **Degenerate and boundary branches.**
   - `z ≡ 0` makes the minority order equal `s₀`, a contradiction.
   - `x ≡ 0` makes every minority zero, a boundary case.
   - Boundary branches give an exact flex, which is not physical.

**Where "free" and "distinct marks" are used.** "Distinct marks" is used only in the last step. "Free" is
not needed.

- With tags, two majorities with the same free label have the same flex centre, because all majorities
  share one sign. So their tag difference `(t − t′)T` is `O`, and the marks are identical.
- The theorem therefore holds for tagged labels as well (optional remark 1).
- The report's "torsion offsets are outside this conclusion" is conservative, not wrong.

## 3. Exceptional primes and the depth bound (priority 3)

**The chain checks.** With `M` as defined (`|κ| ≤ M`), each step needs a bound on `s`:

| Step | Needs |
|---|---|
| Cramer forces one direction | `s > M` |
| No minority is a majority elsewhere | `s > M` |
| `bz` dominates in every majority log | `s > 2M` |
| `bd/n` agree (error `≥ s − 3M`, discrepancy `≤ 2M`) | `s > 5M` |
| `A` agree (term `≤ s + 2M` against `≥ 2s − 4M`) | `s > 6M` |
| `C` agree (term `≤ 3s + M` against `≥ 4s − 4M`) | `s > 5M` |

- All the units involved (`2, 3, K, θ`) are units at good `p ≥ 5`.
- The non-integrality of `g` in the log variable is harmless, since `exp` coefficients have valuation at
  least `−(k−1)/(p−1)`.
- So `s ≤ 6M` on a physical exceptional disk, and the report's `10M + 10` is safe.
- Inertness is needed for the explicit `M`. At split primes a rational number can be congruent to a
  nontrivial cube root of unity to a precision that `M` does not control.

**An explicit `F`.** Take a free label with distinct marks and `|entries| ≤ H`, with `H ≥ 2`.

1. Choose complements `A` with entries at most `H` (Bezout). Then `|a|, |b| ≤ 2H²` and `|n| ≤ H`.
2. The quantities that must be units are bounded by:
   - pair minors: `2H²`;
   - differences of `bd/n`: numerator `8H⁵`;
   - differences of `b³ + d³`: `32H⁶`;
   - differences of `a/b + c/d`: numerator `64H⁸`, invariant under the choice of complement;
   - the denominators `b, d, n`: all smaller.
3. For an inert `p > 64H⁸` all of them are units, so `M = 0`. Then every step above closes for every
   `s ≥ 1`.

So, as a theorem: **for every free label with nine distinct marks and entries at most `H`, and every
inert prime `p > 64H⁸`, the fully finite flex footprints have no physical `ℚ_p`-point on any sextic
twist.**

- Bad flex digits are excluded by the fractional depths of Theorem 2.
- Non-square good classes have no rational flex.

At an exceptional inert prime, `s ≤ 6M` with `M ≤ log_p(64H⁸)`. The report says only "polynomial size in
`H`" (fixable gap 1).

## 4. Section 1: local theorems and the footprint list (priority 4)

**Footprint list.**

- Units modulo sixth powers: 2 classes at inert primes, 6 at split primes.
- Inertia fixes:
  - `O` at digits 1 and 5;
  - `ker(1 − ω)` at digits 2 and 4: flexes, only for a square unit part;
  - `E[2]` at digit 3: rational images are the roots of `x³ = −b` over `𝔽_p`.
- Exact torsion centres descend.

My mode enumeration, written independently, gives the same modes at 5 and 7. At 7 these are six
classes, two-torsion modes for `b = 1, 6`, and flex modes for `b = 1, 2, 4`.

**Two remarks.**

- The tag rule covers order-two tags only. An order-three tag (`B` square; digits 0, 2, 4; `T` at a flex
  residue) is not listed (fixable gap 4). No input of this report is tagged.
- The `p`-primary caveat is sound and narrower than it reads.
  - For `p ≥ 7` the Hasse bound gives `#Ẽ < 2p`, so `p | #Ẽ` forces `#Ẽ = p`: a group with no 2- or
    3-torsion. At 5 the groups have order 6.
  - So only footprints whose marks all reduce to `O` (or to points of that group of order `p`) in one
    twist class at split primes are affected.
  - Slope tests remain valid there, because `log` is a homomorphism on all of `E(ℚ_p)`.

**Theorems 1–8.**

- Theorems 1–5 restate the refereed Parts 3, 5 and 6, with correct extensions to split primes:
  - Theorem 1: proportionality in `ℤ[ζ₃]`; the cubic coefficient `6x³ = −6B` is the same at every
    two-torsion root;
  - Theorem 3: opposite reductions as a hypothesis;
  - Theorem 5: ordinary phase when the transverse units cancel.
- Theorem 6 is consistent: its six Taylor coefficients
  `y, 3x², 6xy, 4y² + 6x³, 15x²y, 12xy² + 9x⁴` check by repeated differentiation. The formal group has
  no terms of degree 2–6, so logs and formal parameters agree through degree five.
- Theorems 7 and 8 re-derive:
  - Theorem 7: the sole lowest term `−3(Σaᵢbᵢ²)·L_D·L_A²`;
  - Theorem 8: the three relations `e(S) = 3e(R)`, `e(S) = s + 3e(R)` and `e(S) + 2s = 3e(R)`, the last
    from integrating `d log f = −6Kω/x`. Its derivative is integral in the formal parameter, which also
    holds at the depth-1/6 digit at 5.

**Primes 2 and 3.** They are said to be outside the enumeration (§1 and §5). Every whole-prime conclusion
is at 5 or 7. "All but finitely many inert good primes" absorbs 2.

## 5. Sections 2 and 5: weighted theorems and certificates (priority 5)

**Author's replays.** All pass:

- `part7_inputs.py` and `part7_check.py` reproduce the inputs and the certificate byte for byte;
- `part7_direct.py` reports 2,909 eliminated and 1,801 retained footprints, all verified;
- `part7_weighted.py` passes.

**Own recomputation at 5 and 7 (V-F).** My PARI code enumerates footprints in every mode at `p = 5, 7`
for all 15 pinned labels. It applies tests coded from the written theorems:

- first-slope leading forms;
- fractional depths;
- Theorem 2, cubed;
- the (4) comparison;
- Theorem 3, Theorem 4 (diagonal and torsion centre), and Theorems 7 and 8.

`part7_compare.py`:

- **Footprints.** The same 556 footprints as the certificate, none only on either side.
- **Witnesses.** Every author witness is matched by one of my tests, except Theorem 6 (`graph`), which I
  did not recode. At 5, its 3 footprints are also closed by my Theorem 7. Its 3 footprints at 7 are not
  covered by my tests, and no conclusion depends on them.

**Whole-prime conclusions, every footprint closed by my tests:**

| Label | Prime | Closed by |
|---|---|---|
| `alt14-inert`, `alt14-all` | 5 | Theorem 8 on all 20 footprints |
| `cubic-family` | 5 | slope and translated tests, plus Theorem 7 on the 11 retained footprints |
| `finite-flex` | 7 | slope, flex coefficient, fractional, (4) comparison |
| the ten samples | 7 | slope |
| `alt14-inert` | 7 | slope and torsion centre; also true but not stated in the report |

The retained footprints match the table of §5 of the report:

- `finite-flex`: 2 at 5;
- `flex-crt`: 2 at each of 5 and 7;
- samples: 6 at 5;
- `alt14-all`: all 66 at 7;
- `cubic-family`: 33 at 7.

**Generator.** The alternating generator committed later (`cf0d27e`) reproduces both pinned
alternating labels exactly.

## 6. Findings, by kind

**Clear defects.** None.

**Fixable gaps.**

1. **Make `F` explicit.** `p > 64H⁸`, for entries at most `H`, suffices for the inert-prime exclusion
   (§3). Say also that the estimates close at `s > 6M`.
2. **Calibrate §4's precision and test class.**
   - Traces get `3·(minority depth) = 6` digits for free in this footprint. State the precision through
     the Cayley products, or as trace valuation at least `N + 6`.
   - Say that only approximate congruences are produced: no exact `ℚ_p`-solution, and the label depends on
     `(𝒫, N)`.
   - In the README, replace "cannot exclude all rank-two labels" by "cannot exclude all labels by
     congruences of bounded precision on fully finite flex footprints".
3. **Provenance.**
   - At `3cd62e5` neither cited source (`coupled-packets/part7_alternating.py`, `part7_family.py`) was in
     the repository, so the links were broken at the reviewed commit. Both were committed later.
   - The cited SHA-256 of the alternating generator (`b988a2…`) does not match the committed file
     (`cb025d…`). The committed file reproduces both pinned labels, so update or drop the hash. The family
     file's hash matches.
4. **Footprint list.** Add the order-three tag rule, or restrict the list to free and order-two-tagged
   labels.
5. **"Cubic-compatible family close at 5"** (summary, README (ii)). Only the pinned representative is
   checked. Say "representative", or state the congruence conditions on the family under which Theorem 7
   applies.

**Weak concerns.** None.

**Optional remarks.**

1. Drop "free" from the formal-branch theorem: same-sign majorities with equal free parts have equal tags
   (§2).
2. `alt14-inert` is also excluded over `ℚ₇`, `ℚ₁₃`, `ℚ₁₉`, `ℚ₃₁`, `ℚ₃₇` and `ℚ₄₃` by the main transcript.
3. `p`-primary residues at `p ≥ 7` occur only in groups of order exactly `p` (§4).
4. Theorem 4: the inverse ordinate's derivative is `≡ 0 (mod p)` on the origin disk, not zero. This is
   repeated from Part 6.

## 7. What I did not check

- **Theorem 6 (the fifth-order pivot).** I did not recode its witnesses. No whole-prime conclusion
  depends on them: at 5 they are covered by Theorem 7.
- **Footprints at 11–47.** These rest only on the author's two replays, which pass. My own enumeration
  covers 5 and 7.
- **The cubic-family remarks at 13 and 19.** I did not check the pole ratios modulo 13 or the positive
  pivot valuation at 19.
- **Two-cubic and flex-sum witnesses** at other primes.
- **The weighted agreement for `flex-crt`.** I checked it only to the extent that none of my tests fires
  on its retained footprints at 5 and 7.
- **Ramified `p`-adic computation.** The bad modes rest on the inertia and valuation argument.
- **Exact `ℚ_p`-solvability** of the CRT labels. It is not claimed.
- **The census context** of the inputs.

## 8. Reproduction

Run in bash from the repository root, with PARI/GP 2.17 and Python 3 (standard library only). The block
takes about 25 seconds.

~~~sh
scratch="$(mktemp -d)"
nice -n 19 gp -fq reviews/rank2-uniform/part7_verify.gp < /dev/null > "$scratch/part7_verify.out"
diff <(grep -v Warning "$scratch/part7_verify.out") reviews/rank2-uniform/part7_verify.out && echo "part7_verify: same"
nice -n 19 python3 -B reviews/rank2-uniform/part7_compare.py
nice -n 19 python3 -B classical/rank2-uniform/part7_check.py > "$scratch/part7_certificates.txt"
cmp "$scratch/part7_certificates.txt" classical/rank2-uniform/part7_certificates.txt && echo "author certificate: same"
nice -n 19 python3 -B classical/rank2-uniform/part7_direct.py
nice -n 19 python3 -B classical/rank2-uniform/part7_weighted.py
~~~

| File | Checks |
|---|---|
| `part7_verify.gp` | **S.** `g = t − (K/3)t⁴ + O(t⁷)` from the group law, and (4) symbolically. **C.** The §4 construction at 5, 7 (`N = 10`) and 11, 13 (`N = 4`): branch, integrality, CRT labels and their properties, traces and Cayley products on actual `p`-adic points, control. **F.** Footprints at 5 and 7 for the 15 pinned labels with independently coded tests (one `FP` line each) |
| `part7_verify.out` | Its output |
| `part7_compare.py` | Footprint keys against the certificate at 5 and 7, the witness matching, retained footprints, whole-prime closures |

## Statements safe to put in the README

Status-table row (replaces the current Part 7 row):

| I | Marked rank two, uniformly in the class, seventh report: local cuts as theorems about labels, and what finite precision cannot do. **Theorems about all labels.** (a) The local cuts (exact order-two cubics, common flex coefficients, translated depth, the diagonal argument, a fifth-order pivot test and two weighted depth comparisons) hold as theorems about the footprints of any label at a prime `p ≥ 5`, on every sextic twist, with a complete footprint list for free and order-two-tagged labels. (b) No finite-precision congruence test covers all labels: for every finite set of primes at least 5 and every `N` there is a free label with nine distinct marks, no opposite pair, no rectangle equality and arbitrarily large pair determinant, with `ℤ`-independent local points in the fully finite flex footprint `(T₊, O)` of `y² = x³ + 16` at each prime, on which the six packet equations hold modulo `p^N` (Cayley products; the traces gain six further digits automatically). The label grows with `N` and the congruences are approximate: no exact `ℚ_p`-solution is claimed, so exact local solvability at finitely many primes is not addressed. (c) For a fixed label with nine distinct marks there is no formal branch with all displacements nonzero through a fully finite flex centre (degree-2, 3 and 5 comparisons force three identical marks). Explicitly: if the entries are at most `H`, these flex footprints have no physical `ℚ_p`-point at any inert prime `p > 64H⁸`, on any twist; at the remaining inert primes the depth is at most `6M`, `M ≤ log_p(64H⁸)`. **Computations on listed labels.** The two alternating-cycle representatives and the cubic-compatible representative are excluded over `Q_5`; the fully finite flex representative and ten sampled labels of determinant 10–40 over `Q_7`; a CRT representative keeps two flex footprints at every prime from 5 to 47 under the listed cuts. Primes 2 and 3 are outside the enumeration; the uniform rank-two theorem remains open | Written proofs with exact certificates; **refereed** (no defect): the construction reproduced on `p`-adic points at 5, 7, 11, 13, expansion (4) and `K/3` recomputed, the formal-branch and exceptional-prime arguments re-derived (the explicit `F(H) = 64H⁸` is the referee's), all 556 footprints at 5 and 7 recomputed and every whole-prime closure confirmed by independently coded tests; the fifth-order pivot witnesses and the primes 11–47 rest on the author's replays only | `s0 = 6`: refereed; not used | [`classical/rank2-uniform/PART7.md`](classical/rank2-uniform/PART7.md), [`certificates`](classical/rank2-uniform/part7_certificates.txt), [`reviews/rank2-uniform/REVIEW-PART7.md`](reviews/rank2-uniform/REVIEW-PART7.md) |

**Theorems about all labels:**

1. **No finite-precision congruence test covers all labels** (statement (b) above, with its calibration).
   *Written proof, refereed; reproduced on `p`-adic points at four primes.*
2. **No non-boundary formal branch at a fully finite flex centre**, for any label with nine distinct
   marks, tagged or not. *Written proof, refereed.*
3. **The inert-prime exclusion of fully finite flex footprints for `p > 64H⁸`**, and the depth bound
   `s ≤ 6M` at exceptional inert primes. *Written proof, refereed; `F` made explicit by the referee.*
4. **Theorems 1–8 and the footprint list at `p ≥ 5`.** *Written proofs, refereed (the order-three tag
   rule to be added).*

**Computations on listed labels:**

5. **`ℚ₅` exclusion** of `alt14-inert`, `alt14-all` (Theorem 8) and `cubic-family` (Theorem 7 plus the
   main transcript); **`ℚ₇` exclusion** of `finite-flex` and the ten samples. *Exact certificates,
   refereed; recomputed independently.*
6. **The CRT representative.** Two good flex footprints survive the listed cuts at each prime from 5 to
   47. *Exact computation, refereed.* This is not a claim about exact solvability.
