import Mathlib.Algebra.Field.Rat
import Mathlib.Data.Fintype.Fin
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith

/-! The finite list of signed index words and its integer bounds. -/

namespace EffectiveHeights.RankOne

abbrev Word := ℤ × ℤ × ℤ

/-- Rational constants obtained by outward rounding of the Gram inequalities. -/
def upper : ℚ := 1897672 / 1000000
def lower : ℚ := 5009966 / 1000000
def heightFloor : ℚ := 37 / 500

def boundedCoefficients (a b c : ℤ) : Prop :=
  b * c - a ^ 2 ≤ 25 ∧ a * c - b ^ 2 ≤ 25 ∧ a * b - c ^ 2 ≤ 25 ∧
  -2 * b * c - a ^ 2 ≤ 67 ∧ -2 * a * c - b ^ 2 ≤ 67 ∧ -2 * a * b - c ^ 2 ≤ 67

instance (a b c : ℤ) : Decidable (boundedCoefficients a b c) := by
  unfold boundedCoefficients
  infer_instance

theorem positive_bounds {a b c : ℤ} (ha : 1 ≤ a) (hab : a ≤ b) (hbc : b ≤ c)
    (hne : a ≠ c) (h : boundedCoefficients a b c) : a ≤ 25 ∧ c ≤ 26 := by
  have hc : 0 ≤ c := by omega
  have hd : 1 ≤ c - a := by omega
  have hle : a * (c - a) ≤ 25 := by
    nlinarith [h.1, mul_nonneg (sub_nonneg.mpr hab) hc]
  have ha25 : a ≤ 25 := by nlinarith [mul_nonneg (show 0 ≤ a by omega) (show 0 ≤ c - a - 1 by omega)]
  refine ⟨ha25, ?_⟩
  by_contra! hc27
  nlinarith [mul_nonneg (show 0 ≤ a - 1 by omega) (show 0 ≤ 25 - a by omega),
    mul_nonneg (show 0 ≤ a by omega) (show 0 ≤ c - 27 by omega)]

theorem mixed_bounds {a b s : ℤ} (ha : 1 ≤ a) (hab : a ≤ b) (hs : 1 ≤ s)
    (h : boundedCoefficients a b (-s)) : a ≤ 9 ∧ b ≤ 74 ∧ s ≤ 34 := by
  have h1 : a ^ 2 ≤ b * a := by nlinarith [mul_nonneg (sub_nonneg.mpr hab) (show 0 ≤ a by omega)]
  have h2 : a ^ 2 - s ^ 2 ≤ 25 := by nlinarith [h.2.2.1]
  have h3 : 2 * a * s ≤ a ^ 2 + 67 := by
    nlinarith [h.2.2.2.1, mul_nonneg (sub_nonneg.mpr hab) (show 0 ≤ s by omega)]
  have ha9 : a ≤ 9 := by
    by_contra! ha10
    have hsa : s ≤ a - 2 := by
      by_contra! hh
      nlinarith [mul_nonneg (show 0 ≤ a by omega) (show 0 ≤ s - (a - 1) by omega),
        mul_nonneg (show 0 ≤ a - 10 by omega) (show 0 ≤ a + 8 by omega)]
    nlinarith [mul_nonneg (show 0 ≤ a - 2 - s by omega) (show 0 ≤ a - 2 + s by omega)]
  have ha2 : a ^ 2 ≤ 81 := by
    nlinarith [mul_nonneg (show 0 ≤ 9 - a by omega) (show 0 ≤ 9 + a by omega)]
  have hb74 : b ≤ 74 := by
    nlinarith [h.2.2.2.1, mul_nonneg (show 0 ≤ b by omega) (show 0 ≤ s - 1 by omega)]
  refine ⟨ha9, hb74, ?_⟩
  by_contra! hs35
  nlinarith [mul_nonneg (show 0 ≤ a - 1 by omega) (show 0 ≤ 9 - a by omega),
    mul_nonneg (show 0 ≤ a by omega) (show 0 ≤ s - 35 by omega)]

def ints (start : ℤ) (len : ℕ) : List ℤ := (List.range len).map (fun (n : ℕ) => start + (n : ℤ))

theorem mem_ints_iff {a start : ℤ} {len : ℕ} :
    a ∈ ints start len ↔ start ≤ a ∧ a < start + (len : ℤ) := by
  simp only [ints, List.mem_map]
  constructor
  · rintro ⟨n, hn, rfl⟩
    have hnlt := List.mem_range.mp hn
    omega
  · intro ⟨hstart, hend⟩
    exact ⟨(a-start).toNat, List.mem_range.mpr (by omega), by omega⟩

def row (a : ℤ) : List Word :=
  let positive := (ints 1 26).flatMap fun b =>
    (ints 1 26).filterMap fun c =>
      if a ≤ b ∧ b ≤ c ∧ a ≠ c ∧ boundedCoefficients a b c then some (a,b,c) else none
  let mixed := if a ≤ 9 then (ints 1 74).flatMap fun b =>
    (ints (-34) 34).filterMap fun c =>
      if a ≤ b ∧ boundedCoefficients a b c then some (a,b,c) else none
    else []
  positive ++ mixed

