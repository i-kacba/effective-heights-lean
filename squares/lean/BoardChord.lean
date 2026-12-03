module

public import EffectiveHeights.SquaresRankTwo.Assembly
import Mathlib.Data.Rat.Lemmas
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

@[expose] public section

namespace EffectiveHeights.Squares22

open WeierstrassCurve.Affine WeierstrassCurve.Affine.Point

/-- The ordinate is the product of the three positive roots on the mark's line. -/
def Board.markOrdinate (B : Board) (i : Fin 3) : ℤ := B.root i 0 * B.root i 1 * B.root i 2

theorem Board.middle_sub_middle (B : Board) (i j : Fin 3) :
    middle B.m B.S i - middle B.m B.S j = (offset i - offset j) * B.S := by
  unfold middle
  ring

theorem Board.middle_ne (B : Board) {i j : Fin 3} (hij : i ≠ j) :
    middle B.m B.S i ≠ middle B.m B.S j := by
  have hoff : offset i ≠ offset j := by
    intro h
    apply hij
    apply Fin.ext
    unfold offset at h
    omega
  apply sub_ne_zero.mp
  rw [B.middle_sub_middle]
  exact mul_ne_zero (sub_ne_zero.mpr hoff) B.stepS_pos.ne'

private theorem short_chord {d a b u v : ℚ} {hp : (congruentCurve d).Nonsingular a u}
    {hq : (congruentCurve d).Nonsingular b v} (hne : a ≠ b) :
    Point.some a u hp + Point.some b v hq ≠ 0 ∧
      (Point.some a u hp + Point.some b v hq).xRep 0 = ((u-v)/(a-b))^2-a-b := by
  rw [add_of_X_ne hne]
  refine ⟨some_ne_zero _, ?_⟩
  rw [xRep_some, Matrix.cons_val_zero, addX, slope_of_X_ne hne]
  simp [congruentCurve]

/-- The two numerators on the common chord denominator, using the unscaled
integer ordinates. -/
def shortChordNumerator (d a b u v : ℤ) : ℤ := (a+b)*(a*b-d^2)-2*u*v

theorem shortChordNumerator_eq_slope (d a b u v : ℤ)
    (hu : u^2 = a^3-d^2*a) (hv : v^2 = b^3-d^2*b) :
    shortChordNumerator d a b u v = (u-v)^2-(a+b)*(a-b)^2 := by
  unfold shortChordNumerator
  linear_combination -hu - hv

/-- Equation (4.1), in integral coordinates before normalising the ordinates. -/
theorem short_ordinate_difference (d a b u v : ℤ)
    (hu : u^2 = a^3-d^2*a) (hv : v^2 = b^3-d^2*b) :
    (u-v)*(u+v) = (a-b)*(a^2+a*b+b^2-d^2) := by
  linear_combination hu - hv

/-- The discriminant identity used at the real place and for the sum of
pole orders when both mark abscissae are nonintegral. -/
theorem shortChordNumerator_mul (d a b u v : ℤ)
    (hu : u^2 = a^3-d^2*a) (hv : v^2 = b^3-d^2*b) :
    shortChordNumerator d a b u v * shortChordNumerator d a b u (-v) =
      (a-b)^2*(a*b+d^2)^2 := by
  calc
    _ = ((a+b)*(a*b-d^2))^2-4*u^2*v^2 := by unfold shortChordNumerator; ring
    _ = _ := by rw [hu,hv]; ring

