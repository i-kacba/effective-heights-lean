import Mathlib.NumberTheory.Divisors
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace EffectiveHeights

/-- Ordered positive integral roots with prescribed signed difference of cubes. -/
def CubeGap (g : ℤ) := {p : ℕ × ℕ // 0 < p.1 ∧ 0 < p.2 ∧ (p.2 : ℤ) ^ 3 - (p.1 : ℤ) ^ 3 = g}

private def rootGap (p : ℕ × ℕ) : ℤ := (p.2 : ℤ) - (p.1 : ℤ)

private def cubeCofactor (p : ℕ × ℕ) : ℤ :=
  (p.2 : ℤ) ^ 2 + (p.2 : ℤ) * (p.1 : ℤ) + (p.1 : ℤ) ^ 2

private theorem cubeCofactor_pos (p : ℕ × ℕ) (h : 0 < p.1) : 0 < cubeCofactor p := by
  unfold cubeCofactor
  positivity

private theorem cube_gap_factor {g : ℤ} (p : CubeGap g) :
    rootGap p.val * cubeCofactor p.val = g := by
  calc
    _ = (p.val.2 : ℤ) ^ 3 - (p.val.1 : ℤ) ^ 3 := by unfold rootGap cubeCofactor; ring
    _ = g := p.property.2.2

private theorem rootGap_abs_injective {g : ℤ} (hg : g ≠ 0) :
    Function.Injective (fun p : CubeGap g => (rootGap p.val).natAbs) := by
  intro p q habs
  have hp := cube_gap_factor p
  have hq := cube_gap_factor q
  have hdp : rootGap p.val ≠ 0 := left_ne_zero_of_mul (hp.symm ▸ hg)
  have hd : rootGap p.val = rootGap q.val := by
    rcases Int.natAbs_eq_natAbs_iff.mp habs with he | he
    · exact he
    · exfalso
      have hz : rootGap p.val * (cubeCofactor p.val + cubeCofactor q.val) = 0 := by
        linear_combination hp - hq + cubeCofactor q.val * he
      exact (mul_ne_zero hdp (ne_of_gt (add_pos
        (cubeCofactor_pos _ p.property.1) (cubeCofactor_pos _ q.property.1)))) hz
  have hQ : cubeCofactor p.val = cubeCofactor q.val := by
    rw [← hd] at hq
    exact mul_left_cancel₀ hdp (hp.trans hq.symm)
  have hp₂ : (p.val.2 : ℤ) = (p.val.1 : ℤ) + rootGap p.val := by unfold rootGap; ring
  have hq₂ : (q.val.2 : ℤ) = (q.val.1 : ℤ) + rootGap p.val := by rw [hd]; unfold rootGap; ring
  have hprod : 3 * ((p.val.1 : ℤ) - (q.val.1 : ℤ)) * ((p.val.2 : ℤ) + (q.val.1 : ℤ)) = 0 := by
    unfold cubeCofactor at hQ
    rw [hp₂, hq₂] at hQ
    rw [hp₂]
    linear_combination hQ
  have hp_pos := p.property.2.1
  have hpos : 0 < (p.val.2 : ℤ) + (q.val.1 : ℤ) := by positivity
  have hfst : (p.val.1 : ℤ) = q.val.1 := by
    rcases mul_eq_zero.mp ((mul_eq_zero.mp hprod).resolve_right (ne_of_gt hpos)) with h | h
    · norm_num at h
    · exact sub_eq_zero.mp h
  have hsnd : (p.val.2 : ℤ) = q.val.2 := by rw [hp₂, hq₂, hfst]
  exact Subtype.ext (Prod.ext (Int.natCast_inj.mp hfst) (Int.natCast_inj.mp hsnd))

private def cubeGapToDivisors {g : ℤ} (hg : g ≠ 0) (p : CubeGap g) : ↥g.natAbs.divisors := by
  refine ⟨(rootGap p.val).natAbs, Nat.mem_divisors.mpr ⟨?_, by simpa using hg⟩⟩
  refine ⟨(cubeCofactor p.val).natAbs, ?_⟩
  rw [← Int.natAbs_mul, cube_gap_factor]

/-- A nonzero integer has at most one positive cube pair for each positive divisor
of its absolute value. -/
theorem cube_gap_card {g : ℤ} (hg : g ≠ 0) :
    Finite (CubeGap g) ∧ Nat.card (CubeGap g) ≤ g.natAbs.divisors.card := by
  have hinj : Function.Injective (cubeGapToDivisors hg) :=
    fun _ _ h => rootGap_abs_injective hg (congrArg Subtype.val h)
  refine ⟨Finite.of_injective _ hinj, ?_⟩
  simpa only [Nat.card_eq_finsetCard] using Nat.card_le_card_of_injective _ hinj

/-- Two columns with different offsets in an additive integer table share at most
as many positive cube rows as there are divisors of the absolute offset gap. -/
theorem common_cube_rows_card {ι : Type*} (row : ι → ℤ) (hrow : Function.Injective row)
    (a b : ℤ) (hab : a ≠ b) :
    let Rows := {i : ι // (∃ x : ℕ, 0 < x ∧ (x : ℤ) ^ 3 = row i + a) ∧
      (∃ y : ℕ, 0 < y ∧ (y : ℤ) ^ 3 = row i + b)}
    Finite Rows ∧ Nat.card Rows ≤ (b - a).natAbs.divisors.card := by
  classical
  intro Rows
  let pair (i : Rows) : CubeGap (b - a) :=
    ⟨(i.property.1.choose, i.property.2.choose), i.property.1.choose_spec.1,
      i.property.2.choose_spec.1, by rw [i.property.1.choose_spec.2, i.property.2.choose_spec.2]; ring⟩
  have hinj : Function.Injective pair := by
    intro i j hij
    have e : i.property.1.choose = j.property.1.choose := congrArg (fun p => p.val.1) hij
    have ei := i.property.1.choose_spec.2
    have ej := j.property.1.choose_spec.2
    rw [e] at ei
    exact Subtype.ext (hrow (add_right_cancel (ei.symm.trans ej)))
  obtain ⟨hfinite, hle⟩ := cube_gap_card (sub_ne_zero.mpr hab.symm)
  exact ⟨Finite.of_injective pair hinj, (Nat.card_le_card_of_injective pair hinj).trans hle⟩

end EffectiveHeights
