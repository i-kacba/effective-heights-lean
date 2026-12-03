# Referee report on `classical/gram-cone/`

## Verdict

**No clear defect found.** Every mathematical claim I was asked to check holds as the author scopes it.
The reruns and my own exact and PARI checks agree with every number in the report. The repairs below are
bookkeeping: one new hypothesis must be named, one prior input labelled, and two scope sentences made
explicit. The leading-order model admits the two rank-two row-constant witnesses in exact arithmetic,
so the model has no infeasibility certificate. The row-constant classification is complete inside the
model. Both physical exclusions are correct for the stated good-prime allocations. The 600,000 cap is
correct as a conditional theorem. Its sector condition can be checked for any given square, but nobody
knows whether any square satisfies it. The 229-generator cone, its all-ones ray and the open rank-three
family are correct. The row-difference argument is correct and not effective. The 399 numerical controls
reproduce by an independent route. They are, however, only 74 distinct primitive configurations; the rest
are rescaled copies.

This report reviews `REPORT.md`, `row-constant.md`, `rank-two-gap.md`, `patterns.md`, `certificates.py`
and `controls.gp` in `classical/gram-cone/`. It also uses the common specification
[`classical/gram-spec/SPEC.md`](../../classical/gram-spec/SPEC.md) and the referee reports
[`reviews/sameaxis/`](../sameaxis/REVIEW.md) and [`reviews/gramrank2/`](../gramrank2/REVIEW.md). The
second of these was written by the same model family as the author, so I did not rely on its
confirmations and rechecked everything it confirms. Inputs from the same owner's earlier attacks are
labelled **Prior** and are not re-proved here.

## How the claims were checked

- I reran `certificates.py`. It gives 9 identity escapes for witness 1, none for the rank-three witness,
  18 for witness 2, 229 generators, and the four 31-adic seeds.
- [`witness_check.py`](witness_check.py) is my own exact verifier, written from the model's definition.
  It imports no code of the author or of the earlier referee. It checks the Gram equations exactly. It
  enumerates every word λS + μS′ + βP_c in the module of each active atom, with λ, μ, β running over a
  box of ℤ[ω], so it covers every word with positive demand inside that box. For each word it adds up the
  demand of all atoms. The never-zero test is closed under multiplication by units, which is what the
  unrestricted model requires. Output: [`witness_check.out`](witness_check.out).
- [`local_checks.gp`](local_checks.gp) covers the rest: the preferred-sum abscissa formula, the local
  depth lemma of `rank-two-gap.md` §2 on all 798 archived packet lines and on random positive lines,
  the rational torsion of Mordell curves, an independent differential computation for the horizontal-
  difference map, the phase matrix over 𝔽₃, and every constant of the all-place estimate. Output:
  [`local_checks.out`](local_checks.out).
- [`controls_check.gp`](controls_check.gp) reruns all 399 archived controls by an independent route.
  Output: [`controls_check.out`](controls_check.out).
- I checked every written proof by hand. Where my argument differs from the author's it is given below.

## 1. Claim 1. The leading-order model admits rank two

**Witness 1.** The three rows are e, e, e+f with e, f orthonormal. Each pole in rows 1–2 has mass 1 on
phase (0,0). Each pole in row 3 has mass 2/3 on each of (0,0), (0,1), (1,0), unoriented. The Gram
equations hold exactly. The diagonal is 1, 1, 2. All 18 transversal pairings are 1. In row 3 one gets
4/3 − (2/3)/2 = 1.

- `certificates.py` reproduces 10,026 ordinary floors and 9 individual escapes among the 10,035 solver
  words.
- My verifier ran with λ, μ, β ∈ {a + bω : |a|, |b| ≤ 3}. It covers 2,440,368 distinct words with
  positive demand and finds no violated floor. Exactly 528 of them have zero model height, all on four
  cells. Each escapes legitimately: no hard demand, and no unit multiple has a never-zero component.

**The unrestricted per-word claim, checked by hand.**

- A word with positive demand at two different centres is supported on their common transversal. Two
  centres on one axis have no common nonzero module word.
- One-cell floors are attained exactly at unit coefficients.
- Two-cell supports are a single opposite pair:
  - pair in rows 1 and 2: height 4N(a) against floor 4 (phase 1), or N(a) against floor 1 (nonreal phase);
  - pair through row 3: height 5N(a) against floor 3.
