import Mathlib.Data.List.Sublists
import Mathlib.Data.ZMod.Basic
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Data.Fin.VecNotation
import Mathlib.Tactic.Ring

/-! Finite certificates for the two-gap and full-axis Fermat systems. The
sample chart, pencil columns and character conventions are specified in
`stage0/gap-index/REPORT.md`. -/

namespace EffectiveHeights.GapCertificates

inductive Pencil
  | triangle (a b c : Fin 6)
  | quartet (a b c d : Fin 6)
  deriving Inhabited

def Pencil.labels : Pencil → List (Fin 6)
  | .triangle a b c => [a, b, c]
  | .quartet a b c d => [a, b, c, d]

private def allTriangles : List Pencil :=
  ((List.finRange 6).sublistsLen 3).filterMap fun
    | [a, b, c] => some (.triangle a b c)
    | _ => none

private def allQuartets : List Pencil :=
  ((List.finRange 6).sublistsLen 4).filterMap fun
    | [a, b, c, d] => some (.quartet a b c d)
    | _ => none

private def meetsBothAxes (p : Pencil) : Bool :=
  p.labels.any (fun i => i.val < 3) && p.labels.any (fun i => 3 ≤ i.val)

def twoGaps : List Pencil :=
  [.triangle 0 1 3, .triangle 0 1 4, .triangle 0 1 5,
    .triangle 1 2 3, .triangle 1 2 4, .triangle 1 2 5]

def fullAxis : List Pencil :=
  [.triangle 0 1 2, .triangle 0 1 3, .triangle 0 1 4, .triangle 0 1 5,
    .triangle 0 2 3, .triangle 0 2 4, .triangle 0 2 5,
    .triangle 1 2 3, .triangle 1 2 4, .triangle 1 2 5,
    .quartet 0 1 2 3, .quartet 0 1 2 4, .quartet 0 1 2 5]

def frozenCount (pencils : List Pencil) (moving : Fin 6) : ℕ :=
  pencils.countP fun p => !p.labels.contains moving

theorem frozen_label_counts :
    (∀ i : Fin 6, frozenCount (allTriangles.filter meetsBothAxes) i = 9 ∧
      frozenCount allTriangles i = 10 ∧ frozenCount (allTriangles ++ allQuartets) i = 15) ∧
    ∀ i : Fin 6, 3 ≤ i.val → frozenCount twoGaps i = 4 ∧ frozenCount fullAxis i = 9 := by
  decide

abbrev Residue := ZMod 1009

private def sample : Fin 6 → Residue := ![1, 2, 4, 0, -4, -11]
private def chartDirections : Fin 4 → Fin 6 := ![1, 2, 4, 5]

private def difference (a b : Fin 6) : Residue × (Fin 4 → Residue) :=
  (sample a - sample b, fun i => (if a = chartDirections i then 1 else 0) -
    (if b = chartDirections i then 1 else 0))

private def product (a b : Residue × (Fin 4 → Residue)) : Residue × (Fin 4 → Residue) :=
  (a.1 * b.1, fun i => a.1 * b.2 i + b.1 * a.2 i)

private def ratioDirection (a b : Residue × (Fin 4 → Residue)) : Fin 4 → Residue :=
  fun i => b.1 * a.2 i - a.1 * b.2 i

private def Pencil.column : Pencil → Fin 4 → Residue
  | .triangle a b c => ratioDirection (difference a b) (difference a c)
  | .quartet a b c d =>
    ratioDirection (product (difference a b) (difference c d)) (product (difference a c) (difference b d))

/-- A bit represents the edge `a < b` at index `6a + b`. The pivot edge has no phase. -/
private def Pencil.support (p : Pencil) : UInt64 :=
  p.labels.foldl (fun (w : UInt64) (a : Fin 6) => p.labels.foldl (fun (w : UInt64) (b : Fin 6) =>
    if a < b ∧ (a, b) ≠ (0, 3) then w ||| ((1 : UInt64) <<< (6 * a.val + b.val).toUInt64) else w) w) 0

/-- Add a binary support to the masks for the components equal to one and two
in a sum of cubic characters. -/
private def addCharacter (s : UInt64 × UInt64) (w : UInt64) : UInt64 × UInt64 :=
  ((s.1 &&& ~~~w) ||| (w &&& ~~~(s.1 ||| s.2)), (s.2 &&& ~~~w) ||| (s.1 &&& w))

private def totalCharacter (pencils : List Pencil) (item : List ℕ) : UInt64 × UInt64 :=
  item.foldl (fun s i => addCharacter s pencils[i]!.support) (0, 0)

private def nonzeroMinor (pencils : List Pencil) (item : List ℕ) : Bool :=
  decide ((Matrix.of fun (i j : Fin 4) => pencils[item[j.val]!]!.column i).det ≠ 0)

/-- Verify unique total character and nonzero minor for the selected quartets,
then check that every target subset contains a selected quartet. -/
def checkWedges (pencils : List Pencil) (target : ℕ) (witnesses : List (List ℕ)) : Bool :=
  let indices := List.range pencils.length
  let quartets := indices.sublistsLen 4
  let weights := quartets.map (totalCharacter pencils)
  witnesses.all (fun w => quartets.contains w && nonzeroMinor pencils w &&
    weights.count (totalCharacter pencils w) == 1) &&
  (indices.sublistsLen target).all fun s => witnesses.any fun w => w.all s.contains

set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
theorem two_gap_wedge_certificate :
    checkWedges twoGaps 5 [[0, 1, 2, 3], [0, 1, 4, 5], [2, 3, 4, 5]] = true := by
  decide +kernel

set_option maxRecDepth 16384 in
set_option maxHeartbeats 0 in
theorem full_axis_wedge_certificate :
    checkWedges fullAxis 10 [[0, 1, 2, 3], [4, 5, 6, 7], [8, 9, 10, 11], [0, 4, 8, 12],
      [1, 5, 9, 12], [2, 3, 7, 12], [6, 10, 11, 12]] = true := by
  decide +kernel

/-- The quadratic pencil identity supplying the mixed Heron discriminant. -/
theorem mixed_heron_discriminant {R : Type*} [CommRing R] (S E₂ E₃ a b : R) :
    let h (t : R) := S * t ^ 2 - E₂ * t + E₃
    (h a + h b - S * (a - b) ^ 2) ^ 2 - 4 * h a * h b =
      (E₂ ^ 2 - 4 * S * E₃) * (a - b) ^ 2 := by
  dsimp only
  ring

end EffectiveHeights.GapCertificates
