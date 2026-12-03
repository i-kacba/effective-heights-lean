# Referee report: effective heights for large-class marked rank three

**Reviewed.** [`classical/rank3-effective/REPORT.md`](../../classical/rank3-effective/REPORT.md) and
`bounds.py`, as committed in `9b18163` (unchanged in the working tree when this review was written).
Its rank-two companion was refereed in [`../rank2-effective/REVIEW.md`](../rank2-effective/REVIEW.md)
and [`REVIEW-PART2.md`](../rank2-effective/REVIEW-PART2.md); I build on those reviews and do not
repeat them. The referee is an agent of this attack, independent of the author. Evidence levels as
in the repository README.

## Verdict

**No significant issues found. Every numerical claim holds, with room; the repairs are wording and
labelling.** The geometric part also turns out to be more independent of the earlier attack than
the report says.

- **(a) Isolated points, `log Z < 2.430·10³⁰`: correct.** This is the rank-two review's claim 4
  again. I recomputed it exactly: `2,429,613,572,156,771,388,138,455,040,000`. Voutier–Yabuta was
  re-read at the source; the normalisation agrees and the report's floor `μ > ℓ/36 − 2` is safe.
- **(c) Trivial stabiliser, `log Z < 10¹⁰²`, including every curve of span two: correct, and
  proved.**
  - Span two forces a trivial stabiliser. The proof is short and complete (§3).
  - The bound needs neither Chevalley–Weil nor the earlier free-action theorem. The point is
    rational over the curve's field of definition `F_C`, so the sixth root of `d` lies in `F_C`.
  - My chain gives `log Z < 10^97.7`.
- **(b) Free non-trivial action, `log Z < 10¹³⁰`: correct as a conditional statement.**
  - Freeness is a hypothesis on the individual curve. The earlier attack's free-action theorem
    concerns rank two and is **not used**.
  - Bilu–Strambi–Surroca, Theorem 1.3, was re-read at the source (arXiv v4) and is applied within
    its hypotheses.
  - My chain gives `log Z < 10^125.8`.
- **(d) Ramified curves of span three: correctly described as open.**
  - The per-curve criterion "`d₀ > 10b` ⇒ terminating height test" is correct (§5).
  - The thresholds `5940, 9720, 6840` rest on fixed-point counts of the earlier attack that nobody
    in this attack has reviewed. They affect only this open part.
- **Exhaustiveness: the case split is exhaustive** for primitive positive squares of nine distinct
  cubes of marked rank exactly three with `log|d| ≥ (log Z)/10` (§6).
  - It needs only two exclusions refereed here: abelian translates through the physical chart,
    and surfaces of span three.
  - It does not need the `(2,4)` exclusion or any anomalous index. Index 6 only identifies the
    ordinary locus as a subset of the isolated points.

The resulting honest statement is a dichotomy. Either `log Z < 10¹³⁰`, or the normalised marks
lie on a ramified curve of span three from a finite catalogue. That catalogue is effectively
prescribed but not computed. The statement is ready to paste in §9.

## 1. Per-claim table