- On a transversal with coefficients a, b, d in row order, the height is N(a+b+d) + N(d). The floor is
  [b=d] + [a=d] + (4/3)[a=b] + (1/3)[b/a ∈ {ω, ω²}]. The author's case split is right:
  - a = b = d gives height 10N(a);
  - one equality with d together with a nonreal ratio gives height 4N(a);
  - a = b ≠ d with height 1 would need d = −2a to be a unit.
- Four- and five-cell words: the cases agree with `REPORT.md` §2.
- The zero-height words are exactly the multiples of S − S′ at phase (0,0), and the multiples of
  (1+ω)(A+B) − 2(C+ωD) and its partner at the mixed phases. No unit multiple of either has a never-zero
  component.

**Conclusion.** No infeasibility certificate exists for the finite model or for the unrestricted
per-word model. This is a logical consequence of an exact feasible point.

**Rank three.** With orthonormal rows and mass 1/6 on each ordered pair of different phases, the Gram
equations are exact and no escape is needed. My verifier passes this witness, and also the open family
at the sample row Gram B with ‖B − I‖ ≤ 1/20. Each run uses box 2 and covers 808,128 words, with no escape
and no violated floor. The written bounds are correct:

| Quantity | Bound |
|---|---|
| Largest oriented mass | (h_i − 4B_jk)/6 ≤ 0.209 |
| Two-cell floors | ≤ 1.15 < 1.9 |
| Three-cell floors | ≤ 1.15 < 2.85 |
| Four- and five-cell floors | ≤ 0.63 < 0.95 |

## 2. Claim 2. `row-constant.md`: classification and arithmetic exclusion

### Completeness of the classification inside the model

The proof is complete. I checked each case.

1. **Non-singleton atoms are excluded.**
   - *Two independent deep-sum images.* If two deep sums of an active atom have ℂ-independent images s,
     s′ in rank two, then Rs + Rs′ is a full lattice in ℂ² ≅ ℝ⁴. By compactness of the torus, some
     nonzero multiple mP_c of a pole comes arbitrarily close to it. The word λS + μS′ − mP_c then has
     exactly one nonzero pole coordinate. It lies in M+B∖M, so its hard demand is at least half the atom
     mass on one conjugate branch, while its height can be made arbitrarily small (or zero, in which case
     the hard rule forbids the escape). This uses words with unbounded coefficients, so it is a statement
     about the unrestricted model only. The author says so.
   - *Common atom.* A same-row difference has height 0 and is never-zero.
   - *Transversal atom.* Its three deep sums pair the three row pairs. The coefficient determinant is
     ζ₂ + ζ₁ζ₃, a unit times 1+ζ, which is nonzero for every cube root of unity ζ. So the deep sums span
     the complexified row span.
   - *Corner atom.* Every row contains a pole, so every row vector is nonzero. Some column arm y is
     independent of the row value w. The two sums through it have unit-normalized images w + ζy and
     w + ηy. Different phases make them independent. Equal phases make their difference the same-row
     difference r − s.
2. **Singleton equations.** At a pole whose other two rows are independent, only phase (0,0) survives:
   - different phases give independent images;
   - equal nonreal phases leave a same-row difference as one rational component.

   This forces ⟨w_j, w_k⟩ = |w_i|². Three pairwise independent rows would give a strict product of three
   Cauchy–Schwarz inequalities, a contradiction. Up to permutation, one of two cases remains.
3. **Case A: all rows nonzero.** Write w₂ = t w₁ with w₃ independent. Then t³ = 1, so t = 1. At the
   top pole:
   - equal nonreal phases are excluded;
   - opposite nonreal phases are excluded by the word A − D + ω(B − C), whose components are differences
     on common columns;
   - the marginals force m₀₁ = m₁₀ = 2(h₃ − 1)/3.

   The word A + ωB has height 1 and demand h₃ − 1. The word P_a + P_b − 2P_c at a row-1 pole has height
   |u|² and hard demand 1. Together these force |u| = 1, and the masses are exactly those of witness 1.
4. **Case B: one row zero.** Its poles carry no mass, so w₂ ⊥ w₃. Adding the three twisted floors at
   rows 2 and 3 gives |w₂| = |w₃|. The deep word A − (ζ/η)C + ζ(B − D) excludes the phase classes with
   exactly one nonreal phase and the equal nonreal phases. The marginals then force masses 1/3 on (0,0)
   and 2/3 on (1,2), which is witness 2.

