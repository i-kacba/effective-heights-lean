# Referee report: effective height at marked rank two

Report under review: [`classical/rank2-effective/REPORT.md`](../../classical/rank2-effective/REPORT.md).
Independent referee of this attack. Evidence levels as in the repository README.

**Outcome.** I found no defect in the four claims.

- **Main bound (claim 1): correct.** I recomputed every constant with exact arithmetic. The degree
  formula holds and I tested it on four abelian subvarieties by counting points on random Segre
  hyperplanes. The normalisations agree across Voutier–Yabuta, Viada (Philippon/Zhang) and the
  prior comparisons. The stated values `2.679·10²⁵` (rank two) and `2.430·10³⁰` (rank three) are
  correct upward roundings of `2.678029·10²⁵` and `2.429614·10³⁰`.
- **Prior inputs of claim 1 can be removed.** The two prior height comparisons it imports are not
  load-bearing. Published bounds (Cremona–Prickett–Siksek; Viada, Proposition 2.1) give the same
  numbers with room to spare. The bound then depends on the earlier attacks only through the
  nine-mark construction of `V`.
- **Claims 2–4: correct as scoped.** The span-two statement and the negative statements are
  correct. The Chevalley–Weil step is sound for the large-class sector. It is conditional on the
  prior free-action theorem, which it uses within that theorem's stated scope, and it is
  effective in principle only.

The repairs are wording and dependency changes (§6).

## 1. What I checked and how

| Item | Method | Result |
|---|---|---|
| `deg B_P = r! 3^r Σ det(U_I)²` | Riemann–Roch/Cauchy–Binet derivation; point counts on random Segre hyperplanes for `(P,2P)`, `(P,2P,3P)`, `(P,Q,P+Q)`, `(P,Q,P+Q,P−Q)` over `GF(32003)` ([`degree_test.sing`](degree_test.sing)) | 15, 42, 54, 162, all equal to the formula |
| Plücker bound `(γ_r h/μ)^(r/2)` | Hadamard and Hermite, written check | correct |
| Voutier–Yabuta normalisation and constant | primary text (arXiv 1305.6560v4, §2 and Thm 1.2) | `ĥ = ½ lim 4⁻ⁿ h(x(2ⁿP))`, i.e. `ĥ_O`; `μ > ℓ/36 − 2` safe |
| Zhang and arithmetic Bézout | primary text of Viada (arXiv 1609.04615, Thms 2.2–2.3, Prop. 2.1, Prop. 5.1, Thm 1.3) | forms used by the report match, including no additive term in Zhang for `h₂` and no properness hypothesis in Bézout |
| `C₀`, `h₂(H)`, `h₂(V)`, `A_r`, final bounds, `D_C`, CW scale, exponents | exact rationals with certified log bounds ([`arithmetic.py`](arithmetic.py), output [`arithmetic.out`](arithmetic.out)) | all pass |
| Transfer `4L ≤ 2Σ h(w_i)` | independent derivation, monomial identity checked on random grids | correct |
| `h ≤ 2L+2` (prior) | rederived from Cremona–Prickett–Siksek Thm 1 (primary text) | `h ≤ 2L + 1.503` |
| Chevalley–Weil formula | primary text of Bilu–Strambi–Surroca (arXiv 0908.1233, Thm 1.3, definition of `∂`) | matches the report's `W_C` and normalisation |
| Prior free-action theorem | read the prior audit note on scalar stabilizers (read only, not refereed) | the report uses it within its stated scope |

## 2. Claim 1: the main bound

**Statement.** Take a primitive positive grid whose nine rational marks span a group of rank exactly
`r=2`. Suppose `ℓ ≥ L/10` and the normalised nine-mark point `P` is an isolated point of
`V ∩ (B_P+ζ)`, where `B_P+ζ` is its minimal torsion coset. Then `L < 2.679·10²⁵`.

### 2.1 Steps

1. **Minimal coset and degree.** With `U` the `9×r` coefficient matrix in a basis of the marked
   lattice, `f_U` has the integer left inverse, so it is a closed embedding. The geometry report
   (§6) shows the CM rank equals the integer rank, so `f_U(F^r)+ζ` is the minimal torsion coset.
   - On `F^r`, `f_U^*L` is the Hermitian form `UᵀU`. Hence `L^r·B = r! det(UᵀU) = r! Σ_I det(U_I)²`
     by Cauchy–Binet. The plane-cubic hyperplane class is `3[O]` because `O` is a flex.
   - This is the report's formula (2). The four point counts agree with it, including a case with
     a minor of absolute value two.
   - The coefficients `648` and `13,608` are correct.
