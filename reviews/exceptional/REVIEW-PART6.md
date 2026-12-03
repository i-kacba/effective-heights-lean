# Referee report, part 6: review of the author's `PART5.md` (finite-place excess on span-two matching curves)

**Reviewed** (commit `cf1c99d`): [`classical/exceptional/PART5.md`](../../classical/exceptional/PART5.md) and `part5_boundary.py`. Nothing in them has changed since.

The referee is the same agent as for parts 1–5, independent of the author. My script is [`part6_checks.py`](part6_checks.py). Its output, together with the author's replay, is in [`checks-part6.out`](checks-part6.out). I ran the author's script from a private copy of the commit.

## Verdict

**No mathematical error found. The inequality is conditional on the unrefereed Explicit Habegger V (EH-V), on more of it than the report's input list says. Three wording repairs.**

The claim: in the sector `h/μ < 97`, for a physical curve component `C` of the point's minimal torsion fibre, `S + ρ < 8·10¹⁹ + 6R`. I checked the argument step by step and recomputed every constant with 50-digit logarithms. The count 2,709,504 is recomputed independently. The 512 pole supports, the Fermat counts, the formal-group facts and the isogeny counts were rechecked by my own code. The author's script passes.

- **Conditionality.** Everything is conditional on EH-V §§2–3. PART5 cites three statements from it, and uses each exactly as EH-V states it:
  - the fixed-tuple exclusion;
  - `ℓ < 5.1·10¹⁹`;
  - `F < 6·10¹²`.

  But §2 and §4 also use EH-V's spherical height bound (1), its Chow-form separation inequality (2) and the proof behind (2). Both sections extend that proof to new situations. The input list and the README must name these.
- **The residual `R` is well defined and checkable at a given point**, for a fixed procedure; the choice-free variant is also allowed. Its torsion-neighbourhood part can be removed for a whole curve by a finite computation (no filtered target on `C`). Its small-prime part cannot: at 2 and 3 (and at 7 when `v₇(d) = 1, 5`), `a_p` is bounded only by an optional test on the point itself. So "`R = 0` gives `log Z < 8.1·10²⁰`" is a correct implication whose hypothesis no current argument supplies for any curve. It should be worded that way.
- **Nothing beyond the conditional inequality is claimed.** The recorded dead end is fair.

| Item | Verdict | Level |
|---|---|---|
| §1 inputs | Used as stated. EH-V (1), (2) and its separation proof are also used | Refereed inputs, plus EH-V (unrefereed) |
| §2 `F + b_∞ < 2.1·10¹²`; `S + ρ ≤ log H < 1.3·10¹³` or `S + ρ < 5(ℓ/6+F) + 6S + 6` | **Correct** | Written proof, checked; conditional on EH-V (1), (2) |
| §3 pole support is a nonempty matching | **Correct** | Written proof, checked; uses `O⁹ ∉ C` (EH-V) |
| §3 phase filter (matched rows unequal, proportional, independent of `A_e`) | **Correct** | Written proof, checked; uses `O⁹ ∉ C` |
| §3 target sets have `N(δ)` torsion points; `|𝒯(A,τ)| ≤ 2,709,504` | **Correct** | Written proof; count recomputed, isogeny counts brute-forced |
| §3 unit `δ` excluded at a pole | **Correct** for primary offsets | Conditional on the fixed-tuple exclusion |
| §4 separation from a missed target, `< 2.1·10¹²` | **Correct** | New written extension of EH-V (2), checked |
| §4 local normalization, admissible primes, `p = 5` isometry | **Correct** | Written proof; series and valuations recomputed |
| §4 packet spread, matching depth, determinants, local lifting | **Correct**; every non-`R` contribution is bounded | Written proof, checked |
| §5 `S < R + 5.7·10¹⁸`, `S + ρ < 8·10¹⁹ + 6R`, `log Z < 8.1·10²⁰` at `R = 0` | **Correct arithmetic** | Exact; recomputed: `5.6007·10¹⁸`, `7.670·10¹⁹`, `7.965·10²⁰` |
| §5 definition of `R` | **Precise** (procedure-dependent, or the choice-free variant) | — |
| Dead end | **Fairly stated** | — |