Witness 2 passes my verifier with box 3. It covers 2,115,072 words; 720 of them are zero-height four-cell
escapes, consistent with the author's 18 solver-list escapes. Its written sufficiency argument is correct.

**Scope.** The classification uses the model's never-zero rules. Physically, a never-zero rule for an
axis difference means that difference is not torsion, which is not a known physical fact. The author
states that the classification is a model statement and that the physical exclusions keep torsion.
That is the right reading. See §6 (c) for what this leaves open.

### Exclusion of witness 1: each step

**(i) Floor for a nonidentity combination with Eisenstein coefficients.**

*Statement used.* Let W ∈ E_D(ℚ(ω)) with W ≠ O. Suppose that at every prime p in a set 𝒫 there is one
place v above p at which W lies in the formal filtration of depth at least 3x_p. Then
ĥ(W) ≥ (3/2) Σ_{p∈𝒫} x_p log p − c₀.

*Constant.* The author takes c₀ = 1. The bounds of SPEC §1, as refereed in the same-axis report §2,
give a sharper value:
- the place above 2 is inert with weight 1, and Ξ₂ ≥ 0 there;
- the place above 3 is ramified with weight 1, and Ξ₃ ≥ −(3/2)(log 3)/6 = −(log 3)/4;
- the complex place has weight 1, and Ξ_ℂ ≥ −log(10/3)/3;
- Ξ_v = 0 at every finite place above p ≥ 5, including p | d.

So c₀ = (log 3)/4 + log(10/3)/3 = 0.67598 suffices. The author's 1 is safe, and so is their bound
−(log 3)/3 at 3.

*Why the depth hypothesis holds.* All local depths are nonnegative. The weight of a split place is 1/2.
Filtration subgroups of positive depth on the integral model Y² = X³ + 1 are stable under addition and
under the action of [ω]. So W = (1+ω)S − 2S′ inherits depth 3x from the two deep sums. At primes of
the conjugate type, the conjugate place is used.

*Does it hold for ℤ[ω] coefficients?* Yes, for any nonidentity point, torsion included.

*Is it a SPEC hypothesis?* **No, it is new.** The SPEC field `formalFloor` covers integer words and the
common formal depth K_fg, with constant 0.354, or (log 2)/3 when D < 0. The new floor follows from SPEC
§1, but it should be added as its own named hypothesis.

**(ii) The limiting argument.** The mixed mass grows linearly in the height. So eventually
W = (A + B − 2C) + ω(A + B − 2D) = O. If X + ωY = O with X, Y ∈ E(ℚ), complex conjugation gives
[ω − ω²]Y = O. Hence Y ∈ E[1−ω](ℚ) and X = −Y, so both are torsion. (Sharper: they are O or the points
with x = 0, and those are rational only when 16d is a square.) Modulo torsion one gets A + B ≡ 2C ≡ 2D.
The partner phase gives C + D ≡ 2A ≡ 2B. So A ≡ B ≡ C ≡ D. The opposite-pair edges form K₃,₃ minus a
perfect matching, which is connected. Hence all six marks of two rows lie in one coset of E(ℚ)_tors.

**(iii) Torsion bound.** Over ℚ the torsion of y² = x³ + k is one of the following:

| Torsion | When (up to sixth powers) | For k = 16d |
|---|---|---|
| ℤ/6 | k = 1 | d = 4; this curve has rank 0 |
| ℤ/3 | k a square, or k = −432 | d a square, or d = −27; the curve with k = −432 has rank 0 |
| ℤ/2 | k a cube | d = 4m³ |
| trivial | otherwise | otherwise |

An unbounded sequence of heights forces positive rank, so at most 3 torsion points. The table is the
standard classification. [`local_checks.gp`](local_checks.gp) §3 confirms over |d| ≤ 3000 that more
than 3 torsion points occur only when 16d is a sixth power (d = 4, 256, 2916), all of rank 0. The
author's appeal to positive rank does not need the prior rank-two theorem: unbounded heights already
imply it.

**(iv) Distinct ordinates.** Same-row ordinates differ by 8T(B − A) with T > 0. This identity is
refereed in [`reviews/sameaxis/`](../sameaxis/REVIEW.md) §1, and it holds for columns by transposition.
In an additive grid the order of the values is the same in every row and in every column. So the 2×3
block contains a value-monotone chain of four cells, for example row 2 followed by one column step.
Its ordinates are strictly decreasing, so it holds four distinct points. Four distinct points in a coset
of order at most 3 is the contradiction. Correct.