| Claim | Verdict | Evidence level | Conditions (status) |
|---|---|---|---|
| (a) `L < 2.430·10³⁰` when the point is an isolated point of `V ∩ (B_P+ζ)`; this contains the ordinary locus at index 6 | **Correct** | Refereed (second time: rank-two review, claim 4; exact replay here) | Voutier–Yabuta Thm 1.2 (published, checked at source); Philippon's Bézout and Zhang's inequality as stated by Viada, Thms 2.2–2.3 (published, Viada checked at source); `h ≤ 2L+2` (prior; replaced by Cremona–Prickett–Siksek in the rank-two review); torsion heights on `F` (prior; replaceable, §2); the transfer `4L ≤ 2Σh(w_i)` (re-derived in the rank-two review); the nine-mark model `V` (refereed, Stage 0) |
| Catalogue: non-isolated points lie on curves `C` of `V ∩ (B_P+ζ)`. Plücker box `≤ 283,939`; `deg C < 10¹⁶`; `h₂(C) < 10²²`; fewer than `10¹³²` entries | **Correct** | Refereed (here) | As (a), plus: no abelian translate through the physical chart, and no surface `(2,3)` through a physical point (both refereed here: Stage 0 and `reviews/exceptional/REVIEW.md`); short-model torsion height `≤ 6` (prior; computed here `< 4.14`) |
| Field `F_C` of definition: `[F_C:Q] < 10³⁵`, `log rd F_C < 10¹⁰⁰` | **Correct** | Refereed (here; same argument as rank-two PART2) | as above |
| (c) Span two ⇒ trivial stabiliser | **Correct** | Refereed (here) | CM endomorphisms commute; `[η]−1` is an isogeny |
| (c) Trivial stabiliser ⇒ `L < 10¹⁰²` (`10^97.7` recomputed) | **Correct** | Refereed (here) | the catalogue inputs; radical-discriminant inequality `log|d| ≤ 6 log rd` (prior, kernel-checked there, re-derived in the rank-two review) |
| (b) Non-trivial stabiliser acting freely on `C̃` ⇒ `L < 10¹³⁰` (`10^125.8` recomputed) | **Correct as a conditional statement** | Refereed (here); the hypothesis is per curve and unverified for any curve | as (c), plus Bilu–Strambi–Surroca Thm 1.3 (published, checked at source) and the plane-model interpolation of rank-two PART2 (refereed there). **The earlier free-action theorem is not used.** |
| (d) Ramified curves: criterion `d₀ > 10b` gives a terminating per-curve test | **Correct** (effective, no number) | Refereed (here) | spreading-out data per curve (computable, not computed) |
| (d) Weights `b ≤ 594, 972, 684`, hence `d₀ > 5940, 9720, 6840` suffices | **Arithmetic correct; inputs unreviewed** | Prior | `#Fix(−1) ≤ 198`, `#Fix(ζ₃) ≤ 243`, `#Fix(ζ₆) ≤ 9`, and an all-origin order total `≤ 9` (earlier attack, not reviewed here) |
| Exhaustiveness of isolated / trivial / free / ramified at rank three | **Correct** | Refereed (here) | the two exclusions in the catalogue row |

## 2. Claim (a): the isolated intersection

I checked each step again for `r = 3`. The step list is that of the rank-two review, claim 4.

- **Minimal torsion coset.** The nine rational marks generate a group of rank three. Its integer
  rank equals its `Z[ω]`-rank: complex conjugation sends `ωQ` to `ω²Q`, and `ω − ω²` is an isogeny.
  - Hence the minimal torsion coset is `f_U(E³) + ζ`, where `U` is the `9×3` basis matrix and
    `ζ ∈ E[6]⁹`.
  - `f_U` has an integer left inverse, so it is an embedding.
- **Minors.** For the Néron–Tate form, `|det U_I| = vol(v_I)/covol(Λ)`.
  - The numerator is at most `h^{3/2}` by Hadamard.
  - The denominator is at least `(μ/γ₃)^{3/2}` by Hermite, with `γ₃ = 2^{1/3}`.
- **Degree.** `deg B_P = 3!·3³·Σ_I det(U_I)² ≤ 13,608·4320³ = 1,097,098,297,344,000`. The formula
  was tested by point counts in the rank-two review. The Plücker box `isqrt(4320³) = 283,939` is
  correct (`283,939² < 4320³ < 283,940²`).
- **Lang-type floor (Voutier–Yabuta, arXiv 1305.6560v4, Thm 1.2), re-read here.**
  - Their `ĥ = ½ lim 4⁻ⁿ h(x(2ⁿP))` is the half-abscissa normalisation used for `h` and `μ`.
  - The four Tamagawa cases (a)–(d) are exhaustive for Mordell curves. Case (d) gives
    `ĥ > (1/36) log|b| − 0.2262`.
  - Cases (a)–(c) have larger slopes and constants down to `−1.2921`. They still imply the same
    floor, because `ĥ > 0` covers every `|b|` at which `(1/36) log|b| − 0.2262 ≤ 0`. All eight
    branches are checked at the crossover `log|b| = 8.143` in `chain_check.py`.
  - With `b` the sixth-power-free part of `16d`, `|b| ≥ |d|/4`, so `μ > ℓ/36 − 0.265`. The
    report's `μ > ℓ/36 − 2` is therefore safe.