2. **Minors.** `|det U_I| = vol(v_I)/covol(Λ) ≤ h^{r/2}/(μ/γ_r)^{r/2}`. This is correct for the
   Néron–Tate form, whose diagonal value is `ĥ_O`.
3. **Normalisations.**
   - Voutier–Yabuta use `ĥ_O`. The marks are rational on `y²=x³+16d`, and `b=16d/k⁶` is
     sixth-power-free with `|b| ≥ |d|/4`, so `μ > ℓ/36 − 0.27 > ℓ/36 − 2`. The literature report
     has the same derivation.
   - `h = max ĥ_O(P_i)` uses the same normalisation, so `h/μ` is consistent.
   - Viada's `ĥ` (Philippon's, a different scaling) appears only in (1) and (6), which no claim
     here uses. The report keeps them apart.
4. **Heights of `F⁹`, `B+ζ` and the packet hyperplanes.** Viada's Theorem 2.3 states Zhang's
   inequality `μ₂(X) ≤ h₂(X)/deg X ≤ (1+dim X) μ₂(X)` with no additive constant.
   - Dense torsion gives `h₂(F⁹) ≤ 270 D₀` and `h₂(B+ζ) ≤ 27(r+1) deg B`.
   - Each packet hyperplane has seven coefficients equal to one. I checked this by substituting
     `y=8v+4`, `x=4w`. The dense set of root-of-unity points gives `μ₂ ≤ ½ log(M+36) < 4.945`,
     hence `h₂(H) ≤ 5M`.
   - Consistency check: the lower inequality forces `h₂(H) ≥ σ_{M−1} ≈ 93,142`, which is
     compatible with the upper value `≈ 97,318`.
5. **Bézout chain.** Viada's Theorem 2.2 (Philippon, Théorème 3) sums over all irreducible
   components of `X∩Y`, without multiplicities or properness. Nonnegativity of the other
   components follows from the lower Zhang inequality.
   - The extra components `{P_j=O}`, created by multiplying a packet form by the missing `z_j`,
     are harmless for the same reason.
   - Exact `C₀`: at most `6,861.2` on the five cuts and `13,643.0` for the final intersection,
     below the report's `20,000`.
   - `h₂(V) ≤ 592,320 D₀ < 600,000 D₀`.
   - That the chain ends at `V` needs one more sentence than the report gives (gap G1 below).
6. **Final intersection.** `{P}` is an irreducible component by the isolation hypothesis. This
   gives `h₂(P) ≤ D₀ deg B (620,000 + 27(r+1))`.
7. **Transfer to `log Z`.** Write `R_rc` for the four-root products and `w_rc = R_rc/δ²` for the
   `F`-abscissae. Then `g_ij² ∝ Π_{S_ij} w_rc`, where `S_ij` is the cell `(i,j)` together with
   the four cells sharing neither its row nor its column.
   - So `2 log Z = h([g²]) ≤ Σ h(w_rc) ≤ h₂(P)`, which is the report's `L ≤ h₂(P)/2`.
   - I derived this independently and checked the monomial identity on random grids.
8. **Arithmetic.**
   - With `L ≥ 1440 = 144/ε`: `μ > εL/72`, `h ≤ 3L` and `γ_r < 2`, so `γ_r h/μ < 4320`.
   - `A₂ = 1.434986·10¹⁸`, giving `L < 2.678029·10²⁵`.
   - `A₃ = 3.013602·10¹⁹`, giving `L < 2.429614·10³⁰`.
   - Both exceed `1440`, so the case split closes. Inequality (4) is correct algebra.
9. **Isolation on the ordinary locus.** A positive-dimensional component of `V∩(B_P+ζ)` through
   `P` has `h=r`. Habegger's condition `dim Y ≥ s+h−n+1` is then `1 ≥ 1` both at `s=7, r=2` and
   at `s=6, r=3`.
   - So `V^{oa,[7]}` (resp. `[6]`) consists of isolated points. This follows from the definition
     alone.
   - The bound itself uses no anomalous index; the index only gives nonemptiness of the open.

### 2.2 What is proved here and what is imported