**(v) The disjunctive constraint.** At least one of the six words is nonidentity, so the sum of their
heights is at least (3/2)·min mass − 1. Correct.

### Exclusion of witness 2

At phase (1,2) the deep word is (A + C) + ω(C + B − D). Its vanishing forces A + C to be torsion, by the
same conjugation argument. The three positive poles in one row give P₀ + P₁ ≡ P₀ + P₂ ≡ P₁ + P₂ ≡ 0. So
the three zero-row marks are torsion. The author cites the prior nontorsion theorem here. An elementary
argument suffices: on a curve of positive rank every rational torsion point has x = 0 or y = 0, while a
mark has x = 4u ≠ 0 and y = 4(a³ − b³ − c³) ≠ 0 by Euler's case of Fermat's theorem. Correct.

## 3. Claim 3. `rank-two-gap.md`: the all-place estimate

I checked every step. **No defect found.**

**§1, a singular packet bounds the common depth.**
- Each packet excess generator E_cc + αF_ab has eigenvalues 1, α, −α, with α ∈ {1, −1/2}. So
  λ_min ≥ K_T − Σ X_{T,i}.
- The safe errors give a spectral norm at most 0.5216 + 2·2.252 = 5.0256, by row sums.
- In rank two every packet is singular, so K_T ≤ Σ X_{T,i} + 5.0256 ≤ S + δ + 5.0256. At infinity the
  middle excess is at most δ = log(2+√8)/6 = 0.26242 (Prior, refereed).
- Hence h ≤ K + S + 0.36621 < 2S + 5.66 < 2S + 6.

**§2, depth of a preferred sum.** For S = P_a + [ζ]P_b, the identity x(S) = 4N_ζ/c² holds with
N_ζ = (b² + ζab + ζ²a²)² − c³(b + ζa). I checked it for all three ζ on 300 random lines, together with
the curve equation (local_checks §1). For p ≥ 5 with b ≡ ζa, N_ζ ≡ 3ζ²a² is a unit. At 2, N₁ is odd. At
3, v₃(N₁) = 2. This gives e(S) = d + γ at p ≥ 5 and at 2, and e(S) = d + γ − 1 at 3, and the pole
excess is at most γ/2. On positive lines (a² + ab + b²)² − c³(a+b) ≥ a⁴ gives e_∞(S) − e_∞(P_c) ≥ log(a/c).

Exact checks (local_checks §2):

| Check | Cases | Failures |
|---|---:|---:|
| Finite places: all 798 archived lines and 2,000 random positive lines, every prime with a nonconstant profile | 2,481 | 0 |
| Real place, random positive lines with a unique positive pole | 2,875 | 0 |

The finite check also confirms that the low pair consists of units and that N_ζ is a unit at p ≥ 5.

**§2, crossings.** Each admissible superlevel set meets at least two transversals exactly once:

| Superlevel set | Crossing transversals |
|---|---:|
| Singleton | 2 |
| Axis pair | 4 |
| Full axis | 6 |
| Transversal | 3 |
| Corner plus block | 4 |

A real gap larger than δ cannot leave two high marks on one transversal.

**§3, the determinant and finite places.**
- Covolume: A ≥ (√3/2)·0.074 = 0.0641, from Hermite's constant in dimension 2 and the Prior uniform
  floor.
- The basis lifts are ℤ[ω]-free modulo torsion, by the conjugation argument of §2(ii).
- For rational vectors the Hermitian Gram matrix equals the real Gram matrix.
- Hadamard gives |d₀|²A² ≤ ĥ(S₁)ĥ(S₂) ≤ 16h², so N(d₀) ≤ 3906.25h² ≤ 4000h².
- t₀ = 27720 kills E(ℚ)_tors and its images under the CM action. (6 would do for Mordell curves.)
- Cramer's rule and multiplication by d̄₀ give [t₀N(d₀)]Q ∈ RS₁ + RS₂.
- The formal logarithm is isometric on depth > 1/(p−1). Positive rational depths are at least 1/6, which
  exceeds 1/(p−1) for p ≥ 11. This gives 2Δ_p ≤ v_p(n) + 1_{p=3}, or Δ_p ≤ 1/(p−1) at p = 2, 3, 5, 7.
