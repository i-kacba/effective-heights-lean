# Referee report: the exceptional sets at indices six and seven

**Reviewed:** [`classical/exceptional/REPORT.md`](../../classical/exceptional/REPORT.md) with `certificates.py` and `identities.py`, at revision `f28e632`; the report was unchanged when this review was written. Newer untracked files in that folder (`PART2.md` and its scripts) are out of scope. The referee is an agent of this attack, independent of the author. Verification scripts are in this folder; their output is in [`checks.out`](checks.out).

## Outcome

I found no mathematical error in the report.
- **Exact description (§§1–3).** The description of `Z₆` and `Z₇` as exact complements of Habegger's opens is correct. Rémond's statements are cited accurately. The modified constant `ν = 13` is legitimate, and the degree arithmetic `M = 25,509,168^1,110,916` is right. The route from bounded degree, through the Gram matrix, to a finite lattice range is sound.
- **Index 7.** The physical reduction to curves of span two is proved here, using only results refereed in this attack.
- **Index 6.** The reduction to curves of span two or three is proved here, **except** for the type `(2,4)`. That exclusion rests on the earlier attack, and one of its inputs was never independently reviewed. The report labels the input "previously independently reviewed", which overstates its status.
- **Span-two curves (end of §4).** These have all nine coordinates moving and packet slope rank two. The proof is correct, and the physical hypothesis is necessary.
- **Lean candidates (§7).** All are true; the `F₃` certificate holds under a brute-force rerun.

**What "explicit" means here.** The *set* is described by a finite, effective prescription. Its range, about `10^(10⁹)` candidate quotient matrices, is far beyond execution, and nothing in it has been computed. The *height bound* is Habegger's, with no constant.

| Claim | Verdict |
|---|---|
| 1. Exact closed sets `Z₆, Z₇` (§§1–3) and the Habegger consequence | **Correct as stated.** "Explicit" holds only in the sense of the paragraph above. |
| 2a. Exclusions of `(2,3)`, `(3,4)`, `(3,5)`; index 7 leaves only span-two curves | **Correct as stated.** Independently reproduced. |
| 2b. Exclusion of `(2,4)`; index 6 leaves only span two or three | **Correct with repairs.** The status label must change: it is conditional on earlier-attack inputs, one of them unreviewed. |
| 2c. The `4⁹` rank certificate | **Correct.** Brute-force rerun: minimum rank 6. |
| 3. Physical span-two curves: no constant coordinate, every packet of slope rank two | **Correct as stated.** |
| 4. Genus prescription, uniform bound, and three packet families lifting to span-eight threefolds | **Correct as stated, with one weak concern** (birationality, below). Consistent with Programme A. |
| 5. Lean candidates of §7 | **True as stated.** One overstatement in the scope note of item 2. |

## 1. Rémond at the source; the exact closed sets (claim 1)

I checked Rémond, *Intersection de sous-groupes et de sous-variétés III*, Comment. Math. Helv. 84 (2009), against the published text.

