import MordellCanonicalHeight

/-! The packet height hypotheses and their consequences for the index word. -/

namespace EffectiveHeights.RankOne

/-- Replacing the positive generator height by its floor gives integer bounds. -/
theorem integer_upper {u : ℤ} {g : ℝ} (hg : 37 / 500 ≤ g)
    (hu : (u : ℝ) * g ≤ 1897672 / 1000000) : u ≤ 25 := by
  by_contra! h
  have h26 : (26 : ℝ) ≤ (u : ℝ) := by exact_mod_cast (show 26 ≤ u by omega)
  nlinarith [mul_nonneg (sub_nonneg.mpr h26) (show 0 ≤ g by linarith)]

theorem integer_lower {u : ℤ} {g : ℝ} (hg : 37 / 500 ≤ g)
    (hu : (u : ℝ) * g ≤ 5009966 / 1000000) : u ≤ 67 := by
  by_contra! h
  have h68 : (68 : ℝ) ≤ (u : ℝ) := by exact_mod_cast (show 68 ≤ u by omega)
  nlinarith [mul_nonneg (sub_nonneg.mpr h68) (show 0 ≤ g by linarith)]

/-- The diagonal and pairing bounds give bounds on the two scaled
coefficients for one ordering. -/
theorem gram_scaled_bounds {a b c : ℤ} {g K X ξ : ℝ}
    (hK : 0 ≤ K) (hξ : -521588 / 1000000 ≤ ξ)
    (diag : (a : ℝ) ^ 2 * g = K + X + ξ)
    (lo : -X - 4488378 / 1000000 ≤ 2 * (b : ℝ) * (c : ℝ) * g)
    (hi : 2 * (b : ℝ) * (c : ℝ) * g ≤ 2 * X + 2752168 / 1000000) :
    ((b*c-a^2 : ℤ) : ℝ)*g ≤ 1897672/1000000 ∧
    ((-2*b*c-a^2 : ℤ) : ℝ)*g ≤ 5009966/1000000 := by
  push_cast
  constructor
  · linarith only [diag, hK, hξ, hi, show
      ((b : ℝ) * c - (a : ℝ) ^ 2) * g =
        (b : ℝ) * c * g - (a : ℝ) ^ 2 * g by ring]
  · linarith only [diag, hK, hξ, lo, show
      (-2 * (b : ℝ) * c - (a : ℝ) ^ 2) * g =
        -2 * (b : ℝ) * c * g - (a : ℝ) ^ 2 * g by ring]

theorem gram_coefficients {a b c : ℤ} {g K X ξ : ℝ}
    (hg : 37 / 500 ≤ g) (hK : 0 ≤ K) (hξ : -521588 / 1000000 ≤ ξ)
    (diag : (a : ℝ) ^ 2 * g = K + X + ξ)
    (lo : -X - 4488378 / 1000000 ≤ 2 * (b : ℝ) * (c : ℝ) * g)
    (hi : 2 * (b : ℝ) * (c : ℝ) * g ≤ 2 * X + 2752168 / 1000000) :
    b*c-a^2 ≤ 25 ∧ -2*b*c-a^2 ≤ 67 := by
  have H := gram_scaled_bounds hK hξ diag lo hi
  exact ⟨integer_upper hg H.1,integer_lower hg H.2⟩

/-- The prior local calculation implies the two inequalities that the packet
classification uses. The upper endpoint for the diagonal error is unnecessary. -/
theorem gram_bounds_of_local {d B K X Xω ξ : ℝ}
    (hK : 0 ≤ K) (hω : 0 ≤ Xω) (hωX : Xω ≤ X)
    (hξ : -521588/1000000 ≤ ξ) (diag : d = K + X + ξ)
    (lo : -4488378/1000000 ≤ B - (2*X - 3*Xω))
    (hi : B - (2*X - 3*Xω) ≤ 2752168/1000000) :
    B/2-d ≤ 1897672/1000000 ∧ -B-d ≤ 5009966/1000000 := by
  constructor <;> linarith only [hK,hω,hωX,hξ,diag,lo,hi]

/-- The half-abscissa Néron–Tate height and the two packet Gram bounds. -/
structure RankOneDeepInputs where
  height : (k : ℚ) → QuadraticMap ℤ (MordellPoint k) ℝ
  canonicalLimit : ∀ (k : ℚ), k ≠ 0 → ∀ G : MordellPoint k,
    ¬ IsTorsion G → CanonicalHeightLimit G (height k G)
  gram : ∀ (L : Line) (i j k : Fin 3), i ≠ j → i ≠ k → j ≠ k →
    let d := height L.k (L.point i)
    let B := QuadraticMap.polar (height L.k) (L.point j) (L.point k)
    B/2-d ≤ 1897672/1000000 ∧ -B-d ≤ 5009966/1000000