- There are C(54, 2) = 1431 pairs of sums, so the number of terms log n_π is bounded independently of
  the primes involved.

**§4, the real place.**
- With A > 0.064: |n| ≤ 27720·62.5h and |a|, |b| ≤ 27720·31.25h, both below L = 1 + 2·10⁶h.
- For e ≥ 2: X = e^{2e}, (1/2)e^{−e} ≤ |u| ≤ 2e^{−e}, and Ω ≥ ∫₂^∞ dX/(√2 X^{3/2}) = 1.
- E(ℝ) is connected, so the logarithm relation lifts with period multiple 0 once 6Le^{−d_Q} < 1. Then
  e^{2Δ} ≤ 8L.

**Constants** (local_checks §6 and a float replay):

| Quantity | Value |
|---|---|
| F(600000) | 517249.42 |
| h = F(h) at | ≈ 513,691 (so 600,000 is a safe round-up) |
| F′(h) for h ≥ 6·10⁵ | ≤ 22912/h < 0.039 |
| F(h) < h | on a grid up to 10⁹ |
| log H_T | < 1,800,002 |
| 2 log Z | < 14,400,018 |

**The 2 log Z step uses a Prior input:** Z³ < 12(H₁H₂)⁶ for two parallel packets. It is stated in the
earlier cube manuscript and kernel-checked there; it has not been re-checked here.

**The sector.**
- *Definition.* A place v with nonconstant depths is *exceptional* if, at its largest gap, no two
  crossing transversals have preferred sums that are ℤ[ω]-independent modulo torsion. B is the total
  spread of depths over exceptional places. The definition does not depend on which embedding is chosen
  at a split prime.
- *Describability.* For a given square the condition is decidable, given its Mordell–Weil lattice and
  the factorisation needed to find the depths. A clean sufficient condition for B = 0: the ℤ[ω]-module
  of relations among the nine marks (rank 7 in R⁹) meets none of the rank-2 subspaces
  R(e_a + ζe_b) + R(e_a′ + ζ′e_b′) spanned by two preferred sums from different transversals.
- *Is the sector non-empty?* **Unknown.** No square of nine distinct positive cubes is known, and the
  condition is arithmetic, not a Zariski-open condition on the grid variety.
- *What the theorem buys.* Rank-two squares already form a finite set (Prior, qualitative). On the part
  with B < (h − F(h))/2 the theorem makes this finiteness explicit.

**Rank-two squares NOT covered.** Exactly the positive rank-two squares with h ≥ 600,000 and
B ≥ (h − F(h))/2 > 41,375 (asymptotically B ≥ h/2 − O(log h)). In such a square most of the spread of
depths lies at places, finite or real, where every pair of preferred sums at the largest gap satisfies
an exact ℤ[ω]-proportionality modulo torsion. Both model witnesses point into this branch. Their
preferred sums at every pole have proportional limiting images. By the theorem, a physical sequence
approaching either witness must carry most of its mass on places with exactly dependent preferred sums,
and the arguments of §2 indeed force exact relations there. So the theorem and the witnesses fit
together, and the theorem does not by itself exclude the witnesses.

## 4. Claim 4. `patterns.md`

- **The count of 229 is correct:** 1 + 9·4 + 6·8 + 9·12 + 36. The 50 admissible subsets are confirmed by
  the replay and by direct inspection. On the 4-cycle, exactly the patterns with a unique inequality are
  infeasible. 14 balanced phase tuples per corner leave 45 + 84 + 126 + 1 = 256 atoms.
- **Reverse inclusion.** At p = 31 with M_ij = 1 + p(3i + j), every root is a unit, D ≡ −3, and every
  axis bonus equals 1. The phase action I + N, with N = J⊗I + I⊗J over 𝔽₃, is invertible and N³ = 0
  (local_checks §5). So averaging isolates ±F on each axis edge with nonnegative weights. The four seeds
  have the stated depth patterns. This is a local realisability statement, as the author says.
- **The error bound ‖E‖ < 18.80 is correct.** It evaluates to 18.7922.
- **All-ones matrix.** The nine equal-phase singleton generators together with +F on all 18 axis edges
  sum to J₉ exactly, because each transversal pair is opposite exactly one centre. J₉ is positive
  semidefinite of rank 1. So the best lower constant for λ_{r+1}/tr on the PSD part of the cone is 0 for
  r = 1, …, 5 (indeed up to 8). This is trivially correct.