- **Sector arithmetic.** For `L ≥ 1440`: `μ > L/360 − 2 ≥ L/720` and `h ≤ 2L+2 ≤ 3L`, so
  `γ₃h/μ < 4320`. Below 1440 the claim is trivial.
- **Bézout chain.**
  - Viada's Theorem 2.2 (arXiv 1609.04615) sums over all components with no properness hypothesis.
    Its constant `C₀(d₁,d₂,m)` is the one used by the rank-two referee: at most `6,866` on the cuts
    and `13,643` for the final intersection, both below the report's `20,000`.
  - Theorem 2.3 (Zhang) has no additive term.
  - `h₂(V) ≤ 592,320·D₀`. Final value: `h₂(P) ≤ 620,108·D₀·deg B_P` and `L ≤ h₂(P)/2`.
- **Constant.** `L < 2,429,613,572,156,771,388,138,455,040,000`, exactly as printed.
  - With the published torsion input on `F` (`≤ 10.52` per factor) and exact `C₀`, the bound
    drops to `2.121·10³⁰`. So the prior torsion comparison is not load-bearing.
- **Isolation on the ordinary locus.** A positive-dimensional component through `P` inside a
  translate of dimension `h ≤ 3` is anomalous at `s = 6`: `1 > max(0, 6+h−9) = 0`.

## 3. Claim (c): trivial stabiliser and span two

**Span two forces a trivial stabiliser (report §3). Proof checked.** Let `[η]C = C` with `η ∈ μ₆`,
`η ≠ 1`.
- Abelian subvarieties of `E⁹` are images of `Z[ω]`-matrices, which commute with `[η]`. So
  `[η]A_C = A_C`, and uniqueness of the minimal translate gives `(η−1)a ∈ A_C`.
- `[η−1]` is an isogeny of `E⁹/A_C`, so `a` is torsion modulo `A_C`.
- Hence every point of `C` lies in `A_C + torsion`. Its coordinates have `Z[ω]`-rank at most
  `dim A_C`, and for rational marks the integer rank is the same (§2).
- So a curve of span two through a rank-three point has a trivial stabiliser. The same argument
  appears in the earlier attack's rank-three note; I checked it independently.

**The bound.** `C` is defined over `F_C = F₀(Q₀)`, with `F₀ = Q(E[6], μ₆)`, `[F₀:Q] ≤ 288`.
- Let `σ` fix `F_C`. Then `σ(P) = [η_σ]P` (common orbit law) and `σ(P) ∈ σ(C) = C`.
- If `η_σ ≠ 1`, then `P ∈ C ∩ [η_σ⁻¹]C`, a finite intersection of two distinct curves.
  Bézout gives `h₂(P) ≤ 2D_*H_* + C₀D_*² < 10³⁹`; scalars preserve `h₂` on the short model.
- Otherwise `P` is `F_C`-rational. A mark with `xy ≠ 0` (every physical mark) then gives a sixth
  root of `d` in `F_C`, and `μ₆ ⊂ F₀`.
- So `ℓ ≤ 6 log rd(F_C)` and `L ≤ 60 log rd(F_C) < 6·10¹⁰¹`.

**Field and curve inputs (report §2), checked.**
- *Two proper cuts.* Near a physical point, the five packet hyperplanes cut out `V` itself; this is
  the Cayley-chart argument, G1/R1 of the rank-two reviews.
  - If every packet hyperplane contained `B_P+ζ`, it would lie in `V`. That is an abelian
    translate, excluded by the packet classification.
  - After one cut, a surface through `P` contained in all hyperplanes would be a surface in `V` in
    a translate of dimension `≤ 3`. That is type `(2,2)` or `(2,3)`; both are excluded
    unconditionally.
  - Because the hyperplanes are defined over `Q`, the second hyperplane serves the whole
    Galois orbit, which gives the orbit bound `≤ deg B_P`.
- *Degree and height.* `deg C ≤ deg B_P < 10¹⁶`, and
  `h₂(C) ≤ (4·9·t + 2(5M + C₀)) deg B_P`, where `t` is the torsion height per factor.
  - The report takes `t = 6` (prior). I computed the 35 non-zero points of `E[6]` on
    `y² = x³ + 16` in PARI: their coordinates are algebraic integers and
    `max log√(1+|x|²+|y|²) < 4.131` ([`torsion_heights.out`](torsion_heights.out)).
  - My chain uses `t = 11`: `h₂(C) < 10^21.4 < 10²²`.