/-- Both chords are finite, and the normalised abscissae share the cleared
integer denominator `D * (Mᵢ − Mⱼ)²`. -/
theorem Board.mark_chord_abscissae (B : Board) {i j : Fin 3} (hij : i ≠ j) :
    let a := middle B.m B.S i
    let b := middle B.m B.S j
    let u := B.markOrdinate i
    let v := B.markOrdinate j
    let den := B.D*(a-b)^2
    (B.mark i+B.mark j ≠ 0 ∧
      (B.mark i+B.mark j).xRep 0 / (B.D : ℚ) = Rat.divInt (shortChordNumerator B.D a b u v) den) ∧
    (B.mark i-B.mark j ≠ 0 ∧
      (B.mark i-B.mark j).xRep 0 / (B.D : ℚ) = Rat.divInt (shortChordNumerator B.D a b u (-v)) den) := by
  let a := middle B.m B.S i
  let b := middle B.m B.S j
  let u := B.markOrdinate i
  let v := B.markOrdinate j
  have hab : (a : ℚ) ≠ b := by
    exact_mod_cast B.middle_ne hij
  have hd : (B.D : ℚ) ≠ 0 := by exact_mod_cast B.stepD_pos.ne'
  have hu : u^2 = a^3-B.D^2*a := B.mark_equation i
  have hv : v^2 = b^3-B.D^2*b := B.mark_equation j
  have hn : (-v)^2 = b^3-B.D^2*b := by simpa only [neg_sq] using hv
  have apply_chord (w : ℤ) (hw : w^2 = b^3-B.D^2*b)
      (T : (congruentCurve (B.D : ℚ)).Point)
      (hT : T ≠ 0 ∧ T.xRep 0 = (((u : ℚ)-w)/((a : ℚ)-b))^2-a-b) :
      T ≠ 0 ∧ T.xRep 0 / (B.D : ℚ) = Rat.divInt (shortChordNumerator B.D a b u w) (B.D*(a-b)^2) := by
    refine ⟨hT.1, ?_⟩
    rw [hT.2, Rat.divInt_eq_div, shortChordNumerator_eq_slope _ _ _ _ _ hu hw]
    push_cast
    field_simp [hd, sub_ne_zero.mpr hab]; ring
  refine ⟨apply_chord v hv _ ?_, apply_chord (-v) hn _ ?_⟩
  · unfold Board.mark
    exact short_chord hab
  · rw [sub_eq_add_neg]
    unfold Board.mark
    rw [neg_some]
    have he : (congruentCurve (B.D : ℚ)).negY (b : ℚ) (v : ℚ) = ((-v : ℤ) : ℚ) := by
      simp [congruentCurve, negY]
    -- Keep the dependent nonsingularity proof fixed while simplifying the ordinate.
    have hs : (congruentCurve (B.D : ℚ)).Nonsingular (a : ℚ) (u : ℚ) :=
      congruent_smooth (by exact_mod_cast hu) (Or.inl hd)
    have ht' : (congruentCurve (B.D : ℚ)).Nonsingular (b : ℚ) (v : ℚ) :=
      congruent_smooth (by exact_mod_cast hv) (Or.inl hd)
    obtain ⟨ht, hx⟩ := short_chord (hp := hs) (hq := (nonsingular_neg ..).mpr ht') hab
    refine ⟨ht, ?_⟩
    calc
      _ = (((u : ℚ) - (congruentCurve (B.D : ℚ)).negY (b : ℚ) (v : ℚ)) /
        ((a : ℚ)-b))^2-a-b := hx
      _ = _ := by rw [he]

theorem Board.mark_chord_product_difference (B : Board) {i j : Fin 3} (hij : i ≠ j) :
    let a := middle B.m B.S i
    let b := middle B.m B.S j
    let xplus := (B.mark i+B.mark j).xRep 0 / (B.D : ℚ)
    let xminus := (B.mark i-B.mark j).xRep 0 / (B.D : ℚ)
    xplus * xminus = (((a*b+B.D^2 : ℤ) : ℚ) / ((B.D*(a-b) : ℤ) : ℚ))^2 ∧
      xminus - xplus = Rat.divInt (4*B.markOrdinate i*B.markOrdinate j) (B.D*(a-b)^2) := by
  obtain ⟨⟨_,hp⟩,⟨_,hm⟩⟩ := B.mark_chord_abscissae hij
  dsimp only at hp hm ⊢
  rw [hp,hm]
  simp only [Rat.divInt_eq_div]
  constructor
  · rw [div_mul_div_comm, ← Int.cast_mul,
      shortChordNumerator_mul B.D _ _ (B.markOrdinate i) (B.markOrdinate j)
        (B.mark_equation i) (B.mark_equation j)]
    push_cast
    have hd : (B.D : ℚ) ≠ 0 := by exact_mod_cast B.stepD_pos.ne'
    have hab : (middle B.m B.S i : ℚ) ≠ (middle B.m B.S j : ℚ) := by
      exact_mod_cast B.middle_ne hij
    field_simp [hd, sub_ne_zero.mpr hab]
  · rw [← sub_div, ← Int.cast_sub]
    congr 2
    unfold shortChordNumerator
    ring

/-- Outside the primes dividing `2DS`, neither chord can have a pole. -/
theorem Board.mark_chord_denominators_dvd (B : Board) {i j : Fin 3} (hij : i ≠ j) :
    let den := B.D * (offset i-offset j)^2 * B.S^2
    ((((B.mark i+B.mark j).xRep 0 / (B.D : ℚ)).den : ℤ) ∣ den) ∧
      ((((B.mark i-B.mark j).xRep 0 / (B.D : ℚ)).den : ℤ) ∣ den) := by
  obtain ⟨⟨_,hp⟩,⟨_,hm⟩⟩ := B.mark_chord_abscissae hij
  dsimp only at hp hm ⊢
  rw [hp,hm]
  have he : B.D * (middle B.m B.S i - middle B.m B.S j)^2 =
      B.D * (offset i-offset j)^2 * B.S^2 := by rw [B.middle_sub_middle,mul_pow,mul_assoc]
  rw [← he]
  exact ⟨Rat.den_dvd _ _, Rat.den_dvd _ _⟩

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.short_ordinate_difference
#print axioms EffectiveHeights.Squares22.shortChordNumerator_mul
#print axioms EffectiveHeights.Squares22.Board.mark_chord_abscissae
#print axioms EffectiveHeights.Squares22.Board.mark_chord_product_difference
#print axioms EffectiveHeights.Squares22.Board.mark_chord_denominators_dvd
