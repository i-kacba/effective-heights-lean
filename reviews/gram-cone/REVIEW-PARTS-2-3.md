# Referee report on `classical/gram-cone/PART2.md` and `PART3.md`

## Verdict

**No clear mathematical defect found.** Every theorem I was asked to check holds as the author scopes it.
Every certificate reproduces, both with the author's scripts and with my own code, which uses PARI group
arithmetic and the mark formulas of [SPEC §1](../../classical/gram-spec/SPEC.md) and imports nothing
from the author. I replayed **all 227** certificates, not a sample. Both Lean files compile with no
warnings and use only the standard axioms.

The repairs are about wording and labelling. Four are worth making:

1. **README, Part 3 row.** The prime-existence sentence has garbled quantifiers, and "a given marking
   supplies one plane" holds only when the span of the marks modulo ℓ has dimension two.
2. **PART3 §3, notation clash.** The letters `s`, `S` mean both the dimension of the span modulo ℓ and
   Programme B's scale quantities.
3. **PART2 §1, item 4.** The constant `0.484` is labelled "prior, refereed". In this attack only `0.677`
   is refereed, and the Lean file uses `0.677`.
4. **Reach of the results.** Any public summary of the "227 congruence neighbourhoods" and of the
   "99.9997%" must say how little they cover (§§2 and 6 below).

**What the two parts prove.**

- **The 40,000 cap is correct** as a conditional theorem. Its sector, `B = 0`, can be checked for a
  supplied square, but no square is known to lie in it.
- **The neighbourhood exclusions are correct.** They are statements about explicit residue classes of
  grids modulo `pq`. Nobody knows whether any rational square lies in any of these classes.
- **The 48.94 limit is correct** for the scalar chain it describes, and only for that chain.
- **The Kummer–Chebotarev theorem is correct.** It is a standard argument, here written out for `j = 0`.
- **The common-kernel obstruction and its bounds are correct.** The rank-two deduction is Lean-checked
  modulo named hypotheses.
- **The computed statement at ℓ = 1,000,003 and the reconstruction theorem are correct.** PART3 says
  clearly that the percentage counts ambient planes, not squares.

## Scope and method

**Reviewed.**
- `PART2.md`, `PART3.md`.
- Their scripts: `short_words.py`, `word-certificates.jsonl`, `common_kernel.py`, `one_prime.py`,
  `gap_count.py`, `signature_density.py`, `dual_signature.py`, `kummer_controls.py`.
- The standalone Lean files `CommonKernel.lean` and `TwoPlace.lean`.
- That the repairs requested in [`REVIEW.md`](REVIEW.md) (Part 1) were made. I did not redo Part 1.

**Background read.**
- [SPEC](../../classical/gram-spec/SPEC.md) and [`rank-two-gap.md`](../../classical/gram-cone/rank-two-gap.md).
- [Programme B](../../barrier/programme-b/REPORT.md) and [its review](../programme-b/REVIEW.md).
- [Coupled packets, review](../coupled-packets/REVIEW.md) and [`reviews/gramrank2`](../gramrank2/REVIEW.md).

**My checks.** All files are in this folder and carry the prefix `p23_`.

