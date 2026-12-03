import EffectiveHeights.RankOne.SmallElimination
import EffectiveHeights.RankOne.ResidueTable

/-! The normalized rational word is interpreted by the affine point law. -/

namespace EffectiveHeights.RankOne.Sieve

open ClearedReduction
open SmallShifted (ShiftedNormalization parameterValue coefficient translate xMultiple yMultiple
  Scaling scaled_multiple twoAbscissa twoOffset threeOffset scale_two_point scale_three_point)

theorem normalized_rational_ordinate {order : ℕ} (ho : order=2 ∨ order=3)
    {L : Line} {P : CyclicPresentation L} (N : ShiftedNormalization order P)
    (G : ShiftedSeeds order N.q) (i : Fin 3) :
    affineOrdinate (P.word.entry i • G.generator + N.offsetIndex i • G.torsion) =
      some (translate order N.q (xMultiple order N.q (P.word.entry i))
          (yMultiple order N.q (P.word.entry i)) (N.offsetIndex i)) := by
  let q := N.q
  let n := P.word.entry i
  let j := N.offsetIndex i
  let t := parameterValue order q
  let k := seedCoefficient order q
  let x := (generatorXY order q).1
  let y := (generatorXY order q).2
  have ht : seedParameter order q = t := by
    by_cases h : order=2 <;> simp [t,seedParameter,parameterValue,h,pow_two]
  have hx : x = t*(t+1) := by simp [x,generatorXY,ht]
  have hy : y = t*(t+1)^2 := by simp [y,generatorXY,ht]
  have hk : k = t^2*(t+1)^3 := by simp [k,seedCoefficient,ht]
  have h₀ : t ≠ 0 := N.param_ne_zero
  have h₁ : t+1 ≠ 0 := N.param_ne_neg_one
  have hk₀ : k ≠ 0 := by rw [hk]; exact mul_ne_zero (pow_ne_zero _ h₀) (pow_ne_zero _ h₁)
  have htval : x^3/k = t := by rw [hx,hk]; field_simp [h₀,h₁]
  let S : Scaling order q x y k := ⟨1,by norm_num,by simpa only [one_pow,one_mul] using hx,
    by simpa only [one_pow,one_mul] using hy,
    by simpa only [one_pow,one_mul,SmallShifted.eval_coefficient] using hk,htval⟩
  have hxy : (mordell k).Nonsingular x y := G.generatorSmooth
  have har : ∀ a, 0 < a → (PureMultiples.ratios (x^3/k) a).1 ≠ 1 := by
    intro a ha
    rw [htval,← ratios_agree]
    exact N.ratios_regular a ha
  have hG : PureMultiples.InfiniteOrder (WeierstrassCurve.Affine.Point.some x y hxy) :=
    PureMultiples.infiniteOrder_of_regular_ratios hk₀ hxy
      (by rw [hx]; exact mul_ne_zero h₀ h₁)
      (by rw [hy]; exact mul_ne_zero h₀ (pow_ne_zero _ h₁)) har
  have hn : n ≠ 0 := SmallShifted.index_ne_zero P i
  obtain ⟨X,Y,hXY,hM,hX,hY,hX',hY'⟩ := scaled_multiple S hk₀ hxy hG hn
  change n • G.generator = shortPoint k hk₀ X Y hXY at hM
  have hXd : X = xMultiple order q n := by simpa [S] using hX'
  have hYd : Y = yMultiple order q n := by simpa [S] using hY'
  have hJ : j < order := N.offsetIndex_lt i
  have htors := torsion_seed_order ho G (by norm_num : (2 : ℚ) ≠ 0) hk₀
  have hsum : n • G.generator + j • G.torsion ≠ 0 := by
    intro hzero
    have H := congrArg (fun Q : (shortCurve 0 k).Point => order • Q) hzero
    simp only [nsmul_add,nsmul_zero] at H
    rw [smul_smul,Nat.mul_comm order j,← smul_smul,htors,nsmul_zero,add_zero] at H
    exact SmallShifted.infinite_zsmul hG hn _ (by omega) H
  have hOrd (A : (mordell k).Point) (hA : A ≠ 0) :
      affineOrdinate A = some (PureMultiples.ordinate A) := by
    cases A
    · exact (hA rfl).elim
    · rfl
  change affineOrdinate (n • G.generator+j • G.torsion) =
    some (translate order q (xMultiple order q n) (yMultiple order q n) j)
  rw [hOrd _ hsum,hM,← hXd,← hYd]
  congr 1
  rcases ho with rfl | rfl
  · let e := twoAbscissa q
    have he : e^3 = -k := by simp [e,t,k,twoAbscissa,seedCoefficient,seedParameter,parameterValue]; ring
    have hTd : (G.torsion : MordellPoint k) =
        shortPoint k hk₀ e 0 (by linarith only [he]) := rfl
    have hT : j • (G.torsion : MordellPoint k) = twoOffset hk₀ e he j := by
      rcases (show j = 0 ∨ j = 1 by omega) with hz | ho
      · rw [hz,zero_nsmul]
        rfl
      · rw [ho,one_nsmul]
        exact hTd
    rw [hT]
    have H := (scale_two_point S hk₀ he (by simp only [S,one_pow,one_mul]; rfl) hXY hY j).2
    simp only [S,one_pow,one_mul] at H
    exact H
  · let m := t*q^3
    have hm : m^2 = k := by simp [m,t,k,seedCoefficient,seedParameter,parameterValue]; ring
    let T : MordellPoint k := G.torsion
    have hTd : T = shortPoint k hk₀ 0 m (by simpa using hm) := by
      change WeierstrassCurve.Affine.Point.some 0 (seedParameter 3 q*q^3) G.torsionSmooth = _
      unfold shortPoint
      simp only [ht]; rfl
    have hT' : (2 : ℕ) • T = -T :=
      eq_neg_of_add_eq_zero_left ((succ_nsmul T 2).symm.trans htors)
    have hT : j • T = threeOffset hk₀ m hm j := by
      rcases (show j=0 ∨ j=1 ∨ j=2 by omega) with hz | ho | hd
      · rw [hz,zero_nsmul]
        rfl
      · rw [ho,one_nsmul]
        exact hTd
      · rw [hd,hT',hTd]
        change -shortPoint k hk₀ 0 m (by simpa using hm) =
          shortPoint k hk₀ 0 (-m) (by simpa using hm)
        unfold shortPoint
        rw [WeierstrassCurve.Affine.Point.neg_some]
        simp [mordell,WeierstrassCurve.Affine.negY]; rfl
    change PureMultiples.ordinate (shortPoint k hk₀ X Y hXY + j • T) = _
    rw [hT]
    have H := (scale_three_point S hk₀ hm (by simp [S,m,t]) hXY hX j).2
    simp only [S,one_pow,one_mul] at H
    exact H

#print axioms normalized_rational_ordinate

end EffectiveHeights.RankOne.Sieve