- **Rank-three family.** Correct; see §1.
- **Horizontal differences.**
  - My independent computation (local_checks §4) differentiates D symbolically at P = (1,1,1),
    Q = (0,0,0) and confirms d log X_ij = (R_i + C_j)/3. With D = −3 at that point and arm phases
    constant on row 0 and nonconstant on rows 1 and 2, the 6×4 differential has rank 4.
  - Rank 4 at one point of each component gives generic finiteness, since the rank at a generic point is
    at least the rank at any point.
  - The height comparison on an open set where the map is finite is standard.
  - So the conclusion stands: off an unspecified proper Zariski-closed set, normalized limits with
    constant rows cannot occur, at any rank and with any local allocation. The argument is not effective,
    and the exceptional set is not determined.

## 5. Claim 5. Numerical controls

`controls.gp` reproduces 0.0731136, 0.0807409 and 0.1038874 for the three standalone records. My
independent replay over all 399 archived records uses different methods:
- heights on the unminimized model;
- pairings by polarisation of single heights;
- eigenvalues from the characteristic polynomial.

It gives λ_min/tr ∈ [0.0731136137, 0.1661837239], with the maximum at record 91. This lies inside the
stated interval [0.07311, 0.16619], and the outward rounding is right.

**Sample size.** The archive is heavily duplicated. Many records are integer rescalings of the same
primitive pair of packet lines, and a rescaling gives the same marks up to a sixth-power twist, hence
the same Gram matrix. For example records 1, 13 and 386 are one grid. The 399 records contain only **74
distinct primitive line pairs** and give **72 distinct values** of the ratio. The interval is right, but
"399 records" overstates the evidence about five-fold. These are numerical controls on eight-cube grids
of full rank, not evidence about deficient rank, which is how the author labels them.

## 6. Findings by class

**(a) Clear defects.** None found.