| Input | Source | Status in this review |
|---|---|---|
| Degree formula, minor bound, Bézout chain, final arithmetic | derived in the report | checked, correct |
| Voutier–Yabuta Thm 1.2; Viada Thms 2.2–2.3; Hermite constants | published | statements and normalisations checked against the primary texts |
| `h ≤ 2L+2` | prior | not load-bearing: only `h ≤ 3L` is used; CPS Thm 1 gives `h ≤ 2L+1.503` (§1 table) |
| Torsion `h₂ ≤ 3` per coordinate | prior | not load-bearing: Viada Prop. 2.1 plus the linear change to `F` gives `≤ 10.52`. With exact `C₀` this still yields a smaller `A_r` (`1.25·10¹⁸ < 1.435·10¹⁸`) |
| `4L ≤ 2Σh(w_i)` | prior | rederived independently |
| Rational torsion in `E[6]` | classical (Mordell curves) | standard |
| Nine-mark map, the variety `V`, packet equations, CM rank = integer rank | prior (Lean identities there); recomputed in `classical/geometry` (referee in progress) | used within scope |

## 3. Claim 2: the scope statements

**(a) Remaining points lie on an explicit finite family of curves. Correct.**
- If `ℓ ≥ L/10` and `L ≥ 1440`, the primitive Plücker vector of `B_P` lies in the box `|·| < 4320`.
  Primitivity holds because `U` has an integer left inverse.
- A non-isolated `P` lies on a component of dimension at least one of `V∩(B_P+ζ)`, with
  `ζ ∈ F[6]⁹` taken modulo `B_P`.
- A two-dimensional component would be an abelian-surface translate through a physical point. It
  would contain elliptic translates, which the packet theorem excludes (`classical/geometry` §5;
  prior).
- The list has fewer than `8641³⁶·6¹⁴ ≈ 10^152.6` index pairs and depends only on `ε`, not on the
  unknown Habegger directions.

**(b) Every rank-two matching curve of the prior Faltings argument has abelian span exactly two, so
Manin–Demjanenko does not apply. Correct.**
- Span at most two: the curves are components of `V∩(A+T)` with `dim A = 2`.
- Not one: a span-one curve is an elliptic translate through a physical point.
- Viada's Theorem 1.3 requires rank `r < max(r_C − t_C, t_C)`. Here `t_C = 2` and `r_C ≤ 4`, so
  `r = 2` fails.
- The same holds for fibres at fixed nontorsion offsets.
- The prior fixed-class step uses Mordell–Lang on the packet surface, not on curves; the report's
  bullet correctly names only the curve steps.

**(c) Chevalley–Weil cutoff. Sound in the large-class sector; conditional on prior results;
effective in principle only.** The chain of reasoning:

1. `C̃ → C̃/H_C` is a finite étale map of smooth projective curves over a computable number field
   `F_C ⊇ μ₆`. This uses two prior results: the free-action theorem and the common-orbit inverse.
   - The prior audit proves freeness for a geometric component through physical points in a
     torsion translate of a saturated plane that it spans, including all-origin and boundary
     branches.
   - The report's curves meet exactly those conditions; (b) gives the spanning.
   - Non-free components carry no physical point and are discarded, which is the correct logical
     use.
2. A rational root point at a smooth point of the root image gives an `F_C`-point of the quotient.
   Singular points form a finite, separately treated list. Any lift field contains `δ`: on the
   physical chart `δ = V_i x_i/(R_i y_i)`.
3. BSS Theorem 1.3 (unramified cover, `P ∈ C(K̄)`) bounds
   `∂_{K(P̃)/K} = log N(D)/[K(P̃):Q] ≤ W_C`. The formula matches the report's.
4. `log rd(Q(ζ₆, d^{1/6})) ≥ ℓ/6`. I rederived this: for `p | d` the ramification index satisfies
   `e_p ≥ 6/gcd(6, v_p(d))`, and the different exponent is at least `e−1`, so the contribution is
   `(1−1/e_p) log p ≥ (v_p(d)/6) log p`, wild primes included.
   - Root discriminants increase in towers and `∂` is additive, so `ℓ ≤ 6(log rd(F_C) + W_C)`.
