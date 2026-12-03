# Referee report: explicit Habegger, Part 5 (rank-two height bounds including the points on curves)

**Reviewed.** [`classical/explicit-habegger/PART5.md`](../../classical/explicit-habegger/PART5.md) at commit `c4f83b5`, with `rank2_bounds.py`, `torus_fibres.py` and `fibre_points.py`. These files are unchanged at the current main.

The referee is an agent of this attack, independent of the author. I was asked to referee adversarially, because PART5 claims the strongest rank-two statement so far. My scripts are prefixed `part5_` in this folder. The author's scripts, replayed unchanged, have their outputs in [`author_replay/`](author_replay/).

## Verdict

**No significant issues found. Claims (a), (b) and (c) are correct as written proofs, and (d) is confirmed. Some short steps need one-sentence repairs; none changes a statement or a number.**

- **(a) If ℓ ≥ L/10 then L < 2·10²⁴, including points on matching curves: correct, and unconditional within this attack.**
  - Every input is published or refereed here; the list is in §4.
  - The earlier attack's free-action theorem is **not** used. §2 of PART5 re-derives the local geometry it needs, and reaches a stronger conclusion: the curve avoids every scalar-fixed tuple. I checked that proof step by step (§2 below).
  - My recomputation with sharper constants gives L < 3.5·10²³; the author's chain gives 1.14·10²⁴.
  - The README may replace the conditional 10⁹⁵ row by (a).
- **(b) In Programme B's sector, L < 3·10¹⁹: correct.** It uses the refereed Voutier–Yabuta and common-depth floors of Programme B, but not the Prior floor 0.074. I recompute 7.0·10¹⁸; the author's chain gives 2.3·10¹⁹.
- **(c) Under h/μ < 97 alone: correct, and honestly stated.** On curves ℓ < 5.1·10¹⁹ and F < 6·10¹²; L itself is not bounded there. I recompute ℓ < 1.3·10¹⁹ and F < 1.6·10¹².
- **(d) The twelve open Δ = 4 fibres: confirmed.**
  - Both author algorithms replay to "empty" for all twelve, in seconds, under the 2 GB limit.
  - My own elimination, in point coordinates with exact chord equations, is empty mod 1,000,003 for rows 112 and 229. My characteristic-zero run of it did not finish in 45 minutes. So the proof over Q̄ rests on the author's exact computation, and mine is independent evidence.
  - The scope is identity targets, as PART5 says.
- **Question 1 (stabiliser).**
  - "Every matching curve through a physical point has trivial scalar stabiliser" is neither proved nor imported at rank two, and it is not needed.
  - The rank-three argument gives no contradiction at rank two, and PART5 says so.
  - The trivial-stabiliser field argument of §1 is a correct side route, and the headline does not use it.
  - The sixth-root statement is correct and correctly used.