- *Field and discriminant.* `[F_C:Q] ≤ 288·D_*² < 10³⁵`, and samples on `t < 10⁵⁰` have
  `h₂ < 10^22.4`.
  - The primitive element is taken with a coefficient grid beyond all pairs of embeddings. The
    report again omits `Σ log|c_i|` (nit R2 of the rank-two review); it is negligible.
  - The Vandermonde estimate gives `log rd(F_C) < 10^95.9`.
- **Status.** Proved. No prior-only geometric input enters.

## 4. Claim (b): free action and Chevalley–Weil

- **Source check.** Bilu–Strambi–Surroca, *Quantitative Chevalley–Weil theorem for curves*,
  arXiv 0908.1233v4, Theorem 1.3.
  - Hypotheses: `C`, `C̃` smooth projective and absolutely irreducible over `K`; `φ` unramified;
    plane models `f(x,y)`, `f̃(x,ỹ)` with a common `x`. The models may be singular (Remark 1.2).
  - Conclusion: `∂_{K(P̃)/K(P)} ≤ 400(Ω+Ω̃) + 2Υ + 6mñ²`, with `m = deg_X f`, `n = deg_Y f`.
    `Ω`, `Ω̃` and `Υ` are exactly as in the report.
- **Application.**
  - `K = F_C`.
  - `C̃ → C̃/H_C` is étale precisely when `H_C` acts freely on `C̃`. This is the hypothesis of (b),
    not a theorem.
  - If some Galois scalar falls outside `H_C`, the point lies on `C ∩ [η]C`, handled as in §3.
    Otherwise the readings `x = u³` and `y` lie in `F_C`.
  - At non-exceptional `x` the quotient point is `F_C`-rational, and `F_C(P̃)` contains the marks,
    hence `d^{1/6}`.
  - Additivity of `∂` (BSS Prop. 2.1) gives `log rd F_C(P̃) = log rd F_C + ∂`.
  - Exceptional `x` (singular or leading-degree loss) are roots of `f_n·Res_Y(f, f_Y)`, which
    bounds `h₂(P)` directly.
  - All of this is the rank-two PART2 argument, refereed there; nothing in it depends on the rank.
- **Numbers.**

  | Quantity | Report | Recomputed (`D = 10¹⁶`, `t = 11`) | With actual `deg B_P` and `t = 5` |
  |---|---|---|---|
  | plane-model height | `10⁷⁶` | `10^72.2` | `10^68.3` |
  | `W` | `10¹²⁸` | `10^124.0` | `10^117.3` |
  | `log|d|` | `10¹²⁹` | `10^124.8` | `10^118.1` |
  | `log Z` (free) | `10¹³⁰` | `10^125.8` | `10^119.1` |
  | `log Z` (trivial stabiliser) | `10¹⁰²` | `10^97.7` | `10^92.9` |
  | `log Z` at branch or singular `x` | `10¹¹⁶` (as `h₂`) | `10^108.5` | `10^102.7` |
  | `log Z` on `C ∩ ηC` | `10³⁹` (as `h₂`) | `10^37.4` | `10^35.5` |

- **The earlier free-action theorem.** The rank-two theorem `log Z < 10⁹⁵` depends on it. The
  present rank-three bounds do not.
  - The report's §3 paragraph "Prior free directions" quotes the earlier attack's Zariski-open
    sufficient condition on directions. That statement is unreviewed and is not used for any
    number.

## 5. Claim (d): the ramified part

**Criterion (B), checked.**
- The cover `C̃ → B` is the component of the Kummer cover `δ⁶ = D` with group `H_C`. So the
  inertia at a zero of order `k` has order `6/gcd(6,k)`.
- This forces `k mod 6 ∈ {0,3}` for `|H_C| = 2`, `{0,2,4}` for `|H_C| = 3`, and any residue for
  `|H_C| = 6` (checked in the script).
- At a good prime the reduction of `c` meets at most one zero `q`. Then
  `v_p(d) = (k_q j mod 6) ≤ (k_q mod 6) j ≤ v_p(F(c))/n`.
