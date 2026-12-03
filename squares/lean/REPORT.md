# Local height feasibility for the two marked axes

The experiment's Tau Ceti pin supplies the pole subgroups and the reduction
homomorphisms. The floor still needs a transport from the board's normalised
abscissa to these subgroups. The finite pairing can use rational valuations
of explicit chords and the real part can use the existing chord inequality.
The two estimates remain inputs to the headline theorem.

This is a source audit of the experiment's Lake manifest entry `v4.36.0` at
[`d91980bdc255e6e50506be147ad9bcb88eb9fcc0`](https://github.com/TauCetiProject/TauCeti/tree/d91980bdc255e6e50506be147ad9bcb88eb9fcc0).
Signatures below use the source's section variables and local notation. The
algebraic proofs in this change use Lean and Mathlib v4.33.1.

## What the pin supplies

For the formal-completion declarations, `A` is a Dedekind domain, `F` its
fraction field, `u : HeightOneSpectrum A`, `F_u := u.adicCompletion F`,
`O_u := u.adicCompletionIntegers F`, `m_u := IsLocalRing.maximalIdeal O_u`,
and `C : WeierstrassCurve O_u` has elliptic generic fibre. `Valued.v` is the
multiplicative valuation, so a pole has valuation greater than one. The
integral equation may be nonminimal. [Depth][depth] · [Parameter range][range] · [Kernel][kernel] · [Point map][adic]

```lean
-- WeierstrassCurve
noncomputable def formalPointHomAdicCompletion :
    FormalGroupPoint C (IsLocalRing.maximalIdeal (u.adicCompletionIntegers F)) →+
      (C.baseChange (u.adicCompletion F)).toAffine.Point

theorem valuation_xCoord_formalPoint_mul_sq {t : O_u} (ht : t ∈ m_u) (ht0 : t ≠ 0) :
    Valued.v ((C.formalPoint (K := F_u)
      (u.isAdic_maximalIdeal_adicCompletionIntegers (K := F)) ht).xCoord) *
        Valued.v (t : F_u) ^ 2 = 1

theorem exists_formalPoint_eq_of_one_lt_valuation_xCoord
    {P : (C.baseChange F_u).toAffine.Point} (hP : 1 < Valued.v (Affine.Point.xCoord P)) :
    ∃ t : O_u, ∃ ht : t ∈ m_u, C.formalPoint (K := F_u)
      (u.isAdic_maximalIdeal_adicCompletionIntegers (K := F)) ht = P

theorem range_formalPointHomAdicCompletion :
    Set.range (C.formalPointHomAdicCompletion u) =
      {P | P = 0 ∨ 1 < Valued.v (Affine.Point.xCoord P)}

noncomputable def kerReduction : AddSubgroup (C.baseChange F_u).toAffine.Point

theorem mem_kerReduction_iff {P : (C.baseChange F_u).toAffine.Point} :
    P ∈ C.kerReduction u ↔ Affine.Point.reduction Valued.v P = ⟦![0, 1, 0]⟧

theorem range_formalPointHomAdicCompletion_eq_kerReduction :
    (C.formalPointHomAdicCompletion u).range = C.kerReduction u

noncomputable def formalPointAddEquivKerReduction :
    FormalGroupPoint C m_u ≃+ C.kerReduction u

noncomputable def formalPointFiltration (k : ℕ) : AddSubgroup (C.baseChange F_u).toAffine.Point

theorem mem_formalPointFiltration_iff (k : ℕ) (P : (C.baseChange F_u).toAffine.Point) :
    P ∈ C.formalPointFiltration u k ↔
      ∃ t : FormalGroupPoint C m_u, (t : O_u) ∈ m_u ^ k ∧
        C.formalPointHomAdicCompletion u t = P

theorem mem_formalPointFiltration_iff_valuation_xCoord {k : ℕ} (hk : k ≠ 0)
    {P : (C.baseChange F_u).toAffine.Point} :
    P ∈ C.formalPointFiltration u k ↔
      P = 0 ∨ exp (k : ℤ) ^ 2 ≤ Valued.v (Affine.Point.xCoord P)

theorem formalPointFiltration_one : C.formalPointFiltration u 1 = C.kerReduction u

theorem map_nsmul_formalPointFiltration {n e k : ℕ}
    (hn : Ideal.span {(n : O_u)} = m_u ^ e) (hek : e < k) :
    (C.formalPointFiltration u k).map (nsmulAddMonoidHom n) =
      C.formalPointFiltration u (k + e)

theorem nsmul_formalPointFiltration_injective {n e k : ℕ}
    (hn : Ideal.span {(n : O_u)} = m_u ^ e) (hek : e < k) :
    Function.Injective (fun P : C.formalPointFiltration u k ↦ n • P)
```

Over the complete adic coefficient ring `O` with field of coordinates `K`,
these declarations recover the parameter and control addition. The inverse
specialises to `−t` on our short equation. First-order congruence controls
distinct depths, but the valuation of `F(t₁,t₂)` when `t₁+t₂` nearly cancels
would require the unit-factor identity in Lemma 2.1, or a separate proof via
the chord formulas below. [Coordinates][parameter] · [Inverse][inverse] · [Pair evaluation][paireval]

```lean
-- WeierstrassCurve
theorem neg_xCoord_div_yCoord_formalPoint {I : Ideal O} (hI : IsAdic I) {t : O} (ht : t ∈ I) :
    -(W.formalPoint (K := K) hI ht).xCoord / (W.formalPoint (K := K) hI ht).yCoord =
      algebraMap O K t

theorem formalInverseDenomEval_eq {t : O} (ht : PowerSeries.HasEval t) :
    W.formalInverseDenomEval t = 1 - W.a₁ * t - W.a₃ * W.formalWEval t

theorem formalInverseEval_mul_formalInverseDenomEval {t : O} (ht : PowerSeries.HasEval t) :
    W.formalInverseEval t * W.formalInverseDenomEval t = -t

theorem formalAddEval_formalInverseEval {t : O} (ht : PowerSeries.HasEval t) :
    W.formalAddEval t (W.formalInverseEval t) = 0

theorem formalAddEval_sub_add_mem {I : Ideal O} (hI : IsAdic I) {k : ℕ} {t₁ t₂ : O}
    (hk₁ : t₁ ∈ I ^ k) (hk₂ : t₂ ∈ I ^ k) :
    W.formalAddEval t₁ t₂ - (t₁ + t₂) ∈ I ^ (2 * k)
```

Reduction works over a valued field `F` with valuation `v`, `[DecidableEq F]`
and `[IsIntegral v.valuationSubring W]` for `W : Affine F`. For the two
homomorphisms the source also has decidable equality on the residue field.
The last two declarations are in `WeierstrassCurve.Affine.Point` and require
`[(integralModel v.valuationSubring W).IsElliptic]`. The nonsingular-reduction
subgroup and its homomorphism are available on a bad integral model as well.
The variable change in `WeierstrassCurve.Affine.Point.addEquivVariableChange`
is an additive equivalence `(C • W).toAffine.Point ≃+ W.toAffine.Point` for
an affine-model change, with coordinate formula `(u²x+r,u³y+u²sx+t)`.
[General reduction][nsred] · [Good reduction][good] · [Variable change][change]

```lean
-- WeierstrassCurve.Affine
noncomputable def nonsingularReduction : AddSubgroup W.Point

theorem some_mem_nonsingularReduction_iff {x y : F} (h : W.Nonsingular x y) (hx : v x ≤ 1) :
    Point.some x y h ∈ W.nonsingularReduction v ↔
      ((integralModel v.valuationSubring W).map (residue v.valuationSubring)).toAffine.Nonsingular
        (residue _ ⟨x, (v.mem_valuationSubring_iff x).mpr hx⟩)
        (residue _ ⟨y, (v.mem_valuationSubring_iff y).mpr
          (valuation_y_le_one_of_valuation_x_le_one v h.left hx)⟩)

theorem mem_nonsingularReduction_of_one_lt {P : W.Point} (hP : 1 < v P.xCoord) :
    P ∈ W.nonsingularReduction v

noncomputable def nonsingularReductionHom :
    W.nonsingularReduction v →+
      ((integralModel v.valuationSubring W).map (residue v.valuationSubring)).toAffine.Point

theorem nonsingularReductionHom_eq_zero_iff (P : W.nonsingularReduction v) :
    W.nonsingularReductionHom v P = 0 ↔ (P : W.Point) = 0 ∨ 1 < v (P : W.Point).xCoord

-- WeierstrassCurve.Affine.Point, at good reduction
noncomputable def reductionHom :
    W.Point →+
      ((integralModel v.valuationSubring W).map (residue v.valuationSubring)).toAffine.Point

theorem reductionHom_eq_zero_iff (P : W.Point) :
    reductionHom v P = 0 ↔ P = 0 ∨ 1 < v P.xCoord
```

`WeierstrassCurve.Affine.valuation_y_sq_eq_valuation_x_cube` gives
`v y ^ 2 = v x ^ 3` from `hxy : W.Equation x y` and `1 < v x` on an integral
model. `valuation_y_le_one_of_valuation_x_le_one` gives `v y ≤ 1` from the
same equation and `v x ≤ 1`. These statements use the same valuation
convention as reduction. [Valuation integrality][integral]

The global height and pairing declarations use `[AdmissibleAbsValues F]`
and `[DecidableEq F]`. Tau Ceti uses the full naive abscissa scale, so both
`Point.canonicalHeight` and `neronTatePairing` are halved for the squares
proof. The only quantitative comparison below is an existential error
constant for each model. I found no local canonical-height or local
pairing decomposition or explicit lower bound in terms of a pole divisor
in the canonical-height, Mordell–Weil, formal-point or reduction sources.
The decomposition needed here is of the rational **naive** height, since the
board proof already has the double correction from telescoping. [Canonical height][height] · [Gram][gram] · [Regulator][regulator] · [Isogenies][isogeny]

```lean
-- WeierstrassCurve.Affine
theorem Point.tendsto_naiveHeight_two_pow_nsmul_div_four_pow [W.toAffine.IsElliptic] (P : W.Point) :
    Tendsto (fun n : ℕ ↦ ((2 ^ n) • P).naiveHeight / 4 ^ n) atTop (𝓝 P.canonicalHeight)

theorem Point.abs_canonicalHeight_sub_naiveHeight_le [W.toAffine.IsElliptic] :
    ∃ D, ∀ P : W.Point, |P.canonicalHeight - P.naiveHeight| ≤ D

theorem Point.canonicalHeight_nonneg [W.toAffine.IsElliptic] (P : W.Point) :
    0 ≤ P.canonicalHeight

theorem Point.canonicalHeight_eq_zero_iff_isOfFinAddOrder [W.toAffine.IsElliptic]
    [Northcott (Point.canonicalHeight (W := W))] (P : W.Point) :
    P.canonicalHeight = 0 ↔ IsOfFinAddOrder P

noncomputable def canonicalHeightQuadratic [W.toAffine.IsElliptic] : QuadraticMap ℤ W.Point ℝ
noncomputable def neronTatePairing [W.toAffine.IsElliptic] : LinearMap.BilinMap ℤ W.Point ℝ

theorem neronTatePairing_apply [W.toAffine.IsElliptic] (P Q : W.Point) :
    neronTatePairing W P Q = ((P + Q).canonicalHeight - P.canonicalHeight - Q.canonicalHeight) / 2

theorem neronTatePairing_self [W.toAffine.IsElliptic] (P : W.Point) :
    neronTatePairing W P P = P.canonicalHeight

theorem posDef_neronTateGramMatrix [W.toAffine.IsElliptic]
    [Northcott (Point.canonicalHeight (W := W))] {ι : Type*} [Finite ι]
    (b : Module.Basis ι ℤ (PointModTorsion W)) : (neronTateGramMatrix W b).PosDef

theorem regulator_pos [W.toAffine.IsElliptic] [Module.Finite ℤ (PointModTorsion W)]
    [Northcott (Point.canonicalHeight (W := W))] : 0 < regulator W

-- TauCeti.Isogeny.Hom
theorem canonicalHeight_pointMap (f : Hom W₁ W₂) (P : W₁.Point) :
    (f.pointMap P).canonicalHeight = f.degree * P.canonicalHeight

theorem neronTatePairing_pointMap (f : Hom W₁ W₂) (P Q : W₁.Point) :
    neronTatePairing W₂ (f.pointMap P) (f.pointMap Q) = f.degree * neronTatePairing W₁ P Q
```

## Coverage of the rewritten proof

| Rewritten result | Tau Ceti v4.36.0 coverage | Project status |
| --- | --- | --- |
| 2.1, parameter law and filtration | Partial. Exact parameter and subgroup, inverse, first-order congruence. A separate unit-factor argument gives the exact valuations of the sum and difference near cancellation. | For the floor, use a reduction cut on a scaled rational model. For the pairing, use the rational chords. |
| 2.2(1), depth subgroups | Covers the integer filtration on the integral completion model directly. | Identifying the board depth and pulling back the subgroup is pending. |
| 2.2(2–3), equal poles and integral chords | Partial. Valuation and parameter API for poles, group law for chords. | The exact mark formulas used by the rational proof are in `BoardChord`. |
| 2.2(4), pole plus integral at odd primes | Covers the good-reduction homomorphism and its kernel after transport. | The difference/product argument for case 4.2(b) also handles this case directly. |
| 3.1, exact reduced duplication | Partial. Ordinary multiplication and height estimates, without the board's gcd and dyadic orbit. | The existing duplication algebra proves the homogeneous map, cancellation and parity. |
| 3.2 and Corollary 3.3 | Partial. Doubling limit, comparison with unspecified constant, torsion criterion. Exact correction and floor come from this project's telescoping. | `IsDoublingHeight.double_comparison` and `double_floor`, and the closure of doubles in `AxisDenominators`. |
| 3.4, both diagonals | No direct library bound with the required constants. | Already derived in `BoardMarkHeight`. |
| 3.5(1), common depth | No board-specific result. | `dvd_commonDenominator_iff` identifies the denominator of the depth term by divisibility. Log factorisation expresses the corresponding finite mass. |
| 3.5(2), lattice floor | Partial. Depth cuts and reduction subgroups. Positivity on the torsion quotient gives no estimate in terms of this board's depth. | `height_floor_of_commonDenominator_dvd` reduces `lower` to propagation of the denominator divisor. |
| 3.6, trace and crossing | No board-specific result. | Already derived in `BoardHeightBounds` and the existing step bounds. |
| 4.1, polar decomposition | Partial. Polarisation directly after scaling. | Use `RationalHeightPlaces` for the naive decomposition and the existing uniform correction. Pairing assembly is pending. |
| 4.2, odd primes | No primewise identity for these marks. | Chord product, difference and reduced denominator support are proved. The valuation cases are pending. |
| 4.3, the prime 2 | No mark-specific dyadic correction. | The same chord identities apply at 2. The valuation calculation is pending. |
| 4.4, finite mass | No board-specific result. | Follows from 3.5(1), 4.2 and 4.3 by summing finite factorizations. |
| 4.5, real term | No real constant for this board. | `real_chord_log_bound` proves the log ratio bound from the two numerators. The board-specific assembly is pending. |
| 4.6, pairing bound | No coupled bound. | Sum the finite and real bounds and the telescope error. |

## Implementation order and size

Estimates are for additional Lean proof lines. The main cost uncertainty is
valuation transport and the residue computation, especially the zero branch
of the valuation and characteristic 2.

| Order | Lemmas or adapter | Estimated additional lines | Toolchain |
| --- | --- | ---: | --- |
| 1 | Express each mark and each chord over its integer denominator, identify the common mark denominator, and separate finite and real naive heights. | Implemented in this change | 4.33.1 |
| 2, `lower` | For `p` and positive integer pole order `k`, pick `s` with `t = vₚ(D)−k−2s` in `{-1,0}`. Scale `(x,y)` to `(x/p^(2s),y/p^(3s))`, with integral model parameter `D/p^(2s)`. Match the rational valuation, and pull back the pole subgroup if `t = −1` or the nonsingular-reduction subgroup if `t = 0`. | 180–300 | 4.36.0 and Tau Ceti for subgroup and point-change API. Integer scaling arithmetic can be done at 4.33.1. |
| 3, `lower` | Refine the cut lemma to denominator prime-power divisibility, use generation by the marks, combine prime powers, and apply `height_floor_of_commonDenominator_dvd`. | 45–85 | 4.33.1 with the abstract cut lemma. Concrete cut adapter uses step 2. |
| 4, `offDiagonal` | Prove rational valuation lemmas for the product and difference of the two chord abscissae. At unequal valuations, the difference has the smaller valuation. Treat primes dividing both steps, including 2, and primes dividing `D` only. | 170–290 | 4.33.1 |
| 5, `offDiagonal` | For odd primes dividing only `S`, apply the integral chord formula to `u∓v`, factor their product with `short_ordinate_difference`, and prove the three comparisons of `vₚ(m(m−D)(m+D))` against `vₚ(S)`. Treat zero slope separately. Use denominator support at the other primes. | 170–300 | 4.33.1 |
| 6, `offDiagonal` | Sum the absolute finite terms using the opposite-axis common denominator. Identify the real term with the chord log ratio, prove `X(P±Q) ≥ 1` from duplication and the real curve equation, and combine the bounds with `double_comparison` in the polar identity. | 130–220 | 4.33.1 with `IsDoublingHeight`; the concrete canonical-height bridge uses 4.36.0. |

For step 2, the positive depth cut is `0` together with finite points with
`vₚ(X) ≤ −k`, with `vₚ(0) = ∞`. After rescaling, the cut is exactly a pole
when the new threshold `t` is `−1`. At `t = 0` the new parameter has valuation
`k > 0`, so the reduced affine equation is `y² = x³`. Its sole affine
singular point is `(0,0)` in every characteristic, including 2 and 3.
Thus nonsingular reduction is precisely the union of infinity, poles and
points with a unit abscissa. This route uses the rational valuation ring
for `Rat.padicValuation p`, whose value at a nonzero `x` is
`exp (−padicValRat p x)`. A direct transcription of Lemma
2.2(1) could instead use `formalPointFiltration` over a place above `p` in
`ℚ(√D)`, with the threshold multiplied by the ramification index. Its
field, place, valuation and point transports are additional work.
[Mathlib rational p-adic valuation](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/NumberTheory/Padics/PadicNumbers.lean#L68-L84)

For step 4, with unscaled mark data `a,b,u,v` and `s' = vₚ(a−b)`, the
identities give

```
X₊ * X₋ = ((a*b + D²)/(D*(a-b)))²
X₋ - X₊ = 4*u*v/(D*(a-b)²)
```

When `p` divides both steps all four mark coordinates are units, so the
product and difference have valuations `−2(d+s')` and
`2 vₚ(2)−d−2s'`, with `d = vₚ(D)`. The difference valuation is strictly
below half the product valuation. It is the smaller abscissa valuation,
and subtraction then recovers the other one. At 2, the resulting absolute
difference of pole depths is `s'−2`. If `p` divides only `D`, then `s'=0`,
and the ordinate equation gives the valuation of the difference from the
one possible nonunit middle. Comparing with the product valuation gives
equal shallower poles or integral sums, as required in case 4.2(b). No
formal-series cancellation lemma is needed by this route.

## Verification

All three standalone algebra modules passed Lean 4.33.1. The maximum measured
RSS was 1,381,156 KiB. The new axiom audits use only `propext`,
`Classical.choice` and `Quot.sound`. The upstream statements were inspected
in source. The transport in step 2 and the board valuation cases in steps
4–5 are implementation plans. [Reproduction and axiom audit](README.md#reproduction)

[depth]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/AlgebraicGeometry/EllipticCurve/FormalGroup/Point/Depth.lean#L64-L199
[range]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/AlgebraicGeometry/EllipticCurve/FormalGroup/Point/Range.lean#L65-L168
[kernel]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/AlgebraicGeometry/EllipticCurve/FormalGroup/Point/KerReduction.lean#L62-L104
[adic]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/AlgebraicGeometry/EllipticCurve/FormalGroup/Point/AdicCompletion.lean#L253-L288
[parameter]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/AlgebraicGeometry/EllipticCurve/FormalGroup/Point/Basic.lean#L205-L219
[inverse]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/AlgebraicGeometry/EllipticCurve/FormalGroup/Eval.lean#L306-L326
[paireval]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/AlgebraicGeometry/EllipticCurve/FormalGroup/PairEval.lean#L405-L447
[nsred]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/AlgebraicGeometry/EllipticCurve/Affine/Point/NonsingularReduction.lean#L135-L341
[good]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/AlgebraicGeometry/EllipticCurve/Affine/Point/GoodReduction.lean#L95-L143
[change]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/AlgebraicGeometry/EllipticCurve/Affine/Point/VariableChange.lean#L184-L229
[integral]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/AlgebraicGeometry/EllipticCurve/Affine/ValuationIntegrality.lean#L266-L352
[height]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/AlgebraicGeometry/EllipticCurve/CanonicalHeight/Basic.lean#L162-L433
[gram]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/AlgebraicGeometry/EllipticCurve/MordellWeil/PointModTorsion/Basic.lean#L180-L193
[regulator]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/AlgebraicGeometry/EllipticCurve/MordellWeil/Regulator/Basic.lean#L91-L127
[isogeny]: https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/AlgebraicGeometry/EllipticCurve/CanonicalHeight/Isogeny.lean#L113-L137
