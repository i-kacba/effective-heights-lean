import Mathlib.Data.List.Sublists
import Mathlib.Data.List.Nodup
import Lean.Elab.Tactic.Omega
import Std.Data.TreeSet.Lemmas

/-! Soundness of the search and character checks used for partitioned wedge
certificates. Each search can be checked on a separate group of indices. -/

namespace EffectiveHeights.GapCertificates

open scoped List

private def noRepeatedKeys : Std.TreeSet UInt64 → List UInt64 → Bool
  | _, [] => true
  | seen, x :: xs => !seen.contains x && noRepeatedKeys (seen.insert x) xs

private theorem noRepeatedKeys_sound (seen : Std.TreeSet UInt64) {keys : List UInt64}
    (h : noRepeatedKeys seen keys = true) : keys.Nodup ∧ ∀ x ∈ keys, seen.contains x = false := by
  induction keys generalizing seen with
  | nil => simp
  | cons x xs ih =>
    simp only [noRepeatedKeys, Bool.and_eq_true] at h
    obtain ⟨hn, hs⟩ := ih (seen.insert x) h.2
    refine ⟨List.nodup_cons.mpr ⟨fun hm => ?_, hn⟩, ?_⟩
    · simpa using hs x hm
    · intro k hk
      rcases List.mem_cons.mp hk with rfl | hk
      · cases hb : seen.contains k <;> simp_all
      · cases hb : seen.contains k
        · rfl
        · have hmem : (seen.insert x).contains k := by simp [hb]
          exact Bool.false_ne_true ((hs k hk).symm.trans hmem) |>.elim

/-- Check that none of the requested keys occurs more than once in the full list. -/
def checkUnique (wanted : List UInt64) (keys : List UInt64) : Bool :=
  let selected := Std.TreeSet.ofList wanted
  noRepeatedKeys ∅ (keys.filter selected.contains)

/-- A requested key present in the full list occurs exactly once if the check passes. -/
theorem count_eq_one_of_checkUnique {wanted keys : List UInt64} {key : UInt64}
    (h : checkUnique wanted keys = true) (hw : key ∈ wanted) (hk : key ∈ keys) :
    keys.count key = 1 := by
  let selected := Std.TreeSet.ofList wanted
  have hm : selected.contains key = true := by simpa [selected] using hw
  have hd := (noRepeatedKeys_sound ∅ h).1
  rw [← List.count_filter hm]
  exact List.count_eq_one_of_mem hd (List.mem_filter.mpr ⟨hk, hm⟩)

def hasWitness (ws : Std.TreeSet (List ℕ)) (s : List ℕ) : Bool :=
  (s.sublistsLen 4).any ws.contains

/-- The selected prefix is carried in its original order, and all
further selections come from the remaining ascending indices. -/
def search (ws : Std.TreeSet (List ℕ)) : List ℕ → ℕ → List ℕ → Bool
  | _, 0, chosen => hasWitness ws chosen
  | [], _ + 1, _ => true
  | i :: is, k + 1, chosen =>
    if is.length < k then true else
      ((hasWitness ws (chosen ++ [i])) || search ws is k (chosen ++ [i])) &&
      search ws is (k + 1) chosen

/-- Successful search gives a witness in every subset of the specified size. -/
theorem search_sound (ws : Std.TreeSet (List ℕ)) {remaining : List ℕ}
    {k : ℕ} {p s : List ℕ} (hs : s <+ remaining) (hl : s.length = k)
    (hc : search ws remaining k p = true) : hasWitness ws (p ++ s) = true := by
  induction hs generalizing p k with
  | slnil => simpa [search, ← hl] using hc
  | @cons i l₁ l₂ h ih =>
    cases k with
    | zero => simp_all [search]
    | succ k =>
      have hlen := h.length_le
      rw [search, ite_eq_right (by omega), Bool.and_eq_true] at hc
      exact ih hl hc.2
  | @cons_cons l₁ l₂ i h ih =>
    cases k with
    | zero => simp at hl
    | succ k =>
      have hlen := h.length_le
      simp only [List.length_cons, Nat.succ.injEq] at hl
      rw [search, ite_eq_right (by omega), Bool.and_eq_true, Bool.or_eq_true] at hc
      rcases hc.1 with hgood | hsearch
      · obtain ⟨w, hw, hmem⟩ := List.any_eq_true.mp hgood
        have hsub : w <+ p ++ (i :: l₁) := (List.mem_sublistsLen.mp hw).1.trans
          ((List.nil_sublist l₁).cons_cons i |>.append_left p)
        exact List.any_eq_true.mpr ⟨w, List.mem_sublistsLen.mpr ⟨hsub, (List.mem_sublistsLen.mp hw).2⟩, hmem⟩
      · simpa only [List.append_assoc, List.singleton_append] using ih hl hsearch

end EffectiveHeights.GapCertificates