**(b) Fixable gaps, with repairs.**
1. *The new Eisenstein split-place floor is not among the SPEC hypotheses.* `REPORT.md` §2 and
   `row-constant.md` use a floor of the form "W ≠ O deep at a chosen split place ⇒
   ĥ(W) ≥ (3/2)Σx log p − c₀". Repair: add it to SPEC and `GramHypotheses` as a named field with
   c₀ = 0.676 (or the author's 1). Cite as its source SPEC §1 together with the same-axis referee's
   bounds at 2, 3 and ∞, and the local filtration lemma.
2. *The 2 log Z conversion depends on an unlabelled Prior input.* `rank-two-gap.md` should label
   Z³ < 12(H₁H₂)⁶ as **Prior** (kernel-checked in the earlier attack) wherever 14,400,018 is quoted,
   including the README.
3. *Physical scope of the exclusions should be stated in one sentence.* The exclusions concern
   good-prime singleton masses. A physical sequence that approaches the same normalized Gram matrix with
   mass at 2, 3 or ∞, or in mixed-depth atoms, is not excluded. Repair: one sentence in `REPORT.md` §2.
   The author already says the equivalent for witness 2.

**(c) Weak concerns.**
- *Limited physical reach of the classification.* The horizontal-difference argument already excludes
  every limit with constant rows off a proper Zariski-closed set, whatever the local allocation. So the
  classification adds information only on that closed set. There, its relevance depends on a reduction of
  physical local data to pure good-prime atoms, which nobody has proved. The model also uses never-zero
  rules for axis differences, which are not physical facts. The sharpening in §2(ii) shows that
  zero-height Eisenstein words force their rational components to be O exactly unless 16d is a square.
- *The 600,000 cap is unconditional only on a sector of unknown occupancy.* It is far above the search
  range 2 log(10⁶) ≈ 27.6, as the author states.
- *Duplicated controls.* The 399 archived controls are 74 distinct primitive configurations (§5). Any
  document that cites "399 archived records" as a sample size should say 74. Programme B's h/μ range uses
  the same archive; I did not check it.

**(d) Optional remarks.**
- c₀ = 0.676 instead of 1, and t₀ = 6 instead of 27720. Neither changes any rounded figure materially.
- The h = F(h) threshold is about 513,691.
- The second exclusion can use the elementary nontorsion argument of §2 instead of the prior theorem.

## 7. Verdict per claim

| Claim | Verdict |
|---|---|
| 1. Rank-two feasibility of the leading-order model, no certificate | **Correct.** Exact, replayed independently; the unrestricted per-word version also checked by hand. |
| 2. Row-constant classification and the two physical exclusions | **Correct**, as a model classification plus exclusions of the specified good-prime allocations. Repairs (b)1 and (b)3. |
| 3. Conditional all-place bound h < 600,000, 2 log Z < 14,400,018 | **Correct** as a conditional theorem. Repair (b)2. The sector's occupancy is unknown. |
| 4. 229 generators, J₉ in the cone, rank-three family, horizontal differences | **Correct.** The last is ineffective, with an undetermined exceptional set. |
| 5. Numerical controls | **Reproduced** on all 399 records by an independent route. The records are 74 distinct primitive configurations. |

## 8. Safe statements and their inputs

1. **Exact finite verification, independently replayed.** The 499-atom leading-order model admits the
   rank-two singleton witnesses (e, e, e+f) and (0, e, f). The first uses 9 individual identity escapes
   among the 10,035 solver words and the second uses 18. Both also satisfy the unrestricted per-word
   floors with individual escapes. Hence no infeasibility certificate exists for either version. The
   rank-three witness (e₁, e₂, e₃), and its open family with ‖B − I‖ ≤ 1/20, satisfy all per-word floors
   with no escape.
   *Inputs:* the model definition only.
2. **Written proof, refereed here.** Inside that unrestricted model, the solutions with constant rows of
   rank two are exactly these two allocations, up to scale, isometry and permutation of rows. Constant
   columns follow by transposition.
   *Inputs:* the model definition only.
3. **Written proof, refereed here.** No sequence of positive rational squares of nine distinct cubes with
   unbounded heights has good-prime singleton masses converging to either allocation.
   *Inputs:*
   - the Eisenstein split-place floor with c₀ = 0.676 (from SPEC §1 and the refereed exceptional-place
     bounds; new as a named hypothesis);
   - the refereed same-axis ordinate identity;
   - the classification of rational torsion on y² = x³ + k (standard);
   - for the second allocation, nontorsion of the marks (elementary, see §2).
4. **Written proof, refereed here; conditional sector.** For a positive rational grid of distinct cubes
   whose nine marks span rank two: h ≤ 2B + F(h). In particular B = 0 implies h < 600,000, and then
   log H_T < 1,800,002 for every primitive transversal.
   *Inputs:*
   - Prior, refereed there: the diagonal interval [−0.5216, 0.36621], the transversal interval
     [−4.504, 2.825], the real defect δ, the uniform floor 0.074, and the naive-height interval;
   - standard: the formal logarithm, the real elliptic logarithm, Hadamard's inequality, and Hermite's
     constant in dimension 2.

   Adding the Prior two-line reconstruction Z³ < 12(H₁H₂)⁶ gives 2 log Z < 14,400,018.
5. **Written proof plus exact local realisations, refereed here.** The local Gram cone at good places is
   generated by the 229 listed matrices, with the 18 axis directions as a lineality space. It contains J₉,
   so no positive lower constant for λ_{r+1}/tr exists on its PSD part for r ≤ 5. Every positive rational
   grid has Gram matrix M + E with M in the cone and ‖E‖ < 18.80.
   *Inputs:* the refereed transversal, same-axis and diagonal bounds, and the Prior real defect.
6. **Written proof, refereed here; ineffective.** The horizontal-difference map of the normalized grid
   cover is generically finite. Off a proper Zariski-closed subset, normalized limits with constant rows
   do not occur.
7. **Numerical.** On the 399 archived eight-cube records (74 distinct primitive configurations),
   λ_min/tr of the five-mark Gram matrix lies in [0.07311, 0.16619].

## Reproduction

From the repository root, with a PARI/GP binary as `gp`:

~~~sh
nice -n 19 python3 -B classical/gram-cone/certificates.py
nice -n 19 python3 -B reviews/gram-cone/witness_check.py
nice -n 19 gp -fq reviews/gram-cone/local_checks.gp < /dev/null
nice -n 19 gp -fq reviews/gram-cone/controls_check.gp < /dev/null
~~~

`controls_input.gp` holds the 399 archived records (class D and the two packet lines) from the same
owner's earlier attack on cubes.