| Claim | Verdict | Level after this review | Conditions |
|---|---|---|---|
| (a) ℓ ≥ L/10 ⇒ L < 2·10²⁴, isolated points and curves | Correct; recomputed (3.5·10²³) | Refereed | marked rank exactly 2; ℓ ≥ L/10 |
| (b) S, ρ ≤ T ⇒ L < 3·10¹⁹ | Correct; recomputed (7.0·10¹⁸) | Refereed | rank 2; Programme B sector; no ratio condition, no floor 0.074 |
| (c) h/μ < 97: isolated L < 8.24·10¹⁷; curves ℓ < 5.1·10¹⁹, F < 6·10¹² | Correct; recomputed | Refereed | rank 2; h/μ < 97, whose constant 97 needs the Prior floor 0.074; L on curves open |
| §1 trivial stabiliser ⇒ ℓ ≤ 6 log rd(F_C); large class L < 10⁷⁶, sector twist cap | Correct as a conditional side route | Refereed (conditional on trivial stabiliser) | the hypothesis is unverified at rank two and not needed |
| §2 a physical matching curve avoids E[2]⁹ ∪ {O, ±T₃}⁹ | Correct; every step re-derived; four terse steps (b1–b4) | Refereed | C ⊂ minimal torsion coset, through a physical rank-two point |
| §3 separation inequality (2), F ≤ B_C, ℓ ≤ 30·N_X·B_C + 5 log 6 | Correct | Refereed | X ∉ C for all fixed tuples (§2) |
| (d) twelve identity-target fibres empty over Q̄; 283 of 283 settled at identity targets | Replayed (both algorithms); own check mod p (rows 112, 229) | Refereed; computer-assisted (the exact proof is the author's) | identity targets only |

## 1. What the stabiliser and the field of definition give (question 1)

**Trivial stabiliser at rank two: not proved, not imported, not used.**
- The refereed argument is claim (c) of the rank-three review ([`reviews/rank3-effective/REVIEW.md`](../rank3-effective/REVIEW.md#3-claim-c-trivial-stabiliser-and-span-two)). If [η]C = C with η ≠ 1, then the isogeny η − 1 forces the offset a of the minimal translate A_C + a to be torsion modulo A_C. For a span-two curve through a rank-three point, that is a contradiction.
- At rank two the minimal torsion coset is A + τ with τ torsion already, so the same argument proves nothing. PART5 says exactly this ("At rank two the same torsion conclusion is already true").
- It also cites the identity-target Latin curve: it is μ₆-invariant and has span two, though no physical point. So no trivial-stabiliser statement is asserted at rank two. The exceptional review ([`REVIEW-PART3.md`](../exceptional/REVIEW-PART3.md)) does not supply one either.

**The field argument (§1) is correct where it is used.**
- Take F_C ⊇ Q(E[6], μ₆) defining C. For σ fixing F_C, σ(P) = [η_σ]P with one η_σ for all nine marks, by the twist normalisation. Since σ(P) ∈ σ(C) = C, either η_σ = 1, or P lies in C ∩ [η_σ⁻¹]C.
- If the stabiliser is trivial, that intersection is finite. Its points have h₂ < 2D_*H_* + 20000D_*² < 10²⁸ at large class.
- Otherwise P ∈ C(F_C). At a physical mark x/y = (x_raw/y_raw)·d^{1/6} with x_raw·y_raw ≠ 0, so d^{1/6} ∈ F_C, and the splitting field of X⁶ − d lies in F_C.
- Then ℓ ≤ 6 log rd(F_C). The reason: e_p ≥ 6/gcd(6, v_p(d)), and the different exponent is at least e_p − 1, so the contribution is at least (v_p(d)/6) log p, at 2 and 3 as well. Root discriminants do not decrease in extensions. This is the inequality refereed in the rank-two review §1.3; I re-derived the digit table v = 1, …, 5.
- **Use.** Only in the trivial-stabiliser subcase: L < 10⁷⁶ at large class, and in the ratio sector a twist-class cap. I recomputed these side numbers in [`part5_constants.py`](part5_constants.py):
  - [F_C:Q] ≤ 288·d_A² < 6.1·10¹⁵;
  - h₂(Q₀) < 6.2·10¹²;
  - h(α) < 4·10¹⁴;
  - log rd(F_C) < 2.9·10⁴⁶ < 10⁴⁸.
- PART5 itself says that a field bound alone does not bound L without ℓ ≥ L/10. The headline goes through §§2–3 instead.

## 2. A physical matching curve avoids the fixed tuples (question 2)

I read §2 as a self-contained proof and re-derived every step. The local expansions and finite lemmas are checked in [`part5_series.py`](part5_series.py), with [output](part5_series.out).

**Setting.** C is irreducible, lies in A + τ, and passes through a physical rank-two point P. A branch of C passes through a fixed tuple X.
- The scalar-fixed points are E[2] for [−1], {O, ±T₃} for [ω^{±1}], and only O for [−ω^{±1}]. Hence the 4⁹ + 3⁹ − 1 tuples (check 7).
- In surface logs (X, Y) centred at X, mark i has the log L_i = a_i X + b_i Y.

| Step | Verdict | Inputs |
|---|---|---|
| Every mark varies; no L_i vanishes on the branch | Correct. A constant mark would be O, a flex or y = 0 at P, but physical marks have xy ≠ 0. | Fermat, exponent 3 (published) |
| Every packet has two independent forms | Correct. A rank-one packet maps C onto an elliptic translate in the packet surface through a physical packet point. | Elliptic-translate exclusion (Stage 0, refereed) |
| A nonzero form never vanishes identically on the branch | **True but unstated** (b1). Otherwise C would contain an open piece of an elliptic coset. | Span two (abelian-translate exclusion, refereed) |
| log r = −8z³ + O(z⁹) at O; d log r/dz = −24/x | Correct (check 1) | — |
| Two poles in one packet are impossible | Correct: y₁y₂ is uniquely most singular | — |
| Three-pole packet: all forms strong; Σ L_i(v)³ = 0; v ∉ P¹(Q(ω)) | Correct. f(u) + f(w) = (u³ + w³)·unit, and its phase factor is a weak form of order b, so orders b + 2m ≠ 3b. | Fermat over Q(ω): classical. PART5's rank/torsion derivation from the rational case is also correct. |
| One-pole packet: v ∈ P¹(Q(ω)) and the pole is strong | Correct. The ordinate sum equals the phase-adjusted log sum times a unit, because y around T₂ is odd and rotations permute the T₂ (check 2). Its order is exactly 3·ord(pole). For flexes the Cayley ratio gives the same. | — |
| Mixed footprint gives a partial matching; inversion and rotation give a perfect matching (b = 4m against b = 2m) | Correct; I re-derived the orders | — |
| Inversion: weak finite forms propagate to a parallel four-arm cross | Correct | Monochromatic four-arm cross exclusion (exceptional P1(b), refereed) |
| Non-rational Q(ω)-tangent: phases, colours, transposes | Correct (b2). Every colour class is a transversal, and all six transversals are additive lines (check 6). Equal marks in one colour therefore contradict the ratio formula. Transposed opposite pairs give opposite raw pair sums, which contradicts −8c³ ≠ 0 having a common sign. | Ratio formula `r_ij = p_i/q_j`: distinct ordinates on additive lines (Stage 0, refereed); pair sum y_a + y_b = −8c³ (coupled-packets dictionary, refereed) |
| Rational tangent, inversion: f(u) + f(S−u) − f(v) − f(S−v) = S(u−v)(u+v−S)·(72 + …) | Correct (checks 2, 4). A row arm and a column arm of one cross share an additive line (check 6). | Ratio formula |
| Rational tangent, rotation: g(z) = ⅛z⁻³(1 + O(z³)), first corrections 3S/u | Correct (check 3). The regular part has order ≥ ord S + ord(v−u) + m against ord S + ord(v−u) − 2m. | Ratio formula |
| Pole-free flexes: minorities form a matching; equal quadratic products; equal sums of cubes | Correct, but the pair lemma needs real readings (b3). Here the readings are rational, so it holds. | Ratio formula |
| O⁹: a nonzero packet cubic with simple non-rational roots; a unique smooth branch, so m = 1; μ₆-stable component; Kummer count k = 1; deg D ≡ 0 mod 6, so no all-origin contact | Correct (check 8). The Kummer description of C → C/μ₆ is used without proof (b4). | Grid dictionary and root inversion (explicit-Habegger review, refereed); the matrix (J−I)⊗(J−I) |

**Re-derivations worth recording.**
- **Pair lemma (b3).** Let real pairs have p = a₁a₂ = b₁b₂ ≠ 0 and equal sums of cubes. Then (σ − σ′)(σ² + σσ′ + σ′² − 3p) = 0, where σ, σ′ are the pair sums.
  - If p < 0, the second factor is positive.
  - If p > 0, real roots give σ², σ′² ≥ 4p, and x² + xy + y² ≥ (x² + y²)/2, so the second factor is at least 4p − 3p = p > 0.
  - So σ = σ′. Over C the lemma fails: (1, 1) against (ω, ω²) is a counterexample (check 5).
- **The ordinate-sum identity at T₂.** y(T₂′ + z) = y(T₂ + ω⁻ᵏz) for T₂′ = [ωᵏ]T₂. So y₂ + y₃ = (u + ω⁻ᵏw)·Q(u, w), where Q is a unit with constant term 3x_T². This makes "the ordinate sum has the order of the phase-adjusted finite log sum" exact, not only true at leading order.
- **Combinatorics (b2).** A colour class of the six-cycle complementary to a pole matching is a transversal. The six transversals of the packet array are exactly the six additive lines (i + j and i − j constant). Every row arm and every column arm of one cross lie on a common additive line. These turn PART5's "off-axis incidence" into the refereed ratio formula.

**What §2 still imports:** only refereed or published inputs, listed in the table. The earlier attack's local proof and its free-action theorem are not used. Its "six distinct ordinates" bound, which is unrefereed here, is not needed: the additive-line ratio formula suffices.

**By-product.** A point of C̃ fixed by a nonidentity scalar maps to a fixed tuple. So §2 also proves that any nontrivial stabiliser acts freely on C̃. That was the prior input of the 10⁹⁵ bound, so that bound becomes unconditional too, but (a) supersedes it.

## 3. The arithmetic separation and the constants (question 3)

**(1) Degree and height of C. Correct.**
- C is a component of one proper packet-hyperplane section of A + τ, using repair R1 of the rank-two review. So deg C ≤ d_A = 18Σp².
- The packet hyperplane H has the coefficients 1, 1, 1, 16. It has Zariski-dense points with M root-of-unity coordinates and one solved coordinate of modulus ≤ 18. Zhang then gives h₂(H) ≤ M·½log(M + 324) = 4.952M.
- h₂(A + τ) ≤ 3·81·d_A, as in Part 4.
- Viada's Bézout constant is C₀(M−1, 2, M) = 6,835.4 < 20,000.
- Heights of components are nonnegative, which gives (1).

**(2) Separation. Correct.**
- X ∉ C, so a grid choice of u, v through X gives β_X = 𝓕(u, v) ≠ 0. A linear condition kills at most (D+1)^{M−1} grid points, and the condition from each slice point is proper because the point is not X.
- **Finite places.** Write P ≡ X to depth c in the chart q = 1. Moving the q-coefficients by u(P), v(P) of valuation ≥ c gives a pair on which 𝓕 vanishes. Hence v(β_X) − ν ≥ c.
- **Product formula.** The weighted excesses sum to at most the coefficient height of 𝓕 plus the evaluation cost.
- **From coefficients to h₂.** Per block the costs are:
  - Mahler's coefficient inequality: 2(M+1)D log 2;
  - Jensen monotonicity in each radius, plus E(−log|z_j|) = H_M/2 on the unit sphere: (M+1)H_M D/2 (Monte Carlo check 9).
- Dropping the positive normalisation term of h₂ is legitimate. The total per degree is K < 2.34·10⁵ < 10⁶.

**(3) Common depth and class. Correct.**
- **F ≤ B_C.** At p | g every mark has x-valuation ≤ −2j on E_d. After normalisation, x/y and 1/y have valuation ≥ j at every prime, including 2 and 3. Apply (2) at X = O⁹, which is not on C by §2.
- **The class, primes p ≥ 5.**
  - Inertia at p | d acts on d^{1/6} nontrivially, since v_p(d)/6 ∉ Z. Hence it acts on P by a nonidentity scalar and trivially on the reduction on the good model.
  - So P reduces to a fixed tuple, which lifts uniquely in the prime-to-p torsion field. The congruence has depth ≥ 1/e ≥ 1/6.
  - Summing (2) over the N_X fixed tuples gives Σ_{p|d, p≥5} log p ≤ 6N_X B_C. Then v_p(d) ≤ 5 gives ℓ ≤ 30N_X B_C + 5 log 6.
- **The passage to L in each regime:**
  - (a): L ≤ 10ℓ. Points with L < 1440 need no estimate.
  - (b): L ≤ 9h + 3 log 3 + 4 log 2 with h ≤ 4T + 0.635, so L < 36T + 13. For T ≥ 100, μ > T/7 from either μ > ℓ/36 − 0.265 or μ ≥ F − 0.354, so h/μ < 28.05 < 29. Programme B's ĥ is half of PARI's, the same normalisation as ĥ_M, so 9h bounds ĥ_M.
  - (c): no passage, as stated.

**Recomputation** ([`part5_constants.py`](part5_constants.py), [output](part5_constants.out); author: [`rank2_bounds.out`](author_replay/rank2_bounds.out)). My constants are the sharper ones above: C₀ = 6,835, h₂(H) ≤ 4.952M, and K < 2.34·10⁵ instead of 20,000, 5M and 10⁶. Both chains are below every claim.

| Regime | d_A | B_C (author / mine) | ℓ (author / mine) | Final (author / mine) | Claim |
|---|---|---|---|---|---|
| Large class, \|p_ij\| < 4320 | 12,093,235,200 | 1.35·10¹⁶ / 4.09·10¹⁵ | 1.14·10²³ / 3.46·10²² | L < 1.14·10²⁴ / 3.46·10²³; isolated 2.18·10²¹ | L < 2·10²⁴ |
| h/μ < 97 | 4,572,756 | 5.12·10¹² / 1.55·10¹² | 4.32·10¹⁹ / 1.31·10¹⁹ | F < B_C; isolated 8.23·10¹⁷ | ℓ < 5.1·10¹⁹, F < 6·10¹² |
| Sector, T ≥ 100 (h/μ < 29) | 408,708 | 4.57·10¹¹ / 1.38·10¹¹ | 3.87·10¹⁸ / 1.17·10¹⁸ | L < 2.32·10¹⁹ / 7.01·10¹⁸; isolated 7.36·10¹⁶ | L < 3·10¹⁹ |

## 4. Is (a) unconditional within this attack? (question 4)

**Yes.** Every input of (a), with its level:

- **Published:**
  - Fermat at exponent 3;
  - the elliptic group, reduction and Kummer/inertia laws;
  - Philippon's spherical height, and arithmetic Bézout and Zhang's inequality as stated by Viada (Thm 2.2, 2.3), with Viada Prop. 2.1 for torsion heights;
  - Mahler's coefficient inequality and Jensen's formula.
- **Refereed in this attack:**
  - **Grid and packet dictionary:** the pair sum −8c³, the ratio formula on additive lines, and root inversion (Stage 0 / coupled packets / explicit-Habegger review).
  - **Geometric exclusions:** no elliptic translate through a physical packet point, and no abelian-surface translate in V, so matching curves have span two (Stage 0; Part 4 §3).
  - **Monochromatic four-arm cross exclusion** (exceptional review, P1(b)).
  - **Large-class inputs:** the Plücker bound < 4320 for ℓ ≥ L/10, L ≥ 1440; and the proper packet hyperplane, R1 (rank-two review).
  - **The fourfold:** D_V = 38,263,752, h₂(V) ≤ 225·D_V, and the root transfer of PART2 (8), used for isolated points (explicit-Habegger review).
- **Refereed here:** §2 (fixed-tuple exclusion) and §3 (separation, depth and class).
- **Prior, earlier attack:** none. The free-action theorem and the "six distinct ordinates" bound are not used.

**README.** The row "Rank 2, large class, all points: log Z < 10⁹⁵" can be replaced by (a). The statement is stronger, and it drops the prior free-action theorem. The 10⁹⁵ bound itself becomes unconditional by the by-product in §2, but nothing depends on it anymore. The isolated-point row 2.679·10²⁵ is also superseded at large class by PART5's own isolated bound, 2.18·10²¹. That bound uses only the refereed fourfold heights and the large-class degree.

## 5. The twelve open fibres (question 5)

**Replay** ([`part5_replay.sh`](part5_replay.sh); each process capped at 1.8 GB of address space; outputs in `author_replay/`).
- `torus_fibres.py LOCAL4`: all twelve rows are "finite-or-empty", with empty triangular lists. 1 s ([output](author_replay/torus_fibres.out)).
- `torus_fibres.py LOCAL4 --singular`: standard basis (1) for all twelve. 3 s ([output](author_replay/torus_fibres_singular.out)).
- `fibre_points.py LOCAL4 229`: Part 4's original plane chart gives basis (1). 9 s ([output](author_replay/fibre_points_229.out)).
- LOCAL4 is the 283-list of the repaired companion enumerator. Rows 78, …, 229 are the boards PART4 lists.

**Soundness of the author's method.**
- *The torus chart.* The packet product equations define a diagonalisable group. The Smith invariants being 1 makes it a torus. The integral pivot transform gives a Z-basis of its cocharacter lattice, so the monomial chart is an isomorphism.
- *Chord relation.* I re-derived the relation s₂(s₂+9)² = 27(s₁+s₃)² for three collinear points of y² = x³ + 1 (check 10). Horizontal chords satisfy it, and vertical chords meet O.
- *Open set.* The saturation by z, t and w_i − 1 removes only O, the flexes and the torus boundary, so the empty result covers the whole rank-two chart.
- *Singular step.* `modStd(·, 1)` on the homogenised generators is exact. Singular's documentation states that with exactness 1 and homogeneous input "the result is a standard basis of I". Dehomogenisation and saturation are exact standard-basis steps.

**My own computation** ([`part5_own_fibres.py`](part5_own_fibres.py), [output](part5_own_fibres.out)). It shares no code and no chart with the author's.
- *Unknowns.* The points (x_k, y_k) of the label classes on y² = x³ + 1.
- *Equations.*
  - the curve equation;
  - the six packet equations;
  - for every relation u + v + w = 0 among signed labels, the collinearity determinant, or the tangent condition when u = v;
  - one Rabinowitsch inverse of Π x_k, to exclude flexes.
- *Saturation.* The ideal is saturated by every coincidence ideal (x_u − x_v, y_u ∓ y_v). A coincidence would be a nonzero integer relation between U and V.
- *Control.* At 20 random pairs (U, V) mod 1,000,003, every curve and chord equation vanishes at the genuine points [v](U, V) for all twelve boards, while the packet equations do not. This rules out sign or tangent mistakes.
- *Results.* Rows 112 and 229 are already empty mod 1,000,003 before the saturations (DIM −1), in about 1.5 minutes each.
- *Characteristic zero.* A plain `std` of row 229 did not finish in 45 minutes, at about 0.25 GB, and I stopped it.
  - The script also has a homogenised `modStd` mode, which would be exact. I did not run it: on its first start it forked one worker per core, and I stopped it because of the load limit then in force.
  - Emptiness at one large prime is strong evidence, not a proof. The proof over Q̄ is the author's, which I replayed with both of the author's algorithms.

## Findings

**(a) Clear defects.** None.

**(b) Fixable gaps.** Each needs one sentence; none changes a statement.
- **(b1)** §2 uses, without saying so, that a nonzero linear form in the surface logs cannot vanish identically on a branch. This holds because C has span two. It is needed in "vanished identically", "pairs coincide" and "no form vanishes identically".
- **(b2)** "Off-axis incidence" should be named as the Stage 0 ratio formula: ordinates are distinct on each additive line. Add the combinatorial fact that colour classes and cross row/column arm pairs lie on additive lines. This also makes clear that the unrefereed "six distinct ordinates" bound is not used.
- **(b3)** The pair lemma in the pole-free flex case ("so their two unordered pairs agree") is false over C. It needs the reality (rationality) of the leading readings; add the inequality argument of §2 above.
- **(b4)** The O⁹ count uses "the cover C → C/μ₆ is obtained by adjoining the sixth root of D". This should cite the refereed dictionary and root inversion: the normalised marks are raw polynomial marks divided by D^{1/3}, D^{1/2}, and μ₆ acts faithfully on C.

**(c) Weak concerns.**
- **(c1)** As in Part 4, Zhang's inequality and Philippon's Bézout constant are used in Viada's statements. I have not checked them against the original papers.
- **(c2)** §2 is long and compressed. It is the only new geometric input of (a). I re-derived it in full, but a second reading by another referee would be proportionate to its weight.
- **(c3)** (d) is geometric, at identity targets only. Torsion targets of the 283 directions other than the Part 3 direction are not covered. The rational exclusion of all 283 was already the companion's.

**(d) Optional remarks.**
- **(d1)** The constants have a factor of about 3 of slack (my table).
- **(d2)** The §1 side route could be shortened to one paragraph, since §§2–3 supersede it.

## Statements safe for the README

Replace the 10⁹⁵ row (and update the PART5 row) by:

> **Rank 2, large class, all points: refereed.** Let Z be the largest root and d the signed sixth-power-free Heron class of a primitive positive 3×3 semi-magic square of nine distinct cubes whose marks generate a group of rank exactly two. If log|d| ≥ (log Z)/10, then log Z < 2·10²⁴, both for isolated points and for points on matching curves.
>
> The proof:
> - shows that a physical matching curve avoids every scalar-fixed tuple;
> - separates the point from those tuples by an explicit Liouville inequality for the Chow form of the curve;
> - bounds the common depth and the class |d| by summing over the fixed tuples.
>
> No Chevalley–Weil theorem and no prior free-action theorem are used. Inputs: published (Fermat at exponent 3, Philippon/Zhang in Viada's statement) and refereed in this attack.

> **Rank 2, Programme B's sector S, ρ ≤ T = max(1, ℓ/6, F): refereed.** log Z < 3·10¹⁹, with no lower bound on ℓ/L and without the Prior floor 0.074.

> **Rank 2, h/μ < 97: refereed.** An isolated point has log Z < 8.24·10¹⁷. On a matching curve log|d| < 5.1·10¹⁹ and F < 6·10¹². A bound for log Z there still needs control of S + ρ, or an effective rational-point argument.

> **Δ = 4, identity targets: refereed, computer-assisted.** All 283 locally surviving Δ = 4 directions have an empty marked rank-two chart over Q̄. The last twelve were checked by exact torus elimination and by an exact standard basis. The referee replayed both, and confirmed two of them modulo a large prime with independent equations.

Not safe: "rank two is excluded", or any statement at torsion targets of the 283 directions.

## What I did not check

- **Viada's statements** of Zhang's inequality and Philippon's constant, against the original papers (c1).
- **Refereed inputs, used but not re-refereed:** the large-class Plücker bound, the monochromatic-cross exclusion and the Stage 0 ratio formula. I checked only that they apply in the form used.
- **Own fibre checks:** I redid only rows 112 and 229 with my own code, and only mod 1,000,003; the characteristic-zero run did not finish. All twelve rest, over Q̄, on the author's two algorithms, which I replayed.
- **The §1 trivial-stabiliser numbers:** I checked the arithmetic, not the anchor-field construction beyond its refereed counterpart in the rank-two review.

## Reproduction

Run these from this folder; they need Python with SymPy and mpmath in `.venv`, and Singular (`SINGULAR`). LOCAL4 is the 283-list from `part4_run_sieve.sh`.

~~~sh
nice -n 19 .venv/bin/python -B part5_constants.py > part5_constants.out    # section 3 and section 1 constants
nice -n 19 .venv/bin/python -B part5_series.py    > part5_series.out       # section 2 expansions and lemmas
nice -n 19 .venv/bin/python -B part5_own_fibres.py LOCAL4 78 80 81 84 86 88 96 98 112 170 172 229 --control
nice -n 19 .venv/bin/python -B part5_own_fibres.py LOCAL4 229 112 --prime 1000003    # own elimination mod p (DIM -1)
# over Q: --prime 0 (plain std, did not finish in 45 min) or --modstd (exact, two cores; not run)
REPO=../.. LOCAL4=... PY=$PWD/.venv/bin/python SINGULAR=Singular ./part5_replay.sh   # author's scripts, capped
~~~