- The product formula and `h(F(c)) ≤ mL + h(F) + log N_m` give (B).
- An `F` with non-zero restriction exists once `m/n > b/d₀`, by the Hilbert polynomial of the
  image (`B` is birational to it).
- Hence `d₀ > 10b` is the right threshold. The test is effective for a supplied curve, but no
  number is asserted, correctly.

**Weights.** Given the prior counts, `b ≤ 594, 972, 684` is right. The integer maximum `684` is
attained at `(n₂, n₃, n₆) = (65, 121, 1)`, and all three are `≡ 0 mod 6`. The counts themselves
are not reviewed (table).

**The obstruction statements of §5 are correct.**
- A non-rational root image contributes only `C ∩ [η]σ(C)`, which has bounded height.
- The integral Chevalley–Weil theorem needs `S`-integrality.
- `w⁶ = t(t−1)` at `t = p` is a valid example.
- Viada's transverse-curve theorem needs rank below span, which fails in span three.

## 6. Is the case split exhaustive?

**Yes.** Take a rank-three, large-class physical point `P` with `L ≥ 1440`.
- Either `P` is an isolated point of `V ∩ (B_P+ζ)`, which is case (a). Or a positive-dimensional
  component `Y` passes through it, inside a translate of dimension `≤ 3`.
- `Y` is not a surface or a threefold.
  - `e = h` is an abelian translate, excluded by the packet classification.
  - `(2,3)` is excluded unconditionally, in `classical/exceptional` §4, refereed in
    `reviews/exceptional/REVIEW.md`.
- So `Y` is a curve `C`. Its span is not one, since that would be an elliptic translate.
- Its stabiliser is trivial (case c), or non-trivial and free (case b), or non-trivial with a
  fixed point on `C̃` (case d). The last two force span three.
- `L < 1440`, and the classes `4, −27` (`L ≤ 10 log 27`), are trivial.

This uses neither the `(2,4)` exclusion (now refereed in `REVIEW-PART3`) nor the index-6 trimming.
The report's phrase "the exact `Z₆` description allows only physical anomalous curves of span two
or three" invokes more than is needed. That is harmless.

## 7. Findings

**(a) Clear defects.** None.

**(b) Fixable gaps (wording and labelling; no number changes).**
1. *Header and §1.* "Isolated in its minimal torsion coset" should read "an isolated point of
   `V ∩` its minimal torsion coset". This is the same repair as G3 of the rank-two review.
2. *§3, trivial-stabiliser paragraph.* State there how the exceptional points `C ∩ [η]C` are
   bounded: `h₂ < 10³⁹`, and `L ≤ h₂(P)/2 + (9/2) log 4`. At present the bound appears only in
   the next paragraph.
3. *Status line.* "Using the prior geometry and height comparisons" understates the position.
   - Claims (a)–(c) now use only published results, inputs refereed in this attack, and the
     radical-discriminant inequality, which the rank-two review re-derived.
   - The prior-only inputs that remain are the fixed-point counts and inertia patterns in §4,
     the conditional constructions in §5, and the unused "prior free directions" paragraph.
     Label those as unreviewed.
4. *§5 citation.* BSS's integral ("affine") version is Theorem 1.5 in arXiv v4; Remark 1.4 is
   about Draziotis–Poulakis. Cite "Theorems 1.3 and 1.5".
5. *§1 and §2.* Name the torsion-height input as prior, and add that it is not load-bearing:
   the published replacement for (a) is in the rank-two review, and the computed short-model
   value `< 4.14` is in this review.

**(c) Weak concerns.**
1. Philippon's Bézout and Zhang's inequality were checked as stated by Viada, not in the original
   papers. This is unchanged from the rank-two review.
2. Effectivity is in principle only. The catalogue has `< 10¹³²` entries and none is computed.
   Whether any curve satisfies the hypothesis of (b), or any ramified curve exists through a
   physical point, is unknown.
3. The README's "where a uniform bound may even fail" needs context. Report §5 says an occupied
   ramified rational conic with residue ratio `r/d₀ > 1/10` would defeat a uniform large-class
   bound. But such a conic carries infinitely many rational squares of nine distinct positive
   cubes, and none is known. I did not check the earlier "simple-prime construction" behind that
   remark.

