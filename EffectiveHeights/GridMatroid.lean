import EffectiveHeights.Grid
import Mathlib.Data.Fin.VecNotation

/-! The Cayley torus has one incidence edge for each of the nine cells.
The left vertices are the cyclic diagonals `j - i = d`, and the right
vertices are the reverse diagonals `j + i = d`. -/

namespace EffectiveHeights

def incidenceEdge (p : Cell) : Cell := (p.2 - p.1, p.2 + p.1)

theorem incidence_is_complete_bipartite : Function.Bijective incidenceEdge := by
  constructor <;> decide

private def leftVertex (i : Fin 3) : Fin 6 := ⟨i.val, by omega⟩
private def rightVertex (j : Fin 3) : Fin 6 := ⟨j.val + 3, by omega⟩

private def mergeComponents (labels : Fin 6 → Fin 6) (p : Cell) : Fin 6 → Fin 6 :=
  fun v => if labels v = labels (rightVertex p.2) then labels (leftVertex p.1) else labels v

/-- Start with six isolated vertices. Each edge merges its two component labels. -/
def gridComponents (edges : Finset Cell) : ℕ :=
  let cells := (List.finRange 3).flatMap fun i => (List.finRange 3).map fun j => (i, j)
  let labels := cells.foldl (fun labels p => if p ∈ edges then mergeComponents labels p else labels) id
  (Finset.univ.image labels).card

/-- Keeping coordinates cuts down the cycle space of the omitted incidences. -/
def retainedCoordinateRank (retained : Finset Cell) : ℕ :=
  let omitted := Finset.univ \ retained
  4 - (omitted.card + gridComponents omitted - 6)

def minimumCoordinateRank (q : Fin 10) : ℕ := ![0, 1, 2, 2, 3, 3, 4, 4, 4, 4] q

set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
/-- The table is a lower bound for all 512 masks. -/
theorem grid_coordinate_rank_lower : ∀ (q : Fin 10) (s : Finset Cell),
    s.card = q.val → minimumCoordinateRank q ≤ retainedCoordinateRank s := by
  decide

set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
/-- The minimum is attained for every number of retained coordinates. -/
theorem grid_coordinate_rank_attained : ∀ q : Fin 10,
    ∃ s : Finset Cell, s.card = q.val ∧ retainedCoordinateRank s = minimumCoordinateRank q := by
  decide

end EffectiveHeights