- **Setting.** `A = V/Λ` is any complex abelian variety of dimension `g`. Degrees are taken for one fixed very ample `𝓛` (Lemma 2.5 onwards). The report's `L_seg = 3L` is very ample, and every degree in the chain uses it.
- **Threshold.** §3 defines `Z_X(μ)` for `μ : End(V) → N`. Theorem 3.1 and Proposition 3.2 assume `(∗)`: `0 ≤ μ(ψ∘φ) − μ(φ) ≤ rg φ − rg ψ∘φ` for all `(φ, ψ) ∈ End(A) × End(V)`. Lemma 4.3 identifies `Z^{(r)}_{X,an}` with `μ(φ) = max(0, r − 1 − rg φ)`, and Lemmas 4.1–4.2 give `(∗)`. Habegger's complement at index `s` is the case `r = s + 1`, that is, `τ(φ) = max(0, s − rk φ)` as in the report. `remond_bound.py` re-checks `(∗)` for every pair of ranks.
- **Proposition 3.2.** A maximal `μ`-anomalous `Y ⊂ X` has `deg Y ≤ (deg X)^((pν+1)^(dim X−1))`, with `ν = 2^g` (Lemma 2.5) and `p = g²` (Lemma 2.6). `μ`-anomaly is intrinsic to `Y` (Definition 3.1), so a maximal anomaly of `V` stays maximal inside any cut `X₀` that contains it. The report says this.
- **`ν = 13`.** The proof of Lemma 2.5 gives `deg X' ≤ ρN deg X ≤ g (deg X)^(2^dim X + 1)`. For `dim X ≤ 3` and `deg X ≥ 2` this is at most `(deg X)^13`. The induction in Proposition 3.2 meets `ν` only through Lemma 2.5 (Lemmas 3.1–3.2; the closing inequality `1 + pν(pν+1)^(k−2) ≤ (pν+1)^(k−1)` holds for every `ν`), and it only cuts varieties of dimension ≤ 3. So the replacement is valid. This is a modification of Rémond's *proof*, and the report labels it as such. The exponent is `(81·13+1)² = 1,110,916`; Rémond's own `ν` would give `1,720,009,729`.
- **First cut.**
  - On `V°`, the transversal rows times `diag(1/x)` annihilate the tangent space, and `rank[J; C diag(x)] = 5 + rank d(q_C|V)`. Both are verified exactly over `F_p` at three random points from the **root-grid** parametrisation, with 180 random CM matrices (`normal_matrix_fp.py`).
  - The minors are multi-affine in `x` (checked symbolically), so they are sections of `O(2L)`.
  - The rank floor gives `5 − e` at every anomalous type.
  - Each cut has Segre degree `2L·(3L)³·[V] = 54·472,392 = 25,509,168`.
  - The boundary cuts have degree `1,417,176` (origin) and `2,834,352` (flexes), both smaller.
- **Bounded degree to a finite list.** Cut `Y` by `e − 1` general Segre hyperplanes and use the Gram matrix `G = (F_iF_j†)` on the resulting curve. `G` is positive semidefinite of rank `h`, with trace at most `M`, and its left kernel is the relation space. The adjugate vectors lie in the kernel: on `I` by Cramer's rule, off `I` because the Schur complement vanishes at rank `h`. Their entries are `h×h` minors, of modulus at most `h!M^h`. The norm test and `|a|, |b| ≤ 2h!M^h` are correct.
- **Exactness of (2).** Every point of the complement lies on a maximal anomaly, whose direction is in the list. Every point of (2) lies on an actual anomaly; the local fibre dimension test sees only the coset `P + B`. The ranges `h ≤ 11 − s` and `d_s(h) = max(1, s + h − 8)` match Habegger's `dim Y ≥ max(1, s + dim H − 9 + 1)`.

**The resulting statement is correct.** Let `P ∈ V(Q̄) \ Z₆` (respectively `\ Z₇`) be a normalised nine-mark point of marked CM rank ≤ 3 (respectively ≤ 2). Then `ĥ(P)` is bounded by a constant depending only on `V`. This is Habegger's Theorem 1 at `s = 6` (respectively `7`), whose constant is not computed. Since `Z₇ ⊆ Z₆`, the rank-two form is the stronger one. Habegger's Corollary 1 (CM) adds, at no cost, finiteness of rank-≤2 points outside `Z₆` and of rank-≤1 points outside `Z₇`.

**Scale of the prescription.** `M ≈ 10^(8.2·10⁶)`. The scan in (2) runs over about `10^(1.2·10⁹)` to `10^(3·10⁹)` matrices for each `h` (`remond_bound.py`). "Explicitly described" should be read as *effective*. The report says that no part of the scan has been carried out.

## 2. Physical exclusions (claim 2)