## 1. Inputs and their status

**Refereed inputs, as used.**
- The height identity `log H = ℓ/6 + F + S + ρ` and the local formula `S = 1_{2|s} log 2 + Σ_p a_p log p` (max over the chosen packet minus min over all nine): Programme B I review, "Scale formula".
- `h ≤ log H + 0.635`: Programme B I review.
- `log Z ≤ 9h + 7`: consistent with the refereed root transfer `log Z ≤ ĥ_M + 3 log 3 + 4 log 2`, with `ĥ_M` at most nine mark heights.
- Programme B II: the word bound `≤ 7q`, the spread constant `log(2058q³)` and the real propagation.
- Torsion-point height `< 81`: EH Part 4 review.
- `|A_ij| ≤ 11`, `S ≤ 254,042`, `deg_L C ≤ 508,084`: my part-5 report.

**Unrefereed inputs (EH-V).** Each is used exactly as EH-V states it.
- **Fixed-tuple exclusion.** `C ∩ (E[2]⁹ ∪ {O,T,−T}⁹) = ∅` for `C` through a physical rank-two point in its minimal torsion translate (EH-V §2).
- **Twist and depth caps.** `ℓ < 5.1·10¹⁹` and `F ≤ B_C < 6·10¹²` "on the curves" for `h/μ < 97` (EH-V §3).
- **Spherical height bound** (1): `h₂(C) ≤ (243 + 5M + 20000)·d_A` with `d_A = 18·254042`.
- **Separation** (2): `B_C = h₂(C) + 10⁶D_C`. PART5 takes `D_C = 3 deg_L C ≤ 1,524,252` (Segre degree), where EH-V uses `D_C ≤ d_A`. That is legitimate and gives `B_C < 2.07·10¹²`.

PART5 also extends the proof of (2) in two places: the archimedean proximity term `−b_∞` (§2), and separation from non-fixed torsion targets at extra cost `2D_C h(X)` (§4). Both are sound extensions, checked below, but they rest on EH-V's construction (slicing hyperplanes, nonvanishing Chow evaluation, coefficient-to-spherical comparison). **Repair:** PART5 §1 and the README row should say the result is conditional on EH-V §2 (fixed tuples) and §3 (spherical height bound and separation inequality), not only on the fixed-tuple exclusion.

**Where the fixed-tuple exclusion enters.**
1. `O⁹ ∉ C`, for the matching assertion and hence the phase filter;
2. the exclusion of unit determinants at a pole (primary offset menu);
3. `X ∉ C` at primes dividing the twist class (inertia);
4. through EH-V, the bounds on `ℓ` and `F`.

## 2. §2: the real term

- **Proximity.** If `b_∞ ≥ 1` then `|x_i| ≥ 16^{1/3}e^{2b_∞}`. The bound `|x/y|, |1/y| ≤ 0.64e^{−b_∞}` follows from `|y|² ≥ |x|³ − 16`, so every non-all-`y` Segre coordinate is at most `2e^{−b_∞}`. All archimedean conjugates have the same sizes, since only `d^{1/3}` and `d^{1/2}` change by roots of unity.
- **Chow evaluation.** The hyperplanes through `O⁹` have zero all-`y` coefficient. Adjusting that coefficient by at most `2MD_C e^{−b_∞}` makes them pass through `Z`. Telescoping over at most `(M+1)^{2D_C}` monomials gives the displayed estimate. Its constant is `2D_C log(2MD_C(M+1)) + log(2D_C) < 70D_C < 200D_C`, so it fits inside EH-V's `10⁶D_C`.
- **Assembly.** With the common-depth finite part, `F + b_∞ ≤ h₂(C) + 10⁶D_C = 2.0668·10¹²` (recomputed).
- **Real propagation.** Programme B II's two-step estimate is `b_∞ ≥ ρ − (2/3) log H − (log 2 + 2 log 16)/6`. Under `ρ ≥ (5/6) log H + 1`:
  - the first application's hypothesis holds for every `H`, with margin `0.19`;
  - it gives `b_∞ ≥ (1/6) log H − 0.0397`;
  - hence `log H < 6(2.0668·10¹² + 0.04) = 1.240·10¹³`, and `S + ρ ≤ log H` because `ℓ, F ≥ 0`.