namespace RankOneDeepInputs

variable (deep : RankOneDeepInputs)

theorem floor (k : ℚ) (hk : k ≠ 0) (G : MordellPoint k) (hG : ¬ IsTorsion G) :
    (37/500 : ℝ) ≤ deep.height k G :=
  (mordell_height_floor hk (deep.height k) (deep.canonicalLimit k hk) hG).le

theorem height_zero_iff_torsion {k : ℚ} (hk : k ≠ 0) (G : MordellPoint k) :
    deep.height k G = 0 ↔ IsTorsion G := by
  constructor
  · intro H
    by_contra hn
    have H' := deep.floor k hk G hn
    rw [H] at H'
    norm_num at H'
  · rintro ⟨n,hn,hG⟩
    exact quadratic_height_zero_of_nsmul (deep.height k) hn hG

theorem cyclicHeight (k : ℚ) (G T : MordellPoint k) (a : ℤ) (hT : IsTorsion T) :
    deep.height k (a • G + T) = (a : ℝ)^2*deep.height k G := by
  obtain ⟨n,hn,h⟩ := hT
  exact quadratic_height_cyclic (deep.height k) G a hn h

theorem cyclicPair (k : ℚ) (G T U : MordellPoint k) (a b : ℤ)
    (hT : IsTorsion T) (hU : IsTorsion U) :
    QuadraticMap.polar (deep.height k) (a • G+T) (b • G+U) = 2*(a : ℝ)*b*deep.height k G := by
  obtain ⟨m,hm,ht⟩ := hT
  obtain ⟨n,hn,hu⟩ := hU
  exact quadratic_height_cyclic_pair (deep.height k) G a b hm ht hn hu

theorem naiveComparison (k : ℚ) (hk : k ≠ 0) (G : MordellPoint k) (hG : ¬ IsTorsion G) :
    (rationalHeight ((pointAbscissa G)^3/k) : ℝ) ≤ 72*Real.exp (6*deep.height k G) := by
  have H := mordellW_height_comparison hk hG (deep.canonicalLimit k hk G hG)
  rw [show (pointAbscissa G)^3/k = 4*mordellW G by unfold mordellW; field_simp [hk]]
  have hs : (rationalHeight (4*mordellW G) : ℝ) ≤ 4*rationalHeight (mordellW G) := by
    exact_mod_cast rationalHeight_parameter_scale (mordellW G)
  linarith only [H,hs]

end RankOneDeepInputs

theorem presentation_scaled_bounds (deep : RankOneDeepInputs) {L : Line}
    (P : CyclicPresentation L) (i j k : Fin 3) (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k) :
    let g := deep.height L.k P.generator
    ((P.word.entry j * P.word.entry k - P.word.entry i ^ 2 : ℤ) : ℝ)*g ≤ 1897672/1000000 ∧
    ((-2 * P.word.entry j * P.word.entry k - P.word.entry i ^ 2 : ℤ) : ℝ)*g ≤ 5009966/1000000 := by
  have H := deep.gram L (P.order i) (P.order j) (P.order k)
    (P.order.injective.ne hij) (P.order.injective.ne hik) (P.order.injective.ne hjk)
  dsimp only at H
  rw [P.mark_eq i, P.mark_eq j, P.mark_eq k,
    deep.cyclicHeight _ _ _ _ (P.offset_torsion i),
    deep.cyclicPair _ _ _ _ _ _ (P.offset_torsion j) (P.offset_torsion k)] at H
  push_cast
  exact ⟨by linarith only [H.1],by linarith only [H.2]⟩

theorem presentation_coefficients (deep : RankOneDeepInputs) {L : Line}
    (P : CyclicPresentation L) (i j k : Fin 3) (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k) :
    P.word.entry j * P.word.entry k - P.word.entry i ^ 2 ≤ 25 ∧
    -2 * P.word.entry j * P.word.entry k - P.word.entry i ^ 2 ≤ 67 := by
  have hg := deep.floor L.k L.k_ne_zero P.generator P.generator_nontorsion
  have H := presentation_scaled_bounds deep P i j k hij hik hjk
  exact ⟨integer_upper hg H.1,integer_lower hg H.2⟩