5. **Height in a fixed class.** The question was what is used there. Nothing is used: in the
   sector `ℓ ≥ εL` the class bound is already a height bound, `L ≤ ℓ/ε`.
   - Outside that sector the same argument gives only finitely many classes with bounded prime
     support. The only fixed-class result available is the prior Mordell–Lang cardinality bound,
     which gives no height.
   - The report says this correctly (§3 last paragraph, §5, §6).

The degree scales are consistent: `D_C = 8.64·10¹⁹ < 10²⁰` and
`60 W_C ≤ 4.32·10⁶⁵·max(H,H̃) + 3.46·10⁸⁶`, within the report's `6·10⁶⁵(max(H,H̃)+8·10²⁰+1)`.
The model heights `H, H̃` are unknown and could be very large; the report says this.

## 4. Claim 3: the negative statements. Correct.

- Viada's exponent `1 − N/(ms)` with `N=9, m=2` is `5/14` at `s=7`, `1/4` at `s=6`, `1/10` at
  `s=5` and `−1/8` at `s=4`. Absorption needs `N > ms`, i.e. `s ≤ 4`. Those indices have an empty
  open, because the frozen cross removes every physical point for `s ≤ 5`.
- In a quotient of dimension `q`, isolation needs `s' ≥ dim π(V)` and absorption at rank two needs
  `q > 2s'`. The floor table `(0,1,2,2,3,3,4,4,4,4)` gives `q ≤ 2 dim π(V)` for `2 ≤ q ≤ 8`, so
  both cannot hold.
- The table is prior and was recomputed in `classical/geometry` and in the prior-cubes review
  replay.
- The scope is right: the statement concerns the image of all of `V`, and rank drop or
  lower-dimensional strata are explicitly excluded from it.

## 5. Claim 4: rank three. Correct.

The steps are the same as in claim 1 with `r=3`: coefficient `13,608`, `γ₃ = 2^{1/3} < 2`,
isolation on `V^{oa,[6]}`, and `L < 2.429614·10³⁰`. The report correctly does not claim a curve
cutoff at rank three. Étaleness of the scalar quotient is not known there.

## 6. Findings

**(a) Clear defects.** None in the report's mathematics.

**(b) Fixable gaps and their repairs.**

- **G1. The Bézout chain needs one more sentence.**
  - On the chart where all ordinates avoid `±4, ∞`, the Cayley map to `(G_m∖{1})⁹` is finite
    étale, and each packet hyperplane cuts out a torus character equal to one.
  - So every intersection along the chain is smooth of pure dimension `9−k` there. Every
    component containing `V` meets the chart, and the fifth one is `V` itself.
  - The extra components `{P_j=O}` coming from the missing `z_j` factors are covered by
    nonnegativity.
- **G2. Make claim 1 independent of the prior comparisons.** Replace `h ≤ 2L+2` by the
  Cremona–Prickett–Siksek derivation:
  - On `y²=x³+16`: `b₆=64`, `Φ ≤ 129`, so `ĥ_O ≤ ½h(x) + (log 129)/6`.
  - `h(4R/δ²) ≤ ⅓ log max(64R³, |D|) ≤ 4L + 2 log 2`.
  - Replace torsion `h₂ ≤ 3` by Viada's Proposition 2.1 together with the coordinate change.
    The displayed constants survive unchanged.
- **G3. Wording.**
  - Report header: "isolated in its minimal torsion coset" should read "an isolated point of
    `V ∩` its minimal torsion coset". §2 already says this correctly.
  - The same correction applies to the README row.

**(c) Weak concerns.**

- The bound depends on Viada's published forms of Zhang's inequality (no additive term for `h₂`)
  and of Philippon's `C₀`. I checked these against Viada's paper, not against Philippon III or
  Zhang directly; the literature report also marks Philippon III as unverified.
  - They are internally consistent (the `σ_M` check in §2.1, step 4).
  - The displayed constant is sensitive to them: a `+σ_{dim} deg` offset in the convention would
    raise the rank-two number to about `4·10²⁵`. The order of magnitude would not change.
- The Chevalley–Weil step inherits the prior free-action theorem. That theorem is a written local
  analysis, audited only inside the earlier attack; I did not re-referee it.
- Its effectivity is only in principle: about `10^152.6` index pairs, models not computed, model
  heights unknown.

**(d) Optional remarks.**

- With the same method and `γ₂ = 2/√3`, `h ≤ 2.0014L` and `μ > ℓ/36 − 0.27`, rank two gives
  `L < 1.14·10²⁴` (script).