- **Complementary range.** `ρ < (5/6) log H + 1` with the identity gives `S + ρ < 5(ℓ/6 + F) + 6S + 6`. Correct.

## 3. §§3–4: finite places

### (a) Poles on the curve (§3)

**Matching assertion.**
- Two poles in a packet are impossible by the ordinate equation.
- **One-pole packet.** The finite arms are opposite. The pair log equals a unit times the matched log, because `d log r/dz = −24/x(P₀) ≠ 0` (reflected oddness). It equals `−log r(Z_e) = 8z_e³ + …`, so the matched order is `3·ord(z_e)`. Both matched rows therefore kill `v` and are independent of `A_e`, which puts `v ∈ P¹(Q(ω))`. The flex case goes through `g(t) = t^{−3}u(t³)`.
- **Three-pole packet.** Three strong readings satisfy the Fermat cubic. The Fermat curve has only its nine flexes over `Q(ω)`: rank 0 by the CM argument; `#E(F₇) = #E(F₁₃) = 9`, recomputed projectively with 7, 13 split. So `v ∉ P¹(Q(ω))`, and a full packet forces the full array, which is `O⁹`. Correct, given `O⁹ ∉ C`.

**Phase filter.** The pair Cayley product `r(P₁)r(P₂) = r(U)((b'+4)/(b'−4))³` checks: evaluate the monic intersection cubic at the abscissae where the chord has ordinate `∓4`. As the point tends to the pole, the chord tends to the vertical through the opposite pair and the intercept tends to infinity, also at flexes since `n < n + 3·ord(z_e)`. The cube-root ratio is therefore identically 1. Equal rows would then give one chord and coinciding ordinate pairs across the cross, contradicting the refereed opposite-arm inequality.

The argument also excludes rows equal up to a cube root of unity: rotate both arms of one pair, which preserves ordinates and `r`. The script tests only exact equality, which errs on the safe side.

**Lattice witness.** My own implementation finds no admissible phase pair at any of the nine centres, **with or without** the unit-determinant test. So this exclusion needs only `O⁹ ∉ C`, not the unit exclusion.

**Targets.** With `δ = p_eb + ζp_ec`, `|δ| ≤ 224`, and the target set is the fibre of an isogeny of `E²` of degree `N(δ)`, killed by `6N(δ)`. I brute-forced kernel sizes over `F₇₂₇` for seven Eisenstein matrices with `det | 6`: all equal `N(det)`. The count is `54·224² = 2,709,504`. For the PART4 witness the actual `ΣN(δ)` is 50,730.

The unit exclusion is correct: in the primary menu `[−1]` or `[ω]` fixes the lift `τ`, hence the unique target, which is then a fixed tuple.

### (b) Local bounds (§4)

- **Separation from a missed target.** The hyperplanes through `X` built from `X_q Y_i − X_i Y_q` with coefficients in `[0, D_C]` give `|u(Z)|_v ≤ ‖Z∧X‖_v` at finite places. Projective homogeneity at archimedean places costs `2D_C h(X)` with `h(X) < 81`. Total `2.0671·10¹²` (recomputed). The coefficient-height comparison and the nonvanishing of `β` are EH-V's.
- **Normalization.** `k_i = j_i + v_p(d)/6` when `j_i > 0`, and `k_i ≤ v_p(d)/6` otherwise, so `a_p ≤ max k − min k`.
- **Admissible primes.** The ramification index is `6/gcd(6, v_p(d))`. The isometry needs depth `> 1/(p−1)`: this holds for `p ≥ 11`, and for `p = 7` exactly when `e ≤ 3`, i.e. `v₇(d) ∉ {1, 5}`.
- **`p = 5`.** I computed the formal group of `y² = x³ + 16` to order 43:
  - `y = −t⁻³(1 + O(t⁶))` with integral coefficients in powers of `t⁶`;
  - the invariant differential is integral;
  - the logarithm has only exponents `1 mod 6`;
  - every term gains strictly over `t` at depth `≥ 1/6` for `p = 5`;
  - at `p = 7` the `t⁷` term does not gain, which is why `p = 7` with `e = 6` is excluded.
