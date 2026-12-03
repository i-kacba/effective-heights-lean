import EffectiveHeights.RankOne.AffineReduction
import EffectiveHeights.RankOne.SieveCertificates
import Mathlib.FieldTheory.Finite.Basic

/-! Interpretation of the integer chord arithmetic used by the sieve. -/

namespace EffectiveHeights.RankOne.Sieve

open ClearedReduction WeierstrassCurve.Affine

/-- An integer pair encodes the affine point via its canonical residues. -/
def ResidueEncoding {p : ℕ} [Fact p.Prime] {k : ZMod p} (r : ResiduePoint)
    (P : (shortCurve 0 k).Point) : Prop :=
  match r,P with
  | none,.zero => True
  | some (x,y),.some u v _ => (0 ≤ x ∧ x < p) ∧ (0 ≤ y ∧ y < p) ∧
      (x : ZMod p) = u ∧ (y : ZMod p) = v
  | _,_ => False

private theorem residue_eq_iff {p : ℕ} [Fact p.Prime] {x u : ℤ}
    (hx : 0 ≤ x ∧ x < p) (hu : 0 ≤ u ∧ u < p) :
    (x : ZMod p) = (u : ZMod p) ↔ x = u := by
  have hp : 0 < (p : ℤ) := by exact_mod_cast (Fact.out : p.Prime).pos
  rw [ZMod.intCast_eq_intCast_iff',Int.emod_eq_of_lt hx.1 hx.2,Int.emod_eq_of_lt hu.1 hu.2]

private theorem inverse_cast {p : ℕ} [Fact p.Prime] {d : ℤ}
    (hd : (d : ZMod p) ≠ 0) : (((d % (p : ℤ)) ^ (p-2) : ℤ) : ZMod p) = (d : ZMod p)⁻¹ := by
  rw [Int.cast_pow,ZMod.intCast_mod]
  apply eq_inv_of_mul_eq_one_left
  rw [← pow_succ, show p-2+1=p-1 by have := (Fact.out : p.Prime).two_le; omega]
  exact ZMod.pow_card_sub_one_eq_one hd

theorem encoding_mod {p : ℕ} [Fact p.Prime] {k : ZMod p} {x y : ℤ}
    (h : (shortCurve 0 k).Nonsingular (x : ZMod p) (y : ZMod p)) :
    ResidueEncoding (some (x % (p : ℤ), y % (p : ℤ))) (Point.some _ _ h) := by
  have hp : 0 < (p : ℤ) := by exact_mod_cast (Fact.out : p.Prime).pos
  exact ⟨⟨Int.emod_nonneg _ hp.ne',Int.emod_lt_of_pos _ hp⟩,
    ⟨Int.emod_nonneg _ hp.ne',Int.emod_lt_of_pos _ hp⟩,
    ZMod.intCast_mod _ _,ZMod.intCast_mod _ _⟩

theorem short_slope_tangent {F : Type*} [Field F] [DecidableEq F] {k x y : F}
    (hy : 2*y ≠ 0) : (shortCurve 0 k).slope x x y y = (3*x*x)/(2*y) := by
  have hn : y ≠ (shortCurve 0 k).negY x y := by
    simp [shortCurve,WeierstrassCurve.Affine.negY]
    intro h
    exact hy (by linear_combination h)
  rw [WeierstrassCurve.Affine.slope_of_Y_ne rfl hn]
  simp [shortCurve,WeierstrassCurve.Affine.negY,pow_two,two_mul,sub_eq_add_neg,mul_assoc]

private theorem sum_ordinates {p : ℕ} [Fact p.Prime] (y v : ℤ) :
    (y+v) % (p : ℤ) = 0 ↔ (y : ZMod p)+(v : ZMod p) = 0 := by
  rw [← Int.cast_add, ZMod.intCast_zmod_eq_zero_iff_dvd,Int.dvd_iff_emod_eq_zero]

/-- Every arithmetic addition in the residue table is the actual point sum.
Canonical representatives justify the integer abscissa comparison. -/
theorem reduceAdd_encodes {p : ℕ} [Fact p.Prime] {k : ZMod p}
    {r s : ResiduePoint} {P Q : (shortCurve 0 k).Point}
    (hr : ResidueEncoding r P) (hs : ResidueEncoding s Q) :
    ResidueEncoding (reduceAdd p r s) (P+Q) := by
  cases P with
  | zero =>
    cases r
    · simpa only [reduceAdd,← Point.zero_def,zero_add] using hs
    · exact hr.elim
  | some X Y hP =>
    cases r with
    | none => exact hr.elim
    | some r =>
      cases Q with
      | zero =>
        cases s
        · simpa only [reduceAdd,← Point.zero_def,add_zero] using hr
        · exact hs.elim
      | some U V hQ =>
        cases s with
        | none => exact hs.elim
        | some s =>
          rcases r with ⟨x,y⟩
          rcases s with ⟨u,v⟩
          obtain ⟨hx,hy,hX,hY⟩ := hr
          obtain ⟨hu,hv,hU,hV⟩ := hs
          subst X Y U V
          by_cases he : x = u
          · subst u
            by_cases hz : (y+v) % (p : ℤ) = 0
            · have hneg : (y : ZMod p) = (shortCurve 0 k).negY x v := by
                simpa [shortCurve,WeierstrassCurve.Affine.negY] using
                  (eq_neg_of_add_eq_zero_left ((sum_ordinates y v).mp hz))
              rw [Point.add_of_Y_eq rfl hneg]
              simp only [reduceAdd,eq_self,true_and,if_pos hz]
              trivial
            · have hsum : (y : ZMod p)+(v : ZMod p) ≠ 0 := fun h => hz ((sum_ordinates y v).mpr h)
              have hYY : (y : ZMod p)^2 = (v : ZMod p)^2 := by
                have h₁ := hP.1
                have h₂ := hQ.1
                simp only [WeierstrassCurve.Affine.equation_iff,shortCurve,zero_mul,zero_add,add_zero] at h₁ h₂
                exact h₁.trans h₂.symm
              have hv' : (y : ZMod p) = (v : ZMod p) := by
                have H : ((y : ZMod p)-(v : ZMod p))*((y : ZMod p)+(v : ZMod p)) = 0 := by
                  linear_combination hYY
                exact sub_eq_zero.mp ((mul_eq_zero.mp H).resolve_right hsum)
              have hey := (residue_eq_iff hy hv).mp hv'
              subst v
              have hden : 2*(y : ZMod p) ≠ 0 := by simpa [two_mul] using hsum
              have hyn : (y : ZMod p) ≠ (shortCurve 0 k).negY x y := by
                simp [shortCurve,WeierstrassCurve.Affine.negY]
                intro h
                exact hden (by linear_combination h)
              rw [Point.add_self_of_Y_ne hyn]
              simp only [reduceAdd,eq_self,true_and,if_neg hz,if_true]
              let l : ℤ := (3*x*x * ((2*y) % (p : ℤ)) ^ (p-2)) % (p : ℤ)
              have hl : (l : ZMod p) = (shortCurve 0 k).slope x x y y := by
                rw [short_slope_tangent hden]
                simp only [l,ZMod.intCast_mod,Int.cast_mul,Int.cast_ofNat]
                rw [← Int.cast_ofNat (R := ZMod p) (n := 2), ← Int.cast_mul,
                  inverse_cast (by simpa using hden), div_eq_mul_inv]
              let z : ℤ := l^2-x-x
              have hX' : ((z % (p : ℤ) : ℤ) : ZMod p) =
                  (shortCurve 0 k).addX x x ((shortCurve 0 k).slope x x y y) := by
                simp only [z,ZMod.intCast_mod,Int.cast_sub,Int.cast_pow,Int.cast_mul,hl,addX_short,pow_two]
              have hY' : ((l*(x-z % (p : ℤ))-y : ℤ) : ZMod p) =
                  (shortCurve 0 k).addY x x y ((shortCurve 0 k).slope x x y y) := by
                simp only [Int.cast_sub,Int.cast_mul,hX',hl,addY_short,addX_short]
              have hp : 0 < (p : ℤ) := by exact_mod_cast (Fact.out : p.Prime).pos
              exact ⟨⟨Int.emod_nonneg _ hp.ne',Int.emod_lt_of_pos _ hp⟩,
                ⟨Int.emod_nonneg _ hp.ne',Int.emod_lt_of_pos _ hp⟩,
                hX',(ZMod.intCast_mod _ _).trans hY'⟩
          · have hxu : (x : ZMod p) ≠ (u : ZMod p) := fun h => he ((residue_eq_iff hx hu).mp h)
            have hden : (u : ZMod p)-(x : ZMod p) ≠ 0 := sub_ne_zero.mpr hxu.symm
            rw [Point.add_of_X_ne hxu]
            simp only [reduceAdd,he,false_and,if_false]
            let l : ℤ := ((v-y) * ((u-x) % (p : ℤ)) ^ (p-2)) % (p : ℤ)
            have hl : (l : ZMod p) = (shortCurve 0 k).slope x u y v := by
              rw [slope_secant hxu]
              dsimp only [l]
              rw [ZMod.intCast_mod,Int.cast_mul,inverse_cast (by simpa using hden),Int.cast_sub,
                Int.cast_sub,div_eq_mul_inv]
            let z : ℤ := l^2-x-u
            have hz : ((z % (p : ℤ) : ℤ) : ZMod p) =
                (shortCurve 0 k).addX x u ((shortCurve 0 k).slope x u y v) := by
              simp only [z,ZMod.intCast_mod,Int.cast_sub,Int.cast_pow,Int.cast_mul,hl,addX_short,pow_two]
            have hy' : ((l*(x-z % (p : ℤ))-y : ℤ) : ZMod p) =
                (shortCurve 0 k).addY x u y ((shortCurve 0 k).slope x u y v) := by
              simp only [Int.cast_sub,Int.cast_mul,hz,hl,addY_short,addX_short]
            have hp : 0 < (p : ℤ) := by exact_mod_cast (Fact.out : p.Prime).pos
            exact ⟨⟨Int.emod_nonneg _ hp.ne',Int.emod_lt_of_pos _ hp⟩,
              ⟨Int.emod_nonneg _ hp.ne',Int.emod_lt_of_pos _ hp⟩,
              hz,(ZMod.intCast_mod _ _).trans hy'⟩

#print axioms reduceAdd_encodes

end EffectiveHeights.RankOne.Sieve
