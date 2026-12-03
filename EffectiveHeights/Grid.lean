import EffectiveHeights.Depth
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.Powerset
import Mathlib.Tactic.FinCases

/-! The grid patterns are from the same owner's earlier attack on semi-magic squares of cubes. -/

namespace EffectiveHeights

abbrev Cell := Fin 3 × Fin 3

def transversal (σ : Equiv.Perm (Fin 3)) : Finset Cell :=
  Finset.univ.filter fun p => σ p.1 = p.2

def cornerAndBlock (corner : Cell) : Finset Cell :=
  Finset.univ.filter fun p => p = corner ∨ (p.1 ≠ corner.1 ∧ p.2 ≠ corner.2)

/-- The nonempty complement meets no transversal in exactly one cell. -/
abbrev AdmissibleSupport (s : Finset Cell) : Prop :=
  s ≠ Finset.univ ∧ ∀ σ : Equiv.Perm (Fin 3), (transversal σ \ s).card ≠ 1

abbrev GridSupportShape (s : Finset Cell) : Prop :=
  s = ∅ ∨
  (∃ i : Fin 3, ∀ p ∈ s, p.1 = i) ∨
  (∃ j : Fin 3, ∀ p ∈ s, p.2 = j) ∨
  (∃ σ : Equiv.Perm (Fin 3), s = transversal σ) ∨
  (∃ p : Cell, s = cornerAndBlock p)

set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
/-- Kernel enumeration over all 512 cell subsets. -/
theorem grid_support_classification :
    ∀ s : Finset Cell, AdmissibleSupport s ↔ GridSupportShape s := by
  decide

private theorem exists_other_le {α : Type*} [LinearOrder α] (f : Fin 3 → α)
    (h : RepeatedMinimum (f 0) (f 1) (f 2)) (i : Fin 3) :
    ∃ j, j ≠ i ∧ f j ≤ f i := by
  rcases (repeatedMinimum_iff _ _ _).mp h with ⟨h01, h02⟩ | ⟨h02, h01⟩ | ⟨h12, h10⟩
  · fin_cases i
    · exact ⟨1, by decide, h01.ge⟩
    · exact ⟨0, by decide, h01.le⟩
    · exact ⟨0, by decide, h02⟩
  · fin_cases i
    · exact ⟨2, by decide, h02.ge⟩
    · exact ⟨0, by decide, h01⟩
    · exact ⟨0, by decide, h02.le⟩
  · fin_cases i
    · exact ⟨1, by decide, h10⟩
    · exact ⟨2, by decide, h12.ge⟩
    · exact ⟨1, by decide, h12.le⟩

/-- Repeated minima on the six transversals classify the cells above an attained
threshold, in particular the global minimum. -/
theorem grid_depth_support {α : Type*} [LinearOrder α] (d : Cell → α) (m : α)
    (hattained : ∃ p, d p = m)
    (hlines : ∀ σ : Equiv.Perm (Fin 3),
      RepeatedMinimum (d (0, σ 0)) (d (1, σ 1)) (d (2, σ 2))) :
    GridSupportShape (Finset.univ.filter fun p => m < d p) := by
  let s := Finset.univ.filter fun p => m < d p
  apply (grid_support_classification s).mp
  constructor
  · obtain ⟨p, hp⟩ := hattained
    intro hs
    have hmem : p ∈ s := hs.symm ▸ Finset.mem_univ _
    simp [s, hp] at hmem
  · intro σ hcard
    obtain ⟨⟨i, k⟩, hsingle⟩ := Finset.card_eq_one.mp hcard
    have hi : (i, k) ∈ transversal σ \ s := by rw [hsingle]; simp
    have hki : σ i = k := by simpa [transversal] using (Finset.mem_sdiff.mp hi).1
    have hdi : d (i, σ i) ≤ m := by simpa [s, hki] using (Finset.mem_sdiff.mp hi).2
    obtain ⟨j, hji, hdj⟩ := exists_other_le (fun j => d (j, σ j)) (hlines σ) i
    have hj : (j, σ j) ∈ transversal σ \ s := by
      simp [transversal, s, not_lt.mpr (hdj.trans hdi)]
    rw [hsingle, Finset.mem_singleton] at hj
    exact hji (congrArg Prod.fst hj)

/-- The cell is above the minimum of at least one of its transversals. -/
abbrev HasTransversalExcess {α : Type*} [LinearOrder α] (d : Cell → α) (p : Cell) : Prop :=
  ∃ σ : Equiv.Perm (Fin 3), p ∈ transversal σ ∧ ∃ q ∈ transversal σ, d q < d p

set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
private theorem isolated_on_transversal :
    ∀ s : Finset Cell, AdmissibleSupport s → ∀ p : Cell, p ∈ s → s ≠ cornerAndBlock p →
      ∃ σ : Equiv.Perm (Fin 3), transversal σ ∩ s = {p} := by
  decide

/-- The union of the transversal excess supports lies in the support above the
global minimum. It contains every cell of that support except possibly the corner
when the support is a corner with its opposite block. -/
theorem grid_excess_support {α : Type*} [LinearOrder α] (d : Cell → α) (m : α)
    (hmin : ∀ p, m ≤ d p) (hattained : ∃ p, d p = m)
    (hlines : ∀ σ : Equiv.Perm (Fin 3),
      RepeatedMinimum (d (0, σ 0)) (d (1, σ 1)) (d (2, σ 2))) :
    let s := Finset.univ.filter fun p => m < d p
    (∀ p, HasTransversalExcess d p → p ∈ s) ∧
    (∀ p ∈ s, s ≠ cornerAndBlock p →
      HasTransversalExcess d p) := by
  intro s
  constructor
  · rintro p ⟨_, _, q, _, hlt⟩
    exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, (hmin q).trans_lt hlt⟩
  · intro p hp hcorner
    have hs := (grid_support_classification s).mpr (grid_depth_support d m hattained hlines)
    obtain ⟨σ, his⟩ := isolated_on_transversal s hs p hp hcorner
    have hpt : p ∈ transversal σ := (Finset.mem_inter.mp (his.symm ▸ Finset.mem_singleton_self _)).1
    let q : Cell := (p.1 + 1, σ (p.1 + 1))
    have hqt : q ∈ transversal σ := by simp [q, transversal]
    have hqne : q ≠ p := by
      intro h
      exact (show ∀ i : Fin 3, i + 1 ≠ i by decide) p.1 (congrArg Prod.fst h)
    have hq : q ∉ s := by
      intro hqs
      have h := Finset.mem_inter.mpr ⟨hqt, hqs⟩
      rw [his, Finset.mem_singleton] at h
      exact hqne h
    have hqd : d q ≤ m := not_lt.mp fun h => hq (Finset.mem_filter.mpr ⟨Finset.mem_univ _, h⟩)
    exact ⟨σ, hpt, q, hqt, hqd.trans_lt (Finset.mem_filter.mp hp).2⟩

/-- Giving the corner and its opposite block depth one and all other cells depth
zero leaves the corner outside the union of the transversal excess supports. -/
theorem corner_without_transversal_excess :
    let d (p : Cell) : ℕ := if p ∈ cornerAndBlock (0, 0) then 1 else 0
    (∃ p, d p = 0) ∧ 0 < d (0, 0) ∧ ¬ HasTransversalExcess d (0, 0) ∧
    ∀ σ : Equiv.Perm (Fin 3), RepeatedMinimum (d (0, σ 0)) (d (1, σ 1)) (d (2, σ 2)) := by
  unfold RepeatedMinimum
  decide

end EffectiveHeights