| File | What it checks |
|---|---|
| `p23_certificates.gp` | Builds the nine marks of every archived board modulo `p` from SPEC §1 (unique cube roots, since `p ≡ 2 mod 3`). Checks `#E(F_p) = p + 1` and that ℓ divides `p + 1` exactly. Computes the projected rows with `ellmul` and `elllog`. Checks every certificate word twice: by logarithms, and **directly in the group** (`((p+1)/ℓ)·Σ w_k Z_k = O`, with no logarithm). Checks rank over ℚ and word lengths. Also replays the ℓ = 509 minor sieve on all 227 boards, the one-prime enumeration, the 379-point envelope, and the dual test of PART3 §4 on all 227 planes (Fincke–Pohst through `qfminim` on the lattice `B`, a different method from the author's), and recomputes the union bound. |
| `p23_layers.py` | Enumerates **every depth profile** with values 0–4 obeying the finite-place rule "the minimum on every transversal is attained twice". From these it reads levels, cuts, crossing transversals and low edges. The author enumerates masks instead. It also evaluates every constant of PART2 §4. |
| `p23_kummer.gp` | Saturation and rank nine of all 227 controls at the nine primes, and the torsion prime. The repeated-value grid: curve, rows, rank, torsion. The nine auxiliary points: abscissae, bit lengths, actual `h/μ`. |
| `p23_reconstruct.gp` | Runs the reconstruction theorem of PART3 §5 once on the two explicit rank-two markings of PART3 §3. |
| `p23_complex_floor.py` | Numerical probe of the complex-place term behind the constant `0.484`. |

## Per-claim verdicts

| # | Claim | Verdict | Level |
|---|---|---|---|
| 1 | PART2 §4: `h ≤ 2B + F_*(h)`; `B = 0` implies `h < 40,000`, and `2 log Z < 318,050` using the prior reconstruction | **Correct** | Written proof, refereed here. Conditional sector of unknown occupancy. Prior inputs as in Part 1. Counts 48, 3 and 99, and all constants, replayed independently |
| 1a | The sector condition can be checked; is it occupied? | Checkable for a supplied square, given its Mordell–Weil lattice and the factorisations that give its depths. **No square is known to satisfy it** | — |
| 2 | PART2 §2: on the 227 neighbourhoods, rank two forces `h/μ ≥ (ℓ/87)² > 132,118,641`; rank three forces `h/μ > 5,421`; hence no square of rank ≤ 3 with `h/μ < 97`, and none of rank two with `B = 0` | **Correct** | Written proof, refereed. Exact certificates replayed on all 227 boards by independent code. The corollaries `h > 9,776,779` and `B > 4,861,000` also use the Prior floor 0.074 |
| 2a | PART2 §3: ℓ = 509 sieve (178–229), one prime at ℓ = 5003, joint coverage | **Correct** | Computed with certificate, replayed independently. The coverage paragraph uses the coupled-packet Part I theorem, which is refereed |
| 3 | PART2 §4: the scalar chain cannot certify below about 48.94 (109.40 for mixed phases); elementary point `2 log Z = 32` | **Correct** for that chain | Exact optimisation of a relaxed scalar system; numbers replayed |
| 4 | PART3 §2: every functional on `S_ℓ` occurs at a positive density of good primes `p ≡ 2 mod 3` with ℓ ∥ `p + 1`; the codimension-two criterion; `s = #{i : ℓ ∤ d_i}`; all but finitely many ℓ work in rank ≥ 2 | **Correct** | Written proof, checked line by line. Standard inputs. A standard result, not new |
| 4a | PART3 §2: uniform subsector (`I ≤ 137` or `1835`, every ℓ ≥ 139) | **Correct** | Written proof. Uses Programme B (refereed) and Voutier–Yabuta |
| 5 | PART3 §§1, 3: kernel `ker V + ℓℤ⁹` in rank two; `h/μ ≥ (ℓ/N)²`; rank three `√3ℓ/(2N²)` with eight words and `(h/μ)³ ≥ ℓ⁴/(2N⁶)` with nine | **Correct** | Proved. Rank two Lean-checked modulo named hypotheses. Rank three: the scalar steps are Lean-checked, and the Smith-form and Hadamard steps are a written proof, checked here |
| 5a | PART3 §3: the repeated-value grid and the nine auxiliary points | **Correct** | Exact arithmetic, replayed. Actual `h/μ` of the auxiliary marking is 5.44 |
| 6 | PART3 §4: dual test; at most `2.6440·10⁻⁶` of ambient 2-planes fail at ℓ = 1,000,003, N = 900; all 227 control planes pass | **Correct** | Proved union bound and short-basis lemma. Certificate replayed by a different method |
| 6a | PART3 §5: rank nine and ℓ-saturation of all 227 controls; applicability over the cubic fields | **Correct** | Computed with certificate (replayed); written proof |
| 6b | PART3 §5: reconstruction theorem, thresholds 25,088 and 3,650,402 | **Correct** | Written proof. Exercised once on two markings |
| 7 | PART2 §5: transport of the nonunit floors (the rank-three family fails); positivity exclusion of an exact row in one torsion coset | **Correct** | Written proof inside the model; the abscissa identity is Lean-checked |

## 1. The 40,000 cap (PART2 §4)

**Hypotheses.** These are inherited from `rank-two-gap.md`: a positive rational grid of nine distinct
cubes, `D ≠ 0`, marked rank two. The real-place step uses positivity. Write `s_v` for the spread of the
cell depths at `v`, `Δ_v` for the largest consecutive gap, and `B` for the total spread over
*exceptional* places. A place is exceptional when no largest cut has two crossing transversals whose
matched sums are ℤ[ω]-independent modulo torsion.

**New ingredients**, each checked:

- **At most three nested layers.** At a finite place every transversal has depths `(k, k, k+x)`
  (SPEC §2). So each strict superlevel set meets each transversal in 0, 1 or 3 cells. My enumeration of
  all admissible profiles finds at most 4 distinct levels, so `s_p ≤ 3Δ_p`. The largest ratio
  spread/gap is exactly 3. There are 48 distinct nontrivial cuts, and each is crossed by at least two
  transversals. This also re-confirms a Part 1 claim.
- **99 pairs of low edges.** Over all profiles and cuts, exactly 99 unordered pairs of low edges are
  crossed by a common cut. This agrees with the mask enumeration of `gap_count.py`.
- **Five phase classes per pair.** Modulo simultaneous conjugation there are five phase classes:
  `(1,1)`, `(1,ω)`, `(ω,1)`, `(ω,ω)`, `(ω,ω²)`. Conjugate pairs have conjugate determinants, hence
  equal norms. The rational pair is charged `|d|` and the mixed pairs `N(d)`. Hadamard bounds
  `|d| ≤ 4h/A < 62.5h`. This gives `log N_* ≤ 99·(1 + 4·2)·log(1 + 62.5h)`.
- **Torsion exponent `t₀ ≤ 3`.** At positive rank the rational torsion is 1, ℤ/2 or ℤ/3. The CM span of
  ℤ/2 is `E[2]`, of exponent 2. The ℤ/3 generator `(0, √16D)` is fixed by `[ω]`. Part 1 used 27,720.
- **Charging each prime once.** Assigning each nonexceptional prime to one pair and using
  `v_p(t₀n) ≤ v_p(t₀) + v_p(N_*)` charges every prime exponent once. With the refereed inequality
  `2Δ_p ≤ v_p(t₀n_π) + 1_{p=3}` (or `Δ_p ≤ 1/(p−1)` at 2, 3, 5, 7), the finite term is
  `(3/2)log(t₀N_*) + (3/2)log 3 + 3Σ log p/(p−1)`.
- **The real place** keeps `s_∞ ≤ 8Δ_∞` and `Δ_∞ ≤ log(12L) + 2` with `L = 1 + 188h`, as in
  `rank-two-gap.md` §4. The bound `L ≥ 3·62.5h` is right with `t₀ ≤ 3`.

**Assembly.** With the singular-packet bound `h < 2S + 6`, this gives `F_*` exactly as printed (2673 = 3·891).

**Constants** (`p23_layers.out`):

| Quantity | Value |
|---|---|
| `F_*(40000)` | 39,727.6. The replay's 39,752.87 is a valid rational upper bound |
| Fixed point `h = F_*(h)` | 39,707.9, so 40,000 is a safe round-up |
| `log H_T` | < 39,727.5 |
| `2 log Z` | < 317,822 < 318,050 |
| `F_*(9,776,779)` | 54,514 |
| `(9,776,779 − F_*)/2` | 4,861,132 > 4,861,000 |

**The sector.** For a supplied square the condition can be decided, given its lattice and the
factorisations needed for the depths. Its occupancy is unknown; the report says so.

## 2. The 227 congruence neighbourhoods (PART2 §§2–3)

**What a neighbourhood is.** Fix `p = 54,000,161`, `q = 84,000,251`, `ℓ = 1,000,003`. Both primes are
`≡ 2 mod 3`, and ℓ divides `p + 1` and `q + 1` exactly. Take an integral representative of a rational
additive grid: clear denominators of the roots. Its neighbourhood is the set of grids whose nine cube
values agree modulo `p`, and modulo `q`, with the values of one archived eight-cube grid. The ninth
archived entry is a cube value, not a cube.

- Since `p ≡ 2 mod 3`, the roots modulo `p` are then determined. So are `D mod p`, the reduced curve and
  the reduced marks. The projected rows are therefore identical to the control's.
- Rescaling the roots by λ is an isomorphism `(x, y) ↦ (λ⁴x, λ⁶y)`, so the rows do not change. Every
  unit is a cube modulo `p`. So the condition is really on the table up to a common unit factor, and up
  to the 72 grid symmetries, which permute the words.

**What is assumed about the square.**
- It is a rational grid with `D ≠ 0` lying in one neighbourhood. Good reduction at `p`, `q` is then
  automatic.
- Its marks generate a lattice `Λ ⊂ E_D(ℚ)/tors` of rank `r`.
- `h` is the largest mark height and `μ` the minimum of `Λ`.
- Positivity and distinctness are not used.

**Deduction.** It is correct.
- Rational torsion has order dividing 6, so the projection kills it and is a homomorphism on `Λ`.
- Independent rows exclude `r ≤ 1`.
- In rank two `Λ/ℓΛ ≅ F_ℓ²`. One of eight ℚ-independent kernel words escapes `ker V` (dimension seven).
  Its image lies in `ℓΛ ∖ {0}`, so `ℓ²μ ≤ ‖Vw‖² ≤ ‖w‖₁²h`.
- In rank three, nine independent words give three independent images in a sublattice of index `ℓ²`.
  Hadamard and Hermite (`γ₃ = 2^{1/3}`) then give `(h/μ)³ ≥ ℓ⁴/(2·121⁶)`.

**Replay** (`p23_certificates.out`). On all 227 boards:
- both reductions are good, all entries are units, and `#E(F_p) = p + 1`;
- the rows are independent;
- all 9 × 227 words vanish, both via `elllog` and by direct group arithmetic;
- the nine words have full rank over ℚ, and so do the first eight;
- the maximal length of the first eight ranges over 63–87, and of all nine is at most 121.

Hence `(ℓ/87)² = 132,118,641.83`, `0.074·(ℓ/87)² = 9,776,779.50`, and
`(ℓ⁴/(2·121⁶))^{1/3} = 5,421.10`. My row for board 3 is the transpose of the row printed in PART2. PART2
states its sample grid transposed relative to `archive.csv`, so both agree. The rows in
`CommonKernel.lean` are therefore the true rows of the displayed grid.

**Smaller moduli.**
- **ℓ = 509.** The minimum over all 508 scalars of the largest centred minor ranges over 178–229 on all
  227 boards (222 for the displayed board). This exceeds `⌊2·97/√3⌋ = 112`.
- **One prime, ℓ = 5003.** The envelope has 379 points. The surviving counts are
  `1847492, 137188, 9404, 428, 12, 0`, exactly as stated, and my enumeration in GP is independent.

**Joint coverage.** "`h/μ < 3√3/2` excluded everywhere" follows from `Δ ≤ 2h/(√3μ) < 3`. With `Δ ≤ 2`
every packet word has sup-norm ≤ 2. The coupled-packet Part I theorem then applies; it is refereed as
correct in [`reviews/coupled-packets`](../coupled-packets/REVIEW.md).

**How much this covers.** Each neighbourhood is one class of tables modulo `pq` up to a unit factor.
Additive tables modulo `p` form a five-parameter family, so a class has relative size about `(pq)⁻⁴ ≈ 2·10⁻⁶²`,
and the 227 classes together, with symmetries, still less than `10⁻⁵⁷`. This is heuristic bookkeeping,
not a statement about squares, since none is known. PART2 says correctly that "rational realizability
… in any of them is unknown". Public summaries must keep the words "on these neighbourhoods".

## 3. The limit 48.94 (PART2 §4, last paragraph)

**The relaxed system.** Set every additive error to zero. Allow one pair per prime with `s_p = Δ_p`, and
no torsion, real or bad-place loss. Keep only:
- `A₀ = (√3/2)·0.074`,
- `2S ≤ k log(4h/A₀)`,
- `h ≤ 2S` and `log H_T ≤ 2S`,
- the reconstruction `3 log Z < log 12 + 6(log H₁ + log H₂)`.

Each of these is at least as strong as the corresponding inequality the chain actually uses. So any
point feasible for this system is feasible for the chain, and the chain cannot prove less than its
optimum.

**The optimum.** It is `8u + (2/3)log 12`, where `u` is the larger root of `u = k log(4u/A₀)`. This gives
`u = 5.9106` and 48.941 for `k = 1`, and `u = 13.468` and 109.403 for `k = 2`. The elementary point
`h = 2S = log H₁ = log H₂ = 4` is feasible, since `e⁴ = 54.6 < 16/A₀ = 249.7`; it gives `2 log Z = 32`.

**Scope.** The conclusion is about this chain only, and the author says so. Two small remarks are in §8(d).

## 4. The prime-existence theorem (PART3 §2)

I checked each step.

**The Galois image.**
- **Freeness.** `E[ℓ]` is free of rank one over `A = ℤ[ω]/ℓ`, because the period lattice is a
  fractional ideal of the maximal order.
- **Order prime to ℓ.** For ℓ ≥ 5, `A` is a field or `F_ℓ × F_ℓ`. So `Gal(F/k) ⊂ A^×`, `G` lies in the
  normalizer `A^× ⋊ ⟨c⟩`, and `ℓ ∤ |G|`.
- **`k ⊂ F`.** If `σ` fixed `E[ℓ]` and moved ω, then `[ω − ω̄]` would kill `E[ℓ]`.
- **Determinant.** It is the cyclotomic character. It is onto over `k` because `k ∩ ℚ(μ_ℓ) = ℚ`.
- **A nonscalar element.** One element has non-square determinant, so it is not scalar. It generates `A`.
- **Absolute irreducibility.** `A + Ac = M₂(F_ℓ)`; the argument that `uc = v` forces `u = 0` is right.
  So `End_G(E[ℓ]) = F_ℓ`.

**Kummer.**
- `L/ℚ` is Galois. The map `σ ↦ (σB_i − B_i)` is `G`-equivariant.
- A proper submodule `H` of `E[ℓ]^s` lies in the kernel of a nonzero `G`-map to `E[ℓ]`, by Maschke and
  isotypicity. Such a map is a scalar row `(α_i)`.
- Then `Σα_iB_i` is `F`-rational. Inflation–restriction (`H¹(G, E[ℓ]) = 0`) and the injectivity of the
  Kummer map put `Σα_iU_i` in `ℓE(ℚ)`, a contradiction. So `Gal(L/F) = E[ℓ]^s`.

**From Galois elements to primes.**
- The map `Ū ↦ class of Frob(B̄) − B̄` is the standard injection
  `E(F_p)/ℓE(F_p) ↪ E[ℓ]/(Frob − 1)E[ℓ]`.
- When `Frob|_F` is conjugate to `c`, the eigenvalues are `±1` and both sides have order ℓ.
  (Supersingular reduction gives the characteristic polynomial `X² + p ≡ X² − 1`.)
- Lifts of `c` vary the `s` translations independently.
- `[F(μ_{ℓ²}) : F] = ℓ`, and `L ∩ F(μ_{ℓ²}) = F` because `E[ℓ]^s` has no trivial `G`-quotient. So the
  cyclotomic value `−1 + ℓ mod ℓ²`, which gives ℓ ∥ `p + 1`, can be prescribed independently.
- Chebotarev applies. The projective row is conjugation-invariant.

**Corollaries.**
- `s = #{i : ℓ ∤ d_i}` follows from Smith form. `Λ_sat` is a direct summand, and `E(ℚ)/ℓ = (E(ℚ)/tors)/ℓ`
  because ℓ ∤ 6.
- The criterion `s − rank V_ℓW̄ ≥ 2` is right.
- "All but finitely many ℓ" holds: those ℓ ∤ `I` in rank two, and ℓ ∤ `d₂` in rank three.

**Role of the inputs.**
- *The CM field* gives the prime-to-ℓ image and absolute irreducibility, hence the full Kummer image.
  Through `c` it also gives `p ≡ 2 mod 3` and the cyclic order-ℓ quotient.
- *Saturation* decides `s`, that is, which rows exist at all.

**Uniform subsector.** It checks: `h ≤ 4T + 0.635` from `log H = L/6 + S + F + ρ`;
`L/6 < 6μ_sat + 1.59`; `h/μ_sat < 24 + 6.995/0.074 < 119`. This gives `I ≤ ⌊(2/√3)·119⌋ = 137` and
`I ≤ ⌊(2^{1/3}·119)^{3/2}⌋ = 1835`.

**Novelty.** This is Bashmakov–Ribet Kummer theory, specialised. PART3 calls it "proved here from
standard … inputs" and claims no novelty. The README should not either.

## 5. Common kernel, bounds, and `TwoPlace.lean` (PART3 §§1, 3)

**Common kernel.** `ker(a; b) = V⁻¹(ℓΛ) = ker V + ℓℤ⁹`. This holds because `(a; b) = U·V mod ℓ` with
`U` invertible, and `V` maps onto `Λ`. It does not depend on `p` and `q`.

**Rank-three bounds.**
- *Eight words.* `j = 2` images. Their saturated span `M` gives index divisible by ℓ (Smith form), so
  `ℓμ/γ₂ ≤ N²h`.
- *Nine words.* `M = Λ` and the index is divisible by `ℓ²`.

All thresholds in §3 check: 856.85, 847,773.05 and 48,923.14. The finiteness remark at the end of the
first paragraph of §3 is correct: `rank VW ≥ r − 1` for every candidate, so `s − rank ≤ 1`.

**`TwoPlace.lean`.** I compiled it from the repository root with `lake env lean -j1`. It exits 0 in about
13 s with no warnings. It contains no `sorry`, `admit`, `axiom` or `native_decide`. All five theorems
depend only on `propext`, `Classical.choice`, `Quot.sound`.

**What it proves.** `eightWords` derives `(ℓ/N)² ≤ h/μ` from a structure `Data` with these named
hypotheses:
- an integral evaluation `evalZ` agreeing with a ℚ-linear map of rank 2;
- both reductions factoring through the lattice coordinates (`pFactors`, `qFactors`), with
  `ad − bc ≠ 0`;
- `height (ℓx) = ℓ²·height x`;
- `μ ≤ height x` for `x ≠ 0`;
- the triangle bound `height(evalZ w) ≤ |w|₁²h`.

Arithmetic enters only through these fields: good reduction, killing of torsion, and the
homomorphism. The step from "the nine-entry rows are independent" to `ad − bc ≠ 0` is not formalised. It
is trivial (rank of a product). `dimensionOfWordImages` is the general dimension count.
`eightWordsRankThree` and `nineWordsRankThree` are the scalar steps, with the area or volume inequality
and Hermite's inequality as hypotheses. The Smith-form and Hadamard deductions of those hypotheses are
written, and correct. PART3's "Formal status" paragraph describes this accurately.

**`CommonKernel.lean`.** It exits 0 in about 7 s with no warnings. Its ten theorems use at most the three
standard axioms; the `decide` certificates use `propext` or nothing.

## 6. The computed statement at ℓ = 1,000,003 and reconstruction (PART3 §§4–5)

**Dual test.**
- `ℓM* = B` holds: there is an inclusion and both sides have determinant `ℓ⁷`.
- The short-basis lemma is a standard argument on Korkine–Zolotarev bases (compare
  Lagarias–Lenstra–Schnorr): `‖b_j‖² ≤ (4/3)^{n−1}d_n²` and `d_n ≤ 1/λ₁(M*)`, with the geometric sum
  correct for every `j`.
- `‖·‖₁ ≤ 3‖·‖₂` in dimension nine gives the constant `256/27`.
- Both threshold pairs hold. The rank-three one at `N = 900` has a margin of only 3%:
  `ℓ⁴/(2·97³·900⁶) = 1.031`.

**Union bound.**
- The incidence probability is `(ℓ² − 1)/(ℓ⁹ − 1)`.
- The ±-halving and the cube packing inside radius `R + 3/2` are right.
- The values are `2.6439·10⁻⁶` and `2.5157·10⁻⁸` with `π < 22/7`, and `2.6397·10⁻⁶` with the true π.
  The stated `26440/10¹⁰` and `252/10¹⁰` are correct.
- `qfminim` finds no nonzero vector of `B` of norm below `R²` on any of the 227 control planes.

**Is the percentage scoped correctly?** Yes. PART3 says twice that these are counts of possible row
spaces, that a fixed low-rank square's planes lie in its own small space, and that "it does not put a
measure on rational squares". One point should be said explicitly in public summaries: **every**
favourable marking of rank ≤ 3 necessarily fails the test on each of its planes, since the test is sound.
So the fraction can never be read as a probability that such a square is excluded. The percentage is
`1 − 2.6440·10⁻⁶ = 99.99973560%`. The 2000-sector row depends on Programme B Part 2, which is not yet
refereed; PART3 marks this.

**Saturation.**
- All 227 controls have an invertible 9 × 9 row matrix modulo ℓ at the nine listed primes.
- A torsion prime ≤ 23 exists in my test. The author uses ≤ 47, because they also require units.
- So the controls have rank nine and are ℓ-saturated in `E(K_i)/tors`.
- The transfer to the cubic fields is right: `K_i` is real, so `c` is available. `K_i(ω)` has abelian
  part `ℚ(ω)`, so `K_i(ω) ∩ ℚ(μ_ℓ) = ℚ`.

**Reconstruction.** The proof is correct: Hadamard and Hermite bound the minors, the gcd is one, and two
bounded lifts have cross-differences below ℓ. I exercised it once on the repeated-value grid and on the
nine auxiliary points. The unique bounded Plücker lift at ℓ = 1,000,003 equals ± the true minors of `V`.

## 7. Rank three in PART2 §5

**Transport.** In the family the total unequal-phase mass at a centre of row `i` is
`4·h_ip_i/2 + 2·h_i(1−2p_i)/2 = h_i ≥ 0.95`.
- Every centre outside row `j` produces, from its two deep sums, a point of free class `(ζ−η)W_j`.
  This class is a unit times `(1−ω)W_j`.
- The CM span of rational torsion has order ≤ 4 (`E[2]` or ⟨(0, c)⟩), so `t ≤ 4`.
- Summing once per translate gives `17.1 > 12.6` after homogenisation.

**Positivity.** Three distinct points in one torsion coset at positive rank need ℤ/3 = ⟨(0, c)⟩ with
`c² = 16D > 0`. Then `x(P+T)·x(P−T) = −4c²/x < 0`. Correct. The consequence for sequences with bounded
`h/μ` is right.

## 8. Findings by class

**(a) Clear defects.** None.

**(b) Fixable gaps.**

1. **README, Part 3 row.**
   - *Quantifiers.* "For every prime ℓ ≥ 5 and every marking of rank ≥ 2, independent reductions exist
     for all but finitely many ℓ" contradicts itself. Use the text in §9.
   - *"A given marking supplies one plane".* This holds only when `s = 2`, for example rank two at a
     saturated ℓ. A saturated rank-three marking supplies every plane of its 3-space.
2. **PART3 §3, notation.** The repeated-value example writes "s = 1, F = S = 0" with Programme B's
   meanings, while §2 defined `s = dim S_ℓ` and `S_ℓ`. Rename the Programme B quantities, for example
   `s_B` and `S_B`.
3. **PART2 §1 item 4, constant 0.484.**
   - *The label.* It is called "prior, refereed". In this attack only 0.677 is refereed (Part 1 review
     §2), and `CommonKernel.lean` uses 677/1000.
   - *My probe* (`p23_complex_floor.out`, numerical only). `Ξ_ℂ` alone tends to `−(log 2)/3 = −0.231` as
     `|t| → ∞`, and the grid finds nothing lower. So 0.484 cannot come from `Ξ₃ ≥ −(log 3)/4` together with a bound on `Ξ_ℂ` alone, which
     gives 0.506. It does hold numerically if the complex depth is kept: `e_ℂ + Ξ_ℂ ≥ 0` on the whole
     grid, with infimum at `t = 0`.
   - *Repair.* Quote 0.677 as the constant proved here, or label 0.484 as Prior and say that it uses
     `e_ℂ + Ξ_ℂ`.
   - *Effect.* None. Every use in Parts 2–3 is homogenised or a limit.
4. **PART2 §4, hypotheses.** Restate them in one line: a positive rational grid of nine distinct cubes,
   `D ≠ 0`, marked rank two. The theorem relies on them through `rank-two-gap.md` (real place).

**(c) Weak concerns.**

- *Size of the excluded sets.* The 227 neighbourhoods, the 227 classes at ℓ = 509 and the single class
  at ℓ = 5003 are explicit residue classes of negligible relative size (§2). Whether any rational square
  lies in them is unknown. Any summary that drops "on these neighbourhoods" would overstate the result.
- *The 40,000 sector.* Like the 600,000 sector of Part 1, its occupancy is unknown. Both cap the
  `B = 0` part only, and are far above the search range 27.6.
- *The Kummer theorem is standard.* Present it as such.

**(d) Optional remarks.**

- The "exact cutoff 3.242924" is for the round target 27.6. For `2 log(10⁶) = 27.631` it is 3.2468.
- The "S = 0" value 44.634 omits the `2δ` term (48.833 with it). Both exceed 27.6.
- `F_*(40000) ≈ 39,727.6`; the fixed point is about 39,708.
- ℓ ∥ `p + 1` is needed only for the "multiply by `(p+1)/ℓ`" recipe. PART3 §1 already says so.

**Part 1 repairs** (from [`REVIEW.md`](REVIEW.md) §6).

| Item | Status |
|---|---|
| (b)1, name the selected CM-place floor | Made in prose: `REPORT.md` §2 and PART2 §1 item 4, with 0.677. SPEC §5 lists it as an extension of the bundle. **Not** added as a field of `GramHypotheses` in `GramSpec.lean`, which the review requested. `CommonKernel.lean` states it as a standalone lemma `selectedCMFloor` with explicit hypotheses. Remaining bookkeeping, minor |
| (b)2, label the reconstruction as Prior | Made in `rank-two-gap.md` and PART2 §4. The README row for Part 1 (`2 log Z < 14,400,018`) still lacks the label. The README is not the author's file |
| (b)3, physical scope sentence | Made (`REPORT.md` §2) |
| (c), 399 records are 74 configurations | Made (`REPORT.md`, controls paragraph) |
| (d), `c₀` and `t₀` | Adopted (0.677; `t₀ ≤ 3` in PART2) |

## 9. Statements safe to put in the README

The status for both rows: **Refereed** (no clear defect; wording repairs), with a link to
[`reviews/gram-cone/REVIEW-PARTS-2-3.md`](REVIEW-PARTS-2-3.md).

**Part 2 row (replace the claim text):**

> Gram route, second report. (i) For a positive rational grid of nine distinct cubes of marked rank two,
> `h ≤ 2B + F_*(h)`, where `B` is the depth spread at places whose largest cut has no two independent
> matched sums. In the sector `B = 0` the largest canonical height of a cell is below 40,000 (was
> 600,000), and `2 log Z < 318,050` with the prior two-line reconstruction. Whether any square lies in
> this sector is unknown. (ii) Two fixed primes `p = 54,000,161`, `q = 84,000,251` with `ℓ = 1,000,003`:
> a rational grid whose cube-value table agrees modulo `p` and `q` with one of the 227 archived eight-cube
> grids (227 explicit residue classes, each of relative size about `10⁻⁶²`) has, if its marks have rank
> two, `h/μ > 132,118,641`, and if rank three, `h/μ > 5,421`. So none lies in Programme B's favourable
> sector `h/μ < 97` with rank ≤ 3, and none of rank two lies in the `B = 0` sector. Whether any rational
> square lies in these classes is unknown. (iii) With all additive errors set to zero, the present scalar
> chain admits root-scale values up to 48.94, so it cannot certify the search range 27.6. (iv) The
> rank-three row-constant family of the leading-order model fails the common-kernel floors.

Evidence: written proofs, refereed. Exact certificates replayed independently on all 227 boards. The
common-kernel linear algebra is kernel-checked standalone. Inputs: Prior floor 0.074, Prior two-line
reconstruction.

**Part 3 row (replace the claim text):**

> Gram route, third report. (i) Standard Kummer–Chebotarev argument, written here for `j = 0`: for a
> rational Mordell curve and a prime `ℓ ≥ 5`, every functional on the span `S_ℓ` of the marks in
> `E(ℚ)/ℓE(ℚ)` occurs, up to scalar, as the reduction row at a positive density of good primes
> `p ≡ 2 mod 3` with `ℓ ∥ p + 1`. Two independent rows annihilating prescribed words exist exactly when
> the words' images have codimension ≥ 2 in `S_ℓ`. For a fixed marking of rank ≥ 2 this holds at every
> `ℓ ≥ 5` except the finitely many dividing the saturation index (rank two) or the second elementary
> divisor (rank three). (ii) In rank two every independent pair of rows has the same kernel
> `ker V + ℓℤ⁹`. Eight independent common-kernel words of length ≤ `N` force `h/μ ≥ (ℓ/N)²` (Lean-checked
> modulo named hypotheses). In rank three, nine force `(h/μ)³ ≥ ℓ⁴/(2N⁶)`. Changing primes therefore
> cannot certify an actual favourable low-rank square; what is missing is an a priori bound for the
> lengths of such words. (iii) At `ℓ = 1,000,003` a sufficient test on two observed rows excludes rank ≤ 3
> with `h/μ < 97`. At least 99.9997% of all 2-planes of `F_ℓ⁹` pass it. This counts ambient planes only:
> every favourable marking of rank ≤ 3 fails the test on its own planes, so the figure says nothing about
> the proportion of squares. All 227 control planes pass, and all 227 controls have rank nine and are
> ℓ-saturated over their cubic fields. (iv) For a supplied marking of rank `r = 2` or `3` with
> `h/μ < 97`, `r` independent reduction rows at a prime `ℓ > 25,088` (`r = 2`) or `ℓ > 3,650,402`
> (`r = 3`) determine the rational row space of its marks, hence its candidate relation lattice,
> uniquely. Whether a favourable square of rank two or three exists remains open.

Evidence: written proofs, refereed. Exact certificates replayed independently. `TwoPlace.lean`
kernel-checked standalone under named hypotheses.

**Part 1 row:** add "(Prior two-line reconstruction)" after `2 log Z < 14,400,018`.

## 10. Reproduction

From the repository root, with a PARI/GP binary as `gp` (2.17.4 used here), one command at a time.

My checks:

~~~sh
nice -n 19 gp -fq reviews/gram-cone/p23_certificates.gp < /dev/null
nice -n 19 gp -fq reviews/gram-cone/p23_kummer.gp < /dev/null
nice -n 19 gp -fq reviews/gram-cone/p23_reconstruct.gp < /dev/null
nice -n 19 python3 -B reviews/gram-cone/p23_layers.py
nice -n 19 python3 -B reviews/gram-cone/p23_complex_floor.py
~~~

Outputs are in the matching `p23_*.out` files. Each run takes under half a minute.

The author's scripts all reproduce their printed results:

~~~sh
nice -n 19 python3 -B classical/gram-cone/short_words.py --verify < classical/gram-cone/word-certificates.jsonl
nice -n 19 python3 -B classical/gram-cone/common_kernel.py
nice -n 19 python3 -B classical/gram-cone/one_prime.py
nice -n 19 python3 -B classical/gram-cone/gap_count.py
nice -n 19 python3 -B classical/gram-cone/signature_density.py
nice -n 19 python3 -B classical/gram-cone/dual_signature.py
nice -n 19 python3 -B classical/gram-cone/kummer_controls.py
nice -n 19 lake env lean -j1 classical/gram-cone/CommonKernel.lean
nice -n 19 lake env lean -j1 classical/gram-cone/TwoPlace.lean
~~~

Use the repository's pinned Lean toolchain for `lake`.

For the axiom audit, append `#print axioms` lines to a copy of each Lean file outside the author's
folder, and run the same command on the copy.

## 11. Not checked

- **The prior inputs** of Part 1: the Gram intervals, the uniform floor 0.074, the real defect δ, the
  two-line reconstruction, and the 0.484 derivation of the earlier attack. I only probed the last one
  numerically.
- **Two claims of PART2 §1 item 5**: abscissa collisions on the smallest row, and "at least five of six
  packets are scalene".
- **The six "separate packet" words** printed in PART2 §3. They are labelled as certifying nothing.
- **The rank-three part of the coupled-packet work beyond its refereed Part I.**
- **Programme B Part 2** (`h/μ < 2000`), which the 2000-sector row of PART3 §4 depends on. It is not yet
  refereed.