- **Packet spread.** For a three-pole packet:
  - the depths are `(k, k, k+x)`, from the unique most singular term;
  - `v(t_a + ζt_b) = k + 3x`, because the three factors of `t_a³ + t_b³` are distinct for `p ≠ 3`;
  - inversion is `t ↦ −t` on this model, so the formal sum factors through `t_a + ζt_b`;
  - the word relation gives `v(n_a − ζ⁻¹n_b) ≥ x`, or `v(n_c) ≥ 2x` when that coefficient vanishes.

  The per-incidence cost `log(2058·97³) = log(6·679³)` is Programme B II's constant, and `M₀ = 384.37`. The norm argument covers fractional depths.
- **Supports.** The 50 supports without a two-pole packet are:
  - matchings of size 0–3: 1, 9, 18, 6;
  - one full packet: 6;
  - a row plus a column: 9;
  - the full array: 1.

  My classification is written independently of the script. Gaps inside a support cost at most two spreads.
- **Matching depth.** At a one-pole packet, `v(y_b + y_c) ≥ 3i` from `y_e(y_b+y_c) + y_by_c + 16 = 0`. Since `dy/ω = 3x²` is a unit for nonflex reductions, this transfers to the formal difference, two-torsion reductions included. Flex reductions go through `g`. The matched word has a nonzero label, otherwise `Z_e = O` at the physical point.
- **Determinants.** For independent matched words, `[6λ]Z_e = [6α']W₁ + [6β']W₂` gives `2x ≤ v(λ)`, with `|λ| ≤ 448` and 81 choices. For a proportional word, `2x ≤ v(c₀)` with `|c₀| ≤ 22`.
- **Local lifting.** Otherwise the correction `M⁻¹(log Z_e, log W)` has depth `≥ x − v(δ) > 0`. It exponentiates on the formal group, so the lifted torsion `X` lies in `𝒯(A,τ)`, congruent to depth `x − v(δ)`, with the same support (torsion-free formal group). `X ∉ C` when the support has a full packet (§3), and when `p | d`, because the inertia scalar fixes `X`, a fixed tuple (EH-V).

**Every case outside `R` is bounded:**
- full array: spreads;
- partial support with a full packet: spreads plus `c₀`, `δ` or separation;
- matching with independent words: `λ`;
- matching with dependent words: `c₀`, or `δ` plus separation, unless `p ∤ d` and `X ∈ C`, which is `R`;
- `a_p > 0` forces a nonempty support.

The global sums overcount all choices as stated.

**Is `R` precise?** Yes, at a given point:
- **Small primes.** 2, 3, and 7 when `v₇(d) ∈ {1, 5}`. The optional test there is exact, and its charge `log(6·448²)` is valid: the worst case is `p = 7` with `log 448² = 12.21 < 14.00`.
- **Admissible primes.** The exceptional outcome is a finite local check. The choice-free variant ("include `p` if some allowed choice gives the outcome") removes any dependence on the procedure.

`R = 0` is thus checkable for a given point, but it is not a property of the curve. Its admissible-prime part vanishes for every point of `C` if no filtered target lies on `C`, a finite computation not performed. Its small-prime part depends on the point.

## 4. §5: assembly

The constants, recomputed:
- `S < 1 + M₀ + 54(log 484 + log 50176) + 81 log 448² + 3 log(6·448²) + 2,709,504·2.1·10¹² = 5.6007·10¹⁸ + R < 5.7·10¹⁸ + R`;
- `5(ℓ/6 + F) + 6S + 6 < 7.670·10¹⁹ + 6R < 8·10¹⁹ + 6R`, which also covers the range `S + ρ < 1.3·10¹³`;
- at `R = 0`: `log H < 8.85·10¹⁹`, and `log Z ≤ 9(log H + 0.635) + 7 < 7.965·10²⁰ < 8.1·10²⁰`.

Correct. The author's script checks these with power-of-two bounds on the logarithms (valid upper bounds), except the final `log Z` step, which I added.

## 5. The count and the replay