**Own arguments, checked step by step.**
- **`e < h`.** An abelian translate meeting `V°` projects to an elliptic translate through the packet chart, which the refereed packet classification excludes.
- **Successive packets.** Along the chain of connected kernels, a positive rank increase `d_k` lets the generic fibre's image grow by at most `d_k − 1`. For `d_k = 1` the reason is that `S` contains no elliptic translate through `S°`; for `d_k = 2`, `S` is not an abelian-surface translate. Hence `e ≤ h − b`. This excludes `(3,4)`, and for `(2,3)` it forces all six packets to have rank three.
- **`(2,3)`.** Pulling `S` back by an isogeny on the minimal 3-dimensional translate gives `Σ_{i∈packet}|λ_i|² = c·H_Y`. Hence the three slopes are orthogonal and of equal length in the inverse metric (numerical sanity check in `span_two_checks.py`). The common length across packets and the zero-diagonal unitary step give a Latin arrangement. Proportional log-normals with residues ±3 and branch set `{0,1,∞}` give `v_i = u_i^{±1}`. The sign −1 is excluded by the common sign of physical raw packet sums. The sign +1 is excluded by off-axis separation at the physical point. Correct.
- **`(3,5)`.** The argument agrees with the earlier attack's audited proof: two increases, all packets of rank three, a rank-five cross isogeny, a moving centre, a product of curves, and the Kummer independence of `1, 1/x₁, 1/x₂` on `r₁r₂ = k ≠ 0, 1`. Correct.

**Index 7 therefore leaves only span-two curves through physical points, proved within this attack.** It needs only `(2,3)` and `(3,4)`.

**`(2,4)` depends on the earlier attack.** I traced its inputs in the earlier attack's notes.

| Input | Earlier note | Review status in the earlier attack |
|---|---|---|
| Compulsory unit cross: some cross has `P₁+[ρ]P₂ = [σ]P₃+[τ]P₄`, `ρ,σ,τ ∈ μ₃` | CrossRank | Reviewed in the referee report on the pair-map proof (two-orbit, pole-divisor and intersection steps; `F₃` certificate kernel-checked). Its proof in turn uses the "no constant slot on surface fibres" theorem from FourfoldSurface. |
| All six packet hyperplanes distinct of rank three; moving centre; no constant slot on fibres | FourfoldSurface | **Not reviewed.** The pair-map referee lists these as "written inputs that I did not re-review". I found no other review of them in the earlier attack's folders or in the review thread. |
| Transverse pole lemma (an elliptic dominating lift exists for some pole phase) | CrossBoundary | Re-derived by the pair-map referee. **The report's own last step uses it** ("the earlier transverse pole lemma"), so the report rests on *three* earlier inputs, not the "two" it states. |

**Scope.** The inputs are stated for an irreducible surface containing a physical point whose *minimal* translate has dimension four. The report applies them exactly there, so they are used within scope.

**The report's own contributions to `(2,4)`.**
- *The `F₃` rank step.* `cross_certificate.py` builds the crosses from the actual even and odd transversals and does full Gaussian elimination, without the prefix pruning of `certificates.py`. Every one of the `4⁹ = 262,144` choices has rank at least 6. The distribution is: rank 6 for 252 choices, 7 for 11,868, 8 for 121,428, 9 for 128,596.
- *The pencil step.* It is correct. The column pattern on an elliptic lift, either opposite flexes or `{O, −[ω]^j Q}`, also follows from this attack's refereed list of the 15 packet curves.

**Correct label.** "Prior, conditional on the earlier attack's FourfoldSurface lemmas, which were not independently reviewed."

## 3. Span-two curves (claim 3)