def wordTable : List Word := (ints 1 25).flatMap row

theorem positive_mem_wordTable {a b c : ℤ} (ha : 1 ≤ a) (hab : a ≤ b) (hbc : b ≤ c)
    (hne : a ≠ c) (h : boundedCoefficients a b c) : (a,b,c) ∈ wordTable := by
  have ⟨ha25, hc26⟩ := positive_bounds ha hab hbc hne h
  apply List.mem_flatMap.mpr
  use a, mem_ints_iff.mpr ⟨ha, by omega⟩
  apply List.mem_append_left
  apply List.mem_flatMap.mpr
  use b, mem_ints_iff.mpr ⟨by omega, by omega⟩
  apply List.mem_filterMap.mpr
  use c, mem_ints_iff.mpr ⟨by omega, by omega⟩
  simp [hab, hbc, hne, h]

theorem mixed_mem_wordTable {a b c : ℤ} (ha : 1 ≤ a) (hab : a ≤ b) (hc : c < 0)
    (h : boundedCoefficients a b c) : (a,b,c) ∈ wordTable := by
  have ⟨ha9, hb74, hc34⟩ := mixed_bounds ha hab (s := -c) (by omega) (by simpa using h)
  apply List.mem_flatMap.mpr
  use a, mem_ints_iff.mpr ⟨ha, by omega⟩
  unfold row
  rw [if_pos ha9]
  apply List.mem_append_right
  apply List.mem_flatMap.mpr
  use b, mem_ints_iff.mpr ⟨by omega, by omega⟩
  apply List.mem_filterMap.mpr
  use c, mem_ints_iff.mpr ⟨by omega, by omega⟩
  simp [hab, h]

def wordIndex (w : Word) : ℕ := max w.1.natAbs (max w.2.1.natAbs w.2.2.natAbs)

def distinctIndices (w : Word) : Bool :=
  w.1.natAbs != w.2.1.natAbs && w.1.natAbs != w.2.2.natAbs && w.2.1.natAbs != w.2.2.natAbs

open Lean Elab Term in
/-- Read a generated Lean literal during elaboration. The literal is later
compared with the independent search by the kernel. -/
elab "load_data% " file:str : term <= expected => do
  let source := System.FilePath.mk (← getFileName)
  let contents ← IO.FS.readFile (source.parent.getD "." / file.getString)
  let term ← ofExcept (Parser.runParserCategory (← getEnv) `term contents)
  elabTerm term expected

private def wordRows : List (List Word) := load_data% "words.data"

def certifiedRow (n : ℕ) : List Word := wordRows[n]?.getD []

def certifiedWords : List Word := (List.range 25).flatMap certifiedRow

set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
theorem row_certificate (i : Fin 25) : row ((i.val : ℤ) + 1) = certifiedRow i := by
  fin_cases i <;> decide +kernel

theorem wordTable_eq_certifiedWords : wordTable = certifiedWords := by
  unfold wordTable ints certifiedWords
  rw [List.flatMap_map]
  apply List.flatMap_congr
  intro n hn
  have hn' := List.mem_range.mp hn
  simpa [add_comm] using row_certificate ⟨n, hn'⟩

set_option maxRecDepth 8192 in
theorem word_certificate_size : certifiedWords.length = 457 := by decide +kernel

set_option maxRecDepth 8192 in
theorem word_certificate_stats :
    (certifiedWords.filter distinctIndices).length = 184 ∧
    (certifiedWords.filter (fun w => !distinctIndices w)).length = 273 ∧
    (certifiedWords.filter (fun w => wordIndex w ≤ 6)).length = 164 ∧
    (certifiedWords.filter (fun w => wordIndex w ≥ 7)).length = 293 ∧
    certifiedWords.all (fun w => wordIndex w ≤ 34) = true ∧
    (certifiedWords.filter distinctIndices).all (fun w => wordIndex w ≤ 17) = true := by
  decide +kernel

def wordUpper (a b c : ℤ) := max (b*c-a^2) (max (a*c-b^2) (a*b-c^2))
def wordLower (a b c : ℤ) := max (-2*b*c-a^2) (max (-2*a*c-b^2) (-2*a*b-c^2))

set_option maxRecDepth 8192 in
theorem large_word_cap_certificate :
    (certifiedWords.filter (fun w => wordIndex w ≥ 7)).all
      (fun (a,b,c) => decide (5 ≤ wordUpper a b c ∨ 13 ≤ wordLower a b c)) = true := by
  decide +kernel

#print axioms positive_mem_wordTable
#print axioms mixed_mem_wordTable
#print axioms row_certificate
#print axioms wordTable_eq_certifiedWords
#print axioms word_certificate_stats
#print axioms large_word_cap_certificate

end EffectiveHeights.RankOne