theorem presentation_in_certificate (deep : RankOneDeepInputs) {L : Line}
    (P : CyclicPresentation L) :
    (P.word.1 = P.word.2.1 ∧ P.word.1 = P.word.2.2) ∨ P.word ∈ certifiedWords := by
  rcases hw : P.word with ⟨a,b,c⟩
  change (a = b ∧ a = c) ∨ (a,b,c) ∈ certifiedWords
  have p := presentation_coefficients deep P 0 1 2 (by decide) (by decide) (by decide)
  have q := presentation_coefficients deep P 1 0 2 (by decide) (by decide) (by decide)
  have r := presentation_coefficients deep P 2 0 1 (by decide) (by decide) (by decide)
  have h : boundedCoefficients a b c := by
    simp [hw, Word.entry] at p q r
    refine ⟨?_,?_,?_,?_,?_,?_⟩
    all_goals nlinarith only [p.1,q.1,r.1,p.2,q.2,r.2]
  have hn := P.normal
  rw [hw] at hn
  change 1 ≤ a ∧ a ≤ b ∧ (c < 0 ∨ b ≤ c) at hn
  obtain ⟨ha,hab,hc|hbc⟩ := hn
  · right
    rw [← wordTable_eq_certifiedWords]
    exact mixed_mem_wordTable ha hab hc h
  · by_cases he : a = c
    · left
      exact ⟨by omega, he⟩
    · right
      rw [← wordTable_eq_certifiedWords]
      exact positive_mem_wordTable ha hab hbc he h

theorem large_word_height_cap {a b c : ℤ} {g : ℝ} (hg : 37/500 ≤ g)
    (hw : (a,b,c) ∈ certifiedWords) (hindex : 7 ≤ wordIndex (a,b,c))
    (hupper : (wordUpper a b c : ℝ)*g ≤ 1897672/1000000)
    (hlower : (wordLower a b c : ℝ)*g ≤ 5009966/1000000) :
    g ≤ 385382/1000000 := by
  have hm : (a,b,c) ∈ certifiedWords.filter (fun w => wordIndex w ≥ 7) :=
    List.mem_filter.mpr ⟨hw, decide_eq_true hindex⟩
  rcases of_decide_eq_true (List.all_eq_true.mp large_word_cap_certificate _ hm) with hu|hl
  · have hu' : (5 : ℝ) ≤ (wordUpper a b c : ℝ) := by exact_mod_cast hu
    have := mul_le_mul_of_nonneg_right hu' (show 0 ≤ g by linarith)
    linarith
  · have hl' : (13 : ℝ) ≤ (wordLower a b c : ℝ) := by exact_mod_cast hl
    have := mul_le_mul_of_nonneg_right hl' (show 0 ≤ g by linarith)
    linarith

/-- The finite large-word cap applied to the height of the given generator. -/
theorem presentation_height_cap (deep : RankOneDeepInputs) {L : Line}
    (P : CyclicPresentation L) (hw : P.word ∈ certifiedWords) (hindex : 7 ≤ wordIndex P.word) :
    deep.height L.k P.generator ≤ 385382/1000000 := by
  let g := deep.height L.k P.generator
  have hg : 37/500 ≤ g := deep.floor L.k L.k_ne_zero P.generator P.generator_nontorsion
  have hg0 : 0 ≤ g := by linarith
  have p := presentation_scaled_bounds deep P 0 1 2 (by decide) (by decide) (by decide)
  have q := presentation_scaled_bounds deep P 1 0 2 (by decide) (by decide) (by decide)
  have r := presentation_scaled_bounds deep P 2 0 1 (by decide) (by decide) (by decide)
  rcases hw' : P.word with ⟨a,b,c⟩
  rw [hw'] at hw hindex
  apply large_word_height_cap hg hw hindex
  · simp only [wordUpper,Int.cast_max,max_mul_of_nonneg _ _ hg0,max_le_iff]
    exact ⟨by simpa [Word.entry,hw',g] using p.1,
      by simpa [Word.entry,hw',g] using q.1,
      by simpa [Word.entry,hw',g] using r.1⟩
  · simp only [wordLower,Int.cast_max,max_mul_of_nonneg _ _ hg0,max_le_iff]
    exact ⟨by simpa [Word.entry,hw',g] using p.2,
      by simpa [Word.entry,hw',g] using q.2,
      by simpa [Word.entry,hw',g] using r.2⟩

#print axioms gram_coefficients
#print axioms gram_bounds_of_local
#print axioms RankOneDeepInputs.floor
#print axioms RankOneDeepInputs.height_zero_iff_torsion
#print axioms RankOneDeepInputs.naiveComparison
#print axioms presentation_in_certificate
#print axioms presentation_height_cap

end EffectiveHeights.RankOne