I checked every step.
- **Packet rank.** Each packet has slope rank 0 or 2; rank 1 would give an elliptic translate.
- **The slice `D(k)`.** On `D(k)`: `ku³ = t²`, `b = t/u`, `u = b²/k`, `t = b³/k`. The radicand over the `b`-line is exactly `64(b³−k²)(b³−k)/(k²(1−k)²)`, with discriminant `729k¹²(k−1)⁶`. So the six branch points `b³ ∈ {k, k²}` are simple and there is none at infinity. Index two for `u` therefore occurs exactly at `0, ∞`.
- **Gauss map and alignment.** The Gauss map of the span-two curve is `u` up to a projectivity, because `η₁/x₁ + η₂/x₂ = 0`. The étale base change preserves ramification. The alignment gives `b' = κb`, and `κ³{k,k²} = {k',k'²}` forces `k' ∈ {k, 1/k}`. For `k' = k` it forces `κ³ = 1`, or `k = −1` with `κ³ = −1`; and `t(1/z) = −t(z)` at `k = −1` (all symbolic).
- **Fully frozen packet.** A constant perpendicular packet would freeze a cross, giving span four. Three values in `{k, 1/k}` with product 1 force `k³ = 1`. Equal aligned readings then give equal unordered ordinate bags, and the pair sums `y_b + y_c = −8a³/w³` recover the paired products. The distinct-bags lemma (a unique solution `A_i = X_iX_{π(i)}`, which repeats a value) closes the case.
- **Single constant mark.** Equal readings contradict off-axis separation. For `k = −1` the centre ordinate is 0, all arms then have negative raw ordinates, and inverse readings would flip a sign.

**The physical hypothesis is necessary.** In the Stage 0 review I exhibited a degree-12, genus-4 frozen cross through a *non-physical* point of `V°`. It lies in an abelian-surface translate, so it has span two, and it has five constant coordinates. A consequence also holds: such a curve has L-degree at least 18.

## 4. Genus prescription and packet lifts (claim 4)

- **Riemann–Hurwitz.** The formula for `Y^ν → Y₀^ν` as a `Γ ≤ μ₆` quotient is correct, since `W' → X` is Galois with group `μ₆` acting by `w ↦ ζw`.
- **Uniform bound.** The arms identity `B² + B − 2I = 2J₉` holds; I checked it by the algebra `K² = J + I` for `K = J₃ − I`. Over `F_p`, `(c_i/c_j)² = ∏_k (x_k/4)^{a_k}` with `a = (B+I)(e_i − e_j)` holds exactly at random root-grid points for all 36 pairs (`normal_matrix_fp.py`). With `|a_k| ≤ 1` and `Σa_k = 0`, the polar-degree count gives `deg Y₀ ≤ 8 deg_L Y ≤ 8M/3`, and the plane-projection genus bound follows. **Weak concern:** the count treats `g_i/g_j` as a function on `Y^ν`. That needs the nine-mark map to be birational *along `Y`*. Stage 0 asserts birationality only generically, and I did not re-verify it. Otherwise a factor `deg(Ỹ → Y) ≤ 6` enters. The bound stays uniform either way.
- **Packet families.** For the conic, the line and the quartic (an order-three target), `identities.py` passes. On the chart, each family's inverse image is a threefold whose components carry exactly one relation, so they have span 8. Freezing a packet leaves six independent Kummer characters. The threefolds are not anomalous at `s = 6, 7` (`3 ≥ s` fails).
- **Consistency with Programme A.** These are three of Programme A's six seeds: `(1,1,−1)`, `(−2,1,1)` up to relabelling, and `(1,1,0)` with order-3 target. "Generic marked rank 8" there is the same as span 8 here. Programme A additionally claims geometric irreducibility; this report only speaks of components. The two are consistent.
- **Completions.** The positive distinct completion of §6 was checked numerically at 60 digits: semi-magic, all entries positive and distinct, and prescribed paired products. It is consistent with Programme A's different construction.
- **Offsets.** The offset paragraph of §5 reproduces the earlier offset descent. It inherits the `(2,4)` dependence.

## 5. Lean candidates (claim 5)