- `Σ det(U_I)² = det(UᵀU)`, so `deg B_P = r! 3^r det(UᵀU)` is a cleaner statement.
- I did not check the illustrative `10^743` and `10^461` in §1, which the report labels
  illustrative.
- I checked (5) and (6): (5) is correct, and (6) matches Viada's Theorem 1.3 as printed, with
  `A₃ ≈ 4.79·10⁷³`.

## 7. Verdicts

| Claim | Verdict | Depends on |
|---|---|---|
| 1. `L < 2.679·10²⁵` (rank 2, `ℓ ≥ L/10`, isolated) | **Correct** | published (VY, Viada/Philippon/Zhang, CPS after G2); nine-mark construction of `V` (prior, recomputed in `classical/geometry`) |
| 2a. Finite explicit curve family | **Correct** | as 1, plus no elliptic translates through physical points (`classical/geometry`, referee in progress; prior) |
| 2b. Span exactly two; Manin–Demjanenko inapplicable | **Correct** | as 2a; Viada Thm 1.3 hypotheses |
| 2c. Effective Chevalley–Weil cutoff for the large-class curves | **Sound, conditional, not evaluated** | prior free-action theorem and common-orbit inverse (prior; within scope); BSS Thm 1.3 |
| 3. No absorption at index 7 or in any proper quotient retaining rank two | **Correct** | rank-floor table (prior; recomputed) |
| 4. Rank three `L < 2.430·10³⁰` | **Correct** | as 1, with isolation on `V^{oa,[6]}` |

## 8. Statement safe for the README

> **Rank 2 and 3, large class (Refereed).** Let `Z` be the largest root of a primitive positive
> 3×3 semi-magic square of cubes, `d` its sixth-power-free Heron class, and `r` the rank of the
> group generated by its nine marks.
>
> Suppose `r = 2`, `log|d| ≥ (log Z)/10`, and the normalised nine-mark point is an isolated point
> of the intersection of `V` with its minimal torsion coset. This holds on the whole Habegger open
> `V^{oa,[7]}`. Then `log Z < 2.679·10²⁵`. For `r = 3`, with isolation holding on `V^{oa,[6]}`,
> `log Z < 2.430·10³⁰`.
>
> Every other `r = 2` square with `log|d| ≥ (log Z)/10` and `log Z ≥ 1440` has its marks on one
> of finitely many explicitly indexed curves. These are components of `V ∩ (B+ζ)` with `B` a
> saturated plane whose Plücker coordinates are below 4320 and `ζ` torsion. Each has abelian span
> exactly two, so explicit Manin–Demjanenko does not apply. Effective Chevalley–Weil
> (Bilu–Strambi–Surroca) gives a cutoff for them in principle; it has not been evaluated.
>
> Dependencies:
> - The bounds use published results (Voutier–Yabuta, Philippon and Zhang as stated by Viada,
>   Cremona–Prickett–Siksek) and the nine-mark construction of `V`, which is prior and recomputed
>   in `classical/geometry`.
> - The curve statements also use the absence of elliptic translates through physical points
>   (`classical/geometry`; prior).
> - The Chevalley–Weil step uses the earlier attack's free-scalar-action theorem (prior, refereed
>   only there).
> - No anomalous index enters the numerical bounds.
> - Viada's auxiliary translates cannot give these bounds at index 7, nor on the image of `V` in
>   any quotient retaining rank two.

For the `s0` column: "none in the bounds. Indices 7 and 6 only identify the ordinary locus as a
subset of the isolated points."

## 9. Reproduction

From the repository root (`Singular` 4.x; Python 3 standard library only):

```sh
nice -n 19 python3 -B reviews/rank2-effective/arithmetic.py      # exact constants; expected output in arithmetic.out
nice -n 19 Singular -q reviews/rank2-effective/degree_test.sing  # degree formula point counts; output in degree_test.out
```

Primary sources consulted:
- Voutier–Yabuta, arXiv 1305.6560v4, §2 and Thm 1.2.
- Viada, arXiv 1609.04615, Prop. 2.1, Thms 2.2–2.3, Prop. 5.1, Thm 1.3.
- Bilu–Strambi–Surroca, arXiv 0908.1233, Thm 1.3.
- Cremona–Prickett–Siksek, *Height difference bounds for elliptic curves over number fields*,
  Thm 1 and §3.