- **The author's script** passes. It is deterministic and uses no randomness and no primes. It can fail only through an arithmetic or classification regression, which its assertions would catch. Its phase filter includes the unit exclusion, which is conditional, but for the witness the result is the same without it (§3(a)).
- **The count `2,709,504 = 54·224²`, recomputed independently:**
  - the 54 (centre, packet, phase) choices are enumerated from `K₃,₃`;
  - the maximum `N(p₁ + ζp₂)` over `|p_i| ≤ 112` is `50,176`;
  - the target size `N(δ)` is confirmed by brute force on small cases.

## 6. Claims beyond the inequality, and the dead end

- **Claims.** Nothing beyond the conditional inequality is claimed. The outcome, §5 "Open" and the README row all say the unrestricted bound is open and that the surviving centres were not enumerated.
- **The dead end is fair.** Degree, genus and field-degree bounds give finiteness only through Faltings, with no effective height. Effective alternatives such as Chabauty need a Jacobian-rank input that the catalogue lacks.

## Findings

**(a) Clear defects:** none.

**(b) Fixable gaps (wording):**
1. **Inputs.** In §1 and the README row, the result depends on EH-V §§2–3: the fixed-tuple exclusion, the spherical height bound (1) and the separation inequality (2) with its proof. §§2 and 4 extend that proof. Replace "uses the fixed-tuple exclusion of EH-V" by "conditional on Explicit Habegger V §§2–3 (fixed tuples and the Chow separation inequality), not yet refereed". Mark the "Proved here" labels accordingly.
2. **`R = 0`.** Add after "when `R = 0` this gives `log Z < 8.1·10²⁰`": "`R` is a property of the point. No current argument makes it vanish, in particular at 2 and 3. Its torsion-neighbourhood part vanishes on all of `C` if no filtered target lies on `C`, which has not been computed."
3. **Lattice witness.** Optionally note that its exclusion needs only `O⁹ ∉ C`, not the unit-determinant test.

**(c) Weak concerns:**
1. **Additive-axis dictionary.** I checked the matching statement in packet order but not the packet-to-additive dictionary behind "one additive axis". The definition of `R` in §5 uses "nonempty matching support", which is what I checked.

## Statements safe to put in the README

- **Written proof, refereed here; conditional on Explicit Habegger V §§2–3 (unrefereed).**
  - **Setting.** The sector `h/μ < 97` of marked rank two, and a physical curve component `C` of the point's minimal torsion fibre with a primary torsion offset.
  - **The inequality.** `S + ρ < 8·10¹⁹ + 6R`.
  - **What `R` is.** `R` is an explicitly defined residual local mass at the point. It comes from the primes 2 and 3 (and 7 when `v₇(d) = 1, 5`), and from unramified primes where the point is close to a torsion target lying on `C`, with matching pole support and dependent matched words at a deepest pole.
  - **Targets.** There are at most 2,709,504 targets per direction and offset (count recomputed).
- **Exact arithmetic, same condition.** If `R = 0`, then `log Z < 8.1·10²⁰`. No current argument gives `R = 0` for any curve, in particular at 2 and 3.
- **Written proof, refereed here; uses only `O⁹ ∉ C` from Explicit Habegger V.** At every pole of a physical span-two curve the pole support is a nonempty matching. At each pole the two matched slope rows are unequal, proportional and independent of the pole row. In particular the PART4 lattice witness does not occur.
- **Reword before use:** "uses the fixed-tuple exclusion" should read "conditional on Explicit Habegger V §§2–3, including its separation inequality". Present "`R = 0`" as a hypothesis on the point, not a checkable curve condition.

## Not checked

- EH-V itself (assigned to another referee), including the internals of (2) that §§2 and 4 extend.
- The packet-to-additive-axis dictionary.
- The global list of surviving torsion centres (not computed by the author either).

## Reproduction

From this folder, with a Python that has SymPy (for mpmath); a local `.venv` is git-ignored. The author's script runs from a copy of `classical/exceptional`. Both take under one second.

```sh
nice -n 19 python3 -B part6_checks.py
nice -n 19 python3 -B part5_boundary.py      # author's, from a private copy
```