- **Item 1** (rank table, `generic rank > 4 − e` for each type, column-scaling identity, multi-affinity, arithmetic of `M`) is true as stated.
- **Item 2** is true: I reran it by brute force. Its last sentence, "the geometric reduction to this finite statement is an earlier reviewed result", is overstated, because that reduction uses the unreviewed FourfoldSurface theorem.
- **Item 3** is true; I re-checked it symbolically. One nit: `identities.py` prints "squared root ratios" but checks only the arms-matrix identity, not the ratio formula itself. I verified the formula over `F_p`.

## Classified findings

**(a) Clear defects:** none in the mathematics.

**(b) Fixable gaps**
1. *Status of `(2,4)`.* Relabel §4 "Surfaces of span four" and §7 item 2 as "prior, conditional on the earlier FourfoldSurface lemmas (six distinct rank-three hyperplanes, moving centre, no constant slot), which were not independently reviewed in the earlier attack". Also list the transverse pole lemma as a third input. The index-6 physical trimming to span two or three inherits this condition; the index-7 trimming does not.
2. *The word "explicit".* Say "effective finite prescription, astronomically large, not executed" wherever the README or later reports call `Z₆, Z₇` explicit.

**(c) Weak concerns**
1. The uniform root-degree bound tacitly needs the nine-mark map to be birational along the curve (§4 above).
2. The report renames Rémond's exponent `ν` as `μ`; in Rémond, `μ` is the threshold function.

**(d) Optional remarks**
1. Add Habegger's Corollary 1: rank ≤ 2 outside `Z₆`, and rank ≤ 1 outside `Z₇`, are finite sets.
2. The span-two theorem fails off the physical chart. Saying so would prevent misuse on boundary or non-physical strata.

## Statements safe to use

1. **Refereed here** (inputs: Habegger, Rémond and Stage 0). `V \ Z_s = V^{oa,[s]}` for `s = 6, 7`. `Z_s` is the finite union (2) over quotient matrices with entries of norm at most `(h!M^h)²`, `M = 25,509,168^1,110,916`. Every inclusion-maximal anomaly at these indices has Segre degree at most `M`. Normalised nine-mark points of marked rank ≤ 3 outside `Z₆`, and of rank ≤ 2 outside `Z₇`, have bounded canonical height, with a constant that is not computed.
2. **Refereed here** (inputs: the Stage 0 packet classification and the physical-chart facts). Through a physical point every index-7 anomaly is a curve of span two. On such a curve all nine coordinates move, every packet has slope rank two, and the L-degree is at least 18.
3. **Refereed here, conditional on the earlier attack's `(2,4)` exclusion** (and through it on the unreviewed FourfoldSurface lemmas). Through a physical point every index-6 anomaly is a curve of span two or three. The exclusions of `(2,3)`, `(3,4)` and `(3,5)` hold unconditionally.
4. **Refereed here.** The three packet families lift to threefolds of span eight, which are not anomalous at indices 6 and 7. The genus of an exceptional curve on the root variety is given by the stated Riemann–Hurwitz prescription, and it is uniformly bounded via `deg Y₀ ≤ 8 deg_L Y`; the uniform bound carries weak concern (c)1.

## Reproduction

Run from this folder with a Python 3 that has SymPy, mpmath and NumPy. The checks take about 15 seconds.

```sh
nice -n 19 python3 -B remond_bound.py
nice -n 19 python3 -B normal_matrix_fp.py
nice -n 19 python3 -B cross_certificate.py
nice -n 19 python3 -B span_two_checks.py
```

Sources:
- G. Rémond, *Intersection de sous-groupes et de sous-variétés III*, Comment. Math. Helv. 84 (2009), 835–863: Lemmas 2.5, 2.6 and 4.1–4.3, Theorem 3.1, Proposition 3.2. [Publisher PDF](https://ems.press/content/serial-article-files/43213)
- P. Habegger, Invent. Math. 176 (2009), 405–447, Theorem 1 and Corollary 1. [DOI](https://doi.org/10.1007/s00222-008-0170-6)