**(d) Optional remarks.**
1. With `γ₃³ = 2`, `h ≤ 2.0014L` and `μ > L/360 − 0.27`, the method gives `L < 2.78·10²⁸` for
   (a).
2. With the actual degree bound `1.097·10¹⁵` instead of `10¹⁶`: `10^119.1` for (b) and
   `10^92.9` for (c).
3. The four cases combine into one statement (§9). That is the cleanest form for the README.

## 8. What I did not check

- The earlier attack's fixed-point counts `198, 243, 9`, the all-origin total `≤ 9`, and the
  inertia-order lists `{3,9,15}` and `{2,8,10}`. These enter only the open part (d).
- The "prior free directions" (a Zariski-open set of free integer directions). It is not used.
- The conditional "simple-prime construction" and the degree table quoted in §5.
- The local branch analysis of the earlier free-action theorem (rank two; not used here).
- Philippon III and Zhang in the original; the journal version of BSS.

## 9. Statements safe to put in the README

Replace the current "Rank 3, large class" row by:

> | I | Rank 3, large class. For primitive positive squares of nine distinct cubes whose marks span
> rank exactly three, with `log|d| ≥ (1/10) log Z`: `log Z < 2.430·10^30` if the normalised point
> is an isolated point of `V ∩` its minimal torsion coset (this contains the ordinary locus at
> index 6); `log Z < 10^102` if it lies on a curve of that intersection with trivial scalar
> stabiliser (every curve of span two is of this kind); `log Z < 10^130` if it lies on such a
> curve whose non-trivial scalar stabiliser acts freely on the normalisation (a hypothesis to be
> checked curve by curve). These cases are exhaustive apart from curves of span three whose
> stabiliser (order 2, 3 or 6) fixes a point of the normalisation; these lie in a finite,
> effectively prescribed but uncomputed catalogue (fewer than `10^132` entries), and for those
> with root degree `d₀ > 10b` a terminating per-curve test exists (no number). The rest is open |
> **Refereed** (correct; wording repairs). Uses Voutier–Yabuta, Bilu–Strambi–Surroca Thm 1.3,
> Philippon's Bézout and Zhang's inequality as stated by Viada, the exclusion of abelian
> translates and of span-three surfaces through physical points (refereed here) and the
> radical-discriminant inequality (prior, re-derived here). The earlier free-action theorem is
> not used. The thresholds `d₀ > 5940, 9720, 6840` rest on unreviewed fixed-point counts of the
> earlier attack | none in the bounds; index 6 only places the ordinary locus among isolated
> points | [`classical/rank3-effective/`](classical/rank3-effective/REPORT.md),
> [`reviews/rank3-effective/`](reviews/rank3-effective/REVIEW.md) |

Replace the "Rank 3: explicit height bound for squares" row's last sentence by:

> In the large-class range `log Z < 10^130` except on ramified curves of span three (refereed,
> [`reviews/rank3-effective/`](reviews/rank3-effective/REVIEW.md)); small classes are open.

If a one-line summary is needed elsewhere:

> Rank 3, large class: `log Z < 10^130` unless the nine marks lie on a ramified curve of span
> three from a finite uncomputed catalogue (refereed).

## 10. Reproduction

From the repository root (Python 3 standard library; PARI/GP 2.17 for the torsion check):

```sh
nice -n 19 python3 -B classical/rank3-effective/bounds.py               # author's checks; see author_bounds_replay.out
nice -n 19 python3 -B reviews/rank3-effective/chain_check.py            # independent chain; see chain_check.out
nice -n 19 gp -q reviews/rank3-effective/torsion_heights.gp < /dev/null # E[6] heights on y^2=x^3+16; see torsion_heights.out
nice -n 19 python3 -B reviews/rank2-effective/arithmetic.py            # rank-two referee's exact replay, includes rank 3 for (a)
```

All four pass. Each takes under a second.

Sources consulted at the primary text:
- Voutier–Yabuta, arXiv 1305.6560v4, §2 and Theorem 1.2 (a)–(d).
- Bilu–Strambi–Surroca, arXiv 0908.1233v4, §1 (set-up, Remark 1.2, Theorem 1.3, Theorem 1.5) and Proposition 2.1.
- Viada, arXiv 1609.04615, Theorems 2.2 and 2.3.
